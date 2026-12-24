"""Identity, System 1 routing, wiring, placement and evidence guards for Count-Down."""
from __future__ import annotations

import copy
import hashlib
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import count_down_runtime_evidence as runtime
import curate_count_down as curator
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_machine


def addressed(items, group):
	return {item["binding"]["device"]: item for item in items if item["binding"]["group"] == group}


class CountDownTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.definition = load_json(ROOT / curator.DEFINITION_PATH)
		cls.switches = addressed(cls.definition["inputs"], curator.SWITCH)
		cls.dips = addressed(cls.definition["inputs"], curator.DIP)
		cls.solenoids = addressed(cls.definition["outputs"], curator.SOLENOID)
		cls.lamps = addressed(cls.definition["outputs"], curator.LAMP)
		cls.evidence = load_json(ROOT / curator.RUNTIME_PATH)
		cls.runs = cls.evidence["runtime"]["observations"]["runs"]

	def copy_inputs(self, target: Path) -> None:
		for path in (curator.OBJECTS_PATH, curator.PHOTOS_PATH, curator.RUNS_PATH, curator.KNOWLEDGE_SEED_PATH, curator.RUNTIME_PATH):
			(target / path).parent.mkdir(parents=True, exist_ok=True)
			shutil.copyfile(ROOT / path, target / path)
		shutil.copytree(ROOT / curator.EXCERPTS, target / curator.EXCERPTS)

	def test_identity_and_single_driver(self):
		machine = self.definition["machine"]
		self.assertEqual((curator.MACHINE_ID, "422", 1979, 573, "G56zB-MLv9k"), (machine["id"], machine["model_number"], machine["year"], machine["ipdb_id"], machine["opdb_id"]))
		self.assertEqual([("countdwn", "gts1", "identical")], [(driver["id"], driver["clone_of"], driver["physical_compatibility"]) for driver in self.definition["drivers"]])
		self.assertEqual(("pinmame.gts1", "0x100000000", True), tuple(self.definition["controller"][key] for key in ("platform", "hardware_generation", "inversion_applied_by_emulator")))
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(["author_ready"], [entry["coverage_status"] for entry in catalog["machines"] if entry["id"] == curator.MACHINE_ID])
		self.assertFalse((ROOT / curator.PARTIAL_PATH).exists())
		self.assertFalse((ROOT / "machines/stubs/pinmame/countdwn.json").exists())

	def test_every_controller_address_is_settled(self):
		self.assertEqual(set(range(-8, 0)) | {10 * line + strobe for line in range(8) for strobe in range(8)} | set(range(81, 89)), set(self.switches))
		self.assertEqual((set(range(1, 25)), set(range(1, 49)), set(range(1, 65))), (set(self.dips), set(self.solenoids), set(self.lamps)))
		used = lambda items: {address for address, item in items.items() if item["availability"] == "used"}
		self.assertEqual(runtime.ASSIGNED_CELLS | {0, 4, 56, 66, 76, 82, 84}, used(self.switches))
		self.assertEqual(set(range(1, 25)) - {15, 16, 24}, used(self.dips))
		self.assertEqual({*range(1, 9), 17, 45, 46, 47, 48}, used(self.solenoids))
		self.assertEqual(set(range(1, 38)) - {34}, used(self.lamps))
		self.assertEqual("virtual", self.lamps[37]["kind"])
		self.assertEqual(set(), {item["availability"] for item in self.definition["inputs"] + self.definition["outputs"]} - {"used", "unused"})

	def test_only_the_slam_circuit_and_the_end_of_stroke_contacts_are_normally_closed(self):
		self.assertEqual([76], [address for address, item in self.switches.items() if item.get("normally_closed")])
		self.assertEqual({1: False, 2: True, 3: True}, {number: item["normally_closed"] for number, item in addressed(self.definition["inputs"], curator.CONTACT).items()})
		self.assertEqual(2, self.switches[76]["physical"]["quantity"])

	def test_relays_and_reset_coils_on_lamp_drivers(self):
		self.assertEqual({1: "relay", 2: "relay", 17: "coil", 18: "coil"}, {address: item["kind"] for address, item in self.lamps.items() if item["kind"] not in ("lamp", "virtual")})
		mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
		resets = {"red": self.solenoids[8], "green": self.solenoids[7], "yellow": self.lamps[17], "blue": self.lamps[18]}
		for color, coil in resets.items():
			bank = mechanisms[f"mechanism.{color}-drop-targets"]
			self.assertEqual([coil["id"]], bank["actuators"])
			self.assertEqual([self.switches[address]["id"] for address in curator.BANKS[color]["switches"]], bank["sensors"])
		self.assertIn("2N5875", self.lamps[17]["wiring"]["driver_transistor"])
		self.assertEqual({3, 4, 5}, {address for address, item in self.solenoids.items() if item["kind"] == "control_signal"})

	def test_wiring_follows_the_chart(self):
		self.assertEqual({"board": "A1 CPU board", "drive_connection": "A1J7-7", "drive_wire": "Blk-Yel-Yel (044)", "return_connection": "A1J7-15", "return_wire": "Brn-Grn-Grn (155)"}, self.switches[53]["wiring"])
		# The coin door and the cabinet front hang on A1J6, the playfield on A1J7.
		self.assertEqual({0: ("A1J6-8", "A1J6-3"), 1: ("A1J6-4", "A1J6-3"), 2: ("A1J6-5", "A1J6-3"), 3: ("A1J6-6", "A1J6-3"), 4: ("A1J6-7 or A1J7-6", "A1J6-3 or A1J7-12")},
			{address: tuple(self.switches[address]["wiring"][key] for key in ("drive_connection", "return_connection")) for address in range(5)})
		for address, item in self.switches.items():
			if address >= 10 and "drive_wire" in item.get("wiring", {}):
				self.assertRegex(item["wiring"]["drive_connection"] + " " + item["wiring"]["return_connection"], r"^A1J7-\d+ A1J7-\d+$")
		for address, item in self.switches.items():
			if "drive_wire" in item.get("wiring", {}):
				expected = (("011", "022", "033", "044", "055")[address % 10], ("066", "100", "122", "133", "144", "155", "166", "366")[address // 10])
				self.assertEqual(expected, tuple(item["wiring"][key][-4:-1] for key in ("drive_wire", "return_wire")), address)
		self.assertEqual(("A3J3-2", "Blu-Blu-Blu (666)", "Q43 (MPS-A13)"), tuple(self.lamps[35]["wiring"][key] for key in ("control_connection", "control_wire", "driver_transistor")))
		self.assertEqual(("A3J4-2", "Orn-Brn-Brn (311)", "Q29 - Q45 (MPS-U45 - 2N3055)", "Orn-Red-Red (322)"), tuple(self.solenoids[8]["wiring"][key] for key in ("control_connection", "control_wire", "driver_transistor", "power_wire")))
		self.assertEqual({"A-16570", "A-5195", "A-18318", "A-17875"}, {item["physical"]["part_number"] for item in self.solenoids.values() if "part_number" in item["physical"]})

	def test_a_chart_that_differs_from_the_factory_drawings_is_rejected(self):
		with tempfile.TemporaryDirectory() as folder:
			target = Path(folder)
			self.copy_inputs(target)
			curator.check_chart_against_factory(target)
			curator.switch_wiring(target)
			for path, before, after, check in ((curator.FACTORY_EXCERPT, "| L22 | Q22 | MPS-A13 | J3-17 |", "| L22 | Q22 | MPS-A13 | J3-15 |", curator.check_chart_against_factory),
					(curator.FACTORY_EXCERPT, "| A3J4-2 | 311 |", "| A3J4-2 | 300 |", curator.check_chart_against_factory),
					(curator.CHART_EXCERPT, "| Q01 | J5-18 | L01 | Game Over Relay (Q) | 400 | Yel-Blk-Blk |", "| Q01 | J5-18 | L01 | Game Over Relay (Q) | 411 | Yel-Brn-Brn |", curator.check_chart_against_factory),
					(curator.CHART_EXCERPT, "| L01 | Game Over Relay | Controlled | Red-Pur-Pur (277) | [blank] | [blank] | Yel-Blk-Blk (400) | A3J5-18 | Q01 |", "| L01 | Game Over Relay | Controlled | Red-Pur-Pur (277) | [blank] | [blank] | Yel-Blk-Blk (400) | A3J5-18 | Q02 |", curator.output_wiring),
					(curator.FACTORY_EXCERPT, "| R4 | - | 16 |", "| R4 | - | 15 |", curator.switch_wiring),
					(curator.GUIDE_EXCERPT, "| strobe 3 | 6 | 7 |", "| strobe 3 | 5 | 7 |", curator.switch_wiring)):
				original = (target / path).read_bytes()
				self.assertEqual(1, original.count(before.encode()))
				(target / path).write_bytes(original.replace(before.encode(), after.encode()))
				with self.subTest(before), self.assertRaises(RuntimeError):
					check(target)
				(target / path).write_bytes(original)

	def test_red_targets_run_front_to_rear(self):
		"""The rearmost switch carries the only own wire with red in it."""
		rows = [self.switches[address]["spatial"]["placements"][0]["y"] for address in (20, 21, 23, 24)]
		self.assertEqual(sorted(rows, reverse=True), rows)
		own = {address: curator.switch_wiring(ROOT)[address]["own"] for address in (20, 21, 23, 24)}
		self.assertEqual([24], [address for address, wire in own.items() if "Red" in wire])
		leads = load_json(ROOT / curator.PHOTOS_PATH)["red_bank_leads"]
		for view in ("restoration", "sample"):
			self.assertEqual(2, sum(lead["switch_from_rear"] == 1 and "red" in lead["stripes"] for lead in leads[view]["leads"]))
			self.assertFalse(any(lead["switch_from_rear"] != 1 and "red" in lead["stripes"] for lead in leads[view]["leads"]))

	def test_tilt_relay_holds_until_the_outhole_opens(self):
		self.assertRegex(self.runs["tilt-and-slam"]["note"], r"Lamp 2 stays on through \d+ pulses of solenoid 1 and goes off 0\.\d+ s after switch 66 opens")
		event = lambda kind, number, state, time: {"event": kind, "number": number, "state": state, "time_s": time}
		events = [event("switch", 4, 1, 1), event("lamp", 2, 1, 1.1), event("switch", 66, 1, 2), event("solenoid", 1, 1, 2.5), event("switch", 66, 0, 3), event("lamp", 2, 0, 3.1), event("solenoid", 8, 1, 3.2)]
		runtime.tilt_release(events)
		with self.assertRaises(RuntimeError):
			runtime.tilt_release([event("lamp", 2, 0, 2.6) if item["event"] == "lamp" and not item["state"] else item for item in events])
		behavior = next(item["behavior"] for item in self.definition["mechanisms"] if item["id"] == "mechanism.game-and-tilt-relays")
		self.assertIn("lets T go when the outhole switch opens", behavior)
		self.assertIn("With S12 off the game ends at once", behavior)
		self.assertRegex(self.runs["option-game-s12-off"]["note"], r"Lamp 2 comes on 0\.\d+ s after the tilt and lamps 1 and 2 are both off 0\.\d+ s after it, before switch 66 closes")
		ended = [event("switch", 4, 1, 1), event("lamp", 2, 1, 1.1), event("lamp", 1, 0, 1.2), event("lamp", 2, 0, 1.2), event("switch", 66, 1, 2)]
		runtime.tilt_ends_game(ended)
		with self.assertRaises(RuntimeError):
			runtime.tilt_ends_game([*ended, event("solenoid", 1, 1, 2.5)])
		with self.assertRaisesRegex(RuntimeError, "does not come on"):
			runtime.tilt_ends_game([entry for entry in ended if (entry["number"], entry["state"]) != (2, 1)])

	def test_bank_award_needs_three_balls(self):
		def run(*scores):
			labels = ("start", "red target 4 completes bank", "red target 4 raised")
			return {"snapshots": [{"label": f"00{index} {label}", "displays": [{"index": 0, "segments": [next(key for key, glyph in runtime.GLYPHS.items() if glyph == digit) for digit in str(score)]}], "active_lamps": []}
				for index, (label, score) in enumerate(zip(labels, scores))]}
		self.assertIn("lower by 5000 for each of the 1 completed banks", runtime.check_five_ball_scores(run(0, 6000, 7000), run(0, 1500, 2000)))
		with self.assertRaisesRegex(RuntimeError, "points apart"):
			runtime.check_five_ball_scores(run(0, 7000, 7000), run(0, 7000, 7000))
		for name in ("gameplay", "lit-targets", "hole-multiplied", "order-green-yellow-red-blue"):
			self.assertIn("by nothing else", self.runs[f"{name}-s9-off"]["note"])
		self.assertIn("green 2000 points", self.runs["order-green-yellow-red-blue-s9-off"]["note"])
		banks = [mechanism for mechanism in self.definition["mechanisms"] if mechanism["kind"] == "drop_target_bank"]
		self.assertEqual(4, sum("With three balls a game (S9 on) it also scores 5,000" in mechanism["behavior"] for mechanism in banks))

	def test_slam_ends_the_game_after_four_knocks(self):
		event = lambda kind, number, state, time: {"event": kind, "number": number, "state": state, "time_s": time}
		knocks = [event("solenoid", 2, 1, time) for time in (1.1, 1.3, 1.5, 1.7)]
		self.assertIn("pulses 4 times and lamp 1 goes off 1.50 s later", runtime.slam([event("switch", 76, 1, 1), *knocks, event("lamp", 1, 0, 2.5)]))
		for broken in ([*knocks[1:], event("lamp", 1, 0, 2.5)], [*knocks, event("lamp", 1, 0, 2.85)]):
			with self.assertRaises(RuntimeError):
				runtime.slam([event("switch", 76, 1, 1), *broken])

	def test_prices_are_worded_from_the_credits(self):
		self.assertEqual("1 on the first coin and 2 on the second, in turn", runtime.describe_price((1, 2)))
		self.assertEqual("4 on every second coin", runtime.describe_price((0, 4)))
		self.assertEqual("1 on the third coin", runtime.describe_price((0, 0, 1)))

	def test_shoot_again_has_a_second_bulb_in_the_backbox(self):
		lamp = self.lamps[4]
		self.assertEqual((2, 1), (lamp["physical"]["quantity"], len(lamp["spatial"]["placements"])))
		self.assertIn(curator.BACKBOX, lamp["provenance"]["source_refs"])

	def test_placements_stay_inside_the_checked_photographs(self):
		measured = curator.Measurements()
		devices = copy.deepcopy(self.definition["inputs"] + self.definition["outputs"])
		curator.check_placements_enclosed(devices, measured)
		for identifier, axis, value in (("switch.tilt", "y", 0.99), ("lamp.extra-ball", "x", 0.001)):
			broken = copy.deepcopy(devices)
			next(item for item in broken if item["id"] == identifier)["spatial"]["placements"][0][axis] = value
			with self.subTest(identifier), self.assertRaisesRegex(RuntimeError, "outside the checked part"):
				curator.check_placements_enclosed(broken, measured)

	def test_high_score_award_needs_both_options(self):
		good = {"option-flags-default": 3, "option-flags-s21-off": 0, "option-flags-s22-off": 0}
		runtime.check_high_score_award(good)
		with self.assertRaises(RuntimeError):
			runtime.check_high_score_award(good | {"option-flags-s21-off": 3})
		self.assertEqual([1, 3, 4, 6], runtime.expected_credits(runtime.COINS_PER_SETTING[7]))
		self.assertEqual([0, 0, 1, 1], runtime.expected_credits(runtime.COINS_PER_SETTING[15]))

	def test_option_switches_keep_their_printed_numbers(self):
		self.assertEqual(["S4", "S3", "S2", "S1", "S8", "S7", "S6", "S5", *(f"S{number}" for number in range(9, 25))], [self.dips[address]["aliases"][-1]["value"] for address in range(1, 25)])

	def test_legacy_aliases_survive(self):
		legacy = load_json(ROOT / "games/count-down.json")
		for section, items, name in (("switches", self.switches, "switch"), ("lamps", self.lamps, "lamp"), ("coils", self.solenoids, "coil")):
			for entry in legacy[section]:
				values = {alias["value"] for alias in items[int(entry["id"])]["aliases"] if alias["namespace"] == f"vpe-legacy.{name}"}
				self.assertIn(str(int(entry["id"])), values)
				self.assertIn(f"{int(entry['id']):03}", values)

	def test_displays_follow_the_driver(self):
		self.assertEqual([(12, 6), (18, 6), (0, 6), (6, 6), (40, 2), (32, 2)], [(item["segment_start"], item["width"]) for item in self.definition["displays"]])

	def test_placements(self):
		self.assertEqual(10, len(self.switches[53]["spatial"]["placements"]))
		self.assertEqual(10, self.switches[53]["physical"]["quantity"])
		point = lambda item: tuple(item["spatial"]["placements"][0][axis] for axis in "xy")
		# Bottom lanes and multiplier inserts run left to right in the printed order.
		self.assertEqual(sorted(point(self.switches[address]) for address in (10, 11, 13, 14)), [point(self.switches[address]) for address in (10, 11, 13, 14)])
		self.assertEqual(sorted(point(self.lamps[address]) for address in (21, 22, 20, 19)), [point(self.lamps[address]) for address in (21, 22, 20, 19)])
		# Lamps 7 and 8 belong to the target banks, 35 and 36 to the lanes.
		for lamp, switch in ((35, 14), (36, 13), (5, 10), (6, 11)):
			self.assertLess(curator.photo_fit.distance(point(self.lamps[lamp]), point(self.switches[switch])), 0.07)
		self.assertGreater(curator.photo_fit.distance(point(self.lamps[7]), point(self.switches[14])), 0.2)

	def test_parts_under_the_board_are_placed_where_they_are_seen(self):
		report = load_json(ROOT / curator.REPORT_PATH)
		parts, devices = report["under_playfield_parts"], {item["id"]: item for item in self.definition["inputs"] + self.definition["outputs"]}
		for identifier, names in curator.FROM_BELOW.items():
			placements = devices[identifier]["spatial"]["placements"]
			self.assertEqual([parts[name] for name in names], [[placement["x"], placement["y"]] for placement in placements], identifier)
			self.assertEqual([[curator.BELOW]] * len(names), [placement["provenance"]["source_refs"] for placement in placements], identifier)
		# Each reset coil hangs beside its own bank.
		for color, bank in curator.BANKS.items():
			coil = parts[f"{color} bank reset coil"]
			distances = {other: min(curator.photo_fit.distance(coil, [self.switches[address]["spatial"]["placements"][0][axis] for axis in "xy"]) for address in row["switches"]) for other, row in curator.BANKS.items()}
			self.assertEqual(color, min(distances, key=distances.get))
			self.assertLess(distances[color], 0.16)
		# The flipper hubs stand off the board and show how far such a part is seen shifted.
		offsets = {name: row["hub_offset"] for name, row in report["flipper_pivots"].items()}
		self.assertEqual({"LeftFlipper1": (-1, -1), "LeftFlipper2": (-1, 1), "RightFlipper1": (1, -1), "RightFlipper2": (1, 1)}, {name: tuple(1 if value > 0 else -1 for value in offset) for name, offset in offsets.items()})

	def test_flippers_and_bumper_have_their_coils(self):
		coils = addressed(self.definition["outputs"], curator.DIRECT)
		self.assertEqual({1: ("device.pop-bumper", "A-1496"), 2: ("device.coin-lockout", "A-16890")}, {number: (item["id"], item["physical"]["part_number"]) for number, item in coils.items()})
		objects = load_json(ROOT / curator.OBJECTS_PATH)["objects"]
		pivots = {46: ("virtual.right-flippers-hold-synthetic", "A6J5-5", ["RightFlipper2", "RightFlipper1"]), 48: ("virtual.left-flippers-hold-synthetic", "A6J5-4", ["LeftFlipper2", "LeftFlipper1"])}
		for address, (identifier, connection, names) in pivots.items():
			item = self.solenoids[address]
			self.assertEqual((identifier, "coil", 2, connection), (item["id"], item["kind"], item["physical"]["quantity"], item["wiring"]["power_connection"]))
			placements = [[placement["x"], placement["y"]] for placement in item["spatial"]["placements"]]
			self.assertEqual([f"{identifier}.effect-1", f"{identifier}.effect-2"], [placement["id"] for placement in item["spatial"]["placements"]])
			for name, coil in zip(names, placements, strict=True):
				# Each coil hangs beside its own flipper, nearer to it than to the other three.
				self.assertEqual(name, min((other for _, _, row in pivots.values() for other in row), key=lambda other: curator.photo_fit.distance(coil, objects[other])))
				self.assertIn(f"x {objects[name][0]}, y {objects[name][1]}", item["physical"]["notes"])
			self.assertEqual("virtual", self.solenoids[address - 1]["kind"])
		mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
		self.assertEqual((["device.pop-bumper"], ["switch.pop-bumper-firing", "switch.pop-bumper"]), tuple(mechanisms["mechanism.pop-bumper"][key] for key in ("actuators", "sensors")))
		self.assertEqual((["virtual.left-flippers-hold-synthetic"], ["switch.left-flipper-button", "switch.left-flippers-end-of-stroke"]), tuple(mechanisms["mechanism.left-flippers"][key] for key in ("actuators", "sensors")))

	def test_lighting_without_an_address(self):
		circuits = addressed(self.definition["outputs"], curator.ILLUMINATION)
		self.assertEqual({1: "gi.playfield", 2: "gi.backbox", 3: "gi.coin-chutes"}, {number: item["id"] for number, item in circuits.items()})
		placements = circuits[1]["spatial"]["placements"]
		self.assertEqual((18, 18), (circuits[1]["physical"]["quantity"], len(placements)))
		self.assertEqual([f"gi.playfield.emitter-{number}" for number in range(1, 19)], [placement["id"] for placement in placements])
		# The last two are the lamps in the bumper and behind the hole.
		self.assertLess(curator.photo_fit.distance(*([placement[axis] for axis in "xy"] for placement in (placements[16], addressed(self.definition["outputs"], curator.DIRECT)[1]["spatial"]["placements"][0]))), 0.002)
		hole = self.switches[41]["spatial"]["placements"][0]
		self.assertLess(abs(placements[17]["x"] - hole["x"]), 0.01)
		self.assertLess(placements[17]["y"], hole["y"])
		self.assertEqual({1: "Red-Orn-Orn (233)", 2: "Red-Red-Red (222)", 3: "Red-Orn-Orn (233)"}, {number: item["wiring"]["power_wire"] for number, item in circuits.items()})
		self.assertEqual({1: 18, 2: 34, 3: 2}, {number: item["physical"]["quantity"] for number, item in circuits.items()})
		legends = addressed(self.definition["outputs"], curator.LEGEND)
		self.assertEqual({1: ("A6J3-15", "Red-Grn-Grn (255)"), 2: ("A6J3-1", "Orn-Blu-Blu (366)"), 3: ("A6J3-1", "Orn-Blu-Blu (366)"), 4: ("A6J3-10", "Slt-Red-Red (822)")},
			{number: (item["wiring"]["power_connection"], item["wiring"]["power_wire"]) for number, item in legends.items()})

	def test_chart_and_common_drawings_name_the_same_wires(self):
		"""The connector pins come from drawings of System 1 in general, so their wires have to be the chart's."""
		drawn = {row["Pin"]: row for heading in ("Light box and cabinet",) for row in curator.chart_table(ROOT, heading, curator.FACTORY_EXCERPT)}
		for item in self.definition["outputs"]:
			wiring = item.get("wiring", {})
			if item["binding"]["group"] in (curator.LEGEND, curator.DIRECT, curator.ILLUMINATION) and wiring.get("power_connection", "").startswith(("A6J1", "A6J3")):
				row = next(row for pins, row in drawn.items() if wiring["power_connection"] in pins.split(", "))
				self.assertEqual(row["Wire"].split(", ")[0], wiring["power_wire"][-4:-1], item["id"])
		self.assertEqual(("433", "422"), (drawn["A6J3-3"]["Wire"], drawn["A6J3-2"]["Wire"]))
		self.assertEqual(("433", "422"), tuple(self.lamps[address]["wiring"]["control_wire"][-4:-1] for address in (4, 3)))
		self.assertEqual({"322"}, {coil["wiring"]["power_wire"][-4:-1] for coil in (self.solenoids[7], self.solenoids[8], self.lamps[17], self.lamps[18], addressed(self.definition["outputs"], curator.DIRECT)[1])})

	def test_banks_are_reset_only_with_power(self):
		self.assertTrue(any("come on 413 times in the 91 runs, every time with lamp 1 on and lamp 2 off" in note["text"] for note in self.evidence["recreation_notes"]))
		event = lambda kind, number, state: {"event": kind, "number": number, "state": state}
		good = [event("lamp", 1, 1), event("solenoid", 7, 1), event("solenoid", 7, 0), event("lamp", 17, 1), event("lamp", 17, 0), event("lamp", 1, 0)]
		self.assertEqual(2, runtime.reset_pulses("good", good))
		for name, broken in (("no game", good[1:]), ("tilt", [event("lamp", 2, 1), *good]), ("power lost early", [*good[:4], event("lamp", 1, 0), good[4]])):
			with self.subTest(name), self.assertRaisesRegex(RuntimeError, "without power"):
				runtime.reset_pulses(name, broken)

	def test_every_placement_is_checked_against_or_measured_in_a_photograph(self):
		report = load_json(ROOT / curator.REPORT_PATH)
		checked, read = report["photo_check"]["placements"], report["photograph_placements"]
		placements = {placement["id"] for item in self.definition["inputs"] + self.definition["outputs"] if item["spatial"]["status"] == "validated" for placement in item["spatial"]["placements"]}
		self.assertEqual((placements, set()), (set(checked) | set(read), set(checked) & set(read)))
		self.assertEqual(len(placements), report["placement_count"])
		# Only the bumper's lamp has no distance of its own; it is named as a projection.
		self.assertEqual(["gi.playfield.emitter-17"], [identifier for identifier, row in checked.items() if set(row) == {"table_object"}])
		self.assertLessEqual({"gi.playfield.emitter-17", "device.pop-bumper.effect"}, set(report["table_projections"]))

	def test_tilt_places_only_its_playfield_contact(self):
		tilt = self.switches[4]
		self.assertEqual((2, "validated"), (tilt["physical"]["quantity"], tilt["spatial"]["status"]))
		self.assertEqual([(0.366, 0.837)], [(placement["x"], placement["y"]) for placement in tilt["spatial"]["placements"]])

	def test_outhole_switch_lies_at_the_resting_ball(self):
		outhole = load_json(ROOT / curator.REPORT_PATH)["outhole"]
		self.assertTrue(curator.photo_fit.inside(outhole["table_ball_position"], [outhole["corners"][name] for name in curator.OUTHOLE_CORNERS]))
		self.assertLessEqual(outhole["distance_to_switch"], curator.LIMITS["below"])

	def test_edges_of_the_board_meet_in_its_corners(self):
		self.assertEqual((2.0, 3.0), curator.crossing(((2, 0), (2, 1)), ((0, 3), (5, 3))))
		x, y = curator.crossing(((0, 0), (4, 4)), ((0, 4), (4, 0)))
		self.assertEqual((2.0, 2.0), (x, y))

	def test_output_34_has_nothing_left_to_light(self):
		inserts = {int(name[2:]) for name in load_json(ROOT / curator.PHOTOS_PATH)["above"]["insert_centres"]} | {11, 12}
		self.assertEqual(30, len(inserts))
		self.assertEqual({address for address, item in self.lamps.items() if item["kind"] == "lamp" and item["spatial"]["status"] == "validated"}, inserts)
		self.assertEqual(("lamp", "unused"), (self.lamps[34]["kind"], self.lamps[34]["availability"]))

	def test_profile_accounts_for_the_plugin_padding(self):
		"""The addresses here plus the sixteen padding positions of the profile are all 96 positions of the pinned converter."""
		def converter(column, row):
			if column < 1:
				return row - 8
			if (column == 9 and row == 7) or (column == 10 and row < 5):
				return 1000 + column * 8 + row
			return column * 8 + row - 7 if column >= 10 else row * 10 + column - 1
		padding = {8, 18, 28, 38, 48, 58, 68, 78, 79, 80, 1079, *range(1080, 1085)}
		self.assertEqual({converter(column, row) for column in range(12) for row in range(8)}, set(self.switches) | padding)
		notes = load_json(ROOT / "controllers/pinmame/gts1.json")["groups"][0]["notes"]
		self.assertIn("8, 18, 28, 38, 48, 58, 68, 78, 79, 80, 1079 and 1080..1084", notes)

	def test_a_moved_object_or_reading_is_rejected(self):
		def moved(seed, *path):
			for key in path[:-1]:
				seed = seed[key]
			seed[path[-1]] = [seed[path[-1]][0] + 90, *seed[path[-1]][1:]]

		def swapped(seed):
			points = seed["objects"]
			points["sw30"], points["sw34"] = points["sw34"], points["sw30"]

		def shifted(name):
			def change(seed):
				seed["objects"][name][0] += 0.05
			return change

		changes = {
			"moved insert": (curator.OBJECTS_PATH, shifted("li15")), "swapped targets": (curator.OBJECTS_PATH, swapped), "moved lamp hole": (curator.OBJECTS_PATH, shifted("gi13")), "moved rubber": (curator.OBJECTS_PATH, shifted("sw53c")),
			"moved bumper lamp": (curator.OBJECTS_PATH, shifted("gi17")), "moved ball": (curator.OBJECTS_PATH, shifted("Drain")),
			"print corner": (curator.PHOTOS_PATH, lambda seed: moved(seed, "above", "artwork_points", "print, left front")),
			"bare board": (curator.PHOTOS_PATH, lambda seed: moved(seed, "board", "scoring_contact_openings", "sw53g")),
			"board outline": (curator.PHOTOS_PATH, lambda seed: moved(seed, "below", "outline", "right notch")),
			"socket": (curator.PHOTOS_PATH, lambda seed: moved(seed, "below", "general_illumination_sockets", "gi4")),
			"contact from below": (curator.PHOTOS_PATH, lambda seed: moved(seed, "below", "scoring_contacts", "sw53i")),
			"flipper hub": (curator.PHOTOS_PATH, lambda seed: moved(seed, "below", "flipper_hubs", "LeftFlipper2")),
			"part off the board": (curator.PHOTOS_PATH, lambda seed: seed["below"]["parts"].update({"yellow bank reset coil": [1190, 1654]})),
			"another photograph": (curator.PHOTOS_PATH, lambda seed: seed["board"].update(path="gottlieb.count-down.1979/photos/other.jpeg")),
			"another digest": (curator.PHOTOS_PATH, lambda seed: seed["below"].update(sha256="ab" * 32)),
			"another picture size": (curator.PHOTOS_PATH, lambda seed: seed["artwork"].update(pixels=[1984, 4096])),
			"missing socket": (curator.PHOTOS_PATH, lambda seed: seed["below"]["general_illumination_sockets"].pop("gi4")),
			"another picture": (curator.PHOTOS_PATH, lambda seed: seed["artwork"].update(sha256="ab" * 32)),
			"missing opening": (curator.PHOTOS_PATH, lambda seed: seed["board"]["scoring_contact_openings"].pop("sw53a")),
		}
		with tempfile.TemporaryDirectory() as folder:
			target = Path(folder)
			self.copy_inputs(target)
			curator.Measurements(target)
			for name, (path, change) in changes.items():
				original = (target / path).read_bytes()
				seed = load_json(target / path)
				change(seed)
				(target / path).write_bytes(canonical_bytes(seed))
				with self.subTest(name), self.assertRaises(RuntimeError):
					curator.Measurements(target)
				(target / path).write_bytes(original)

	def test_rom_runs_carry_the_documented_rules(self):
		observations = self.evidence["runtime"]["observations"]
		self.assertEqual(list(range(1, 13)), observations["ordered_solenoid_on_sequence"])
		self.assertIn("red 7000 points, 1X extra-ball lamp; green 14000 points, 2X extra-ball lamp special lamp; yellow 21000 points, 4X", self.runs["order-red-green-yellow-blue"]["note"])
		self.assertIn("displays 59500", self.runs["hole-multiplied"]["note"])
		self.assertIn("tilt: lamps 2 on; solenoids 17 off", self.runs["tilt-and-slam"]["note"])
		self.assertTrue(self.evidence["recreation_notes"][0]["text"].startswith("The game PROM 422.cpu"))
		self.assertIn("614a3bd9", self.evidence["recreation_notes"][0]["text"])

	def test_author_ready_and_fail_closed(self):
		self.assertEqual("author_ready", self.definition["coverage"]["status"])
		self.assertEqual([], self.definition["coverage"]["missing"])
		self.assertEqual([], validate_machine(self.definition, ROOT))
		for path in (("outputs", "spatial"), ("inputs", "normally_closed")):
			broken = copy.deepcopy(self.definition)
			entry = next(item for item in broken[path[0]] if item["availability"] == "used" and path[1] in item)
			del entry[path[1]]
			self.assertTrue(validate_machine(broken, ROOT))

	def test_artifacts_are_reproducible(self):
		first, second = curator.artifacts(), curator.artifacts()
		self.assertEqual(first, second)
		for path, payload in first.items():
			self.assertEqual(payload, (ROOT / path).read_bytes(), path)
			self.assertNotIn(b"\r", payload)
		self.assertEqual(first[curator.DEFINITION_PATH], first[curator.SEED_PATH])

	def test_check_rejects_drift_and_a_stale_partial(self):
		with tempfile.TemporaryDirectory() as folder, patch.object(curator, "check_external_evidence"):
			target = Path(folder)
			self.copy_inputs(target)
			for path, payload in curator.artifacts(target).items():
				(target / path).parent.mkdir(parents=True, exist_ok=True)
				(target / path).write_bytes(payload)
			curator.check(target)
			note = target / curator.KNOWLEDGE_PATH
			original = note.read_bytes()
			note.write_bytes(original + b"x")
			with self.assertRaisesRegex(RuntimeError, "drift"):
				curator.check(target)
			note.write_bytes(original)
			(target / curator.PARTIAL_PATH).parent.mkdir(parents=True, exist_ok=True)
			(target / curator.PARTIAL_PATH).write_bytes(b"{}")
			with self.assertRaisesRegex(RuntimeError, "stale partial"):
				curator.check(target)

	def test_regeneration_keeps_changed_records(self):
		with tempfile.TemporaryDirectory() as folder, patch.object(curator, "check_external_evidence"):
			target = Path(folder)
			self.copy_inputs(target)
			curator.regenerate(target)
			curator.regenerate(target)
			partial, definition = target / curator.PARTIAL_PATH, target / curator.DEFINITION_PATH
			partial.parent.mkdir(parents=True, exist_ok=True)
			partial.write_bytes(b"{}")
			with self.assertRaisesRegex(RuntimeError, "changed partial"):
				curator.regenerate(target)
			self.assertTrue(partial.exists())
			partial.unlink()
			definition.write_bytes(b"{}")
			with self.assertRaisesRegex(RuntimeError, "changed author-ready"):
				curator.regenerate(target)
			self.assertEqual(b"{}", definition.read_bytes())

	def test_wrong_external_root_fails_instead_of_skipping(self):
		with tempfile.TemporaryDirectory() as folder:
			for name in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT"):
				cleared = {key: "" for key in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")}
				with self.subTest(name), patch.dict(os.environ, cleared | {name: folder}), self.assertRaisesRegex(RuntimeError, "external evidence"):
					curator.check_external_evidence()

	def test_retained_evidence(self):
		if not any(os.environ.get(name) for name in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")):
			self.skipTest("no retained evidence root is set")
		curator.check_external_evidence()

	def test_scenarios_match_the_pinned_runs(self):
		pins = load_json(ROOT / curator.RUNS_PATH)["runs"]
		self.assertEqual(set(pins), set(self.runs))
		scenarios = {path.name for path in (ROOT / runtime.SCENARIOS).glob("countdwn-*.json")}
		self.assertEqual({f"countdwn-{pin['scenario']}.json" for pin in pins.values()}, scenarios)
		for raw in self.evidence["runtime"]["raw_runs"]:
			self.assertEqual(raw["scenario_sha256"], hashlib.sha256((ROOT / raw["scenario_path"]).read_bytes()).hexdigest())
			self.assertEqual(raw["sha256"], pins[raw["name"]]["sha256"])

	def test_retained_runs_rebuild_the_compact_evidence(self):
		root = os.environ.get("PINMAME_RUNTIME_EVIDENCE_ROOT")
		if not root:
			self.skipTest("PINMAME_RUNTIME_EVIDENCE_ROOT is not set")
		self.assertEqual((ROOT / curator.RUNTIME_PATH).read_bytes(), canonical_bytes(runtime.derive(Path(root) / curator.MACHINE_ID)))


if __name__ == "__main__":
	unittest.main()
