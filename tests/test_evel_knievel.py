"""Fail-closed tests for the Bally Evel Knievel (1977) definition.

The printed solenoid numbers are the ROM's test order, the drop targets run the other way than in the
retained table, and the lamp sockets were measured on photographs because that table draws its inserts
without bulbs. Each fact is asserted on its own, against the retained runtime summary where the ROM
decided it, so a regression names the fact that broke. Tests that need the external evidence roots
skip cleanly when those roots are not configured.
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

import curate_evel_knievel as curator  # noqa: E402
import drawing_callouts  # noqa: E402
import playfield_register  # noqa: E402

MACHINE_ID = "bally.evel-knievel.1977"
SLUG = "evel-knievel-1977"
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
OPTION_SEED = SEEDS / f"{SLUG}-option-switch-reads.json"

# Printed solenoid self-test number -> (public address, device id), as paired by the ROM's own test.
TEST_TO_PUBLIC = {
	1: (7, "device.outhole-kicker"), 2: (6, "device.knocker"), 3: (8, "device.saucer-kicker"), 4: (2, "device.10-point-chime"),
	5: (3, "device.100-point-chime"), 6: (4, "device.1000-point-chime"), 7: (5, "device.extra-chime"), 8: (9, "device.top-thumper-bumper"),
	9: (10, "device.middle-thumper-bumper"), 10: (11, "device.bottom-thumper-bumper"), 11: (12, "device.left-slingshot"), 12: (14, "device.right-slingshot"),
	13: (13, "device.drop-target-reset"), 14: (18, "device.coin-lockout"), 15: (19, "device.k1-relay-flipper-enable"),
}
SWITCH_TO_COIL = {37: 12, 36: 14, 40: 9, 39: 10, 38: 11, 29: 8, 8: 7}
# The lamp each C-Y-C-L-E lane or target closure put out in play.
SWITCH_TO_LAMP = {21: 9, 20: 25, 19: 10, 18: 26, 17: 42}
CABINET_SWITCHES = {6, 9, 10, 11, 16}
UNUSED_SWITCHES = {-5, *range(12, 16), 27, 28, 33, 34, 35, *range(41, 49), 81, 83, 85, 86, 87, 88}
BACKBOX_LAMPS = {
	11: "Shoot again (back box)", 12: "Jump 1 (back box)", 13: "Ball in play", 14: "One player", 15: "1st player up", 27: "Match", 28: "Jump 2 (back box)", 29: "High score to date",
	30: "Two players", 31: "2nd player up", 44: "Jump 3 (back box)", 45: "Game over", 46: "Three players", 47: "3rd player up", 60: "Jump 4 (back box)", 61: "Tilt", 62: "Four players", 63: "4th player up",
}
UNUSED_LAMPS = {6, 21, 24, 35, 58}
# The controls at the corners where the board's side edges meet its front edge.
FRONT_EDGE = "where the board's "
LAMP_ADDRESSES = [n for n in range(1, 64) if n % 16 != 0]
ROM_ARCHIVES = {
	"evelknie": "966f0209859f1ed095c8f9b15b126adc3d816c41e8e9e6e2fadde595cb2c18fe",
	"evelknib": "4bb41947e4f7ec46cf93ebc3aa623a00f636fab55b7b5131c695ef6eabe39ed5",
}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def file_digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class EvelKnievelDefinitionTests(unittest.TestCase):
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
			(MACHINE_ID, "Evel Knievel", "Bally", 1977, 4499, "G59wx-MLnZ3"),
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
		self.assertEqual({"evelknie": "identical", "evelknib": "compatible", "evelknic": "compatible"}, {k: v["physical_compatibility"] for k, v in drivers.items()})
		self.assertEqual({None, "evelknie"}, {v.get("clone_of") for v in drivers.values()})
		self.assertEqual(["evelknib", "evelknie"], sorted(self.summary["driver_ids"]))
		self.assertIn("was not run", drivers["evelknic"]["variant_notes"])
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
		self.assertEqual(file_digest(SUMMARY_PATH), self.sources[curator.S_RUNTIME]["sha256"])
		self.assertEqual(file_digest(CALLOUT_SEED), self.sources[curator.S_CALLOUTS]["sha256"])
		self.assertEqual(file_digest(OPTION_SEED), self.sources[curator.S_OPTIONS]["sha256"])
		photographs = {i: s["sha256"] for i, s in self.sources.items() if i.startswith("photo.")}
		self.assertEqual({source: self.photo["pages"][page]["image"]["sha256"] for page, source in curator.PHOTO_SOURCES.items()}, photographs)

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
		self.assertEqual({1, 15, 17, 20}, {a for a, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertEqual(set(range(1, 16)) | set(range(17, 21)) | set(range(45, 49)), set(self.solenoids))
		self.assertEqual({*range(2, 15), 17, 18, 19, 20}, set(self.observations["solenoid_addresses_seen"]))
		for address in (17, 20):
			self.assertIn("after a slam", self.solenoids[address]["physical"]["notes"], address)

	def test_coil_connectors_follow_the_solenoid_driver_sheet(self) -> None:
		expected = {
			2: ("Q1", "A3J2-9"), 3: ("Q5", "A3J2-10"), 4: ("Q6", "A3J2-11"), 5: ("Q7", "A3J2-12"), 6: ("Q3", "A3J3-4"), 7: ("Q4", "A3J1-5"), 8: ("Q8", "A3J5-10"),
			9: ("Q13", "A3J5-12"), 10: ("Q14", "A3J5-11"), 11: ("Q9", "A3J5-9"), 12: ("Q10", "A3J5-15"), 13: ("Q12", "A3J5-13"), 14: ("Q11", "A3J5-14"), 18: ("Q19", "A3J2-8"),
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
		self.assertEqual({7: 3, 16: 1, 25: 2, 26: 2, 32: 2, 36: 2, 37: 2}, {a: d["physical"]["quantity"] for a, d in self.switches.items() if "quantity" in d["physical"]})

	def test_the_panel_tilt_is_placed_on_the_playfield(self) -> None:
		position = curator.REGISTER["positions"]["switch.7"]
		tilt = self.switches[7]
		self.assertEqual([(position["x"], position["y"])], self.points(tilt))
		self.assertEqual({curator.PHOTO_SOURCES[page] for page in ("wired-front", "wired-rear", "wired-angle")}, {ref for ref in tilt["spatial"]["placements"][0]["provenance"]["source_refs"] if ref.startswith("photo.")})
		for words in ("plumb bob", "ball tilt", "bottom of the playfield panel"):
			self.assertIn(words, tilt["physical"]["notes"])

	def test_the_factory_fits_one_slam_switch(self) -> None:
		notes = self.switches[16]["physical"]["notes"]
		for words in ("one factory-installed slam switch", "CR11", "the optional one"):
			self.assertIn(words, notes)

	def test_every_ten_point_score_moves_the_lights(self) -> None:
		"""Slingshots, E.K. bumpers and every unlit bumper or spinner move the arrow; a lit one does not."""
		for address in (25, 30, 31, 36, 37, 38, 39, 40):
			self.assertIn(curator.TEN_POINT_NOTE, self.switches[address]["physical"]["notes"], address)
		for address in (30, 31, 39, 40):
			self.assertIn("A lit closure changed none of them", self.switches[address]["physical"]["notes"], address)
		self.assertIn("Every 10-point score moved the lit arrow one place round 4, 20, 36, 52, 5 and toggled lamp 53", self.observations["runs"]["evelknie-gameplay"]["note"])

	def test_only_a_drain_with_a_ball_to_follow_resets_and_serves(self) -> None:
		steps = {item["label"]: set(item["transitioned_solenoid_addresses"]) for item in self.observations["named_action_observations"]}
		self.assertLessEqual({4, 7, 8, 13}, steps["game-end: public 8 ball 2 drains"])
		self.assertFalse({7, 8, 13} & steps["game-end: public 8 ball 3 drains and the game ends"])
		self.assertNotIn(4, steps["tilt: public 8 tilted ball drains to the outhole"])
		behavior = next(m for m in self.definition["mechanisms"] if m["id"] == "mechanism.outhole")["behavior"]
		self.assertIn("The drain that ends the game fires none of 13, 8 and 7", behavior)
		self.assertIn("a tilted ball's bonus is not counted", behavior)

	def test_the_corpus_script_is_an_unverified_patch(self) -> None:
		corpus = self.sources[curator.S_CORPUS]
		self.assertFalse(corpus["known_working"])
		self.assertIn("Thalamus", corpus["attribution"])
		self.assertTrue(self.sources[curator.S_TABLE_SCRIPT]["known_working"])

	def test_a_lit_outlane_scores_nothing_without_an_award(self) -> None:
		self.assertIn("The lit outlane scored nothing and struck no chime", self.observations["runs"]["evelknie-cycle"]["note"])
		steps = {item["label"]: item["transitioned_solenoid_addresses"] for item in self.observations["named_action_observations"]}
		self.assertEqual([], steps["cycle: public 23 right outlane after C-Y-C-L-E, set 1"])
		self.assertEqual([4], steps["cycle: public 24 left outlane after C-Y-C-L-E, set 1"])
		for address in (23, 24):
			self.assertIn("lit it scored nothing", self.switches[address]["physical"]["notes"])

	def test_the_drop_targets_run_from_the_rear(self) -> None:
		"""The manual prints 01 at the rear bar; the table's SW1 is the front target."""
		for number in range(1, 6):
			device = self.switches[number]
			self.assertEqual(f"switch.drop-target-{'abcde'[number - 1]}", device["id"])
			self.assertEqual([self.table_point(f"SW{6 - number}")], self.points(device), number)
			self.assertIn(f"at the table's SW{6 - number}", device["physical"]["notes"])
		depths = [self.points(self.switches[number])[0][1] for number in range(1, 6)]
		self.assertEqual(sorted(depths), depths)
		reset = self.solenoids[13]
		self.assertEqual(2, reset["physical"]["quantity"])
		(rear, front) = self.points(reset)
		self.assertLess(rear[1], depths[0])
		self.assertGreater(front[1], depths[-1])

	def test_paired_switches_have_a_left_and_a_right_placement(self) -> None:
		for address, names in {25: ("Bumper4", "Bumper5"), 26: ("SW26A", "SW26B"), 32: ("SW32A", "SW32B")}.items():
			self.assertEqual([self.table_point(name) for name in names], self.points(self.switches[address]), address)
		for address in (36, 37):
			rear, front = self.points(self.switches[address])
			self.assertLess(rear[1], front[1], address)

	def test_option_switches(self) -> None:
		seed = load(OPTION_SEED)
		self.assertEqual({"evelknie": [7], "evelknib": [7]}, {driver: item["never_tested"] for driver, item in seed["roms"].items()})
		self.assertEqual({7}, {n for n, d in self.dips.items() if d["availability"] == "unused"})
		self.assertEqual({"used", "unused"}, {d["availability"] for d in self.dips.values()})
		for number, device in self.dips.items():
			self.assertIn(curator.S_OPTIONS, device["provenance"]["source_refs"], number)
			if number != 7:
				self.assertTrue(curator.option_reads(number), number)
				self.assertIn(f"Printed function: {curator.DIP_FUNCTIONS[number]}.", device["physical"]["notes"])

	def test_the_runs_name_their_option_switches(self) -> None:
		template = self.summary["runtime"]["command_template"]
		self.assertIn("S20 (credit display) and S21 (match) on, the other thirty off", template)
		for text in (template, KNOWLEDGE_PATH.read_text(encoding="utf-8")):
			self.assertNotIn("option switch was off", text)

	def test_general_illumination_has_a_device_for_each_string(self) -> None:
		sockets = load(REPORT_JSON)["general_illumination"]["sockets"]
		self.assertEqual({key for key in self.photo["positions"] if key.startswith("gi.")}, set(sockets))
		strings = {d["binding"]["device"]: d for d in self.outputs if d["binding"]["group"] == "physical.output.gi"}
		self.assertEqual({1: 18, 2: 14, 3: 13, 4: 3}, {number: d["physical"]["quantity"] for number, d in strings.items()})
		self.assertEqual({"gi"}, {d["kind"] for d in strings.values()})
		self.assertEqual(
			{key.replace("gi.", "gi.general-illumination."): (item["x"], item["y"]) for key, item in sockets.items()},
			{p["id"]: (p["x"], p["y"]) for p in strings[1]["spatial"]["placements"]},
		)
		self.assertEqual({"not_applicable"}, {strings[number]["spatial"]["status"] for number in (2, 3, 4)})
		note = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		self.assertIn("The playfield has 18 of them", note)
		self.assertIn("The two E.K. bumpers have no bulb.", note)
		for key, item in sockets.items():
			self.assertIn(f"({item['x']:.3f}, {item['y']:.3f})", note, key)

	def test_the_bumpers_are_named_by_their_place(self) -> None:
		self.assertEqual(
			{38: "switch.bottom-thumper-bumper", 39: "switch.middle-thumper-bumper", 40: "switch.top-thumper-bumper"},
			{a: self.switches[a]["id"] for a in (38, 39, 40)},
		)
		for address, coil, name in ((40, 9, "Bumper1"), (39, 10, "Bumper2"), (38, 11, "Bumper3")):
			self.assertEqual([self.table_point(name)], self.points(self.switches[address]), address)
			self.assertEqual([self.table_point(name)], self.points(self.solenoids[coil]), coil)
		depths = [self.points(self.switches[a])[0][1] for a in (40, 39, 38)]
		self.assertEqual(sorted(depths), depths)

	def test_library_defaults_are_not_taken_as_names(self) -> None:
		self.assertEqual("switch.drop-target-b", self.switches[2]["id"])
		self.assertEqual(("switch.coin-i-left", "switch.coin-ii-if-used"), (self.switches[10]["id"], self.switches[11]["id"]))

	def test_closures_put_out_their_own_lamps(self) -> None:
		self.assertEqual({str(k): v for k, v in SWITCH_TO_LAMP.items()}, self.observations["switch_to_lamp"])
		for switch, lamp in SWITCH_TO_LAMP.items():
			self.assertIn(f"({lamp})", self.switches[switch]["physical"]["notes"], switch)

	# ---------------------------------------------------------------- lamps --
	def test_lamp_inventory(self) -> None:
		self.assertEqual(LAMP_ADDRESSES, sorted(self.lamps))
		self.assertEqual(UNUSED_LAMPS, {a for a, d in self.lamps.items() if d["availability"] == "unused"})
		self.assertEqual(LAMP_ADDRESSES, self.observations["lamp_addresses_seen"])
		used = {a: d for a, d in self.lamps.items() if a not in UNUSED_LAMPS}
		self.assertEqual({"used"}, {d["availability"] for d in used.values()})
		self.assertEqual(BACKBOX_LAMPS, {a: d["label"] for a, d in used.items() if d["spatial"]["status"] == "not_applicable"})
		for field in ("drive_connection", "driver_transistor"):
			self.assertEqual(len(used), len({d["wiring"][field] for d in used.values()}))
		self.assertEqual(set(BACKBOX_LAMPS), {a for a, d in used.items() if d["wiring"]["drive_connection"].startswith("A5J2-")})
		self.assertIn("kept it lit in attract mode and play", self.lamps[58]["physical"]["notes"])

	def test_the_arrow_outputs_light_a_letter_and_an_arrow(self) -> None:
		for address, letter in {4: "s", 20: "u", 36: "p", 52: "e", 5: "r"}.items():
			device = self.lamps[address]
			self.assertEqual((f"lamp.top-{letter}-letter-and-arrow", 2), (device["id"], device["physical"]["quantity"]))
			(wheel, arrow) = self.points(device)
			self.assertLess(wheel[1], 0.12)
			self.assertGreater(arrow[1], 0.5)
		self.assertEqual({4, 5, 20, 36, 52, 53}, {a for a, d in self.lamps.items() if d["physical"].get("quantity") == 2})

	def test_lamp_functions_match_the_excerpted_driver_sheet(self) -> None:
		text = (ROOT / curator.EXCERPT_DIR / "schematic-lamp-driver.md").read_text(encoding="utf-8")
		for address, (_, transistor, pin, _, printed) in curator.LAMPS.items():
			connector, number = pin.split("-")
			decoder, data = (address - 1) % 16, (address - 1) // 16
			chain = [line for line in text.splitlines() if re.search(rf"\| {transistor}(?:\\\*){{0,2}} \|", line)]
			self.assertEqual(1, len(chain), (address, transistor))
			self.assertRegex(chain[0], rf"\b{pin}\b", address)
			self.assertRegex(chain[0], rf"^\| U{data + 1} \| {decoder} \|", address)
			section = text[text.index(f"{connector}"):]
			self.assertRegex(section, rf"(?m)^\| {number} \| {re.escape(printed)} \|", address)

	# --------------------------------------------------------------- spatial --
	def test_every_placement_is_validated_and_checked(self) -> None:
		placed = {p["id"]: p for d in self.inputs + self.outputs for p in d["spatial"].get("placements", [])}
		self.assertEqual({"validated"}, {p["provenance"]["status"] for p in placed.values()})
		by_photo = {i for i, p in placed.items() if any(s.startswith("photo.") for s in p["provenance"]["source_refs"])}
		by_callout = {i for i, p in placed.items() if curator.S_CALLOUTS in p["provenance"]["source_refs"]}
		self.assertEqual(set(placed), by_photo | by_callout)
		self.assertLessEqual(set(self.callouts["checks"]), set(placed))
		self.assertLessEqual(by_callout, set(self.callouts["checks"]))
		# What no photograph measures rests on the drawings alone: these table objects.
		self.assertLessEqual(set(placed) - by_photo, by_callout)
		self.assertLessEqual(set(self.callouts["excluded_checks"]), by_photo)
		decisions = drawing_callouts.evaluate(self.callouts, {i: (placed[i]["x"], placed[i]["y"]) for i in self.callouts["checks"]})["placements"]
		self.assertEqual({True}, {d["agrees"] for d in decisions.values()})

	def test_only_the_bumper_caps_take_a_lamp_point_from_the_table(self) -> None:
		self.assertEqual([self.table_point("L37")], self.points(self.lamps[37]))
		self.assertEqual([self.table_point("L53"), self.table_point("L53a")], self.points(self.lamps[53]))
		for name in ("L37", "L53", "L53a"):
			self.assertTrue(self.objects[name]["is_bulb_light"], name)
		positions = curator.REGISTER["positions"]
		for address, lamp in self.lamps.items():
			if address in BACKBOX_LAMPS or address in UNUSED_LAMPS or address in (37, 53):
				continue
			keys = [f"lamp.{address}.wheel", f"lamp.{address}.arrow"] if address in curator.ARROW_LAMPS else [f"lamp.{address}"]
			self.assertEqual([(positions[key]["x"], positions[key]["y"]) for key in keys], self.points(lamp), address)

	def test_every_register_position_is_used(self) -> None:
		points: set[tuple[float, float]] = set()
		for device in self.inputs + self.outputs:
			points |= {(p["x"], p["y"]) for p in device["spatial"].get("placements", [])}
		table_only = {"saucer", "bumper.top", "bumper.middle", "bumper.bottom", "ek-bumper.left", "ek-bumper.right", "flipper.left", "flipper.right"}
		for key, item in curator.REGISTER["positions"].items():
			if key not in table_only:
				self.assertIn((item["x"], item["y"]), points, key)

	def test_the_photo_register_refuses_a_moved_read_and_a_missing_check(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		playfield_register.evaluate(self.photo, points)
		moved = copy.deepcopy(self.photo)
		position = moved["positions"]["lamp.7"]
		moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 200
		with self.assertRaisesRegex(ValueError, "lamp.7"):
			playfield_register.evaluate(moved, points)
		unchecked = copy.deepcopy(self.photo)
		unchecked["positions"]["lamp.7"]["checks"] = []
		with self.assertRaisesRegex(ValueError, "lamp.7"):
			playfield_register.evaluate(unchecked, points)
		few = copy.deepcopy(self.photo)
		few["pages"]["wired-angle"]["controls"] = few["pages"]["wired-angle"]["controls"][:5]
		with self.assertRaisesRegex(ValueError, "controls"):
			playfield_register.evaluate(few, points)

	def test_the_photo_register_refuses_a_check_that_is_not_independent(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		position = self.photo["positions"]["lamp.7"]
		cases = {
			"its own read": ([{"page": position["page"], "read": position["read"]}], "is not independent"),
			"a table object alone": ([{"object": "SW17"}], "do not confirm"),
		}
		for name, (checks, message) in cases.items():
			seed = copy.deepcopy(self.photo)
			seed["positions"]["lamp.7"]["checks"] = checks
			with self.subTest(name), self.assertRaisesRegex(ValueError, f"lamp.7: .*{message}"):
				playfield_register.evaluate(seed, points)

	def test_the_same_photograph_under_another_name_checks_nothing(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		seed = copy.deepcopy(self.photo)
		position = seed["positions"]["lamp.7"]
		seed["pages"]["copy"] = copy.deepcopy(seed["pages"][position["page"]])
		position["checks"] = [{"page": "copy", "read": position["read"]}]
		with self.assertRaisesRegex(ValueError, "lamp.7: its check .* is not independent"):
			playfield_register.evaluate(seed, points)
		seed["pages"]["copy"]["image"]["sha256"] = seed["pages"]["copy"]["image"]["sha256"].upper()
		with self.assertRaisesRegex(ValueError, "copy: the image digest is not a lower-case SHA-256"):
			playfield_register.evaluate(seed, points)

	def test_a_control_at_a_position_takes_no_share_in_it(self) -> None:
		"""Neither the measurement nor its check may rest on a calibration point at the same part, under any name."""
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		for name in ("lamp.43", "gi.left-of-c-lane", "outhole"):
			honest = playfield_register.evaluate(self.photo, points)["positions"][name]
			seed = copy.deepcopy(self.photo)
			underside = seed["pages"]["bare-underside"]
			item = seed["positions"][name]
			read = next(check["read"] for check in item["checks"] if check.get("page") == "bare-underside")
			for shift in (0.004, 0.008):
				points[f"decoy-{shift}"] = (honest["x"] + shift, honest["y"] - shift)
				underside["controls"].append({"feature": "a decoy at the same part", "object": f"decoy-{shift}", "pixel": underside["reads"][read]["pixel"]})
			with self.subTest(name):
				self.assertEqual(honest, playfield_register.evaluate(seed, points)["positions"][name])

	def test_every_position_is_enclosed_by_controls(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		self.assertEqual([], [key for key, item in curator.REGISTER["positions"].items() if not item["enclosed"]])
		self.assertEqual("validated", curator.measured("device.outhole-kicker.effect", "effect", "outhole")["provenance"]["status"])
		# Without the two corners at the front edge the parts nearest to it are extrapolations, which the register does not validate.
		seed = copy.deepcopy(self.photo)
		for page in ("bare-playfield", "bare-underside"):
			controls = seed["pages"][page]["controls"]
			seed["pages"][page]["controls"] = [control for control in controls if not control["feature"].startswith(FRONT_EDGE)]
			self.assertEqual(len(controls) - 2, len(seed["pages"][page]["controls"]), page)
		register = playfield_register.evaluate(seed, points)
		self.assertFalse(register["positions"]["outhole"]["enclosed"])
		with mock.patch.object(curator, "REGISTER", register):
			self.assertEqual("observed", curator.measured("device.outhole-kicker.effect", "effect", "outhole")["provenance"]["status"])
		self.assertTrue(playfield_register.inside((0.5, 0.5), playfield_register.hull([(0, 0), (1, 0), (1, 1), (0, 1), (0.4, 0.4)])))
		self.assertFalse(playfield_register.inside((1.1, 0.5), playfield_register.hull([(0, 0), (1, 0), (1, 1), (0, 1), (0.4, 0.4)])))

	def test_every_open_hole_of_the_bare_playfield_is_explained(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in self.objects.items()}
		holes = self.photo["open_holes"]
		self.assertTrue(all(("position" in hole) != ("part" in hole) for hole in holes))
		self.assertEqual(
			{key for key in self.photo["positions"] if key.startswith("gi.")},
			{hole["position"] for hole in holes if hole.get("position", "").startswith("gi.")},
		)
		moved = copy.deepcopy(self.photo)
		next(hole for hole in moved["open_holes"] if hole.get("position") == "gi.left-wall-rear")["position"] = "gi.left-wall-front"
		with self.assertRaisesRegex(ValueError, "gi.left-wall-front: the open hole"):
			playfield_register.evaluate(moved, points)

	def test_no_drawing_check_relies_on_its_own_assembly(self) -> None:
		held_out = {item["placement"]: item for item in load(REPORT_JSON)["callout_held_out_assemblies"]}
		for part in ("top-thumper-bumper", "middle-thumper-bumper", "bottom-thumper-bumper"):
			self.assertIn(f"switch.{part}.sensor", held_out[f"device.{part}.effect"]["without_placements"])
		# The outhole kicker needs the outhole switch's own callout to pass, so the drawing does not confirm it.
		key = "device.outhole-kicker.effect"
		self.assertNotIn(key, self.callouts["checks"])
		self.assertIn(key, self.callouts["excluded_checks"])
		seed = copy.deepcopy(curator.CALLOUT_SEED)
		seed["checks"][key] = {"label": "SOL 01", "page": "figure-v"}
		with self.assertRaisesRegex(SystemExit, "outhole.*own assembly"):
			curator.held_out_assemblies(self.definition, seed)

	def test_a_homography_is_recovered_from_its_own_projection(self) -> None:
		pixels = [(0.0, 0.0), (900.0, 40.0), (870.0, 1500.0), (30.0, 1420.0), (450.0, 700.0), (200.0, 1100.0)]
		truth = lambda p: ((0.001 * p[0] + 0.0001 * p[1] + 0.02) / (1 + 0.0002 * p[1]), (0.00005 * p[0] + 0.0008 * p[1] + 0.03) / (1 + 0.0002 * p[1]))
		transform = playfield_register.homography([(p, truth(p)) for p in pixels])
		for pixel in (*pixels, (600.0, 300.0)):
			self.assertLess(playfield_register.distance(truth(pixel), playfield_register.project(transform, pixel)), 1e-9)

	def test_an_unconfirmed_placement_downgrades_the_record(self) -> None:
		seed = copy.deepcopy(curator.CALLOUT_SEED)
		del seed["checks"]["switch.left-spinner.sensor"]
		with mock.patch.object(curator, "CALLOUT_SEED", seed):
			definition, _ = curator.build_definition()
		self.assertEqual(("partial", ["spatial_placement"]), (definition["coverage"]["status"], definition["coverage"]["missing"]))
		self.assertEqual(["switch.left-spinner.sensor"], curator.unvalidated(definition))

	def test_an_illumination_socket_outside_the_controls_downgrades_the_record(self) -> None:
		register = copy.deepcopy(curator.REGISTER)
		register["positions"]["gi.rear-left-upper"]["enclosed"] = False
		with mock.patch.object(curator, "REGISTER", register):
			definition, _ = curator.build_definition()
		self.assertEqual(("partial", ["spatial_placement"]), (definition["coverage"]["status"], definition["coverage"]["missing"]))
		self.assertEqual(["gi.general-illumination.rear-left-upper"], curator.unvalidated(definition))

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
			tool = [sys.executable, "-B", str(ROOT / "tools" / "curate_evel_knievel.py"), "--check"]
			copied = [*tool, "--definition", str(copies["definition.json"]), "--knowledge", str(copies["knowledge.md"]), "--report-json", str(copies["report.json"]), "--report-md", str(copies["report.md"])]
			for command in (tool, copied):
				result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
				self.assertEqual(0, result.returncode, result.stderr)
			original = copies["definition.json"].read_bytes()
			self.assertIn(b'"Evel Knievel"', original)
			copies["definition.json"].write_bytes(original.replace(b'"Evel Knievel"', b'"Evel Knieve"', 1))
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
		register["positions"]["gi.rear-left-upper"]["enclosed"] = False
		for present in ("partial.json", "ready/d.json"):
			for mode in ("--check", "--regenerate"):
				with self.subTest(present=present, mode=mode), tempfile.TemporaryDirectory() as temporary, mock.patch.object(curator, "REGISTER", register):
					base = Path(temporary)
					(base / present).parent.mkdir(exist_ok=True)
					(base / present).write_bytes(b"{}\n")
					code, errors = self.run_curator(base, mode)
					self.assertEqual(2, code)
					self.assertIn("refusing: this build is partial (gi.general-illumination.rear-left-upper)", errors)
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
		self.assertEqual(ROM_ARCHIVES["evelknie"], self.summary["runtime"]["rom_archive_sha256"])
		self.assertIn(ROM_ARCHIVES["evelknib"], self.summary["runtime"]["command_template"])
		for run in self.summary["runtime"]["raw_runs"]:
			self.assertEqual(run["scenario_sha256"], file_digest(ROOT / run["scenario_path"]), run["name"])

	# ------------------------------------------------- retained evidence roots --
	def test_runtime_summary_is_rebuilt_from_the_retained_runs(self) -> None:
		runs = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / SLUG / "runs"
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "evel_knievel_runtime_summary.py"), "--runs", str(runs), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)
		from build_external_evidence_manifest import check_manifest

		self.assertEqual(self.summary["source"]["sha256"], check_manifest(runs, "evelknie"))

	def test_the_lamp_test_is_read_from_the_events_between_the_presses(self) -> None:
		import evel_knievel_runtime_summary as runtime

		run = load(self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "evel-knievel-1977" / "runs" / "evelknie-solenoid-test.json")
		runtime.verify_lamp_test(run)
		second = next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e.get("step") == runtime.labelled(run, "self-test button press 2")["step"])
		run["events"] = [e for e in run["events"] if not (e["event"] == "lamp" and e["number"] in (11, 43))]
		run["events"] += [{"event": "lamp", "number": number, "state": 1, "time_s": second + 1} for number in (11, 43)]
		with self.assertRaisesRegex(SystemExit, "did not blink"):
			runtime.verify_lamp_test(run)
		# Repeated reports of one state are not blinks.
		run = load(self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "evel-knievel-1977" / "runs" / "evelknie-solenoid-test.json")
		for index, event in enumerate(e for e in run["events"] if e["event"] == "lamp" and e["number"] == 1 and e["time_s"] < second):
			event["state"] = int(index < 5)
		with self.assertRaisesRegex(SystemExit, "a lamp did not blink"):
			runtime.verify_lamp_test(run)
		# Neither are alternating values that are no lamp state.
		for index, event in enumerate(e for e in run["events"] if e["event"] == "lamp" and e["number"] == 1 and e["time_s"] < second):
			event["state"] = 2 + index % 2
		with self.assertRaisesRegex(SystemExit, "a lamp did not blink"):
			runtime.verify_lamp_test(run)

	def test_the_free_play_version_is_shown_until_the_start(self) -> None:
		import evel_knievel_runtime_summary as runtime

		runs = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / SLUG / "runs"
		for driver, free_play in (("evelknib", True), ("evelknie", False)):
			run = load(runs / f"{driver}-gameplay.json")
			runtime.verify_version_display(f"{driver}-gameplay", run, free_play)
			with self.subTest(driver), self.assertRaises(SystemExit):
				runtime.verify_version_display(f"{driver}-gameplay", run, not free_play)

	def test_the_runtime_checks_refuse_a_changed_run(self) -> None:
		import evel_knievel_runtime_summary as runtime

		runs = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / SLUG / "runs"
		cases = (
			("cycle", runtime.verify_cycle, "public 23 right outlane after C-Y-C-L-E, set 1", "solenoids", {"number": 4, "states": [1, 0]}, "the lit outlane fired"),
			("super", runtime.verify_super, "public 22 center target, hit 5", "solenoids", {"number": 6, "states": [1, 0]}, "fired more than the 1000 chime"),
			("drop-targets", runtime.verify_drop_targets, "public 3 drop target C falls, set 2", "solenoids", {"number": 13, "states": [1, 0]}, "drop target C falls, set 2 fired"),
			("tilt", runtime.verify_tilt, "public 40 top thumper bumper after the tilt", "solenoids", {"number": 9, "states": [1, 0]}, "fired a coil"),
		)
		for name, verify, label, kind, extra, message in cases:
			run = load(runs / f"evelknie-{name}.json")
			verify(run)
			runtime.labelled(run, label)["transitions"][kind].append(extra)
			with self.subTest(label), self.assertRaisesRegex(SystemExit, message):
				verify(run)

	def test_retained_table_matches_its_pins(self) -> None:
		base = self.root("PINMAME_VPX_SOURCES_ROOT") / "bally" / SLUG
		vpx, extracted = base / f"{curator.TABLE_NAME}.vpx", base / curator.TABLE_NAME
		self.assertEqual(self.sources[curator.S_TABLE]["sha256"], file_digest(vpx))
		self.assertEqual(curator.EMBEDDED_SCRIPT_SHA, file_digest(extracted / "script.vbs"))
		self.assertEqual(self.photo["pages"]["table-playfield"]["image"]["sha256"], file_digest(extracted / "images" / "Playfield2.png"))
		for command in (["evel_knievel_spatial_seed.py", "--extracted", str(extracted), "--vpx", str(vpx), "--check"], ["curate_evel_knievel.py", "--verify-extraction"]):
			result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / command[0]), *command[1:]], capture_output=True, text=True, encoding="utf-8")
			self.assertEqual(0, result.returncode, result.stderr)
		for name, digest in {"Bally.vbs": curator.BALLY_VBS_SHA, "core.vbs": curator.CORE_VBS_SHA}.items():
			self.assertEqual(digest, file_digest(base / "library" / name), name)

	def test_retained_documents_photographs_and_reads_match_their_pins(self) -> None:
		manuals = self.root("PINMAME_MANUALS_ROOT")
		folder = manuals / "by-machine" / MACHINE_ID
		for source_id in (curator.S_IPDB, curator.S_MANUAL):
			self.assertEqual(self.sources[source_id]["sha256"], file_digest(folder / "ipdb-4499" / self.sources[source_id]["original_filename"]), source_id)
		for page, (_, _, path, _, _) in curator.PHOTO_RECORDS.items():
			self.assertEqual(self.photo["pages"][page]["image"]["sha256"], file_digest(folder / path), page)
		reviews = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		self.assertGreater(drawing_callouts.verify_retained(self.callouts, ROOT, manuals, Path(reviews) if reviews else None), 0)
		self.assertEqual(self.callouts["retained_artifacts"], self.photo["retained_artifacts"])

	def test_rom_archives_are_reachable_when_configured(self) -> None:
		root = self.root("PINMAME_ROM_LIBRARY_ROOT")
		for driver, digest in ROM_ARCHIVES.items():
			self.assertEqual(digest, file_digest(root / f"{driver}.zip"), driver)
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "evel_knievel_option_switches.py"), "--roms", str(root), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)


if __name__ == "__main__":
	unittest.main()
