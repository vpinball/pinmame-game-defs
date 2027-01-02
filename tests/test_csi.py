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

import csi_devices as dev  # noqa: E402
import curate_csi as curator  # noqa: E402
import sam_curation as base  # noqa: E402
import sam_placements as placements  # noqa: E402
import sam_service_evidence as service  # noqa: E402
from pinmame_game_defs.jsonio import load_json  # noqa: E402

CURATION = curator.CURATION
MACHINE_ID = "stern.csi-crime-scene-investigation.2008"
UNUSED_MATRIX = {13, 17, 42, 43, 46, 47, 48, 50, *range(52, 65)}
UNUSED_LAMPS = {7, 8, 39}


def summary(kind: str) -> dict:
	return load_json(ROOT / f"evidence/runtime/sam/{dev.STEM}-csi_240-{kind}.json")["runtime"]


def readings(kind: str) -> dict[str, str]:
	run = next(run for run in service.load_seed(dev.STEM)["runs"] if run["kind"] == kind)
	return {frame["label"]: frame["text"] for frame in run["frames"]}


class CsiTests(unittest.TestCase):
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
		self.assertEqual((MACHINE_ID, 5348, "GRokz-ML8oW", 2008), (machine["id"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
		coverage = self.definition["coverage"]
		self.assertEqual(("partial", ["spatial_placement"]), (coverage["status"], coverage["missing"]))
		self.assertEqual({"spatial_placement"}, {name for name, state in coverage["dimensions"].items() if state != "validated"})
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse((ROOT / f"machines/author-ready/stern/{dev.STEM}.json").exists())

	def test_all_seven_revisions_are_one_machine(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual({"csi_102", "csi_103", "csi_104", "csi_200", "csi_210", "csi_230", "csi_240"}, set(drivers))
		self.assertEqual({"identical"}, {driver["physical_compatibility"] for driver in drivers.values()})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual({MACHINE_ID}, {driver["machine_id"] for driver in catalog["drivers"] if driver["id"].startswith("csi_")})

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
		for number, lamp in dev.LAMPS.items():
			self.assertIn(f"/ {lamp.rom} / LAMP #{number} /", lamps)
		coils = " ".join(f"{text} /" for text in readings("coil-sweep").values())
		for number, coil in dev.COILS.items():
			self.assertIn(f"/ {coil.rom} / #{number} /", coils)
		for number in range(1, 33):
			self.assertEqual(number in dev.COILS, f"/ #{number} /" in coils, number)

	def test_contacts_follow_the_assembly_pages(self) -> None:
		self.assertEqual({2, 3, 4, 21, 22, 33, 37, 40}, {n for n, item in self.switches.items() if item["physical"].get("switch_type") == "opto"})
		self.assertEqual({81, 83, 87}, {n for n, item in self.switches.items() if item.get("normally_closed")})
		self.assertEqual({10, 11, 18, 19, 20, 21}, {n for n, item in self.switches.items() if item.get("initial_active")})

	def test_the_skull_runs_until_its_switch_reads_zero(self) -> None:
		shown = readings("skull-motor-test")
		for label, target in (("move 1, up to the middle: key", 11), ("move 2, up to the top: key", 10), ("move 3, down to the middle: key", 11), ("move 4, down to the bottom: key", 12)):
			self.assertIn(f"MOVING TO SWITCH #{target}", shown[label])
		steps = {item["label"].split(": public ")[0].split(": no public")[0]: set(item["transitioned_solenoid_addresses"]) for item in summary("skull-motor-test")["observations"]["named_action_observations"]}
		self.assertTrue(all(29 in seen for label, seen in steps.items() if label.startswith("move ") and label.endswith("at 0")), steps)
		skull = self.mechanisms["mech.skull"]
		self.assertEqual({"solenoid.29", "solenoid.32", "solenoid.21"}, set(skull["actuators"]))
		self.assertEqual({8, 9, 10, 11, 12, 37}, {n for n, item in self.switches.items() if item["id"] in skull["sensors"]})

	def test_the_centrifuge_counts_turns_and_locks_a_ball(self) -> None:
		shown = readings("centrifuge-probe")
		self.assertIn("69 SPINS FOR BALL LOCK", shown["spin: turn 1 of the ball 34"])
		self.assertIn("CENTRIFUGE LOCK IS READY", shown["spin: turn 119 of the ball 34"])
		posts = [item["label"] for item in summary("centrifuge-probe")["observations"]["named_action_observations"] if 12 in item["transitioned_solenoid_addresses"]]
		self.assertTrue(posts[0].startswith("lock: turn 2 of the ball 34"), posts)

	def test_gameplay_probe_supports_the_mechanisms(self) -> None:
		fired: dict[int, list[set[int]]] = {}
		for item in summary("gameplay-probe")["observations"]["named_action_observations"]:
			fired.setdefault(item["input_address"], []).append(set(item["transitioned_solenoid_addresses"]))
		for switch, coils in ((7, {5, 26, 30}), (39, {5, 23}), (30, {9, 22}), (31, {10, 22}), (32, {11, 22}), (26, {17, 19}), (27, {18, 19}), (84, {15}), (82, {16}), (88, {14}), (40, {3, 28})):
			with self.subTest(switch=switch):
				self.assertTrue(coils <= fired[switch][0], fired[switch][0])
		self.assertEqual({6, 27}, fired[33][0])
		self.assertIn(13, fired[36][1])
		self.assertIn(4, fired[35][0])

	def test_lamps_outside_the_matrix(self) -> None:
		for number, colour in ((86, "blue"), (87, "green"), (88, "red")):
			self.assertEqual(f"Microscope LED ({colour})", self.outputs["lamp", number]["label"])
			self.assertNotIn("wiring", self.outputs["lamp", number])
		# The two lamps of the spinners' billboards are no playfield inserts.
		self.assertTrue({20, 21}.isdisjoint(dev.INSERTS))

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
		self.assertEqual((199, 85), (len(placed), sum(place["provenance"]["status"] == "validated" for place in placed.values())))
		report = load_json(CURATION.audit_path)
		self.assertEqual({key for key, place in placed.items() if place["provenance"]["status"] != "validated"}, {row["placement"] for row in report["unresolved_geometry"]})
		general = self.outputs["gi", 0]
		self.assertEqual(general["physical"]["quantity"], len(general["spatial"]["placements"]))
		self.assertEqual(38, general["physical"]["quantity"])
		for number, count in ((19, 2), (20, 2), (21, 3), (22, 3), (23, 2), (25, 1), (26, 1), (28, 1), (31, 1)):
			self.assertEqual(count, len(self.outputs["solenoid", number]["spatial"]["placements"]), number)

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
		with mock.patch.dict(CURATION.open_points, {("switch", 1): ("reason", "needed")}):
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
