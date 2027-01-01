"""Bally Bugs Bunny's Birthday Ball (1990): the shared System 11 checks and the facts that are particular to this game."""

from __future__ import annotations

import copy
import math
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tests"), str(ROOT / "tools"), str(ROOT / "src")]

import bugs_bunny_data  # noqa: E402
import system11_record as curator  # noqa: E402
import system11_service_evidence as service  # noqa: E402
import system11_spatial as spatial  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402
from system11_record_checks import System11RecordChecks, load, table_rows  # noqa: E402

OPEN = {
	*(f"switch.matrix-{number}.sensor" for number in (11, 12, 14, 55, 56)), "device.shooter-lane-feeder.effect", "device.left-kicker-sling.effect", "device.right-kicker-sling.effect",
	"device.left-ramp-flashers.emitter.2", "device.top-left-flashers.emitter", "device.right-back-panel-flashers.emitter", "lamp.matrix-8.emitter",
	*(f"device.playfield-g-i-relay.emitter.{number}" for number in (6, 7, 15, *range(21, 27))),
}


class BugsBunnyTests(System11RecordChecks, unittest.TestCase):
	data = bugs_bunny_data

	@classmethod
	def setUpClass(cls) -> None:
		cls.where = {name: ROOT / path for name, path in curator.paths(cls.data).items()}
		cls.partial, cls.record, cls.other = True, cls.where["partial"], cls.where["author_ready"]
		cls.definition = load(cls.record)
		cls.report = load(cls.where["report"])
		cls.runtime = {game: load(ROOT / item["evidence"]) for game, item in cls.data.RUNTIME["games"].items()}
		cls.switches = {item["binding"]["device"]: item for item in cls.definition["inputs"] if item["binding"]["group"] == "pinmame.input.switch"}
		cls.solenoids = {item["binding"]["device"]: item for item in cls.definition["outputs"] if item["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {item["binding"]["device"]: item for item in cls.definition["outputs"] if item["binding"]["group"] == "pinmame.output.lamp"}

	def place(self, device: dict, index: int = 0) -> tuple[float, float]:
		placement = device["spatial"]["placements"][index]
		return placement["x"], placement["y"]

	def note(self, run: str) -> str:
		return self.runtime["bbnny_l2"]["runtime"]["observations"]["runs"][run]["note"]

	def at(self, run: str, step: str, number: int) -> float:
		"""The time at which an output first rose in the named step."""
		window = re.search(re.escape(step) + r" \([^;]*: ([^;]*);", self.note(run))[1]
		return float(re.search(rf"(?<![0-9.]){number} at ([0-9.]+)", window)[1])

	# ------------------------------------------------------------ the shared checks that differ for a partial record

	def test_curator_reproduces_every_artifact_and_leaves_no_second_record(self) -> None:
		curator.check(self.data)
		self.assertFalse(self.other.exists())

	def test_coverage_states_what_is_missing(self) -> None:
		"""Only positions keep the record partial."""
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual(("partial", ["spatial_placement"]), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual({"observed"}, {value for name, value in self.definition["coverage"]["dimensions"].items() if name == "spatial_placement"})
		self.assertEqual(["ignored"], [item["status"] for item in self.definition["conflicts"]])
		self.assertEqual([], self.report["unplaced"])

	def test_placements_are_validated_unique_and_on_the_playfield(self) -> None:
		found: dict[str, str] = {}
		for device in self.definition["inputs"] + self.definition["outputs"]:
			for placement in device["spatial"].get("placements", []):
				self.assertNotIn(placement["id"], found)
				found[placement["id"]] = placement["provenance"]["status"]
				self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
				self.assertIn("Position (see the spatial report)", device["physical"]["notes"])
		self.assertEqual(162, len(found))
		self.assertEqual(OPEN, {name for name, status in found.items() if status != "validated"})
		self.assertEqual({"observed"}, {found[name] for name in OPEN})

	def test_generation_keeps_an_author_ready_record(self) -> None:
		where = curator.paths(self.data)
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			(root / where["author_ready"]).parent.mkdir(parents=True)
			(root / where["author_ready"]).write_bytes(b"{}\n")
			with mock.patch.object(curator, "products", return_value={where["partial"]: b"{}\n"}):
				with self.assertRaisesRegex(RuntimeError, "refusing to replace"):
					curator.generate(self.data, root)
			self.assertEqual(b"{}\n", (root / where["author_ready"]).read_bytes())
			self.assertFalse((root / where["partial"]).exists())

	def test_an_unsettled_part_takes_no_measurement_and_stays_observed(self) -> None:
		seed = curator.read_seed(self.data, ROOT)
		rows, _ = spatial.resolve(seed)
		unsettled = {name for name, item in seed["placements"].items() if "unsettled" in item}
		self.assertTrue(unsettled <= OPEN)
		self.assertEqual({"observed"}, {rows[name]["status"] for name in unsettled})
		changed = copy.deepcopy(seed)
		changed["placements"]["switch.matrix-55.sensor"]["callout"] = {"label": "55", "page": "switches"}
		with self.assertRaisesRegex(ValueError, "an unsettled placement has no measurement"):
			spatial.resolve(changed)
		changed = copy.deepcopy(seed)
		changed["callouts"]["checks"]["switch.matrix-55.sensor"] = changed["callouts"]["checks"]["switch.matrix-40.sensor"]
		with self.assertRaises(ValueError):
			spatial.resolve(changed)

	# ------------------------------------------------------------ this game

	def test_identity(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("Bugs Bunny's Birthday Ball", 1990, "20009", 396, "GRozL-MDb46"), tuple(machine[key] for key in ("name", "year", "model_number", "ipdb_id", "opdb_id")))
		self.assertEqual({"bbnny_l2", "bbnny_lg", "bbnny_lu"}, {item["id"] for item in self.definition["drivers"]})
		self.assertEqual("0x400", self.definition["controller"]["hardware_generation"])

	def test_switch_2_is_empty_but_written_by_the_emulator(self) -> None:
		self.assertEqual("unused", self.switches[2]["availability"])
		self.assertIn("S11_MUXSW2", self.switches[2]["physical"]["notes"])
		self.assertIn("800:   if ((core_gameData->hw.gameSpecific1 & S11_MUXSW2)", self.excerpt("pinmame-contract"))
		self.assertIn("INITGAME(bbnny,GEN_S11C,disp16oneline,12,FLIP_SWNO(58,57),S11_LOWALPHA|S11_DISPINV,S11_MUXSW2)", self.excerpt("pinmame-contract"))

	def test_coin_switches(self) -> None:
		self.assertEqual((["cabinet.coin.right"], ["cabinet.coin.center"], ["cabinet.coin.left"]), tuple(self.switches[number]["roles"] for number in (4, 5, 6)))
		self.assertEqual(("RIGHT COIN SW.", "LEFT COIN SW."), (self.data.ROM_SWITCH_NAMES[4], self.data.ROM_SWITCH_NAMES[6]))
		self.assertEqual("optional", self.switches[5]["availability"])

	def test_lists_agree_with_the_data_module(self) -> None:
		text = self.excerpt("parts-lists")
		solenoids = {item: (part, name) for item, part, name in table_rows(text, "## Solenoids/Flashers")}
		self.assertEqual({item.lstrip("0"): row for item, row in self.data.SOLENOID_LIST.items()}, solenoids)
		lamps = {int(row[0]): row[1] for row in table_rows(text, "## Lamps")}
		self.assertEqual(list(range(1, 65)), sorted(lamps))
		for address in lamps:
			self.assertEqual(self.data.LAMP_LIST.get(address, self.data.LAMP_MATRIX[address]), lamps[address])

	def test_both_roms_fire_the_same_coils_in_the_scripted_game(self) -> None:
		answers = {}
		for game, record in self.runtime.items():
			note = next(value["note"] for name, value in record["runtime"]["observations"]["runs"].items() if name.startswith("gameplay"))
			steps = re.findall(r"[0-9.]+-[0-9.]+ s: ([^;]*);", note)
			answers[game] = [[number for number in map(int, re.findall(r"(?<![0-9.])([0-9]+) at ", step)) if number in {*range(1, 9), 13, 14, 15, *range(17, 24)}] for step in steps]
		self.assertEqual(answers["bbnny_l2"], answers["bbnny_lu"])
		self.assertEqual({1, 2, 5, 6, 13, 14, 15, 17, 18, 19, 20, 21, 23}, {number for step in answers["bbnny_l2"] for number in step})

	def test_letters_of_the_two_words(self) -> None:
		for first, word, lamps in ((25, "LOONEY", range(30, 36)), (31, "TUNES", range(25, 30))):
			for letter, switch, lamp in zip(word, range(first, first + len(word)), lamps):
				self.assertEqual(f"LETTER - {letter}", self.data.ROM_SWITCH_NAMES[switch])
				self.assertEqual(f"LETTER - {letter}", self.data.ROM_LAMP_NAMES[lamp])
				self.assertIn(f"(of {word})", self.lamps[lamp]["label"])
				x, y = self.place(self.switches[switch])
				u, v = self.place(self.lamps[lamp])
				self.assertLess(abs(x - u) + abs(y - v), 0.06, (word, letter))
		self.assertEqual(("lamp", 6, "lamp", 5), (self.solenoids[9]["kind"], self.solenoids[9]["physical"]["quantity"], self.solenoids[16]["kind"], self.solenoids[16]["physical"]["quantity"]))

	def test_each_arrow_of_the_mini_playfield_belongs_to_the_target_the_rom_pairs_it_with(self) -> None:
		size = self.definition["machine"]["playfield"]
		for lamp, target in ((17, 62), (18, 61), (19, 60)):
			x, y = self.place(self.lamps[lamp])
			near = min((60, 61, 62), key=lambda number: math.hypot((x - self.place(self.switches[number])[0]) * size["width"], (y - self.place(self.switches[number])[1]) * size["height"]))
			self.assertEqual(target, near, lamp)
			self.assertIn(f"only on {target} while {lamp} was lit", self.lamps[lamp]["physical"]["notes"])

	def test_drop_targets_stand_as_the_rom_names_them(self) -> None:
		self.assertEqual(["RITE DROP LEFT", "RITE DROP MID.", "RITE DROP RIGHT"], [self.data.ROM_SWITCH_NAMES[number] for number in (20, 21, 22)])
		for devices in (self.switches, self.lamps):
			columns = [self.place(devices[number])[0] for number in (20, 21, 22)]
			self.assertEqual(columns, sorted(columns))

	def test_skill_shot_and_shopping_spree_windows_run_in_order(self) -> None:
		skill = [self.place(self.lamps[number])[0] for number in (8, 7, 6, 5)]
		spree = [self.place(self.lamps[number])[0] for number in range(9, 14)]
		self.assertEqual(skill + spree, sorted(skill + spree))
		self.assertEqual("Shopping Spree 250K", self.lamps[11]["label"])

	def test_slingshots_keep_their_pairs_and_stay_open(self) -> None:
		for switch, coil in ((55, 18), (56, 20)):
			self.assertEqual(self.place(self.switches[switch]), self.place(self.solenoids[coil]))
			self.assertEqual(coil, self.data.SPECIAL_RESPONSES[switch])
		self.assertIn("Resolution path:", self.definition["conflicts"][0]["description"])

	def test_top_launch_switches_the_flippers_off_until_the_ball_is_away(self) -> None:
		run = "gameplay-l2"
		dark, launch, back = self.at(run, "ball launcher fires", 10), self.at(run, "ball launcher fires", 13), self.at(run, "ball launched", 23)
		self.assertLess(dark, launch)
		self.assertLess(launch, back)
		self.assertRegex(self.note(run), r" 23: 13\.43-84\.68 s, 86\.4-120\.21 s")

	def test_third_flipper_has_no_output(self) -> None:
		for address in range(33, 37):
			self.assertEqual("unused", self.solenoids[address]["availability"])
			self.assertIn("The game does have a third flipper", self.solenoids[address]["physical"]["notes"])
		self.assertIn("| - | Upper Right Flipper |", self.excerpt("solenoid-table"))

	def test_left_ramp_circuit_lights_two_playfield_bulbs(self) -> None:
		device = self.solenoids[25]
		self.assertEqual((2, 2), (device["physical"]["quantity"], len(device["spatial"]["placements"])))
		self.assertIn("| 01C (note 3) | Left Ramp Flash | Switched | Blk-Brn | (Gry-Brn) | 5J5-9 (C) | Q33 | #89/906 flashlamps | 2p |", self.excerpt("solenoid-table"))

	def test_general_illumination_has_twenty_six_bulbs(self) -> None:
		relay = self.solenoids[10]
		self.assertEqual(("gi", 26, 26), (relay["kind"], relay["physical"]["quantity"], len(relay["spatial"]["placements"])))

	def test_displays_are_two_rows_of_sixteen(self) -> None:
		self.assertEqual([(0, 0, 16), (1, 20, 16)], [(item["controller_index"], item["segment_start"], item["width"]) for item in self.definition["displays"]])
		self.assertIn("{0,0,0,16,CORE_SEG16},{0,33,20,16,CORE_SEG16}", self.excerpt("pinmame-contract"))

	def test_parts_in_the_cabinet_and_backbox_have_no_position(self) -> None:
		for address in (1, 3, 4, 5, 6, 7, 8, 57, 58):
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"], address)
		for address in (7, 11):
			self.assertEqual("cabinet_or_service", self.solenoids[address]["spatial"]["reason"], address)
		for address in range(55, 63):
			self.assertEqual("cabinet_or_service", self.lamps[address]["spatial"]["reason"], address)

	def test_note_covers_the_mechanisms(self) -> None:
		text = (ROOT / self.data.KNOWLEDGE).read_text(encoding="utf-8")
		for heading in ("Top launch and the mini playfield", "Captive ball", "LOONEY TUNES", "Birthday cake and eject hole", "Centre ramp and the Shopping Spree", "What is open"):
			self.assertIn(f"## {heading}", text)
		self.assertIn(f"141 of the 162 placements are validated; {len(OPEN)} stay observed", text)
		self.assertEqual("complete", self.definition["knowledge"]["status"])


if __name__ == "__main__":
	unittest.main()
