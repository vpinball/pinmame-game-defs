"""Fail-closed tests for the Bally Paragon (1979) definition.

Paragon's printed solenoid numbers are test order, its lamp functions come from the board chain plus
its own lamp sheets, and its placements were checked against the manual's Figure V and against
photographs of the playfield. Each of those
is asserted separately, against the retained runtime summary where the ROM decided it, so a
regression names the fact that broke.
"""

from __future__ import annotations

import contextlib
import copy
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_paragon as curator  # noqa: E402
import drawing_callouts  # noqa: E402
import playfield_register  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "author-ready" / "bally" / "paragon-1979.json"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / "paragon-1979.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "paragon-1979.md"
SUMMARY_PATH = ROOT / "evidence" / "runtime" / "by35" / "paragon-1979-harness.json"
SPATIAL_SEED = ROOT / "tools" / "seeds" / "bally" / "paragon-1979-spatial.json"
PHOTO_SEED = ROOT / "tools" / "seeds" / "bally" / "paragon-1979-photo-register.json"
CALLOUT_SEED = ROOT / "tools" / "seeds" / "bally" / "paragon-1979-callouts.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / "paragon-1979.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / "paragon-1979.md"

# Printed solenoid self-test number -> (public address, device id), as paired by the ROM's own test.
TEST_TO_PUBLIC = {
	1: (7, "device.outhole-kicker"), 2: (6, "device.knocker"), 3: (8, "device.treasure-chamber-saucer-kicker"),
	4: (10, "device.paragon-saucer-kicker"), 5: (9, "device.golden-cliffs-saucer-kicker"), 6: (14, "device.left-slingshot"),
	7: (15, "device.right-slingshot"), 8: (11, "device.left-thumper-bumper"), 9: (12, "device.right-thumper-bumper"),
	10: (1, "device.bottom-thumper-bumper"), 11: (13, "device.center-thumper-bumper"), 12: (2, "device.in-line-drop-target-reset"),
	13: (17, "device.waterfall-drop-target-reset"), 14: (18, "device.coin-lockout-door"), 15: (19, "device.k1-relay-flipper-enable"),
}
# Playfield switch -> the coil its closure fires in gameplay.
SWITCH_TO_COIL = {36: 14, 35: 15, 40: 11, 39: 12, 37: 1, 38: 13, 31: 8, 32: 9, 24: 10}
UNUSED_SWITCHES = {-5, 5, 12, 13, 14, 15, 20, 21, 25, *range(41, 49)}
BACKBOX_LAMPS = {11: "Shoot again", 13: "Ball in play", 27: "Match", 29: "High score to date", 45: "Game over", 61: "Tilt"}
# The plug-connector sheet's Table B: the A5 J2 pins routed on to the playfield, and their lamps.
TABLE_B = {"A5J2-14": 15, "A5J2-2": 47, "A5J2-15": 31, "A5J2-16": 14, "A5J2-20": 30, "A5J2-1": 63, "A5J2-6": 46, "A5J2-7": 62}
LAMP_ADDRESSES = [n for n in range(1, 64) if n % 16 != 0]


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def file_digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class ParagonDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.summary = load(SUMMARY_PATH)
		cls.seed = load(SPATIAL_SEED)
		cls.photo = load(PHOTO_SEED)
		cls.table_points = {name: (item["x"], item["y"]) for name, item in cls.seed["objects"].items()}
		cls.inputs = cls.definition["inputs"]
		cls.outputs = cls.definition["outputs"]
		cls.switches = {d["binding"]["device"]: d for d in cls.inputs if d["binding"]["group"] == "pinmame.input.switch"}
		cls.dips = {d["binding"]["device"]: d for d in cls.inputs if d["binding"]["group"] == "pinmame.input.dip"}
		cls.solenoids = {d["binding"]["device"]: d for d in cls.outputs if d["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {d["binding"]["device"]: d for d in cls.outputs if d["binding"]["group"] == "pinmame.output.lamp"}

	def placement(self, device: dict, index: int = 0) -> tuple[float, float]:
		item = device["spatial"]["placements"][index]
		return item["x"], item["y"]

	# ------------------------------------------------------------- identity --
	def test_identity(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("bally.paragon.1979", "Paragon", "Bally", 1979, 1755, "GrXy3-ML0Ey"), (machine["id"], machine["name"], machine["manufacturer"], machine["year"], machine["ipdb_id"], machine["opdb_id"]))
		self.assertEqual({"width": 1257.0, "height": 1974.0}, {k: machine["playfield"][k] for k in ("width", "height")})
		self.assertFalse(PARTIAL_PATH.exists())
		self.assertEqual({"status": "author_ready", "missing": []}, {k: self.definition["coverage"][k] for k in ("status", "missing")})
		self.assertIn("Coverage: **author_ready**", KNOWLEDGE_PATH.read_text(encoding="utf-8"))

	def test_drivers_and_the_seven_digit_conversion(self) -> None:
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"paragon", "paragonb", "paragonc", "paragond"}, set(drivers))
		self.assertEqual("compatible", drivers["paragonb"]["physical_compatibility"])
		self.assertEqual({1, 9, 17, 25}, {o["segment_start"] for o in drivers["paragonb"]["display_overrides"]})
		self.assertEqual({7}, {o["width"] for o in drivers["paragonb"]["display_overrides"]})
		for driver in ("paragon", "paragonc", "paragond"):
			self.assertEqual("identical", drivers[driver]["physical_compatibility"], driver)
			self.assertNotIn("display_overrides", drivers[driver])
		self.assertEqual(sorted(drivers), sorted(self.summary["driver_ids"]))

	def test_no_other_bally_machine_id_or_driver_appears(self) -> None:
		"""The lamp chain is borrowed from the Kiss record by reasoning, never by copying its device data."""
		catalog = load(ROOT / "catalog" / "pinmame.json")
		foreign_drivers = {d["id"] for d in catalog["drivers"] if d["machine_id"].startswith("bally.") and d["machine_id"] != "bally.paragon.1979"}
		self.assertIn("kiss", foreign_drivers)
		text = json.dumps(self.definition) + KNOWLEDGE_PATH.read_text(encoding="utf-8")
		tokens = set(re.findall(r"[a-z0-9_]{3,}", text))
		self.assertEqual(set(), tokens & foreign_drivers)
		foreign_machines = {m["id"] for m in catalog["machines"] if m["id"] != "bally.paragon.1979"}
		self.assertEqual([], [m for m in foreign_machines if m in text])

	# ----------------------------------------------------------- solenoids --
	def test_printed_test_numbers_are_paired_by_the_rom(self) -> None:
		observed = self.summary["runtime"]["observations"]["physical_service_solenoid_to_public"]
		self.assertEqual({str(t): p for t, (p, _) in TEST_TO_PUBLIC.items()}, observed)
		for test, (public, device_id) in TEST_TO_PUBLIC.items():
			device = self.solenoids[public]
			self.assertEqual(device_id, device["id"], public)
			self.assertIn({"namespace": "manual.self-test", "value": str(test)}, device["aliases"], public)

	def test_the_sound_module_has_no_diagnostic_button(self) -> None:
		device = self.switches[-5]
		self.assertEqual("unused", device["availability"])
		self.assertNotIn("switch_type", device["physical"])
		self.assertIn("no processor and no button", device["physical"]["notes"])
		self.assertEqual(("not_applicable", "unused"), (device["spatial"]["status"], device["spatial"]["reason"]))
		self.assertLessEqual({"schematic.bally.paragon.1979", "pinmame.core.97aa922bf8e4"}, set(device["provenance"]["source_refs"]))
		source = next(row for row in self.definition["sources"] if row["id"] == "schematic.bally.paragon.1979")
		self.assertTrue(any(row["path"].endswith("/sound-module.md") for row in source["excerpts"]))

	def test_unused_and_missing_solenoid_addresses(self) -> None:
		self.assertEqual({3, 4, 5, 20}, {a for a, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertNotIn(16, self.solenoids)
		self.assertIn("power-on pulse", self.solenoids[20]["physical"]["notes"])
		seen = set(self.summary["runtime"]["observations"]["solenoid_addresses_seen"])
		self.assertEqual(set(), seen & {3, 4, 5})
		self.assertEqual(set(range(1, 16)) | set(range(17, 21)) | {46, 48}, set(self.solenoids))

	def test_gameplay_closures_fire_their_own_coils(self) -> None:
		notes = self.summary["runtime"]["observations"]["runs"]["gameplay-paragon"]["note"]
		for switch, coil in SWITCH_TO_COIL.items():
			self.assertIn(f"Fired by switch {switch}", self.solenoids[coil]["physical"]["notes"].replace("Fired by the ball resting on switch", "Fired by switch"), coil)
		self.assertIn("thumper bumpers 40, 39, 37 and 38 fired 11, 12, 1 and 13", notes)
		self.assertIn("saucers 31, 32 and 24 fired 8, 9 and 10", notes)
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"]}
		for switch, coil in SWITCH_TO_COIL.items():
			self.assertIn((self.switches[switch]["id"], self.solenoids[coil]["id"]), relationships)

	def test_flipper_outputs_drive_two_flippers_each(self) -> None:
		for address, side in ((46, "right"), (48, "left")):
			device = self.solenoids[address]
			self.assertEqual(f"device.{side}-flippers", device["id"])
			self.assertEqual(2, device["physical"]["quantity"])
			self.assertEqual(2, len(device["spatial"]["placements"]))
			self.assertEqual("validated", device["spatial"]["status"])
		self.assertIn("three flippers", self.solenoids[46]["physical"]["notes"])
		self.assertEqual("used", self.switches[82]["availability"])
		self.assertEqual("used", self.switches[84]["availability"])
		self.assertEqual("unused", self.switches[81]["availability"])
		self.assertEqual("unused", self.switches[83]["availability"])

	# ------------------------------------------------------------ switches --
	def test_switch_inventory(self) -> None:
		self.assertEqual(set(range(-7, -4)) | set(range(1, 49)) | {81, 82, 83, 84}, set(self.switches))
		self.assertEqual(UNUSED_SWITCHES | {81, 83}, {a for a, d in self.switches.items() if d["availability"] == "unused"})
		self.assertEqual(set(range(1, 33)), set(self.dips))
		for address, device in self.switches.items():
			if device["availability"] == "used":
				self.assertIs(False, device["normally_closed"], address)

	def test_parallel_contacts_have_one_placement_each(self) -> None:
		for address, quantity in {7: 3, 16: 2, 27: 2, 34: 3, 35: 2, 36: 2}.items():
			self.assertEqual(quantity, self.switches[address]["physical"]["quantity"], address)
		self.assertEqual(2, len(self.switches[27]["spatial"]["placements"]))
		self.assertEqual(3, len(self.switches[34]["spatial"]["placements"]))
		positions = curator.REGISTER["positions"]
		for address, side in ((35, "right"), (36, "left")):
			self.assertEqual(
				[(positions[f"{side}-slingshot.{end}"]["x"], positions[f"{side}-slingshot.{end}"]["y"]) for end in ("rear", "front")],
				[self.placement(self.switches[address], index) for index in (0, 1)], address,
			)
		tilt = self.switches[7]["spatial"]["placements"]
		self.assertEqual(["switch.tilt-panel-plumb-bob-and-ball-tilts.panel"], [item["id"] for item in tilt])
		self.assertIn("the other two contacts, which have no playfield position", self.switches[7]["physical"]["notes"])

	def test_switch_test_showed_every_address(self) -> None:
		note = self.summary["runtime"]["observations"]["runs"]["switch-test-paragon"]["note"]
		self.assertIn("public 1 to 40", note)

	def test_library_defaults_are_not_taken_as_names(self) -> None:
		self.assertEqual("switch.in-line-drop-target-c", self.switches[2]["id"])
		self.assertEqual("switch.coin-i-left", self.switches[10]["id"])
		self.assertEqual("switch.coin-ii-middle", self.switches[11]["id"])

	# ---------------------------------------------------------------- lamps --
	def test_sixty_lamps_all_used(self) -> None:
		self.assertEqual(LAMP_ADDRESSES, sorted(self.lamps))
		self.assertTrue(all(d["availability"] == "used" for d in self.lamps.values()))
		self.assertEqual(LAMP_ADDRESSES, self.summary["runtime"]["observations"]["lamp_addresses_seen"])

	def test_backbox_lamps(self) -> None:
		backbox = {a for a, d in self.lamps.items() if d["spatial"]["status"] == "not_applicable"}
		self.assertEqual(set(BACKBOX_LAMPS), backbox)
		for address, label in BACKBOX_LAMPS.items():
			self.assertEqual(label, self.lamps[address]["label"])
		self.assertEqual("Same player shoots again", self.lamps[43]["label"])
		self.assertEqual("playfield", self.lamps[43]["physical"]["location"])

	def test_table_b_pins_are_the_j2_playfield_lamps(self) -> None:
		j2 = {d["wiring"]["drive_connection"]: a for a, d in self.lamps.items() if d["wiring"]["drive_connection"].startswith("A5J2-") and a not in BACKBOX_LAMPS}
		self.assertEqual(TABLE_B, j2)

	def test_lamp_rows_run_in_their_printed_order(self) -> None:
		"""Cheap guards on the art identification: letter rows spell PARAGON left to right."""
		for row in ((9, 25, 41, 57, 10, 26, 42), (7, 23, 39, 55, 8, 24, 40)):
			xs = [self.placement(self.lamps[a])[0] for a in row]
			self.assertEqual(sorted(xs), xs, row)
		spinner_ys = [self.placement(self.lamps[a])[1] for a in (14, 30, 46, 62)]
		self.assertEqual(sorted(spinner_ys, reverse=True), spinner_ys)
		treasure = [self.placement(self.lamps[a])[1] for a in (53, 54, 56)]
		self.assertEqual(sorted(treasure, reverse=True), treasure)
		self.assertEqual({"1": 22, "2": 6, "33": 14}, self.summary["runtime"]["observations"]["switch_to_lamp"])

	# --------------------------------------------------------------- spatial --
	def test_placements_match_the_frozen_table_objects(self) -> None:
		objects = self.seed["objects"]
		for address, device in self.lamps.items():
			if address not in BACKBOX_LAMPS:
				self.assertEqual((objects[f"L{address}"]["x"], objects[f"L{address}"]["y"]), self.placement(device), address)
		for name, address in (("Bumper1", 37), ("Bumper2", 38), ("Bumper3", 39), ("Bumper4", 40), ("Drain", 8), ("sw33", 33)):
			self.assertEqual((objects[name]["x"], objects[name]["y"]), self.placement(self.switches[address]), address)
		for name, item in objects.items():
			self.assertAlmostEqual(item["raw_x"] / self.seed["bounds"]["right"], item["x"], places=5, msg=name)
			self.assertAlmostEqual(item["raw_y"] / self.seed["bounds"]["bottom"], item["y"], places=5, msg=name)

	def test_the_photographs_decide_what_figure_v_cannot(self) -> None:
		seed = load(CALLOUT_SEED)
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition))
		failing = {pid for pid, d in decisions["placements"].items() if not d["agrees"]}
		self.assertEqual({"switch.500-point-rebound.upper-rebound", "switch.right-slingshot.sensor"}, failing)
		self.assertEqual(failing, set(load(REPORT_JSON)["callout_check"]["beyond_limit"]))
		placed = {p["id"]: (d, p) for d in self.inputs + self.outputs for p in (d.get("spatial") or {}).get("placements", [])}
		self.assertEqual({"validated"}, {p["provenance"]["status"] for _, p in placed.values()})
		for pid in failing:
			device, item = placed[pid]
			self.assertTrue(any(ref.startswith("photo.") for ref in item["provenance"]["source_refs"]), pid)
			self.assertNotIn(curator.S_CALLOUTS, item["provenance"]["source_refs"])
			self.assertIn("the drawing therefore does not confirm", device["physical"]["notes"])

	def test_a_placement_only_the_drawing_could_confirm_needs_the_drawing(self) -> None:
		"""Without its photographs the upper rebound has nothing but a callout beyond the limit."""
		definition = curator._build_definition()
		decisions = drawing_callouts.apply_to_definition(definition, load(CALLOUT_SEED), curator.S_CALLOUTS)
		item = next(p for d in definition["inputs"] for p in (d.get("spatial") or {}).get("placements", []) if p["id"] == "switch.500-point-rebound.upper-rebound")
		item["provenance"]["source_refs"] = [curator.S_TABLE]
		with self.assertRaisesRegex(SystemExit, "neither the drawing nor a photograph"):
			curator.name_the_photographs(definition, decisions)

	# ------------------------------------------------------- photo register --
	def test_general_illumination_has_a_device_for_each_string(self) -> None:
		strings = {d["binding"]["device"]: d for d in self.outputs if d["binding"]["group"] == "physical.output.gi"}
		self.assertEqual({1: 27, 2: None, 3: None, 4: 3}, {number: d["physical"].get("quantity") for number, d in strings.items()})
		self.assertEqual({"gi"}, {d["kind"] for d in strings.values()})
		sockets = {key: item for key, item in curator.REGISTER["positions"].items() if key.startswith("gi.")}
		self.assertEqual(
			{key.replace("gi.", "gi.general-illumination."): (item["x"], item["y"]) for key, item in sockets.items()},
			{p["id"]: (p["x"], p["y"]) for p in strings[1]["spatial"]["placements"]},
		)
		self.assertEqual({"not_applicable"}, {strings[number]["spatial"]["status"] for number in (2, 3, 4)})
		self.assertEqual(set(sockets), set(load(REPORT_JSON)["general_illumination"]["socket_evidence"]))
		self.assertIn("The playfield string has 27 bulbs.", KNOWLEDGE_PATH.read_text(encoding="utf-8"))

	def test_every_socket_is_seen_on_a_photograph_that_checks_it(self) -> None:
		strings = next(d for d in self.outputs if d["id"] == "gi.general-illumination")
		placements = {p["id"].replace("gi.general-illumination.", "gi."): p["provenance"] for p in strings["spatial"]["placements"]}
		self.assertEqual(set(placements), set(curator.SOCKET_EVIDENCE))
		for name, seen in curator.SOCKET_EVIDENCE.items():
			self.assertTrue(seen, name)
			self.assertLessEqual({curator.PHOTO_SOURCES[page] for page in seen}, set(placements[name]["source_refs"]), name)
		for name, page in {"treasure-chamber-rear": "lit-rear-left", "waterfall-targets-rear": "lit-right", "waterfall-targets-front": "lit-right"}.items():
			self.assertEqual({page}, set(curator.SOCKET_EVIDENCE[f"gi.{name}"]))

	def test_a_hole_without_socket_evidence_is_not_validated(self) -> None:
		for name in ("gi.treasure-chamber-rear", "gi.waterfall-targets-front"):
			with self.subTest(name), mock.patch.dict(curator.SOCKET_EVIDENCE):
				del curator.SOCKET_EVIDENCE[name]
				definition = curator.build_definition()
				self.assertEqual(("partial", ["spatial_placement"]), (definition["coverage"]["status"], definition["coverage"]["missing"]))
		with mock.patch.dict(curator.SOCKET_EVIDENCE, {"gi.rear-left": {"lit-right": "a light nobody read"}}), self.assertRaisesRegex(SystemExit, "gi.rear-left: its socket evidence"):
			curator.build_definition()

	def test_each_light_belongs_to_the_nearest_lamp_hole(self) -> None:
		"""A light on the lit photographs says which hole is fitted only if no other hole lies as near."""
		sockets = {key: (item["x"], item["y"]) for key, item in curator.REGISTER["positions"].items() if key.startswith("gi.")}
		scan = self.photo["pages"]["table-playfield"]
		seen = 0
		for page in ("lit-rear-left", "lit-right"):
			seed = self.photo["pages"][page]
			fit = playfield_register.homography([
				(tuple(c["pixel"]), (scan["reads"][c["read"]]["pixel"][0] / scan["image"]["width"], scan["reads"][c["read"]]["pixel"][1] / scan["image"]["height"])) for c in seed["controls"]
			])
			for key, position in self.photo["positions"].items():
				for check in position["checks"]:
					if check.get("page") == page:
						point = playfield_register.project(fit, tuple(seed["reads"][check["read"]]["pixel"]))
						near = sorted((playfield_register.distance(point, at), name) for name, at in sockets.items())
						self.assertEqual(key, near[0][1])
						self.assertGreater(near[1][0], 3 * near[0][0], key)
						seen += 1
		self.assertEqual(9, seen)

	def test_the_back_box_bulbs_are_counted_on_two_photographs(self) -> None:
		seed = load(curator.BACK_BOX_SEED_PATH)
		self.assertEqual(30, curator.BACK_BOX_BULBS)
		self.assertEqual({5}, {sum(box["slots"] for box in boxes) for boxes in seed["caption_slots"].values()})
		strings = [d for d in self.outputs if d["id"] in ("gi.back-box-first", "gi.back-box-second")]
		self.assertEqual(2, len(strings))
		for device in strings:
			self.assertIn("together have 30 bulbs", device["physical"]["notes"])
			self.assertNotIn("quantity", device["physical"])
			self.assertLessEqual({curator.S_BOARD_BARE, curator.S_BOARD_FITTED}, set(device["provenance"]["source_refs"]))
		displaced, repeated, shifted = copy.deepcopy(seed), copy.deepcopy(seed), copy.deepcopy(seed)
		displaced["open_holes"][3]["fitted"][0] += 12
		repeated["open_holes"][3] = copy.deepcopy(repeated["open_holes"][4])
		shifted["open_holes"][3] = {side: [x + 1, y] for side, (x, y) in shifted["open_holes"][4].items()}
		for changed, reason in ((displaced, "back box: the hole"), (repeated, "back box: 30 hole pairs name only 29 different holes"), (shifted, "back box: two holes on the bare board lie 1.0 pixels apart")):
			with self.subTest(reason), tempfile.TemporaryDirectory() as temporary:
				path = Path(temporary) / "changed.json"
				path.write_text(json.dumps(changed), encoding="utf-8")
				with mock.patch.object(curator, "BACK_BOX_SEED_PATH", path), self.assertRaisesRegex(SystemExit, reason):
					curator.back_box_bulbs()

	def test_a_changed_controller_profile_is_not_cited(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			changed = Path(temporary) / "by35.json"
			changed.write_bytes(curator.PROFILE_PATH.read_bytes() + b"\n")
			with mock.patch.object(curator, "PROFILE_PATH", changed), self.assertRaisesRegex(SystemExit, "is not the revision this record cites"):
				curator.build_definition()

	def test_every_register_position_is_used(self) -> None:
		points = {(p["x"], p["y"]) for d in self.inputs + self.outputs for p in (d.get("spatial") or {}).get("placements", [])}
		for key, item in curator.REGISTER["positions"].items():
			objects = [check["object"] for check in self.photo["positions"][key]["checks"] if "object" in check]
			if key.startswith("gi.") or not (objects or key.startswith("spinner.")):
				self.assertIn((item["x"], item["y"]), points, key)
			for name in objects:
				self.assertTrue(key.startswith("gi.") or self.table_points[name] in points, key)
		self.assertLess(max(curator.spinner_offset()), self.photo["limit"])

	def test_every_position_is_enclosed_and_confirmed_on_a_photograph(self) -> None:
		for key, item in curator.REGISTER["positions"].items():
			self.assertTrue(item["enclosed"], key)
			seeded = self.photo["positions"][key]
			pages = {seeded["page"], *(check["page"] for check in seeded["checks"] if "page" in check)}
			self.assertGreaterEqual(len(pages - {"table-playfield"}), 1, key)

	def test_an_extrapolated_position_downgrades_the_record(self) -> None:
		register = copy.deepcopy(curator.REGISTER)
		register["positions"]["gi.rear-left"]["enclosed"] = False
		with mock.patch.object(curator, "REGISTER", register):
			definition = curator.build_definition()
		self.assertEqual(("partial", ["spatial_placement"]), (definition["coverage"]["status"], definition["coverage"]["missing"]))
		for key, message in (("lamp.14", "lamp.14"), ("rebound.upper", "rebound.upper"), ("spinner.left-post", "between its posts")):
			register = copy.deepcopy(curator.REGISTER)
			register["positions"][key]["enclosed"] = False
			with self.subTest(key), mock.patch.object(curator, "REGISTER", register), self.assertRaisesRegex(SystemExit, message):
				curator.build_definition()

	def test_the_photo_register_refuses_a_moved_read_and_a_missing_check(self) -> None:
		playfield_register.evaluate(self.photo, self.table_points)
		moved = copy.deepcopy(self.photo)
		position = moved["positions"]["lamp.14"]
		moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 200
		with self.assertRaisesRegex(ValueError, "lamp.14"):
			playfield_register.evaluate(moved, self.table_points)
		unchecked = copy.deepcopy(self.photo)
		unchecked["positions"]["tilt.panel"]["checks"] = []
		with self.assertRaisesRegex(ValueError, "tilt.panel"):
			playfield_register.evaluate(unchecked, self.table_points)
		few = copy.deepcopy(self.photo)
		few["pages"]["wired-whole"]["controls"] = few["pages"]["wired-whole"]["controls"][:5]
		with self.assertRaisesRegex(ValueError, "controls"):
			playfield_register.evaluate(few, self.table_points)

	def test_every_open_hole_of_the_bare_playfield_is_explained(self) -> None:
		holes = self.photo["open_holes"]
		self.assertEqual(39, len(holes))
		self.assertTrue(all(("position" in hole) != ("part" in hole) for hole in holes))
		drilled = {key for key in self.photo["positions"] if key.startswith("gi.") and not key.endswith("-thumper-bumper") and key != "gi.spinner-column"}
		self.assertEqual(drilled, {hole["position"] for hole in holes if hole.get("position", "").startswith("gi.")})
		moved = copy.deepcopy(self.photo)
		next(hole for hole in moved["open_holes"] if hole.get("position") == "gi.left-wall-rear")["position"] = "gi.left-wall-front"
		with self.assertRaisesRegex(ValueError, "gi.left-wall-front: the open hole"):
			playfield_register.evaluate(moved, self.table_points)

	def test_photograph_sources_carry_the_register_digests(self) -> None:
		sources = {s["id"]: s for s in self.definition["sources"] if s["id"].startswith(("photo.", "forum."))}
		self.assertEqual(set(curator.PHOTO_RECORDS), set(sources))
		for page, source_id in curator.PHOTO_SOURCES.items():
			self.assertEqual(self.photo["pages"][page]["image"]["sha256"], sources[source_id]["sha256"], page)

	def test_flipper_controls_are_within_the_limit(self) -> None:
		seed = load(CALLOUT_SEED)
		controls = seed["pages"]["figure-v-solenoids"]["controls"]
		offsets = drawing_callouts.leave_one_out([(tuple(c["pixel"]), tuple(c["xy"])) for c in controls])
		for control, offset in zip(controls, offsets):
			self.assertLess(offset, seed["limit"], control["object"])
			self.assertEqual((self.seed["objects"][control["object"]]["x"], self.seed["objects"][control["object"]]["y"]), tuple(control["xy"]))

	def test_spatial_report_matches_the_definition(self) -> None:
		report = load(REPORT_JSON)
		self.assertEqual("pinmame-spatial-audit", report["format"])
		self.assertEqual(file_digest(DEFINITION_PATH), report["definition_sha256"])
		ids = {d["id"] for d in self.inputs + self.outputs}
		for disclosure in report["projection_disclosures"]:
			self.assertTrue(set(disclosure["devices"]) <= ids, disclosure["devices"])
		self.assertEqual([], report["unplaced_physical_devices"])
		self.assertEqual([], report["unvalidated_placements"])

	# ----------------------------------------------------------- determinism --
	def test_curator_reproduces_the_artifacts(self) -> None:
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_paragon.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)

	def test_curator_detects_drift_in_an_isolated_copy(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			copies = {name: base / name for name in ("definition.json", "knowledge.md", "report.json", "report.md")}
			for name, source in zip(copies, (DEFINITION_PATH, KNOWLEDGE_PATH, REPORT_JSON, REPORT_MD)):
				copies[name].write_bytes(source.read_bytes())
			command = [
				sys.executable, "-B", str(ROOT / "tools" / "curate_paragon.py"), "--check",
				"--definition", str(copies["definition.json"]), "--knowledge", str(copies["knowledge.md"]),
				"--report-json", str(copies["report.json"]), "--report-md", str(copies["report.md"]),
			]
			untouched = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
			self.assertEqual(0, untouched.returncode, untouched.stderr)
			copies["definition.json"].write_bytes(copies["definition.json"].read_bytes().replace(b'"Paragon"', b'"Paragone"', 1))
			tampered = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
			self.assertNotEqual(0, tampered.returncode)
			self.assertIn("canonical content mismatch", tampered.stderr)

	def run_curator(self, base: Path, *arguments: str) -> tuple[int, str]:
		"""Run the curator with every output below ``base`` and return its exit code and errors."""
		command = ["curate", *arguments]
		for option, name in {"--knowledge": "k.md", "--report-json": "r.json", "--report-md": "r.md"}.items():
			if option not in arguments:
				command += [option, str(base / name)]
		with (
			mock.patch.object(curator, "PARTIAL_PATH", base / "partial.json"), mock.patch.object(curator, "AUTHOR_READY_DIR", base / "ready"), mock.patch.object(curator, "AUTHOR_READY_PATH", base / "ready" / "d.json"),
			mock.patch.object(sys, "argv", command), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as stderr,
		):
			return curator.main(), stderr.getvalue()

	def test_a_partial_build_touches_nothing(self) -> None:
		register = copy.deepcopy(curator.REGISTER)
		register["positions"]["gi.rear-left"]["enclosed"] = False
		for present in ("partial.json", "ready/d.json"):
			for mode in ("--check", "--regenerate"):
				with self.subTest(present=present, mode=mode), tempfile.TemporaryDirectory() as temporary, mock.patch.object(curator, "REGISTER", register):
					base = Path(temporary)
					(base / present).parent.mkdir(exist_ok=True)
					(base / present).write_bytes(b"{}\n")
					code, errors = self.run_curator(base, mode)
					self.assertEqual(2, code)
					self.assertIn("refusing: this build is partial (gi.general-illumination.rear-left)", errors)
					self.assertEqual([base / present], [path for path in base.rglob("*") if path.is_file()])
					self.assertEqual(b"{}\n", (base / present).read_bytes())

	def test_regeneration_neither_deletes_nor_overwrites_a_definition(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			(base / "partial.json").write_bytes(b"{}\n")
			code, errors = self.run_curator(base, "--regenerate")
			self.assertEqual((2, ["partial.json"]), (code, [path.name for path in base.iterdir()]))
			self.assertIn("a partial definition of the machine exists", errors)
			(base / "partial.json").unlink()
			self.assertEqual((0, ""), self.run_curator(base, "--regenerate"))
			self.assertEqual((0, ""), self.run_curator(base, "--check"))
			with mock.patch.object(Path, "write_bytes", side_effect=AssertionError("write")), mock.patch.object(curator, "write_bytes", side_effect=AssertionError("write")):
				self.assertEqual((0, ""), self.run_curator(base, "--regenerate"))
			(base / "ready" / "d.json").write_bytes(b"{}\n")
			code, errors = self.run_curator(base, "--regenerate")
			self.assertEqual(2, code)
			self.assertIn("refusing to overwrite", errors)
			self.assertEqual(b"{}\n", (base / "ready" / "d.json").read_bytes())
			for appears in (True, False):
				# The definition changes between the refusal check and the write: once it already existed, once it did not.
				(base / "ready" / "d.json").unlink()
				self.assertEqual((0, ""), self.run_curator(base, "--regenerate"))
				if appears:
					(base / "ready" / "d.json").unlink()

				def changed_meanwhile(*_: object) -> None:
					(base / "ready" / "d.json").write_bytes(b"{}\n")

				with self.subTest(appears=appears), mock.patch.object(curator, "output_refusal", side_effect=changed_meanwhile):
					code, errors = self.run_curator(base, "--regenerate")
					self.assertEqual(2, code)
					self.assertIn("changed during this run", errors)
					self.assertEqual(b"{}\n", (base / "ready" / "d.json").read_bytes())
			for arguments in (("--definition", str(base / "ready" / "other.json")), ("--definition", str(base / "partial.json")), ("--knowledge", str(base / "ready" / "k.md")), ("--report-md", str(base / "r.json"))):
				with self.subTest(arguments):
					code, errors = self.run_curator(base, "--regenerate", *arguments)
					self.assertEqual(2, code)
					self.assertIn("refusing", errors)

	def test_an_interrupted_write_leaves_no_definition(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			path = Path(temporary) / "ready" / "d.json"
			real = os.fdopen

			def disk_full(handle: int, mode: str) -> object:
				stream = real(handle, mode)
				write = stream.write

				class Full:
					def __enter__(self) -> "Full":
						return self

					def __exit__(self, *_: object) -> None:
						stream.close()

					def write(self, data: bytes) -> None:
						write(data[:8])
						raise OSError(28, "No space left on device")

				return Full()

			with mock.patch.object(curator.os, "fdopen", side_effect=disk_full), self.assertRaises(OSError):
				curator.create_definition(path, b"a complete definition")
			self.assertEqual([], list(path.parent.iterdir()))

			def appears(source: str, target: Path) -> None:
				Path(target).write_bytes(b"theirs")
				raise FileExistsError(target)

			with mock.patch.object(curator.os, "link", side_effect=appears):
				self.assertFalse(curator.create_definition(path, b"a complete definition"))
			self.assertEqual((["d.json"], b"theirs"), ([item.name for item in path.parent.iterdir()], path.read_bytes()))
			path.unlink()
			self.assertTrue(curator.create_definition(path, b"a complete definition"))
			self.assertFalse(curator.create_definition(path, b"another"))
			self.assertEqual((["d.json"], b"a complete definition"), ([item.name for item in path.parent.iterdir()], path.read_bytes()))

	def test_excerpts_are_attached_to_their_bytes(self) -> None:
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				self.assertEqual(excerpt["sha256"], file_digest(ROOT / excerpt["path"]), excerpt["id"])
				if "image" in excerpt:
					self.assertEqual(excerpt["image_sha256"], file_digest(ROOT / excerpt["image"]), excerpt["id"])

	# ------------------------------------------------- retained evidence roots --
	def test_runtime_summary_is_reachable_when_configured(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("evidence roots are not configured")
		runs = Path(root) / "paragon-1979" / "harness"
		for run in self.summary["runtime"]["raw_runs"]:
			directory, driver = run["retained_from"].split("/harness/")[1].rsplit("/", 1)[0].split("/")
			path = runs / directory / driver / "run.json"
			self.assertEqual(run["sha256"], file_digest(path), run["name"])
			if "scenario_path" in run:
				self.assertEqual(run["scenario_sha256"], file_digest(ROOT / run["scenario_path"]), run["name"])
		result = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools" / "paragon_runtime_summary.py"), "--runs", str(runs), "--check"],
			capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(0, result.returncode, result.stderr)
		from build_external_evidence_manifest import check_manifest

		self.assertEqual(self.summary["source"]["sha256"], check_manifest(runs, "paragon"))

	def test_table_geometry_is_reachable_when_configured(self) -> None:
		root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not root:
			self.skipTest("evidence roots are not configured")
		base = Path(root) / "bally" / "paragon-1979"
		vpx = base / "source" / "Paragon (Bally 1979).vpx"
		self.assertEqual(self.seed["table_sha256"], file_digest(vpx))
		result = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools" / "paragon_spatial_seed.py"), "--extracted", str(base / "extracted-vpxtool"), "--vpx", str(vpx), "--check"],
			capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(0, result.returncode, result.stderr)
		from build_external_evidence_manifest import check_manifest

		scan = self.photo["pages"]["table-playfield"]["image"]
		self.assertEqual(scan["sha256"], file_digest(Path(root) / scan["path"]))
		self.assertEqual(self.seed["extraction_manifest_sha256"], check_manifest(base / "extracted-vpxtool", "paragon"))
		for name, digest in {"Bally.vbs": "d3ff448412b07a97722f7c34ad36e4364955d09595c381133eb24eabfaf7c18c", "core.vbs": "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"}.items():
			self.assertEqual(digest, file_digest(base / "library" / name), name)

	def test_manuals_and_callout_renders_are_reachable_when_configured(self) -> None:
		root = os.environ.get("PINMAME_MANUALS_ROOT")
		if not root:
			self.skipTest("evidence roots are not configured")
		base = Path(root) / "by-machine" / "bally.paragon.1979"
		sources = {s["id"]: s for s in self.definition["sources"]}
		for source_id, name in (
			("manual.bally.paragon.1979", "Bally_1979_Paragon_Manual.pdf"),
			("schematic.bally.paragon.1979", "Bally_1979_Paragon_Schematic_Diagrams_paginated.pdf"),
			("ipdb.1755.kmiec-treasure-chamber", "Bally_1979_Paragon_Greg_Kmiec_Discusses_Treasure_Chamber_Design.pdf"),
			("ipdb.1755", "ipdb1755.html"),
		):
			self.assertEqual(sources[source_id]["sha256"], file_digest(base / name), name)
		for source_id, record in curator.PHOTO_RECORDS.items():
			self.assertEqual(sources[source_id]["sha256"], file_digest(base / record[2]), source_id)
		artifacts = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		checked = drawing_callouts.verify_retained(load(CALLOUT_SEED), ROOT, Path(root), Path(artifacts) if artifacts else None)
		self.assertGreaterEqual(checked, 2)
		if artifacts:
			from build_external_evidence_manifest import check_manifest

			retained = self.photo["retained_artifacts"]
			self.assertEqual(retained["manifest_sha256"], check_manifest(Path(artifacts) / retained["directory"], "paragon"))


if __name__ == "__main__":
	unittest.main()
