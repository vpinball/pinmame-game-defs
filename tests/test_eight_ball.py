"""Fail-closed tests for the Bally Eight Ball (1977) definition.

The printed solenoid numbers are the ROM's test order, the lamp addresses come from the board chain and this game's own
sheets, and the option switches from the manual and a scan of the ROM's reads. Placements come from the retained table,
checked against Figure V, and from the photo register, which measures the lamp sockets, the slingshot contacts and the
side return kicker on photographs. Tests that need the external evidence roots skip cleanly when those are not configured.
"""

from __future__ import annotations

import contextlib
import copy
import hashlib
import io
import json
import math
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

import curate_eight_ball as curator  # noqa: E402
import drawing_callouts  # noqa: E402
from pinmame_game_defs import jsonio  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402
import eight_ball_option_switches as option_tool  # noqa: E402
import eight_ball_runtime_summary as summary_tool  # noqa: E402
import photo_register  # noqa: E402

MACHINE_ID = "bally.eight-ball.1977"
DEFINITION_PATH = ROOT / "machines" / "author-ready" / "bally" / "eight-ball-1977.json"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / "eight-ball-1977.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "eight-ball-1977.md"
SUMMARY_PATH = ROOT / "evidence" / "runtime" / "by35" / "eight-ball-1977-harness.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / "eight-ball-1977.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / "eight-ball-1977.md"
SEEDS = ROOT / "tools" / "seeds" / "bally"
SPATIAL_SEED = SEEDS / "eight-ball-1977-spatial.json"
CALLOUT_SEED = SEEDS / "eight-ball-1977-callouts.json"
INSERT_SEED = SEEDS / "eight-ball-1977-insert-checks.json"
PHOTO_SEED = SEEDS / "eight-ball-1977-photo-register.json"
OPTION_SEED = SEEDS / "eight-ball-1977-option-switch-reads.json"
READINGS_SEED = SEEDS / "eight-ball-1977-frame-readings.json"
DRIVERS = ("eightbll", "eightblo", "eightblb", "eightblc")
CALLOUTS = "drawing-callouts.eight-ball.2026-12-23"

# Printed solenoid self-test number -> (public address, connector, wire), paired by the ROM's own test.
TEST_TO_PUBLIC = {
	1: (7, "A3J1-5", "63"), 2: (6, "A3J3-4", "83"), 3: (8, "A3J5-10", "74"), 4: (2, "A3J2-9", "58"), 5: (3, "A3J2-10", "57"), 6: (4, "A3J2-11", "56"), 7: (5, "A3J2-12", "54"),
	8: (9, "A3J5-12", "75"), 9: (10, "A3J5-11", "78"), 10: (11, "A3J5-9", "71"), 11: (12, "A3J5-15", "85"), 12: (14, "A3J5-14", "83"), 13: (18, "A3J2-8", "36"),
}
# Playfield switch -> the coil its closure fires in gameplay.
SWITCH_TO_COIL = {40: 9, 39: 10, 38: 11, 37: 12, 36: 14, 34: 8, 8: 7}
UNUSED_SWITCHES = {-5, 4, 5, 12, 13, 14, 15, 35, *range(18, 25), *range(41, 49)}
CABINET_SWITCHES = {6, 7, 9, 10, 11, 16}
LAMP_ADDRESSES = [n for n in range(1, 64) if n % 16 != 0]
BACKBOX_LAMPS = {11, 13, 14, 15, 27, 29, 30, 31, 45, 46, 47, 61, 62, 63}
# The switch that collects each pair of balls -> (solid light, solid rack lamp, striped light, striped rack lamp).
BALLS = {32: (1, 7, 3, 9), 31: (17, 23, 19, 25), 30: (33, 39, 35, 41), 29: (49, 55, 51, 57), 28: (2, 8, 4, 10), 27: (18, 24, 20, 26), 26: (34, 40, 36, 42)}
PLACED_OBJECTS = {
	("switch", 2): "sw2", ("switch", 8): "Drain", ("switch", 38): "Bumper3", ("switch", 39): "Bumper2", ("switch", 40): "Bumper1", ("solenoid", 7): "Drain",
	("solenoid", 9): "Bumper1", ("solenoid", 10): "Bumper2", ("solenoid", 11): "Bumper3", ("solenoid", 12): "LeftSlingShot", ("solenoid", 14): "RightSlingShot",
	("solenoid", 46): "RightFlipper", ("solenoid", 48): "LeftFlipper",
}
MANUAL_BYTES = {"manual.bally.eight-ball.1977": 2110615, "schematics.bally.eight-ball.1977": 11318546, "bulletin.bally.eight-ball.1977-10-01": 82589}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def file_digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def env_root(name: str) -> Path | None:
	value = os.environ.get(name)
	return Path(value) if value else None


def placements(device: dict) -> list[dict]:
	return (device.get("spatial") or {}).get("placements") or []


class EightBallDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.summary = load(SUMMARY_PATH)
		cls.inputs, cls.outputs = cls.definition["inputs"], cls.definition["outputs"]
		cls.groups = {}
		for device in cls.inputs + cls.outputs:
			cls.groups.setdefault(device["binding"]["group"].rsplit(".", 1)[1], {})[device["binding"]["device"]] = device
		cls.switches, cls.dips = cls.groups["switch"], cls.groups["dip"]
		cls.solenoids, cls.lamps = cls.groups["solenoid"], cls.groups["lamp"]
		cls.sources = {s["id"]: s for s in cls.definition["sources"]}
		cls.observations = cls.summary["runtime"]["observations"]
		cls.statuses = {p["id"]: p["provenance"]["status"] for d in cls.inputs + cls.outputs for p in placements(d)}

	def fired(self, label: str) -> list[int]:
		(item,) = [i for i in self.observations["named_action_observations"] if i["label"] == label]
		return item["transitioned_solenoid_addresses"]

	# ------------------------------------------------------------- identity --
	def test_identity(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(
			(MACHINE_ID, "Eight Ball", "Bally", 1977, 760, "GrN7J-MJ78q"),
			tuple(machine[key] for key in ("id", "name", "manufacturer", "year", "ipdb_id", "opdb_id")),
		)
		self.assertEqual("pinmame.by17", self.definition["controller"]["platform"])
		self.assertEqual("0x200000", self.definition["controller"]["hardware_generation"])

	def test_drivers_belong_to_this_record_alone(self) -> None:
		self.assertEqual(set(DRIVERS), {d["id"] for d in self.definition["drivers"]})
		catalog = load(ROOT / "catalog" / "pinmame.json")
		owners = {d["id"]: d["machine_id"] for d in catalog["drivers"] if d["id"] in DRIVERS}
		self.assertEqual({driver: MACHINE_ID for driver in DRIVERS}, owners)
		# Only the 4 KiB free-play set needs an MPU set up for other EPROMs.
		self.assertEqual({"eightblb"}, {d["id"] for d in self.definition["drivers"] if d["physical_compatibility"] != "identical"})

	def test_displays(self) -> None:
		self.assertEqual([6, 6, 6, 6, 2, 2], [d["width"] for d in self.definition["displays"]])

	def test_coverage_is_author_ready(self) -> None:
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual({"validated"}, set(self.definition["coverage"]["dimensions"].values()))
		self.assertEqual("complete", self.definition["knowledge"]["status"])
		self.assertFalse(PARTIAL_PATH.exists())
		self.assertIn("Coverage: **author ready**", KNOWLEDGE_PATH.read_text(encoding="utf-8"))

	def test_the_definition_passes_the_author_ready_validator(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))

	def test_the_lamp_11_proxy_is_recorded_and_not_blocking(self) -> None:
		(conflict,) = self.definition["conflicts"]
		self.assertEqual(("conflict.lamp-11-playfield-proxy", "ignored"), (conflict["id"], conflict["status"]))
		self.assertTrue(conflict["rationale"])
		self.assertEqual("not_applicable", self.lamps[11]["spatial"]["status"])

	def test_every_source_records_when_it_was_acquired(self) -> None:
		for source in self.definition["sources"]:
			self.assertTrue(source.get("acquired_at"), source["id"])
			if source["uri"].startswith("internal:") and "sha256" in source:
				self.assertEqual(source["sha256"], file_digest(ROOT / source["uri"].removeprefix("internal:")), source["id"])

	# ------------------------------------------------------------- solenoids --
	def test_printed_test_numbers_are_paired_by_the_rom(self) -> None:
		expected = {str(k): v[0] for k, v in TEST_TO_PUBLIC.items()} | {"14": 19}
		self.assertEqual(expected, self.observations["physical_service_solenoid_to_public"])
		for number, (address, connection, wire) in TEST_TO_PUBLIC.items():
			wiring = self.solenoids[address]["wiring"]
			self.assertEqual((connection, wire), (wiring["control_connection"], wiring["control_wire"].split()[0]) if "control_wire" in wiring else (wiring["drive_connection"], wiring["drive_wire"]), number)

	def test_solenoid_inventory(self) -> None:
		self.assertEqual([*range(1, 16), *range(17, 21), *range(45, 49)], sorted(self.solenoids))
		self.assertEqual({1, 13, 15, 17, 20}, {n for n, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertEqual({45, 47}, {n for n, d in self.solenoids.items() if d["kind"] == "virtual"})
		self.assertEqual("relay", self.solenoids[19]["kind"])

	def test_closures_fire_their_own_coils(self) -> None:
		labels = {40: "gameplay: public 40 left thumper bumper", 39: "gameplay: public 39 right thumper bumper", 38: "gameplay: public 38 bottom thumper bumper", 37: "gameplay: public 37 left slingshot", 36: "gameplay: public 36 right slingshot", 34: "gameplay: public 34 left lane: ball enters", 8: "gameplay: public 8 ball drains to the outhole"}
		for switch, coil in SWITCH_TO_COIL.items():
			self.assertIn(coil, self.fired(labels[switch]), switch)
		self.assertNotIn(8, self.fired("arrow-lanes: public 34 left lane unlit: ball enters"))
		self.assertIn(8, self.fired("arrow-lanes: public 34 left lane lit: ball enters"))
		pairs = {(r["source"], r["destination"]) for r in self.definition["relationships"]}
		for switch, coil in SWITCH_TO_COIL.items():
			self.assertIn((self.switches[switch]["id"], self.solenoids[coil]["id"]), pairs)
		self.assertEqual({"pulse", "relay_gated"}, {r["kind"] for r in self.definition["relationships"]})

	def test_the_tilt_drops_the_flipper_relay(self) -> None:
		self.assertEqual([19, 45, 46], self.fired("tilt: public 7 tilt"))
		self.assertEqual([], self.fired("tilt: public 84 left flipper button held after tilt"))
		self.assertEqual([], self.fired("tilt: public 1 ten-point rebound after tilt"))
		self.assertNotIn(7, self.fired("tilt: public 8 ball drains with the tilt held closed"))

	# -------------------------------------------------------------- switches --
	def test_switch_inventory(self) -> None:
		self.assertEqual([-7, -6, -5, *range(1, 49), *range(81, 89)], sorted(self.switches))
		unused = {n for n, d in self.switches.items() if d["availability"] == "unused"}
		self.assertEqual(UNUSED_SWITCHES | {81, 83, 85, 86, 87, 88}, unused)
		self.assertEqual({11}, {n for n, d in self.switches.items() if d["availability"] == "optional"})
		for address in set(self.switches) - unused:
			self.assertIs(False, self.switches[address]["normally_closed"], address)
		for address in CABINET_SWITCHES:
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"], address)
		self.assertEqual((3, 3), (self.switches[1]["physical"]["quantity"], len(placements(self.switches[1]))))

	def test_option_switches(self) -> None:
		self.assertEqual(list(range(1, 33)), sorted(self.dips))
		seed = load(OPTION_SEED)
		self.assertEqual({"eightbll", "eightblb"}, set(seed["roms"]))
		for driver, rom in seed["roms"].items():
			self.assertEqual([14, 15, 29], sorted(int(str(s).lstrip("S")) for s in rom["never_tested"]), driver)
		self.assertEqual({14, 15, 29}, {n for n, d in self.dips.items() if d["availability"] == "unused"})

	# ----------------------------------------------------------------- lamps --
	def test_lamp_inventory(self) -> None:
		self.assertEqual(LAMP_ADDRESSES, sorted(self.lamps))
		self.assertEqual({"used"}, {d["availability"] for d in self.lamps.values()})
		self.assertEqual(LAMP_ADDRESSES, sorted(self.observations["lamp_addresses_seen"]))
		self.assertEqual(BACKBOX_LAMPS, {n for n, d in self.lamps.items() if d["spatial"]["status"] == "not_applicable"})
		self.assertEqual({43}, {n for n, d in self.lamps.items() if len(placements(d)) == 2})
		self.assertEqual(47, sum(len(placements(d)) for d in self.lamps.values()))

	def test_ball_lamps_follow_the_ball_switches(self) -> None:
		text = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		for number, (switch, (solid, rack, stripe, striped_rack)) in enumerate(BALLS.items(), 1):
			for ball, light, racked in ((number, solid, rack), (number + 8, stripe, striped_rack)):
				self.assertIn(f"lamp.{ball}-ball-", self.lamps[light]["id"])
				self.assertEqual(f"lamp.racked-{ball}-ball", self.lamps[racked]["id"])
			self.assertRegex(text, rf"\| {switch}, [^|]*\| {solid}, {rack} \| {stripe}, {striped_rack} \|")

	def test_crossed_lamp_pins_follow_the_bulletin(self) -> None:
		self.assertEqual("lamp.same-player-shoots-again", self.lamps[54]["id"])
		self.assertEqual("lamp.credit-indicator", self.lamps[59]["id"])
		self.assertEqual({54: "A5J3-3", 59: "A5J3-13"}, {n: self.lamps[n]["wiring"]["drive_connection"] for n in (54, 59)})

	# --------------------------------------------------------------- spatial --
	def test_every_used_playfield_device_is_placed(self) -> None:
		for device in self.inputs + self.outputs:
			spatial = device["spatial"]
			if spatial["status"] == "not_applicable":
				continue
			self.assertTrue(placements(device), device["id"])
			for item in placements(device):
				self.assertTrue(0 <= item["x"] <= 1 and 0 <= item["y"] <= 1, item["id"])
		self.assertEqual(len(self.statuses), sum(len(placements(d)) for d in self.inputs + self.outputs))

	def test_placements_are_the_bound_table_objects(self) -> None:
		objects = load(SPATIAL_SEED)["objects"]
		for (group, address), name in PLACED_OBJECTS.items():
			(item,) = placements(self.groups[group][address])
			self.assertEqual((objects[name]["x"], objects[name]["y"]), (item["x"], item["y"]), (group, address))
		# The table's Bumper1 is the left bumper; the known-working script's Bumper1 is the bottom one.
		left, right, bottom = (placements(self.switches[n])[0] for n in (40, 39, 38))
		self.assertTrue(left["x"] < right["x"] and bottom["y"] > max(left["y"], right["y"]))

	def test_callout_check_decides_every_validated_placement(self) -> None:
		seed = load(CALLOUT_SEED)
		self.assertEqual((MACHINE_ID, 0.07), (seed["machine_id"], seed["limit"]))
		self.assertEqual(file_digest(CALLOUT_SEED), self.sources[CALLOUTS]["sha256"])
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition), seed["limit"])["placements"]
		self.assertEqual(26, len(decisions))
		self.assertEqual([], [pid for pid, d in decisions.items() if not d["agrees"]])
		flippers = {"device.left-flipper.effect", "device.right-flipper.effect"}
		illumination = {pid for pid in self.statuses if pid.startswith("gi.")}
		self.assertEqual(flippers | {pid for pid in self.measured() if not pid.startswith(("lamp.", "gi."))}, set(seed["excluded_checks"]))
		self.assertEqual(set(self.statuses), set(decisions) | flippers | set(self.measured()) | illumination)
		self.assertEqual({"validated"}, set(self.statuses.values()))
		offsets = curator.control_offsets(seed, "figure-v-solenoids")
		self.assertLess(max(offsets["LeftFlipper"], offsets["RightFlipper"]), 0.07)

	def measured(self) -> dict[str, str]:
		"""Placement id -> its key in the photo register."""
		keys = {f"lamp.{n}": placements(d)[0]["id"] for n, d in self.lamps.items() if n != 43 and placements(d)}
		keys |= {f"lamp.43.{arrow}": f"{self.lamps[43]['id']}.{arrow}" for arrow in curator.ARROWS}
		keys |= {f"switch.{n}.{end}": f"{self.switches[n]['id']}.{end}-contact" for n in (36, 37) for end in ("rear", "front")}
		keys["device.8"] = placements(self.solenoids[8])[0]["id"]
		keys |= {key: f"gi.general-illumination.{key.removeprefix('gi.')}" for key in curator.GI_SOCKETS}
		return {pid: key for key, pid in keys.items()}

	def register_points(self) -> dict[str, tuple[float, float]]:
		corners = {f"board.{end}-{side}": (float(side == "right"), float(end == "front")) for end in ("rear", "front") for side in ("left", "right")}
		self.assertEqual({name: list(point) for name, point in corners.items()}, load(PHOTO_SEED)["frame_points"])
		return {name: (item["x"], item["y"]) for name, item in load(SPATIAL_SEED)["objects"].items()} | corners

	def test_measured_placements_are_the_photo_register(self) -> None:
		seed = load(PHOTO_SEED)
		result = photo_register.evaluate(seed, self.register_points())
		points = {item["id"]: item for d in self.inputs + self.outputs for item in placements(d)}
		measured = self.measured()
		self.assertEqual(set(result["positions"]), set(measured.values()) | {"flipper.left", "flipper.right"})
		for pid, key in measured.items():
			self.assertEqual((result["positions"][key]["x"], result["positions"][key]["y"]), (points[pid]["x"], points[pid]["y"]), pid)
			self.assertTrue(set(points[pid]["provenance"]["source_refs"]) >= {curator.PHOTO_SOURCES[page] for page in curator.BARE_PAGES}, pid)
		self.assertLess(max(max(item["check_offsets"]) for item in result["positions"].values()), 0.021)
		self.assertLess(max(page["leave_one_out_max"] for page in result["pages"].values()), 0.011)
		# Every position is read on the underside and checked on the top; no control is a measured part.
		self.assertEqual({"pinside-underside-20"}, {item["page"] for item in seed["positions"].values()})
		self.assertTrue(all(any(check.get("page") == "pinside-top-23" for check in item["checks"]) for item in seed["positions"].values()))
		controls = {control["object"] for page in seed["pages"].values() for control in page["controls"] if "object" in control}
		self.assertEqual({"sw3", "sw26", "sw29", "sw30", "sw31", "sw32", "sw33", "sw34", "Bumper1", "Bumper2", "Bumper3", *seed["frame_points"]}, controls)
		for page in curator.BARE_PAGES:
			self.assertEqual(set(seed["frame_points"]), {c["object"] for c in seed["pages"][page]["controls"] if c.get("object", "").startswith("board.")}, page)

	def test_measured_positions_lie_inside_their_controls(self) -> None:
		seed = load(PHOTO_SEED)
		for page in curator.BARE_PAGES:
			seed["pages"][page]["controls"] = [c for c in seed["pages"][page]["controls"] if not c.get("object", "").startswith("board.")]
		with self.assertRaisesRegex(ValueError, "beyond the controls"):
			photo_register.evaluate(seed, self.register_points())
		# A check is held to the same rule: the reads outside a stripped photograph's controls only show what a hole holds.
		seed = load(PHOTO_SEED)
		seen = {key: item for key, item in seed["positions"].items() if "seen_on" in item}
		self.assertIn("gi.above-left-target", seen)
		for key, item in seen.items():
			other = load(PHOTO_SEED)
			other["positions"][key]["checks"].append(item["seen_on"][0])
			with self.assertRaisesRegex(ValueError, "beyond the controls"):
				photo_register.evaluate(other, self.register_points())
		square = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
		self.assertEqual(0.0, photo_register.outside_hull((0.5, 0.99), square))
		self.assertAlmostEqual(0.1, photo_register.outside_hull((0.5, 1.1), square))

	def test_general_illumination_sockets(self) -> None:
		gi = self.groups["gi"][1]
		self.assertEqual({"group": "physical.output.gi", "device": 1}, gi["binding"])
		self.assertEqual((25, 25), (gi["physical"]["quantity"], len(placements(gi))))
		self.assertEqual(("A2J1-8, A2J1-5", "A2J1-2, A2J1-1", 5.9, "ac"), tuple(gi["wiring"][key] for key in ("power_connection", "return_connection", "nominal_voltage_v", "voltage_type")))
		points = {item["id"].removeprefix("gi.general-illumination."): (item["x"], item["y"]) for item in placements(gi)}
		for name, number in {"left-bumper": 40, "right-bumper": 39, "bottom-bumper": 38}.items():
			(switch,) = placements(self.switches[number])
			self.assertEqual((switch["x"], switch["y"]), points[name], name)
		# Each measured socket is seen on the stripped playfield, and the table's bulbs check all but five of them.
		seed, spatial = load(PHOTO_SEED), load(SPATIAL_SEED)
		checks = {key: seed["positions"][key]["checks"] for key in curator.GI_SOCKETS}
		self.assertEqual(22, len(checks))
		for key, items in checks.items():
			self.assertTrue(any(c.get("page", "").startswith("pinside-fitted-") for c in [*items, *seed["positions"][key].get("seen_on", [])]), key)
		without_bulb = {key for key, items in checks.items() if not any("object" in c for c in items)}
		self.assertEqual({"gi.rear-left-outer", "gi.rear-left-inner", "gi.rear-right-inner", "gi.rear-right-outer", "gi.eight-ball-target"}, without_bulb)
		# The rear four are checked by the lit bulbs of an assembled machine, the large hole's own socket among them.
		register = photo_register.evaluate(seed, self.register_points())
		lit = {key: offset for key, items in checks.items() for c, offset in zip(items, register["positions"][key]["check_offsets"], strict=True) if c.get("page") == "ipdb-lit-9"}
		self.assertEqual(without_bulb - {"gi.eight-ball-target"}, set(lit))
		self.assertLess(max(lit.values()), 0.003)
		self.assertGreaterEqual(register["pages"]["ipdb-lit-9"]["controls"], 40)
		used = {c["object"] for items in checks.values() for c in items if "object" in c}
		bumpers = {"GI_Bumper_1", "GI_Bumper_2", "GI_Bumper_3"}
		self.assertEqual({"GI_13", "GI_14", "GI_15", "GI_16"} | bumpers, set(spatial["gi_lights"]) - used)
		for light, bumper in zip(sorted(bumpers), ("Bumper1", "Bumper2", "Bumper3")):
			self.assertLess(math.dist(*((spatial["objects"][n]["x"], spatial["objects"][n]["y"]) for n in (light, bumper))), 0.003)
		# The empty hole beside the spinner arrow carries no emitter.
		self.assertGreater(min(math.dist(curator.OPEN_HOLE, point) for point in points.values()), 0.04)

	def test_back_box_and_coin_door_illumination(self) -> None:
		strings = {number: device for number, device in self.groups["gi"].items() if number != 1}
		rows = {
			number: (device["physical"]["quantity"], *(device["wiring"][key] for key in ("power_connection", "power_wire", "return_connection", "return_wire")), device["roles"][0], device["spatial"]["reason"])
			for number, device in strings.items()
		}
		self.assertEqual({
			2: (17, "A2J3-11", "10", "A2J3-2", "50", "cabinet.backglass", "cabinet_or_service"),
			3: (12, "A2J3-10", "70", "A2J3-1", "40", "cabinet.backglass", "cabinet_or_service"),
			4: (3, "A2J2-1", "38", "A2J2-5", "41", "cabinet.coin-door", "cabinet_or_service"),
		}, rows)
		self.assertIn("A3J3-1", strings[3]["physical"]["notes"])

	def test_resistor_corrections_are_complete(self) -> None:
		base = ROOT / "evidence" / "excerpts" / MACHINE_ID
		pairs = re.findall(r"R(\d+) to R(\d+)", (base / "service-bulletin.md").read_text(encoding="utf-8"))
		old, new = ({int(pair[side]) for pair in pairs} for side in (0, 1))
		self.assertEqual((52, 52), (len(pairs), len(old)))
		self.assertEqual(old, new)
		self.assertEqual({12, 13, 14, 27, 28, 29, 30, 57}, set(range(1, 61)) - old)
		printed = re.findall(r"(?m)^\| U[1-4] \| \d+ \| R(\d+) \| Q(\d+)", (base / "schematic-lamp-driver.md").read_text(encoding="utf-8"))
		self.assertEqual(set(range(1, 61)), {int(resistor) for resistor, _ in printed})
		self.assertTrue(all(resistor == scr for resistor, scr in printed))

	def test_a_photograph_cannot_confirm_itself(self) -> None:
		own = load(PHOTO_SEED)["positions"]["lamp.7"]["checks"][0]
		for check in ({"page": "pinside-underside-20", "read": "hole-01"}, {"object": "Bumper1"}, {**own, "like": {"lamp.7": own["read"]}}, {**own, "like": {"lamp.8": own["read"]}}):
			seed = load(PHOTO_SEED)
			seed["positions"]["lamp.7"]["checks"] = [check]
			with self.assertRaisesRegex(ValueError, "cannot confirm"):
				photo_register.evaluate(seed, self.register_points())

	def test_a_copied_photograph_cannot_confirm_the_original(self) -> None:
		seed = load(PHOTO_SEED)
		position = seed["positions"]["lamp.7"]
		seed["pages"]["copy"] = copy.deepcopy(seed["pages"][position["page"]])
		seed["page_order"].append("copy")
		position["checks"] = [{"page": "copy", "read": position["read"]}]
		with self.assertRaisesRegex(ValueError, "cannot confirm"):
			photo_register.evaluate(seed, self.register_points())

	def test_a_check_cannot_inherit_the_measurement_through_other_pages(self) -> None:
		seed = load(PHOTO_SEED)
		position = seed["positions"]["lamp.7"]
		for name, source in (("second", position["page"]), ("third", "second")):
			page = copy.deepcopy(seed["pages"][position["page"]])
			page["image"]["sha256"] = hashlib.sha256(name.encode()).hexdigest()
			page["controls"] = [{"page": source, "read": read, "pixel": page["reads"][read]["pixel"]} for read in (position["read"], "hole-01", "hole-02", "hole-39", "hole-40", "hole-41", "hole-24")]
			seed["pages"][name] = page
			seed["page_order"].append(name)
		for name in ("second", "third"):
			position["checks"] = [{"page": name, "read": position["read"]}]
			with self.assertRaisesRegex(ValueError, "cannot confirm"):
				photo_register.evaluate(seed, self.register_points())

	def test_general_illumination_binding_is_declared(self) -> None:
		profile = load(ROOT / "controllers" / "pinmame" / "by17.json")
		groups = {group["id"]: group for group in profile["groups"]}
		self.assertEqual({}, groups["physical.output.gi"]["transports"])
		for device in self.inputs + self.outputs:
			rules = groups[device["binding"]["group"]]["address_rules"]
			number = device["binding"]["device"]
			self.assertTrue(any(number in rule["values"] if "values" in rule else rule["minimum"] <= number <= rule["maximum"] for rule in rules), device["id"])

	def test_a_moved_photo_read_is_refused(self) -> None:
		seed = load(PHOTO_SEED)
		position = seed["positions"]["lamp.7"]
		seed["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 120
		with self.assertRaises((SystemExit, ValueError)):
			photo_register.evaluate(seed, self.register_points())

	def test_bumper_notes_carry_the_back_box_wires(self) -> None:
		for address, structured, printed in ((9, "75", "65"), (10, "78", "70")):
			self.assertEqual(structured, self.solenoids[address]["wiring"]["drive_wire"])
			self.assertIn(f"the back box sheet prints wire {printed} on this pin", self.solenoids[address]["physical"]["notes"])

	def test_insert_views_confirm_the_lamps(self) -> None:
		seed = load(INSERT_SEED)
		self.assertEqual("pinmame-insert-checks", seed["format"])
		agreement = curator.insert_agreement(self.definition)
		drawing, photo = agreement["figure-v-inserts"], agreement["bare-playfield-photograph"]
		self.assertEqual((47, 46, ["lamp.credit-indicator.emitter"]), (drawing["checked"], drawing["agreeing"], list(drawing["disagreeing"])))
		self.assertEqual((46, 46, {}), (photo["checked"], photo["agreeing"], photo["disagreeing"]))
		self.assertLess(max(drawing["worst_agreeing_offset"], photo["worst_agreeing_offset"]), 0.03)

	def test_spatial_report_matches_the_definition(self) -> None:
		report = load(REPORT_JSON)
		self.assertEqual("pinmame-spatial-audit", report["format"])
		self.assertEqual(file_digest(DEFINITION_PATH), report["definition_sha256"])
		self.assertEqual([], report["unvalidated_placements"])
		self.assertEqual({"validated": 105}, report["placement_status_counts"])
		self.assertEqual((26, 26), (report["callout_check"]["checked"], report["callout_check"]["validated"]))
		for key, path in (("callout_seed_sha256", CALLOUT_SEED), ("spatial_seed_sha256", SPATIAL_SEED), ("insert_check_seed_sha256", INSERT_SEED), ("photo_register_seed_sha256", PHOTO_SEED)):
			self.assertEqual(file_digest(path), report["source_hashes"][key], key)
		self.assertIn(report["promotion_decision"], REPORT_MD.read_text(encoding="utf-8"))

	# ----------------------------------------------------------- determinism --
	def test_curator_reproduces_the_artifacts(self) -> None:
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_eight_ball.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)

	def test_curator_refuses_a_definition_the_validator_rejects(self) -> None:
		broken = curator.build_definition()
		broken["conflicts"][0]["status"] = "unresolved"
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			options = {"--definition": "definition.json", "--knowledge": "knowledge.md", "--report-json": "report.json", "--report-md": "report.md"}
			argv = ["curate_eight_ball.py", "--regenerate", *(part for option, name in options.items() for part in (option, str(base / name)))]
			errors = io.StringIO()
			with mock.patch.object(curator, "build_definition", return_value=broken), mock.patch.object(sys, "argv", argv), contextlib.redirect_stderr(errors):
				self.assertEqual(2, curator.main())
			self.assertIn("completeness validator", errors.getvalue())
			self.assertEqual([], list(base.iterdir()))

	def test_curator_detects_drift_in_an_isolated_copy(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			copies = {name: base / name for name in ("definition.json", "knowledge.md", "report.json", "report.md")}
			for name, source in zip(copies, (DEFINITION_PATH, KNOWLEDGE_PATH, REPORT_JSON, REPORT_MD)):
				copies[name].write_bytes(source.read_bytes())
			command = [
				sys.executable, "-B", str(ROOT / "tools" / "curate_eight_ball.py"), "--check",
				"--definition", str(copies["definition.json"]), "--knowledge", str(copies["knowledge.md"]),
				"--report-json", str(copies["report.json"]), "--report-md", str(copies["report.md"]),
			]
			untouched = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
			self.assertEqual(0, untouched.returncode, untouched.stderr)
			original = copies["definition.json"].read_bytes()
			self.assertIn(b'"Eight Ball"', original)
			copies["definition.json"].write_bytes(original.replace(b'"Eight Ball"', b'"Eight Balls"', 1))
			tampered = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
			self.assertNotEqual(0, tampered.returncode)
			self.assertIn("canonical content mismatch", tampered.stderr)

	def run_curator_in_process(self, *arguments: str) -> tuple[int, str, mock.MagicMock, mock.MagicMock, mock.MagicMock]:
		"""Run curator.main() with every filesystem write, unlink and mkdir replaced by a recording mock."""
		with (
			mock.patch.object(Path, "write_bytes", autospec=True) as write,
			mock.patch.object(Path, "unlink", autospec=True) as unlink,
			mock.patch.object(Path, "mkdir", autospec=True) as mkdir,
			mock.patch.object(sys, "argv", ["curate_eight_ball.py", *arguments]),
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
			author_path = author_dir / "bally" / "eight-ball-1977.json"
			author_path.parent.mkdir(parents=True)
			author_bytes = b'{"coverage": {"status": "author_ready"}}\n'
			author_path.write_bytes(author_bytes)
			outputs = ("knowledge.md", "report.json", "report.md")
			before = sorted(p.relative_to(base).as_posix() for p in base.rglob("*"))
			with (
				mock.patch.object(curator, "AUTHOR_READY_DIR", author_dir),
				mock.patch.object(curator, "AUTHOR_READY_PATH", author_path),
				mock.patch.object(curator, "PARTIAL_PATH", base / "partial" / "eight-ball-1977.json"),
				mock.patch.object(curator, "build_definition", return_value=partial),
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
				mock.patch.object(curator, "AUTHOR_READY_PATH", author_dir / "bally" / "eight-ball-1977.json"),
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
				mock.patch.object(curator, "AUTHOR_READY_PATH", author_dir / "bally" / "eight-ball-1977.json"),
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
				mock.patch.object(curator, "AUTHOR_READY_PATH", base / "author-ready" / "bally" / "eight-ball-1977.json"),
				mock.patch.object(curator, "PARTIAL_PATH", partial),
				mock.patch.object(Path, "unlink", autospec=True) as unlink,
				mock.patch.object(sys, "argv", [
					"curate_eight_ball.py", "--regenerate", "--definition", str(targets["definition.json"]), "--knowledge", str(targets["knowledge.md"]),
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
		cited = [e for s in self.definition["sources"] for e in s.get("excerpts", [])]
		for excerpt in cited:
			self.assertEqual(excerpt["sha256"], file_digest(ROOT / excerpt["path"]), excerpt["id"])
			self.assertTrue(excerpt["reviewed"], excerpt["id"])
			if "image" in excerpt:
				self.assertEqual(excerpt["image_sha256"], file_digest(ROOT / excerpt["image"]), excerpt["id"])
		on_disk = sorted(p.name for p in (ROOT / "evidence" / "excerpts" / MACHINE_ID).glob("*.md"))
		self.assertEqual(on_disk, sorted(Path(e["path"]).name for e in cited))

	def test_a_substituted_frame_is_refused(self) -> None:
		"""A display event at the pinned time and index whose segment words differ is refused, even if it reads the same digits."""
		pins = load(READINGS_SEED)["runs"]
		self.assertEqual({"solenoid-test-eightbll": 14, "solenoid-test-eightblb": 14, "switch-test-eightbll": 40, "switch-test-eightblb": 40}, {k: len(v) for k, v in pins.items()})
		pinned = pins["solenoid-test-eightbll"]["solenoid test 01"]
		event = {"event": "display", "index": pinned["index"], "time_s": pinned["time_s"], "segments": [0x80, 0, 0, 0, 0x3F, 0x06]}
		self.assertEqual("01", summary_tool.reading_of(event)["reading"])
		with self.assertRaises(SystemExit):
			summary_tool.verify_cited(pins, "solenoid-test-eightbll", "solenoid test 01", event)

	def test_an_indexed_read_of_an_option_byte_is_refused(self) -> None:
		"""LDX #$004E, LDAA 0,X, ANDA #$60 consults S14 and S15 without naming their byte."""
		def program(first: int) -> bytearray:
			memory = bytearray(0x8000)
			for vector in range(0x1FF8, 0x1FFE, 2):
				memory[vector:vector + 2] = b"\x18\x20"
			memory[0x1FFE:0x2000] = b"\x18\x00"
			memory[0x1800:0x1808] = bytes([0xCE, 0x00, first, 0xA6, 0x00, 0x84, 0x60, 0x39])
			memory[0x1820] = 0x3B
			return memory

		with self.assertRaises(SystemExit) as refused:
			option_tool.indexed_reads(program(0x4E), [(0x1000, 0x2000)])
		self.assertIn("could reach an option byte", str(refused.exception))
		self.assertEqual(1, option_tool.indexed_reads(program(0x51), [(0x1000, 0x2000)])["indexed_accesses"])
		# LDX 0,X at $4C reads $4D as well; LDAA 0,X there does not.
		self.assertEqual(1, option_tool.indexed_reads(program(0x4C), [(0x1000, 0x2000)])["indexed_accesses"])
		wide = program(0x4C)
		wide[0x1803] = 0xEE
		with self.assertRaises(SystemExit) as refused:
			option_tool.indexed_reads(wide, [(0x1000, 0x2000)])
		self.assertIn("could reach an option byte", str(refused.exception))

	def test_a_16_bit_read_that_runs_into_an_option_byte_is_refused(self) -> None:
		for code in ([0xDE, 0x4C], [0xFE, 0x00, 0x4C]):
			memory = bytearray(b"\x01" * 0x8000)
			memory[0x1A81:0x1A81 + len(option_tool.COPY_LOOP)] = option_tool.COPY_LOOP
			self.assertEqual([], option_tool.reads(memory, [(0x1000, 0x2000)]))
			memory[0x1800:0x1800 + len(code)] = bytes(code)
			with self.assertRaises(SystemExit) as refused:
				option_tool.reads(memory, [(0x1000, 0x2000)])
			self.assertIn("16-bit access", str(refused.exception))

	def test_an_opcode_the_path_follower_does_not_model_is_refused(self) -> None:
		memory = bytearray(b"\x01" * 0x8000)
		for vector in option_tool.VECTORS.values():
			memory[vector:vector + 2] = b"\x18\x00"
		memory[0x1800:0x1803] = b"\x9d\x10\x39"
		with self.assertRaisesRegex(SystemExit, r"opcode \$9D"):
			option_tool.indexed_reads(memory, [(0x1000, 0x2000)])

	def test_only_the_self_test_reads_the_option_bytes_through_the_index(self) -> None:
		for driver, record in load(OPTION_SEED)["roms"].items():
			reaching = [item["address"] for item in record["indexed"]["page_zero_reads"] if "when" in item]
			self.assertEqual(["$19B6"], reaching, driver)
			self.assertEqual([14, 15, 29], record["never_tested"], driver)
			# Pressing S33 in the first four self-tests calls an address without a ROM; nothing else leaves the program.
			self.assertEqual([("$1B88", "$2000")], [(item["address"], item["target"]) for item in record["indexed"]["calls_leaving_the_program"]], driver)

	def test_a_failed_promotion_keeps_the_partial_definition(self) -> None:
		for failing in (True, False):
			with tempfile.TemporaryDirectory() as temporary:
				base = Path(temporary)
				partial = base / "partial.json"
				partial.write_bytes(b"{}\n")
				author = base / "author-ready" / "bally" / "eight-ball-1977.json"
				written = []

				def write(path: Path, data: bytes) -> None:
					if failing and path == author:
						raise OSError("no space left")
					written.append(path)
					jsonio.write_bytes(path, data)

				with (
					mock.patch.object(curator, "AUTHOR_READY_DIR", base / "author-ready"),
					mock.patch.object(curator, "AUTHOR_READY_PATH", author),
					mock.patch.object(curator, "PARTIAL_PATH", partial),
					mock.patch.object(curator, "write_bytes", write),
					mock.patch.object(sys, "argv", [
						"curate_eight_ball.py", "--regenerate", "--knowledge", str(base / "knowledge.md"), "--report-json", str(base / "report.json"), "--report-md", str(base / "report.md"),
					]),
					contextlib.redirect_stdout(io.StringIO()),
				):
					if failing:
						self.assertRaises(OSError, curator.main)
					else:
						self.assertEqual(0, curator.main())
				self.assertEqual(failing, partial.exists())
				self.assertEqual(not failing, author.exists())
				# The definition goes last, after its note and reports.
				self.assertEqual(["knowledge.md", "report.json", "report.md", *([] if failing else [author.name])], [path.name for path in written])

	def test_the_runs_used_the_committed_scenarios(self) -> None:
		self.assertEqual(16, len(self.summary["runtime"]["raw_runs"]))
		for run in self.summary["runtime"]["raw_runs"]:
			self.assertEqual(run["scenario_sha256"], file_digest(ROOT / run["scenario_path"]), run["name"])
			self.assertEqual(run["action_count"], len(load(ROOT / run["scenario_path"])["actions"]), run["name"])

	def test_the_free_play_note_gives_the_measured_flash(self) -> None:
		(length,) = re.findall(r"\(52\) for (\d+) ms", self.observations["runs"]["stripes-eightblb"]["note"])
		(driver,) = [d for d in self.definition["drivers"] if d["id"] == "eightblb"]
		self.assertIn(f"one {length} ms flash of lamp 52", driver["variant_notes"])

	# ------------------------------------------------- retained evidence roots --
	def run_tool(self, *arguments: object) -> None:
		result = subprocess.run([sys.executable, "-B", *map(str, arguments)], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stdout + result.stderr)

	def root_or_skip(self, name: str) -> Path:
		root = env_root(name)
		if root is None:
			self.skipTest(f"{name} is not configured")
		return root

	def test_runtime_summary_is_reachable_when_configured(self) -> None:
		runs = self.root_or_skip("PINMAME_REVIEW_ARTIFACTS_ROOT") / "eight-ball-1977" / "runs"
		for run in self.summary["runtime"]["raw_runs"]:
			self.assertEqual(run["sha256"], file_digest(runs / run["retained_from"].split("/runs/")[1]), run["name"])
		self.run_tool(ROOT / "tools" / "eight_ball_runtime_summary.py", "--runs", runs, "--check")
		from build_external_evidence_manifest import check_manifest

		self.assertEqual(self.summary["source"]["sha256"], check_manifest(runs, "eight-ball"))

	def test_a_substituted_frame_in_a_retained_run_is_refused(self) -> None:
		runs = self.root_or_skip("PINMAME_REVIEW_ARTIFACTS_ROOT") / "eight-ball-1977" / "runs"
		name = "solenoid-test-eightblb"
		pinned = load(READINGS_SEED)["runs"][name]["solenoid test 01"]
		original_load = summary_tool.load_run

		def substituted(directory: Path, wanted: str) -> dict:
			loaded = original_load(directory, wanted)
			if wanted == name:
				loaded = copy.deepcopy(loaded)
				for item in loaded["events"]:
					if item["event"] == "display" and item["index"] == pinned["index"] and item["time_s"] == pinned["time_s"]:
						item["segments"] = [item["segments"][0] ^ 0x80, *item["segments"][1:]]
			return loaded

		with mock.patch.object(summary_tool, "load_run", substituted), self.assertRaises(SystemExit) as refused:
			summary_tool.build(runs)
		self.assertIn("solenoid test 01", str(refused.exception))

	def test_an_altered_raw_coil_pulse_is_refused(self) -> None:
		runs = self.root_or_skip("PINMAME_REVIEW_ARTIFACTS_ROOT") / "eight-ball-1977" / "runs"
		original_load = summary_tool.load_run

		def altered(directory: Path, wanted: str) -> dict:
			loaded = original_load(directory, wanted)
			if wanted == "gameplay-eightbll":
				loaded = copy.deepcopy(loaded)
				pulses = [e for e in loaded["events"] if e["event"] == "solenoid" and e["number"] == 9]
				self.assertTrue(pulses)
				for pulse in pulses:
					pulse["number"] = 10
			return loaded

		with mock.patch.object(summary_tool, "load_run", altered), self.assertRaises(SystemExit) as refused:
			summary_tool.build(runs)
		self.assertIn("solenoid transitions disagree", str(refused.exception))

	def test_an_altered_switch_closure_is_refused(self) -> None:
		"""Neither the raw switch events nor the step records may name another switch than the scenario closes."""
		runs = self.root_or_skip("PINMAME_REVIEW_ARTIFACTS_ROOT") / "eight-ball-1977" / "runs"
		original = summary_tool.load_run(runs, "gameplay-eightbll")
		summary_tool.verify_stimuli("gameplay-eightbll", original)
		(step,) = [s for s in original["steps"] if s["label"] == "public 40 left thumper bumper"]
		for altered, message in (("events", "raw switch events disagree"), ("steps", "is not the scenario's action")):
			run = copy.deepcopy(original)
			for item in run[altered]:
				if item.get("step") == step["step"] and (altered == "steps" or item["event"] == "switch"):
					item["number" if altered == "events" else "switch"] = 39
			with self.assertRaises(SystemExit) as refused:
				summary_tool.verify_stimuli("gameplay-eightbll", run)
			self.assertIn(message, str(refused.exception))
			original_load = summary_tool.load_run
			with mock.patch.object(summary_tool, "load_run", lambda directory, name: run if name == "gameplay-eightbll" else original_load(directory, name)), self.assertRaises(SystemExit):
				summary_tool.build(runs)

	def test_contradictory_starts_and_times_are_refused(self) -> None:
		runs = self.root_or_skip("PINMAME_REVIEW_ARTIFACTS_ROOT") / "eight-ball-1977" / "runs"
		run = summary_tool.load_run(runs, "gameplay-eightbll")
		other = copy.deepcopy(run)
		other["initial_switches"][0]["switch"] = 14
		next(e for e in other["events"] if e.get("initial"))["number"] = 14
		with self.assertRaisesRegex(SystemExit, "initial switches"):
			summary_tool.verify_stimuli("gameplay-eightbll", other)
		late = copy.deepcopy(run)
		coil = next(e for e in late["events"] if e["event"] == "solenoid" and e["number"] == 9 and e["state"] == 1)
		closure = [e for e in late["events"] if e["event"] == "switch" and e["number"] == 40 and e["state"] == 1 and e["time_s"] < coil["time_s"]][-1]
		closure["time_s"] = coil["time_s"] + 0.06
		with self.assertRaisesRegex(SystemExit, "order of their times"):
			summary_tool.verify_stimuli("gameplay-eightbll", late)
		held = copy.deepcopy(run)
		next(e for e in held["events"] if e.get("initial"))["time_s"] = 29.0
		held["events"].sort(key=lambda e: e["time_s"])
		with self.assertRaisesRegex(SystemExit, "before the machine had booted"):
			summary_tool.verify_stimuli("gameplay-eightbll", held)
		tied = copy.deepcopy(run)
		booted = tied["snapshots"][0]["time_s"]
		next(e for e in tied["events"] if e["event"] == "switch" and not e.get("initial"))["time_s"] = booted
		tied["events"].sort(key=lambda e: e["time_s"])
		with self.assertRaisesRegex(SystemExit, "before the machine had booted"):
			summary_tool.verify_stimuli("gameplay-eightbll", tied)

	def test_a_solenoid_test_output_that_stays_on_is_refused(self) -> None:
		runs = self.root_or_skip("PINMAME_REVIEW_ARTIFACTS_ROOT") / "eight-ball-1977" / "runs"
		run = summary_tool.load_run(runs, "solenoid-test-eightbll")
		pairs = [(number, event["number"]) for number, (event, _) in enumerate(summary_tool.solenoid_test_events(run), 1)]
		self.assertGreaterEqual(summary_tool.verify_repeating_cycle(run, pairs), 2)
		first = next(event for event, _ in summary_tool.solenoid_test_events(run) if event["number"] == 7)
		position = run["events"].index(first)
		run["events"].remove(next(e for e in run["events"][position:] if e["event"] == "solenoid" and e["number"] == 7 and e["state"] == 0))
		with self.assertRaisesRegex(SystemExit, "does not drop"):
			summary_tool.verify_repeating_cycle(run, pairs)
		run = summary_tool.load_run(runs, "solenoid-test-eightbll")
		run["events"].remove([e for e in run["events"] if e["event"] == "solenoid" and e["number"] == 19 and e["state"] == 0 and e["time_s"] < first["time_s"]][-1])
		with self.assertRaisesRegex(SystemExit, "still raised"):
			summary_tool.verify_repeating_cycle(run, pairs)
		run = summary_tool.load_run(runs, "solenoid-test-eightbll")
		[s for s in run["snapshots"] if s["time_s"] < first["time_s"]][-1]["active_solenoids"].append(9)
		with self.assertRaisesRegex(SystemExit, "the snapshot"):
			summary_tool.verify_repeating_cycle(run, pairs)

	def test_a_lamp_left_lit_when_play_begins_is_refused(self) -> None:
		runs = self.root_or_skip("PINMAME_REVIEW_ARTIFACTS_ROOT") / "eight-ball-1977" / "runs"
		first, second = (summary_tool.load_run(runs, f"gameplay-{driver}") for driver in ("eightbll", "eightblb"))
		summary_tool.verify_same_play("gameplay", first, second)
		second["events"].insert(1, {"event": "lamp", "number": 63, "state": 1, "time_s": second["events"][0]["time_s"]})
		second["events"] = [e for e in second["events"] if not (e["event"] == "lamp" and e["number"] == 63 and e["state"] == 0)]
		with self.assertRaisesRegex(SystemExit, "different lamp states"):
			summary_tool.verify_same_play("gameplay", first, second)

	def test_the_flash_is_measured_on_the_raw_edges(self) -> None:
		runs = self.root_or_skip("PINMAME_REVIEW_ARTIFACTS_ROOT") / "eight-ball-1977" / "runs"
		run, label = summary_tool.load_run(runs, "stripes-eightbll"), "public 8 player 1 ball drains"
		self.assertEqual(32, summary_tool.brief_flash_ms(run, label, 52))
		begin, end = next((b, e) for step, b, e in summary_tool.step_windows(run) if step["label"] == label)
		(out,) = [e for e in run["events"][begin:end] if e["event"] == "lamp" and e["number"] == 52 and e["state"] == 0]
		out["time_s"] += 0.168
		self.assertEqual(200, summary_tool.brief_flash_ms(run, label, 52))

	def test_table_geometry_and_library_are_reachable_when_configured(self) -> None:
		base = self.root_or_skip("PINMAME_VPX_SOURCES_ROOT") / "bally" / "eight-ball-1977"
		vpx = base / "source" / "Eight Ball  new plastics (Bally 1977).vpx"
		self.assertEqual(curator.SEED["table_sha256"], file_digest(vpx))
		self.run_tool(ROOT / "tools" / "eight_ball_spatial_seed.py", "--extracted", base / "extracted-vpxtool", "--vpx", vpx, "--check")
		from build_external_evidence_manifest import check_manifest

		self.assertEqual(curator.SEED["extraction_manifest_sha256"], check_manifest(base / "extracted-vpxtool", "eightbll"))
		self.assertEqual(self.sources["vpinmame-library.bally-vbs"]["sha256"], file_digest(base / "library" / "Bally.vbs"))
		self.assertEqual(curator.CORE_VBS_SHA, file_digest(base / "library" / "core.vbs"))
		self.assertIn(curator.CORE_VBS_SHA, self.sources["vpinmame-library.bally-vbs"]["locator"])

	def test_seeds_are_the_retained_reads_when_configured(self) -> None:
		artifacts = self.root_or_skip("PINMAME_REVIEW_ARTIFACTS_ROOT")
		self.assertGreater(drawing_callouts.verify_retained(load(CALLOUT_SEED), ROOT, None, artifacts), 10)
		from build_external_evidence_manifest import check_manifest

		for name, record in load(INSERT_SEED)["retained_artifacts"].items():
			self.assertEqual(record["manifest_sha256"], check_manifest(artifacts / record["directory"], "eight-ball"), name)
		base = artifacts / "eight-ball-1977"
		self.run_tool(base / "callout-check" / "build-seed.py", ROOT, base, "--check")
		retained = load(PHOTO_SEED)["retained_artifacts"]
		self.assertEqual(retained["manifest_sha256"], check_manifest(artifacts / retained["directory"], "eight-ball"))
		manuals = env_root("PINMAME_MANUALS_ROOT")
		if manuals is not None:
			self.run_tool(base / "photo-register" / "build-seed.py", ROOT, base, manuals, "--check")

	def test_manuals_and_images_are_reachable_when_configured(self) -> None:
		root = self.root_or_skip("PINMAME_MANUALS_ROOT")
		for source, size in MANUAL_BYTES.items():
			path = root / self.sources[source]["uri"].removeprefix("external:pinmame-manuals/")
			self.assertEqual((size, self.sources[source]["sha256"]), (path.stat().st_size, file_digest(path)), source)
		page = root / "by-machine" / MACHINE_ID / "ipdb-760" / self.sources["ipdb.760"]["original_filename"]
		self.assertEqual(self.sources["ipdb.760"]["sha256"], file_digest(page))
		pages = list(load(CALLOUT_SEED)["pages"].values()) + list(load(INSERT_SEED)["views"].values()) + list(load(PHOTO_SEED)["pages"].values())
		for page in pages:
			self.assertEqual(page["image"]["sha256"], file_digest(root / page["image"]["path"]), page["image"]["path"])
		photos = [source for key, source in self.sources.items() if key.startswith("photo.")]
		self.assertEqual(10, len(photos))
		for source in photos:
			(path,) = re.findall(r"external:pinmame-manuals/(\S+)\.$", source["locator"])
			self.assertEqual(source["sha256"], file_digest(root / path), source["id"])

	def test_retained_script_matches_its_excerpt_when_configured(self) -> None:
		path = self.root_or_skip("PINMAME_VPX_SCRIPTS_ROOT") / "Eight Ball (Bally 1977) v600.vbs"
		self.assertEqual(self.sources["vpx-script.eight-ball.jpsalas-v600"]["sha256"], file_digest(path))
		lines = path.read_bytes().decode("utf-8", errors="replace").splitlines()
		excerpt = (ROOT / "evidence" / "excerpts" / MACHINE_ID / "vpx-script.md").read_text(encoding="utf-8")
		quoted = re.findall(r"(?m)^(\d+): (.*)$", excerpt)
		self.assertGreater(len(quoted), 100)
		for number, text in quoted:
			self.assertEqual(lines[int(number) - 1].strip(), text.strip(), number)

	def test_option_switch_reads_match_the_roms_when_configured(self) -> None:
		root = self.root_or_skip("PINMAME_ROM_LIBRARY_ROOT")
		self.run_tool(ROOT / "tools" / "eight_ball_option_switches.py", "--roms", root, "--check")


if __name__ == "__main__":
	unittest.main()
