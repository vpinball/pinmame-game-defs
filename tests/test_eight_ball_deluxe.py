"""Fail-closed tests for the Bally Eight Ball Deluxe (1981) definition.

The printed solenoid numbers are the ROM's test order, three solenoid addresses mean two coils each
depending on a lamp output, and the coils 9-15 knock targets down instead of raising them. Each fact is
asserted on its own, against the retained runtime summary where the ROM decided it. Tests that need the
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

import by35_auxiliary_lamp_scan as aux_scan  # noqa: E402
import curate_eight_ball_deluxe as curator  # noqa: E402
import eight_ball_deluxe_runtime_summary as runtime  # noqa: E402
import playfield_register  # noqa: E402

MACHINE_ID = "bally.eight-ball-deluxe.1981"
SLUG = "eight-ball-deluxe-1981"
DEFINITION_PATH = ROOT / "machines" / "author-ready" / "bally" / f"{SLUG}.json"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / f"{SLUG}.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / f"{SLUG}.md"
SUMMARY_PATH = ROOT / "evidence" / "runtime" / "by35" / f"{SLUG}-harness.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.md"
PROFILE_PATH = ROOT / "controllers" / "pinmame" / "by35.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / MACHINE_ID

# Printed solenoid self-test number -> (public address, expander relay on).
TEST_TO_PUBLIC = {
	1: (4, False), 2: (5, False), 3: (6, False), 4: (3, False), 5: (2, False), 6: (1, False), 7: (7, False), 8: (9, False), 9: (10, False), 10: (11, False),
	11: (12, False), 12: (13, False), 13: (14, False), 14: (15, False), 15: (8, False), 16: (10, True), 17: (8, True), 18: (9, True), 19: (18, False), 20: (19, False),
}
SWITCH_TO_COIL = {38: 3, 39: 2, 40: 1, 36: 5, 37: 4}
CABINET_SWITCHES = {6, 9, 10, 11, 16}
BACKBOX_LAMPS = {11, 13, 14, 15, 27, 29, 30, 31, 45, 46, 61, 62}
UNUSED_LAMPS = {56, 72, 88, 104, 120}
# Device ids published before this definition was promoted. Solenoid 16 is not among them: it was a decoder
# output that pinned by35.c masks out, and the controller profile has no such address.
PUBLISHED = {
	*(f"solenoid.{n}" for n in range(1, 21) if n != 16), *(f"switch.matrix-{n}" for n in range(1, 41)), *(f"dip.option-switch-{n}" for n in range(1, 33)),
	*(f"switch.diagnostic-{n}" for n in (5, 6, 7)), "mechanism.drop-target-bank-1", "mechanism.drop-target-bank-2", "mechanism.drop-target-single", "mechanism.saucer", "mechanism.outhole",
}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def file_digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_rows(name: str) -> list[list[str]]:
	"""The cells of every table row of an excerpt."""
	text = (EXCERPTS / f"{name}.md").read_text(encoding="utf-8")
	return [[cell.strip() for cell in line.strip("|").split("|")] for line in text.splitlines() if line.startswith("| ") and not line.startswith("| ---")]


class EightBallDeluxeTests(unittest.TestCase):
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

	def root(self, name: str) -> Path:
		value = os.environ.get(name)
		if not value:
			self.skipTest(f"{name} is not configured")
		return Path(value)

	# ------------------------------------------------------------- identity --
	def test_identity_and_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(
			(MACHINE_ID, "Eight Ball Deluxe", "Bally", 1981, 762, "G5KXk-MLB9V"),
			(machine["id"], machine["name"], machine["manufacturer"], machine["year"], machine["ipdb_id"], machine["opdb_id"]),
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
		self.assertIn("| Date Of Manufacture | April, 1981 |", (EXCERPTS / "ipdb-machine-page.md").read_text(encoding="utf-8"))

	def test_drivers(self) -> None:
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"eballdlx", "eballd14", "eballdla", "eballdlb", "eballdlc", "eballdld"}, set(drivers))
		self.assertEqual({"identical"}, {d["physical_compatibility"] for d in drivers.values()})
		self.assertEqual({"eballdlx"}, {d["clone_of"] for name, d in drivers.items() if name != "eballdlx"})
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d["machine_id"] == MACHINE_ID})
		self.assertEqual(["eballdlx"], self.summary["driver_ids"])
		# No ROM of these two could be read, so what their lamp loop strobes stays open and is said to.
		self.assertEqual({"eballdlb", "eballdld"}, {name for name, d in drivers.items() if "auxiliary selectors 8-14" in d["variant_notes"]})
		self.assertEqual({"eballdlx", "eballd14", "eballdla", "eballdlc"}, set(load(curator.AUX_SCAN_PATH)["drivers"]))

	def test_published_ids_remain(self) -> None:
		ids = [d["id"] for key in ("inputs", "outputs", "mechanisms") for d in self.definition[key]]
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
			if page != "table-playfield":
				self.assertEqual(curator.PHOTO_SEED["pages"][page]["image"]["sha256"], self.sources[source]["sha256"], page)
		excerpts = [e for s in self.definition["sources"] for e in s.get("excerpts", [])]
		for excerpt in excerpts:
			self.assertEqual(excerpt["sha256"], file_digest(ROOT / excerpt["path"]), excerpt["id"])
			if "image" in excerpt:
				self.assertEqual(excerpt["image_sha256"], file_digest(ROOT / excerpt["image"]), excerpt["id"])
		self.assertEqual(sorted(p.name for p in EXCERPTS.iterdir()), sorted(Path(e[key]).name for e in excerpts for key in ("path", "image") if key in e))

	# ----------------------------------------------------------- solenoids --
	def test_printed_test_numbers_are_paired_by_the_rom(self) -> None:
		self.assertEqual(TEST_TO_PUBLIC, {test: (int(coil.rstrip("^")), coil.endswith("^")) for test, coil in runtime.SOLENOID_TEST.items()})
		for test, (public, _) in TEST_TO_PUBLIC.items():
			self.assertIn({"namespace": "manual.self-test", "value": f"{test:02d}"}, self.solenoids[public]["aliases"], test)
		printed = {int(row[0]): row[1] for row in table_rows("manual-self-test-tables") if row[0].isdigit() and row[1] not in {s[2] for s in curator.SWITCHES.values()}}
		self.assertEqual("LEFT SLINGSHOT", table_rows("manual-self-test-tables")[1][1])
		self.assertEqual(("7 DROP TARGET RESET", "4 DROP TARGET RESET", "OUTHOLE KICKER"), (printed[15], printed[16], printed[18]))

	def test_solenoid_addresses(self) -> None:
		self.assertEqual({*range(1, 16), *range(17, 21), 45, 46, 47, 48}, set(self.solenoids))
		self.assertEqual({17, 20}, {a for a, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertEqual({45, 47}, {a for a, d in self.solenoids.items() if d["kind"] == "virtual"})
		self.assertEqual({19}, {a for a, d in self.solenoids.items() if d["kind"] == "relay"})

	def test_coil_wiring_follows_the_driver_sheet(self) -> None:
		rows = {int(row[1]): row for row in table_rows("schematic-solenoid-driver") if len(row) == 5 and row[1].isdigit()}
		self.assertEqual({*range(1, 16), 17, 18, 19, 20}, set(rows))
		for address, (_, _, transistor, pin, _) in rows.items():
			if address in (17, 20):
				self.assertIn(transistor, self.solenoids[address]["physical"]["notes"])
				continue
			wiring = self.solenoids[address]["wiring"]
			self.assertEqual(transistor, wiring["driver_transistor"], address)
			if address != 19:
				self.assertEqual(pin, wiring["drive_connection"], address)

	def test_three_addresses_have_two_loads_chosen_by_lamp_52(self) -> None:
		relay = self.lamps[52]
		self.assertEqual(("relay", "used", "A5J3-11 to A15J1-2"), (relay["kind"], relay["availability"], relay["wiring"]["drive_connection"]))
		for address, words in {8: ("seven-target bank", "saucer"), 9: ("drop target 1, 9", "outhole"), 10: ("drop target 2, 10", "in-line")}.items():
			device = self.solenoids[address]
			self.assertEqual(3 if address == 8 else 2, len(device["spatial"]["placements"]), address)
			self.assertEqual(2, sum(a["namespace"] == "manual.self-test" for a in device["aliases"]), address)
			for word in (*words, "lamp 52"):
				self.assertIn(word, device["physical"]["notes"], address)
		self.assertEqual({(8, True), (9, True), (10, True)}, {pair for pair in TEST_TO_PUBLIC.values() if pair[1]})

	def test_coils_9_to_15_knock_targets_down(self) -> None:
		for address in range(9, 16):
			device = self.solenoids[address]
			self.assertIn("knocks this one drop target down", device["physical"]["notes"], address)
			self.assertIn(self.points(self.switches[address + 8])[0], self.points(device), address)
		labels = [item["label"] for item in self.runs["two-players"]["named_action_observations"]]
		for target in (17, 19):
			self.assertTrue(any(label.startswith(f"public {target} follows its knock-down coil") for label in labels), target)

	def test_the_bank_reset_has_a_coil_at_each_end(self) -> None:
		saucer, rear, front = self.points(self.solenoids[8])
		self.assertEqual(self.points(self.switches[34]), [saucer])
		self.assertLess(rear[1], self.points(self.switches[17])[0][1])
		self.assertGreater(front[1], self.points(self.switches[23])[0][1])
		for page, read, pixel in (("underside-a", "bank-reset-rear", [853, 1187]), ("underside-a", "bank-reset-front", [40, 40]), ("underside-b", "bank-reset-front", [300, 300])):
			seed = copy.deepcopy(curator.PHOTO_SEED)
			seed["pages"][page]["reads"][read]["pixel"] = pixel
			with self.subTest(read=read, pixel=pixel), self.assertRaises(ValueError):
				curator.bank_reset_points(seed)

	def test_the_single_drop_target_completes_8_ball(self) -> None:
		labels = {item["label"].split(":")[0]: item for item in self.runs["two-players"]["named_action_observations"]}
		on = lambda key: set(labels[key]["label"].split("lamps on ")[1].split(";")[0].split())
		self.assertFalse({"50", "68"} & on("ball in the saucer with the rack complete"))
		self.assertLessEqual({"50", "68", "84", "100", "116", "69", "85"}, on("single drop target 33 knocked down with the rack complete"))
		self.assertEqual([8], labels["public 30 DELUXE E, 8-ball made"]["transitioned_solenoid_addresses"])
		self.assertIn("completes 8-ball", self.switches[33]["physical"]["notes"])
		self.assertIn("(33) completes 8-ball", self.lamps[54]["physical"]["notes"])

	def test_flippers_are_fed_ahead_of_the_playfield_fuse(self) -> None:
		for address in (46, 48):
			self.assertIn("ahead of the 1 A", self.solenoids[address]["wiring"]["power_wire"])

	def test_a_run_with_another_input_is_refused(self) -> None:
		name = "flippers-and-tilt"
		scenario = load(ROOT / "tools" / "harness-scenarios" / "by35" / f"eballdlx-{name}.json")
		events = [{"event": "switch", "number": n, "state": s} for n, s in runtime.expected_inputs(scenario, [{"switch": 8, "state": 1}])]
		run = {"events": events, "initial_switches": [{"switch": 8, "state": 1}]}
		times = iter(range(1, 1000))
		for event in run["events"]:
			event["time_s"] = float(next(times))
		at = 1.5
		run["snapshots"] = [{"label": "booted", "time_s": at}]
		for action in scenario["actions"]:
			at += len(runtime.expected_inputs({"actions": [action]}, []))
			run["snapshots"].append({"label": action["label"], "time_s": at})
		runtime.check_inputs(name, run, scenario)
		late = copy.deepcopy(run)
		press = next(e for e in late["events"] if e["number"] == 82 and e["state"] == 1)
		press["time_s"] += 0.6
		with self.assertRaises(ValueError):
			runtime.check_inputs(name, late, scenario)
		for key, value in (("number", 88), ("state", 0)):
			changed = copy.deepcopy(run)
			next(e for e in changed["events"] if e["number"] == 82 and e["state"] == 1)[key] = value
			with self.subTest(key=key), self.assertRaises(ValueError):
				runtime.check_inputs(name, changed, scenario)

	def test_the_relay_must_hold_through_a_coil_and_a_serve_needs_it(self) -> None:
		event = lambda time, kind, number, state: {"time_s": time, "event": kind, "number": number, "state": state}
		run = {"events": [event(1, "switch", 8, 1), event(2, "solenoid", 9, 1), event(3, "solenoid", 9, 0), event(4, "lamp", 52, 1), event(5, "solenoid", 9, 1), event(6, "solenoid", 9, 0), event(7, "lamp", 52, 0), event(8, "switch", 8, 0)]}
		runtime.check_relay("game-end", run)
		for moved, time in ((7, 4.5), (6, 5.5), (3, 5.5)):  # the ball leaves early; the relay drops, or pulls in, during the coil
			changed = copy.deepcopy(run)
			changed["events"][moved]["time_s"] = time
			changed["events"].sort(key=lambda item: item["time_s"])
			with self.subTest(moved=moved), self.assertRaises(ValueError):
				runtime.check_relay("game-end", changed)

	def test_the_auxiliary_board_is_strobed_with_selectors_0_to_7(self) -> None:
		scan = load(curator.AUX_SCAN_PATH)
		self.assertEqual({"eballdlx", "eballd14", "eballdla", "eballdlc"}, set(scan["drivers"]))
		self.assertEqual({"modified rules rev. 24"}, set(scan["neighbours"]))
		for driver, item in (scan["drivers"] | scan["neighbours"]).items():
			self.assertEqual(("0x5114", list(range(8))), (item["loop_address"], item["selectors"]), driver)
		loop = bytes.fromhex("ce0210c6f0d788863d0f979186359791a60097880e085cc1f826ea")
		blocks = {0x1000: bytes(16), 0x5000: bytes(4) + loop}
		self.assertEqual(("0x5004", list(range(8)), []), tuple(aux_scan.scan(blocks)[key] for key in ("loop_address", "selectors", "other_stores_to_0091")))
		self.assertEqual(list(range(15)), aux_scan.scan({0x5000: loop.replace(b"\xc1\xf8", b"\xc1\xff")})["selectors"])
		for refused in ({0x5000: loop + loop}, {0x5000: bytes(64)}):
			with self.assertRaises(ValueError):
				aux_scan.scan(refused)
		for address in curator.MIRROR_LAMPS:
			self.assertIn(curator.S_AUX_SCAN, self.lamps[address]["provenance"]["source_refs"], address)

	def test_switches_fire_their_own_coils(self) -> None:
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["kind"] == "direct"}
		self.assertEqual({(f"switch.matrix-{s}", f"solenoid.{c}") for s, c in SWITCH_TO_COIL.items()}, relationships)
		steps = {item["label"].split(":")[0]: item["transitioned_solenoid_addresses"] for item in self.runs["gameplay-extra-ball"]["named_action_observations"]}
		for switch, coil in SWITCH_TO_COIL.items():
			(key,) = [key for key in steps if key.startswith(f"public {switch} ")]
			self.assertEqual([coil], steps[key], switch)

	def test_flippers(self) -> None:
		self.assertEqual({82, 84}, {a for a in range(81, 89) if self.switches[a]["availability"] == "used"})
		self.assertEqual((1, 2), (len(self.points(self.solenoids[46])), len(self.points(self.solenoids[48]))))
		self.assertEqual({(0.28, 0.831), (0.097, 0.539)}, set(self.points(self.solenoids[48])))
		steps = {item["label"].split(":")[0]: item["transitioned_solenoid_addresses"] for item in self.runs["flippers-and-tilt"]["named_action_observations"]}
		self.assertEqual(([45, 46], [47, 48]), (steps["right button held in play"], steps["left button held in play"]))

	# ------------------------------------------------------------ switches --
	def test_switch_inventory(self) -> None:
		self.assertEqual({-7, -6, -5, *range(1, 49), *range(81, 89)}, set(self.switches))
		self.assertEqual({*range(41, 49), 81, 83, 85, 86, 87, 88}, {a for a, d in self.switches.items() if d["availability"] == "unused"})
		self.assertEqual({False}, {d["normally_closed"] for d in self.switches.values() if d["availability"] == "used"})
		self.assertEqual({7: 3, 16: 2, 24: 2, 36: 2, 37: 2}, {a: d["physical"]["quantity"] for a, d in self.switches.items() if "quantity" in d["physical"]})
		self.assertEqual(CABINET_SWITCHES, {a for a, d in self.switches.items() if 0 < a < 41 and d["spatial"]["status"] == "not_applicable"})
		self.assertEqual({24: 2, 36: 2, 37: 2, 7: 1}, {a: len(self.points(self.switches[a])) for a in (24, 36, 37, 7)})

	def test_switches_follow_the_manual_and_the_matrix_sheet(self) -> None:
		rows = table_rows("manual-self-test-tables")
		start = next(i for i, row in enumerate(rows) if row[0] == "Switch Self Test #")
		self.assertEqual({number: item[2] for number, item in curator.SWITCHES.items()}, {int(row[0]): row[1] for row in rows[start + 1:]})
		matrix = {row[0]: row for row in table_rows("schematic-playfield") if re.fullmatch(r"I\d", row[0])}
		self.assertEqual(8, len(matrix))
		for number, device in self.switches.items():
			if not 0 < number < 41 or number in CABINET_SWITCHES:
				continue
			strobe, line = divmod(number - 1, 8)
			row = matrix[f"I{line}"]
			wiring = device["wiring"]
			self.assertEqual((row[1], row[2], f"A4J2-{strobe + 1}"), (wiring["return_wire"], wiring["return_connection"], wiring["control_connection"]), number)
			self.assertEqual("(C)" in row[3 + strobe], "MFD capacitor" in device["physical"]["notes"], number)
			self.assertNotEqual("(no name)", row[3 + strobe], number)

	def test_the_switch_test_shows_every_address(self) -> None:
		self.assertIn("Every address 1-40 was closed", self.runs["switch-test"]["note"])
		self.assertIn("that number, and no other two-digit number", self.runs["switch-test"]["note"])
		scenario = load(ROOT / "tools" / "harness-scenarios" / "by35" / "eballdlx-switch-test.json")
		self.assertLessEqual(set(range(1, 41)), {item.get("switch") for item in scenario["actions"]})

	# --------------------------------------------------------- option switches --
	def test_option_switches_follow_the_manual(self) -> None:
		self.assertEqual(set(range(1, 33)), set(self.dips))
		self.assertEqual({"validated"}, {d["provenance"]["status"] for d in self.dips.values()})
		self.assertEqual(32, len({d["label"] for d in self.dips.values()}))
		rows = {(row[1], row[2].split(" (")[0]) for row in table_rows("manual-game-adjustments") if len(row) == 4 and row[2].startswith("SW. ")}
		for number in (6, 7, 8, 15, 16, 21, 22, 23):
			self.assertLessEqual({("Liberal", f"SW. {number} ON"), ("Conservative", f"SW. {number} OFF")}, rows, number)
			self.assertRegex(self.dips[number]["physical"]["notes"], r"ON: .*OFF: ")
		text = (EXCERPTS / "manual-game-adjustments.md").read_text(encoding="utf-8")
		for row in ("| 5 | OFF | ON |", "| 4 | ON | OFF |", "| 3 | OFF | OFF |", "| 2 | ON | ON |"):
			self.assertIn(row, text)
		self.assertIn("S31 ON alone 5 balls", self.dips[31]["physical"]["notes"])
		self.assertIn("a misprint", self.dips[14]["physical"]["notes"])
		self.assertIn("| LEFT LANE FEATURE STEP UP LITE | 14 | ON | ON |", text)

	# ---------------------------------------------------------------- lamps --
	def test_lamp_addresses(self) -> None:
		main = {n for n in range(1, 64) if n % 16}
		auxiliary = {64 + 16 * d + a + 1 for d in range(4) for a in range(8)}
		self.assertEqual(main | auxiliary | set(curator.MIRROR_LAMPS), set(self.lamps))
		self.assertEqual(UNUSED_LAMPS | set(curator.MIRROR_LAMPS), {a for a, d in self.lamps.items() if d["availability"] == "unused"})
		self.assertEqual({a for a in range(1, 128) if a % 16}, set(self.lamps))
		self.assertEqual(BACKBOX_LAMPS, {a for a, d in self.lamps.items() if d["availability"] == "used" and d["spatial"]["status"] == "not_applicable"} - {52})
		used = [d for d in self.lamps.values() if d["availability"] == "used"]
		self.assertEqual(len(used), len({d["wiring"]["drive_connection"] for d in used}))

	def test_lamp_functions_match_the_driver_sheets(self) -> None:
		rows = {}
		for number, _, transistor, pin, function in (row for row in table_rows("schematic-lamp-driver") if row[0].isdigit()):
			for part in f"{pin} {function}".split("; "):
				branch, printed = part.split(" ", 1)
				if printed == "N/U" and int(number) != 56:
					self.assertEqual(branch, curator.NOT_USED_BRANCH[int(number)], number)
				else:
					rows[int(number)] = (transistor, f"A5{branch}", printed)
		self.assertEqual({n for n in range(1, 64) if n % 16}, set(rows))
		for number, _, transistor, pin, wire, function in (row for row in table_rows("schematic-aux-lamp-driver") if row[0].isdigit()):
			if transistor == "-":
				self.assertIn(int(number), UNUSED_LAMPS)
				continue
			rows[int(number)] = (transistor, f"A9{pin}", function)
			self.assertEqual(wire, self.lamps[int(number)]["wiring"]["drive_wire"], number)
		for number, (transistor, pin, function) in rows.items():
			if number in (52, 56):
				continue
			lamp = self.lamps[number]
			self.assertEqual((transistor, pin), (lamp["wiring"]["driver_transistor"], lamp["wiring"]["drive_connection"]), number)
			self.assertIn(f'printed "{function}" on the driver sheet', lamp["physical"]["notes"], number)

	def test_lamp_wires_match_the_playfield_and_back_box_sheets(self) -> None:
		wires = {row[1]: row[0] for row in table_rows("schematic-playfield") if len(row) == 3 and row[1].startswith(("A5J", "A9J"))}
		wires.update({row[0]: row[1] for row in table_rows("schematic-back-box-and-cabinet") if row[0].startswith("A5J2-") and row[2] != "-" and row[1] != "-"})
		for number, lamp in self.lamps.items():
			if lamp["availability"] == "used" and lamp["kind"] == "lamp":
				self.assertEqual(wires[lamp["wiring"]["drive_connection"]], lamp["wiring"]["drive_wire"], number)

	def test_every_target_has_its_own_light_and_rack_light(self) -> None:
		for solid, (name, target, rack) in curator.RACK.items():
			one, _ = name.split(", ")
			self.assertEqual((f"{one} Target", f"{one} Rack"), (self.lamps[target]["label"], self.lamps[rack]["label"]), solid)
			self.assertEqual(target, rack + 4, solid)
		racks = {d["label"]: a for a, d in self.lamps.items() if d["label"].endswith(" Rack")}
		targets = {d["label"]: a for a, d in self.lamps.items() if d["label"].endswith(" Target")}
		self.assertEqual({f"{n} Rack" for n in range(1, 16)}, set(racks))
		for ball in {*range(1, 16)} - {8}:
			self.assertEqual(racks[f"{ball} Rack"] + 4, targets[f"{ball} Target"], ball)

	def test_the_second_4x_print_is_the_5x_lamp(self) -> None:
		self.assertEqual("5X Bonus", self.lamps[60]["label"])
		self.assertIn('printed "4X BONUS"', self.lamps[60]["physical"]["notes"])
		(label,) = [i["label"] for i in self.runs["two-players"]["named_action_observations"] if i["label"].startswith("public 4 5X")]
		self.assertRegex(label, r"lamps on 60 98; lamps out 44$")

	def test_shoot_again_is_43_on_the_playfield(self) -> None:
		self.assertEqual("not_applicable", self.lamps[11]["spatial"]["status"])
		light = curator.OBJECTS["l11"]
		self.assertEqual([(light["x"], light["y"])], self.points(self.lamps[43]))
		labels = [i["label"] for i in self.runs["game-end"]["named_action_observations"]]
		attract = next(label for label in labels if label.startswith("end of the ball: coils 6"))
		on = attract.split("lamps on ")[1].split(";")[0].split()
		self.assertIn("43", on)
		self.assertNotIn("11", on)

	def test_strobes_have_a_bulb_on_each_side(self) -> None:
		for address in curator.STROBES:
			left, right = self.points(self.lamps[address])
			self.assertLess(left[0], 0.2, address)
			self.assertGreater(right[0], 0.6, address)
		for side in (0, 1):
			ys = [self.points(self.lamps[a])[side][1] for a in curator.STROBES]
			self.assertEqual(sorted(ys, reverse=True), ys)

	def test_general_illumination(self) -> None:
		self.assertEqual({1: 24, 2: 30, 4: 3}, {a: d["physical"]["quantity"] for a, d in self.strings.items()})
		sockets = {key for key in curator.PHOTO_SEED["positions"] if key.startswith("gi.")}
		self.assertEqual({key.replace("gi.", "gi.general-illumination.") for key in sockets}, {p["id"] for p in self.strings[1]["spatial"]["placements"]})
		self.assertEqual(sockets, {h["position"] for h in curator.PHOTO_SEED["open_holes"] if h.get("position", "").startswith("gi.")})
		self.assertIn('"GEN. ILLUM. (23)"', self.strings[1]["physical"]["notes"])
		groups = {g["id"]: g for g in load(PROFILE_PATH)["groups"]}
		self.assertEqual({}, groups["physical.output.gi"]["transports"])

	# --------------------------------------------------------------- spatial --
	def test_every_placement_is_validated_and_checked(self) -> None:
		placements = curator.placed(self.definition)
		self.assertEqual({"validated"}, {p["provenance"]["status"] for p in placements})
		self.assertEqual(len(placements), len({p["id"] for p in placements}))
		measured = {(p["x"], p["y"]) for p in curator.REGISTER["positions"].values()}
		checked = {*curator.TABLE_OFFSETS, *curator.PHOTO_SEED["table_checks"]["opening"]["objects"]}
		table = {(curator.OBJECTS[name]["x"], curator.OBJECTS[name]["y"]) for name in checked}
		self.assertEqual([], [p["id"] for p in placements if (p["x"], p["y"]) not in measured | table | set(curator.BANK_RESET_POINTS.values())])

	def test_a_moved_table_object_is_refused(self) -> None:
		for name, axis, message in (("l54", "x", "l54: the table object lies"), ("sw17", "y", "sw17: the target lies outside")):
			objects = copy.deepcopy(curator.OBJECTS)
			objects[name][axis] -= 0.2
			with self.subTest(name), self.assertRaisesRegex(ValueError, message):
				curator.check_table_points(objects=objects)
		with self.assertRaisesRegex(ValueError, "has no check"):
			curator.from_table("x", "sensor", "GI_12")

	def test_a_moved_read_is_refused(self) -> None:
		points = {name: (item["x"], item["y"]) for name, item in curator.OBJECTS.items()}
		seed = copy.deepcopy(curator.PHOTO_SEED)
		position = seed["positions"]["switch.36.rear"]
		seed["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 200
		with self.assertRaisesRegex(ValueError, "switch.36.rear"):
			playfield_register.evaluate(seed, points)

	def test_a_measurement_outside_its_controls_is_refused(self) -> None:
		self.assertEqual(["gi.rear-right-large", "gi.rear-right-mid", "gi.right-cream-3", "switch.7"], self.report["photo_register"]["extrapolated_checks"])
		seed = copy.deepcopy(curator.PHOTO_SEED)
		page = seed["pages"]["underside-a"]
		read = page["reads"][seed["positions"]["switch.7"]["read"]]["pixel"]
		page["controls"] = [c for c in page["controls"] if c["pixel"][0] < read[0] - 50]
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
			mock.patch.object(sys, "argv", arguments), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as stderr,
		):
			return curator.main(), stderr.getvalue()

	def test_curator_reproduces_the_artifacts_and_detects_drift(self) -> None:
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_eight_ball_deluxe.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)
		with tempfile.TemporaryDirectory() as temporary:
			base = Path(temporary)
			self.assertEqual((0, ""), self.run_curator(base, "--regenerate"))
			self.assertEqual(DEFINITION_PATH.read_bytes(), (base / "ready" / "d.json").read_bytes())
			self.assertEqual((0, ""), self.run_curator(base, "--check"))
			(base / "k.md").write_bytes(b"stale\n")
			code, errors = self.run_curator(base, "--check")
			self.assertEqual(1, code)
			self.assertIn("canonical content mismatch", errors)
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
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "eight_ball_deluxe_runtime_summary.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr)

	def test_retained_table_matches_its_pins(self) -> None:
		base = self.root("PINMAME_VPX_SOURCES_ROOT") / "bally" / SLUG
		extracted = base / "extracted-vpxtool"
		self.assertEqual(curator.TABLE_SHA, file_digest(base / "source" / "Eight Ball Deluxe (Bally 1980).vpx"))
		self.assertEqual(curator.SCRIPT_SHA, file_digest(extracted / "script.vbs"))
		self.assertEqual(curator.PHOTO_SEED["pages"]["table-playfield"]["image"]["sha256"], file_digest(extracted / "images" / "Playfield.png"))
		script = [line.rstrip().expandtabs(4) for line in (extracted / "script.vbs").read_text(encoding="utf-8", errors="replace").splitlines()]
		quoted = re.findall(r"```\n(.*?)\n```", (EXCERPTS / "vpx-script.md").read_text(encoding="utf-8"), re.S)
		starts = (1, 13, 31, 77, 497, 616)
		self.assertEqual(len(starts), len(quoted))
		for start, block in zip(starts, quoted):
			lines = block.split("\n")
			self.assertEqual(script[start - 1:start - 1 + len(lines)], lines, start)

	def test_spatial_seed_matches_the_retained_extraction(self) -> None:
		from build_external_evidence_manifest import build_manifest, canonical_bytes

		extracted = self.root("PINMAME_VPX_SOURCES_ROOT") / "bally" / SLUG / "extracted-vpxtool"
		manifest = build_manifest(extracted, "eballdlx")
		self.assertEqual((curator.EXTRACTION_FILE_COUNT, curator.EXTRACTION_BYTE_COUNT), (len(manifest["files"]), sum(item["size"] for item in manifest["files"])))
		self.assertEqual(curator.SEED["extraction_manifest_sha256"], hashlib.sha256(canonical_bytes(manifest) + b"\n").hexdigest())
		for name, item in curator.OBJECTS.items():
			value = next(iter(load(extracted / item["file"]).values()))
			self.assertEqual(name.lower(), value["name"].lower())
			if item["method"] in ("center", "position"):
				x, y = value[item["method"]]["x"], value[item["method"]]["y"]
			else:
				drawn = value["drag_points"]
				x, y = (sum(p[axis] for p in drawn) / len(drawn) for axis in ("x", "y"))
			self.assertEqual((item["raw_x"], item["raw_y"], item["x"], item["y"]), (round(x, 4), round(y, 4), round(x / 952, 6), round(y / 1974, 6)), name)

	def test_retained_documents_and_photographs_match_their_pins(self) -> None:
		folder = self.root("PINMAME_MANUALS_ROOT") / "by-machine" / MACHINE_ID
		self.assertEqual(curator.MANUAL_SHA, file_digest(folder / "ipdb-762" / curator.MANUAL_NAME))
		self.assertEqual(curator.IPDB_PAGE_SHA, file_digest(folder / "ipdb-762" / "ipdb762.html"))
		for page, (_, _, name, digest, _) in curator.PHOTO_RECORDS.items():
			self.assertEqual(digest, file_digest(folder / "pinside" / name), page)
		for post, (digest, _) in curator.EXPANDER_LAMP_PHOTOS.items():
			self.assertEqual(digest, file_digest(folder / "pinside" / f"expander-lamp-{post}.jpg"), post)

	def test_a_retained_run_with_a_late_input_or_a_short_flash_is_refused(self) -> None:
		folder = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / runtime.RUNS
		def refused(name: str, change) -> None:
			run = runtime.load(folder, name)
			runtime.observe(name, run)
			change(run["events"])
			run["events"].sort(key=lambda item: item["time_s"])
			with self.subTest(name=name), self.assertRaises(ValueError):
				runtime.observe(name, run)

		def press_after_the_coils(events: list[dict]) -> None:
			press = next(e for e in events if e["event"] == "switch" and e["number"] == 82 and e["state"])
			press["time_s"] = next(e["time_s"] for e in events if e["event"] == "solenoid" and e["number"] == 46 and e["time_s"] > press["time_s"]) + 0.01

		def closure_after_the_reading(events: list[dict]) -> None:
			closed, opened = (next(e for e in events if e["event"] == "switch" and e["number"] == 1 and e["state"] == state) for state in (1, 0))
			closed["time_s"] = opened["time_s"] - 0.01

		def flash_ends_early(events: list[dict]) -> None:
			hit = next(e["time_s"] for e in events if e["event"] == "switch" and e["number"] == 33 and e["time_s"] > 80)
			events[:] = [e for e in events if not (e["event"] == "lamp" and e["number"] == 54 and hit - 3 < e["time_s"])]

		def light_stays_dark(events: list[dict]) -> None:
			hit = next(e["time_s"] for e in events if e["event"] == "switch" and e["number"] == 33 and e["time_s"] > 80)
			for event in events:
				if event["event"] == "lamp" and event["number"] == 54 and hit - 3 < event["time_s"]:
					event["state"] = 0

		refused("flippers-and-tilt", press_after_the_coils)
		refused("switch-test", closure_after_the_reading)
		refused("two-players", flash_ends_early)
		refused("two-players", light_stays_dark)

	def test_retained_reads_match_their_manifest(self) -> None:
		folder = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "eight-ball-deluxe" / "callout-check"
		self.assertEqual(curator.PHOTO_SEED["retained_artifacts"]["manifest_sha256"], file_digest(folder / "manifest.json"))
		for entry in load(folder / "manifest.json")["files"]:
			self.assertEqual(entry["sha256"], file_digest(folder / entry["path"]), entry["path"])


if __name__ == "__main__":
	unittest.main()
