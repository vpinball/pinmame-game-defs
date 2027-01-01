"""Bally Pool Sharks (1990): the shared System 11 checks and the facts that are particular to this game."""

from __future__ import annotations

import math
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tests"), str(ROOT / "tools"), str(ROOT / "src")]

import pool_sharks_data  # noqa: E402
import system11_record as curator  # noqa: E402
import system11_spatial as spatial  # noqa: E402
from system11_record_checks import System11RecordChecks, table_rows  # noqa: E402

FOLDED = str.maketrans("OS", "05")


class PoolSharksTests(System11RecordChecks, unittest.TestCase):
	data = pool_sharks_data

	def place(self, device: dict, index: int = 0) -> tuple[float, float]:
		placement = device["spatial"]["placements"][index]
		return placement["x"], placement["y"]

	def note(self, run: str) -> str:
		return self.runtime["pool_l7"]["runtime"]["observations"]["runs"][run]["note"]

	def at(self, run: str, step: str, number: int) -> float:
		"""The time at which an output first rose in the named step."""
		window = re.search(re.escape(step) + r" \([^;]*: ([^;]*);", self.note(run))[1]
		return float(re.search(rf"(?<![0-9.]){number} at ([0-9.]+)", window)[1])

	def start(self, run: str, step: str) -> float:
		return float(re.search(re.escape(step) + r" \(([0-9.]+)-", self.note(run))[1])

	def test_identity(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("Pool Sharks", 1990, "2014", 1848, "GR68o-M0o2O"), tuple(machine[key] for key in ("name", "year", "model_number", "ipdb_id", "opdb_id")))
		self.assertEqual({"pool_l7", "pool_l6", "pool_l5", "pool_le2", "pool_p7", "pool_l7c"}, {item["id"] for item in self.definition["drivers"]})
		self.assertEqual("0x400", self.definition["controller"]["hardware_generation"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual(147, sum(len(item["spatial"].get("placements", [])) for item in self.definition["inputs"] + self.definition["outputs"]))

	def test_switch_2_follows_the_relay_and_is_never_driven(self) -> None:
		self.assertEqual(["internal.ac-relay-feedback"], self.switches[2]["roles"])
		self.assertIn("never drives it", self.switches[2]["physical"]["notes"])
		contract = self.excerpt("pinmame-contract")
		self.assertIn("800:   if ((core_gameData->hw.gameSpecific1 & S11_MUXSW2)", contract)
		self.assertRegex(contract, r"INITGAME\(pool\s*,GEN_S11C,disp16oneline,12,FLIP_SWNO\(58,57\),S11_LOWALPHA\|S11_DISPINV,S11_MUXSW2\|S11_SNDDELAY\)")

	def test_coin_switches(self) -> None:
		self.assertEqual((["cabinet.coin.right"], ["cabinet.coin.center"], ["cabinet.coin.left"]), tuple(self.switches[number]["roles"] for number in (4, 5, 6)))
		self.assertEqual(("RIGHT COIN SW.", "LEFT COIN SW."), (self.data.ROM_SWITCH_NAMES[4], self.data.ROM_SWITCH_NAMES[6]))
		self.assertEqual("optional", self.switches[5]["availability"])

	def test_lists_agree_with_the_data_module(self) -> None:
		text = self.excerpt("parts-lists")
		solenoids = {item: (part.replace("(blank)", ""), name) for item, part, name in table_rows(text, "## Solenoids") if item != "(blank)"}
		self.assertEqual(self.data.SOLENOID_LIST, solenoids)
		lamps = {int(row[0]): row for row in table_rows(text, "## Lamps")}
		self.assertEqual({number: self.data.LAMP_LIST.get(number, self.data.LAMP_MATRIX[number]) for number in range(1, 65)}, {number: row[2] for number, row in lamps.items()})
		self.assertEqual({*range(13, 20), 38, 39, 64}, {number for number, row in lamps.items() if row[1] == "#44"})

	def test_every_rom_set_gives_ball_15_to_lamp_62_and_ball_14_to_lamp_63(self) -> None:
		"""The manual prints the two the other way round; the ROM's own names, its play and the lamp board agree with each other."""
		self.assertEqual(("Ball 14", "Ball 15"), (self.data.LAMP_MATRIX[62], self.data.LAMP_MATRIX[63]))
		self.assertEqual(("Ball 15", "Ball 14"), (self.lamps[62]["label"], self.lamps[63]["label"]))
		self.assertEqual(5, len(self.runtime))
		for game, record in self.runtime.items():
			note = next(value["note"] for name, value in record["runtime"]["observations"]["runs"].items() if name.startswith("single-lamps")).translate(FOLDED)
			self.assertIn("62 = BALL 15 |".translate(FOLDED), note, game)
			self.assertIn("63 = BALL 14 |".translate(FOLDED), note, game)
		row = [self.place(self.lamps[number]) for number in (59, 60, 56, 62, 63)]
		self.assertEqual(sorted(row), row)
		self.assertLess(max(y for _, y in row) - min(y for _, y in row), 0.01)

	def test_rack_is_a_triangle_of_fifteen_balls(self) -> None:
		rows = ((49,), (50, 51), (52, 57, 53), (58, 54, 55, 61), (59, 60, 56, 62, 63))
		heights = []
		for row in rows:
			places = [self.place(self.lamps[number]) for number in row]
			self.assertEqual(sorted(places), places, row)
			heights.append(sum(y for _, y in places) / len(places))
		self.assertEqual(sorted(heights, reverse=True), heights)
		self.assertEqual(set(range(49, 64)), {number for row in rows for number in row})

	def test_drop_targets_are_optos_that_read_one_while_down(self) -> None:
		for address in range(17, 24):
			physical = self.switches[address]["physical"]
			self.assertEqual("opto", physical["switch_type"], address)
			self.assertIn("It reads 1 while the target is down", physical["notes"])
			self.assertFalse(self.switches[address]["normally_closed"])
		run = "gameplay-l7"
		self.assertAlmostEqual(1.0, self.at(run, "right bank reset fires", 4) - self.start(run, "right bank reset fires"), delta=0.1)
		self.assertAlmostEqual(1.0, self.at(run, "left bank reset fires", 3) - self.start(run, "left bank reset fires"), delta=0.1)
		self.assertIn("17 = 1", self.note("boot-targets-down-l7"))
		self.assertNotRegex(self.note("boot-targets-down-l7"), r"(?<![0-9.])[34] at ")

	def test_reset_coils_and_flashers_of_the_banks_cross_over(self) -> None:
		for coil, flasher, targets, neighbour in ((3, 28, (17, 18, 19), 27), (4, 27, (20, 21, 22, 23), 28)):
			x, y = self.place(self.solenoids[coil])
			own, other = self.place(self.solenoids[flasher]), self.place(self.solenoids[neighbour])
			self.assertLess(math.hypot(own[0] - x, own[1] - y), math.hypot(other[0] - x, other[1] - y), coil)
			middle = [sum(self.place(self.switches[number])[axis] for number in targets) / len(targets) for axis in (0, 1)]
			self.assertLess(math.hypot(middle[0] - x, middle[1] - y), 0.02, coil)

	def test_diverter_pulses_until_its_switch_changes(self) -> None:
		run = "gameplay-l7"
		self.assertRegex(self.note(run), r" 6: 6 pulses from ")
		ejected = [float(value) for value in re.findall(r"(?<![0-9.])6 at ([0-9.]+)", self.note(run))]
		self.assertAlmostEqual(1.75, ejected[1] - ejected[0], delta=0.05)
		closed = self.note(run).index("the cam closes the diverter switch (33)")
		opened = self.note(run).index("the cam opens the diverter switch (33)")
		between = self.note(run)[closed:opened]
		self.assertLess(between.index("close 42 (right return ramp)"), between.index("ball in the top eject hole (34)"))
		self.assertIn("TRICK SHOT | 3,OOO,OOO", between)
		self.assertNotRegex(self.note("boot-diverter-l7"), r"(?<![0-9.])6 at ")
		self.assertIn("If Diverter.IsDropped Then", self.excerpt("script-contract"))

	def test_first_shot_sinks_one_or_three_balls(self) -> None:
		self.assertRegex(self.note("gameplay-l7"), r"top eject hole kicker fires \([^;]*; YOU SANK 3 BALLS \| 3OO,OOO\)")
		self.assertIn("8 BALL *9 BALL*", self.note("nine-ball-l7"))

	def test_saucers_hold_the_ball_and_repeat_the_kick_at_power_up(self) -> None:
		run = "gameplay-l7"
		self.assertAlmostEqual(2.9, self.at(run, "top eject hole kicker fires", 5) - self.start(run, "ball in the top eject hole (34)"), delta=0.1)
		self.assertAlmostEqual(3.7, self.at(run, "shark eject hole kicker fires", 8) - self.start(run, "ball in the shark eject hole (31)"), delta=0.1)
		self.assertRegex(self.note("boot-shark-eject-l7"), r"(?<![0-9.])8 at [0-9.]+ \(6 times")
		self.assertRegex(self.note("boot-top-eject-l7"), r"(?<![0-9.])5 at [0-9.]+ \(4 times")

	def test_power_up_is_quiet_with_both_balls_home_and_searches_without(self) -> None:
		coils = r"(?<![0-9.])[1-8] at "
		self.assertNotRegex(self.note("boot-rest-l7"), coils)
		for run, order in (("boot-baseline-l7", [2, 6, 3, 4, 1, 5, 8]), ("boot-one-ball-l7", [6, 3, 4, 1, 5, 8])):
			times = {number: float(re.search(rf"(?<![0-9.]){number} at ([0-9.]+)", self.note(run))[1]) for number in order}
			self.assertEqual(order, sorted(times, key=times.get), run)

	def test_backglass_tiger_is_fitted_although_two_sheets_say_not_used(self) -> None:
		tiger = self.solenoids[16]
		self.assertEqual(("used", "flasher", 1), (tiger["availability"], tiger["kind"], tiger["physical"]["quantity"]))
		self.assertEqual(("Backglass Tiger", "Not Used"), (self.data.SOLENOID_TABLE["16"]["name"], self.data.SOLENOID_LIST["16"][1]))
		self.assertIn("The manual contradicts itself", tiger["physical"]["notes"])
		self.assertGreater(self.at("gameplay-l7", "top eject hole kicker fires", 16), 20)
		for step in ("close 25 (top chalk target)", "close 26 (middle chalk target)", "close 27 (bottom chalk target)"):
			self.assertGreater(self.at("gameplay-l7", step, 16), 40)

	def test_unassigned_sockets_of_the_insert_panel_are_disclosed(self) -> None:
		notes = self.solenoids[32]["physical"]["notes"]
		self.assertIn("seven flasher sockets", notes)
		self.assertIn("not assigned or counted here", notes)
		self.assertEqual({1}, {self.solenoids[number]["physical"]["quantity"] for number in range(25, 33)})

	def test_rear_flashers_have_two_bulbs_on_each_side(self) -> None:
		for address, side in ((9, -1), (15, 1)):
			placements = self.solenoids[address]["spatial"]["placements"]
			self.assertEqual((2, 2), (len(placements), self.solenoids[address]["physical"]["quantity"]))
			for item in placements:
				self.assertGreater(side * (item["x"] - self.place(self.solenoids[6])[0]), 0.1)
				self.assertLess(item["y"], 0.1)

	def test_general_illumination_has_twenty_six_bulbs(self) -> None:
		relay = self.solenoids[10]
		self.assertEqual(("gi", 26, 26), (relay["kind"], relay["physical"]["quantity"], len(relay["spatial"]["placements"])))
		for index, switch in ((23, 36), (24, 35), (25, 37)):
			self.assertEqual(self.place(self.switches[switch]), self.place(relay, index))

	def test_measured_slots_replace_the_table_where_they_differ(self) -> None:
		rows, _ = spatial.resolve(curator.read_seed(self.data, ROOT))
		moved = {name for name, row in rows.items() if (row.get("object_offset") or 0) > spatial.TABLE_AGREEMENT}
		self.assertEqual({"switch.matrix-39.sensor", "switch.matrix-40.sensor", "switch.matrix-44.sensor"}, moved)

	def test_displays_are_two_rows_of_sixteen(self) -> None:
		self.assertEqual([(0, 0, 16), (1, 20, 16)], [(item["controller_index"], item["segment_start"], item["width"]) for item in self.definition["displays"]])
		self.assertIn("{0,0,0,16,CORE_SEG16},{0,33,20,16,CORE_SEG16}", self.excerpt("pinmame-contract"))

	def test_parts_in_the_cabinet_and_backbox_have_no_position(self) -> None:
		for address in (1, 3, 4, 5, 6, 7, 8, 57, 58):
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"], address)
		for address in (7, 11, 16, 32):
			self.assertEqual("cabinet_or_service", self.solenoids[address]["spatial"]["reason"], address)
		for address in (38, 39):
			self.assertEqual("cabinet_or_service", self.lamps[address]["spatial"]["reason"], address)

	def test_note_covers_the_mechanisms(self) -> None:
		text = (ROOT / self.data.KNOWLEDGE).read_text(encoding="utf-8")
		for heading in ("Choosing the game and the break shot", "The rack and the sharks", "The bank ramp and its diverter", "Saucers", "Drop targets", "Lamps 62 and 63", "Power-up", "The backbox"):
			self.assertIn(f"## {heading}", text)
		self.assertIn("all 147 placements are validated", text)


if __name__ == "__main__":
	unittest.main()
