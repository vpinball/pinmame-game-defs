"""Fail-closed tests for the Bally Flash Gordon (1981) definition.

The printed solenoid numbers are the ROM's test order, two pairs of the retained table's lights and one
pair of its switch objects stand at each other's places, one lamp address has no lamp, and the prototype
sets have a record of their own. Each fact is asserted on its own, against the retained runtime summary
where the ROM decided it. Tests that need the external evidence roots skip cleanly when those roots are
not configured.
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

import by35_auxiliary_lamp_scan as aux_scan  # noqa: E402
import curate_flash_gordon as curator  # noqa: E402
import flash_gordon_runtime_summary as runtime  # noqa: E402
import playfield_register  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

MACHINE_ID = "bally.flash-gordon.1980"
PROTOTYPE_ID = "bally.flash-gordon-prototype.1981"
SLUG = "flash-gordon-1980"
DEFINITION_PATH = ROOT / "machines" / "author-ready" / "bally" / f"{SLUG}.json"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / f"{SLUG}.json"
PROTOTYPE_PATH = ROOT / "machines" / "partial" / "bally" / "flash-gordon-prototype-1981.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / f"{SLUG}.md"
SUMMARY_PATH = ROOT / "evidence" / "runtime" / "by35" / f"{SLUG}-harness.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / MACHINE_ID

# Printed solenoid self-test number -> public address.
TEST_TO_PUBLIC = {1: 7, 2: 6, 3: 4, 4: 8, 5: 9, 6: 1, 7: 2, 8: 3, 9: 10, 10: 11, 11: 12, 12: 13, 13: 14, 14: 15, 15: 18, 16: 19}
SWITCH_TO_COIL = {35: 15, 36: 14, 37: 13, 39: 11, 40: 10}
CABINET_SWITCHES = {6, 9, 10, 11, 16}
BACKBOX_LAMPS = {11, 13, 27, 29, 45, 61, 66, 67, 82, 83, 98, 99, 116}
UNUSED_LAMPS = {70, 71, 72, 86, 87, 88, 100, 102, 103, 104, 114, 115, 118, 119, 120}
IDENTICAL = {"flashgdn", "flashgda", "flashgdf", "flashgfa"}
COMPATIBLE = {"flashgdv", "flashgva", "flashgvf", "flashgvffp"}
# Device ids published before this definition was promoted.
PUBLISHED = {
	*(f"dip.option-switch-{n}" for n in range(1, 33)),
	"device.coin-lockout", "device.four-drop-target-reset", "device.in-line-drop-target-reset", "device.k1-flipper-enable-relay", "device.knocker", "device.left-slingshot",
	"device.left-thumper-bumper", "device.outhole-kicker", "device.right-slingshot", "device.right-thumper-bumper", "device.saucer-kick-down", "device.saucer-kick-up",
	"device.single-drop-target-pull-down", "device.single-drop-target-reset", "device.three-drop-target-reset", "device.top-thumper-bumper", "device.unused-continuous-output-17",
	"device.unused-continuous-output-20", "device.unused-solenoid-output-5", "display.ball-in-play", "display.credits", "display.player-1-score", "display.player-2-score",
	"display.player-3-score", "display.player-4-score", "lamp.100k-super-bonus", "lamp.10k-mini-bonus", "lamp.10k-saucer", "lamp.10k-super-bonus", "lamp.1k-mini-bonus",
	"lamp.1k-super-bonus", "lamp.20k-saucer", "lamp.2k-mini-bonus", "lamp.2k-super-bonus", "lamp.2x-15-second-clock", "lamp.2x-bonus", "lamp.2x-saucer-arrow", "lamp.30k-saucer",
	"lamp.3k-mini-bonus", "lamp.3k-super-bonus", "lamp.3x-15-second-clock", "lamp.3x-bonus", "lamp.3x-saucer-arrow", "lamp.4k-mini-bonus", "lamp.4k-super-bonus", "lamp.4x-bonus",
	"lamp.4x-three-drop-target", "lamp.50k-mini-bonus", "lamp.5k-mini-bonus", "lamp.5k-super-bonus", "lamp.5x-bonus", "lamp.5x-four-drop-target", "lamp.6k-mini-bonus",
	"lamp.6k-super-bonus", "lamp.7k-mini-bonus", "lamp.7k-super-bonus", "lamp.8k-mini-bonus", "lamp.8k-super-bonus", "lamp.9k-mini-bonus", "lamp.9k-super-bonus",
	"lamp.back-box-strobe", "lamp.ball-in-play", "lamp.credit-indicator", "lamp.extra-ball-saucer", "lamp.face-of-ming-lower", "lamp.face-of-ming-upper",
	"lamp.first-drop-target-arrow", "lamp.flash-gordon-letter-group-1", "lamp.flash-gordon-letter-group-2", "lamp.flash-gordon-letter-group-3", "lamp.flash-gordon-letter-group-4",
	"lamp.flash-gordon-letter-group-5", "lamp.flash-gordon-letter-group-6", "lamp.flipper-feed-lane-left", "lamp.flipper-feed-lane-right", "lamp.four-drop-target-a-bottom",
	"lamp.four-drop-target-b", "lamp.four-drop-target-c", "lamp.four-drop-target-d-top", "lamp.game-over", "lamp.high-score-to-date", "lamp.in-line-drop-target-extra-ball",
	"lamp.left-outlane-special", "lamp.left-spinner", "lamp.lower-shooter-alley-rollover-button", "lamp.lower-top-right-rollover-button", "lamp.match",
	"lamp.middle-shooter-alley-rollover-button", "lamp.right-outlane-special", "lamp.right-side-lower-target", "lamp.right-side-upper-target", "lamp.right-spinner",
	"lamp.same-player-shoots-again", "lamp.second-drop-target-arrow", "lamp.shoot-again", "lamp.third-drop-target-arrow", "lamp.tilt", "lamp.top-shooter-alley-rollover-button",
	"lamp.top-target-collect-bonus", "lamp.top-target-special", "lamp.top-thumper-bumper", "lamp.unused-auxiliary-output-100", "lamp.unused-auxiliary-output-102",
	"lamp.unused-auxiliary-output-103", "lamp.unused-auxiliary-output-114", "lamp.unused-auxiliary-output-115", "lamp.unused-auxiliary-output-118",
	"lamp.unused-auxiliary-output-119", "lamp.unused-auxiliary-output-70", "lamp.unused-auxiliary-output-71", "lamp.unused-auxiliary-output-86", "lamp.unused-auxiliary-output-87",
	"lamp.upper-top-right-rollover-button", "mech.centre-saucer", "mech.four-bank-drop-target", "mech.in-line-drop-target", "mech.single-drop-target", "mech.three-bank-drop-target",
	"rel.left-slingshot-energized-by-its-switch", "rel.left-thumper-bumper-energized-by-its-switch", "rel.right-slingshot-energized-by-its-switch",
	"rel.right-thumper-bumper-energized-by-its-switch", "rel.top-thumper-bumper-energized-by-its-switch", "switch.coin-chute-1-left", "switch.coin-chute-2-middle",
	"switch.coin-chute-3-right", "switch.credit-button", "switch.drop-target-50-point-rebound", "switch.first-in-line-drop-target", "switch.flipper-feed-lane-left",
	"switch.flipper-feed-lane-right", "switch.four-drop-target-a-bottom", "switch.four-drop-target-b", "switch.four-drop-target-c", "switch.four-drop-target-d-top",
	"switch.in-line-back-target", "switch.left-and-right-rollover-buttons", "switch.left-outlane", "switch.left-slingshot", "switch.left-spinner", "switch.left-thumper-bumper",
	"switch.outhole", "switch.right-outlane", "switch.right-side-lower-target", "switch.right-side-upper-target", "switch.right-slingshot", "switch.right-spinner",
	"switch.right-thumper-bumper", "switch.saucer", "switch.second-in-line-drop-target", "switch.shooter-lane-rollover", "switch.shooter-lane-rollover-buttons", "switch.slam",
	"switch.ten-point-rebound", "switch.third-in-line-drop-target", "switch.three-drop-target-bottom", "switch.three-drop-target-middle", "switch.three-drop-target-top",
	"switch.tilt", "switch.top-single-drop-target", "switch.top-target", "switch.top-thumper-bumper", "switch.unused-matrix-position-38",
}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def file_digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_rows(name: str) -> list[list[str]]:
	"""The cells of every table row of an excerpt."""
	text = (EXCERPTS / f"{name}.md").read_text(encoding="utf-8")
	return [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in text.splitlines() if line.startswith("| ") and not line.startswith("| ---")]


class FlashGordonTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.summary = load(SUMMARY_PATH)
		cls.runs = cls.summary["runtime"]["observations"]["runs"]
		cls.report = load(REPORT_JSON)
		cls.inputs = cls.definition["inputs"]
		cls.outputs = cls.definition["outputs"]
		group = lambda items, name: {d["binding"]["device"]: d for d in items if d["binding"]["group"] == name}
		cls.switches = group(cls.inputs, "pinmame.input.switch")
		cls.dips = group(cls.inputs, "pinmame.input.dip")
		cls.solenoids = group(cls.outputs, "pinmame.output.solenoid")
		cls.lamps = group(cls.outputs, "pinmame.output.lamp")
		cls.strings = group(cls.outputs, "physical.output.gi")
		cls.sources = {s["id"]: s for s in cls.definition["sources"]}

	def points(self, device: dict) -> list[tuple[float, float]]:
		return [(item["x"], item["y"]) for item in device["spatial"]["placements"]]

	def steps(self, run: str) -> dict[str, list[int]]:
		return {item["label"].split(":")[0]: item["transitioned_solenoid_addresses"] for item in self.runs[run]["named_action_observations"]}

	def lit(self, run: str, step: str) -> set[int]:
		(label,) = [item["label"] for item in self.runs[run]["named_action_observations"] if item["label"].split(":")[0] == step]
		return {int(n) for n in label.split("lamps on ")[1].split(";")[0].split() if n.isdigit()}

	def root(self, name: str) -> Path:
		value = os.environ.get(name)
		if not value:
			self.skipTest(f"{name} is not configured")
		return Path(value)

	# ------------------------------------------------------------- identity --
	def test_identity_and_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(
			(MACHINE_ID, "Flash Gordon", "Bally", 1981, 874, "G5728-MDbjD", "1215"),
			tuple(machine[key] for key in ("id", "name", "manufacturer", "year", "ipdb_id", "opdb_id", "model_number")),
		)
		self.assertEqual({"platform": "pinmame.by35", "inversion_applied_by_emulator": True}, self.definition["controller"])
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse(PARTIAL_PATH.exists())
		(entry,) = [m for m in load(ROOT / "catalog" / "pinmame.json")["machines"] if m["id"] == MACHINE_ID]
		self.assertEqual(100, entry["completion_score"])
		self.assertIn("**author ready**", KNOWLEDGE_PATH.read_text(encoding="utf-8"))
		self.assertIn("| IPD No. | 874, February, 1981, 4 Players |", (EXCERPTS / "ipdb-machine-page.md").read_text(encoding="utf-8"))

	def test_drivers(self) -> None:
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(IDENTICAL | COMPATIBLE, set(drivers))
		self.assertEqual(IDENTICAL, {name for name, d in drivers.items() if d["physical_compatibility"] == "identical"})
		self.assertEqual(COMPATIBLE, {name for name, d in drivers.items() if d["physical_compatibility"] == "compatible" and "SNDBRD_BY56" in d["variant_notes"]})
		self.assertEqual({"flashgdn"}, {d["clone_of"] for name, d in drivers.items() if name != "flashgdn"})
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d["machine_id"] == MACHINE_ID})
		self.assertEqual(["flashgdn"], self.summary["driver_ids"])
		# Two sets were not at hand for the scan of the lamp loop; the source record says so.
		scanned = set(load(curator.AUX_SCAN_PATH)["drivers"])
		self.assertEqual({"flashgvf", "flashgvffp"}, set(drivers) - scanned)
		self.assertIn("flashgvf and flashgvffp were not at hand", self.sources[curator.S_AUX_SCAN]["locator"])

	def test_the_prototype_is_its_own_record(self) -> None:
		prototype = load(PROTOTYPE_PATH)
		self.assertEqual([], validate_machine(prototype, ROOT))
		self.assertEqual(PROTOTYPE_ID, prototype["machine"]["id"])
		for key in ("ipdb_id", "opdb_id"):
			self.assertNotIn(key, prototype["machine"])
		self.assertNotIn("controller", prototype)
		self.assertEqual([("flashgdp", "unknown"), ("flashgp2", "unknown")], [(d["id"], d["physical_compatibility"]) for d in prototype["drivers"]])
		self.assertEqual("partial", prototype["coverage"]["status"])
		self.assertLessEqual({"identity", "controller_platform", "spatial_placement"}, set(prototype["coverage"]["missing"]))
		self.assertEqual(([], []), (prototype["inputs"], prototype["outputs"]))
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual({"flashgdp", "flashgp2"}, {d["id"] for d in catalog["drivers"] if d["machine_id"] == PROTOTYPE_ID})
		self.assertTrue((ROOT / prototype["knowledge"]["path"]).is_file())

	def test_published_ids_remain(self) -> None:
		ids = [d["id"] for key in ("inputs", "outputs", "displays", "mechanisms", "relationships") for d in self.definition[key]]
		self.assertEqual(len(ids), len(set(ids)))
		self.assertEqual(set(), PUBLISHED - set(ids))

	def test_displays(self) -> None:
		self.assertEqual(
			[(0, 1, 7), (1, 9, 7), (2, 17, 7), (3, 25, 7), (4, 35, 2), (5, 38, 2)],
			[(d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]],
		)

	def test_sources_and_excerpts_are_attached_to_their_bytes(self) -> None:
		for source in self.definition["sources"]:
			self.assertRegex(source.get("acquired_at", ""), r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", source["id"])
			for field in ("license", "attribution"):
				self.assertTrue(source.get(field), (source["id"], field))
		self.assertEqual(file_digest(SUMMARY_PATH), self.sources[curator.S_RUNTIME]["sha256"])
		for page, source in curator.PAGE_SOURCES.items():
			if page != "playfield-scan":
				self.assertEqual(curator.PHOTO_SEED["pages"][page]["image"]["sha256"], self.sources[source]["sha256"], page)
		self.assertEqual(curator.SCAN_SHA, curator.PHOTO_SEED["pages"]["playfield-scan"]["image"]["sha256"])
		excerpts = [e for s in self.definition["sources"] for e in s.get("excerpts", [])]
		for excerpt in excerpts:
			self.assertEqual(excerpt["sha256"], file_digest(ROOT / excerpt["path"]), excerpt["id"])
			if "image" in excerpt:
				self.assertEqual(excerpt["image_sha256"], file_digest(ROOT / excerpt["image"]), excerpt["id"])
		self.assertEqual(sorted(p.name for p in EXCERPTS.iterdir()), sorted(Path(e[key]).name for e in excerpts for key in ("path", "image") if key in e))

	# ----------------------------------------------------------- solenoids --
	def test_printed_test_numbers_are_paired_by_the_rom(self) -> None:
		self.assertEqual(TEST_TO_PUBLIC, runtime.SOLENOID_TEST)
		for test, public in TEST_TO_PUBLIC.items():
			self.assertIn({"namespace": "manual.self-test", "value": f"{test:02d}"}, self.solenoids[public]["aliases"], test)
			self.assertIn(f"{test:02d} -> {public}", self.runs["solenoid-test"]["note"])
		printed = {}
		for row in table_rows("self-test-tables")[1:9]:
			printed |= {int(row[0]): row[1], int(row[2]): row[3]}
		words = {1: "outhole", 2: "knocker", 3: "saucer-kick-down", 4: "saucer-kick-up", 5: "single-drop-target-reset", 6: "four-drop-target", 7: "three-drop-target", 8: "in-line", 9: "left-thumper", 10: "right-thumper", 11: "pull-down", 12: "top-thumper", 13: "left-slingshot", 14: "right-slingshot", 15: "coin-lockout", 16: "k1"}
		self.assertEqual(set(words), set(printed))
		self.assertEqual(("KNOCKER", "SAUCER KICK UP", "4 DROP TARGET", "SINGLE DROP TARGET PULL DOWN"), tuple(printed[n] for n in (2, 4, 6, 11)))
		for test, word in words.items():
			self.assertIn(word, self.solenoids[TEST_TO_PUBLIC[test]]["id"], test)

	def test_solenoid_addresses(self) -> None:
		self.assertEqual({*range(1, 16), *range(17, 21), 45, 46, 47, 48}, set(self.solenoids))
		self.assertEqual({5, 17, 20}, {a for a, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertEqual({45, 47}, {a for a, d in self.solenoids.items() if d["kind"] == "virtual"})
		self.assertEqual({19}, {a for a, d in self.solenoids.items() if d["kind"] == "relay"})

	def test_coil_wiring_follows_the_sheets(self) -> None:
		pins = {row[0]: row[1] for row in table_rows("schematic-driver-boards") if len(row) == 3 and re.fullmatch(r"Q\d+", row[0])}
		self.assertEqual(19, len(pins))
		wires = {row[1]: row[0] for row in table_rows("schematic-playfield") if len(row) == 3 and row[1].startswith("A3J")}
		for address, device in self.solenoids.items():
			if address > 20:
				continue
			if device["availability"] == "unused":
				(transistor,) = re.findall(r"Q\d+", device["physical"]["notes"])
				self.assertIn("N/U", {row[0]: row[2] for row in table_rows("schematic-driver-boards") if len(row) == 3}[transistor], address)
				continue
			wiring = device["wiring"]
			if address == 19:
				self.assertEqual("Q15", wiring["driver_transistor"])
				continue
			self.assertIn(wiring["drive_connection"][2:], re.split(r"; | \(N/U\)", pins[wiring["driver_transistor"]]), address)
			if address not in (6, 18):
				self.assertEqual(wires[wiring["drive_connection"]], wiring["drive_wire"], address)

	def test_the_single_drop_target_has_a_coil_for_each_way(self) -> None:
		target = self.points(self.switches[3])
		self.assertEqual([target, target], [self.points(self.solenoids[a]) for a in (9, 12)])
		steps = self.steps("game-end")
		self.assertEqual(([12], [9]), (steps["shooter lane rollover, ball 1"], steps["shooter lane rollover button, ball 1"]))
		self.assertIn("pulls the single drop target (3) down", self.solenoids[12]["physical"]["notes"])
		self.assertIn("raises", self.solenoids[9]["physical"]["notes"])

	def test_the_saucer_kicks_both_ways(self) -> None:
		steps = self.steps("lower-level")
		self.assertEqual([[4], [8], [4]], [steps[f"ball in the saucer {n}"] for n in (1, 2, 3)])
		self.assertEqual("AO-29-2100", self.solenoids[4]["physical"]["part_number"])
		self.assertEqual("AO-27-1300", self.solenoids[8]["physical"]["part_number"])

	def test_banks_are_reset_from_their_middle(self) -> None:
		for coil, switches in {1: (17, 18, 19, 20), 2: (21, 22, 23), 3: (25, 26, 27)}.items():
			parts = [self.points(self.switches[n])[0] for n in switches]
			((x, y),) = self.points(self.solenoids[coil])
			self.assertAlmostEqual(sum(p[0] for p in parts) / len(parts), x, 5)
			self.assertAlmostEqual(sum(p[1] for p in parts) / len(parts), y, 5)

	def test_switches_fire_their_own_coils(self) -> None:
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["kind"] == "direct"}
		self.assertEqual({(self.switches[s]["id"], self.solenoids[c]["id"]) for s, c in SWITCH_TO_COIL.items()}, relationships)
		steps = self.steps("upper-level")
		for switch, coil in SWITCH_TO_COIL.items():
			(key,) = [key for key in steps if key.startswith(f"public {switch} ")]
			self.assertEqual([coil], steps[key], switch)

	def test_flippers(self) -> None:
		self.assertEqual({82, 84}, {a for a in range(81, 89) if self.switches[a]["availability"] == "used"})
		self.assertEqual((2, 1), (len(self.points(self.solenoids[46])), len(self.points(self.solenoids[48]))))
		self.assertIn("no output of its own", self.solenoids[46]["physical"]["notes"])
		steps = self.steps("flippers-and-tilt")
		self.assertEqual(([45, 46], [47, 48]), (steps["right button held in play"], steps["left button held in play"]))
		gated = {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["kind"] == "relay_gated"}
		self.assertEqual({(f"switch.{side}-flipper-button", f"device.{side}-flipper") for side in ("left", "right")}, gated)

	# ------------------------------------------------------------ switches --
	def test_switch_inventory(self) -> None:
		self.assertEqual({-7, -6, -5, *range(1, 49), *range(81, 89)}, set(self.switches))
		self.assertEqual({38, *range(41, 49), 81, 83, 85, 86, 87, 88}, {a for a, d in self.switches.items() if d["availability"] == "unused"})
		self.assertEqual({False}, {d["normally_closed"] for d in self.switches.values() if d["availability"] == "used"})
		self.assertEqual({1: 4, 2: 3, 5: 2, 7: 3, 16: 2, 29: 2, 35: 2, 36: 2}, {a: d["physical"]["quantity"] for a, d in self.switches.items() if "quantity" in d["physical"]})
		self.assertEqual(CABINET_SWITCHES, {a for a, d in self.switches.items() if 0 < a < 41 and d["availability"] == "used" and d["spatial"]["status"] == "not_applicable"})
		self.assertEqual({1: 4, 2: 3, 5: 2, 7: 1, 29: 2, 35: 2, 36: 2, 12: 1}, {a: len(self.points(self.switches[a])) for a in (1, 2, 5, 7, 29, 35, 36, 12)})

	def test_switches_follow_the_manual_and_the_matrix_sheet(self) -> None:
		printed = {}
		for row in table_rows("self-test-tables")[10:]:
			printed |= {int(row[0]): row[1], int(row[2]): row[3]}
		self.assertEqual("*(printed blank)*", printed.pop(38))
		self.assertEqual({number: item[3] for number, item in curator.SWITCHES.items()}, printed)
		rows = table_rows("switch-matrix-schematic")
		strobes = {row[0]: row[1:] for row in rows if row[0].startswith("ST ")}
		returns = {row[0]: row[1:] for row in rows if re.fullmatch(r"I \d", row[0])}
		self.assertEqual((5, 8), (len(strobes), len(returns)))
		for number, device in self.switches.items():
			if not 0 < number < 41 or number in CABINET_SWITCHES or number == 38:
				continue
			strobe, line = divmod(number - 1, 8)
			wiring = device["wiring"]
			self.assertEqual([wiring["control_connection"], wiring["control_wire"].split()[0]], strobes[f"ST {strobe}"], number)
			self.assertEqual([wiring["return_connection"], wiring["return_wire"].split()[0]], returns[f"I {line}"], number)

	def test_the_side_targets_are_named_against_the_playfield_sheet(self) -> None:
		sheet = {row[0]: row[2] for row in table_rows("switch-matrix-schematic") if row[0].isdigit()}
		self.assertEqual(("RIGHT SIDE UPPER TARGET", "RIGHT SIDE LOWER TARGET"), (sheet["12"], sheet["15"]))
		(lower,), (upper,) = self.points(self.switches[12]), self.points(self.switches[15])
		self.assertGreater(lower[1], upper[1])
		for switch, lamp in ((12, 10), (15, 58), (13, 26), (14, 42)):
			self.assertIn(lamp, self.lit("lower-level", next(k for k in self.steps("lower-level") if k.startswith(f"public {switch} ") and k.endswith("round 1"))), switch)
			a, b = self.points(self.switches[switch])[0], self.points(self.lamps[lamp])[0]
			self.assertLess(playfield_register.distance(a, b), 0.12, switch)
			other = {12: 58, 15: 10, 13: 42, 14: 26}[switch]
			self.assertLess(playfield_register.distance(a, b), playfield_register.distance(a, self.points(self.lamps[other])[0]), switch)

	def test_the_switch_test_shows_every_address(self) -> None:
		scenario = load(ROOT / "tools" / "harness-scenarios" / "by35" / "flashgdn-switch-test.json")
		self.assertLessEqual(set(range(1, 41)), {item.get("switch") for item in scenario["actions"]})
		self.assertIn("Every address 1-40 was closed", self.runs["switch-test"]["note"])

	# --------------------------------------------------------- option switches --
	def test_option_switches_follow_the_manual(self) -> None:
		self.assertEqual(set(range(1, 33)), set(self.dips))
		self.assertEqual({"validated"}, {d["provenance"]["status"] for d in self.dips.values()})
		self.assertEqual(32, len({d["label"] for d in self.dips.values()}))
		rows = {row[0]: row[1] for row in table_rows("option-switches")}
		self.assertEqual(
			set(range(1, 33)),
			{n for key in rows if key.startswith("S") and key[1].isdigit() for lo, _, hi in [key.replace("S", "").partition("-")] for n in range(int(lo), int(hi or lo) + 1)},
		)
		self.assertIn("S31 ON 5, S32 ON 4, both OFF 3, both ON 2", rows["S31-S32"])
		self.assertIn("S31 ON alone 5 balls; S32 ON alone 4; both OFF 3; both ON 2", self.dips[31]["physical"]["notes"])
		self.assertIn("both OFF 10, S25 ON 15, S26 ON 25, both ON 40", rows["S25-S26"])
		for number in (7, 8, 14, 15, 16, 22, 23, 24):
			self.assertIn("next ball", rows[f"S{number}"], number)
			self.assertRegex(self.dips[number]["physical"]["notes"], r"^ON: .*next ball\. OFF: ", number)

	# ---------------------------------------------------------------- lamps --
	def test_lamp_addresses(self) -> None:
		main = {n for n in range(1, 64) if n % 16}
		auxiliary = {64 + 16 * d + a + 1 for d in range(4) for a in range(8)}
		self.assertEqual(main | auxiliary | set(curator.MIRROR_LAMPS), set(self.lamps))
		self.assertEqual(UNUSED_LAMPS | set(curator.MIRROR_LAMPS), {a for a, d in self.lamps.items() if d["availability"] == "unused"})
		self.assertEqual(BACKBOX_LAMPS, {a for a, d in self.lamps.items() if d["availability"] == "used" and d["spatial"]["status"] == "not_applicable"})
		used = [d for d in self.lamps.values() if d["availability"] == "used"]
		self.assertEqual(77, len(used))
		self.assertEqual(len(used), len({d["wiring"]["drive_connection"] for d in used}))

	def test_lamp_drivers_match_the_driver_sheets(self) -> None:
		drivers = {}
		for row in table_rows("schematic-driver-boards"):
			if len(row) == 5 and row[4].isdigit():
				fitted = [pin for pin in row[3].split(", ") if "N/U" not in pin]
				drivers[int(row[4])] = (row[2], [f"A5{pin}" for pin in fitted])
		for row in table_rows("auxiliary-lamp-driver-a9"):
			if len(row) == 5 and re.fullmatch(r"U\d", row[0]) and row[2].startswith("Q"):
				drivers[64 + 16 * (int(row[0][1]) - 2) + int(row[1]) + 1] = (row[2], [row[3]] if row[4] != "N/U" else [])
		self.assertEqual({n for n in range(1, 64) if n % 16} | {64 + 16 * d + a + 1 for d in range(4) for a in range(7)}, set(drivers))
		for number, (transistor, fitted) in drivers.items():
			lamp = self.lamps[number]
			if lamp["availability"] == "unused":
				self.assertEqual([], fitted, number)
				self.assertIn(f"SCR {transistor},", lamp["physical"]["notes"], number)
				continue
			self.assertEqual((transistor, fitted), (lamp["wiring"]["driver_transistor"], [lamp["wiring"]["drive_connection"]]), number)

	def test_lamp_wires_match_the_playfield_sheet(self) -> None:
		rows = {row[1]: row for row in table_rows("schematic-playfield") if len(row) == 3 and row[1].startswith(("A5J", "A9J")) and row[2] != "N/U"}
		playfield = {a: d for a, d in self.lamps.items() if d["availability"] == "used" and a not in BACKBOX_LAMPS}
		self.assertEqual({d["wiring"]["drive_connection"] for d in playfield.values()}, set(rows))
		for number, lamp in playfield.items():
			self.assertEqual(rows[lamp["wiring"]["drive_connection"]][0], lamp["wiring"]["drive_wire"], number)
		self.assertEqual("1K SUPER BONUS", rows[self.lamps[4]["wiring"]["drive_connection"]][2])

	def test_the_outlane_specials_stand_on_their_own_sides(self) -> None:
		(left,), (right,) = self.points(self.lamps[31]), self.points(self.lamps[15])
		self.assertLess(left[0], 0.1)
		self.assertGreater(right[0], 0.8)
		self.assertEqual(("23", "12"), (self.lamps[31]["wiring"]["drive_wire"], self.lamps[15]["wiring"]["drive_wire"]))
		self.assertLessEqual({15, 31}, self.lit("outlane-specials", "public 20 4 drop target D down, bank 5"))
		self.assertEqual([6], self.steps("outlane-specials")["public 31 right outlane, specials lit"])

	def test_the_two_pairs_behind_mings_face(self) -> None:
		front, rear = self.points(self.lamps[68]), self.points(self.lamps[84])
		self.assertEqual((2, 2), (len(front), len(rear)))
		for side in (0, 1):
			self.assertGreater(front[side][1], rear[side][1])

	def test_100_has_no_lamp_and_its_buttons_are_on_the_general_illumination(self) -> None:
		self.assertEqual("unused", self.lamps[100]["availability"])
		self.assertIn("No lamp on this sheet hangs on A9J3-11.", (EXCERPTS / "schematic-playfield.md").read_text(encoding="utf-8"))
		string = {p["id"].rsplit(".", 1)[1]: (p["x"], p["y"]) for p in self.strings[1]["spatial"]["placements"]}
		buttons = {p["id"].rsplit(".", 1)[1]: (p["x"], p["y"]) for p in self.switches[1]["spatial"]["placements"]}
		for button, socket in (("3", "star-top-left-rear"), ("4", "star-top-left-front")):
			self.assertLess(playfield_register.distance(buttons[button], string[socket]), 0.01, button)
		for button, lamp in (("1", 47), ("2", 65)):
			self.assertLess(playfield_register.distance(buttons[button], self.points(self.lamps[lamp])[0]), 0.01, button)

	def test_an_unfitted_lamp_in_play_is_refused(self) -> None:
		event = lambda time, number: {"time_s": time, "event": "lamp", "number": number, "state": 1}
		run = {"snapshots": [{"label": "boot", "time_s": 5.0}], "events": [event(1, 100), event(1, 86), event(6, 68), event(7, 70)]}
		runtime.check_lamps("game-end", run)
		for number, message in ((100, "unfitted lamps after power-up"), (72, "unexpected auxiliary lamps")):
			with self.subTest(number), self.assertRaisesRegex(ValueError, message):
				runtime.check_lamps("game-end", {**run, "events": [*run["events"], event(8, number)]})

	def test_a_serve_without_the_outhole_kicker_is_refused(self) -> None:
		event = lambda time, kind, number, state: {"time_s": time, "event": kind, "number": number, "state": state}
		events = [event(1, "switch", 8, 1), event(2, "solenoid", 7, 1), event(3, "switch", 8, 0)]
		runtime.check_serves("game-end", {"events": events})
		with self.assertRaises(ValueError):
			runtime.check_serves("game-end", {"events": [events[0], events[2], events[1]]})

	def test_the_auxiliary_board_is_strobed_with_selectors_0_to_5(self) -> None:
		scan = load(curator.AUX_SCAN_PATH)
		self.assertEqual({"flashgdn", "flashgda", "flashgdf", "flashgdv", "flashgfa", "flashgva"}, set(scan["drivers"]))
		for driver, item in scan["drivers"].items():
			self.assertEqual(("0x5114", list(range(6))), (item["loop_address"], item["selectors"]), driver)
		loop = bytes.fromhex("ce0210c6f0d788863d0f979186359791a60097880e085cc1f626ea")
		self.assertEqual(list(range(6)), aux_scan.scan({0x5000: loop})["selectors"])
		for address in curator.MIRROR_LAMPS:
			self.assertIn(curator.S_AUX_SCAN, self.lamps[address]["provenance"]["source_refs"], address)

	def test_general_illumination(self) -> None:
		self.assertEqual({1: 34, 2: None, 4: 3}, {a: d["physical"].get("quantity") for a, d in self.strings.items()})
		sockets = {key for key in curator.PHOTO_SEED["positions"] if key.startswith("gi.")}
		bumpers = {f"gi.general-illumination.{side}-thumper-bumper" for side in ("left", "right")}
		self.assertEqual(32, len(sockets))
		self.assertEqual({key.replace("gi.", "gi.general-illumination.") for key in sockets} | bumpers, {p["id"] for p in self.strings[1]["spatial"]["placements"]})
		self.assertEqual("used", self.lamps[14]["availability"])

	# --------------------------------------------------------------- spatial --
	def test_every_placement_is_validated_and_checked(self) -> None:
		placements = curator.placed(self.definition)
		self.assertEqual({"validated"}, {p["provenance"]["status"] for p in placements})
		self.assertEqual(len(placements), len({p["id"] for p in placements}))
		measured = {(p["x"], p["y"]) for p in curator.REGISTER["positions"].values()}
		table = {(curator.OBJECTS[name]["x"], curator.OBJECTS[name]["y"]) for name in {*curator.TABLE_OFFSETS, *curator.OPENING_OBJECTS}}
		banks = {f"{self.solenoids[a]['id']}.effect" for a in (1, 2, 3)}
		self.assertEqual(banks, {p["id"] for p in placements if (p["x"], p["y"]) not in measured | table} | {f"{self.solenoids[3]['id']}.effect"})

	def test_a_moved_table_object_is_refused(self) -> None:
		for name, axis, message in (("L43", "x", "L43: the table object lies"), ("sw17", "y", "sw17: the object lies outside")):
			objects = copy.deepcopy(curator.OBJECTS)
			objects[name][axis] -= 0.2
			with self.subTest(name), self.assertRaisesRegex(ValueError, message):
				curator.check_table_points(objects=objects)
		with self.assertRaisesRegex(ValueError, "has no check"):
			curator.from_table("x", "emitter", "L100a")

	def test_a_moved_read_is_refused(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in curator.OBJECTS.items()}
		for key in ("switch.36.rear", "lamp.68.1", "gi.sling-right-rear"):
			seed = copy.deepcopy(curator.PHOTO_SEED)
			position = seed["positions"][key]
			seed["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 200
			with self.subTest(key), self.assertRaisesRegex(ValueError, "do not confirm the measurement"):
				playfield_register.evaluate(seed, points)

	def test_a_measurement_outside_its_controls_is_refused(self) -> None:
		self.assertEqual(
			["gi.left-edge-1", "gi.left-edge-3", "gi.top-left", "gi.top-mid", "gi.top-right-1", "gi.top-right-2", "gi.top-target-slot", "lamp.59"],
			self.report["photo_register"]["extrapolated_checks"],
		)
		for key in self.report["photo_register"]["extrapolated_checks"]:
			self.assertEqual("playfield-scan", curator.PHOTO_SEED["positions"][key]["page"], key)
		seed = copy.deepcopy(curator.PHOTO_SEED)
		page = seed["pages"][seed["positions"]["switch.7"]["page"]]
		read = page["reads"][seed["positions"]["switch.7"]["read"]]["pixel"]
		near = sorted(page["controls"], key=lambda c: -abs(c["pixel"][1] - read[1]))
		page["controls"] = near[:len(near) // 2]
		with self.assertRaisesRegex(ValueError, "switch.7: measured outside the controls"):
			curator.check_measured_inside(seed)

	def test_spatial_report_matches_the_definition(self) -> None:
		self.assertEqual(file_digest(DEFINITION_PATH), self.report["definition_sha256"])
		self.assertEqual([], self.report["unresolved"])
		self.assertEqual({"validated": self.report["placement_count"]}, self.report["placement_status_counts"])

	# ----------------------------------------------------------- determinism --
	def run_curator(self, base: Path, mode: str) -> tuple[int, str]:
		arguments = ["curate", mode, "--knowledge", str(base / "k.md"), "--report-json", str(base / "r.json"), "--report-md", str(base / "r.md")]
		with (
			mock.patch.object(curator, "PARTIAL_PATH", base / "partial.json"), mock.patch.object(curator, "AUTHOR_READY_DIR", base / "ready"), mock.patch.object(curator, "AUTHOR_READY_PATH", base / "ready" / "d.json"),
			mock.patch.object(curator, "PROTOTYPE_PATH", base / "p.json"), mock.patch.object(curator, "PROTOTYPE_KNOWLEDGE_PATH", base / "p.md"),
			mock.patch.object(sys, "argv", arguments), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as stderr,
		):
			return curator.main(), stderr.getvalue()

	def test_curator_reproduces_the_artifacts_and_detects_drift(self) -> None:
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_flash_gordon.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			self.assertEqual((0, ""), self.run_curator(base, "--regenerate"))
			self.assertEqual(DEFINITION_PATH.read_bytes(), (base / "ready" / "d.json").read_bytes())
			self.assertEqual(PROTOTYPE_PATH.read_bytes(), (base / "p.json").read_bytes())
			self.assertEqual((0, ""), self.run_curator(base, "--check"))
			for name in ("k.md", "p.json"):
				kept = (base / name).read_bytes()
				(base / name).write_bytes(b"stale\n")
				code, errors = self.run_curator(base, "--check")
				self.assertEqual(1, code)
				self.assertIn("canonical content mismatch", errors)
				(base / name).write_bytes(kept)
			(base / "ready" / "d.json").write_bytes(b"{}\n")
			code, errors = self.run_curator(base, "--regenerate")
			self.assertEqual(2, code)
			self.assertIn("refusing to overwrite", errors)
			self.assertEqual(b"{}\n", (base / "ready" / "d.json").read_bytes())

	def test_a_partial_definition_stops_the_curator(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			(base / "partial.json").write_bytes(b"{}\n")
			for mode in ("--check", "--regenerate"):
				code, errors = self.run_curator(base, mode)
				self.assertEqual(2, code, mode)
				self.assertIn("a partial definition of the machine exists", errors)
				self.assertEqual(["partial.json"], [path.name for path in base.iterdir()])

	def test_scenarios_are_the_ones_that_were_run(self) -> None:
		for run in self.summary["runtime"]["raw_runs"]:
			self.assertEqual(run["scenario_sha256"], file_digest(ROOT / run["scenario_path"]), run["name"])

	# ------------------------------------------------- retained evidence roots --
	def test_runtime_summary_is_rebuilt_from_the_retained_runs(self) -> None:
		self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "flash_gordon_runtime_summary.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)

	def test_retained_table_matches_its_pins(self) -> None:
		base = self.root("PINMAME_VPX_SOURCES_ROOT") / "bally" / SLUG
		self.assertEqual(curator.TABLE_SHA, file_digest(base / "source" / "Flash Gordon (Bally 1981) 2.0.vpx"))
		self.assertEqual(curator.SCRIPT_SHA, file_digest(base / "extracted-vpxtool" / "script.vbs"))
		self.assertEqual(curator.SCAN_TABLE_SHA, file_digest(base / "scan-table" / "Flash Gordon (Bally 1981).vpx"))
		self.assertEqual(curator.SCAN_SHA, file_digest(base / "scan-table" / "FGPlayfield.png"))
		script = (base / "extracted-vpxtool" / "script.vbs").read_text(encoding="utf-8", errors="replace")
		for light in ("MING_001", "MING_002", "MING_003", "MING_004"):
			self.assertRegex(script, rf"(?m)^\s*Lampz\.MassAssign\(68\) = {light}\b")
		self.assertRegex(script, r"(?m)^\s*Lampz\.MassAssign\(100\) = L100a\b")

	def test_spatial_seed_matches_the_retained_extraction(self) -> None:
		from build_external_evidence_manifest import build_manifest

		extracted = self.root("PINMAME_VPX_SOURCES_ROOT") / "bally" / SLUG / "extracted-vpxtool"
		manifest = build_manifest(extracted, "flashgdn")
		self.assertEqual((curator.EXTRACTION_FILE_COUNT, curator.EXTRACTION_BYTE_COUNT), (len(manifest["files"]), sum(item["size"] for item in manifest["files"])))
		retained = extracted.with_name("extracted-vpxtool.manifest.json")
		self.assertEqual(curator.SEED["extraction_manifest_sha256"], file_digest(retained))
		self.assertEqual(load(retained)["files"], manifest["files"])
		width, height = curator.BOUNDS["right"], curator.BOUNDS["bottom"]
		for name, item in curator.OBJECTS.items():
			value = next(iter(load(extracted / item["file"]).values()))
			self.assertEqual(name.lower(), value["name"].lower())
			if item["method"] in ("center", "position"):
				x, y = value[item["method"]]["x"], value[item["method"]]["y"]
			else:
				drawn = value["drag_points"]
				x, y = (sum(p[axis] for p in drawn) / len(drawn) for axis in ("x", "y"))
			self.assertEqual((item["raw_x"], item["raw_y"], item["x"], item["y"]), (round(x, 4), round(y, 4), round(x / width, 6), round(y / height, 6)), name)

	def test_retained_documents_and_photographs_match_their_pins(self) -> None:
		folder = self.root("PINMAME_MANUALS_ROOT") / "by-machine" / MACHINE_ID
		self.assertEqual(curator.MANUAL_SHA, file_digest(folder / f"archive-{curator.MANUAL_ITEM}" / curator.MANUAL_NAME))
		self.assertEqual(curator.IPDB_PAGE_SHA, file_digest(folder / "ipdb-874" / "ipdb874.html"))
		for page, (_, _, name, digest, _) in curator.PHOTO_RECORDS.items():
			self.assertEqual(digest, file_digest(folder / "pinside" / name), page)

	def test_a_retained_run_with_a_late_input_is_refused(self) -> None:
		folder = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / runtime.RUNS

		def refused(name: str, change) -> None:
			run = runtime.load(folder, name)
			runtime.observe(name, run)
			change(run)
			run["events"].sort(key=lambda item: item["time_s"])
			with self.subTest(name=name), self.assertRaises(ValueError):
				runtime.observe(name, run)

		def press_after_the_coils(run: dict) -> None:
			events = run["events"]
			press = next(e for e in events if e["event"] == "switch" and e["number"] == 82 and e["state"])
			press["time_s"] = next(e["time_s"] for e in events if e["event"] == "solenoid" and e["number"] == 46 and e["time_s"] > press["time_s"]) + 0.01

		def closure_after_the_reading(run: dict) -> None:
			events = run["events"]
			closed, opened = (next(e for e in events if e["event"] == "switch" and e["number"] == 1 and e["state"] == state) for state in (1, 0))
			closed["time_s"] = opened["time_s"] - 0.01

		def special_stays_dark(run: dict) -> None:
			for snapshot in run["snapshots"]:
				if "bank 5" in snapshot["label"]:
					snapshot["active_lamps"] = [lamp for lamp in snapshot["active_lamps"] if lamp != 31]

		refused("flippers-and-tilt", press_after_the_coils)
		refused("switch-test", closure_after_the_reading)
		refused("outlane-specials", special_stays_dark)

	def test_retained_reads_match_their_manifest(self) -> None:
		folder = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "flash-gordon" / "callout-check"
		self.assertEqual(curator.PHOTO_SEED["retained_artifacts"]["manifest_sha256"], file_digest(folder / "manifest.json"))
		for entry in load(folder / "manifest.json")["files"]:
			self.assertEqual(entry["sha256"], file_digest(folder / entry["path"]), entry["path"])


if __name__ == "__main__":
	unittest.main()
