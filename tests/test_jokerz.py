"""Williams Jokerz! (1988): the shared System 11 checks and the facts that are particular to this game."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tests"), str(ROOT / "tools")]

import jokerz_data  # noqa: E402
from system11_record_checks import System11RecordChecks, load, table_rows  # noqa: E402


class JokerzTests(System11RecordChecks, unittest.TestCase):
	data = jokerz_data

	def place(self, device: dict, index: int = 0) -> tuple[float, float]:
		placement = device["spatial"]["placements"][index]
		return placement["x"], placement["y"]

	def note(self, run: str) -> str:
		return self.runtime["jokrz_l6"]["runtime"]["observations"]["runs"][run]["note"]

	def test_identity(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("Jokerz!", 1988, "567", 1308, "Gry3j-Mq1Oe"), tuple(machine[key] for key in ("name", "year", "model_number", "ipdb_id", "opdb_id")))
		self.assertEqual({"jokrz_g4", "jokrz_l3", "jokrz_l6"}, {item["id"] for item in self.definition["drivers"]})
		self.assertEqual("0x200", self.definition["controller"]["hardware_generation"])

	def test_switch_2_follows_the_relay_and_is_never_driven(self) -> None:
		self.assertEqual(["internal.ac-relay-feedback"], self.switches[2]["roles"])
		self.assertIn("never drives it", self.switches[2]["physical"]["notes"])
		self.assertIn("800:   if ((core_gameData->hw.gameSpecific1 & S11_MUXSW2)", self.excerpt("pinmame-contract"))

	def test_coin_switches_follow_the_list_the_wiring_and_the_rom(self) -> None:
		listed = {row[0]: row[2] for row in table_rows(self.excerpt("parts-lists"), "## Switches")}
		self.assertEqual(("R Coin Chute (USA)", "L Coin Chute (USA)"), (listed["4"], listed["6"]))
		self.assertEqual((["cabinet.coin.right"], ["cabinet.coin.left"]), (self.switches[4]["roles"], self.switches[6]["roles"]))
		self.assertEqual(("RIGHT COIN SW.", "LEFT COIN SW."), (self.data.ROM_SWITCH_NAMES[4], self.data.ROM_SWITCH_NAMES[6]))

	def test_lists_agree_with_the_data_module(self) -> None:
		text = self.excerpt("parts-lists")
		for item, part, name in table_rows(text, "## Solenoids/Flashers"):
			if item != "-":
				self.assertEqual(self.data.SOLENOID_LIST[item], (part, name))
		lamps = {int(row[0]): row[1] for row in table_rows(text, "## Lamps")}
		self.assertEqual(list(range(1, 65)), sorted(lamps))
		for address, name in self.data.LAMP_LIST.items():
			self.assertEqual(name, lamps[address])

	def test_ramp_switches_stand_against_their_callouts(self) -> None:
		up, down = self.place(self.switches[15]), self.place(self.switches[16])
		self.assertGreater(up[1], down[1])
		self.assertTrue({"switches 15", "switches 16"} <= set(self.report["measurements"]["drawing_callouts"]["excluded"]))

	def test_ramp_motor_runs_until_the_wanted_switch_closes(self) -> None:
		gameplay = self.note("gameplay-l6")
		self.assertRegex(gameplay, r"raise-ramp target \(52\) starts the ramp motor \(15\) \([^;]*: [^;]*15 at 77\.09")
		self.assertRegex(self.note("ramp-motor-l6"), r"15: 0\.27-0\.32 s, 1\.23-16\.62 s, 19\.52-20\.99 s")
		mechanism = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.center-ramp")
		self.assertEqual((["device.center-ramp-motor"], ["switch.matrix-52", "switch.matrix-15", "switch.matrix-16"]), (mechanism["actuators"], mechanism["sensors"]))

	def test_trough_switches_stop_the_ball_search(self) -> None:
		search = lambda run: {int(number) for number in re.findall(r"(\d+) at 1\.[6-9]", self.note(run))}
		self.assertEqual({1, 5, 7}, search("boot-baseline-l6") & {1, 5, 7, 16})
		self.assertEqual(set(), search("boot-trough-ramp-down-l6") & {1, 5, 7, 16})

	def test_wheel_home_is_shown_only_while_open(self) -> None:
		self.assertRegex(self.note("wheel-test-59-0-l6"), r"E\?\? H 2S6\)")
		self.assertRegex(self.note("wheel-test-59-1-l6"), r"E\?\? 2S6\)")
		self.assertEqual("opto", self.switches[59]["physical"]["switch_type"])

	def test_cards_run_from_ace_to_ten(self) -> None:
		for devices in (self.switches, self.lamps):
			columns = [self.place(devices[address])[0] for address in range(28, 33)]
			self.assertEqual(columns, sorted(columns))

	def test_jackpot_has_two_sockets_and_the_tubes_stand_in_order(self) -> None:
		self.assertEqual(2, len(self.lamps[49]["spatial"]["placements"]))
		tubes = [self.place(self.solenoids[address])[0] for address in range(25, 29)]
		self.assertEqual(tubes, sorted(tubes))

	def test_general_illumination_has_thirty_bulbs(self) -> None:
		relay = self.solenoids[10]
		self.assertEqual(("gi", 30, 30), (relay["kind"], relay["physical"]["quantity"], len(relay["spatial"]["placements"])))
		self.assertFalse(any(abs(p["x"] - 0.039) < 0.02 and abs(p["y"] - 0.543) < 0.02 for p in relay["spatial"]["placements"]))

	def test_parts_in_the_cabinet_and_backbox_have_no_position(self) -> None:
		for address in (1, 3, 4, 5, 6, 7, 8, 9, 57, 58, 59):
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"], address)
		for address in (8, 11, 13, 14, 29):
			self.assertEqual("cabinet_or_service", self.solenoids[address]["spatial"]["reason"], address)

	def test_old_aliases_survive(self) -> None:
		values = lambda device, space: [item["value"] for item in device["aliases"] if item["namespace"] == space]
		self.assertEqual(["7", "07", "007", "s_slam_tilt"], values(self.switches[7], "vpe-legacy.switch"))
		self.assertEqual(["48", "048", "c_flipper_lower_left"], values(self.solenoids[48], "vpe-legacy.coil"))
		self.assertEqual(["9", "09", "009"], values(self.lamps[9], "vpe-legacy.lamp"))

	def test_note_covers_the_mechanisms(self) -> None:
		text = (ROOT / self.data.KNOWLEDGE).read_text(encoding="utf-8")
		for heading in ("Centre drawbridge ramp", "Lock and Multi-Ball", "Draw Poker wheel", "Drop targets", "Illumination and flashers", "Coin switches"):
			self.assertIn(f"## {heading}", text)
		self.assertEqual("complete", self.definition["knowledge"]["status"])


if __name__ == "__main__":
	unittest.main()
