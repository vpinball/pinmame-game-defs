"""The Bally Game Show (1990): the shared System 11 checks and the facts that are particular to this game."""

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

import game_show_data  # noqa: E402
import system11_record as curator  # noqa: E402
import system11_service_evidence as service  # noqa: E402
import system11_spatial as spatial  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402
from system11_record_checks import System11RecordChecks, load, table_rows  # noqa: E402

OPEN = {
	*(f"switch.matrix-{number}.sensor" for number in (10, 11, 12, 16)), "device.outhole-kicker.effect", "device.shooter-lane-feeder.effect", "device.top-ramp-gate.effect", "device.3-million-flashers.emitter",
	"lamp.matrix-44.emitter.1", "lamp.matrix-44.emitter.2", *(f"device.playfield-g-i-relay.emitter.{number}" for number in (15, 16, 22)),
}


class GameShowTests(System11RecordChecks, unittest.TestCase):
	data = game_show_data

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
		return self.runtime["gs_lu4"]["runtime"]["observations"]["runs"][run]["note"]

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
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual([], self.report["unplaced"])

	def test_placements_are_validated_unique_and_on_the_playfield(self) -> None:
		found: dict[str, str] = {}
		for device in self.definition["inputs"] + self.definition["outputs"]:
			for placement in device["spatial"].get("placements", []):
				self.assertNotIn(placement["id"], found)
				found[placement["id"]] = placement["provenance"]["status"]
				self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
				self.assertIn("Position (see the spatial report)", device["physical"]["notes"])
		self.assertEqual(142, len(found))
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
		changed["placements"]["switch.matrix-16.sensor"]["callout"] = {"label": "16", "page": "switches"}
		with self.assertRaisesRegex(ValueError, "an unsettled placement has no measurement"):
			spatial.resolve(changed)
		changed = copy.deepcopy(seed)
		changed["callouts"]["checks"]["switch.matrix-16.sensor"] = changed["callouts"]["checks"]["switch.matrix-43.sensor"]
		with self.assertRaises(ValueError):
			spatial.resolve(changed)

	# ------------------------------------------------------------ this game

	def test_identity(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("The Bally Game Show", 1990, "2003", 985, "G5V92-MJ9XO"), tuple(machine[key] for key in ("name", "year", "model_number", "ipdb_id", "opdb_id")))
		self.assertEqual({"gs_lu4", "gs_la3", "gs_lu3", "gs_lg6"}, {item["id"] for item in self.definition["drivers"]})
		self.assertEqual("0x400", self.definition["controller"]["hardware_generation"])

	def test_switch_2_is_empty_but_written_by_the_emulator(self) -> None:
		self.assertEqual("unused", self.switches[2]["availability"])
		self.assertIn("S11_MUXSW2", self.switches[2]["physical"]["notes"])
		contract = self.excerpt("pinmame-contract")
		self.assertIn("800:   if ((core_gameData->hw.gameSpecific1 & S11_MUXSW2)", contract)
		self.assertRegex(contract, r"INITGAME\(gs\s*,GEN_S11C,disp16oneline,12,FLIP_SWNO\(58,57\),S11_LOWALPHA\|S11_DISPINV,S11_MUXSW2\)")

	def test_coin_switches(self) -> None:
		self.assertEqual((["cabinet.coin.right"], ["cabinet.coin.center"], ["cabinet.coin.left"]), tuple(self.switches[number]["roles"] for number in (4, 5, 6)))
		self.assertEqual(("RIGHT COIN SW.", "LEFT COIN SW."), (self.data.ROM_SWITCH_NAMES[4], self.data.ROM_SWITCH_NAMES[6]))
		self.assertEqual("optional", self.switches[5]["availability"])

	def test_lists_agree_with_the_data_module(self) -> None:
		text = self.excerpt("parts-lists")
		solenoids = {item: (part.replace("(blank)", ""), name) for item, part, name in table_rows(text, "## Solenoids") if item != "-"}
		self.assertEqual({item.lstrip("0"): row for item, row in self.data.SOLENOID_LIST.items()}, solenoids)
		lamps = {int(row[0]): row[1] for row in table_rows(text, "## Lamps")}
		self.assertEqual({number: self.data.LAMP_LIST.get(number, self.data.LAMP_MATRIX[number]) for number in range(1, 65)}, lamps)

	def test_rom_numbers_its_tests_differently_from_the_manual(self) -> None:
		self.assertEqual({"coils": "04", "lamps": "03", "switches": "05"}, self.data.RUNTIME["test_numbers"])
		self.assertEqual("05", service.test_number(type("Other", (), {"RUNTIME": {}}), "coils"))
		with self.assertRaisesRegex(KeyError, "displays"):
			service.test_number(self.data, "displays")

	def test_both_roms_fire_the_same_coils_until_the_second_ball_is_plunged(self) -> None:
		"""The bell rings several times for the Big Bucks, across the edge of a step, so it is compared as a whole. The ROMs differ once the second ball closes no switch."""
		answers = {}
		for game, record in self.runtime.items():
			note = next(value["note"] for name, value in record["runtime"]["observations"]["runs"].items() if name.startswith("gameplay"))
			steps = re.findall(r"[0-9.]+-[0-9.]+ s: ([^;]*);", note[:note.index("ball locker fires (")])
			answers[game] = [[number for number in map(int, re.findall(r"(?<![0-9.])([0-9]+) at ", step)) if number in {*range(1, 9), 10, 14, *range(17, 24)}] for step in steps]
			self.assertRegex(note, r" 13 at [0-9.]+")
			self.assertIn("LA-3 started the multiball 0.7 s after its first ball search", self.data.DRIVERS["gs_la3"])
			window = re.search(r"ball locker fires \([^;]*;", note)[0]
			self.assertEqual(game == "gs_la3", " 10 at " in window, game)
		self.assertEqual(answers["gs_lu4"], answers["gs_la3"])
		self.assertEqual({1, 2, 8, 10, 14, 17, 18, 19, 20, 21, 23}, {number for step in answers["gs_lu4"] for number in step})

	def test_prize_words(self) -> None:
		for word, first in (("TV", 27), ("TRIP", 29), ("TRUCK", 33)):
			rows = []
			for number, letter in enumerate(word, first):
				self.assertEqual(f"PRIZE LETTER-{letter}", self.data.ROM_SWITCH_NAMES[number])
				self.assertEqual(f"{word} LETTER- {letter}", self.data.ROM_LAMP_NAMES[number])
				x, y = self.place(self.switches[number])
				u, v = self.place(self.lamps[number])
				self.assertLess(math.hypot(x - u, y - v), 0.085, (word, letter))
				rows.append(y)
			self.assertEqual(rows, sorted(rows), word)

	def test_lockup_switch_pays_and_the_first_switch_of_the_second_ball_frees_the_first(self) -> None:
		run = "multiball-lu4"
		self.assertIn("with all prizes lit", self.note(run))
		feeder, gate, locker = self.at(run, "second ball is fed", 2), self.at(run, "close 17 (top lane left), the second ball's first switch", 10), self.at(run, "close 17 (top lane left), the second ball's first switch", 5)
		self.assertLess(feeder, gate)
		self.assertLess(gate, locker)
		self.assertRegex(self.note(run), r"ball locker fires again \([^;]*; G R A N D \| P R I Z E\)")
		bell = self.at(run, "ball locker fires again", 13)
		self.assertLess(bell, self.at(run, "ball locker fires again", 5))

	def test_gate_opens_with_the_first_prize_and_closes_after_the_lockup(self) -> None:
		self.assertRegex(self.note("gameplay-lu4"), r" 10: 0\.23-0\.27 s, 61\.95-92\.91 s, ")
		self.assertRegex(self.note("multiball-lu4"), r" 10: 0\.22-0\.27 s, 20\.87-46\.85 s, 64\.74-74\.6 s")

	def test_wheel_lamps_lie_round_the_next_spin_insert(self) -> None:
		size = self.definition["machine"]["playfield"]
		x, y = self.place(self.lamps[2])
		ring = [((self.place(self.lamps[number])[0] - x) * size["width"], (self.place(self.lamps[number])[1] - y) * size["height"]) for number in range(17, 27)]
		radii = [math.hypot(*point) for point in ring]
		self.assertLess(max(radii) - min(radii), 45)
		turns = [(math.atan2(*b[::-1]) - math.atan2(*a[::-1])) % (2 * math.pi) for a, b in zip(ring, ring[1:] + ring[:1])]
		self.assertTrue(all(0.3 < turn < 1.0 for turn in turns), turns)
		self.assertTrue(all(math.hypot((self.place(self.lamps[number])[0] - x) * size["width"], (self.place(self.lamps[number])[1] - y) * size["height"]) > min(radii) for number in (38, 39, 40, 46, 47)))

	def test_back_panel_lights(self) -> None:
		self.assertEqual(self.place(self.solenoids[25]), self.place(self.solenoids[9], 20))
		self.assertEqual((2, 2), (self.lamps[44]["physical"]["quantity"], len(self.lamps[44]["spatial"]["placements"])))
		self.assertIn("the wires on the back of the panel carry the colours of circuit 06C", self.solenoids[30]["physical"]["notes"])
		self.assertGreater(self.place(self.solenoids[30])[0], 0.8)

	def test_general_illumination_has_twenty_two_bulbs(self) -> None:
		relay = self.solenoids[9]
		self.assertEqual(("gi", 22, 22), (relay["kind"], relay["physical"]["quantity"], len(relay["spatial"]["placements"])))
		for index, switch in ((16, 60), (17, 61), (18, 62)):
			self.assertEqual(self.place(self.switches[switch]), self.place(relay, index))

	def test_chase_lights_are_not_published(self) -> None:
		for address in range(37, 42):
			self.assertEqual("unused", self.solenoids[address]["availability"])
		self.assertNotIn("S11_SNDOVERLAY", next(line for line in self.excerpt("pinmame-contract").splitlines() if "INITGAME(gs " in line))

	def test_displays_are_two_rows_of_sixteen(self) -> None:
		self.assertEqual([(0, 0, 16), (1, 20, 16)], [(item["controller_index"], item["segment_start"], item["width"]) for item in self.definition["displays"]])
		self.assertIn("{0,0,0,16,CORE_SEG16},{0,33,20,16,CORE_SEG16}", self.excerpt("pinmame-contract"))

	def test_parts_in_the_cabinet_and_backbox_have_no_position(self) -> None:
		for address in (1, 3, 4, 5, 6, 7, 8, 57, 58):
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"], address)
		for address in (7, 13, 15, 16, 31, 32):
			self.assertEqual("cabinet_or_service", self.solenoids[address]["spatial"]["reason"], address)

	def test_note_covers_the_mechanisms(self) -> None:
		text = (ROOT / self.data.KNOWLEDGE).read_text(encoding="utf-8")
		for heading in ("Plunger and top lanes", "Collecting, locking and the Grand Prize", "The prize wheel", "Big Bucks", "Chase lights", "What is open"):
			self.assertIn(f"## {heading}", text)
		self.assertIn(f"129 of the 142 placements are validated; {len(OPEN)} stay observed", text)
		self.assertEqual("complete", self.definition["knowledge"]["status"])


if __name__ == "__main__":
	unittest.main()
