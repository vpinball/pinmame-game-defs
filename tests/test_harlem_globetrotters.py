"""Fail-closed tests for the Bally Harlem Globetrotters On Tour (1979) definition.

The printed solenoid numbers are the ROM's test order, the lamp functions come from the board chain
plus this game's own lamp sheets, and photographs of bare, assembled and wired playfields decide the
positions, the slingshot contacts and the general illumination. Each fact is asserted on its own, against the retained runtime
summary where the ROM decided it, so a regression names the fact that broke. Tests that need the
external evidence roots skip cleanly when those roots are not configured.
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

import curate_harlem_globetrotters as curator  # noqa: E402
import drawing_callouts  # noqa: E402
import harlem_globetrotters_runtime_summary as summary_tool  # noqa: E402
import playfield_register  # noqa: E402

MACHINE_ID = "bally.harlem-globetrotters-on-tour.1979"
DEFINITION_PATH = ROOT / "machines" / "author-ready" / "bally" / "harlem-globetrotters-on-tour-1979.json"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / "harlem-globetrotters-on-tour-1979.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "harlem-globetrotters-on-tour-1979.md"
SUMMARY_PATH = ROOT / "evidence" / "runtime" / "by35" / "harlem-globetrotters-on-tour-1979-harness.json"
SWITCH2_PATH = ROOT / "evidence" / "runtime" / "by35" / "harlem-globetrotters-on-tour-hglbtrtr-switch-2-in-play.json"
SPATIAL_SEED = ROOT / "tools" / "seeds" / "bally" / "harlem-globetrotters-on-tour-1979-spatial.json"
PHOTO_SEED = ROOT / "tools" / "seeds" / "bally" / "harlem-globetrotters-on-tour-1979-photo-register.json"
CALLOUT_SEED = ROOT / "tools" / "seeds" / "bally" / "harlem-globetrotters-on-tour-1979-callouts.json"
READINGS_SEED = ROOT / "tools" / "seeds" / "bally" / "harlem-globetrotters-on-tour-1979-frame-readings.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / "harlem-globetrotters-on-tour-1979.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / "harlem-globetrotters-on-tour-1979.md"

# Printed solenoid self-test number -> (public address, device id), as paired by the ROM's own test.
TEST_TO_PUBLIC = {
	1: (7, "device.outhole-kicker"), 2: (6, "device.knocker"), 3: (13, "device.globe-saucer-kicker"), 4: (14, "device.target-saucer-kicker"),
	5: (12, "device.right-slingshot"), 6: (11, "device.left-slingshot"), 7: (9, "device.left-thumper-bumper"), 8: (8, "device.right-thumper-bumper"),
	9: (10, "device.bottom-thumper-bumper"), 10: (15, "device.drop-target-reset"), 11: (18, "device.coin-lockout-door"),
	12: (19, "device.k1-relay-flipper-enable"), 13: (17, "device.right-gate"),
}
# Playfield switch -> the coil its closure fires in gameplay, and how.
SWITCH_TO_COIL = {37: (11, "direct"), 36: (12, "direct"), 40: (9, "direct"), 39: (8, "direct"), 38: (10, "direct"), 24: (13, "pulse"), 32: (14, "pulse"), 8: (7, "pulse")}
SWITCH_TO_LAMP_ON = {"1": 44, "2": 28, "3": 12, "24": 15, "25": 20, "30": 58, "32": 56, "35": 37}
UNUSED_SWITCHES = {-5, 5, 12, 13, 14, 15, 18, 19, 20, 21, *range(41, 49)}
CABINET_SWITCHES = {6, 9, 10, 11, 16}
BACKBOX_LAMPS = {13: "Ball in play", 27: "Match", 29: "High score to date", 45: "Game over", 61: "Tilt"}
# The plug-connector sheet's Table B: the A5 J2 pins routed on to the playfield, and their lamps.
TABLE_B = {"A5J2-1": 63, "A5J2-2": 47, "A5J2-14": 15, "A5J2-15": 31, "A5J2-16": 14, "A5J2-20": 30, "A5J2-6": 46, "A5J2-7": 62}
LAMP_ADDRESSES = [n for n in range(1, 64) if n % 16 != 0]
BUMPER_CAPS = {26: ("Bumper2",), 42: ("Bumper1", "Bumper3")}
DOUBLE_INSERTS = {5: ("l5", "l500"), 20: ("l20", "l200"), 36: ("l36", "l360"), 52: ("l52", "l520")}
ROM_ARCHIVES = {
	"hglbtrtr": "e1bf1c869aa00e0cfc2d526eac265aca42cea94726192f974b0bf7b178083fad",
	"hglbtrtb": "a97ca0ec417a0edd442994934f3829638ec0860ca56e16a8ed671de152edaffa",
}
MANUAL_BYTES = 7067665


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def file_digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def env_root(name: str) -> Path | None:
	value = os.environ.get(name)
	return Path(value) if value else None


class HarlemGlobetrottersDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.summary = load(SUMMARY_PATH)
		cls.seed = load(SPATIAL_SEED)
		cls.photo = load(PHOTO_SEED)
		cls.points = {name: (item["x"], item["y"]) for name, item in cls.seed["objects"].items()}
		cls.points |= {name: (item["x"], item["y"]) for name, item in curator.BOARD["positions"].items()}
		cls.inputs = cls.definition["inputs"]
		cls.outputs = cls.definition["outputs"]
		cls.switches = {d["binding"]["device"]: d for d in cls.inputs if d["binding"]["group"] == "pinmame.input.switch"}
		cls.dips = {d["binding"]["device"]: d for d in cls.inputs if d["binding"]["group"] == "pinmame.input.dip"}
		cls.solenoids = {d["binding"]["device"]: d for d in cls.outputs if d["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {d["binding"]["device"]: d for d in cls.outputs if d["binding"]["group"] == "pinmame.output.lamp"}
		cls.sources = {s["id"]: s for s in cls.definition["sources"]}

	def placement(self, device: dict, index: int = 0) -> tuple[float, float]:
		item = device["spatial"]["placements"][index]
		return item["x"], item["y"]

	# ------------------------------------------------------------- identity --
	def test_identity(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(
			(MACHINE_ID, "Harlem Globetrotters on Tour", "Bally", 1979, 1125, "GRnwQ-M9R5d"),
			(machine["id"], machine["name"], machine["manufacturer"], machine["year"], machine["ipdb_id"], machine["opdb_id"]),
		)
		self.assertEqual({"width": 952.0, "height": 1974.0}, {k: machine["playfield"][k] for k in ("width", "height")})
		self.assertEqual({"platform": "pinmame.by35", "inversion_applied_by_emulator": True}, self.definition["controller"])
		self.assertFalse(PARTIAL_PATH.exists())

	def test_drivers_and_the_seven_digit_conversion(self) -> None:
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"hglbtrtr", "hglbtrtb"}, set(drivers))
		self.assertEqual("identical", drivers["hglbtrtr"]["physical_compatibility"])
		self.assertNotIn("display_overrides", drivers["hglbtrtr"])
		self.assertEqual("hglbtrtr", drivers["hglbtrtb"]["clone_of"])
		self.assertEqual("compatible", drivers["hglbtrtb"]["physical_compatibility"])
		self.assertEqual([1, 9, 17, 25], [o["segment_start"] for o in drivers["hglbtrtb"]["display_overrides"]])
		self.assertEqual({7}, {o["width"] for o in drivers["hglbtrtb"]["display_overrides"]})
		self.assertIn("090", drivers["hglbtrtb"]["variant_notes"])
		self.assertEqual(sorted(drivers), sorted(self.summary["driver_ids"]))
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual({"hglbtrtr", "hglbtrtb"}, {d["id"] for d in catalog["drivers"] if d["machine_id"] == MACHINE_ID})

	def test_displays(self) -> None:
		layout = {d["id"]: (d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]}
		self.assertEqual({
			"display.player-1-score": (0, 2, 6), "display.player-2-score": (1, 10, 6), "display.player-3-score": (2, 18, 6),
			"display.player-4-score": (3, 26, 6), "display.credits": (4, 35, 2), "display.ball-in-play-match": (5, 38, 2),
		}, layout)

	def test_no_other_bally_machine_id_or_driver_appears(self) -> None:
		"""The lamp chain is borrowed from the Kiss record by reasoning, never by copying its device data."""
		catalog = load(ROOT / "catalog" / "pinmame.json")
		foreign_drivers = {d["id"] for d in catalog["drivers"] if d["machine_id"].startswith("bally.") and d["machine_id"] != MACHINE_ID}
		self.assertIn("kiss", foreign_drivers)
		text = json.dumps(self.definition) + KNOWLEDGE_PATH.read_text(encoding="utf-8")
		tokens = set(re.findall(r"[a-z0-9_]{3,}", text))
		self.assertEqual(set(), tokens & foreign_drivers)
		foreign_machines = {m["id"] for m in catalog["machines"] if m["id"] != MACHINE_ID}
		self.assertEqual([], [m for m in foreign_machines if m in text])

	# ------------------------------------------------------------- coverage --
	def test_coverage_is_author_ready(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		catalog = load(ROOT / "catalog" / "pinmame.json")
		(entry,) = [m for m in catalog["machines"] if m["id"] == MACHINE_ID]
		self.assertEqual(100, entry["completion_score"])
		self.assertIn("**author_ready**", KNOWLEDGE_PATH.read_text(encoding="utf-8"))

	def test_every_source_records_when_it_was_acquired(self) -> None:
		for source in self.definition["sources"]:
			if source["id"] in (curator.S_PROFILE, curator.S_CALLOUTS):  # part of this repository, so identified by its digest
				self.assertEqual(file_digest(ROOT / source["uri"].removeprefix("internal:")), source["sha256"], source["id"])
			else:
				self.assertRegex(source.get("acquired_at", ""), r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", source["id"])
			for field in ("license", "attribution"):
				self.assertTrue(source.get(field), (source["id"], field))
		self.assertEqual(
			{"pinmame.catalog.46e1a01a0f73", "pinmame.core.46e1a01a0f73", "controller-profile.pinmame-by35", "ipdb.1125",
			 "manual.bally.harlem-globetrotters-on-tour.1979", "vpinmame-library.bally-vbs", "vpx-script.harlem-globetrotters.1-2-0",
			 "vpx-table.harlem-globetrotters.1-0", "runtime.harlem-globetrotters-on-tour.harness",
			 "runtime.harlem-globetrotters-on-tour.hglbtrtr.switch-2-in-play", curator.S_CALLOUTS, *curator.PHOTO_RECORDS},
			set(self.sources),
		)
		self.assertNotIn("L:", json.dumps(self.definition["sources"]))

	def test_internal_sources_are_attached_to_their_bytes(self) -> None:
		self.assertEqual(file_digest(SUMMARY_PATH), self.sources["runtime.harlem-globetrotters-on-tour.harness"]["sha256"])
		self.assertEqual(file_digest(SWITCH2_PATH), self.sources["runtime.harlem-globetrotters-on-tour.hglbtrtr.switch-2-in-play"]["sha256"])
		self.assertEqual("8371478a7640f1896dcdf565aed340dc5df989ba", load(SWITCH2_PATH)["source"]["revision"])
		self.assertEqual(self.seed["table_sha256"], self.sources["vpx-table.harlem-globetrotters.1-0"]["sha256"])
		self.assertEqual(MANUAL_BYTES, int(re.search(r"([\d,]+) bytes", self.sources["manual.bally.harlem-globetrotters-on-tour.1979"]["locator"]).group(1).replace(",", "")))

	# ----------------------------------------------------------- solenoids --
	def test_printed_test_numbers_are_paired_by_the_rom(self) -> None:
		observed = self.summary["runtime"]["observations"]["physical_service_solenoid_to_public"]
		self.assertEqual({str(t): p for t, (p, _) in TEST_TO_PUBLIC.items()}, observed)
		self.assertEqual([p for _, (p, _) in sorted(TEST_TO_PUBLIC.items())], self.summary["runtime"]["observations"]["runs"]["solenoid-test-hglbtrtr"]["ordered_solenoid_on_sequence"])
		for test, (public, device_id) in TEST_TO_PUBLIC.items():
			device = self.solenoids[public]
			self.assertEqual(device_id, device["id"], public)
			self.assertEqual("used", device["availability"], public)
			self.assertIn({"namespace": "manual.self-test", "value": str(test)}, device["aliases"], public)

	def test_the_sound_module_has_no_diagnostic_button(self) -> None:
		device = self.switches[-5]
		self.assertEqual("unused", device["availability"])
		self.assertNotIn("switch_type", device["physical"])
		self.assertIn("no processor and no button", device["physical"]["notes"])
		self.assertEqual(("not_applicable", "unused"), (device["spatial"]["status"], device["spatial"]["reason"]))
		self.assertLessEqual({"manual.bally.harlem-globetrotters-on-tour.1979", "pinmame.core.46e1a01a0f73"}, set(device["provenance"]["source_refs"]))
		source = next(row for row in self.definition["sources"] if row["id"] == "manual.bally.harlem-globetrotters-on-tour.1979")
		self.assertTrue(any(row["path"].endswith("/sound-module.md") for row in source["excerpts"]))

	def test_unused_and_missing_solenoid_addresses(self) -> None:
		self.assertEqual({1, 2, 3, 4, 5, 20}, {a for a, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertEqual(set(range(1, 16)) | set(range(17, 21)) | set(range(45, 49)), set(self.solenoids))
		self.assertIn("power-on pulse", self.solenoids[20]["physical"]["notes"])
		seen = set(self.summary["runtime"]["observations"]["solenoid_addresses_seen"])
		self.assertEqual(set(), seen & {1, 2, 3, 4, 5, 16})
		self.assertEqual(set(range(6, 16)) | {17, 18, 19, 20}, seen)

	def test_continuous_outputs(self) -> None:
		self.assertEqual("relay", self.solenoids[19]["kind"])
		self.assertIn("cabinet.relay", self.solenoids[19]["roles"])
		self.assertIn("cabinet.coin-door", self.solenoids[18]["roles"])
		for address, transistor in ((17, "Q17"), (18, "Q19"), (19, "Q15")):
			self.assertEqual(transistor, self.solenoids[address]["wiring"]["driver_transistor"], address)
		self.assertIn("energized means closed", self.solenoids[17]["physical"]["notes"])
		self.assertIn("A tilt closes the FREE BALL GATE", self.solenoids[17]["physical"]["notes"])

	def test_gameplay_closures_fire_their_own_coils(self) -> None:
		relationships = {(r["source"], r["destination"]): r["kind"] for r in self.definition["relationships"]}
		gameplay: dict[int, set[int]] = {}
		for item in self.summary["runtime"]["observations"]["named_action_observations"]:
			if item["label"].startswith("gameplay:"):
				gameplay.setdefault(item["input_address"], set()).update(item["transitioned_solenoid_addresses"])
		for switch, (coil, kind) in SWITCH_TO_COIL.items():
			self.assertEqual(kind, relationships.get((self.switches[switch]["id"], self.solenoids[coil]["id"])), switch)
			self.assertIn(coil, gameplay[switch], switch)
		self.assertEqual("relay_gated", relationships[("switch.left-flipper-button", "device.left-flippers")])
		self.assertEqual("relay_gated", relationships[("switch.right-flipper-button", "device.right-flipper")])
		self.assertEqual(10, len(relationships))

	def test_flippers(self) -> None:
		right, left = self.solenoids[46], self.solenoids[48]
		self.assertEqual(("device.right-flipper", 1, 1), (right["id"], right["physical"]["quantity"], len(right["spatial"]["placements"])))
		self.assertEqual(("device.left-flippers", 2, 2), (left["id"], left["physical"]["quantity"], len(left["spatial"]["placements"])))
		self.assertIn("LEFT FLIPPER E.O.S.", left["physical"]["notes"])
		for address in (45, 47):
			self.assertEqual("virtual", self.solenoids[address]["kind"], address)
			self.assertEqual("not_applicable", self.solenoids[address]["spatial"]["status"], address)
		self.assertEqual("used", self.switches[82]["availability"])
		self.assertEqual("used", self.switches[84]["availability"])
		# core.h's flipper column: 81/83 are the lower end-of-stroke bits, 85-88 the upper ones; FLIP_SW(FLIP_L) reads only 82 and 84.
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
			self.assertEqual("validated", device["provenance"]["status"], address)
			for source in ("pinmame.core.46e1a01a0f73", "controller-profile.pinmame-by35"):
				self.assertIn(source, device["provenance"]["source_refs"], address)
		for address in (81, 83):
			self.assertIn("staged", self.switches[address]["physical"]["notes"], address)
			self.assertIn("runtime.harlem-globetrotters-on-tour.harness", self.switches[address]["provenance"]["source_refs"], address)
		for address in (46, 48):
			self.assertNotIn("manual.self-test", {a["namespace"] for a in self.solenoids[address]["aliases"]}, address)

	# ------------------------------------------------------------ switches --
	def test_switch_inventory(self) -> None:
		# Every public switch address the BY35 profile declares has exactly one disposition here.
		profile = load(ROOT / "controllers" / "pinmame" / "by35.json")
		group = next(g for g in profile["groups"] if g["id"] == "pinmame.input.switch")
		declared: set[int] = set()
		for rule in group["address_rules"]:
			declared |= set(rule["values"]) if "values" in rule else set(range(rule["minimum"], rule["maximum"] + 1))
		self.assertEqual(set(range(-7, -4)) | set(range(1, 49)) | set(range(81, 89)), declared)
		self.assertEqual(declared, set(self.switches))
		self.assertEqual(len(self.switches), len([d for d in self.inputs if d["binding"]["group"] == "pinmame.input.switch"]))
		self.assertEqual(UNUSED_SWITCHES | {81, 83, 85, 86, 87, 88}, {a for a, d in self.switches.items() if d["availability"] == "unused"})
		self.assertEqual(set(range(1, 33)), set(self.dips))
		for address, device in self.switches.items():
			if device["availability"] == "used":
				self.assertIs(False, device["normally_closed"], address)
		self.assertEqual(CABINET_SWITCHES, {a for a, d in self.switches.items() if 0 < a < 49 and d["availability"] == "used" and d["spatial"]["status"] == "not_applicable"})
		self.assertEqual({"control_connection": "A4J3-3", "return_connection": "A4J3-16"}, {k: self.switches[16]["wiring"][k] for k in ("control_connection", "return_connection")})
		self.assertEqual({"control_connection": "A4J2-1", "return_connection": "A4J2-14"}, {k: self.switches[7]["wiring"][k] for k in ("control_connection", "return_connection")})

	def test_switch_test_showed_every_wired_address(self) -> None:
		runs = self.summary["runtime"]["observations"]["runs"]
		self.assertIn("public 1 to 40", runs["switch-test-hglbtrtr"]["note"])
		self.assertIn("closing 41 to 48 showed nothing", runs["switch-test-hglbtrtr"]["note"])
		self.assertIn("41 to 48 not", runs["switch-test-hglbtrtb"]["note"])

	def test_parallel_contacts_have_one_placement_each(self) -> None:
		for address, quantity in {7: 3, 16: 2, 34: 2, 36: 2, 37: 2}.items():
			self.assertEqual(quantity, self.switches[address]["physical"]["quantity"], address)
		self.assertEqual(
			[self.placement(self.switches[34], 0), self.placement(self.switches[34], 1)],
			[(self.seed["objects"][name]["x"], self.seed["objects"][name]["y"]) for name in ("Sling1", "Sling2")],
		)
		positions = curator.REGISTER["positions"]
		for address, side in ((36, "right"), (37, "left")):
			for index, end in enumerate(("rear", "front")):
				item = positions[f"slingshot-switch.{side}-{end}"]
				self.assertEqual((item["x"], item["y"]), self.placement(self.switches[address], index), (address, end))
		# The plumb bob and ball tilt are in the cabinet; only the panel tilt has a playfield position.
		(panel,) = self.switches[7]["spatial"]["placements"]
		self.assertEqual("switch.tilt-panel-plumb-bob-and-ball-tilts.panel", panel["id"])
		self.assertEqual((positions["panel-tilt"]["x"], positions["panel-tilt"]["y"]), (panel["x"], panel["y"]))

	def test_library_defaults_are_not_taken_as_names(self) -> None:
		self.assertEqual("switch.drop-target-c", self.switches[2]["id"])
		self.assertIn("swBallRollTilt", self.switches[2]["physical"]["notes"])
		self.assertEqual("switch.coin-i-left", self.switches[10]["id"])
		self.assertEqual("switch.coin-ii-middle", self.switches[11]["id"])
		self.assertIn("runtime.harlem-globetrotters-on-tour.hglbtrtr.switch-2-in-play", self.switches[2]["provenance"]["source_refs"])

	def test_option_switches_carry_the_printed_functions(self) -> None:
		self.assertIn("Balls per game (ON 5, OFF 3)", self.dips[31]["physical"]["notes"])
		for number in (21, 22):
			self.assertIn("Score version", self.dips[number]["physical"]["notes"], number)
			self.assertIn("vpx-script.harlem-globetrotters.1-2-0", self.dips[number]["provenance"]["source_refs"], number)

	def test_legacy_compatibility_aliases_are_preserved_by_binding(self) -> None:
		seed = load(curator.LEGACY_ALIAS_SEED_PATH)
		self.assertEqual(MACHINE_ID, seed["machine_id"])
		by_group = {"pinmame.input.switch": self.switches, "pinmame.output.lamp": self.lamps, "pinmame.output.solenoid": self.solenoids}
		self.assertEqual(set(by_group), set(seed["aliases"]))
		for group, entries in seed["aliases"].items():
			for address, aliases in entries.items():
				present = {(a["namespace"], a["value"]) for a in by_group[group][int(address)]["aliases"]}
				self.assertLessEqual({tuple(a) for a in aliases}, present, (group, address))
		self.assertIn(("vpe-legacy.switch", "007"), {(a["namespace"], a["value"]) for a in self.switches[7]["aliases"]})
		self.assertNotIn(("vpe-legacy.switch", "s_ball_roll_tilt"), {(a["namespace"], a["value"]) for a in self.switches[2]["aliases"]})
		# The import's bindings at switch 134 and solenoids 33, 35 and 37 have no public address on BY35.
		self.assertNotIn(134, self.switches)
		self.assertEqual(set(), {33, 35, 37} & set(self.solenoids))
		self.assertIn("134", seed["source"])

	# ---------------------------------------------------------------- lamps --
	def test_sixty_lamps_all_used(self) -> None:
		self.assertEqual(LAMP_ADDRESSES, sorted(self.lamps))
		self.assertTrue(all(d["availability"] == "used" for d in self.lamps.values()))
		self.assertEqual(LAMP_ADDRESSES, self.summary["runtime"]["observations"]["lamp_addresses_seen"])
		self.assertEqual([16, 32, 48], self.summary["runtime"]["observations"]["lamp_decoder_holes_not_seen"])
		self.assertEqual(SWITCH_TO_LAMP_ON, self.summary["runtime"]["observations"]["switch_to_lamp"])
		for switch, lamp in SWITCH_TO_LAMP_ON.items():
			self.assertIn("runtime.harlem-globetrotters-on-tour.harness", self.lamps[lamp]["provenance"]["source_refs"], lamp)

	def test_backbox_lamps(self) -> None:
		backbox = {a for a, d in self.lamps.items() if (d.get("spatial") or {}).get("status") == "not_applicable"}
		self.assertEqual(set(BACKBOX_LAMPS), backbox)
		for address, label in BACKBOX_LAMPS.items():
			self.assertEqual(label, self.lamps[address]["label"])
			self.assertEqual(["cabinet.backglass"], self.lamps[address]["roles"])

	def test_lamp_43_drives_the_playfield_and_back_box_shoot_again(self) -> None:
		lamp = self.lamps[43]
		self.assertEqual(("Shoot again", "playfield and back box"), (lamp["label"], lamp["physical"]["location"]))
		self.assertNotIn("quantity", lamp["physical"])
		self.assertIn("print that pin N/U and put wire 47 on A5J2-9", lamp["physical"]["notes"])
		addresses = {a["value"] for a in lamp["aliases"] if a["namespace"] == "manual.address"}
		self.assertEqual({"A5J3-22", "A5J2-9"}, addresses)
		self.assertEqual("A5J3-22", lamp["wiring"]["drive_connection"])

	def test_table_b_pins_are_the_j2_playfield_lamps(self) -> None:
		j2 = {d["wiring"]["drive_connection"]: a for a, d in self.lamps.items() if d["wiring"]["drive_connection"].startswith("A5J2-") and a not in BACKBOX_LAMPS}
		self.assertEqual(TABLE_B, j2)

	def test_every_playfield_lamp_is_placed_on_its_inserts(self) -> None:
		for address, device in self.lamps.items():
			if address in BACKBOX_LAMPS:
				continue
			names = BUMPER_CAPS.get(address) or DOUBLE_INSERTS.get(address) or (f"l{address}",)
			self.assertEqual([(self.seed["objects"][n]["x"], self.seed["objects"][n]["y"]) for n in names], [self.placement(device, i) for i in range(len(device["spatial"]["placements"]))], address)
			self.assertEqual("validated", device["spatial"]["status"], address)
			if address != 43:
				self.assertEqual(len(names), device["physical"]["quantity"], address)
			if address not in BUMPER_CAPS:
				self.assertEqual({address}, {self.seed["objects"][n]["timer_interval"] for n in names}, address)

	def test_each_lamp_light_lies_nearest_its_own_insert(self) -> None:
		inserts = {key: (item["x"], item["y"]) for key, item in curator.REGISTER["positions"].items() if key.startswith("lamp.")}
		self.assertEqual(57, len(inserts))
		for key, seeded in self.photo["positions"].items():
			if key.startswith("lamp."):
				(name,) = [check["object"] for check in seeded["checks"] if "object" in check]
				self.assertEqual(key, min(inserts, key=lambda other: playfield_register.distance(self.points[name], inserts[other])), name)
				self.assertEqual(key, f"lamp.{name.removeprefix('l')}")

	# --------------------------------------------------------------- spatial --
	def test_placements_match_the_frozen_table_objects(self) -> None:
		objects = self.seed["objects"]
		for address, (_, _, _, _, _, _, names) in curator.SWITCHES.items():
			if address in (8, 36, 37):
				continue  # measured on the photographs
			for index, name in enumerate(names):
				self.assertEqual((objects[name]["x"], objects[name]["y"]), self.placement(self.switches[address], index), address)
		for name, address in (("Bumper1", 9), ("Bumper3", 8), ("Bumper2", 10), ("sw24", 13), ("sw32", 14), ("RightLaneGate", 17), ("RightFlipper", 46)):
			self.assertEqual((objects[name]["x"], objects[name]["y"]), self.placement(self.solenoids[address]), address)
		centre = tuple(round(sum(objects[f"d{i}"][axis] for i in range(1, 5)) / 4 / self.seed["bounds"][edge], 6) for axis, edge in (("raw_x", "right"), ("raw_y", "bottom")))
		self.assertEqual(centre, self.placement(self.solenoids[15]))
		for name, item in objects.items():
			self.assertAlmostEqual(item["raw_x"] / self.seed["bounds"]["right"], item["x"], places=5, msg=name)
			self.assertAlmostEqual(item["raw_y"] / self.seed["bounds"]["bottom"], item["y"], places=5, msg=name)
			self.assertTrue(0 <= item["x"] <= 1 and 0 <= item["y"] <= 1, name)
		outhole = curator.REGISTER["positions"]["outhole"]
		for device in (self.switches[8], self.solenoids[7]):
			self.assertEqual((outhole["x"], outhole["y"]), self.placement(device), device["id"])

	def test_the_photographs_decide_what_figure_v_cannot(self) -> None:
		seed = load(CALLOUT_SEED)
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition))
		failing = {pid for pid, d in decisions["placements"].items() if not d["agrees"]}
		self.assertEqual((36, 10), (len(decisions["placements"]), len(failing)))
		self.assertEqual(failing, set(load(REPORT_JSON)["callout_check"]["beyond_limit"]))
		placed = {p["id"]: (d, p) for d in self.inputs + self.outputs for p in (d.get("spatial") or {}).get("placements", [])}
		self.assertEqual({"validated"}, {p["provenance"]["status"] for _, p in placed.values()})
		for pid in failing:
			device, item = placed[pid]
			self.assertTrue(any(ref.startswith("photo.") for ref in item["provenance"]["source_refs"]), pid)
			self.assertNotIn(curator.S_CALLOUTS, item["provenance"]["source_refs"])
			self.assertIn("the drawing therefore does not confirm", device["physical"]["notes"])

	def test_a_placement_only_the_drawing_could_confirm_needs_the_drawing(self) -> None:
		"""Without its photographs the target saucer has nothing but a callout beyond the limit."""
		definition = curator._build_definition()
		decisions = drawing_callouts.apply_to_definition(definition, load(CALLOUT_SEED), curator.S_CALLOUTS)
		item = next(p for d in definition["inputs"] for p in (d.get("spatial") or {}).get("placements", []) if p["id"] == "switch.target-saucer.sensor")
		item["provenance"]["source_refs"] = [curator.S_TABLE]
		with self.assertRaisesRegex(SystemExit, "neither the drawing nor a photograph"):
			curator.name_the_photographs(definition, decisions)

	# ------------------------------------------------------- photo register --
	def test_general_illumination_has_a_device_for_each_string(self) -> None:
		strings = {d["binding"]["device"]: d for d in self.outputs if d["binding"]["group"] == "physical.output.gi"}
		self.assertEqual({1: 21, 2: None, 3: None, 4: 3}, {number: d["physical"].get("quantity") for number, d in strings.items()})
		self.assertEqual({"gi"}, {d["kind"] for d in strings.values()})
		sockets = {key: item for key, item in curator.REGISTER["positions"].items() if key.startswith("gi.")}
		self.assertEqual(
			{key.replace("gi.", "gi.general-illumination."): (item["x"], item["y"]) for key, item in sockets.items()},
			{p["id"]: (p["x"], p["y"]) for p in strings[1]["spatial"]["placements"]},
		)
		self.assertEqual({"not_applicable"}, {strings[number]["spatial"]["status"] for number in (2, 3, 4)})
		self.assertEqual(set(sockets), set(load(REPORT_JSON)["general_illumination"]["socket_evidence"]))
		self.assertIn("21 #44 bulbs", KNOWLEDGE_PATH.read_text(encoding="utf-8"))
		# The table's twenty illumination lights are checks; the one socket without a light is by the right bumper.
		lights = {key: [c["object"] for c in self.photo["positions"][key]["checks"] if "object" in c] for key in sockets}
		self.assertEqual({f"gi{n}" for n in range(1, 21)}, {name for names in lights.values() for name in names})
		self.assertEqual(["gi.right-bumper-outer"], [key for key, names in lights.items() if not names])

	def test_every_socket_is_seen_on_a_photograph_that_checks_it(self) -> None:
		strings = next(d for d in self.outputs if d["id"] == "gi.general-illumination")
		placements = {p["id"].replace("gi.general-illumination.", "gi."): p["provenance"] for p in strings["spatial"]["placements"]}
		self.assertEqual(set(placements), set(curator.SOCKET_EVIDENCE))
		for name, seen in curator.SOCKET_EVIDENCE.items():
			self.assertTrue(seen, name)
			self.assertLessEqual({curator.PHOTO_SOURCES[page] for page in seen}, set(placements[name]["source_refs"]), name)

	def test_a_hole_without_socket_evidence_is_not_validated(self) -> None:
		for name in ("gi.rear-right-corner", "gi.right-bumper-outer"):
			with self.subTest(name), mock.patch.dict(curator.SOCKET_EVIDENCE):
				del curator.SOCKET_EVIDENCE[name]
				definition = curator.build_definition()
				self.assertEqual(("partial", ["spatial_placement"]), (definition["coverage"]["status"], definition["coverage"]["missing"]))
		with mock.patch.dict(curator.SOCKET_EVIDENCE, {"gi.rear-right-corner": {"under-old": "a socket nobody read"}}), self.assertRaisesRegex(SystemExit, "gi.rear-right-corner: its socket evidence"):
			curator.build_definition()

	def test_each_burning_bulb_belongs_to_the_nearest_lamp_hole(self) -> None:
		"""A light on the lit photograph says which hole is fitted only if no other illumination hole lies as near."""
		sockets = {key: (item["x"], item["y"]) for key, item in curator.REGISTER["positions"].items() if key.startswith("gi.")}
		scan = self.photo["pages"]["table-playfield"]
		seed = self.photo["pages"]["lit-whole"]

		def frame(control: dict) -> tuple[float, float]:
			if "object" in control:
				return self.points[control["object"]]
			x, y = scan["reads"][control["read"]]["pixel"]
			return x / scan["image"]["width"], y / scan["image"]["height"]

		fit = playfield_register.homography([(tuple(c["pixel"]), frame(c)) for c in seed["controls"]])
		seen = 0
		for key, position in self.photo["positions"].items():
			for check in position["checks"]:
				if key.startswith("gi.") and check.get("page") == "lit-whole":
					point = playfield_register.project(fit, tuple(seed["reads"][check["read"]]["pixel"]))
					near = sorted((playfield_register.distance(point, at), name) for name, at in sockets.items())
					self.assertEqual(key, near[0][1])
					self.assertGreater(near[1][0], 3 * near[0][0], key)
					seen += 1
		self.assertGreaterEqual(seen, sum("lit-whole" in item for item in curator.SOCKET_EVIDENCE.values()))

	def test_the_back_box_bulbs_are_counted_on_two_photographs(self) -> None:
		seed = load(curator.BACK_BOX_SEED_PATH)
		self.assertEqual(29, curator.BACK_BOX_BULBS)
		self.assertEqual(28, sum(bulb["burning"] for bulb in seed["open_bulbs"]))
		strings = [d for d in self.outputs if d["id"] in ("gi.back-box-first", "gi.back-box-second")]
		self.assertEqual(2, len(strings))
		for device in strings:
			self.assertIn("together have 29 bulbs", device["physical"]["notes"])
			self.assertNotIn("quantity", device["physical"])
			self.assertLessEqual({curator.S_BOARD_UNLIT, curator.S_BOARD_LIT}, set(device["provenance"]["source_refs"]))
		displaced, repeated, shifted = copy.deepcopy(seed), copy.deepcopy(seed), copy.deepcopy(seed)
		displaced["open_bulbs"][3]["lit"][0] += 12
		repeated["open_bulbs"][3] = copy.deepcopy(repeated["open_bulbs"][4])
		for side in ("unlit", "lit"):
			x, y = shifted["open_bulbs"][4][side]
			shifted["open_bulbs"][3][side] = [x + 1, y]
		for changed, reason in ((displaced, "back box: the bulb"), (repeated, "back box: 29 bulb pairs name only 28 different bulbs"), (shifted, "back box: two bulbs on the unlit photograph lie 1.0 pixels apart")):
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
			for name in objects:
				self.assertTrue(key.startswith("gi.") or name == "Drain" or self.points[name] in points, key)
			if key.startswith("gi.") or not (objects or key.startswith(("spinner-post.", "spinner-switch."))):
				self.assertIn((item["x"], item["y"]), points, key)

	def test_the_spinners_hang_between_their_posts(self) -> None:
		for number in curator.SPINNERS:
			self.assertLess(max(curator.spinner_offset(number)), 0.01, number)
		gaps = [curator.post_gap(number) for number in curator.SPINNERS]
		self.assertLessEqual(max(gaps) - min(gaps), 4)

	def test_every_position_is_enclosed_and_confirmed_on_a_photograph(self) -> None:
		for key, item in curator.REGISTER["positions"].items():
			self.assertTrue(item["enclosed"], key)
			seeded = self.photo["positions"][key]
			pages = {seeded["page"], *(check["page"] for check in seeded["checks"] if "page" in check)}
			self.assertGreaterEqual(len(pages - {"table-playfield"}), 1, key)

	def test_an_extrapolated_position_downgrades_the_record(self) -> None:
		register = copy.deepcopy(curator.REGISTER)
		register["positions"]["gi.rear-left-corner"]["enclosed"] = False
		with mock.patch.object(curator, "REGISTER", register):
			definition = curator.build_definition()
		self.assertEqual(("partial", ["spatial_placement"]), (definition["coverage"]["status"], definition["coverage"]["missing"]))
		for key, message in (("lamp.14", "l14"), ("rebound.right", "Sling2"), ("spinner-post.side-left", "between its posts")):
			register = copy.deepcopy(curator.REGISTER)
			register["positions"][key]["enclosed"] = False
			with self.subTest(key), mock.patch.object(curator, "REGISTER", register), self.assertRaisesRegex(SystemExit, message):
				curator.build_definition()

	def test_the_photo_register_refuses_a_moved_read_and_a_missing_check(self) -> None:
		playfield_register.evaluate(self.photo, self.points)
		moved = copy.deepcopy(self.photo)
		position = moved["positions"]["panel-tilt"]
		moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 200
		with self.assertRaisesRegex(ValueError, "panel-tilt"):
			playfield_register.evaluate(moved, self.points)
		unchecked = copy.deepcopy(self.photo)
		unchecked["positions"]["panel-tilt"]["checks"] = []
		with self.assertRaisesRegex(ValueError, "panel-tilt"):
			playfield_register.evaluate(unchecked, self.points)
		few = copy.deepcopy(self.photo)
		few["pages"]["under-whole"]["controls"] = few["pages"]["under-whole"]["controls"][:5]
		with self.assertRaisesRegex(ValueError, "controls"):
			playfield_register.evaluate(few, self.points)

	def test_the_board_register_ends_on_the_corners_of_the_table(self) -> None:
		seed = load(curator.BOARD_SEED_PATH)
		for side in ("rear-left", "rear-right"):
			self.assertIn({"object": f"table.{side}-corner"}, seed["positions"][f"board.{side}-corner"]["checks"])
		points = {name: (item["x"], item["y"]) for name, item in self.seed["objects"].items()}
		with self.assertRaisesRegex(ValueError, "board.rear-right-corner"):
			playfield_register.evaluate(seed, points | curator.CORNERS | {"table.rear-right-corner": (0.97, 0.0)})

	def test_every_open_hole_of_the_bare_playfield_is_explained(self) -> None:
		holes = self.photo["open_holes"]
		self.assertEqual(39, len(holes))
		self.assertTrue(all(("position" in hole) != ("part" in hole) for hole in holes))
		illumination = {key for key in self.photo["positions"] if key.startswith("gi.")}
		self.assertEqual(illumination, {hole["position"] for hole in holes if hole.get("position", "").startswith("gi.")})
		moved = copy.deepcopy(self.photo)
		next(hole for hole in moved["open_holes"] if hole.get("position") == "gi.side-targets-rear")["position"] = "gi.side-targets-front"
		with self.assertRaisesRegex(ValueError, "gi.side-targets-front: the open hole"):
			playfield_register.evaluate(moved, self.points)

	def test_photograph_sources_carry_the_register_digests(self) -> None:
		sources = {s["id"]: s for s in self.definition["sources"] if s["id"].startswith("photo.")}
		self.assertEqual(set(curator.PHOTO_RECORDS), set(sources))
		for page, source_id in curator.PHOTO_SOURCES.items():
			self.assertEqual(self.photo["pages"][page]["image"]["sha256"], sources[source_id]["sha256"], page)

	def test_spatial_report_matches_the_definition(self) -> None:
		report = load(REPORT_JSON)
		self.assertEqual("pinmame-spatial-audit", report["format"])
		self.assertEqual(file_digest(DEFINITION_PATH), report["definition_sha256"])
		ids = {d["id"] for d in self.inputs + self.outputs}
		for disclosure in report["projection_disclosures"]:
			self.assertTrue(set(disclosure["devices"]) <= ids, disclosure["devices"])
		self.assertEqual([], report["unplaced_physical_devices"])
		self.assertEqual([], report["unvalidated_placements"])
		self.assertEqual(file_digest(SPATIAL_SEED), report["source_hashes"]["spatial_seed_sha256"])

	# ----------------------------------------------------------- determinism --
	def test_curator_reproduces_the_artifacts(self) -> None:
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_harlem_globetrotters.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)

	def test_curator_detects_drift_in_an_isolated_copy(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			copies = {name: base / name for name in ("definition.json", "knowledge.md", "report.json", "report.md")}
			for name, source in zip(copies, (DEFINITION_PATH, KNOWLEDGE_PATH, REPORT_JSON, REPORT_MD)):
				copies[name].write_bytes(source.read_bytes())
			command = [
				sys.executable, "-B", str(ROOT / "tools" / "curate_harlem_globetrotters.py"), "--check",
				"--definition", str(copies["definition.json"]), "--knowledge", str(copies["knowledge.md"]),
				"--report-json", str(copies["report.json"]), "--report-md", str(copies["report.md"]),
			]
			untouched = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
			self.assertEqual(0, untouched.returncode, untouched.stderr)
			original = copies["definition.json"].read_bytes()
			self.assertIn(b'"Harlem Globetrotters on Tour"', original)
			copies["definition.json"].write_bytes(original.replace(b'"Harlem Globetrotters on Tour"', b'"Harlem Globetrotters on Tours"', 1))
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
		register["positions"]["gi.rear-left-corner"]["enclosed"] = False
		for present in ("partial.json", "ready/d.json"):
			for mode in ("--check", "--regenerate"):
				with self.subTest(present=present, mode=mode), tempfile.TemporaryDirectory() as temporary, mock.patch.object(curator, "REGISTER", register):
					base = Path(temporary)
					(base / present).parent.mkdir(exist_ok=True)
					(base / present).write_bytes(b"{}\n")
					code, errors = self.run_curator(base, mode)
					self.assertEqual(2, code)
					self.assertIn("refusing: this build is partial (gi.general-illumination.rear-left-corner)", errors)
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
		count = 0
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				count += 1
				self.assertEqual(excerpt["sha256"], file_digest(ROOT / excerpt["path"]), excerpt["id"])
				self.assertTrue(excerpt["reviewed"], excerpt["id"])
				self.assertTrue(excerpt["transcribed_by"].startswith("curator"), excerpt["id"])
				if "image" in excerpt:
					self.assertEqual(excerpt["image_sha256"], file_digest(ROOT / excerpt["image"]), excerpt["id"])
		self.assertEqual(15, count)
		on_disk = sorted(p.name for p in (ROOT / curator.EXCERPT_DIR).glob("*.md"))
		cited = sorted(Path(e["path"]).name for s in self.definition["sources"] for e in s.get("excerpts", []))
		self.assertEqual(on_disk, cited)

	def test_extraction_modes_require_their_root(self) -> None:
		environment = {k: v for k, v in os.environ.items() if k != "PINMAME_VPX_SOURCES_ROOT"}
		result = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools" / "curate_harlem_globetrotters.py"), "--verify-extraction"],
			capture_output=True, text=True, encoding="utf-8", env=environment,
		)
		self.assertNotEqual(0, result.returncode)
		self.assertIn("PINMAME_VPX_SOURCES_ROOT is required", result.stderr)

	# --------------------------------------------------------- pinned frames --
	def test_a_substituted_frame_is_refused(self) -> None:
		"""A display event at the pinned time and index whose segment words differ is refused, even if it reads the same digits."""
		pins = load(READINGS_SEED)["runs"]
		self.assertEqual("pinmame-segment-readings", load(READINGS_SEED)["format"])
		pinned = pins["solenoid-test-hglbtrtb"]["solenoid test 01"]
		self.assertEqual("01", pinned["reading"])
		# Seven blank-or-digit words reading "01": the comma bit on a blank is masked when decoding, so the digits match.
		event = {"event": "display", "index": pinned["index"], "time_s": pinned["time_s"], "segments": [0x80, 0, 0, 0, 0, 0x3F, 0x06]}
		self.assertEqual("01", summary_tool.reading_of(event)["reading"])
		self.assertNotEqual(pinned["segments_sha256"], summary_tool.segments_sha256(event["segments"]))
		with self.assertRaises(SystemExit):
			summary_tool.verify_cited(pins, "solenoid-test-hglbtrtb", "solenoid test 01", event)
		with self.assertRaises(SystemExit):
			summary_tool.verify_cited(pins, "solenoid-test-hglbtrtb", "solenoid test 99", event)
		self.assertEqual({"solenoid-test-hglbtrtr": 13, "solenoid-test-hglbtrtb": 14, "switch-test-hglbtrtr": 40, "switch-test-hglbtrtb": 40}, {k: len(v) for k, v in pins.items()})
		self.assertEqual("090", pins["solenoid-test-hglbtrtb"]["power-up version"]["reading"])
		self.assertIn(file_digest(READINGS_SEED), self.summary["runtime"]["command_template"])

	# ------------------------------------------------- retained evidence roots --
	def test_runtime_summary_is_reachable_when_configured(self) -> None:
		root = env_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		runs = root / "harlem-globetrotters-on-tour-1979" / "runs"
		for run in self.summary["runtime"]["raw_runs"]:
			directory, driver = run["retained_from"].split("/runs/")[1].rsplit("/", 1)[0].split("/")
			self.assertEqual(run["sha256"], file_digest(runs / directory / driver / "run.json"), run["name"])
			self.assertEqual(run["scenario_sha256"], file_digest(ROOT / run["scenario_path"]), run["name"])
		result = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools" / "harlem_globetrotters_runtime_summary.py"), "--runs", str(runs), "--check"],
			capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(0, result.returncode, result.stderr)
		from build_external_evidence_manifest import check_manifest

		self.assertEqual(self.summary["source"]["sha256"], check_manifest(runs, "hglbtrtr"))
		switch2 = load(SWITCH2_PATH)
		retained = root / "harlem-globetrotters-on-tour-1979" / "harness" / "switch-2-in-play" / "hglbtrtr"
		self.assertEqual(switch2["source"]["sha256"], file_digest(retained / "run.json"))

	def test_a_substituted_frame_in_a_retained_run_is_refused(self) -> None:
		root = env_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		runs = root / "harlem-globetrotters-on-tour-1979" / "runs"
		pins = load(READINGS_SEED)["runs"]
		pinned = pins["solenoid-test-hglbtrtb"]["solenoid test 01"]
		original_load = summary_tool.load_run
		run = original_load(runs, "solenoid-test-hglbtrtb")
		(event,) = [e for e in summary_tool.display_events(run, pinned["index"]) if e["time_s"] == pinned["time_s"]]
		self.assertEqual("01", summary_tool.verify_cited(pins, "solenoid-test-hglbtrtb", "solenoid test 01", event))

		def substituted(directory: Path, name: str) -> dict:
			loaded = original_load(directory, name)
			if name == "solenoid-test-hglbtrtb":
				loaded = copy.deepcopy(loaded)
				for item in loaded["events"]:
					if item["event"] == "display" and item["index"] == pinned["index"] and item["time_s"] == pinned["time_s"]:
						# Same digits, different words: set the masked comma bit on the leading blank.
						item["segments"] = [item["segments"][0] | 0x80, *item["segments"][1:]]
			return loaded

		with mock.patch.object(summary_tool, "load_run", substituted):
			with self.assertRaises(SystemExit) as refused:
				summary_tool.build(runs)
		self.assertIn("solenoid test 01", str(refused.exception))

	def test_table_geometry_is_reachable_when_configured(self) -> None:
		root = env_root("PINMAME_VPX_SOURCES_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		base = root / "bally" / "harlem-globetrotters-on-tour-1979"
		vpx = base / "source" / "Harlem Globetrotters On Tour (Bally 1979).vpx"
		self.assertEqual(self.seed["table_sha256"], file_digest(vpx))
		result = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools" / "harlem_globetrotters_spatial_seed.py"), "--extracted", str(base / "extracted-vpxtool"), "--vpx", str(vpx), "--check"],
			capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(0, result.returncode, result.stderr)
		verified = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools" / "curate_harlem_globetrotters.py"), "--verify-extraction"],
			capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(0, verified.returncode, verified.stderr)
		scan = self.photo["pages"]["table-playfield"]["image"]
		self.assertEqual(scan["sha256"], file_digest(root / scan["path"]))
		self.assertIn(self.seed["extraction_manifest_sha256"], verified.stdout)
		for name, digest in {"Bally.vbs": curator.BALLY_VBS_SHA, "core.vbs": curator.CORE_VBS_SHA}.items():
			self.assertEqual(digest, file_digest(base / "library" / name), name)
		self.assertEqual(curator.EMBEDDED_SCRIPT_SHA, file_digest(base / "extracted-vpxtool" / "script.vbs"))

	def test_manual_and_ipdb_page_are_reachable_when_configured(self) -> None:
		root = env_root("PINMAME_MANUALS_ROOT")
		if root is None:
			self.skipTest("evidence roots are not configured")
		base = root / "by-machine" / MACHINE_ID
		manual = base / "Bally_1979_Harlem_Globetrotters_On_Tour_Manual.pdf"
		self.assertEqual(MANUAL_BYTES, manual.stat().st_size)
		self.assertEqual(self.sources["manual.bally.harlem-globetrotters-on-tour.1979"]["sha256"], file_digest(manual))
		self.assertEqual(self.sources["ipdb.1125"]["sha256"], file_digest(base / "ipdb1125.html"))
		for source_id, record in curator.PHOTO_RECORDS.items():
			self.assertEqual(self.sources[source_id]["sha256"], file_digest(base / record[2]), source_id)
		artifacts = env_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		checked = drawing_callouts.verify_retained(load(CALLOUT_SEED), ROOT, root, artifacts)
		self.assertGreaterEqual(checked, 1)
		if artifacts:
			from build_external_evidence_manifest import check_manifest

			for seed in (self.photo, load(CALLOUT_SEED)):
				retained = seed["retained_artifacts"]
				self.assertEqual(retained["manifest_sha256"], check_manifest(artifacts / retained["directory"], "hglbtrtr"))

	def test_rom_archives_are_reachable_when_configured(self) -> None:
		root = env_root("PINMAME_ROM_LIBRARY_ROOT")
		if root is None:
			self.skipTest("the ROM library root is not configured")
		for driver, digest in ROM_ARCHIVES.items():
			self.assertEqual(digest, file_digest(root / f"{driver}.zip"), driver)
		self.assertEqual(ROM_ARCHIVES["hglbtrtr"], self.summary["runtime"]["rom_archive_sha256"])
		self.assertIn(ROM_ARCHIVES["hglbtrtb"], self.summary["runtime"]["command_template"])


if __name__ == "__main__":
	unittest.main()
