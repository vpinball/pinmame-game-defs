"""Williams Police Force (1989): the shared System 11 checks and the facts that are particular to this game."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tests"), str(ROOT / "tools")]

import police_force_data  # noqa: E402
import system11_service_evidence as service  # noqa: E402
from system11_record_checks import System11RecordChecks, load, table_rows  # noqa: E402


class PoliceForceTests(System11RecordChecks, unittest.TestCase):
	data = police_force_data

	def place(self, device: dict, index: int = 0) -> tuple[float, float]:
		placement = device["spatial"]["placements"][index]
		return placement["x"], placement["y"]

	def note(self, run: str) -> str:
		return self.runtime["polic_l4"]["runtime"]["observations"]["runs"][run]["note"]

	def at(self, run: str, step: str, number: int) -> float:
		"""The time at which an output first rose in the named step."""
		window = re.search(re.escape(step) + r" \([^;]*: ([^;]*);", self.note(run))[1]
		return float(re.search(rf"(?<![0-9.]){number} at ([0-9.]+)", window)[1])

	def test_identity(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("Police Force", 1989, "573", 1841, "G4d8d-MVKOR"), tuple(machine[key] for key in ("name", "year", "model_number", "ipdb_id", "opdb_id")))
		self.assertEqual({"polic_g4", "polic_l2", "polic_l3", "polic_l4", "polic_lx5", "polic_lx5pi"}, {item["id"] for item in self.definition["drivers"]})
		self.assertEqual("0x100", self.definition["controller"]["hardware_generation"])

	def test_switch_2_follows_the_relay_and_is_never_driven(self) -> None:
		self.assertEqual(["internal.ac-relay-feedback"], self.switches[2]["roles"])
		self.assertIn("never drives it", self.switches[2]["physical"]["notes"])
		self.assertIn("800:   if ((core_gameData->hw.gameSpecific1 & S11_MUXSW2)", self.excerpt("pinmame-contract"))
		self.assertIn("FLIP_SWNO(58,57),S11_LOWALPHA|S11_DISPINV,S11_MUXSW2)", self.excerpt("pinmame-contract"))

	def test_coin_switches(self) -> None:
		listed = {row[0]: row[2] for row in table_rows(self.excerpt("parts-lists"), "## Switches")}
		self.assertEqual(("R Coin Chute (USA)", "L Coin Chute (USA)"), (listed["4"], listed["6"]))
		self.assertEqual((["cabinet.coin.right"], ["cabinet.coin.left"]), (self.switches[4]["roles"], self.switches[6]["roles"]))
		self.assertEqual(("RIGHT COIN SW.", "LEFT COIN SW."), (self.data.ROM_SWITCH_NAMES[4], self.data.ROM_SWITCH_NAMES[6]))

	def test_lists_agree_with_the_data_module(self) -> None:
		text = self.excerpt("parts-lists")
		solenoids = {item: (part, name) for item, part, name in table_rows(text, "## Solenoids/Flashers") if item != "-"}
		self.assertEqual({item.lstrip("0"): row for item, row in self.data.SOLENOID_LIST.items()}, solenoids)
		lamps = {int(row[0]): row[1] for row in table_rows(text, "## Lamps")}
		self.assertEqual(list(range(1, 65)), sorted(lamps))
		for address, name in self.data.LAMP_LIST.items():
			self.assertEqual(name, lamps[address])

	def test_later_modification_names_the_same_addresses_differently(self) -> None:
		for version in ("lx5", "lx5pi"):
			named = service.for_game(self.data, f"polic_{version}")
			changed = {number for number in named.ROM_SWITCH_NAMES if named.ROM_SWITCH_NAMES[number] != self.data.ROM_SWITCH_NAMES[number]}
			self.assertEqual({23, 28, 29}, changed)
			self.assertEqual({2, 41, 53}, {number for number in named.ROM_LAMP_NAMES if named.ROM_LAMP_NAMES[number] != self.data.ROM_LAMP_NAMES[number]})
			driver = next(item for item in self.definition["drivers"] if item["id"] == f"polic_{version}")
			self.assertIn("DOUBLECROSS", str(driver))
		for version in ("l2", "l3"):
			self.assertEqual(self.data.ROM_SWITCH_NAMES, service.for_game(self.data, f"polic_{version}").ROM_SWITCH_NAMES)

	def test_every_rom_fires_the_same_coils_in_the_scripted_game(self) -> None:
		answers = {}
		for game, record in self.runtime.items():
			note = next(value["note"] for name, value in record["runtime"]["observations"]["runs"].items() if name.startswith("gameplay"))
			steps = re.findall(r"[0-9.]+-[0-9.]+ s: ([^;]*);", note)
			answers[game] = [[number for number in map(int, re.findall(r"(?<![0-9.])([0-9]+) at ", step)) if number < 9 or 14 < number < 24] for step in steps]
		self.assertEqual(5, len(answers))
		self.assertGreater(len(answers["polic_l4"]), 60)
		self.assertEqual({*range(1, 9), *range(15, 24)} - {3, 7}, {number for step in answers["polic_l4"] for number in step} - {3, 7})
		for game, answer in answers.items():
			self.assertEqual(answers["polic_l4"], answer, game)

	def test_second_lock_turns_the_diverter_and_sends_the_car_down_and_up(self) -> None:
		run = "multi-ball-l4"
		out = self.at(run, "diverter coil (3) fires", 3)
		down = self.at(run, "car motor (15) starts", 15)
		up = self.at(run, "car motor (15) starts again", 15)
		self.assertLess(out, down)
		self.assertLess(down, up)
		released = re.search(r" 16: ([^;]*)", self.note(run))[1]
		self.assertRegex(released, r"2\.99-19\.51 s, 44\.2-48\.16 s")
		mechanism = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.police-car")
		self.assertEqual((["device.car-on-off-motor", "device.car-up-down-relay"], ["switch.matrix-31", "switch.matrix-32", "switch.matrix-37"]), (mechanism["actuators"], mechanism["sensors"]))

	def test_diverter_is_pulsed_until_it_reports_in(self) -> None:
		self.assertRegex(self.note("boot-diverter-out-l4"), r" 3: ")
		self.assertNotRegex(self.note("boot-rest-l4"), r"On-times by address:.* 3: ")

	def test_resting_car_is_recorded_at_the_front(self) -> None:
		for address in (47, 48):
			for index in range(2):
				self.assertLess(abs(self.place(self.lamps[address], index)[1] - self.place(self.switches[32])[1]), 0.06)
		self.assertLess(self.place(self.switches[31])[1], self.place(self.switches[32])[1])

	def test_trough_and_slings_stand_as_the_manual_says(self) -> None:
		self.assertGreater(self.place(self.switches[11])[0], self.place(self.switches[12])[0])
		self.assertLess(self.place(self.switches[63])[0], self.place(self.switches[64])[0])

	def test_jail_windows_and_lanes_run_in_order(self) -> None:
		for devices, addresses in ((self.lamps, range(37, 41)), (self.switches, range(54, 57)), (self.lamps, range(54, 57)), (self.lamps, range(17, 23))):
			columns = [self.place(devices[address])[0] for address in addresses]
			self.assertEqual(columns, sorted(columns))
		rows = [self.place(self.lamps[address])[1] for address in range(42, 47)]
		self.assertEqual(rows, sorted(rows, reverse=True))

	def test_jackpot_circuit_lights_the_insert_and_the_scope(self) -> None:
		device = self.solenoids[29]
		self.assertEqual((4, 2), (device["physical"]["quantity"], len(device["spatial"]["placements"])))
		self.assertIn("back panel", device["physical"]["notes"])

	def test_general_illumination_has_twenty_two_bulbs(self) -> None:
		relay = self.solenoids[10]
		self.assertEqual(("gi", 22, 22), (relay["kind"], relay["physical"]["quantity"], len(relay["spatial"]["placements"])))

	def test_displays_share_their_words(self) -> None:
		displays = {item["controller_index"]: item for item in self.definition["displays"]}
		self.assertEqual([0, 1, 2], sorted(displays))
		self.assertIn("{ 0,8,20, 8,CORE_SEG8H }", self.excerpt("pinmame-contract"))
		self.assertIn("{ 4,0,20,16,CORE_SEG8}", self.excerpt("pinmame-contract"))

	def test_parts_in_the_cabinet_and_backbox_have_no_position(self) -> None:
		for address in (1, 3, 4, 5, 6, 7, 8, 9, 57, 58):
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"], address)
		for address in (7, 11, 31, 32):
			self.assertEqual("cabinet_or_service", self.solenoids[address]["spatial"]["reason"], address)

	def test_old_aliases_survive(self) -> None:
		values = lambda device, space: [item["value"] for item in device["aliases"] if item["namespace"] == space]
		self.assertEqual(["7", "07", "007", "s_slam_tilt"], values(self.switches[7], "vpe-legacy.switch"))
		self.assertEqual(["48", "048", "c_flipper_lower_left"], values(self.solenoids[48], "vpe-legacy.coil"))

	def test_note_covers_the_mechanisms(self) -> None:
		text = (ROOT / self.data.KNOWLEDGE).read_text(encoding="utf-8")
		for heading in ("Police car", "Right ramp, diverter and locks", "Locks and Multi-Ball", "The four criminals and the Jackpot", "Drop targets", "Displays", "Illumination and flashers"):
			self.assertIn(f"## {heading}", text)
		self.assertEqual("complete", self.definition["knowledge"]["status"])


if __name__ == "__main__":
	unittest.main()
