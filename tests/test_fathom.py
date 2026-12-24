"""Fail-closed tests for the Bally Fathom (1981) definition.

The printed solenoid numbers are the ROM's test order, a relay behind a lamp address gives five solenoid
addresses a second coil, one solenoid address is a switch strobe, and the retained table exchanges two
bumper lamps and two inserts. Each fact is asserted on its own, against the retained runtime summary where
the ROM decided it. Tests that need the external evidence roots skip cleanly when those roots are not
configured.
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
import curate_fathom as curator  # noqa: E402
import fathom_option_switches as option_switches  # noqa: E402
import fathom_runtime_summary as runtime  # noqa: E402
import photo_cameras  # noqa: E402
import playfield_register  # noqa: E402

MACHINE_ID = "bally.fathom.1981"
SLUG = "fathom-1981"
DEFINITION_PATH = ROOT / "machines" / "author-ready" / "bally" / f"{SLUG}.json"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / f"{SLUG}.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / f"{SLUG}.md"
SUMMARY_PATH = ROOT / "evidence" / "runtime" / "by35" / f"{SLUG}-harness.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / MACHINE_ID
SCENARIOS = ROOT / "tools" / "harness-scenarios" / "by35"
OPTION_SCENARIO = SCENARIOS / "fathom-option-switches.json"
OPTION_RUNS_MANIFEST = "34e6edfe3cfb3e637daf10f3033d15ac971bccbb0392239b661691197554562b"

SWITCH_TO_COIL = {36: 12, 37: 11, 38: 10, 39: 9, 40: 8}
# Solenoid -> what it does with the expander relay at rest, and the in-line target it knocks down with the relay energized.
SHARED = {1: ((42, 43, 44), 48), 2: (tuple(range(27, 33)), 47), 3: ((33, 34, 35), 46), 13: ((4,), 44), 14: ((5,), 43)}
CABINET_SWITCHES = {6, 7, 9, 10, 11, 16}
BACKBOX_LAMPS = {11, 13, 27, 29, 45, 61}
EXPANDER = 47
FITTED_AUXILIARY = {65, 66, 81, 82, 97, 98, 113}
AUXILIARY = {64 + 16 * d + a + 1 for d in range(4) for a in range(8)}
# Ids published before this definition was promoted; matrix positions, option switches and auxiliary lamps are numbered.
PUBLISHED = {
	*(f"switch.matrix-{n}" for n in range(1, 49)), *(f"switch.dip-{n}" for n in range(1, 33)), *(f"lamp.aux-{n}" for n in AUXILIARY),
	"device.3-middle-drop-target-reset-3rd-green-inline-drop-target", "device.3-top-drop-target-reset-1st-green-inline-drop-target", "device.3rd-blue-inline-drop-target",
	"device.6-drop-target-reset-2nd-green-inline-drop-target", "device.bottom-thumper-bumper", "device.coin-lockout-door", "device.k1-relay-flipper-enable", "device.knocker",
	"device.left-slingshot", "device.left-thumper-bumper", "device.lower-left-flipper-coil", "device.lower-right-and-upper-right-flipper-coils", "device.outhole-kicker",
	"device.right-inline-drop-target-reset", "device.right-saucer-kicker-2nd-blue-inline-drop-target", "device.right-slingshot", "device.right-thumper-bumper",
	"device.sixth-switch-column-strobe-st-5", "device.top-saucer-kicker-1st-blue-inline-drop-target", "device.unused-continuous-output-cont-2",
	"device.unused-momentary-solenoid-5", "display.credits", "display.match-ball-in-play", "display.player-1-score", "display.player-2-score", "display.player-3-score",
	"display.player-4-score", "lamp.10k-blue-bonus-20", "lamp.10k-green-bonus-24", "lamp.1k-blue-bonus-2", "lamp.1k-green-bonus-6", "lamp.2k-blue-bonus-18",
	"lamp.2k-green-bonus-22", "lamp.3k-blue-bonus-34", "lamp.3k-green-bonus-38", "lamp.3x-blue-bonus-5", "lamp.3x-green-bonus-9", "lamp.4k-blue-bonus-50",
	"lamp.4k-green-bonus-54", "lamp.4x-blue-bonus-21", "lamp.4x-green-bonus-25", "lamp.50k-left-return-lane-49", "lamp.50k-right-return-lane-1", "lamp.55k-blue-bonus-53",
	"lamp.55k-green-bonus-57", "lamp.5k-blue-bonus-3", "lamp.5k-green-bonus-7", "lamp.5x-blue-bonus-37", "lamp.5x-green-bonus-41", "lamp.6k-blue-bonus-19",
	"lamp.6k-green-bonus-23", "lamp.7k-blue-bonus-35", "lamp.7k-green-bonus-39", "lamp.8k-blue-bonus-51", "lamp.8k-green-bonus-55", "lamp.9k-blue-bonus-4",
	"lamp.9k-green-bonus-8", "lamp.a-b-c-special-58", "lamp.a-lane-42", "lamp.advance-blue-bonus-52", "lamp.advance-green-bonus-36", "lamp.b-lane-26", "lamp.ball-in-play-13",
	"lamp.bonus-special-63", "lamp.bottom-thumper-bumper-28", "lamp.c-lane-10", "lamp.credit-indicator-59", "lamp.double-playfield-scores-14", "lamp.extra-ball-62",
	"lamp.game-over-45", "lamp.high-score-to-date-29", "lamp.in-sequence-46", "lamp.left-out-special-33", "lamp.left-thumper-bumper-44", "lamp.match-27",
	"lamp.release-cave-captive-ball-56", "lamp.release-lagoon-captive-ball-40", "lamp.right-out-special-17", "lamp.right-saucer-arrow-31", "lamp.right-thumper-bumper-12",
	"lamp.same-player-shoot-again-43", "lamp.shoot-again-11", "lamp.solenoid-expander-relay-drive-47", "lamp.spinner-60", "lamp.tilt-61", "lamp.top-saucer-lane-arrow-15",
	"lamp.triple-playfield-scores-30", "mechanism.blue-inline-bank", "mechanism.captive-balls", "mechanism.flippers", "mechanism.green-inline-bank",
	"mechanism.left-six-bank", "mechanism.middle-three-bank", "mechanism.outhole-and-trough", "mechanism.right-saucer", "mechanism.slingshots", "mechanism.solenoid-expander",
	"mechanism.spinner", "mechanism.thumper-bumpers", "mechanism.top-saucer", "relationship.expander-gates-3-middle-drop-target-reset-3rd-green-inline-drop-target",
	"relationship.expander-gates-3-top-drop-target-reset-1st-green-inline-drop-target", "relationship.expander-gates-6-drop-target-reset-2nd-green-inline-drop-target",
	"relationship.expander-gates-right-saucer-kicker-2nd-blue-inline-drop-target", "relationship.expander-gates-top-saucer-kicker-1st-blue-inline-drop-target",
	"relationship.flipper-enable-gates-left-flipper", "relationship.flipper-enable-gates-right-flippers", "switch.cpu-diagnostic", "switch.self-test",
	"switch.sound-diagnostic",
}
PUBLISHED_PLACEMENTS = {
	"device.3-middle-drop-target-reset-3rd-green-inline-drop-target.effect", "device.3-top-drop-target-reset-1st-green-inline-drop-target.effect",
	"device.3rd-blue-inline-drop-target.effect", "device.6-drop-target-reset-2nd-green-inline-drop-target.effect", "device.bottom-thumper-bumper.effect",
	"device.left-slingshot.effect", "device.left-thumper-bumper.effect", "device.lower-left-flipper-coil.effect", "device.lower-right-and-upper-right-flipper-coils.effect.1",
	"device.lower-right-and-upper-right-flipper-coils.effect.2", "device.outhole-kicker.effect", "device.right-inline-drop-target-reset.effect",
	"device.right-saucer-kicker-2nd-blue-inline-drop-target.effect", "device.right-slingshot.effect", "device.right-thumper-bumper.effect",
	"device.top-saucer-kicker-1st-blue-inline-drop-target.effect", "lamp.10k-blue-bonus-20.emitter", "lamp.10k-green-bonus-24.emitter", "lamp.1k-blue-bonus-2.emitter",
	"lamp.1k-green-bonus-6.emitter", "lamp.2k-blue-bonus-18.emitter", "lamp.2k-green-bonus-22.emitter", "lamp.3k-blue-bonus-34.emitter", "lamp.3k-green-bonus-38.emitter",
	"lamp.3x-blue-bonus-5.emitter", "lamp.3x-green-bonus-9.emitter", "lamp.4k-blue-bonus-50.emitter", "lamp.4k-green-bonus-54.emitter", "lamp.4x-blue-bonus-21.emitter",
	"lamp.4x-green-bonus-25.emitter", "lamp.50k-left-return-lane-49.emitter", "lamp.50k-right-return-lane-1.emitter", "lamp.55k-blue-bonus-53.emitter",
	"lamp.55k-green-bonus-57.emitter", "lamp.5k-blue-bonus-3.emitter", "lamp.5k-green-bonus-7.emitter", "lamp.5x-blue-bonus-37.emitter", "lamp.5x-green-bonus-41.emitter",
	"lamp.6k-blue-bonus-19.emitter", "lamp.6k-green-bonus-23.emitter", "lamp.7k-blue-bonus-35.emitter", "lamp.7k-green-bonus-39.emitter", "lamp.8k-blue-bonus-51.emitter",
	"lamp.8k-green-bonus-55.emitter", "lamp.9k-blue-bonus-4.emitter", "lamp.9k-green-bonus-8.emitter", "lamp.a-b-c-special-58.emitter", "lamp.a-lane-42.emitter",
	"lamp.advance-blue-bonus-52.emitter.1", "lamp.advance-blue-bonus-52.emitter.2", "lamp.advance-green-bonus-36.emitter.1", "lamp.advance-green-bonus-36.emitter.2",
	"lamp.aux-113.emitter", "lamp.aux-65.emitter", "lamp.aux-81.emitter", "lamp.aux-97.emitter", "lamp.b-lane-26.emitter", "lamp.bonus-special-63.emitter",
	"lamp.bottom-thumper-bumper-28.emitter", "lamp.c-lane-10.emitter", "lamp.credit-indicator-59.emitter", "lamp.double-playfield-scores-14.emitter",
	"lamp.extra-ball-62.emitter", "lamp.in-sequence-46.emitter", "lamp.left-out-special-33.emitter", "lamp.left-thumper-bumper-44.emitter",
	"lamp.release-cave-captive-ball-56.emitter", "lamp.release-lagoon-captive-ball-40.emitter", "lamp.right-out-special-17.emitter", "lamp.right-saucer-arrow-31.emitter",
	"lamp.right-thumper-bumper-12.emitter", "lamp.spinner-60.emitter", "lamp.top-saucer-lane-arrow-15.emitter", "lamp.triple-playfield-scores-30.emitter",
	"switch.matrix-1.sensor", "switch.matrix-12.sensor", "switch.matrix-13.sensor", "switch.matrix-14.sensor", "switch.matrix-17.sensor", "switch.matrix-18.sensor",
	"switch.matrix-19.sensor.1", "switch.matrix-19.sensor.2", "switch.matrix-2.sensor", "switch.matrix-20.sensor.1", "switch.matrix-20.sensor.2", "switch.matrix-20.sensor.3",
	"switch.matrix-21.sensor", "switch.matrix-22.sensor", "switch.matrix-23.sensor", "switch.matrix-24.sensor", "switch.matrix-25.sensor", "switch.matrix-26.sensor",
	"switch.matrix-27.sensor", "switch.matrix-28.sensor", "switch.matrix-29.sensor", "switch.matrix-3.sensor", "switch.matrix-30.sensor", "switch.matrix-31.sensor",
	"switch.matrix-32.sensor", "switch.matrix-33.sensor", "switch.matrix-34.sensor", "switch.matrix-35.sensor", "switch.matrix-36.sensor", "switch.matrix-37.sensor",
	"switch.matrix-38.sensor", "switch.matrix-39.sensor", "switch.matrix-4.sensor", "switch.matrix-40.sensor", "switch.matrix-42.sensor", "switch.matrix-43.sensor",
	"switch.matrix-44.sensor", "switch.matrix-46.sensor", "switch.matrix-47.sensor", "switch.matrix-48.sensor", "switch.matrix-5.sensor",
}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def file_digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_rows(name: str) -> list[list[str]]:
	"""The cells of every table row of an excerpt."""
	text = (EXCERPTS / f"{name}.md").read_text(encoding="utf-8")
	return [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in text.splitlines() if line.startswith("| ") and not line.startswith("| ---")]


class FathomTests(unittest.TestCase):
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
		*_, label = [item["label"] for item in self.runs[run]["named_action_observations"] if item["label"].split(":")[0] == step]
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
			(MACHINE_ID, "Fathom", "Bally", 1981, 829, "GrPO3-M9Rpx", "1233"),
			tuple(machine[key] for key in ("id", "name", "manufacturer", "year", "ipdb_id", "opdb_id", "model_number")),
		)
		self.assertEqual("pinmame.by35", self.definition["controller"]["platform"])
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse(PARTIAL_PATH.exists())
		(entry,) = [m for m in load(ROOT / "catalog" / "pinmame.json")["machines"] if m["id"] == MACHINE_ID]
		self.assertEqual(100, entry["completion_score"])
		self.assertIn("**author ready**", KNOWLEDGE_PATH.read_text(encoding="utf-8"))
		self.assertIn("| IPD No. | 829, August, 1981, 4 Players |", (EXCERPTS / "ipdb-machine-page.md").read_text(encoding="utf-8"))

	def test_drivers(self) -> None:
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"fathom", "fathoma", "fathomb"}, set(drivers))
		self.assertEqual({"identical"}, {d["physical_compatibility"] for d in drivers.values()})
		self.assertEqual([None, "fathom", "fathom"], [drivers[name].get("clone_of") for name in ("fathom", "fathoma", "fathomb")])
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d["machine_id"] == MACHINE_ID})
		self.assertEqual(["fathom"], self.summary["driver_ids"])
		self.assertEqual(set(drivers), set(load(curator.AUX_SCAN_PATH)["drivers"]))
		self.assertEqual(set(drivers), set(load(curator.OPTION_SEED_PATH)["roms"]))

	def test_published_ids_remain(self) -> None:
		ids = [d["id"] for key in ("inputs", "outputs", "displays", "mechanisms", "relationships") for d in self.definition[key]]
		self.assertEqual(len(ids), len(set(ids)))
		self.assertEqual(set(), PUBLISHED - set(ids))
		self.assertEqual(set(), PUBLISHED_PLACEMENTS - {p["id"] for p in curator.placed(self.definition)})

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
		self.assertEqual({p.name for p in EXCERPTS.iterdir()}, {Path(e[key]).name for e in excerpts for key in ("path", "image") if key in e})

	# ----------------------------------------------------------- solenoids --
	def test_printed_test_numbers_are_paired_by_the_rom(self) -> None:
		printed = {int(row[0]): row[1] for row in table_rows("self-test-tables")[1:22]}
		self.assertEqual(set(range(1, 22)), set(printed))
		self.assertEqual(set(printed), set(runtime.SOLENOID_TEST))
		for test, (public, energized) in runtime.SOLENOID_TEST.items():
			device = self.solenoids[public]
			self.assertIn({"namespace": "manual.self-test", "value": f"{test:02d}"}, device["aliases"], test)
			words = set(re.findall(r"[a-z0-9#]+", device["label"].lower()))
			self.assertLessEqual(set(re.findall(r"[a-z0-9#]+", printed[test].lower())), words, test)
			if public in SHARED:
				self.assertEqual("INLINE" in printed[test], energized, test)
		self.assertEqual(21, sum(alias["namespace"] == "manual.self-test" for device in self.solenoids.values() for alias in device["aliases"]))

	def test_solenoid_addresses(self) -> None:
		self.assertEqual({*range(1, 16), *range(17, 21), 45, 46, 47, 48}, set(self.solenoids))
		self.assertEqual({5, 17}, {a for a, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertEqual({45, 47}, {a for a, d in self.solenoids.items() if d["kind"] == "virtual"})
		self.assertEqual({19}, {a for a, d in self.solenoids.items() if d["kind"] == "relay"})
		self.assertEqual({20}, {a for a, d in self.solenoids.items() if d["kind"] == "control_signal"})

	def test_coil_wiring_follows_the_sheets(self) -> None:
		decoded = {int(row[0]) + 1: row[5] for row in table_rows("solenoid-driver-a3") if len(row) == 6 and row[5].startswith("Q")}
		self.assertEqual(set(range(1, 16)), set(decoded))
		wires = {row[2].strip("`"): row[1] for row in table_rows("playfield-wiring") if len(row) == 3 and row[2].startswith("`A3J")}
		fed = {curator.did(a) for a in SHARED}
		for address, transistor in decoded.items():
			device = self.solenoids[address]
			if device["availability"] == "unused":
				self.assertIn(f"{transistor} runs to", device["physical"]["notes"], address)
				continue
			wiring = device["wiring"]
			self.assertEqual(transistor, wiring["driver_transistor"], address)
			self.assertEqual(device["id"] in fed, "expander" in wiring["power_connection"], address)
			if address != 6:
				self.assertEqual(wires[wiring["drive_connection"]], wiring["drive_wire"], address)
		cabinet = (EXCERPTS / "schematic-cabinet-and-power.md").read_text(encoding="utf-8")
		for address in (6, 18):
			self.assertIn(self.solenoids[address]["wiring"]["drive_connection"], cabinet)

	def test_the_expander_relay_gives_five_drivers_a_second_coil(self) -> None:
		relay = self.lamps[EXPANDER]
		self.assertEqual(("relay", "not_applicable"), (relay["kind"], relay["spatial"]["status"]))
		gated = {r["destination"] for r in self.definition["relationships"] if r["kind"] == "relay_gated" and r["source"] == relay["id"]}
		self.assertEqual({self.solenoids[a]["id"] for a in SHARED}, gated)
		tests = {public: {energized for coil, energized in runtime.SOLENOID_TEST.values() if coil == public} for public in range(1, 20)}
		self.assertEqual(set(SHARED), {public for public, states in tests.items() if states == {True, False}})
		for address, (rest, target) in SHARED.items():
			first, second = self.points(self.solenoids[address])
			parts = [self.points(self.switches[n])[0] for n in rest]
			self.assertAlmostEqual(sum(p[0] for p in parts) / len(parts), first[0], 5)
			self.assertAlmostEqual(sum(p[1] for p in parts) / len(parts), first[1], 5)
			self.assertEqual(self.points(self.switches[target])[0], second, address)
			label = self.solenoids[address]["label"].lower()
			ordinal, colour = re.match(r"(\w+) (Blue|Green)", self.switches[target]["label"]).groups()
			self.assertIn(f"{ordinal} {colour}".lower(), label, address)
		self.assertEqual(self.points(self.switches[42]), self.points(self.solenoids[15]))

	def test_the_six_target_bank_knocks_the_in_line_targets_down(self) -> None:
		steps = self.steps("six-bank")
		for ordinal, blue, green in (("1st", 13, 1), ("2nd", 14, 2), ("3rd", 15, 3)):
			self.assertEqual([blue], steps[f"public 27 target F down for the {ordinal} in-line targets"])
			self.assertIn(green, steps[f"public 28 target E down for the {ordinal} in-line targets"])
		self.assertIn("13 (1st) and 14 (2nd)", next(m for m in self.definition["mechanisms"] if m["id"] == "mechanism.blue-inline-bank")["behavior"])

	def test_a_saucer_traps_a_ball_until_the_third_target_falls(self) -> None:
		steps = self.steps("multiball")
		self.assertEqual(([1], [4]), (steps["the blue in-line bank is raised"], steps["the green in-line bank is raised"]))
		self.assertEqual(([7], [7]), (steps["the outhole kicker serves another ball"], steps["the outhole kicker serves the last ball"]))
		for first, last, coil, release in ((44, 42, 13, 40), (48, 46, 14, 56)):
			keys = {n: next(k for k in steps if k.startswith(f"public {n} ") and k.endswith("target down")) for n in (first, last)}
			self.assertEqual(([], [coil]), (steps[keys[first]], steps[keys[last]]))
			middle = next(k for k in steps if k.startswith(f"public {first - 1} ") and k.endswith("target down"))
			self.assertIn(release, self.lit("multiball", middle))
		self.assertLessEqual({14}, self.lit("multiball", "the top saucer is empty"))
		self.assertLessEqual({30}, self.lit("multiball", "the right saucer is empty"))

	def test_switches_fire_their_own_coils(self) -> None:
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["kind"] == "direct"}
		self.assertEqual({(self.switches[s]["id"], self.solenoids[c]["id"]) for s, c in SWITCH_TO_COIL.items()}, relationships)
		steps = self.steps("lanes-and-bumpers")
		for switch, coil in SWITCH_TO_COIL.items():
			(key,) = [key for key in steps if key.startswith(f"public {switch} ")]
			self.assertEqual([coil], steps[key], switch)

	def test_flippers(self) -> None:
		self.assertEqual({82, 84}, {a for a in range(81, 89) if self.switches[a]["availability"] == "used"})
		self.assertEqual((2, 1), (len(self.points(self.solenoids[46])), len(self.points(self.solenoids[48]))))
		self.assertIn("no output of its own", self.solenoids[46]["physical"]["notes"])
		steps = self.steps("flippers-and-tilt")
		self.assertEqual(([45, 46], [47, 48]), (steps["right button held in play"], steps["left button held in play"]))
		self.assertEqual(([], []), (steps["right button held after the tilt"], steps["left button held after the tilt"]))
		# The right button's second contact is a matrix switch: it moves the lane letter and drives no flipper.
		self.assertEqual([], steps["right button's matrix contact held in play"])
		self.assertEqual({10}, self.lit("flippers-and-tilt", "right button's matrix contact held in play"))

	# ------------------------------------------------------------ switches --
	def test_switch_inventory(self) -> None:
		self.assertEqual({-7, -6, -5, *range(1, 49), *range(81, 89)}, set(self.switches))
		self.assertEqual({8, 41, 45, 81, 83, 85, 86, 87, 88}, {a for a, d in self.switches.items() if d["availability"] == "unused"})
		self.assertEqual({False}, {d["normally_closed"] for d in self.switches.values() if d["availability"] == "used"})
		quantities = {3: 2, 15: 3, 16: 2, 19: 2, 20: 3, 36: 2, 37: 2}
		self.assertEqual(quantities, {a: d["physical"]["quantity"] for a, d in self.switches.items() if "quantity" in d["physical"]})
		self.assertEqual(CABINET_SWITCHES, {a for a, d in self.switches.items() if 0 < a < 49 and d["availability"] == "used" and d["spatial"]["status"] == "not_applicable"})
		# Two of the three tilt contacts are in the cabinet.
		placed = {a: 1 if a == 15 else n for a, n in quantities.items() if a != 16}
		self.assertEqual(placed, {a: len(self.points(self.switches[a])) for a in placed})

	def test_switches_follow_the_manual_and_the_matrix_sheet(self) -> None:
		rows = table_rows("self-test-tables")
		printed = {int(row[0]): row[1] for row in rows[23:]}
		self.assertEqual(set(range(1, 49)), set(printed))
		self.assertEqual({8, 41, 45}, {n for n in printed if n not in curator.SWITCHES})
		self.assertEqual({number: item[2] for number, item in curator.SWITCHES.items()}, {n: text for n, text in printed.items() if n in curator.SWITCHES})
		sheet = table_rows("playfield-wiring")
		strobes, returns = ({row[0].strip("`"): [row[2].strip("`"), row[1]] for row in sheet if re.match(rf"`{kind} \d`", row[0])} for kind in ("ST", "I"))
		self.assertEqual((6, 8), (len(strobes), len(returns)))
		for number, device in self.switches.items():
			if not 0 < number < 49 or number in CABINET_SWITCHES - {7} or device["availability"] == "unused":
				continue
			strobe, line = divmod(number - 1, 8)
			wiring = device["wiring"]
			self.assertEqual([wiring["control_connection"], wiring["control_wire"]], strobes[f"ST {strobe}"], number)
			self.assertEqual([wiring["return_connection"], wiring["return_wire"]], returns[f"I {line}"], number)

	def test_the_sixth_column_is_strobed_by_solenoid_20(self) -> None:
		strobe = self.solenoids[20]
		self.assertEqual("A4J4-8", strobe["wiring"]["drive_connection"])
		self.assertEqual({"A4J4-8"}, {self.switches[n]["wiring"]["control_connection"] for n in range(41, 49) if self.switches[n]["availability"] == "used"})
		self.assertNotIn("placements", strobe["spatial"])

	def test_the_outer_lanes_are_the_return_lanes(self) -> None:
		x = lambda device: self.points(device)[0][0]
		self.assertLess(x(self.switches[24]), x(self.switches[23]))
		self.assertGreater(x(self.switches[21]), x(self.switches[22]))
		for lamp, switch in ((49, 24), (33, 23), (17, 22), (1, 21)):
			self.assertAlmostEqual(x(self.lamps[lamp]), x(self.switches[switch]), 1)
			self.assertLess(playfield_register.distance(self.points(self.lamps[lamp])[0], self.points(self.switches[switch])[0]), 0.065, lamp)

	def test_the_trough_runs_from_the_outhole_to_the_left(self) -> None:
		(outhole,), (second,), (third, extra) = (self.points(self.switches[n]) for n in (1, 2, 3))
		self.assertGreater(outhole[0], second[0])
		self.assertGreater(second[0], third[0])
		self.assertGreater(extra[0], outhole[0])

	def test_the_switch_test_shows_every_address(self) -> None:
		scenario = load(SCENARIOS / "fathom-switch-test.json")
		self.assertLessEqual(set(range(1, 49)), {item.get("switch") for item in scenario["actions"]})
		self.assertIn("Every address 1-48 was closed", self.runs["switch-test"]["note"])

	# --------------------------------------------------------- option switches --
	def test_option_switches_follow_the_manual(self) -> None:
		self.assertEqual(set(range(1, 33)), set(self.dips))
		self.assertEqual({"validated"}, {d["provenance"]["status"] for d in self.dips.values()})
		self.assertEqual(32, len({d["label"] for d in self.dips.values()}))
		rows = {row[0]: row[1] for row in table_rows("game-adjustments") if len(row) == 2}
		undocumented = {int(key[1:]) for key, text in rows.items() if text == "*not documented in this manual*"}
		self.assertEqual({14, 15, 21}, undocumented)
		self.assertEqual(undocumented, {n for n, d in self.dips.items() if d["availability"] == "unused"})
		self.assertIn("`32 31`: OFF ON = 5, ON OFF = 4, OFF OFF = 3, ON ON = 2.", rows["S31, S32"])
		self.assertIn("S31 ON alone 5 balls; S32 ON alone 4; both OFF 3; both ON 2", self.dips[31]["physical"]["notes"])
		self.assertIn("`26 25`: OFF OFF = 10, OFF ON = 15, ON OFF = 25, ON ON = 40.", rows["S25, S26"])
		self.assertIn("both OFF 10 credits; S25 ON 15; S26 ON 25; both ON 40", self.dips[25]["physical"]["notes"])

	def test_the_program_does_not_use_the_undocumented_option_switches(self) -> None:
		seed = load(curator.OPTION_SEED_PATH)
		for driver, item in seed["roms"].items():
			self.assertLessEqual({14, 15, 21}, set(item["never_tested"]), driver)
			self.assertEqual(set(range(9, 25)), {*item["tested"], *item["never_tested"]}, driver)
		self.assertEqual([14, 15, 21, 24], seed["roms"]["fathomb"]["never_tested"])
		runs = seed["runs"]
		self.assertEqual({"none", "none-again", "s14", "s15", "s21", "s14-s15-s21", "control-s16", "control-s24"}, set(runs))
		for name, run in runs.items():
			if name != "none":
				self.assertEqual(name.startswith("control"), any(run["differences"].values()), name)
		self.assertEqual([[20, 21], [14, 20, 21], [15, 20, 21], [20], [14, 15, 20]], [runs[name]["switches_on"] for name in ("none", "s14", "s15", "s21", "s14-s15-s21")])

	def test_a_program_that_reads_an_idle_switch_is_noticed(self) -> None:
		# LDAA $48, ANDA #$20, BEQ: the program would test S14.
		memory = bytearray(0x10000)
		memory[0x2000:0x2006] = bytes.fromhex("964884202702")
		for at, code in ((option_switches.COPY_AT, option_switches.COPY_LOOP), (option_switches.BRANCH_AT, option_switches.BRANCH), (option_switches.COIN_AT, option_switches.COIN)):
			memory[at:at + len(code)] = code
		memory[0x5086:0x5088] = bytes(option_switches.COIN_ROUTINE[0].to_bytes(2, "big"))
		begin, end = option_switches.COIN_ROUTINE
		with mock.patch.object(option_switches, "COIN_ROUTINE_SHA256", hashlib.sha256(memory[begin:end]).hexdigest()):
			(found,) = option_switches.reads(memory, [(0x2000, 0x2006)])
		self.assertEqual(("$2000", [14]), (found["address"], found["switches"]))
		with self.assertRaises(SystemExit):
			option_switches.reads(memory, [(0x2000, 0x2006)])

	# ---------------------------------------------------------------- lamps --
	def test_lamp_addresses(self) -> None:
		main = {n for n in range(1, 64) if n % 16}
		self.assertEqual(main | AUXILIARY | set(curator.MIRROR_LAMPS), set(self.lamps))
		self.assertEqual((AUXILIARY - FITTED_AUXILIARY) | set(curator.MIRROR_LAMPS), {a for a, d in self.lamps.items() if d["availability"] == "unused"})
		self.assertEqual(BACKBOX_LAMPS | {EXPANDER}, {a for a, d in self.lamps.items() if d["availability"] == "used" and d["spatial"]["status"] == "not_applicable"})
		used = [d for d in self.lamps.values() if d["availability"] == "used"]
		self.assertEqual(67, len(used))
		self.assertEqual(len(used), len({d["wiring"]["drive_connection"] for d in used}))
		self.assertEqual({36: 2, 52: 2, 66: 2, 82: 2, 98: 2}, {a: d["physical"]["quantity"] for a, d in self.lamps.items() if "quantity" in d["physical"]})

	def test_lamp_drivers_match_the_driver_sheets(self) -> None:
		decoded, functions, fitted = {}, {}, {}
		for row in table_rows("lamp-driver-a5"):
			if len(row) == 5 and row[0].isdigit():
				decoded |= {16 * line + int(row[0]) + 1: transistor for line, transistor in enumerate(row[1:])}
		self.assertEqual({n for n in range(1, 64) if n % 16}, set(decoded))
		for row in table_rows("auxiliary-lamp-driver-a9"):
			if len(row) == 6 and row[0].isdigit() and row[2].startswith("R"):
				decoded |= {64 + 16 * line + int(row[0]) + 1: text.split("-> ")[1] for line, text in enumerate(row[2:])}
			if len(row) == 4 and re.fullmatch(r"Q\d+", row[0]) and "output" in row[1]:
				fitted[row[0]] = f"A9{row[2].strip('`')}"
			if len(row) == 8:
				functions |= {row[i]: f"A9{row[i + 1].strip('`')}" for i in range(0, 8, 2) if row[i].startswith("Q")}
		self.assertEqual((60 + 28, 7, 21), (len(decoded), len(fitted), len(functions)))
		for number, transistor in decoded.items():
			lamp = self.lamps[number]
			if lamp["availability"] == "unused":
				self.assertIn(f"SCR {transistor} runs to {functions[transistor]},", lamp["physical"]["notes"], number)
				continue
			self.assertEqual(transistor, lamp["wiring"]["driver_transistor"], number)
			if number > 64:
				self.assertEqual(fitted[transistor], lamp["wiring"]["drive_connection"], number)

	def test_lamp_wires_match_the_sheets(self) -> None:
		rows = {}
		for row in table_rows("playfield-wiring"):
			if len(row) == 3 and re.match(r"`A[59]J\d-\d+`", row[1]) and row[2] != "`N/U`":
				rows[row[1].strip("`")] = (row[0], row[2].strip("`"))
		playfield = {a: d for a, d in self.lamps.items() if d["availability"] == "used" and a not in BACKBOX_LAMPS}
		self.assertEqual({d["wiring"]["drive_connection"] for d in playfield.values()}, set(rows))
		for number, lamp in playfield.items():
			wire, function = rows[lamp["wiring"]["drive_connection"]]
			self.assertEqual(wire, lamp["wiring"]["drive_wire"], number)
			if number != EXPANDER:
				self.assertEqual(function, curator.LAMPS[number][4], number)
		box = {row[1]: row[2] for row in table_rows("schematic-back-box") if len(row) == 3 and row[1].startswith("A5J2")}
		for number in BACKBOX_LAMPS:
			wiring = self.lamps[number]["wiring"]
			self.assertEqual(box[wiring["drive_connection"]], wiring["drive_wire"], number)

	def test_each_lane_letter_lights_its_bumper(self) -> None:
		# The retained table exchanges 12 and 28; the ROM's letters, the wiring and the photograph agree with the manual.
		for switch, letter, lamp, bumper, name in ((14, 42, 44, 40, "Left"), (13, 26, 28, 39, "Bottom"), (12, 10, 12, 38, "Right")):
			step = "public 13 B lane" if switch == 13 else f"public {switch} {'A' if switch == 14 else 'C'} lane, round 1"
			self.assertIn(lamp, self.lit("lanes-and-bumpers", step))
			self.assertEqual(self.points(self.switches[bumper]), self.points(self.lamps[lamp]))
			self.assertTrue(self.lamps[lamp]["label"].startswith(name) and self.switches[bumper]["label"].startswith(name))
			self.assertLess(playfield_register.distance(self.points(self.lamps[letter])[0], self.points(self.switches[switch])[0]), 0.06)
		for lamp in (12, 28):
			self.assertIn(curator.S_BUMPERS, self.lamps[lamp]["provenance"]["source_refs"])
			self.assertNotIn(curator.S_SCRIPT, self.lamps[lamp]["provenance"]["source_refs"])

	def test_the_release_lights_and_the_shoot_again_insert(self) -> None:
		reads = curator.PHOTO_SEED["table_checks"]["objects"]
		self.assertEqual({"L40": "insert-green-targets-down", "L56": "insert-blue-targets-down", "L11": "insert-shoot-again"}, {name: reads[name] for name in ("L40", "L56", "L11")})
		at = lambda name: (curator.OBJECTS[name]["x"], curator.OBJECTS[name]["y"])
		self.assertEqual([at("L56"), at("L40"), at("L11")], [self.points(self.lamps[n])[0] for n in (40, 56, 43)])

	def test_the_chase(self) -> None:
		buttons = self.points(self.switches[20])
		for button, lamp in zip(buttons, (65, 81, 97)):
			self.assertLess(playfield_register.distance(button, self.points(self.lamps[lamp])[0]), 0.01, lamp)
		rear = [self.points(self.lamps[n])[0] for n in (113, 66, 82, 98)]
		self.assertEqual(rear, sorted(rear))
		self.assertLess(max(point[1] for point in rear), 0.03)
		lane = [self.points(self.lamps[n])[1] for n in (66, 82, 98)]
		self.assertEqual(lane, sorted(lane, key=lambda point: -point[1]))

	def test_an_unfitted_lamp_in_play_is_refused(self) -> None:
		event = lambda time, number: {"time_s": time, "event": "lamp", "number": number, "state": 1}
		run = {"snapshots": [{"label": "boot", "time_s": 25.0}], "events": [*(event(8, n) for n in runtime.PARKING), *(event(30, n) for n in runtime.USED_AUXILIARY)]}
		runtime.check_lamps("game-end", run)
		for number in (runtime.LAMP_TEST_ONLY, 72, 68):
			with self.subTest(number), self.assertRaises(ValueError):
				runtime.check_lamps("game-end", {**run, "events": [*run["events"], event(40, number)]})

	def test_the_auxiliary_board_is_strobed_with_selectors_0_to_2(self) -> None:
		scan = load(curator.AUX_SCAN_PATH)
		for driver, item in scan["drivers"].items():
			self.assertEqual([0, 1, 2], item["selectors"], driver)
		for address in {*curator.MIRROR_LAMPS, *(AUXILIARY - FITTED_AUXILIARY)}:
			self.assertIn(curator.S_AUX_SCAN, self.lamps[address]["provenance"]["source_refs"], address)
		self.assertIn("fathom-1981", aux_scan.GAMES)

	def test_general_illumination(self) -> None:
		self.assertEqual({1: 25, 2: None, 4: 3}, {a: d["physical"].get("quantity") for a, d in self.strings.items()})
		string = {p["id"].removeprefix("gi.general-illumination."): (p["x"], p["y"]) for p in self.strings[1]["spatial"]["placements"]}
		self.assertEqual({key.removeprefix("gi.") for key in curator.PHOTO_SEED["positions"] if key.startswith("gi.")}, set(string))
		for button, socket in ((25, "disc-top-right-50000"), (26, "disc-copper-50000-side")):
			self.assertLess(playfield_register.distance(self.points(self.switches[button])[0], string[socket]), 0.015, button)

	# --------------------------------------------------------------- spatial --
	def test_every_placement_is_validated_and_checked(self) -> None:
		placements = curator.placed(self.definition)
		self.assertEqual({"validated"}, {p["provenance"]["status"] for p in placements})
		self.assertEqual(len(placements), len({p["id"] for p in placements}))
		measured = {(p["x"], p["y"]) for p in curator.REGISTER["positions"].values()}
		table = {(curator.OBJECTS[name]["x"], curator.OBJECTS[name]["y"]) for name in {*curator.TABLE_OFFSETS, *curator.OPENING_OBJECTS}}
		rest = {p["id"] for p in placements if (p["x"], p["y"]) not in measured | table}
		banks = {f"{self.solenoids[a]['id']}.effect" for a in (1, 2, 3, 4)}
		self.assertLessEqual(rest - {"switch.matrix-15.sensor"}, banks)
		self.assertIn("switch.matrix-15.sensor", rest)

	def test_a_moved_table_object_is_refused(self) -> None:
		for name, axis, message in (("L63", "x", "L63: the table object lies"), ("sw29", "y", "sw29: the object lies outside")):
			objects = copy.deepcopy(curator.OBJECTS)
			objects[name][axis] -= 0.2
			with self.subTest(name), self.assertRaisesRegex(ValueError, message):
				curator.check_table_points(objects=objects)
		with self.assertRaisesRegex(ValueError, "has no check"):
			curator.from_table("x", "emitter", "Light66e")

	def test_a_moved_read_is_refused(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in curator.OBJECTS.items()}
		for key in ("switch.36.rear", "lamp.113", "gi.left-3"):
			seed = copy.deepcopy(curator.PHOTO_SEED)
			position = seed["positions"][key]
			seed["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 200
			with self.subTest(key), self.assertRaisesRegex(ValueError, "do not confirm the measurement|misses a held-out control"):
				playfield_register.evaluate(seed, points)

	def test_positions_outside_the_controls_say_so(self) -> None:
		claimed = {key for key, item in curator.REGISTER["positions"].items() if "extrapolation" in item}
		self.assertEqual(set(self.report["photo_register"]["extrapolated_checks"]), claimed)
		self.assertEqual({"switch.1", "switch.2", "switch.3.left", "switch.3.right", "lamp.59"}, {key for key in claimed if curator.PHOTO_SEED["positions"][key]["page"] != "playfield-scan"})
		for key, device in (("switch.1", self.switches[1]), ("switch.2", self.switches[2]), ("switch.3.left", self.switches[3]), ("switch.3.right", self.switches[3]), ("lamp.59", self.lamps[59])):
			figures = playfield_register.extrapolation_figures(curator.REGISTER["positions"][key]["extrapolation"])
			self.assertIn(figures, device["physical"]["notes"], key)
		seed = copy.deepcopy(curator.PHOTO_SEED)
		del seed["positions"]["switch.1"]["extrapolation"]
		with self.assertRaisesRegex(ValueError, "switch.1: measured outside the controls"):
			curator.check_measured_inside(seed)

	def test_the_panel_tilt_is_located_by_two_cameras(self) -> None:
		self.assertEqual([(curator.PANEL_TILT["x"], curator.PANEL_TILT["y"])], self.points(self.switches[15]))
		self.assertLess(curator.PANEL_TILT["height"], -20)
		self.assertLess(max(part["offset"] for part in curator.CAMERAS["parts"].values() if "offset" in part), 0.015)
		moved = {"switch.matrix-15.sensor": (0.7, 0.8)}
		with self.assertRaises(ValueError):
			photo_cameras.check_placements(curator.CAMERA_SEED, curator.CAMERAS, moved)

	def test_spatial_report_matches_the_definition(self) -> None:
		self.assertEqual(file_digest(DEFINITION_PATH), self.report["definition_sha256"])
		self.assertEqual([], self.report["unresolved"])
		self.assertEqual({"validated": self.report["placement_count"]}, self.report["placement_status_counts"])

	# ----------------------------------------------------------- determinism --
	def run_curator(self, base: Path, mode: str) -> tuple[int, str]:
		arguments = ["curate", mode, "--knowledge", str(base / "k.md"), "--report-json", str(base / "r.json"), "--report-md", str(base / "r.md")]
		with (
			mock.patch.object(curator, "PARTIAL_PATH", base / "partial.json"), mock.patch.object(curator, "AUTHOR_READY_DIR", base / "ready"), mock.patch.object(curator, "AUTHOR_READY_PATH", base / "ready" / "d.json"),
			mock.patch.object(sys, "argv", arguments), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as stderr,
		):
			return curator.main(), stderr.getvalue()

	def test_curator_reproduces_the_artifacts_and_detects_drift(self) -> None:
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_fathom.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			self.assertEqual((0, ""), self.run_curator(base, "--regenerate"))
			self.assertEqual(DEFINITION_PATH.read_bytes(), (base / "ready" / "d.json").read_bytes())
			self.assertEqual((0, ""), self.run_curator(base, "--check"))
			for name in ("k.md", "r.json"):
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
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "fathom_runtime_summary.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)

	def test_the_option_switch_evidence_is_reproduced_from_the_retained_runs(self) -> None:
		from build_external_evidence_manifest import check_manifest

		runs = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / SLUG / "option-switches"
		self.assertEqual(OPTION_RUNS_MANIFEST, check_manifest(runs, "fathom-option-switches"))
		scenario = load(OPTION_SCENARIO)
		for name, run in load(curator.OPTION_SEED_PATH)["runs"].items():
			path = runs / name / "run.json"
			self.assertEqual(run["run_sha256"], file_digest(path), name)
			self.assertEqual([step["label"] for step in scenario["actions"]], [step["label"] for step in load(path)["steps"]], name)
		result = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools" / "fathom_option_switches.py"), "--roms", str(self.root("PINMAME_ROM_LIBRARY_ROOT")), "--runs", str(runs), "--check"],
			capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(0, result.returncode, result.stderr)

	def test_arrows_and_multipliers_blink_as_the_notes_say(self) -> None:
		run = runtime.load(self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / runtime.RUNS, "six-bank")
		changes = lambda lamp, start, end: sum(e["event"] == "lamp" and e["number"] == lamp and start <= e["time_s"] <= end for e in run["events"])
		on = lambda lamp: max(e["time_s"] for e in run["events"] if e["event"] == "lamp" and e["number"] == lamp and e["state"])
		off = lambda lamp: max(e["time_s"] for e in run["events"] if e["event"] == "lamp" and e["number"] == lamp and not e["state"])
		for arrow, release in ((15, 40), (31, 56)):
			self.assertGreater(changes(arrow, on(release) - 0.1, off(release)), 40, arrow)
		self.assertGreater(changes(14, off(40), off(56) + 3), 30)

	def test_a_knock_down_and_a_reset_merge_into_one_pulse(self) -> None:
		# Solenoid 2 stays on while the expander relay drops: the second half is the reset of the six-target bank.
		run = runtime.load(self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / runtime.RUNS, "six-bank")
		pulses, start = [], None
		for event in run["events"]:
			if event["event"] == "solenoid" and event["number"] == 2:
				if event["state"]:
					start = event["time_s"]
				elif start is not None:
					pulses.append((start, event["time_s"]))
		drops = [e["time_s"] for e in run["events"] if e["event"] == "lamp" and e["number"] == EXPANDER and not e["state"]]
		merged = [pulse for pulse in pulses if any(pulse[0] + 0.05 < time < pulse[1] - 0.05 for time in drops)]
		self.assertEqual(1, len(merged))
		self.assertIn("stayed on through both", self.lamps[EXPANDER]["physical"]["notes"])

	def test_retained_table_matches_its_pins(self) -> None:
		base = self.root("PINMAME_VPX_SOURCES_ROOT") / "bally" / SLUG
		self.assertEqual(curator.TABLE_SHA, file_digest(base / "source" / "Fathom (Bally 1981).vpx"))
		self.assertEqual(curator.SCRIPT_SHA, file_digest(base / "extracted-vpxtool" / "script.vbs"))
		self.assertEqual(curator.SCAN_TABLE_SHA, file_digest(base / "scan-table" / "Fathom (Bally 1981) Vintage Mod_v1.2.vpx"))
		self.assertEqual(curator.SCAN_SHA, file_digest(base / "scan-table" / "Playfield_clean.png"))
		script = (base / "extracted-vpxtool" / "script.vbs").read_text(encoding="utf-8", errors="replace")
		callbacks = {int(n) for n in re.findall(r"(?mi)^\s*SolCallback\((\d+)\)\s*=", script)}
		self.assertLessEqual({13, 14, 15, 25, 26, 27, 37, 38}, callbacks)

	def test_spatial_seed_matches_the_retained_extraction(self) -> None:
		from build_external_evidence_manifest import build_manifest

		extracted = self.root("PINMAME_VPX_SOURCES_ROOT") / "bally" / SLUG / "extracted-vpxtool"
		manifest = build_manifest(extracted, "fathom")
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
		self.assertEqual(curator.MANUAL_SHA, file_digest(folder / "ipdb" / curator.MANUAL_NAME))
		self.assertEqual(curator.SCHEMATICS_SHA, file_digest(folder / "ipdb" / curator.SCHEMATICS_NAME))
		self.assertEqual(curator.IPDB_PAGE_SHA, file_digest(folder / "ipdb-829" / "ipdb829.html"))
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

		def relay_never_energized(run: dict) -> None:
			run["events"] = [e for e in run["events"] if not (e["event"] == "lamp" and e["number"] == EXPANDER)]

		refused("flippers-and-tilt", press_after_the_coils)
		refused("solenoid-test", relay_never_energized)

	def test_retained_reads_match_their_manifest(self) -> None:
		folder = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / SLUG / "callout-check"
		self.assertEqual(curator.PHOTO_SEED["retained_artifacts"]["manifest_sha256"], file_digest(folder / "manifest.json"))
		for entry in load(folder / "manifest.json")["files"]:
			self.assertEqual(entry["sha256"], file_digest(folder / entry["path"]), entry["path"])


if __name__ == "__main__":
	unittest.main()
