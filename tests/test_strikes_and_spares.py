"""Fail-closed tests for the Bally Strikes and Spares (1978) definition.

The printed solenoid numbers are the ROM's test order, the lamp functions come from this game's own
lamp sheets, and the lamp sockets were measured on photographs because the retained table draws its
inserts without bulbs. Each fact is asserted on its own, against the retained runtime summary where
the ROM decided it, so a regression names the fact that broke. Tests that need the external evidence
roots skip cleanly when those roots are not configured.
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
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_strikes_and_spares as curator  # noqa: E402
import drawing_callouts  # noqa: E402
import playfield_register  # noqa: E402

MACHINE_ID = "bally.strikes-and-spares.1978"
SLUG = "strikes-and-spares-1978"
DEFINITION_PATH = ROOT / "machines" / "author-ready" / "bally" / f"{SLUG}.json"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / f"{SLUG}.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / f"{SLUG}.md"
SUMMARY_PATH = ROOT / "evidence" / "runtime" / "by17" / f"{SLUG}-harness.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.md"
SEEDS = ROOT / "tools" / "seeds" / "bally"
SPATIAL_SEED = SEEDS / f"{SLUG}-spatial.json"
PHOTO_SEED = SEEDS / f"{SLUG}-photo-register.json"
CALLOUT_SEED = SEEDS / f"{SLUG}-callouts.json"
READINGS_SEED = SEEDS / f"{SLUG}-frame-readings.json"

# Printed solenoid self-test number -> (public address, device id), as paired by the ROM's own test.
TEST_TO_PUBLIC = {
	1: (7, "device.outhole-kicker"), 2: (6, "device.knocker"), 3: (8, "device.saucer-kicker"), 4: (2, "device.10-point-chime"),
	5: (3, "device.100-point-chime"), 6: (4, "device.1000-point-chime"), 7: (5, "device.extra-chime-10-000"), 8: (9, "device.left-thumper-bumper"),
	9: (10, "device.right-thumper-bumper"), 10: (11, "device.bottom-thumper-bumper"), 11: (12, "device.left-slingshot"), 12: (14, "device.right-slingshot"),
	13: (18, "device.coin-lockout-door"), 14: (19, "device.k1-relay-flipper-enable"),
}
SWITCH_TO_COIL = {37: 12, 36: 14, 39: 9, 40: 10, 38: 11, 32: 8, 8: 7}
# The lamp each lane, target or pin closure put out in play.
SWITCH_TO_LAMP = {
	1: 21, 2: 37, 3: 53, 17: 6, 18: 22, 19: 38, 20: 54, 21: 7, 22: 23, 23: 39, 24: 55, 26: 8, 27: 24, 28: 5, 29: 4, 30: 20, 31: 36, 33: 52,
}
CABINET_SWITCHES = {6, 9, 10, 11, 16}
UNUSED_SWITCHES = {-5, 15, *range(41, 49), 81, 83, 85, 86, 87, 88}
BACKBOX_LAMPS = {
	11: "Shoot again (back box)", 13: "Ball in play", 15: "1st player up", 27: "Match", 29: "High game to date",
	31: "2nd player up", 45: "Game over", 47: "3rd player up", 61: "Tilt", 63: "4th player up",
}
# The plug-connector sheet's panel plug: the A5 J2 pins routed on to the playfield, and their lamps.
PANEL_PLUG = {"A5J2-7": 62, "A5J2-6": 46, "A5J2-16": 14, "A5J2-20": 30}
LAMP_ADDRESSES = [n for n in range(1, 64) if n % 16 != 0]
ROM_ARCHIVES = {
	"stk_sprs": "c7d10f798682710715a35ab56b145cba60954b94bf55acd0c5c4c3aa4701715d",
	"stk_sprb": "fe07b8598f1870a442f7c1cb2ff11d61ab04cd58f6199d9d64697f93e7e8b87e",
}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def file_digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class StrikesAndSparesDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.summary = load(SUMMARY_PATH)
		cls.observations = cls.summary["runtime"]["observations"]
		cls.objects = load(SPATIAL_SEED)["objects"]
		cls.photo = load(PHOTO_SEED)
		cls.callouts = load(CALLOUT_SEED)
		cls.inputs = cls.definition["inputs"]
		cls.outputs = cls.definition["outputs"]
		cls.switches = {d["binding"]["device"]: d for d in cls.inputs if d["binding"]["group"] == "pinmame.input.switch"}
		cls.dips = {d["binding"]["device"]: d for d in cls.inputs if d["binding"]["group"] == "pinmame.input.dip"}
		cls.solenoids = {d["binding"]["device"]: d for d in cls.outputs if d["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {d["binding"]["device"]: d for d in cls.outputs if d["binding"]["group"] == "pinmame.output.lamp"}
		cls.sources = {s["id"]: s for s in cls.definition["sources"]}

	def points(self, device: dict) -> list[tuple[float, float]]:
		return [(item["x"], item["y"]) for item in device["spatial"]["placements"]]

	def table_point(self, name: str) -> tuple[float, float]:
		return self.objects[name]["x"], self.objects[name]["y"]

	def root(self, name: str) -> Path:
		value = os.environ.get(name)
		if not value:
			self.skipTest(f"{name} is not configured")
		return Path(value)

	# ------------------------------------------------------------- identity --
	def test_identity_and_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(
			(MACHINE_ID, "Strikes and Spares", "Bally", 1978, 2406, "GrleW-MYeod"),
			(machine["id"], machine["name"], machine["manufacturer"], machine["year"], machine["ipdb_id"], machine["opdb_id"]),
		)
		self.assertEqual({"platform": "pinmame.by17", "inversion_applied_by_emulator": True}, self.definition["controller"])
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse(PARTIAL_PATH.exists())
		(entry,) = [m for m in load(ROOT / "catalog" / "pinmame.json")["machines"] if m["id"] == MACHINE_ID]
		self.assertEqual(100, entry["completion_score"])
		self.assertIn("**author ready**", KNOWLEDGE_PATH.read_text(encoding="utf-8"))

	def test_drivers(self) -> None:
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"stk_sprs": "identical", "stk_sprb": "compatible", "stk_sprc": "compatible"}, {k: v["physical_compatibility"] for k, v in drivers.items()})
		self.assertEqual({None, "stk_sprs"}, {v.get("clone_of") for v in drivers.values()})
		self.assertEqual(["stk_sprb", "stk_sprs"], sorted(self.summary["driver_ids"]))
		self.assertIn("was not run", drivers["stk_sprc"]["variant_notes"])
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d["machine_id"] == MACHINE_ID})

	def test_displays(self) -> None:
		self.assertEqual(
			[(0, 2, 6), (1, 10, 6), (2, 18, 6), (3, 26, 6), (4, 35, 2), (5, 38, 2)],
			[(d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]],
		)

	def test_sources_are_dated_attributed_and_attached_to_their_bytes(self) -> None:
		for source in self.definition["sources"]:
			self.assertRegex(source.get("acquired_at", ""), r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", source["id"])
			for field in ("license", "attribution"):
				self.assertTrue(source.get(field), (source["id"], field))
		self.assertNotIn("L:", json.dumps(self.definition["sources"]))
		self.assertEqual(file_digest(SUMMARY_PATH), self.sources["runtime.strikes-and-spares.harness"]["sha256"])
		self.assertEqual(file_digest(CALLOUT_SEED), self.sources["drawing.strikes-and-spares.figure-v-callouts"]["sha256"])
		photographs = {i: s["sha256"] for i, s in self.sources.items() if i.startswith("photo.")}
		self.assertEqual({source: self.photo["pages"][page]["image"]["sha256"] for page, source in curator.PHOTO_SOURCES.items()}, {i: photographs[i] for i in curator.PHOTO_SOURCES.values()})
		self.assertEqual(set(photographs), {*curator.PHOTO_SOURCES.values(), curator.S_BARE, *curator.S_LIT})

	def test_excerpts_are_attached_to_their_bytes(self) -> None:
		excerpts = [e for s in self.definition["sources"] for e in s.get("excerpts", [])]
		for excerpt in excerpts:
			self.assertEqual(excerpt["sha256"], file_digest(ROOT / excerpt["path"]), excerpt["id"])
			self.assertTrue(excerpt["reviewed"], excerpt["id"])
			if "image" in excerpt:
				self.assertEqual(excerpt["image_sha256"], file_digest(ROOT / excerpt["image"]), excerpt["id"])
		self.assertEqual(sorted(p.name for p in (ROOT / curator.EXCERPT_DIR).glob("*.md")), sorted(Path(e["path"]).name for e in excerpts))
		self.assertEqual(sorted(p.name for p in (ROOT / curator.EXCERPT_DIR).glob("*.webp")), sorted(Path(e["image"]).name for e in excerpts if "image" in e))

	# ----------------------------------------------------------- solenoids --
	def test_printed_test_numbers_are_paired_by_the_rom(self) -> None:
		self.assertEqual({str(t): p for t, (p, _) in TEST_TO_PUBLIC.items()}, self.observations["physical_service_solenoid_to_public"])
		for test, (public, device_id) in TEST_TO_PUBLIC.items():
			device = self.solenoids[public]
			self.assertEqual((device_id, "used"), (device["id"], device["availability"]), public)
			self.assertIn({"namespace": "manual.self-test", "value": str(test)}, device["aliases"], public)

	def test_unused_and_missing_solenoid_addresses(self) -> None:
		self.assertEqual({1, 13, 15, 17, 20}, {a for a, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertEqual(set(range(1, 16)) | set(range(17, 21)) | set(range(45, 49)), set(self.solenoids))
		self.assertEqual({*range(2, 13), 14, 17, 18, 19, 20}, set(self.observations["solenoid_addresses_seen"]))
		for address in (17, 20):
			self.assertIn("after a slam", self.solenoids[address]["physical"]["notes"], address)

	def test_coil_connectors_follow_the_solenoid_driver_sheet(self) -> None:
		expected = {
			2: ("Q1", "A3J2-9"), 3: ("Q5", "A3J2-10"), 4: ("Q6", "A3J2-11"), 5: ("Q7", "A3J2-12"), 6: ("Q3", "A3J3-4"), 7: ("Q4", "A3J1-5"), 8: ("Q8", "A3J5-10"),
			9: ("Q13", "A3J5-12"), 10: ("Q14", "A3J5-11"), 11: ("Q9", "A3J5-9"), 12: ("Q10", "A3J5-15"), 14: ("Q11", "A3J5-14"), 18: ("Q19", "A3J2-8"),
		}
		self.assertEqual(expected, {a: (self.solenoids[a]["wiring"]["driver_transistor"], self.solenoids[a]["wiring"]["drive_connection"]) for a in expected})
		self.assertEqual("relay", self.solenoids[19]["kind"])

	def test_gameplay_closures_fire_their_own_coils(self) -> None:
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"]}
		gameplay: dict[int, set[int]] = {}
		for item in self.observations["named_action_observations"]:
			gameplay.setdefault(item.get("input_address"), set()).update(item["transitioned_solenoid_addresses"])
		for switch, coil in SWITCH_TO_COIL.items():
			self.assertIn((self.switches[switch]["id"], self.solenoids[coil]["id"]), relationships, switch)
			self.assertIn(coil, gameplay[switch], switch)
		self.assertEqual(len(SWITCH_TO_COIL) + 2, len(relationships))

	def test_flippers(self) -> None:
		for address, side in ((46, "right"), (48, "left")):
			self.assertEqual(f"device.{side}-flipper", self.solenoids[address]["id"])
			self.assertEqual([self.table_point(f"{side.title()}Flipper")], self.points(self.solenoids[address]))
			self.assertEqual("virtual", self.solenoids[address - 1]["kind"])
		self.assertEqual({82, 84}, {a for a in range(81, 89) if self.switches[a]["availability"] == "used"})

	# ------------------------------------------------------------ switches --
	def test_switch_inventory(self) -> None:
		profile = load(ROOT / "controllers" / "pinmame" / "by17.json")
		group = next(g for g in profile["groups"] if g["id"] == "pinmame.input.switch")
		declared: set[int] = set()
		for rule in group["address_rules"]:
			declared |= set(rule["values"]) if "values" in rule else set(range(rule["minimum"], rule["maximum"] + 1))
		self.assertEqual(declared, set(self.switches))
		self.assertEqual(UNUSED_SWITCHES, {a for a, d in self.switches.items() if d["availability"] == "unused"})
		self.assertEqual(set(range(1, 33)), set(self.dips))
		self.assertEqual({False}, {d["normally_closed"] for d in self.switches.values() if d["availability"] == "used"})
		self.assertEqual(CABINET_SWITCHES, {a for a, d in self.switches.items() if 0 < a < 49 and d["availability"] == "used" and d["spatial"]["status"] == "not_applicable"})
		self.assertEqual({7: 3, 16: 1, 36: 2, 37: 2}, {a: d["physical"]["quantity"] for a, d in self.switches.items() if "quantity" in d["physical"]})

	def test_the_panel_tilt_is_placed_on_the_playfield(self) -> None:
		position = curator.REGISTER["positions"]["switch.7"]
		tilt = self.switches[7]
		self.assertEqual([(position["x"], position["y"])], self.points(tilt))
		self.assertLess(position["x"], 0.2)
		self.assertGreater(position["y"], 0.75)
		self.assertLessEqual({"photo.strikes-and-spares.underside-pinside", "photo.strikes-and-spares.second-underside-pinside"}, set(tilt["spatial"]["placements"][0]["provenance"]["source_refs"]))
		for words in ("plumb bob", "ball tilt", "bottom of the playfield panel"):
			self.assertIn(words, tilt["physical"]["notes"])

	def test_the_factory_fits_one_slam_switch(self) -> None:
		notes = self.switches[16]["physical"]["notes"]
		for words in ("one factory-installed slam switch", "prints (2)", "CR11", "the optional one"):
			self.assertIn(words, notes)

	def test_what_alternates_and_what_advances_the_strike_value(self) -> None:
		probe = self.observations["runs"]["stk-sprs-award-probe"]["note"]
		for words in ("toggled lamp 58 alone", "the lit spinner (1,000)", "left lamp 25 lit"):
			self.assertIn(words, probe)
		self.assertIn("without moving the lane lamps", self.switches[38]["physical"]["notes"])
		self.assertIn("moves the alternating lane lamps", self.switches[25]["physical"]["notes"])
		for address in (39, 40):
			self.assertIn("alternates nothing", self.switches[address]["physical"]["notes"])
		self.assertIn("(13, 36, 37 and the unlit spinner 25)", self.lamps[58]["physical"]["notes"])
		self.assertIn("In the retained runs it did not: two visits in a row scored the lit 10,000", self.switches[32]["physical"]["notes"])
		for address in (9, 25, 41, 57, 10, 26):
			self.assertIn("the saucer scored it but left it lit", self.lamps[address]["physical"]["notes"])

	def test_the_runs_name_their_option_switches(self) -> None:
		template = self.summary["runtime"]["command_template"]
		self.assertIn("S20 (credit display) and S21 (match) on, the other thirty off", template)
		for text in (template, KNOWLEDGE_PATH.read_text(encoding="utf-8")):
			self.assertNotIn("option switch was off", text)

	def test_general_illumination_has_a_device_for_each_string(self) -> None:
		illumination = load(REPORT_JSON)["general_illumination"]
		sockets = illumination["sockets"]
		self.assertEqual({key for key in self.photo["positions"] if key.startswith("gi.")}, set(sockets))
		self.assertEqual((24, {"gi.left-bumper-cap", "gi.right-bumper-cap"}), (len(sockets), set(illumination["cap_bulbs"])))
		strings = {d["binding"]["device"]: d for d in self.outputs if d["binding"]["group"] == "physical.output.gi"}
		self.assertEqual({1: 26, 2: 11, 3: 14, 4: 3}, {number: d["physical"]["quantity"] for number, d in strings.items()})
		self.assertEqual({"gi"}, {d["kind"] for d in strings.values()})
		self.assertEqual(
			{key.replace("gi.", "gi.general-illumination."): (item["x"], item["y"]) for key, item in (*sockets.items(), *illumination["cap_bulbs"].items())},
			{p["id"]: (p["x"], p["y"]) for p in strings[1]["spatial"]["placements"]},
		)
		self.assertEqual({"not_applicable"}, {strings[number]["spatial"]["status"] for number in (2, 3, 4)})
		note = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		self.assertIn("The playfield has 26 of them.", note)
		self.assertIn("both glowing while the bottom bumper's controlled cap is dark", note)
		for key, item in (*sockets.items(), *illumination["cap_bulbs"].items()):
			self.assertIn(f"({item['x']:.3f}, {item['y']:.3f})", note, key)

	def test_the_bumper_switches_follow_the_manual_not_the_table(self) -> None:
		self.assertEqual(
			{38: "switch.bottom-thumper-bumper", 39: "switch.left-thumper-bumper", 40: "switch.right-thumper-bumper"},
			{a: self.switches[a]["id"] for a in (38, 39, 40)},
		)
		for address, name in {39: "Bumper1", 40: "Bumper2", 38: "Bumper3"}.items():
			self.assertEqual([self.table_point(name)], self.points(self.switches[address]), address)
			self.assertIn("which is a table defect", self.switches[address]["physical"]["notes"], address)
		(left_x, _), (right_x, _), (_, bottom_y) = (self.points(self.switches[a])[0] for a in (39, 40, 38))
		self.assertLess(left_x, right_x)
		self.assertGreater(bottom_y, self.points(self.switches[39])[0][1])

	def test_library_defaults_are_not_taken_as_names(self) -> None:
		self.assertEqual("switch.top-c-rollover-lane", self.switches[2]["id"])
		self.assertEqual(("switch.coin-i-left", "switch.coin-ii-middle"), (self.switches[10]["id"], self.switches[11]["id"]))

	def test_closures_put_out_their_own_lamps(self) -> None:
		self.assertEqual({str(k): v for k, v in SWITCH_TO_LAMP.items()}, self.observations["switch_to_lamp"])
		for switch, lamp in SWITCH_TO_LAMP.items():
			self.assertIn(f"({lamp})", self.switches[switch]["physical"]["notes"], switch)
		for pin, (switch, lamp) in enumerate(((17, 6), (18, 22), (19, 38), (20, 54), (21, 7), (22, 23), (23, 39), (24, 55), (26, 8), (27, 24)), start=1):
			self.assertEqual((f"Pin {pin}", f"Pin {pin}"), (self.switches[switch]["label"], self.lamps[lamp]["label"]))

	# ---------------------------------------------------------------- lamps --
	def test_sixty_lamps_all_used(self) -> None:
		self.assertEqual(LAMP_ADDRESSES, sorted(self.lamps))
		self.assertEqual({"used"}, {d["availability"] for d in self.lamps.values()})
		self.assertEqual(LAMP_ADDRESSES, self.observations["lamp_addresses_seen"])
		self.assertEqual(BACKBOX_LAMPS, {a: d["label"] for a, d in self.lamps.items() if d["spatial"]["status"] == "not_applicable"})
		self.assertEqual(len(LAMP_ADDRESSES), len({d["wiring"]["drive_connection"] for d in self.lamps.values()}))
		self.assertEqual(len(LAMP_ADDRESSES), len({d["wiring"]["driver_transistor"] for d in self.lamps.values()}))
		j2 = {d["wiring"]["drive_connection"]: a for a, d in self.lamps.items() if d["wiring"]["drive_connection"].startswith("A5J2-") and a not in BACKBOX_LAMPS}
		self.assertEqual(PANEL_PLUG, j2)

	def test_lamp_functions_match_the_excerpted_driver_sheet(self) -> None:
		text = (ROOT / curator.EXCERPT_DIR / "schematic-lamp-driver.md").read_text(encoding="utf-8")
		for address, lamp in self.lamps.items():
			row = re.search(rf"^\| {address} \| (Q\d+) \| (J\d-\d+) \| (.+) \|$", text, re.M)
			self.assertEqual((lamp["wiring"]["driver_transistor"], lamp["wiring"]["drive_connection"]), (row.group(1), "A5" + row.group(2)), address)
			self.assertIn(f'printed "{row.group(3)}" on the lamp driver sheet', lamp["physical"]["notes"], address)

	def test_the_table_s_swapped_r_and_e_lights_are_not_followed(self) -> None:
		(r,), (e,) = self.points(self.lamps[4]), self.points(self.lamps[5])
		self.assertLess(r[1], e[1])
		self.assertLess(playfield_register.distance(r, self.table_point("l5")), 0.03)
		self.assertLess(playfield_register.distance(e, self.table_point("l4")), 0.03)

	# --------------------------------------------------------------- spatial --
	def test_every_placement_is_validated_and_checked(self) -> None:
		placed = {p["id"]: p for d in self.inputs + self.outputs for p in d["spatial"].get("placements", [])}
		self.assertEqual({"validated"}, {p["provenance"]["status"] for p in placed.values()})
		by_photo = {i for i, p in placed.items() if any(s.startswith("photo.") for s in p["provenance"]["source_refs"])}
		by_callout = {i for i, p in placed.items() if "drawing.strikes-and-spares.figure-v-callouts" in p["provenance"]["source_refs"]}
		self.assertEqual(set(placed), by_photo | by_callout)
		# The outhole lies beyond the underside photograph's controls, so it rests on Figure V as well.
		outhole = {"switch.outhole.sensor", "device.outhole-kicker.effect"}
		self.assertEqual((set(self.callouts["checks"]) - by_photo) | outhole | {"lamp.bottom-thumper-bumper.emitter", "gi.general-illumination.right-bumper-cap"}, by_callout)
		decisions = drawing_callouts.evaluate(self.callouts, {i: (placed[i]["x"], placed[i]["y"]) for i in self.callouts["checks"]})["placements"]
		self.assertEqual({True}, {d["agrees"] for d in decisions.values()})

	def test_only_a_bulb_light_places_a_lamp_from_the_table(self) -> None:
		self.assertEqual([self.table_point("L42")], self.points(self.lamps[42]))
		self.assertTrue(self.objects["L42"]["is_bulb_light"] and self.objects["L42"]["show_bulb_mesh"])
		for address, lamp in self.lamps.items():
			if address not in BACKBOX_LAMPS and address != 42:
				position = curator.REGISTER["positions"][f"lamp.{address}"]
				self.assertEqual([(position["x"], position["y"])], self.points(lamp), address)

	def test_the_photo_register_refuses_a_moved_read_and_a_missing_check(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		playfield_register.evaluate(self.photo, points)
		moved = copy.deepcopy(self.photo)
		position = moved["positions"]["lamp.6"]
		moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 200
		with self.assertRaisesRegex(ValueError, "lamp.6"):
			playfield_register.evaluate(moved, points)
		unchecked = copy.deepcopy(self.photo)
		unchecked["positions"]["lamp.6"]["checks"] = []
		with self.assertRaisesRegex(ValueError, "lamp.6"):
			playfield_register.evaluate(unchecked, points)
		few = copy.deepcopy(self.photo)
		few["pages"]["pinside-underside-5"]["controls"] = few["pages"]["pinside-underside-5"]["controls"][:5]
		with self.assertRaisesRegex(ValueError, "controls"):
			playfield_register.evaluate(few, points)

	def test_the_photo_register_refuses_a_check_that_is_not_independent(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		position = self.photo["positions"]["lamp.6"]
		cases = {
			"its own read": ([{"page": position["page"], "read": position["read"]}], "is not independent"),
			"a table object alone": ([{"object": "sw17"}], "do not confirm"),
		}
		for name, (checks, message) in cases.items():
			seed = copy.deepcopy(self.photo)
			seed["positions"]["lamp.6"]["checks"] = checks
			with self.subTest(name), self.assertRaisesRegex(ValueError, f"lamp.6: .*{message}"):
				playfield_register.evaluate(seed, points)

	def test_the_same_photograph_under_another_name_checks_nothing(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		seed = copy.deepcopy(self.photo)
		position = seed["positions"]["lamp.6"]
		seed["pages"]["copy"] = copy.deepcopy(seed["pages"][position["page"]])
		position["checks"] = [{"page": "copy", "read": position["read"]}]
		with self.assertRaisesRegex(ValueError, "lamp.6: its check .* is not independent"):
			playfield_register.evaluate(seed, points)
		seed["pages"]["copy"]["image"]["sha256"] = seed["pages"]["copy"]["image"]["sha256"].upper()
		with self.assertRaisesRegex(ValueError, "copy: the image digest is not a lower-case SHA-256"):
			playfield_register.evaluate(seed, points)

	def test_a_control_at_a_position_takes_no_share_in_it(self) -> None:
		"""Neither the measurement nor its check may rest on a calibration point at the same part, under any name."""
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		for name in ("lamp.43", "gi.top-lane-2", "outhole"):
			honest = playfield_register.evaluate(self.photo, points)["positions"][name]
			seed = copy.deepcopy(self.photo)
			underside = seed["pages"]["pinside-underside-8"]
			item = seed["positions"][name]
			read = item["read"] if item["page"] == "pinside-underside-8" else item["checks"][0]["read"]
			for shift in (0.004, 0.008):
				points[f"decoy-{shift}"] = (honest["x"] + shift, honest["y"] - shift)
				underside["controls"].append({"feature": "a decoy at the same part", "object": f"decoy-{shift}", "pixel": underside["reads"][read]["pixel"]})
			with self.subTest(name):
				self.assertEqual(honest, playfield_register.evaluate(seed, points)["positions"][name])

	def test_every_position_a_device_uses_is_enclosed_by_controls(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		positions = curator.REGISTER["positions"]
		self.assertEqual(["outhole"], [key for key, item in positions.items() if not item["enclosed"]])
		self.assertEqual("observed", curator.measured("device.outhole-kicker.effect", "effect", "outhole")["provenance"]["status"])
		self.assertEqual("validated", curator.measured("lamp.same-player-shoots-again.emitter", "emitter", "lamp.43")["provenance"]["status"])
		# Without the controls in front of it the lamp nearest the apron is an extrapolation too, which the register does not validate.
		seed = copy.deepcopy(self.photo)
		for page in seed["pages"].values():
			page["controls"] = [c for c in page.get("controls", []) if "page" not in c or self.photo["pages"][c["page"]]["reads"][c["read"]]["pixel"][1] < 1800]
		register = playfield_register.evaluate(seed, points)
		with mock.patch.object(curator, "REGISTER", register):
			self.assertEqual("observed", curator.measured("lamp.same-player-shoots-again.emitter", "emitter", "lamp.43")["provenance"]["status"])
		self.assertTrue(playfield_register.inside((0.5, 0.5), playfield_register.hull([(0, 0), (1, 0), (1, 1), (0, 1), (0.4, 0.4)])))
		self.assertFalse(playfield_register.inside((1.1, 0.5), playfield_register.hull([(0, 0), (1, 0), (1, 1), (0, 1), (0.4, 0.4)])))

	def test_a_like_reference_may_not_lead_back_to_the_measurement(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		position = self.photo["positions"]["lamp.58"]
		check = next(item for item in position["checks"] if "like" in item)
		twin = copy.deepcopy(self.photo)
		twin["positions"]["twin"] = {"page": position["page"], "read": position["read"], "checks": position["checks"]}
		cases = {
			"itself": (self.photo, {"lamp.58": check["read"]}),
			"its pixel under another name": (twin, {"twin": next(iter(check["like"].values()))}),
			"the checking read": (self.photo, {next(iter(check["like"])): check["read"]}),
		}
		for name, (source, like) in cases.items():
			seed = copy.deepcopy(source)
			seed["positions"]["lamp.58"]["checks"] = [{**check, "like": like}]
			with self.subTest(name), self.assertRaisesRegex(ValueError, "lamp.58: its check .* is not independent"):
				playfield_register.evaluate(seed, points)

	def test_every_open_hole_of_the_bare_playfield_is_explained(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		holes = self.photo["open_holes"]
		self.assertTrue(all(("position" in hole) != ("part" in hole) for hole in holes))
		self.assertEqual(
			{key for key in self.photo["positions"] if key.startswith("gi.") and not key.endswith("-target")},
			{hole["position"] for hole in holes if hole.get("position", "").startswith("gi.")},
		)
		moved = copy.deepcopy(self.photo)
		next(hole for hole in moved["open_holes"] if hole.get("position") == "gi.right-bumper-side")["position"] = "gi.right-edge-1"
		with self.assertRaisesRegex(ValueError, "gi.right-edge-1: the open hole"):
			playfield_register.evaluate(moved, points)

	def test_no_figure_v_check_relies_on_its_own_assembly(self) -> None:
		features = [control["feature"] for control in self.callouts["pages"]["figure-v"]["controls"]]
		self.assertEqual([], [feature for feature in features if "bumper" in feature])
		held_out = {item["placement"]: item for item in load(REPORT_JSON)["callout_held_out_assemblies"]}
		slots = {self.switches[address]["spatial"]["placements"][0]["id"] for address in (1, 2, 3, 4, 5, 34, 35)}
		self.assertEqual(slots, {key for key, item in held_out.items() if item["without_controls"]})
		for part in ("outhole", "right-thumper-bumper", "bottom-thumper-bumper"):
			coil = f"device.{part}-kicker.effect" if part == "outhole" else f"device.{part}.effect"
			self.assertEqual([f"switch.{part}.sensor"], held_out[coil]["without_placements"])
		# These two assemblies need their own second callout to pass, so Figure V confirms neither.
		for key in ("switch.saucer.sensor", "device.saucer-kicker.effect", "switch.left-thumper-bumper.sensor", "device.left-thumper-bumper.effect"):
			self.assertNotIn(key, self.callouts["checks"])
			self.assertIn(key, self.callouts["excluded_checks"])
		seed = copy.deepcopy(curator.CALLOUT_SEED)
		seed["checks"].update({"switch.saucer.sensor": {"label": "32", "page": "figure-v"}, "device.saucer-kicker.effect": {"label": "SOL 03", "page": "figure-v"}})
		with self.assertRaisesRegex(SystemExit, "saucer.*own assembly"):
			curator.held_out_assemblies(self.definition, seed)

	def test_a_homography_is_recovered_from_its_own_projection(self) -> None:
		pixels = [(0.0, 0.0), (900.0, 40.0), (870.0, 1500.0), (30.0, 1420.0), (450.0, 700.0), (200.0, 1100.0)]
		truth = lambda p: ((0.001 * p[0] + 0.0001 * p[1] + 0.02) / (1 + 0.0002 * p[1]), (0.00005 * p[0] + 0.0008 * p[1] + 0.03) / (1 + 0.0002 * p[1]))
		transform = playfield_register.homography([(p, truth(p)) for p in pixels])
		for pixel in (*pixels, (600.0, 300.0)):
			self.assertLess(playfield_register.distance(truth(pixel), playfield_register.project(transform, pixel)), 1e-9)

	def test_an_unconfirmed_placement_downgrades_the_record(self) -> None:
		seed = copy.deepcopy(curator.CALLOUT_SEED)
		del seed["checks"]["switch.spinner.sensor"]
		with mock.patch.object(curator, "CALLOUT_SEED", seed), mock.patch.object(curator, "LAMP_CALLOUT_SEED", {**curator.LAMP_CALLOUT_SEED, "checks": {k: v for k, v in curator.LAMP_CALLOUT_SEED["checks"].items() if k != "switch.spinner.sensor"}}):
			definition, _, _ = curator.build_definition()
		self.assertEqual(("partial", ["spatial_placement"]), (definition["coverage"]["status"], definition["coverage"]["missing"]))
		self.assertEqual(["switch.spinner.sensor"], curator.unvalidated(definition))

	def test_an_illumination_socket_outside_the_controls_downgrades_the_record(self) -> None:
		register = copy.deepcopy(curator.REGISTER)
		register["positions"]["gi.rear-left-1"]["enclosed"] = False
		with mock.patch.object(curator, "REGISTER", register):
			definition, _, _ = curator.build_definition()
		self.assertEqual(("partial", ["spatial_placement"]), (definition["coverage"]["status"], definition["coverage"]["missing"]))
		self.assertEqual(["gi.general-illumination.rear-left-1"], curator.unvalidated(definition))

	def test_spatial_report_matches_the_definition(self) -> None:
		report = load(REPORT_JSON)
		self.assertEqual("pinmame-spatial-audit", report["format"])
		self.assertEqual(file_digest(DEFINITION_PATH), report["definition_sha256"])
		self.assertEqual([], report["unresolved"])
		self.assertEqual({"validated": report["placement_count"]}, report["placement_status_counts"])
		ids = {d["id"] for d in self.inputs + self.outputs}
		for projection in report["projections"]:
			self.assertLessEqual(set(projection["devices"]), ids)

	# ----------------------------------------------------------- determinism --
	def test_curator_reproduces_the_artifacts_and_detects_drift(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			copies = {name: base / name for name in ("definition.json", "knowledge.md", "report.json", "report.md")}
			for name, source in zip(copies, (DEFINITION_PATH, KNOWLEDGE_PATH, REPORT_JSON, REPORT_MD)):
				copies[name].write_bytes(source.read_bytes())
			tool = [sys.executable, "-B", str(ROOT / "tools" / "curate_strikes_and_spares.py"), "--check"]
			copied = [*tool, "--definition", str(copies["definition.json"]), "--knowledge", str(copies["knowledge.md"]), "--report-json", str(copies["report.json"]), "--report-md", str(copies["report.md"])]
			for command in (tool, copied):
				result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
				self.assertEqual(0, result.returncode, result.stderr)
			original = copies["definition.json"].read_bytes()
			self.assertIn(b'"Strikes and Spares"', original)
			copies["definition.json"].write_bytes(original.replace(b'"Strikes and Spares"', b'"Strikes and Spare"', 1))
			tampered = subprocess.run(copied, capture_output=True, text=True, encoding="utf-8")
			self.assertNotEqual(0, tampered.returncode)
			self.assertIn("canonical content mismatch", tampered.stderr)

	def test_regeneration_never_replaces_a_changed_author_ready_definition(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			target = base / "author-ready" / "bally" / f"{SLUG}.json"
			target.parent.mkdir(parents=True)
			target.write_bytes(b"{}\n")
			arguments = ["curate", "--regenerate", "--knowledge", str(base / "k.md"), "--report-json", str(base / "r.json"), "--report-md", str(base / "r.md")]
			with (
				mock.patch.object(curator, "AUTHOR_READY_DIR", base / "author-ready"), mock.patch.object(curator, "AUTHOR_READY_PATH", target),
				mock.patch.object(curator, "PARTIAL_PATH", base / "partial.json"), mock.patch.object(sys, "argv", arguments),
				contextlib.redirect_stderr(io.StringIO()) as stderr,
			):
				self.assertEqual(2, curator.main())
			self.assertIn("refusing to overwrite", stderr.getvalue())
			self.assertEqual(b"{}\n", target.read_bytes())
			self.assertEqual(["author-ready"], [p.name for p in base.iterdir()])

	def test_the_output_paths_may_not_meet(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			target = base / "author-ready" / "bally" / f"{SLUG}.json"
			free = {"--knowledge": base / "k.md", "--report-json": base / "r.json", "--report-md": base / "r.md"}
			cases = {
				"the definition": {**free, "--knowledge": target},
				"each other": {**free, "--report-md": base / "sub" / ".." / "k.md"},
				"the retired partial definition": {**free, "--report-json": base / "partial.json"},
				"another author-ready file": {**free, "--report-json": base / "author-ready" / "bally" / "other.json"},
			}
			for name, paths in cases.items():
				arguments = ["curate", "--regenerate", *(str(item) for pair in paths.items() for item in pair)]
				with (
					self.subTest(name), mock.patch.object(curator, "AUTHOR_READY_DIR", base / "author-ready"), mock.patch.object(curator, "AUTHOR_READY_PATH", target),
					mock.patch.object(curator, "PARTIAL_PATH", base / "partial.json"), mock.patch.object(sys, "argv", arguments), contextlib.redirect_stderr(io.StringIO()) as stderr,
				):
					self.assertEqual(2, curator.main())
					self.assertIn("refusing", stderr.getvalue())
					self.assertEqual([], list(base.iterdir()))

	def run_curator(self, base: Path, mode: str = "--regenerate") -> tuple[int, str]:
		"""Run the curator with every output below ``base`` and return its exit code and errors."""
		arguments = ["curate", mode, "--knowledge", str(base / "k.md"), "--report-json", str(base / "r.json"), "--report-md", str(base / "r.md")]
		with (
			mock.patch.object(curator, "PARTIAL_PATH", base / "partial.json"), mock.patch.object(curator, "AUTHOR_READY_DIR", base / "ready"), mock.patch.object(curator, "AUTHOR_READY_PATH", base / "ready" / "d.json"),
			mock.patch.object(sys, "argv", arguments), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as stderr,
		):
			return curator.main(), stderr.getvalue()

	def test_regeneration_never_deletes_a_partial_definition(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			(base / "partial.json").write_bytes(b"{}\n")
			for mode in ("--check", "--regenerate"):
				code, errors = self.run_curator(base, mode)
				self.assertEqual(2, code, mode)
				self.assertIn("a partial definition of the machine exists", errors)
				self.assertEqual(["partial.json"], [path.name for path in base.iterdir()])
			(base / "partial.json").unlink()
			self.assertEqual((0, ""), self.run_curator(base))
			self.assertEqual((0, ""), self.run_curator(base, "--check"))

	def test_a_partial_definition_also_stops_a_run_on_a_copy(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			(base / "partial.json").write_bytes(b"{}\n")
			(base / "copy.json").write_bytes(DEFINITION_PATH.read_bytes())
			for mode in ("--check", "--regenerate"):
				with (
					mock.patch.object(curator, "PARTIAL_PATH", base / "partial.json"), mock.patch.object(sys, "argv", ["curate", mode, "--definition", str(base / "copy.json")]),
					mock.patch.object(curator, "write_bytes") as writer, contextlib.redirect_stderr(io.StringIO()) as stderr,
				):
					self.assertEqual(2, curator.main(), mode)
				self.assertIn("a partial definition of the machine exists", stderr.getvalue())
				writer.assert_not_called()

	def test_an_interrupted_regeneration_keeps_the_definition(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			self.assertEqual((0, ""), self.run_curator(base))
			before = {path: path.read_bytes() for path in base.rglob("*") if path.is_file()}
			# Unchanged outputs are not opened for writing at all.
			with mock.patch("os.replace", side_effect=OSError("interrupted")):
				self.assertEqual((0, ""), self.run_curator(base))
				(base / "k.md").write_bytes(b"stale\n")
				with self.assertRaisesRegex(OSError, "interrupted"):
					self.run_curator(base)
			self.assertEqual({**before, base / "k.md": b"stale\n"}, {path: path.read_bytes() for path in base.rglob("*") if path.is_file()})
			self.assertEqual((0, ""), self.run_curator(base))
			self.assertEqual(before, {path: path.read_bytes() for path in base.rglob("*") if path.is_file()})

	def test_a_partial_build_names_its_open_placements_and_writes_nothing(self) -> None:
		register = copy.deepcopy(curator.REGISTER)
		register["positions"]["gi.rear-left-1"]["enclosed"] = False
		for present in ("partial.json", "ready/d.json"):
			for mode in ("--check", "--regenerate"):
				with self.subTest(present=present, mode=mode), tempfile.TemporaryDirectory() as temporary, mock.patch.object(curator, "REGISTER", register):
					base = Path(temporary)
					(base / present).parent.mkdir(exist_ok=True)
					(base / present).write_bytes(b"{}\n")
					code, errors = self.run_curator(base, mode)
					self.assertEqual(2, code)
					self.assertIn("refusing: this build is partial (gi.general-illumination.rear-left-1)", errors)
					self.assertEqual([base / present], [path for path in base.rglob("*") if path.is_file()])
					self.assertEqual(b"{}\n", (base / present).read_bytes())

	def test_the_definition_may_not_be_written_to_the_retired_partial_path(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			arguments = ["curate", "--regenerate", "--definition", str(base / "partial.json"), "--knowledge", str(base / "k.md"), "--report-json", str(base / "r.json"), "--report-md", str(base / "r.md")]
			with mock.patch.object(curator, "PARTIAL_PATH", base / "partial.json"), mock.patch.object(sys, "argv", arguments), contextlib.redirect_stderr(io.StringIO()) as stderr:
				self.assertEqual(2, curator.main())
			self.assertIn("retired partial definition", stderr.getvalue())
			self.assertEqual([], list(base.iterdir()))

	def test_pinned_frame_readings_are_named_by_the_summary(self) -> None:
		self.assertIn(file_digest(READINGS_SEED), self.summary["runtime"]["command_template"])
		self.assertEqual(ROM_ARCHIVES["stk_sprs"], self.summary["runtime"]["rom_archive_sha256"])
		self.assertIn(ROM_ARCHIVES["stk_sprb"], self.summary["runtime"]["command_template"])
		for run in self.summary["runtime"]["raw_runs"]:
			self.assertEqual(run["scenario_sha256"], file_digest(ROOT / run["scenario_path"]), run["name"])

	# ------------------------------------------------- retained evidence roots --
	def test_runtime_summary_is_rebuilt_from_the_retained_runs(self) -> None:
		runs = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / SLUG / "runs"
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "strikes_and_spares_runtime_summary.py"), "--runs", str(runs), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)
		from build_external_evidence_manifest import check_manifest

		self.assertEqual(self.summary["source"]["sha256"], check_manifest(runs, "stk_sprs"))

	def test_the_lamp_test_is_read_from_the_events_between_the_presses(self) -> None:
		import strikes_and_spares_runtime_summary as runtime

		run = load(self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "strikes-and-spares-1978" / "runs" / "stk_sprs-solenoid-test.json")
		runtime.verify_lamp_test(run)
		second = next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e.get("step") == runtime.labelled(run, "self-test button press 2")["step"])
		run["events"] = [e for e in run["events"] if not (e["event"] == "lamp" and e["number"] in (11, 43))]
		run["events"] += [{"event": "lamp", "number": number, "state": 1, "time_s": second + 1} for number in (11, 43)]
		with self.assertRaisesRegex(SystemExit, "did not blink"):
			runtime.verify_lamp_test(run)
		# Repeated reports of one state are not blinks.
		run = load(self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "strikes-and-spares-1978" / "runs" / "stk_sprs-solenoid-test.json")
		for index, event in enumerate(e for e in run["events"] if e["event"] == "lamp" and e["number"] == 1 and e["time_s"] < second):
			event["state"] = int(index < 5)
		with self.assertRaisesRegex(SystemExit, "a lamp did not blink"):
			runtime.verify_lamp_test(run)
		# Neither are alternating values that are no lamp state.
		for index, event in enumerate(e for e in run["events"] if e["event"] == "lamp" and e["number"] == 1 and e["time_s"] < second):
			event["state"] = 2 + index % 2
		with self.assertRaisesRegex(SystemExit, "a lamp did not blink"):
			runtime.verify_lamp_test(run)

	def test_the_version_display_ends_when_the_start_clears_it(self) -> None:
		import strikes_and_spares_runtime_summary as runtime

		runs = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "strikes-and-spares-1978" / "runs"
		run = load(runs / "stk_sprb-gameplay.json")
		runtime.verify_version_display("stk_sprb-gameplay", run, True)
		with self.assertRaisesRegex(SystemExit, "before the start differs"):
			runtime.verify_version_display("stk_sprb-gameplay", run, False)
		start = next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == 6)
		(version, *_), (blank, *_) = ([e for e in runtime.display_events(run) if runtime.decode(e["segments"]).strip() == text] for text in ("02", ""))
		late = [e for e in runtime.display_events(run) if e["time_s"] >= start]
		for stuck, message in ((late, "did not clear"), (late[-1:], "returned after the start")):
			changed = copy.deepcopy(run)
			times = {e["time_s"] for e in stuck}
			for event in runtime.display_events(changed):
				if event["time_s"] in times:
					event["segments"] = copy.deepcopy(version["segments"])
			with self.subTest(message), self.assertRaisesRegex(SystemExit, message):
				runtime.verify_version_display("stk_sprb-gameplay", changed, True)
		# A reading replaced at its own timestamp was never shown, and one between the blank and 00 counts.
		coin = next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == 10)
		zero = next(e for e in late if runtime.decode(e["segments"]).strip() == "00")
		cleared = next(e for e in late if not runtime.decode(e["segments"]).strip())
		insertions = [([e for e in runtime.display_events(run) if coin <= e["time_s"] < start and runtime.decode(e["segments"]).strip() == "02"], zero, "before the start differs"), ([cleared], version, "returned after the start"), ([cleared], next(e for e in runtime.display_events(run) if runtime.decode(e["segments"]).strip() == "08"), "did not start at 00")]
		for targets, reading, message in insertions:
			changed = copy.deepcopy(run)
			self.assertTrue(targets)
			for target in targets:
				changed["events"].insert(changed["events"].index(target) + 1, {**copy.deepcopy(target), "segments": copy.deepcopy(reading["segments"])})
			if message == "returned after the start":
				changed["events"][changed["events"].index(target) + 1]["time_s"] += 0.01
			with self.subTest(insertion=message), self.assertRaisesRegex(SystemExit, message):
				runtime.verify_version_display("stk_sprb-gameplay", changed, True)

	def test_a_lamp_the_completed_set_relights_must_first_go_out(self) -> None:
		import strikes_and_spares_runtime_summary as runtime

		runs = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "strikes-and-spares-1978" / "runs"
		for name, verify, label, lamp in (
			("gameplay", runtime.verify_gameplay, "public 2 C lane, set 1", 37),
			("gameplay", runtime.verify_gameplay, "public 28 E target", 5),
			("racks", runtime.verify_racks, "public 27 pin 10, rack 1", 24),
		):
			run = load(runs / f"stk_sprs-{name}.json")
			verify(run)
			transition = next(item for item in runtime.labelled(run, label)["transitions"]["lamps"] if item["number"] == lamp)
			transition["states"] = [1]
			with self.subTest(label), self.assertRaisesRegex(SystemExit, "did not put out its lamp"):
				verify(run)

	def test_retained_table_matches_its_pins(self) -> None:
		base = self.root("PINMAME_VPX_SOURCES_ROOT") / "bally" / SLUG
		vpx, extracted = base / f"{curator.TABLE_NAME}.vpx", base / curator.TABLE_NAME
		self.assertEqual(self.sources["vpx-table.strikes-and-spares.1-1"]["sha256"], file_digest(vpx))
		self.assertEqual(curator.EMBEDDED_SCRIPT_SHA, file_digest(extracted / "script.vbs"))
		self.assertEqual(self.photo["pages"]["table-playfield"]["image"]["sha256"], file_digest(extracted / "images" / "Playfield.jpg"))
		for command in (["strikes_and_spares_spatial_seed.py", "--extracted", str(extracted), "--vpx", str(vpx), "--check"], ["curate_strikes_and_spares.py", "--verify-extraction"]):
			result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / command[0]), *command[1:]], capture_output=True, text=True, encoding="utf-8")
			self.assertEqual(0, result.returncode, result.stderr)
		for name, digest in {"Bally.vbs": curator.BALLY_VBS_SHA, "core.vbs": curator.CORE_VBS_SHA}.items():
			self.assertEqual(digest, file_digest(base / "library" / name), name)

	def test_retained_documents_photographs_and_reads_match_their_pins(self) -> None:
		manuals = self.root("PINMAME_MANUALS_ROOT")
		folder = manuals / "by-machine" / MACHINE_ID
		for source_id in ("ipdb.2406", "manual.bally.strikes-and-spares.1978", "schematic.bally.strikes-and-spares.1978"):
			self.assertEqual(self.sources[source_id]["sha256"], file_digest(folder / self.sources[source_id]["original_filename"]), source_id)
		for source, (_, _, path, digest, _, _) in curator.PHOTO_RECORDS.items():
			self.assertEqual(digest, file_digest(folder / path), source)
		reviews = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		self.assertGreater(drawing_callouts.verify_retained(self.callouts, ROOT, manuals, Path(reviews) if reviews else None), 0)
		self.assertEqual(self.callouts["retained_artifacts"], self.photo["retained_artifacts"])

	def test_rom_archives_are_reachable_when_configured(self) -> None:
		root = self.root("PINMAME_ROM_LIBRARY_ROOT")
		for driver, digest in ROM_ARCHIVES.items():
			self.assertEqual(digest, file_digest(root / f"{driver}.zip"), driver)


if __name__ == "__main__":
	unittest.main()
