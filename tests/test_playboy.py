"""Fail-closed tests for the Bally Playboy (1978) definition.

The printed solenoid numbers are the ROM's test order, the lamp functions come from the board chain
plus this game's own lamp sheets, the rollover button's awards from the ROM under every setting of the switches
that decide them, and placements from the retained table and photographs of real boards. Each fact is asserted on its own, against the retained runtime summary where the ROM decided
it, so a regression names the fact that broke. Tests that need the external evidence roots skip
cleanly when those roots are not configured.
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

import curate_playboy as curator  # noqa: E402
import drawing_callouts  # noqa: E402
import playboy_award_evidence as awards_tool  # noqa: E402
import playboy_runtime_summary as summary_tool  # noqa: E402

MACHINE_ID = "bally.playboy.1978"
DEFINITION_PATH = ROOT / "machines" / "author-ready" / "bally" / "playboy-1978.json"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / "playboy-1978.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "playboy-1978.md"
SUMMARY_PATH = ROOT / "evidence" / "runtime" / "by35" / "playboy-1978-harness.json"
READINGS_SEED = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-frame-readings.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / "playboy-1978.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / "playboy-1978.md"
SPATIAL_SEED = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-spatial.json"
CALLOUT_SEED = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-callouts.json"
DRIVERS = ("playboy", "playboyb", "playboyc", "playboyd", "sexygirl")

# Printed solenoid self-test number -> (public address, device id), as paired by the ROM's own test.
TEST_TO_PUBLIC = {
	1: (7, "device.outhole-kicker"), 2: (6, "device.knocker"), 3: (8, "device.playboy-grotto-kicker"), 4: (9, "device.left-thumper-bumper"),
	5: (10, "device.right-thumper-bumper"), 6: (11, "device.bottom-thumper-bumper"), 7: (12, "device.left-slingshot"), 8: (14, "device.right-slingshot"),
	9: (13, "device.drop-target-reset"), 10: (18, "device.coin-lockout-door"), 11: (19, "device.k1-relay-flipper-enable"),
}
# Playfield switch -> the coil its closure fires in gameplay, and how.
SWITCH_TO_COIL = {37: (12, "direct"), 36: (14, "direct"), 40: (9, "direct"), 39: (10, "direct"), 38: (11, "direct"), 32: (8, "pulse"), 8: (7, "pulse")}
UNUSED_SWITCHES = {-5, 12, 13, 14, 15, 34, 35, *range(41, 49)}
CABINET_SWITCHES = {6, 9, 10, 11, 16}
BACKBOX_LAMPS = {
	11: "Shoot again", 13: "Ball in play", 14: "#1 player", 15: "1st player up", 27: "Match", 29: "High score to date", 30: "#2 player",
	31: "2nd player up", 45: "Game over", 46: "#3 player", 47: "3rd player up", 61: "Tilt", 62: "#4 player", 63: "4th player up",
}
UNUSED_LAMPS = {10, 12, 26, 28, 42, 58}
LAMP_ADDRESSES = [n for n in range(1, 64) if n % 16 != 0]
# The lamps the known-working script maps to playfield lights.
SCRIPT_PLAYFIELD_LAMPS = {*range(1, 10), *range(17, 26), *range(33, 42), 43, 44, *range(49, 58), 59, 60}
# Playfield switch -> what each of its contacts is placed on: a table object, or an opening of the board. 38 and 39 follow
# Figure V and the ROM, not the script's crossed Bumper1/Bumper2 handlers.
SWITCH_PLACES = {
	1: ["sw1"], 2: ["sw2"], 3: ["sw3"], 4: ["sw4"], 5: ["sw5"], 7: ["opening:tilt-bracket-screw-front"], 8: ["opening:outhole"], 17: ["sw17"],
	18: ["sw18"], 19: ["sw19"], 20: ["sw20"], 21: ["sw21"], 22: ["sw22"], 23: ["sw23"], 24: ["sw24", "sw24a"],
	25: ["opening:target-september"], 26: ["opening:target-july"], 27: ["opening:target-january"], 28: ["opening:target-may"], 29: ["opening:target-march"],
	30: ["sw30"], 31: ["sw31"], 32: ["opening:grotto-slot-narrow-middle"], 33: ["opening:bank-stem-centre"],
	36: ["opening:sling-right-rear-inner", "opening:sling-right-front-inner"], 37: ["opening:sling-left-rear-inner", "opening:sling-left-front-inner"],
	38: ["Bumper1"], 39: ["Bumper2"], 40: ["Bumper3"],
}
COIL_PLACES = {
	7: "opening:outhole", 8: "opening:grotto-slot-wide-middle", 9: "Bumper3", 10: "Bumper2", 11: "Bumper1", 12: "opening:sling-left-kicker",
	13: "opening:slot-drop-targets", 14: "opening:sling-right-kicker", 46: "RightFlipper", 48: "LeftFlipper",
}
# Callouts of Figure V that lie farther from the placement than its check allows.
CALLOUT_FAILS = {"device.outhole-kicker.effect", "switch.left-slingshot.sensor", "switch.drop-target-rebound.sensor", "switch.playboy-grotto-rollover.sensor"}
ROM_ARCHIVES = {
	"playboy": "238beb768b1540bcd0b704543ce4de8546ade7d348eb7a432843b1ab6319fe36",
	"playboyb": "50bd538bd40bedd9464f4fa9e5623c938c550382be688203bc1f5141430300d2",
	"playboyc": "f127141c1fee6c030db45cf7d3a075125f4414ef77b95787cafc34035372e59b",
	"playboyd": "eeeb747bbfa35564c2bccdfe59b0f9cd9d6cbf0dd70ce9ee0000c09a4e7cc75a",
}
MANUAL_BYTES = 11448233
SCHEMATICS_BYTES = 14788685


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def file_digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def env_root(name: str) -> Path | None:
	value = os.environ.get(name)
	return Path(value) if value else None


class PlayboyDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.summary = load(SUMMARY_PATH)
		cls.inputs = cls.definition["inputs"]
		cls.outputs = cls.definition["outputs"]
		cls.switches = {d["binding"]["device"]: d for d in cls.inputs if d["binding"]["group"] == "pinmame.input.switch"}
		cls.dips = {d["binding"]["device"]: d for d in cls.inputs if d["binding"]["group"] == "pinmame.input.dip"}
		cls.solenoids = {d["binding"]["device"]: d for d in cls.outputs if d["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {d["binding"]["device"]: d for d in cls.outputs if d["binding"]["group"] == "pinmame.output.lamp"}
		cls.sources = {s["id"]: s for s in cls.definition["sources"]}
		cls.awards = load(curator.ROOT / curator.AWARDS_SUMMARY)
		cls.observations = cls.summary["runtime"]["observations"]

	def gameplay_coils(self) -> dict[int, set[int]]:
		fired: dict[int, set[int]] = {}
		for item in self.observations["named_action_observations"]:
			if item["label"].startswith("gameplay:"):
				fired.setdefault(item["input_address"], set()).update(item["transitioned_solenoid_addresses"])
		return fired

	# ------------------------------------------------------------- identity --
	def test_identity(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(
			(MACHINE_ID, "Playboy", "Bally", 1978, 1823, "GrkOB-MJVvl"),
			(machine["id"], machine["name"], machine["manufacturer"], machine["year"], machine["ipdb_id"], machine["opdb_id"]),
		)
		self.assertEqual({"width": 952.0, "height": 1980.3, "units": "vpx", "provenance": {"status": "validated", "source_refs": ["vpx-table.playboy.hirez00-apophis-2025"]}}, machine["playfield"])
		self.assertEqual({"platform": "pinmame.by35", "inversion_applied_by_emulator": True}, self.definition["controller"])
		self.assertFalse(PARTIAL_PATH.exists())

	def test_drivers_and_variants(self) -> None:
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(set(DRIVERS), set(drivers))
		self.assertEqual(
			{"playboy": "identical", "playboyb": "compatible", "playboyc": "identical", "playboyd": "identical", "sexygirl": "identical"},
			{k: d["physical_compatibility"] for k, d in drivers.items()},
		)
		for driver in DRIVERS[1:]:
			self.assertEqual("playboy", drivers[driver]["clone_of"], driver)
		self.assertEqual({"playboyb"}, {k for k, d in drivers.items() if "display_overrides" in d})
		self.assertEqual([1, 9, 17, 25], [o["segment_start"] for o in drivers["playboyb"]["display_overrides"]])
		self.assertEqual({7}, {o["width"] for o in drivers["playboyb"]["display_overrides"]})
		self.assertIn("projector", drivers["sexygirl"]["variant_notes"])
		self.assertIn("same CRCs", drivers["sexygirl"]["variant_notes"])
		self.assertEqual(sorted(DRIVERS[:4]), sorted(self.summary["driver_ids"]))
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(set(DRIVERS), {d["id"] for d in catalog["drivers"] if d["machine_id"] == MACHINE_ID})

	def test_sexygirl_loads_the_playboy_rom_set(self) -> None:
		"""The identical compatibility rests on PinMAME loading the same ROM CRCs; prove it from the pinned source text when configured."""
		root = env_root("PINMAME_SOURCE_ROOT")
		if root is None:
			self.skipTest("the pinned PinMAME source root is not configured")
		source = root / "src" / "wpc" / "by35games.c"
		text = source.read_text(encoding="utf-8", errors="replace")

		def crcs(name: str) -> list[str]:
			block = re.search(rf"BY35_ROMSTART\w*\({name},(.*?)BY35_ROMEND", text, re.S)
			return re.findall(r"CRC\(([0-9a-f]{8})\)", block.group(1))

		self.assertEqual(crcs("playboy"), crcs("sexygirl"))
		self.assertEqual(4, len(crcs("playboy")))
		self.assertIn('CORE_CLONEDEFNV(sexygirl,playboy,"Sexy Girl",1980,"Arkon (Germany)"', text)

	def test_displays(self) -> None:
		layout = {d["id"]: (d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]}
		self.assertEqual({
			"display.player-1-score": (0, 2, 6), "display.player-2-score": (1, 10, 6), "display.player-3-score": (2, 18, 6),
			"display.player-4-score": (3, 26, 6), "display.credits": (4, 35, 2), "display.ball-in-play-match": (5, 38, 2),
		}, layout)

	def test_no_other_machine_id_or_driver_appears(self) -> None:
		"""The lamp chain is borrowed from other records by reasoning, never by copying their device data."""
		catalog = load(ROOT / "catalog" / "pinmame.json")
		foreign_drivers = {d["id"] for d in catalog["drivers"] if d["machine_id"] != MACHINE_ID}
		self.assertIn("kiss", foreign_drivers)
		text = json.dumps(self.definition) + KNOWLEDGE_PATH.read_text(encoding="utf-8")
		tokens = set(re.findall(r"[a-z0-9_]{3,}", text))
		self.assertEqual(set(), tokens & {d for d in foreign_drivers if d.startswith(("hglb", "kiss", "playboy"))})
		foreign_machines = {m["id"] for m in catalog["machines"] if m["id"] != MACHINE_ID}
		self.assertEqual([], [m for m in foreign_machines if m in text])

	# ------------------------------------------------------------- coverage --
	def test_coverage_is_author_ready(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual({"validated"}, {m["provenance"]["status"] for m in self.definition["mechanisms"]})
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual("complete", self.definition["knowledge"]["status"])
		catalog = load(ROOT / "catalog" / "pinmame.json")
		(entry,) = [m for m in catalog["machines"] if m["id"] == MACHINE_ID]
		self.assertEqual(100, entry["completion_score"])
		self.assertIn("**author_ready**", KNOWLEDGE_PATH.read_text(encoding="utf-8"))

	def test_every_source_records_when_it_was_acquired(self) -> None:
		for source in self.definition["sources"]:
			self.assertRegex(source.get("acquired_at", ""), r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", source["id"])
			for field in ("license", "attribution"):
				self.assertTrue(source.get(field), (source["id"], field))
		self.assertEqual(
			{"pinmame.catalog.46e1a01a0f73", "pinmame.core.46e1a01a0f73", "controller-profile.pinmame-by35", "ipdb.1823", "ipdb.2106",
			 "manual.bally.playboy.1978", "schematics.bally.playboy.1978", "vpinmame-library.bally-vbs", "vpx-script.playboy.hirez00-apophis-2023",
			 "vpx-table.playboy.hirez00-apophis-2025", "drawing-callouts.playboy.2026-12-04", "runtime.playboy.harness",
			 "runtime.playboy.awards", *curator.IPDB_PICTURES, *(f"photo.playboy.{page}" for page in curator.PINSIDE_PHOTOS)},
			set(self.sources),
		)
		self.assertNotIn("L:", json.dumps(self.definition["sources"]))

	def test_internal_sources_are_attached_to_their_bytes(self) -> None:
		self.assertEqual(file_digest(SUMMARY_PATH), self.sources["runtime.playboy.harness"]["sha256"])
		self.assertEqual(file_digest(awards_tool.OUTPUT), self.sources["runtime.playboy.awards"]["sha256"])
		for source, size in (("manual.bally.playboy.1978", MANUAL_BYTES), ("schematics.bally.playboy.1978", SCHEMATICS_BYTES)):
			self.assertEqual(size, int(re.search(r"([\d,]+) bytes", self.sources[source]["locator"]).group(1).replace(",", "")), source)

	# ----------------------------------------------------------- solenoids --
	def test_printed_test_numbers_are_paired_by_the_rom(self) -> None:
		self.assertEqual({str(t): p for t, (p, _) in TEST_TO_PUBLIC.items()}, self.observations["physical_service_solenoid_to_public"])
		self.assertEqual([p for _, (p, _) in sorted(TEST_TO_PUBLIC.items())], self.observations["runs"]["solenoid-test-playboy"]["ordered_solenoid_on_sequence"])
		for test, (public, device_id) in TEST_TO_PUBLIC.items():
			device = self.solenoids[public]
			self.assertEqual(device_id, device["id"], public)
			self.assertEqual("used", device["availability"], public)
			self.assertIn({"namespace": "manual.self-test", "value": str(test)}, device["aliases"], public)

	def test_momentary_drivers_come_from_this_games_solenoid_sheet(self) -> None:
		drivers = {6: "Q3", 7: "Q4", 8: "Q8", 9: "Q13", 10: "Q14", 11: "Q9", 12: "Q10", 13: "Q12", 14: "Q11"}
		self.assertEqual(drivers, {a: self.solenoids[a]["wiring"].get("driver_transistor") for a in drivers})
		excerpt = (ROOT / "evidence" / "excerpts" / MACHINE_ID / "schematic-solenoid-driver.md").read_text(encoding="utf-8")
		for address, driver in drivers.items():
			self.assertRegex(excerpt, rf"\| {address - 1} \| \d+ \| R\d+ \| U\d \| R\d+ \| CR[^|]+\| {driver} \| {self.solenoids[address]['wiring']['drive_connection'].removeprefix('A3')}", address)
		for address, driver in {1: "Q2", 2: "Q1", 3: "Q5", 4: "Q6", 5: "Q7", 15: "Q16"}.items():
			self.assertIn(driver, self.solenoids[address]["physical"]["notes"], address)
		self.assertIn("A3J3-4", self.solenoids[6]["physical"]["notes"])

	def test_shoot_again_branches_come_from_this_games_lamp_sheet(self) -> None:
		self.assertIn("one SCR, Q3, to both A5J1-26", self.lamps[11]["physical"]["notes"])
		self.assertIn("Q40, to A5J2-9", self.lamps[43]["physical"]["notes"])
		excerpt = (ROOT / "evidence" / "excerpts" / MACHINE_ID / "schematic-lamp-driver.md").read_text(encoding="utf-8")
		self.assertIn("| Q3 | J1-26 (N/U), J2-21 (SHOOT AGAIN) |", excerpt)
		self.assertIn("| Q40 | J3-22 (S.P. SHOOTS AGAIN), J2-9 (N/U) |", excerpt)

	def test_unused_and_missing_solenoid_addresses(self) -> None:
		self.assertEqual({1, 2, 3, 4, 5, 15, 17, 20}, {a for a, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertEqual(set(range(1, 16)) | set(range(17, 21)) | set(range(45, 49)), set(self.solenoids))
		for address in (17, 20):
			self.assertIn("power-on reset pulse", self.solenoids[address]["physical"]["notes"], address)
		self.assertIn("template residue", self.solenoids[15]["physical"]["notes"])
		self.assertIn("A3J5-8", self.solenoids[15]["physical"]["notes"])
		seen = set(self.observations["solenoid_addresses_seen"])
		self.assertEqual(set(), seen & {1, 2, 3, 4, 5, 15, 16})
		self.assertEqual(set(range(6, 15)) | {17, 18, 19, 20}, seen)

	def test_unused_continuous_output_20_reaches_three_reserved_pins(self) -> None:
		notes = self.solenoids[20]["physical"]["notes"]
		self.assertEqual("unused", self.solenoids[20]["availability"])
		self.assertIn("Q18", notes)
		self.assertIn("J2 pin 15, J5 pin 3 and J3 pin 9", notes)
		self.assertIn("prints A3J5-3 and A3J3-9 NOTE 1", notes)
		excerpt = (ROOT / "evidence" / "excerpts" / MACHINE_ID / "schematic-solenoid-driver.md").read_text(encoding="utf-8")
		self.assertIn("up to J5 pin 3 (\"N/U\") and down to J3 pin 9 (\"N/U\")", excerpt)

	def test_continuous_outputs(self) -> None:
		self.assertEqual("relay", self.solenoids[19]["kind"])
		self.assertIn("cabinet.relay", self.solenoids[19]["roles"])
		self.assertIn("cabinet.coin-door", self.solenoids[18]["roles"])
		for address, transistor in ((18, "Q19"), (19, "Q15")):
			self.assertEqual(transistor, self.solenoids[address]["wiring"]["driver_transistor"], address)
		self.assertIn("raises it twice", self.solenoids[18]["physical"]["notes"])
		self.assertIn("2 times", self.observations["runs"]["gameplay-playboy"]["note"])

	def test_gameplay_closures_fire_their_own_coils(self) -> None:
		relationships = {(r["source"], r["destination"]): r["kind"] for r in self.definition["relationships"]}
		fired = self.gameplay_coils()
		for switch, (coil, kind) in SWITCH_TO_COIL.items():
			self.assertEqual(kind, relationships.get((self.switches[switch]["id"], self.solenoids[coil]["id"])), switch)
			self.assertIn(coil, fired[switch], switch)
		self.assertEqual({13}, fired[1])
		for switch in (2, 3, 4, 5):
			self.assertEqual(set(), fired[switch], switch)
		self.assertEqual({7, 13, 19}, fired[6])
		self.assertEqual("relay_gated", relationships[("switch.left-flipper-button", "device.left-flipper")])
		self.assertEqual("relay_gated", relationships[("switch.right-flipper-button", "device.right-flipper")])
		self.assertEqual(9, len(relationships))

	def test_flippers(self) -> None:
		right, left = self.solenoids[46], self.solenoids[48]
		self.assertEqual(("device.right-flipper", 1), (right["id"], right["physical"]["quantity"]))
		self.assertEqual(("device.left-flipper", 1), (left["id"], left["physical"]["quantity"]))
		self.assertEqual(("A3J1-9", "A3J2-1"), (right["wiring"]["drive_connection"], right["wiring"]["control_connection"]))
		self.assertEqual(("A3J1-8", "A3J2-2"), (left["wiring"]["drive_connection"], left["wiring"]["control_connection"]))
		for address, obj in ((46, "RightFlipper"), (48, "LeftFlipper")):
			(placement,) = self.solenoids[address]["spatial"]["placements"]
			self.assertEqual(curator.at(obj), (placement["x"], placement["y"]), address)
			self.assertEqual("validated", placement["provenance"]["status"], address)
			self.assertIn("the opening of the flipper's shaft", self.solenoids[address]["physical"]["notes"], address)
		for address in (45, 47):
			self.assertEqual("virtual", self.solenoids[address]["kind"], address)
			self.assertEqual("not_applicable", self.solenoids[address]["spatial"]["status"], address)
		fired = self.gameplay_coils()
		self.assertEqual({47, 48}, fired[84])
		self.assertEqual({45, 46}, fired[82])
		self.assertEqual(set(), fired[81] | fired[83])
		expected = {
			81: ("switch.lower-right-flipper-end-of-stroke-position", "CORE_SWLRFLIPEOSBIT"),
			83: ("switch.lower-left-flipper-end-of-stroke-position", "CORE_SWLLFLIPEOSBIT"),
			85: ("switch.upper-right-flipper-end-of-stroke-position", "CORE_SWURFLIPEOSBIT"),
			86: ("switch.upper-right-flipper-button-position", "CORE_SWURFLIPBUTBIT"),
			87: ("switch.upper-left-flipper-end-of-stroke-position", "CORE_SWULFLIPEOSBIT"),
			88: ("switch.upper-left-flipper-button-position", "CORE_SWULFLIPBUTBIT"),
		}
		for address, (device_id, macro) in expected.items():
			device = self.switches[address]
			self.assertEqual((device_id, "unused"), (device["id"], device["availability"]), address)
			self.assertIn(macro, device["physical"]["notes"], address)
			self.assertIn("FLIP_SW(FLIP_L)", device["physical"]["notes"], address)
			self.assertEqual({"status": "not_applicable", "reason": "unused"}, {k: device["spatial"][k] for k in ("status", "reason")}, address)

	def test_tilt_drops_the_flipper_relay(self) -> None:
		tilt = [o for o in self.observations["named_action_observations"] if o["label"] == "tilt: public 7 tilt"]
		self.assertEqual(1, len(tilt))
		self.assertEqual([19, 45, 46], sorted(tilt[0]["transitioned_solenoid_addresses"]))
		(after,) = [o for o in self.observations["named_action_observations"] if o["label"] == "tilt: public 84 left flipper button held after tilt"]
		self.assertEqual("no_matching_transition", after["result"])

	# ------------------------------------------------------------ switches --
	def test_switch_inventory(self) -> None:
		profile = load(ROOT / "controllers" / "pinmame" / "by35.json")
		group = next(g for g in profile["groups"] if g["id"] == "pinmame.input.switch")
		declared: set[int] = set()
		for rule in group["address_rules"]:
			declared |= set(rule["values"]) if "values" in rule else set(range(rule["minimum"], rule["maximum"] + 1))
		self.assertEqual(declared, set(self.switches))
		self.assertEqual(len(self.switches), len([d for d in self.inputs if d["binding"]["group"] == "pinmame.input.switch"]))
		self.assertEqual(UNUSED_SWITCHES | {81, 83, 85, 86, 87, 88}, {a for a, d in self.switches.items() if d["availability"] == "unused"})
		self.assertEqual(set(range(1, 33)), set(self.dips))
		for address, device in self.switches.items():
			if device["availability"] == "used":
				self.assertIs(False, device["normally_closed"], address)
		self.assertEqual(CABINET_SWITCHES, {a for a, d in self.switches.items() if 0 < a < 49 and d["availability"] == "used" and d["spatial"]["status"] == "not_applicable"})
		self.assertEqual({"control_connection": "A4J3-3", "return_connection": "A4J3-16"}, {k: self.switches[16]["wiring"][k] for k in ("control_connection", "return_connection")})
		self.assertEqual({"control_connection": "A4J3-2", "return_connection": "A4J3-14"}, {k: self.switches[6]["wiring"][k] for k in ("control_connection", "return_connection")})
		self.assertEqual({"control_connection": "A4J2-1", "return_connection": "A4J2-14"}, {k: self.switches[7]["wiring"][k] for k in ("control_connection", "return_connection")})
		for address, quantity in {7: 3, 16: 2, 24: 2, 36: 2, 37: 2}.items():
			self.assertEqual(quantity, self.switches[address]["physical"]["quantity"], address)

	def test_switch_test_showed_every_wired_address(self) -> None:
		runs = self.observations["runs"]
		self.assertIn("public 1 to 40", runs["switch-test-playboy"]["note"])
		self.assertIn("closing 41 to 48 showed nothing", runs["switch-test-playboy"]["note"])
		self.assertIn("41 to 48 not", runs["switch-test-playboyb"]["note"])

	def test_the_sound_diagnostic_input_reaches_nothing(self) -> None:
		device = self.switches[-5]
		self.assertEqual(("switch.sound-diagnostic-button", "unused"), (device["id"], device["availability"]))
		self.assertIn("by32Intf leaves that handler NULL", device["physical"]["notes"])
		self.assertEqual("not_applicable", device["spatial"]["status"])
		self.assertIn("by35snd.c lines 88-90", self.sources["pinmame.core.46e1a01a0f73"]["locator"])
		for address in (-7, -6):
			self.assertEqual("used", self.switches[address]["availability"], address)

	def test_the_cpu_diagnostic_input_is_the_mpu_s33_button(self) -> None:
		notes = self.switches[-6]["physical"]["notes"]
		self.assertIn("S33 on the MPU module A4 (manual Figure III)", notes)
		self.assertIn("bookkeeping register", notes)
		self.assertNotIn("does not describe", notes)
		self.assertIn("lines 477-481", self.sources["pinmame.core.46e1a01a0f73"]["locator"])

	def test_rebound_and_lit_rollover_button_scores_are_pinned(self) -> None:
		pins = load(READINGS_SEED)["runs"]["gameplay-playboy"]
		shown = {label: int(item["reading"]) for label, item in pins.items()}
		self.assertEqual(100, shown["score after the drop target rebound"] - shown["score before the drop target rebound"])
		self.assertEqual(25000, shown["score after the rollover button"] - shown["score after the drop target rebound"])
		self.assertEqual((1, 2), (shown["ball in play before the drain"], shown["ball in play after the drain"]))
		self.assertEqual({0, 5}, {item["index"] for item in pins.values()})
		self.assertIn("scored 100", self.switches[33]["physical"]["notes"])
		self.assertIn("(00 00 18 00 00 00): S20 and S21 on, every other off", self.observations["runs"]["gameplay-playboy"]["note"])
		self.assertIn("so no extra ball was awarded", self.observations["runs"]["gameplay-playboy"]["note"])

	def test_rollover_button_awards_follow_the_option_switches(self) -> None:
		"""The award of every setting is pinned here, compared with the evidence and stated in the record."""
		labels = [o["label"] for o in self.awards["runtime"]["observations"]["named_action_observations"]]
		for special in (False, True):
			for extra in (False, True):
				for held in (False, True):
					setting = f"S14 {'ON' if special else 'OFF'}, S15 {'ON' if extra else 'OFF'}, S31 {'ON' if held else 'OFF'}: "
					first = "5,000 points, shoot-again lamps 11 and 43 come on" if extra else "25,000 points"
					second = "5,000 points, one credit" if extra and special else "55,000 points"
					kept, drain = (first, "still lit") if held else ("5,000 points", "out since the drain")
					self.assertIn(f"{setting}rollover button closed with lamps 25 and 57 lit after the first Playmate set: {first}", labels)
					self.assertIn(f"{setting}rollover button closed with lamps 25 and 41 lit after the second Playmate set: {second}", labels)
					self.assertIn(f"{setting}rollover button closed with a set completed on the ball before and not collected, lamps 25 and 57 {drain}: {kept}", labels)
					self.assertIn(f"{setting}first drain after both awards: the ball in play {'stays 1' if extra else 'goes from 1 to 2'}", labels)
		mechanism = next(m for m in self.definition["mechanisms"] if m["id"] == "mechanism.rollover-button")
		for text in (self.switches[30]["physical"]["notes"], mechanism["behavior"]):
			self.assertIn(curator.AWARD_RULE, text)
		self.assertIn("runtime.playboy.awards", mechanism["provenance"]["source_refs"])
		card = (ROOT / "evidence" / "excerpts" / MACHINE_ID / "apron-cards.md").read_text(encoding="utf-8")
		self.assertIn("BALL OVER ROLLOVER BUTTON WHEN LIT FOR EXTRA BALL SCORES 20,000 POINTS.", card)
		self.assertIn("FOR SPECIAL SCORES 50,000 POINTS.", card)

	def test_a_run_that_breaks_a_rule_is_refused(self) -> None:
		root = env_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		runs = root / MACHINE_ID / "awards"
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "playboy_award_evidence.py"), "--runs", str(runs), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)
		off, on = (awards_tool.load(runs, name) for name in ("bank1-00-bank3-00", "bank1-40-bank3-00"))
		with self.assertRaises(SystemExit):
			awards_tool.verify("bank1-40-bank3-00", off)
		with self.assertRaises(SystemExit):
			awards_tool.verify("bank1-00-bank3-00", on)

	def test_mechanism_assembly_numbers_come_from_the_parts_list(self) -> None:
		mechanisms = {m["id"]: m.get("assembly_part_number") for m in self.definition["mechanisms"]}
		self.assertEqual(
			{"mechanism.drop-target-bank": "ASE-2795-58", "mechanism.playmate-targets": "ASE-2911-20"},
			{k: v for k, v in mechanisms.items() if v},
		)
		flippers = next(m for m in self.definition["mechanisms"] if m["id"] == "mechanism.flippers")
		self.assertIn("flipper-and-shaft subassembly as ASE-2214-24", flippers["behavior"])

	def test_library_defaults_are_not_taken_as_names(self) -> None:
		self.assertEqual("switch.drop-target-b", self.switches[2]["id"])
		self.assertIn("swBallRollTilt", self.switches[2]["physical"]["notes"])
		self.assertEqual("switch.coin-i-left", self.switches[10]["id"])
		self.assertEqual("switch.coin-ii-middle", self.switches[11]["id"])

	def test_option_switches_carry_the_printed_functions(self) -> None:
		self.assertIn("Balls per game (ON 5, OFF 3)", self.dips[16]["physical"]["notes"])
		self.assertIn("Match feature", self.dips[21]["physical"]["notes"])
		self.assertIn("Keys 2 and 3", self.dips[29]["physical"]["notes"])

	# ---------------------------------------------------------------- lamps --
	def test_lamp_inventory(self) -> None:
		self.assertEqual(LAMP_ADDRESSES, sorted(self.lamps))
		self.assertEqual(UNUSED_LAMPS, {a for a, d in self.lamps.items() if d["availability"] == "unused"})
		self.assertEqual(LAMP_ADDRESSES, self.observations["lamp_addresses_seen"])
		self.assertEqual([16, 32, 48], self.observations["lamp_decoder_holes_not_seen"])
		self.assertIn("(10, 12, 26, 28, 42, 58)", self.observations["runs"]["solenoid-test-playboy"]["note"])
		for address in UNUSED_LAMPS:
			self.assertIn("N/U", self.lamps[address]["physical"]["notes"], address)

	def test_playfield_lamps_are_the_script_lights(self) -> None:
		playfield = {a for a, d in self.lamps.items() if d["availability"] == "used" and a not in BACKBOX_LAMPS}
		self.assertEqual(SCRIPT_PLAYFIELD_LAMPS, playfield)
		self.assertEqual(40, len(playfield))
		for address in playfield:
			self.assertEqual("playfield", self.lamps[address]["physical"]["location"], address)
			(placement,) = self.lamps[address]["spatial"]["placements"]
			self.assertEqual((f"lamp.{curator.slug(self.lamps[address]['label'])}.emitter", "emitter", "validated"), (placement["id"], placement["role"], placement["provenance"]["status"]), address)
			if address == 59:
				self.assertLess(curator.playfield_register.distance(curator.at("l59"), (placement["x"], placement["y"])), 0.02)
			else:
				self.assertEqual(curator.at(f"l{address}"), (placement["x"], placement["y"]), address)
			self.assertIn(f"binds the table's Light l{address} as Lights({address})", self.lamps[address]["physical"]["notes"], address)
		self.assertIn("creditlight_prim", self.lamps[59]["physical"]["notes"])
		seed = load(SPATIAL_SEED)
		self.assertEqual({str(a): f"l{a}" for a in SCRIPT_PLAYFIELD_LAMPS}, seed["lamp_lights"])
		for address in SCRIPT_PLAYFIELD_LAMPS:
			light = seed["objects"][f"l{address}"]
			self.assertEqual((True, False), (light["is_bulb_light"], light["show_bulb_mesh"]), address)

	def test_script_lamp_reads_and_assignments(self) -> None:
		excerpt = (ROOT / "evidence" / "excerpts" / MACHINE_ID / "vpx-script.md").read_text(encoding="utf-8")
		quoted = [line for line in excerpt.splitlines() if re.match(r"^\d+: ", line)]
		assigned = {int(m) for line in quoted for m in re.findall(r"Set Lights\((\d+)\)", line)}
		read = {int(m) for line in quoted for m in re.findall(r"Controller\.Lamp\((\d+)\)", line)}
		self.assertEqual(SCRIPT_PLAYFIELD_LAMPS, assigned)
		self.assertEqual(set(BACKBOX_LAMPS), read)
		self.assertIn("646:   DTL=Controller.Lamp(13) 'GILights", excerpt)
		self.assertIn("For each xx in GI_a:xx.State = 1", excerpt)
		notes = self.lamps[13]["physical"]["notes"]
		self.assertIn("UpdateMultipleLamps (lines 646-663)", notes)
		self.assertIn("visual proxy", notes)
		self.assertEqual("backglass", self.lamps[13]["physical"]["location"])
		self.assertIn("visual proxy", KNOWLEDGE_PATH.read_text(encoding="utf-8"))

	def test_backbox_lamps(self) -> None:
		backbox = {a for a, d in self.lamps.items() if d["availability"] == "used" and (d.get("spatial") or {}).get("status") == "not_applicable"}
		self.assertEqual(set(BACKBOX_LAMPS), backbox)
		for address, label in BACKBOX_LAMPS.items():
			self.assertEqual(label, self.lamps[address]["label"])
			self.assertEqual(["cabinet.backglass"], self.lamps[address]["roles"])
			self.assertTrue(self.lamps[address]["wiring"]["drive_connection"].startswith("A5J2-"), address)

	def test_shoot_again_lamps(self) -> None:
		self.assertEqual(("Shoot again", "A5J2-21"), (self.lamps[11]["label"], self.lamps[11]["wiring"]["drive_connection"]))
		self.assertEqual(("Same player shoots again", "A5J3-22"), (self.lamps[43]["label"], self.lamps[43]["wiring"]["drive_connection"]))
		self.assertEqual("playfield", self.lamps[43]["physical"]["location"])
		self.assertIn("A5J2-9", self.lamps[43]["physical"]["notes"])

	def test_bonus_4k_settles_the_playfield_sheet_misprint(self) -> None:
		self.assertEqual(("Bonus 4K", "A5J3-1"), (self.lamps[49]["label"], self.lamps[49]["wiring"]["drive_connection"]))
		self.assertIn("misprints", self.lamps[49]["physical"]["notes"])
		self.assertEqual(("Bonus 1K", "A5J1-18"), (self.lamps[1]["label"], self.lamps[1]["wiring"]["drive_connection"]))
		self.assertIn("The right lane 31 advanced the bonus from 3K to 4K (49)", self.observations["runs"]["gameplay-playboy"]["note"])

	# --------------------------------------------------------------- spatial --
	def test_every_used_playfield_device_is_placed(self) -> None:
		unplaced = [d["id"] for d in self.inputs + self.outputs if d.get("availability") == "used" and "spatial" not in d]
		self.assertEqual([], unplaced)
		placed = {d["id"] for d in self.inputs + self.outputs if (d.get("spatial") or {}).get("status") not in (None, "not_applicable")}
		# 40 playfield lamps, 28 playfield switches and the panel tilt, 8 playfield coils, the two flippers and the general illumination; the knocker is in the cabinet.
		self.assertEqual(40 + 29 + 8 + 2 + 1, len(placed))
		self.assertEqual("cabinet_or_service", self.solenoids[6]["spatial"]["reason"])

	def point_of(self, place: str) -> tuple[float, float]:
		kind, _, name = place.rpartition(":")
		if not kind:
			return curator.at(name)
		self.assertEqual("opening", kind)
		found = curator.BOARD.openings["positions"][name]
		return found["x"], found["y"]

	def test_placements_are_the_table_objects_and_openings(self) -> None:
		for address, places in SWITCH_PLACES.items():
			points = [(p["x"], p["y"]) for p in self.switches[address]["spatial"]["placements"]]
			self.assertEqual([self.point_of(place) for place in places], points, address)
		self.assertEqual(
			["switch.left-and-right-flipper-feeder-lanes.left", "switch.left-and-right-flipper-feeder-lanes.right"],
			[p["id"] for p in self.switches[24]["spatial"]["placements"]],
		)
		self.assertEqual(["switch.left-slingshot.sensor", "switch.left-slingshot.sensor-front"], [p["id"] for p in self.switches[37]["spatial"]["placements"]])
		for address, place in COIL_PLACES.items():
			(placement,) = self.solenoids[address]["spatial"]["placements"]
			self.assertEqual(self.point_of(place), (placement["x"], placement["y"]), address)
		placements = [p for d in self.inputs + self.outputs for p in (d.get("spatial") or {}).get("placements", [])]
		self.assertEqual({"validated"}, {p["provenance"]["status"] for p in placements})
		self.assertEqual(len(placements), len({p["id"] for p in placements}))
		# The board is nearly symmetric, so each pair has to keep its left and its right.
		for left, right in ((37, 36), (23, 22), (40, 39)):
			self.assertLess(self.switches[left]["spatial"]["placements"][0]["x"], self.switches[right]["spatial"]["placements"][0]["x"])
		# Front to rear: September, July, January, May, March, as the labels on a restored board name them.
		depths = [self.switches[n]["spatial"]["placements"][0]["y"] for n in range(25, 30)]
		self.assertEqual(sorted(depths, reverse=True), depths)
		seed = load(SPATIAL_SEED)
		self.assertEqual({"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 1980.3}, seed["bounds"])
		for name, item in seed["objects"].items():
			# raw_x and raw_y are stored to four places and x, y come from the unrounded values, so allow one unit in the sixth place.
			self.assertLessEqual(abs(item["raw_x"] / 952.0 - item["x"]), 1e-6, name)
			self.assertLessEqual(abs(item["raw_y"] / 1980.3 - item["y"]), 1e-6, name)
		self.assertEqual(curator.SEED["table_sha256"], self.sources["vpx-table.playboy.hirez00-apophis-2025"]["sha256"])

	def test_the_reset_coil_is_projected_onto_its_bank(self) -> None:
		(placement,) = self.solenoids[13]["spatial"]["placements"]
		self.assertEqual("validated", placement["provenance"]["status"])
		targets = [self.switches[n]["spatial"]["placements"][0] for n in range(1, 6)]
		for axis in ("x", "y"):
			self.assertAlmostEqual(sum(target[axis] for target in targets) / 5, placement[axis], delta=0.005)
		report, text = curator.build_report(self.definition)
		coil = report["unconfirmed_readings"]["parts"]["drop-bank-reset-coil"]
		self.assertGreater(coil["two_boards"]["worst"], coil["limit"])
		self.assertGreater(coil["third_board"]["apart_mixed"], coil["limit"])
		self.assertGreater(coil["from_bank_middle"], 0.1)
		# No focal length fits both close-ups of the third board, so they are not taken as pictures of one lens setting.
		front, bank = (coil["focal_lengths_in_long_sides"][name] for name in ("i-underside-front", "i-underside-bank"))
		self.assertLess(front["longest"], bank["shortest"])
		notes = self.solenoids[13]["physical"]["notes"]
		self.assertIn("The placement is a projection onto the bank that the coil lifts", notes)
		self.assertIn(curator.coil_reading(coil), notes)
		self.assertIn(curator.coil_reading(coil), text)

	def test_retained_readings_of_the_bank_and_its_coil(self) -> None:
		root = env_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if root is None:
			self.skipTest("retained review artifacts unavailable")
		folder = root / curator.DROP_BANK_READS
		from build_external_evidence_manifest import check_manifest

		self.assertEqual(curator.DROP_BANK_READS_MANIFEST, check_manifest(folder, "playboy"))
		pages, photos = load(curator.REGISTER_SEED_PATH)["pages"], load(curator.CAMERA_SEED_PATH)["photos"]
		slots = {read["photo"]: read for read in load(folder / "slots/reads.json").values() if read["b"]}
		self.assertEqual({page for page, item in pages.items() if "slot-drop-targets" in item["reads"]}, set(slots))
		for page, read in slots.items():
			for axis in (0, 1):
				self.assertAlmostEqual((read["a"][axis] + read["b"][axis]) / 2, pages[page]["reads"]["slot-drop-targets"]["pixel"][axis], delta=0.051)
		coils = {(read["photo"], read["read"]): read["pixel"] for read in load(folder / "coils/reads.json").values()}
		self.assertEqual(coils, {(photo, name): pixel for photo, item in photos.items() for name, pixel in item["second_reads"].items()})

	def test_crossed_bumper_switches_cite_what_overrides_the_script(self) -> None:
		for slug in ("bottom-thumper-bumper", "right-thumper-bumper"):
			device = next(d for d in self.inputs if d["id"] == f"switch.{slug}")
			(placement,) = device["spatial"]["placements"]
			refs = placement["provenance"]["source_refs"]
			for source in ("schematics.bally.playboy.1978", curator.S_RUNTIME, curator.S_MANUAL):
				self.assertIn(source, refs, slug)

	def test_crossed_bumper_handlers_do_not_move_the_switches(self) -> None:
		excerpt = (ROOT / "evidence" / "excerpts" / MACHINE_ID / "vpx-script.md").read_text(encoding="utf-8")
		self.assertIn("Sub Bumper2_Hit : vpmTimer.PulseSwitch 38", excerpt)
		self.assertIn("Sub Bumper1_Hit : vpmTimer.PulseSwitch 39", excerpt)
		bottom, right, left = curator.at("Bumper1"), curator.at("Bumper2"), curator.at("Bumper3")
		self.assertGreater(bottom[1], max(right[1], left[1]))
		self.assertGreater(right[0], left[0])
		self.assertEqual(bottom, (self.switches[38]["spatial"]["placements"][0]["x"], self.switches[38]["spatial"]["placements"][0]["y"]))
		self.assertEqual(right, (self.switches[39]["spatial"]["placements"][0]["x"], self.switches[39]["spatial"]["placements"][0]["y"]))
		for address in (38, 39):
			self.assertIn("crosses two bumper handlers", self.switches[address]["physical"]["notes"], address)
		self.assertEqual({"direct"}, {SWITCH_TO_COIL[38][1], SWITCH_TO_COIL[39][1]})
		self.assertEqual({11}, self.gameplay_coils()[38] & {9, 10, 11})
		self.assertEqual({10}, self.gameplay_coils()[39] & {9, 10, 11})

	def test_a_placement_without_its_opening_is_refused(self) -> None:
		with self.assertRaisesRegex(SystemExit, "does not lie on"):
			curator.BOARD.locate("sw1@target-foot-d")
		# The table's target walls lie too far from their slots to stand for them.
		with self.assertRaisesRegex(SystemExit, "does not lie on"):
			curator.BOARD.locate("sw27@target-january")
		objects = {name: curator.at(name) for name in curator.OBJECTS}
		for name, amount in (("outhole", 0.03), ("sling-left-kicker", 0.03)):
			register = load(curator.REGISTER_SEED_PATH)
			page = register["pages"][register["positions"][name]["page"]]
			read = page["reads"][name]
			read["pixel"] = [read["pixel"][0] + amount * page["image"]["width"], read["pixel"][1]]
			with self.assertRaisesRegex(ValueError, name):
				curator.playfield_register.evaluate(register, objects)
		page = load(curator.REGISTER_SEED_PATH)["pages"]["picture"]
		picture = {f"picture:{name}": (read["pixel"][0] / page["image"]["width"], read["pixel"][1] / page["image"]["height"]) for name, read in page["reads"].items()}
		cameras = load(curator.CAMERA_SEED_PATH)
		cameras["photos"]["h-underside"]["reads"]["drop-bank-reset-coil"][0] += 60
		with self.assertRaisesRegex(ValueError, "drop-bank-reset-coil"):
			curator.photo_cameras.evaluate(cameras, picture)

	def test_general_illumination(self) -> None:
		strings = {d["binding"]["device"]: d for d in self.outputs if d["binding"]["group"] == "physical.output.gi"}
		self.assertEqual({1: 26, 2: 15, 3: 14, 4: 3}, {n: d["physical"]["quantity"] for n, d in strings.items()})
		self.assertEqual(
			{1: ("A2J1-8, A2J1-5", "A2J1-1, A2J1-2"), 2: ("A2J3-11", "A2J3-2"), 3: ("A2J3-10", "A2J3-1"), 4: ("A2J2-1", "A2J2-5")},
			{n: (d["wiring"]["power_connection"], d["wiring"]["return_connection"]) for n, d in strings.items()},
		)
		placements = strings[1]["spatial"]["placements"]
		self.assertEqual(26, len({(p["x"], p["y"]) for p in placements}))
		self.assertEqual({f"gi.general-illumination.{name}" for name in curator.GI_SOCKETS}, {p["id"] for p in placements})
		self.assertEqual({"not_applicable"}, {strings[n]["spatial"]["status"] for n in (2, 3, 4)})
		# No bulb of the string stands in the opening of a switch or a controlled lamp.
		others = [(p["x"], p["y"]) for d in [*self.switches.values(), *self.lamps.values()] for p in (d.get("spatial") or {}).get("placements", []) if "bumper" not in p["id"]]
		for p in placements:
			self.assertGreater(min(curator.playfield_register.distance((p["x"], p["y"]), other) for other in others), 0.01, p["id"])
		# Every open hole that the reader found is a position of the register or a named part.
		used = {place.removeprefix("opening:") for places in SWITCH_PLACES.values() for place in places} | set(curator.GI_SOCKETS.values())
		holes = {h["position"] for h in load(curator.REGISTER_SEED_PATH)["open_holes"] if "position" in h}
		self.assertEqual(set(), {h for h in holes if h.startswith(("socket-", "hole-", "sling-"))} - used - {"sling-left-kicker", "sling-right-kicker"})

	def test_figure_v_is_a_second_check(self) -> None:
		seed = load(CALLOUT_SEED)
		self.assertEqual(MACHINE_ID, seed["machine_id"])
		self.assertEqual(0.07, seed["limit"])
		self.assertEqual(file_digest(CALLOUT_SEED), self.sources["drawing-callouts.playboy.2026-12-04"]["sha256"])
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition))
		self.assertEqual(26, len(decisions["placements"]))
		self.assertEqual(CALLOUT_FAILS, {pid for pid, d in decisions["placements"].items() if not d["agrees"]})
		for device in self.inputs + self.outputs:
			for placement in (device.get("spatial") or {}).get("placements", []):
				agrees = placement["id"] in decisions["placements"] and placement["id"] not in CALLOUT_FAILS
				self.assertEqual(agrees, "drawing-callouts.playboy.2026-12-04" in placement["provenance"]["source_refs"], placement["id"])
				self.assertEqual(placement["id"] in CALLOUT_FAILS, "farther than the 0.07 its check allows" in device["physical"]["notes"], placement["id"]) if not placement["id"].endswith("-front") else None
				photographs = [ref for ref in placement["provenance"]["source_refs"] if ref.startswith("photo.playboy.")]
				self.assertTrue(photographs, placement["id"])

	def test_coil_placements_name_how_the_script_drives_them(self) -> None:
		self.assertIn("BallRelease", self.solenoids[7]["physical"]["notes"])
		self.assertIn("bsSaucer.SolOut", self.solenoids[8]["physical"]["notes"])
		for address in (9, 10, 11):
			self.assertIn("callback for this coil is empty", self.solenoids[address]["physical"]["notes"], address)
		for address in (12, 14):
			self.assertIn("has no callback for this coil", self.solenoids[address]["physical"]["notes"], address)

	def test_spatial_report_matches_the_definition(self) -> None:
		report = load(REPORT_JSON)
		self.assertEqual(("pinmame-spatial-audit", "author_ready"), (report["format"], report["status"]))
		self.assertEqual(file_digest(DEFINITION_PATH), report["definition_sha256"])
		self.assertEqual(([], []), (report["unplaced_physical_devices"], report["unresolved"]))
		placements = {p["id"]: (p["x"], p["y"]) for d in self.inputs + self.outputs for p in (d.get("spatial") or {}).get("placements", [])}
		self.assertEqual(placements, {row["placement_id"]: (row["x"], row["y"]) for row in report["placements"]})
		self.assertEqual({"validated": len(placements)}, report["placement_status_counts"])
		self.assertTrue(all(row["checks"] for row in report["placements"]))
		self.assertEqual((26, 22), (report["callout_check"]["checked"], report["callout_check"]["validated"]))
		for key, path in (("callout_seed_sha256", CALLOUT_SEED), ("spatial_seed_sha256", SPATIAL_SEED), ("photo_register_seed_sha256", curator.REGISTER_SEED_PATH), ("camera_seed_sha256", curator.CAMERA_SEED_PATH)):
			self.assertEqual(file_digest(path), report["source_hashes"][key], key)
		text = REPORT_MD.read_text(encoding="utf-8")
		self.assertIn("crosses two bumper handlers", text)

	# ----------------------------------------------------------- determinism --
	def test_curator_reproduces_the_artifacts(self) -> None:
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_playboy.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)

	def test_curator_detects_drift_in_an_isolated_copy(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			copies = {name: base / name for name in ("definition.json", "knowledge.md", "report.json", "report.md")}
			for name, source in zip(copies, (DEFINITION_PATH, KNOWLEDGE_PATH, REPORT_JSON, REPORT_MD)):
				copies[name].write_bytes(source.read_bytes())
			command = [
				sys.executable, "-B", str(ROOT / "tools" / "curate_playboy.py"), "--check",
				"--definition", str(copies["definition.json"]), "--knowledge", str(copies["knowledge.md"]),
				"--report-json", str(copies["report.json"]), "--report-md", str(copies["report.md"]),
			]
			untouched = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
			self.assertEqual(0, untouched.returncode, untouched.stderr)
			original = copies["definition.json"].read_bytes()
			self.assertIn(b'"Playboy"', original)
			copies["definition.json"].write_bytes(original.replace(b'"Playboy"', b'"Playboys"', 1))
			tampered = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
			self.assertNotEqual(0, tampered.returncode)
			self.assertIn("canonical content mismatch", tampered.stderr)

	def run_curator_in_process(self, *arguments: str) -> tuple[int, str, mock.MagicMock, mock.MagicMock, mock.MagicMock]:
		"""Run curator.main() with every filesystem write, unlink and mkdir replaced by a recording mock."""
		with (
			mock.patch.object(Path, "write_bytes", autospec=True) as write,
			mock.patch.object(Path, "unlink", autospec=True) as unlink,
			mock.patch.object(Path, "mkdir", autospec=True) as mkdir,
			mock.patch.object(sys, "argv", ["curate_playboy.py", *arguments]),
			contextlib.redirect_stdout(io.StringIO()),
			contextlib.redirect_stderr(io.StringIO()) as stderr,
		):
			code = curator.main()
		return code, stderr.getvalue(), write, unlink, mkdir

	def test_a_partial_build_never_touches_an_existing_author_ready_definition(self) -> None:
		partial = copy.deepcopy(self.definition)
		partial["coverage"].update(status="partial", missing=["spatial_placement"])
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			author_dir = base / "author-ready"
			author_path = author_dir / "bally" / "playboy-1978.json"
			author_path.parent.mkdir(parents=True)
			author_bytes = b'{"coverage": {"status": "author_ready"}}\n'
			author_path.write_bytes(author_bytes)
			outputs = ("knowledge.md", "report.json", "report.md")
			before = sorted(p.relative_to(base).as_posix() for p in base.rglob("*"))
			with (
				mock.patch.object(curator, "AUTHOR_READY_DIR", author_dir),
				mock.patch.object(curator, "AUTHOR_READY_PATH", author_path),
				mock.patch.object(curator, "PARTIAL_PATH", base / "partial" / "playboy-1978.json"),
				mock.patch.object(curator, "build_definition", lambda: partial),
			):
				for mode in ("--regenerate", "--check"):
					code, stderr, write, unlink, mkdir = self.run_curator_in_process(
						mode, "--knowledge", str(base / outputs[0]), "--report-json", str(base / outputs[1]), "--report-md", str(base / outputs[2]),
					)
					self.assertEqual(2, code, mode)
					self.assertIn("author-ready definition exists", stderr, mode)
					write.assert_not_called()
					unlink.assert_not_called()
					mkdir.assert_not_called()
			self.assertEqual(author_bytes, author_path.read_bytes())
			self.assertEqual(before, sorted(p.relative_to(base).as_posix() for p in base.rglob("*")))

	def test_an_explicit_definition_inside_the_author_ready_tree_is_refused(self) -> None:
		self.assertEqual(ROOT / "machines" / "author-ready", curator.AUTHOR_READY_DIR)
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			author_dir = base / "author-ready"
			copy_path = author_dir / "bally" / "copy.json"
			copy_path.parent.mkdir(parents=True)
			copy_path.write_bytes(DEFINITION_PATH.read_bytes())
			with (
				mock.patch.object(curator, "AUTHOR_READY_DIR", author_dir),
				mock.patch.object(curator, "AUTHOR_READY_PATH", author_dir / "bally" / "playboy-1978.json"),
			):
				for mode in ("--regenerate", "--check"):
					for definition in (copy_path, author_dir / "bally" / "absent.json"):
						code, stderr, write, unlink, mkdir = self.run_curator_in_process(
							mode, "--definition", str(definition), "--knowledge", str(base / "k.md"), "--report-json", str(base / "r.json"), "--report-md", str(base / "r.md"),
						)
						self.assertEqual(2, code, (mode, definition))
						self.assertIn("points into", stderr, (mode, definition))
						write.assert_not_called()
						unlink.assert_not_called()
						mkdir.assert_not_called()
			self.assertEqual(DEFINITION_PATH.read_bytes(), copy_path.read_bytes())

	def test_no_output_may_point_into_the_author_ready_tree(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			author_dir = base / "author-ready"
			victim = author_dir / "bally" / "other.json"
			victim.parent.mkdir(parents=True)
			victim.write_bytes(b"{}\n")
			defaults = {"--knowledge": base / "k.md", "--report-json": base / "r.json", "--report-md": base / "r.md"}
			with (
				mock.patch.object(curator, "AUTHOR_READY_DIR", author_dir),
				mock.patch.object(curator, "AUTHOR_READY_PATH", author_dir / "bally" / "playboy-1978.json"),
			):
				for option in defaults:
					paths = {**defaults, option: victim}
					for mode in ("--regenerate", "--check"):
						code, stderr, write, unlink, mkdir = self.run_curator_in_process(
							mode, "--definition", str(base / "d.json"), *[part for key, value in paths.items() for part in (key, str(value))],
						)
						self.assertEqual(2, code, (option, mode))
						self.assertIn(f"refusing: {option}", stderr, (option, mode))
						write.assert_not_called()
						unlink.assert_not_called()
						mkdir.assert_not_called()
			self.assertEqual(b"{}\n", victim.read_bytes())

	def test_regenerating_into_copies_writes_only_the_copies(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			targets = {name: base / name for name in ("definition.json", "knowledge.md", "report.json", "report.md")}
			partial = base / "partial.json"
			partial.write_bytes(b"{}\n")
			with (
				mock.patch.object(curator, "AUTHOR_READY_DIR", base / "author-ready"),
				mock.patch.object(curator, "AUTHOR_READY_PATH", base / "author-ready" / "bally" / "playboy-1978.json"),
				mock.patch.object(curator, "PARTIAL_PATH", partial),
				mock.patch.object(Path, "unlink", autospec=True) as unlink,
				mock.patch.object(sys, "argv", [
					"curate_playboy.py", "--regenerate", "--definition", str(targets["definition.json"]), "--knowledge", str(targets["knowledge.md"]),
					"--report-json", str(targets["report.json"]), "--report-md", str(targets["report.md"]),
				]),
				contextlib.redirect_stdout(io.StringIO()),
			):
				self.assertEqual(0, curator.main())
			unlink.assert_not_called()
			self.assertEqual(b"{}\n", partial.read_bytes())
			for name, source in zip(targets, (DEFINITION_PATH, KNOWLEDGE_PATH, REPORT_JSON, REPORT_MD)):
				self.assertEqual(source.read_bytes(), targets[name].read_bytes(), name)

	def test_excerpts_are_attached_to_their_bytes(self) -> None:
		count = 0
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				count += 1
				self.assertEqual(excerpt["sha256"], file_digest(ROOT / excerpt["path"]), excerpt["id"])
				self.assertTrue(excerpt["reviewed"], excerpt["id"])
				self.assertTrue(excerpt["transcribed_by"].startswith("curator"), excerpt["id"])
				if "image" in excerpt:
					self.assertEqual(excerpt["image_sha256"], file_digest(ROOT / excerpt["image"]), excerpt["id"])
		self.assertEqual(17, count)
		on_disk = sorted(p.name for p in (ROOT / curator.EXCERPT_DIR).glob("*.md"))
		cited = sorted(Path(e["path"]).name for s in self.definition["sources"] for e in s.get("excerpts", []))
		self.assertEqual(on_disk, cited)

	# --------------------------------------------------------- pinned frames --
	def test_a_substituted_frame_is_refused(self) -> None:
		"""A display event at the pinned time and index whose segment words differ is refused, even if it reads the same digits."""
		seed = load(READINGS_SEED)
		self.assertEqual("pinmame-segment-readings", seed["format"])
		pins = seed["runs"]
		pinned = pins["solenoid-test-playboy"]["solenoid test 01"]
		self.assertEqual("01", pinned["reading"])
		event = {"event": "display", "index": pinned["index"], "time_s": pinned["time_s"], "segments": [0x80, 0, 0, 0, 0x3F, 0x06]}
		self.assertEqual("01", summary_tool.reading_of(event)["reading"])
		self.assertNotEqual(pinned["segments_sha256"], summary_tool.segments_sha256(event["segments"]))
		with self.assertRaises(SystemExit):
			summary_tool.verify_cited(pins, "solenoid-test-playboy", "solenoid test 01", event)
		with self.assertRaises(SystemExit):
			summary_tool.verify_cited(pins, "solenoid-test-playboy", "solenoid test 99", event)
		self.assertEqual(
			{"solenoid-test-playboy": 11, "solenoid-test-playboyb": 11, "solenoid-test-playboyc": 11, "solenoid-test-playboyd": 11, "switch-test-playboy": 40, "switch-test-playboyb": 40, "gameplay-playboy": 5},
			{k: len(v) for k, v in pins.items()},
		)
		self.assertIn(file_digest(READINGS_SEED), self.summary["runtime"]["command_template"])

	# ------------------------------------------------- retained evidence roots --
	def test_retained_script_matches_its_record_and_excerpt_when_configured(self) -> None:
		root = env_root("PINMAME_VPX_SCRIPTS_ROOT")
		if root is None:
			self.skipTest("PINMAME_VPX_SCRIPTS_ROOT is not configured")
		path = root / "Playboy (Bally 1978).vbs"
		self.assertEqual(self.sources["vpx-script.playboy.hirez00-apophis-2023"]["sha256"], file_digest(path))
		lines = path.read_bytes().decode("utf-8", errors="replace").splitlines()
		code = [line.split("'", 1)[0] for line in lines]
		self.assertEqual(SCRIPT_PLAYFIELD_LAMPS, {int(m) for line in code for m in re.findall(r"Set Lights\((\d+)\)", line)})
		self.assertEqual(set(BACKBOX_LAMPS), {int(m) for line in code for m in re.findall(r"Controller\.Lamp\((\d+)\)", line)})
		self.assertEqual("DTL=Controller.Lamp(13)", lines[645].split("'", 1)[0].strip())
		# Every numeric solenoid callback in the whole script: the bumper coils' are empty, and the slingshots (12, 14) have none.
		callbacks = {int(n): value.strip() for line in code for n, value in re.findall(r"(?i)SolCallback\((\d+)\)\s*=\s*(.*)", line)}
		self.assertEqual({6, 7, 8, 9, 10, 11, 13}, set(callbacks))
		self.assertEqual({9: '""', 10: '""', 11: '""'}, {n: callbacks[n] for n in (9, 10, 11)})
		self.assertEqual({7: '"bsTrough.SolOut"', 8: '"bsSaucer.SolOut"', 13: '"dtDropSolDropUp"'}, {n: callbacks[n] for n in (7, 8, 13)})
		excerpt = (ROOT / "evidence" / "excerpts" / MACHINE_ID / "vpx-script.md").read_text(encoding="utf-8")
		quoted = [re.match(r"^(\d+): (.*)$", line) for line in excerpt.splitlines()]
		quoted = [(int(m.group(1)), m.group(2)) for m in quoted if m]
		self.assertGreater(len(quoted), 100)
		for number, text in quoted:
			self.assertEqual(lines[number - 1].strip(), text.strip(), number)

	def test_runtime_summary_is_reachable_when_configured(self) -> None:
		root = env_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		runs = root / "playboy-1978" / "runs"
		for run in self.summary["runtime"]["raw_runs"]:
			directory, driver = run["retained_from"].split("/runs/")[1].rsplit("/", 1)[0].split("/")
			self.assertEqual(run["sha256"], file_digest(runs / directory / driver / "run.json"), run["name"])
			self.assertEqual(run["scenario_sha256"], file_digest(ROOT / run["scenario_path"]), run["name"])
		result = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools" / "playboy_runtime_summary.py"), "--runs", str(runs), "--check"],
			capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(0, result.returncode, result.stderr)
		from build_external_evidence_manifest import check_manifest

		self.assertEqual(self.summary["source"]["sha256"], check_manifest(runs, "playboy"))

	def test_a_substituted_frame_in_a_retained_run_is_refused(self) -> None:
		root = env_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		runs = root / "playboy-1978" / "runs"
		pins = load(READINGS_SEED)["runs"]
		pinned = pins["solenoid-test-playboyb"]["solenoid test 01"]
		original_load = summary_tool.load_run
		run = original_load(runs, "solenoid-test-playboyb")
		(event,) = [e for e in summary_tool.display_events(run, pinned["index"]) if e["time_s"] == pinned["time_s"]]
		self.assertEqual("01", summary_tool.verify_cited(pins, "solenoid-test-playboyb", "solenoid test 01", event))

		def substituted(directory: Path, name: str) -> dict:
			loaded = original_load(directory, name)
			if name == "solenoid-test-playboyb":
				loaded = copy.deepcopy(loaded)
				for item in loaded["events"]:
					if item["event"] == "display" and item["index"] == pinned["index"] and item["time_s"] == pinned["time_s"]:
						item["segments"] = [item["segments"][0] | 0x80, *item["segments"][1:]]
			return loaded

		with mock.patch.object(summary_tool, "load_run", substituted):
			with self.assertRaises(SystemExit) as refused:
				summary_tool.build(runs)
		self.assertIn("solenoid test 01", str(refused.exception))

	def test_library_is_reachable_when_configured(self) -> None:
		root = env_root("PINMAME_VPX_SOURCES_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		base = root / "bally" / "playboy-1978" / "library"
		for name, digest in {"Bally.vbs": curator.BALLY_VBS_SHA, "core.vbs": curator.CORE_VBS_SHA}.items():
			self.assertEqual(digest, file_digest(base / name), name)

	def test_table_geometry_is_reachable_when_configured(self) -> None:
		root = env_root("PINMAME_VPX_SOURCES_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		base = root / "bally" / "playboy-1978"
		vpx = base / "source" / "Playboy (Bally 1978).vpx"
		self.assertEqual(curator.SEED["table_sha256"], file_digest(vpx))
		result = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools" / "playboy_spatial_seed.py"), "--extracted", str(base / "extracted-vpxtool"), "--vpx", str(vpx), "--check"],
			capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(0, result.returncode, result.stderr)
		from build_external_evidence_manifest import check_manifest

		self.assertEqual(curator.SEED["extraction_manifest_sha256"], check_manifest(base / "extracted-vpxtool", "playboy"))
		# The table and its extraction are a pinned pair: any other file as --vpx is refused.
		result = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools" / "playboy_spatial_seed.py"), "--extracted", str(base / "extracted-vpxtool"), "--vpx", str(base / "extracted-vpxtool" / "version.txt"), "--check"],
			capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(1, result.returncode)
		self.assertIn("not the retained table", result.stderr)

	def test_table_excerpt_states_the_extraction_inventory(self) -> None:
		seed = load(SPATIAL_SEED)
		self.assertEqual({"bytes": 74890868, "files": 1525}, seed["extraction_inventory"])
		text = (ROOT / "evidence" / "excerpts" / MACHINE_ID / "vpx-table.md").read_text(encoding="utf-8")
		self.assertIn("into 1,525 files totalling 74,890,868 bytes, verified against the canonical extraction manifest", text)

	def test_callout_render_is_reachable_when_configured(self) -> None:
		root = env_root("PINMAME_MANUALS_ROOT")
		if root is None:
			self.skipTest("the manuals root is not configured")
		self.assertEqual(2, drawing_callouts.verify_retained(load(CALLOUT_SEED), ROOT, root, None))

	def test_callout_seed_is_the_retained_reads_when_configured(self) -> None:
		artifacts = env_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if artifacts is None:
			self.skipTest("the review-artifacts root is not configured")
		seed = load(CALLOUT_SEED)
		self.assertGreater(drawing_callouts.verify_retained(seed, ROOT, None, artifacts), 10)
		directory = artifacts / seed["retained_artifacts"]["directory"]
		# The retained builder must reproduce the committed seed byte for byte; --check writes nothing.
		result = subprocess.run([sys.executable, "-B", str(directory / "build-seed.py"), str(ROOT), str(directory), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)
		checks = {}
		for key, name in (("figure-v-switches", "switches"), ("figure-v-solenoids", "solenoids")):
			page = seed["pages"][key]
			self.assertFalse((directory / f"corrections-{name}.json").exists(), name)
			reads = load(directory / f"reads-{name}.json")
			fields = ("confidence", "label", "note", "pixel", "point")
			self.assertEqual([{field: read[field] for field in fields} | {"region": "playfield"} for read in reads["reads"]], page["reads"], name)
			self.assertEqual(reads["reader"], page["reader"], name)
			control_map = load(directory / f"controls-{name}.json")
			self.assertEqual(
				[{"feature": c["feature"], "object": control_map[c["feature"]], "pixel": c["pixel"], "xy": list(curator.at(control_map[c["feature"]]))} for c in reads["controls"]],
				page["controls"], name,
			)
			checks |= {pid: {"label": label, "page": key} for pid, label in load(directory / f"checks-{name}.json").items()}
		self.assertEqual(checks, seed["checks"])

	def test_manuals_and_ipdb_pages_are_reachable_when_configured(self) -> None:
		root = env_root("PINMAME_MANUALS_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		base = root / "by-machine" / MACHINE_ID / "ipdb-1823"
		for name, source, size in (
			("Bally_1978_Playboy_Manual.pdf", "manual.bally.playboy.1978", MANUAL_BYTES),
			("Bally_1978_Playboy_Schematics.pdf", "schematics.bally.playboy.1978", SCHEMATICS_BYTES),
		):
			self.assertEqual(size, (base / name).stat().st_size, name)
			self.assertEqual(self.sources[source]["sha256"], file_digest(base / name), name)
		self.assertEqual(self.sources["ipdb.1823"]["sha256"], file_digest(base / "ipdb-1823-machine-page.html"))
		self.assertEqual(self.sources["ipdb.2106"]["sha256"], file_digest(base / "ipdb-2106-sexy-girl-page.html"))

	def test_photographs_are_the_retained_files_when_configured(self) -> None:
		root = env_root("PINMAME_MANUALS_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		from build_external_evidence_manifest import check_manifest

		base = root / "by-machine" / MACHINE_ID
		self.assertEqual(curator.PINSIDE_MANIFEST, check_manifest(base / "pinside", MACHINE_ID))
		for filename, digest, *_ in curator.PINSIDE_PHOTOS.values():
			self.assertEqual(digest, file_digest(base / "pinside" / filename), filename)
		for filename, digest, *_ in curator.IPDB_PICTURES.values():
			self.assertEqual(digest, file_digest(base / "ipdb-1823" / filename), filename)
		roots = {"manuals": root, "vpx-sources": env_root("PINMAME_VPX_SOURCES_ROOT")}
		for path, key in ((curator.REGISTER_SEED_PATH, "pages"), (curator.CAMERA_SEED_PATH, "photos")):
			for name, page in load(path)[key].items():
				image = page["image"]
				if roots[image["root"]] is not None:
					self.assertEqual(image["sha256"], file_digest(roots[image["root"]] / image["path"]), name)

	def test_rom_archives_are_reachable_when_configured(self) -> None:
		root = env_root("PINMAME_ROM_LIBRARY_ROOT")
		if root is None:
			self.skipTest("the ROM library root is not configured")
		for driver, digest in ROM_ARCHIVES.items():
			self.assertEqual(digest, file_digest(root / f"{driver}.zip"), driver)
		self.assertEqual(ROM_ARCHIVES["playboy"], self.summary["runtime"]["rom_archive_sha256"])
		for driver in ("playboyb", "playboyc", "playboyd"):
			self.assertIn(ROM_ARCHIVES[driver], self.summary["runtime"]["command_template"], driver)


if __name__ == "__main__":
	unittest.main()
