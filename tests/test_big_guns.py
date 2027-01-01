"""Williams Big Guns (1987): the shared System 11 checks and the facts that are particular to this game."""

from __future__ import annotations

import itertools
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tests"), str(ROOT / "tools")]

import big_guns_data  # noqa: E402
import system11_service_evidence as service  # noqa: E402
from system11_record_checks import System11RecordChecks, table_rows  # noqa: E402


class BigGunsTests(System11RecordChecks, unittest.TestCase):
	data = big_guns_data

	def place(self, device: dict, index: int = 0) -> tuple[float, float]:
		placement = device["spatial"]["placements"][index]
		return placement["x"], placement["y"]

	def note(self, run: str) -> str:
		return self.runtime["bguns_l8"]["runtime"]["observations"]["runs"][run]["note"]

	def mechanism(self, name: str) -> dict:
		return next(item for item in self.definition["mechanisms"] if item["id"] == f"mechanism.{name}")

	def test_identity(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("Big Guns", 1987, "557", 250, "G4d8k-MJ5Z8"), tuple(machine[key] for key in ("name", "year", "model_number", "ipdb_id", "opdb_id")))
		self.assertEqual({"bguns_l7", "bguns_l8", "bguns_la", "bguns_lac", "bguns_p1"}, {item["id"] for item in self.definition["drivers"]})
		self.assertEqual("0x100", self.definition["controller"]["hardware_generation"])

	def test_only_hidden_parts_are_open(self) -> None:
		self.assertNotIn("spatial", self.solenoids[25])
		self.assertEqual({"device.ball-popper-flashers": "Ball Popper Flashers"}, {item["id"]: item["label"] for item in self.report["unplaced"]})
		for address, sockets in ((9, 4), (10, 6)):
			relay = self.solenoids[address]
			self.assertEqual(("observed", sockets), (relay["spatial"]["status"], len(relay["spatial"]["placements"])))
			self.assertNotIn("quantity", relay["physical"])

	def test_lists_agree_with_the_data_module(self) -> None:
		text = self.excerpt("parts-lists")
		self.assertEqual(self.data.SOLENOID_LIST, {item: (part, name) for item, part, name in table_rows(text, "## Solenoids/Flashers") if item != "-"})
		lamps = {int(row[0]): row[1] for row in table_rows(text, "## Lamps")}
		self.assertEqual(list(range(1, 65)), sorted(lamps))
		for address, name in self.data.LAMP_LIST.items():
			self.assertEqual(name, lamps[address])

	def test_flash_bulbs_follow_the_tune_up_sheet(self) -> None:
		sheet = {row[0]: tuple(int(cell) if cell != "-" else 0 for cell in (row[2], row[1])) for row in table_rows(self.excerpt("revision-a-notice"), "## Tune-up sheet")}
		self.assertEqual({f"{address - 24}c" if address > 24 else str(address): split for address, split in self.data.FLASHLAMPS.items() if address != 15}, sheet)
		counted = service.for_game(self.data, "bguns_la").ROM_COIL_NAMES
		for address, (back, front) in self.data.FLASHLAMPS.items():
			if address != 15:
				name = counted[address - 24][1] if address > 24 else counted[address][0]
				self.assertEqual(back + front, sum(int(digit) for digit in re.findall(r"(?:^| )([12])(?=[A-Z])", name)), address)
			self.assertEqual(back + front, self.solenoids[address]["physical"]["quantity"])

	def test_revision_a_names_switches_and_lamps_like_the_root(self) -> None:
		named = service.for_game(self.data, "bguns_la")
		self.assertEqual((self.data.ROM_SWITCH_NAMES, self.data.ROM_LAMP_NAMES), (named.ROM_SWITCH_NAMES, named.ROM_LAMP_NAMES))

	def test_other_production_roms_answer_the_same_shots(self) -> None:
		"""The coils of the ball search (1, 3-7) are left out: L-7 and P-1 search at other times than L-8. A post pulse (14) that the
		host answers too late is repeated, so repeated numbers count once."""
		for run in ("gameplay", "popper-and-drops", "multi-ball"):
			answers = {}
			for game in ("bguns_l8", "bguns_l7", "bguns_p1"):
				note = self.runtime[game]["runtime"]["observations"]["runs"][f"{run}-{game[6:]}"]["note"]
				steps = re.findall(r"[0-9.]+-[0-9.]+ s: ([^;]*);", note)
				fired = [number for step in steps for number in map(int, re.findall(r"(?<![0-9.])([0-9]+) at ", step)) if number in (2, 13, 14, *range(17, 24))]
				answers[game] = [number for number, _ in itertools.groupby(fired)]
			self.assertGreater(len(answers["bguns_l8"]), 9)
			self.assertEqual(answers["bguns_l8"], answers["bguns_l7"], run)
			self.assertEqual(answers["bguns_l8"], answers["bguns_p1"], run)

	def test_gate_is_open_while_its_coil_is_off(self) -> None:
		note = self.note("gameplay-l8")
		self.assertIn(" 19: 47.21-64.76 s", note)
		self.assertRegex(note, r"right target 20 down \(67\.28-68\.28 s: none; GATE OPEN")
		self.assertEqual((["device.right-gate"], ["switch.matrix-61"]), (self.mechanism("right-gate")["actuators"], self.mechanism("right-gate")["sensors"]))
		self.assertIn("At rest (19 off) it stands across the outlane", self.mechanism("right-gate")["behavior"])

	def test_post_is_pulsed_until_it_reports_down(self) -> None:
		pulses = lambda run: re.search(r" 14: ([^;]*)", self.note(run).split("On-times by address:")[1])[1].split(",")
		self.assertEqual(1, len(pulses("boot-rest-l8")))
		self.assertEqual(4, len(pulses("boot-post-up-l8")))

	def test_bonus_ladder_runs_from_the_front_to_the_rear(self) -> None:
		rows = [self.place(self.lamps[address])[1] for address in range(41, 49)]
		self.assertEqual(rows, sorted(rows, reverse=True))

	def test_mirrored_parts_stand_on_their_sides(self) -> None:
		for devices, left, right in (
			(self.switches, 23, 24), (self.switches, 35, 36), (self.switches, 37, 38), (self.switches, 39, 40), (self.switches, 55, 56), (self.switches, 60, 61), (self.switches, 63, 64), (self.switches, 18, 21), (self.switches, 27, 32),
			(self.switches, 25, 34), (self.solenoids, 20, 13), (self.solenoids, 26, 27), (self.solenoids, 31, 32), (self.lamps, 63, 64), (self.lamps, 39, 40), (self.lamps, 37, 38),
		):
			self.assertLess(self.place(devices[left])[0], 0.5)
			self.assertGreater(self.place(devices[right])[0], 0.5)
		trough = [self.place(self.switches[address])[0] for address in (13, 12, 11)]
		self.assertEqual(trough, sorted(trough))

	def test_parts_in_the_cabinet_and_backbox_have_no_position(self) -> None:
		for address in (1, 3, 4, 5, 6, 7, 8, 9, *range(41, 46), 52, 53):
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"], address)
		for address in (8, 11, 16, 17, 28):
			self.assertEqual("cabinet_or_service", self.solenoids[address]["spatial"]["reason"], address)

	def test_upper_flippers_share_the_lower_ones_buttons(self) -> None:
		self.assertIn("The upper and the lower flipper of a side hang on one cabinet button", self.excerpt("solenoid-and-power-diagrams"))
		self.assertIn("two upper flippers hang on the same cabinet buttons", self.solenoids[33]["physical"]["notes"])

	def test_four_displays_of_seven_characters(self) -> None:
		self.assertEqual([(0, 1, 7), (1, 9, 7), (2, 21, 7), (3, 29, 7)], [(item["controller_index"], item["segment_start"], item["width"]) for item in self.definition["displays"]])
		self.assertIn("DISP_SEG_7(row,col,type) {4*(row),16*(col),(row)*20+(col)*8+1,7,type}", self.excerpt("pinmame-contract"))

	def test_fallen_bank_waits_for_the_shot_behind_it(self) -> None:
		note = self.note("popper-and-drops-l8")
		kept = re.findall(r"keeps the ball in play, [0-9]+ \([^;]*: ([^;]*);", note)
		self.assertEqual(10, len(kept))
		for outputs in kept:
			self.assertNotRegex(outputs, r"(?<![0-9.])20 at")
		self.assertRegex(note, r"Left Troll \(39\) with the targets standing \([^;]*20 at 55\.87")
		self.assertRegex(note, r"right bank reset \(13\) \([^;]*13 at 61\.26")

	def test_note_covers_the_mechanisms(self) -> None:
		text = (ROOT / self.data.KNOWLEDGE).read_text(encoding="utf-8")
		for heading in ("What is open", "Cannons, eject holes and Multi-Ball", "Force Field post", "Right outlane gate", "Left outlane kickback", "Drop targets, Trolls and Advance X", "King's Chamber", "Illumination and flashers"):
			self.assertIn(f"## {heading}", text)


if __name__ == "__main__":
	unittest.main()
