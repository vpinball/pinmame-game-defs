"""Tests for tools/gts3_manual.py and the System 3 manuals it applies.

Every game with a manual seed is checked the same way: its wiring against the transcribed lists and sheets, and its playfield drawing
against controls that other evidence settled, including that moved reads, moved parts and unenclosed parts are refused.
"""

from __future__ import annotations

import copy
import importlib
import json
import os
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import gts3_manual  # noqa: E402

CURATORS = {"street-fighter-ii-1993": "curate_street_fighter_ii", "super-mario-bros-1992": "curate_super_mario_bros", "wipe-out-1993": "curate_wipe_out"}


def rows(path: Path) -> list[list[str]]:
	return [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("| ")]


def devices(definition: dict) -> dict[tuple[str, int], dict]:
	return {(d["binding"]["group"].rsplit(".", 1)[1], d["binding"]["device"]): d for side in ("inputs", "outputs") for d in definition[side]}


class Gts3ManualTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.games = {}
		for slug, module in CURATORS.items():
			curator = importlib.import_module(module)
			cls.games[slug] = (curator, curator.manual_facts(), curator.drawing_seed(), curator._assemble(), curator.build())

	def each(self):
		return self.games.values()

	def test_every_manual_seed_belongs_to_a_tested_game(self) -> None:
		seeds = {path.name.removesuffix("-manual.json") for path in (ROOT / "tools/seeds/gottlieb").glob("*-manual.json") if json.loads(path.read_text(encoding="utf-8")).get("format") == gts3_manual.FACTS_FORMAT}
		self.assertEqual(set(CURATORS), seeds)

	def test_printed_numbers_round_trip(self) -> None:
		self.assertEqual([0, 7, 10, 97, 100, 117], [gts3_manual.public(code) for code in ("0", "7", "10", "97", "A0", "B7")])
		for address in (column * 10 + row for column in range(12) for row in range(8)):
			self.assertEqual(address, gts3_manual.public(gts3_manual.printed(address)))

	def test_the_constants_match_a_record_read_from_its_own_sheets(self) -> None:
		stargate = json.loads((ROOT / "machines/author-ready/gottlieb/stargate-1995.json").read_text(encoding="utf-8"))
		connectors = {"strobe": "A3J3", "switch_return": "A1J5", "lamp_return": "A3J4", "solenoid_low": "A3J5", "solenoid_high": "A3J6"}
		compared = 0
		for (group, address), device in devices(stargate).items():
			wiring = device.get("wiring")
			if not wiring or address < 0 or address > 117:
				continue
			expected = {"switch": lambda: gts3_manual.switch_wiring(address, connectors), "lamp": lambda: gts3_manual.lamp_wiring(address, connectors), "solenoid": lambda: gts3_manual.solenoid_wiring(address - 1, connectors)}[group]()
			shared = set(expected) & set(wiring) - {"board"}
			self.assertTrue(shared, device["id"])
			for key in shared:
				self.assertEqual(expected[key], wiring[key], (device["id"], key))
			compared += 1
		self.assertGreater(compared, 100)

	def test_wiring_and_names_follow_the_transcribed_sheets(self) -> None:
		for curator, facts, _, _, definition in self.each():
			found, directory = devices(definition), curator.EXCERPT_DIRECTORY
			printed = {row[0].removeprefix("\\*").removeprefix("SW"): row[1:] for row in rows(directory / "switch-assignments.md") if re.match(r"(\\\*)?SW[0-9AB]", row[0])}
			switches, parts = ({code: row[column] for code, row in printed.items()} for column in (0, 1))
			self.assertEqual({code: item["name"] for code, item in facts["switches"].items()}, switches)
			matrix = rows(directory / "switch-matrix.md")
			strobes = {row[0]: (row[2], row[1]) for row in matrix if re.fullmatch(r"[0-9AB]", row[0]) and row[1][0] in "47"}
			returns = {row[0]: (row[2], row[1]) for row in matrix if re.fullmatch(r"[0-7]", row[0]) and row[1][0] == "6"}
			lamp_returns = {row[0]: (row[2], row[1]) for row in rows(directory / "lamp-matrix.md") if re.fullmatch(r"[0-7]", row[0]) and row[1][0] == "8"}
			self.assertEqual((12, 8, 8), (len(strobes), len(returns), len(lamp_returns)))
			for code, name in switches.items():
				device, full = found["switch", gts3_manual.public(code)], code.rjust(2, "0")
				self.assertEqual(name == facts["unused_name"], device["availability"] == "unused", code)
				if "part" in facts["switches"][code]:
					self.assertEqual(parts[code], device["physical"]["part_number"], code)
				if name != facts["unused_name"]:
					wiring = device["wiring"]
					self.assertEqual((strobes[full[0]], returns[full[1]]), ((wiring["drive_connection"], wiring["drive_wire"]), (wiring["return_connection"], wiring["return_wire"])), code)
			for code in facts["lamps"]:
				wiring, full = found["lamp", gts3_manual.public(code)]["wiring"], code.rjust(2, "0")
				self.assertEqual((strobes[full[0]], lamp_returns[full[1]]), ((wiring["drive_connection"], wiring["drive_wire"]), (wiring["return_connection"], wiring["return_wire"])), code)
			sheet = {int(row[0].removeprefix("SOL.")): row for row in rows(directory / "playboard-schematic.md") if row[0].startswith("SOL.")}
			self.assertEqual(set(range(32)), set(sheet))
			for number, (_, transistor, pin, wire, _, load, supply, _) in sheet.items():
				device = found["solenoid", number + 1]
				if device["availability"] == "unused":
					self.assertNotIn("wiring", device)
					continue
				wiring = device["wiring"]
				self.assertEqual((transistor, pin, wire), (wiring["driver_transistor"], wiring["drive_connection"], wiring["drive_wire"]), number)
				self.assertEqual(supply, wiring.get("power_wire", ""), number)
				if load.startswith("A-"):
					self.assertEqual(load[2:], device["physical"]["part_number"], number)
				elif load:
					self.assertEqual(int(load[1]), device["physical"]["quantity"], number)

	def test_every_used_matrix_lamp_and_switch_is_in_the_lists(self) -> None:
		for _, facts, _, _, definition in self.each():
			for group, listed in (("switch", facts["switches"]), ("lamp", facts["lamps"])):
				used = {a for (kind, a), d in devices(definition).items() if kind == group and 0 <= a <= 117 and d["availability"] != "unused"}
				self.assertEqual(used, {gts3_manual.public(code) for code, item in listed.items() if item["name"] != facts["unused_name"]}, group)

	def test_contradicting_facts_are_refused(self) -> None:
		for _, facts, _, assembled, _ in self.each():
			unused = next(code for code, item in facts["switches"].items() if item["name"] == facts["unused_name"])
			for code, name in ((unused, "POP BUMPER"), ("10", facts["unused_name"])):
				changed = copy.deepcopy(facts)
				changed["switches"][code]["name"] = name
				with self.assertRaisesRegex(ValueError, "unused"):
					gts3_manual.apply_facts(copy.deepcopy(assembled), changed, "manual")

	def test_the_drawing_settles_only_what_it_checks(self) -> None:
		for curator, _, seed, assembled, definition in self.each():
			def placements(record):
				return {p["id"]: p for device in devices(record).values() for p in (device.get("spatial") or {}).get("placements", [])}

			before, after, result = placements(assembled), placements(definition), curator.drawing_check()
			settled = set(seed["checks"])
			for name, placement in after.items():
				if name not in settled:
					self.assertEqual(before[name], placement)
					continue
				self.assertEqual(("observed", "validated"), (before[name]["provenance"]["status"], placement["provenance"]["status"]), name)
				self.assertEqual((before[name]["x"], before[name]["y"]), (placement["x"], placement["y"]), name)
			self.assertLessEqual(max(item["largest_offset"] for item in result["placements"].values()), seed["limit"])
			self.assertLessEqual(seed["limit"], .02)
			self.assertFalse(settled & {item.get("placement") for item in seed["controls"]})

	def test_the_drawing_refuses_moved_marks_and_missing_enclosure(self) -> None:
		for _, _, seed, assembled, _ in self.each():
			name = next(iter(seed["checks"]))
			moved = copy.deepcopy(seed)
			moved["checks"][name]["pixels"][1][0] += 20
			with self.assertRaisesRegex(ValueError, re.escape(name)):
				gts3_manual.check_drawing(assembled, moved)
			control = copy.deepcopy(seed)
			control["controls"][-1]["pixels"][0][1] += 40
			with self.assertRaisesRegex(ValueError, "misses the fit"):
				gts3_manual.check_drawing(assembled, control)
			outside = copy.deepcopy(seed)
			outside["checks"][name]["pixels"] = [[2, 2], [2, 2]]
			with self.assertRaisesRegex(ValueError, "no controls enclose"):
				gts3_manual.check_drawing(assembled, outside)
			unsettled = copy.deepcopy(seed)
			unsettled["controls"][-1]["placement"] = name
			with self.assertRaisesRegex(ValueError, "not settled by other evidence"):
				gts3_manual.check_drawing(assembled, unsettled)

	def test_the_pages_and_readings_are_retained(self) -> None:
		roots = [os.environ.get(name) for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")]
		if not all(roots):
			self.skipTest("PINMAME_MANUALS_ROOT or PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		manuals, artifacts = map(Path, roots)
		for curator, _, seed, _, _ in self.each():
			if not (manuals / seed["page"]["path"]).is_file() or not (artifacts / seed["retained_artifacts"]["directory"]).is_dir():
				self.skipTest("the retained manual pages or readings are not present")
			gts3_manual.verify_retained(seed, manuals, artifacts)
			gts3_manual.verify_pages(manuals / curator.MANUAL_DIRECTORY, curator.MANUAL_MANIFEST_SHA256)


if __name__ == "__main__":
	unittest.main()
