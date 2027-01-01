from __future__ import annotations

import copy
import json
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import big_buck_hunter_devices as dev  # noqa: E402
import curate_big_buck_hunter_pro as curator  # noqa: E402
import sam_curation as base  # noqa: E402
import sam_placements as placements  # noqa: E402
import sam_service_evidence as service  # noqa: E402
from pinmame_game_defs.jsonio import load_json  # noqa: E402

CURATION = curator.CURATION
MACHINE_ID = "stern.big-buck-hunter-pro.2010"
UNUSED_MATRIX = {2, 3, 4, 11, 12, 17, *range(46, 65)}
UNUSED_LAMPS = {4, 12, 13, 34, 36, 37, 44, 48, 56, 58, 64, *range(71, 81)}


def summary(kind: str) -> dict:
	return load_json(ROOT / f"evidence/runtime/sam/{dev.STEM}-bbh_160-{kind}.json")["runtime"]


def readings(kind: str) -> dict[str, str]:
	run = next(run for run in service.load_seed(dev.STEM)["runs"] if run["kind"] == kind)
	return {frame["label"]: frame["text"] for frame in run["frames"]}


class BigBuckHunterProTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(CURATION.definition_path)
		cls.measured = placements.measure(CURATION.layout)
		cls.switches = {item["binding"]["device"]: item for item in cls.definition["inputs"] if item["binding"]["group"] == "pinmame.input.switch"}
		cls.outputs = {(item["binding"]["group"].rsplit(".", 1)[1], item["binding"]["device"]): item for item in cls.definition["outputs"]}
		cls.mechanisms = {item["id"]: item for item in cls.definition["mechanisms"]}

	def test_artifacts_reproduce(self) -> None:
		for path, wanted in base.artifacts(CURATION, self.measured).items():
			with self.subTest(path=path.name):
				self.assertEqual(wanted, path.read_bytes())
		self.assertEqual(base.service_tests_text(CURATION).encode("utf-8"), (CURATION.excerpt_root / "rom-service-tests.md").read_bytes())

	def test_identity_and_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual((MACHINE_ID, 5513, "G4N6n-MLxER", 2010), (machine["id"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
		coverage = self.definition["coverage"]
		self.assertEqual(("partial", ["spatial_placement"]), (coverage["status"], coverage["missing"]))
		self.assertEqual({"spatial_placement"}, {name for name, state in coverage["dimensions"].items() if state != "validated"})
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse((ROOT / f"machines/author-ready/stern/{dev.STEM}.json").exists())

	def test_all_four_revisions_are_one_machine(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual({"bbh_140", "bbh_150", "bbh_160", "bbh_170"}, set(drivers))
		self.assertEqual({"identical"}, {driver["physical_compatibility"] for driver in drivers.values()})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual({MACHINE_ID}, {driver["machine_id"] for driver in catalog["drivers"] if driver["id"].startswith("bbh_")})

	def test_every_address_is_enumerated(self) -> None:
		self.assertEqual({*range(1, 89), *range(-7, 1)}, set(self.switches))
		self.assertEqual(UNUSED_MATRIX, {n for n in range(1, 65) if self.switches[n]["availability"] == "unused"})
		self.assertEqual({"unused"}, {self.switches[n]["availability"] for n in range(73, 81)})
		self.assertEqual(set(range(1, 67)), {n for group, n in self.outputs if group == "solenoid"})
		self.assertEqual(UNUSED_LAMPS, {n for n in range(1, 81) if self.outputs["lamp", n]["availability"] == "unused"})
		self.assertEqual("used", self.outputs["gi", 0]["availability"])

	def test_names_and_wires_are_the_ones_the_rom_prints(self) -> None:
		shown = readings("switch-test-sweep")
		for number in range(1, 65):
			wiring = self.switches[number]["wiring"]
			text = shown[f"hold {number} (held)"]
			self.assertIn(f"/ {dev.SWITCHES[number].rom if number in dev.SWITCHES else f'SWITCH #{number}'} /", text)
			self.assertTrue(text.endswith(f"LAST SW. #{number} / {wiring['drive_wire']} / {wiring['return_wire']}"), text)
		lamps = " ".join(f"{text} /" for text in readings("lamp-sweep").values())
		for number, (_, name) in dev.LAMP_NAMES.items():
			self.assertIn(f"/ {name} / LAMP #{number} /", lamps)
		coils = " ".join(f"{text} /" for text in readings("coil-sweep").values())
		for number, coil in dev.COILS.items():
			self.assertIn(f"/ {coil.rom} / #{number} /", coils)
		for number in range(1, 33):
			self.assertEqual(number in dev.COILS, f"/ #{number} /" in coils, number)

	def test_contacts_follow_the_assembly_pages(self) -> None:
		self.assertEqual({21, 22, 34, 37, 43, 45}, {n for n, item in self.switches.items() if item["physical"].get("switch_type") == "opto"})
		self.assertEqual({81, 83, 85}, {n for n, item in self.switches.items() if item.get("normally_closed")})
		self.assertEqual({18, 19, 20, 21, 71, 85}, {n for n, item in self.switches.items() if item.get("initial_active")})

	def test_the_elk_scores_when_its_contact_closes(self) -> None:
		shown = readings("elk-contact")
		self.assertIn("560,750", shown["arm out 1"])
		self.assertIn("851,000", shown["ball knocks the arm back 1"])
		self.assertIn("851,000", shown["arm out again 1"])
		scenario = json.loads((ROOT / "tools/harness-scenarios/stern/bbh-2010-elk-contact.json").read_text(encoding="utf-8"))
		states = {action["label"]: action["state"] for action in scenario["actions"] if action.get("switch") == 85}
		self.assertEqual((1, 0, 1, 0), tuple(states[label] for label in ("contact at rest", "arm out 1", "ball knocks the arm back 1", "arm out again 1")))
		self.assertEqual(["switch.flipper-85"], self.mechanisms["mech.elk-diverter"]["sensors"])

	def test_the_buck_runs_between_its_two_switches(self) -> None:
		shown = readings("buck-test")
		self.assertIn("MOVING TO SWITCH D-8", shown["away: Select"])
		self.assertIn("MOVING TO SWITCH D-7", shown["home: Select"])
		self.assertIn("FAILED", shown["blocked: Select with no switch change"])
		buck = self.mechanisms["mech.buck-target"]
		self.assertEqual(["solenoid.3", "solenoid.4", "solenoid.5"], buck["actuators"])
		self.assertEqual({1, 37, 45, 71, 72}, {n for n, item in self.switches.items() if item["id"] in buck["sensors"]})

	def test_gameplay_probe_supports_the_mechanisms(self) -> None:
		fired: dict[int, list[set[int]]] = {}
		for item in summary("gameplay-probe")["observations"]["named_action_observations"]:
			fired.setdefault(item["input_address"], []).append(set(item["transitioned_solenoid_addresses"]))
		for switch, coils in ((30, {9, 19}), (31, {10, 19}), (32, {11, 19}), (26, {17}), (27, {18}), (34, {12}), (84, {15}), (82, {16})):
			with self.subTest(switch=switch):
				self.assertTrue(all(coils <= seen for seen in fired[switch]))
		# The first two hits of the Bird fire its post; the third does not.
		self.assertEqual([True, True, False], [7 in seen for seen in fired[35]])

	def test_every_device_has_a_place_or_a_reason(self) -> None:
		placed = {}
		for item in [*self.definition["inputs"], *self.definition["outputs"], *self.definition["displays"]]:
			spatial = item["spatial"]
			if spatial["status"] == "not_applicable":
				self.assertIn(spatial["reason"], {"cabinet_or_service", "dip_switch", "unused", "virtual"})
				continue
			for place in spatial["placements"]:
				self.assertNotIn(place["id"], placed)
				placed[place["id"]] = place
				self.assertTrue(0 <= place["x"] <= 1 and 0 <= place["y"] <= 1)
		self.assertEqual((167, 106), (len(placed), sum(place["provenance"]["status"] == "validated" for place in placed.values())))
		report = load_json(CURATION.audit_path)
		self.assertEqual({key for key, place in placed.items() if place["provenance"]["status"] != "validated"}, {row["placement"] for row in report["unresolved_geometry"]})
		general = self.outputs["gi", 0]
		self.assertEqual(general["physical"]["quantity"], len(general["spatial"]["placements"]))
		for number in (25, 27):
			self.assertEqual([f"solenoid.{number}.emitter.1"], [place["id"] for place in self.outputs["solenoid", number]["spatial"]["placements"]])

	def test_a_moved_table_object_is_refused(self) -> None:
		seed = load_json(ROOT / CURATION.layout.seed("register"))
		spatial = copy.deepcopy(load_json(ROOT / CURATION.layout.seed("spatial")))
		name, item = next(iter(seed["confirmed"].items()))
		spatial["objects"][item["object"]][0] += 0.05
		original = placements.load_json
		with mock.patch.object(placements, "load_json", lambda path: spatial if str(path).endswith("-spatial.json") else original(path)):
			with self.assertRaises(ValueError, msg=name):
				placements.measure(CURATION.layout)

	def test_an_open_point_must_match_its_placement(self) -> None:
		with mock.patch.dict(CURATION.open_points, {("switch", 7): ("reason", "needed")}):
			with self.assertRaises(ValueError):
				base.unresolved(CURATION, self.definition)

	def test_retained_evidence(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT is not configured")
		base.verify_external(CURATION)
		for name, content in service.build_all(service.artifacts_root(), dev.STEM).items():
			self.assertEqual((service.RUNTIME_ROOT / name).read_bytes(), content)


if __name__ == "__main__":
	unittest.main()
