from __future__ import annotations

import copy
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_wheel_of_fortune as curator  # noqa: E402
import sam_curation as base  # noqa: E402
import sam_placements as placements  # noqa: E402
import sam_service_evidence as service  # noqa: E402
import wheel_of_fortune_devices as dev  # noqa: E402
import wheel_of_fortune_register as places  # noqa: E402
from pinmame_game_defs.jsonio import load_json  # noqa: E402

CURATION = curator.CURATION
MACHINE_ID = "stern.wheel-of-fortune.2007"
UNUSED_MATRIX = {3, 4, 5, 17, 34, 35, 44, 46, 48, 49, 54, 55, 56, 62, 63, 64}
LEDS = {*range(81, 88), *range(89, 96), *range(97, 103), *range(105, 112), *range(113, 119), *range(122, 127)}
WEDGES = ["500,000", "45,000", "90,000", "10,000 with a question mark", "30,000", "25,000", "BANKRUPT", "EXTRA BALL", "60,000", "40,000", "LOSE A TURN", "35,000", "TRIP", "80,000", "45,000", "30,000", "BANKRUPT", "JACKPOT with a star", "75,000", "60,000", "30,000", "10,000 with a question mark", "80,000", "55,000"]


def summary(kind: str) -> dict:
	return load_json(ROOT / f"evidence/runtime/sam/{dev.STEM}-wof_500-{kind}.json")["runtime"]


def readings(kind: str) -> dict[str, str]:
	return {frame["label"]: frame["text"] for frame in frames(kind)}


def frames(kind: str) -> list[dict]:
	return next(run for run in service.load_seed(dev.STEM)["runs"] if run["kind"] == kind)["frames"]


def fired(kind: str) -> dict[int, list[set[int]]]:
	result: dict[int, list[set[int]]] = {}
	for item in summary(kind)["observations"]["named_action_observations"]:
		result.setdefault(item["input_address"], []).append(set(item["transitioned_solenoid_addresses"]))
	return result


class WheelOfFortuneTests(unittest.TestCase):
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
		self.assertEqual((MACHINE_ID, 5254, "G417d-MJkXV", 2007), (machine["id"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		for folder in ("partial", "stubs"):
			self.assertFalse((ROOT / f"machines/{folder}/stern/{dev.STEM}.json").exists())

	def test_all_21_revisions_are_one_machine(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual({*(f"wof_{revision}" for revision in curator.REVISIONS), "wof_602h"}, set(drivers))
		self.assertEqual(21, len(drivers))
		self.assertEqual({"identical"}, {driver["physical_compatibility"] for driver in drivers.values()})
		self.assertEqual({"wof_602h"}, {name for name, driver in drivers.items() if driver["year"] != "2007"})
		self.assertIn("nothing here was checked against it", drivers["wof_602h"]["variant_notes"])
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual({MACHINE_ID}, {driver["machine_id"] for driver in catalog["drivers"] if driver["id"].startswith("wof_")})

	def test_every_address_is_enumerated(self) -> None:
		self.assertEqual({*range(1, 73), *range(81, 89), *range(-7, 1)}, set(self.switches))
		self.assertEqual(UNUSED_MATRIX, {n for n in range(1, 65) if self.switches[n]["availability"] == "unused"})
		self.assertFalse(set(range(73, 81)) & set(self.switches), "73 to 80 are no inputs of the board")
		self.assertEqual(set(range(1, 67)), {n for group, n in self.outputs if group == "solenoid"})
		self.assertEqual(set(range(1, 129)), {n for group, n in self.outputs if group == "lamp"})
		self.assertEqual({*range(1, 81), *LEDS}, {n for n in range(1, 129) if self.outputs["lamp", n]["availability"] == "used"})
		self.assertEqual("unused", self.outputs["solenoid", 3]["availability"])
		self.assertEqual("optional", self.outputs["solenoid", 24]["availability"])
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
		for number in range(1, 33):
			self.assertEqual(number in dev.COILS and dev.COILS[number].listed, f"/ #{number} /" in coils, number)
			if number in dev.COILS and dev.COILS[number].listed:
				self.assertIn(f"/ {dev.COILS[number].rom} / #{number} /", coils)

	def test_the_rom_names_every_led_of_the_wheel(self) -> None:
		named = {}
		for frame in frames("wheel-led-sweep"):
			if frame["text"].startswith("SINGLE WHEEL L.E.D. TEST / ") and frame.get("lamps"):
				self.assertEqual(1, len(frame["lamps"]), frame["label"])
				named.setdefault(frame["lamps"][0], set()).add(frame["text"].split(" / ")[1])
		self.assertEqual({number: {name} for number, (_, name, _) in dev.WHEEL_LEDS.items()}, named)
		self.assertEqual(LEDS, set(named))
		designators = [designator for designator, _, _ in dev.WHEEL_LEDS.values()]
		self.assertEqual((38, 38), (len(designators), len(set(designators))))
		board = load_json(ROOT / places.WHEEL_SEED)["board"]
		self.assertEqual({*designators, *(f"F{n}" for n in range(1, 5)), "OPTO1"}, set(board) - {"hub", *(designator for designator, _ in dev.NOT_STUFFED.values())})

	def test_contacts_follow_the_assembly_pages(self) -> None:
		self.assertEqual({21, 22, 39, 40, 41, 47, 51, 53}, {n for n, item in self.switches.items() if item["physical"].get("switch_type") == "opto"})
		self.assertEqual({81, 83}, {n for n, item in self.switches.items() if item.get("normally_closed") or item["physical"].get("normally_closed")})
		self.assertEqual({18, 19, 20, 21}, {n for n, item in self.switches.items() if item.get("initial_active") and n < 65})

	def test_the_wheel_finds_its_home_with_the_opto(self) -> None:
		shown = readings("wheel-motor-test")
		self.assertIn('MOVING TO "500,000"', shown["Select in the motor test"])
		self.assertIn('STOPPED AT "500,000"', shown["wheel opto 47 at 1"])
		self.assertIn('MOVING TO "80,000"', shown["47 held at 1"])
		wheel = self.mechanisms["mech.wheel"]
		self.assertEqual(["solenoid.4", "solenoid.5", "solenoid.6", "solenoid.7"], wheel["actuators"])
		self.assertEqual([self.switches[47]["id"]], wheel["sensors"])
		for name in ("wheel-motor-test", "gameplay-probe", "drop-bank-probe"):
			self.assertIn(f"--handle-mechanics {int(name != 'wheel-motor-test')}", summary(name)["command_template"])

	def test_the_printed_wheel_has_24_wedges(self) -> None:
		self.assertEqual(24, len(WEDGES))
		text = "; ".join(WEDGES)
		self.assertIn(text, (CURATION.excerpt_root / "photographs.md").read_text(encoding="utf-8"))
		self.assertIn(text.replace(" with a star", ""), CURATION.knowledge_path.read_text(encoding="utf-8"))

	def test_the_bank_rises_when_a_ball_starts(self) -> None:
		self.assertTrue(all(8 in seen for seen in fired("drop-bank-probe")[16]))
		self.assertFalse(any(8 in seen for answers in fired("gameplay-probe").values() for seen in answers))

	def test_gameplay_probe_supports_the_mechanisms(self) -> None:
		answers = fired("gameplay-probe")
		for switch, coils in ((30, {9}), (31, {10}), (32, {11}), (26, {17}), (27, {18}), (6, {27}), (51, {29}), (53, {23, 28}), (84, {15}), (82, {16}), (58, {27}), (60, {29})):
			with self.subTest(switch=switch):
				self.assertTrue(all(coils <= seen for seen in answers[switch]))
		for switch, coils in ((36, {12, 19}), (37, {13, 20}), (38, {14, 21})):
			with self.subTest(switch=switch):
				self.assertTrue(all(coils <= seen for seen in answers[switch][:2]))
		self.assertEqual([53], [switch for switch, seen in answers.items() if any(23 in coils for coils in seen)])
		self.assertEqual([6], [switch for switch, seen in answers.items() if any(22 in coils for coils in seen)])

	def test_the_second_display_is_the_one_in_the_playfield(self) -> None:
		displays = {item["id"]: item for item in self.definition["displays"]}
		self.assertEqual({"display.dmd", "display.mini"}, set(displays))
		mini = displays["display.mini"]
		self.assertEqual((1, 35, 5), (mini["controller_index"], mini["width"], mini["height"]))
		self.assertEqual("validated", mini["spatial"]["status"])

	def test_every_device_has_a_validated_place_or_a_reason(self) -> None:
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
		self.assertEqual({"validated"}, {place["provenance"]["status"] for place in placed.values()})
		report = load_json(CURATION.audit_path)
		self.assertEqual((len(placed), len(placed), []), (report["placement_count"], report["validated_placement_count"], report["unresolved_geometry"]))
		self.assertEqual({}, {name: item for name, item in self.measured["weak"].items() if name in {part for _, parts, _ in places.PLAN.values() for part in parts} | set(places.GI.values())})
		general = self.outputs["gi", 0]
		self.assertEqual((51, 51), (general["physical"]["quantity"], len(general["spatial"]["placements"])))
		rear = {place["id"] for place in placed.values() if place["y"] == 0}
		self.assertEqual(12, len(rear))

	def test_bumpers_stand_where_the_manual_numbers_them(self) -> None:
		# PDF pages 7 and 11 draw 30 and coil 9 at the left, 31 and 10 at the right and 32 and 11 nearest the player.
		spots = {number: self.switches[number]["spatial"]["placements"][0] for number in (30, 31, 32)}
		self.assertLess(spots[30]["x"], spots[32]["x"])
		self.assertLess(spots[32]["x"], spots[31]["x"])
		self.assertGreater(spots[32]["y"], max(spots[30]["y"], spots[31]["y"]) + 0.05)

	def test_a_moved_table_object_is_refused(self) -> None:
		seed = load_json(ROOT / CURATION.layout.seed("register"))
		spatial = copy.deepcopy(load_json(ROOT / CURATION.layout.seed("spatial")))
		name, item = next(iter(seed["confirmed"].items()))
		spatial["objects"][item["object"]][0] += 0.05
		original = placements.load_json
		with mock.patch.object(placements, "load_json", lambda path: spatial if str(path).endswith("-spatial.json") else original(path)):
			with self.assertRaises(ValueError, msg=name):
				placements.measure(CURATION.layout)

	def test_a_trough_label_out_of_line_is_refused(self) -> None:
		seed = copy.deepcopy(load_json(ROOT / CURATION.layout.seed("register")))
		objects = {name: tuple(point) for name, point in load_json(ROOT / CURATION.layout.seed("spatial"))["objects"].items()}
		self.assertEqual({"trough-4", "trough-3", "trough-2"}, set(places.trough(seed, objects)[1]))
		reads = seed["pages"]["switches"]["reads"]
		reads["label-19"], reads["label-20"] = reads["label-20"], reads["label-19"]
		with self.assertRaises(ValueError):
			places.trough(seed, objects)

	def test_retained_evidence(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT is not configured")
		base.verify_external(CURATION)
		for name, content in service.build_all(service.artifacts_root(), dev.STEM).items():
			self.assertEqual((service.RUNTIME_ROOT / name).read_bytes(), content)


if __name__ == "__main__":
	unittest.main()
