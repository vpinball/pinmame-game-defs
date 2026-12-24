"""Tests of the evidence that Centaur, Kiss, Skateball and Elektra share: board photographs; and, for the first two, runs and lamp scans."""

from __future__ import annotations

import copy
import hashlib
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [path for path in (str(ROOT / "src"), str(ROOT / "tools")) if path not in sys.path]

import bally_board_register as register  # noqa: E402
import by35_auxiliary_lamp_scan as aux_scan  # noqa: E402
import by35_flipper_and_kicker_summary as runs  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402

# The two games with the AS-2518-43 auxiliary lamp board.
AUXILIARY = ("centaur-1981", "kiss-1979")
SLINGSHOTS_AND_BUMPERS = {
	"centaur-1981": {37: 13, 38: 12, 39: 11, 40: 10},
	"kiss-1979": {35: 13, 36: 12, 37: 11, 38: 8, 39: 10, 40: 9},
}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class BallyBoardTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definitions = {game: load(ROOT / "machines" / "author-ready" / "bally" / f"{game}.json") for game in register.GAMES}
		cls.seeds = {game: register.load(game) for game in register.GAMES}

	def outputs(self, game: str, group: str) -> dict[int, dict]:
		return {item["binding"]["device"]: item for item in self.definitions[game]["outputs"] if item["binding"]["group"] == group}

	def test_the_photographs_support_every_registered_placement(self) -> None:
		counts = {game: len(register.verify(self.definitions[game], self.seeds[game])["positions"]) for game in register.GAMES}
		self.assertEqual({"centaur-1981": 130, "kiss-1979": 112, "skateball-1980": 134, "elektra-1981": 163}, counts)

	def test_a_displaced_placement_is_refused(self) -> None:
		for game, address in (("centaur-1981", 15), ("kiss-1979", 8)):
			for name in (f"switch.{'tilt.panel' if address == 15 else 'outhole.sensor'}", "device.flipper-lower-right.emitter"):
				definition = copy.deepcopy(self.definitions[game])
				point = next(p for item in definition["inputs"] + definition["outputs"] for p in (item.get("spatial") or {}).get("placements", []) if p["id"] == name)
				point["x"] = round(point["x"] + 0.03, 6)
				with self.assertRaises(ValueError, msg=f"{game} {name}"):
					register.verify(definition, self.seeds[game])

	def test_landmarks_of_the_bare_wood(self) -> None:
		"""They are measured in the order their pages need, and one that two boards disagree on is refused."""
		seed, recorded = self.seeds["elektra-1981"], register.placements(self.definitions["elektra-1981"])
		points, _ = register.landmarks(seed, recorded)
		order = list(points)
		self.assertGreater(order.index("landmark.front-right-corner"), max(order.index(f"landmark.{name}") for name in ("left-step", "left-wire-hole", "right-wire-hole")))
		slots = {f"landmark.{name}" for name in ("left-slot-front", "left-slot-rear", "upper-slot-left", "upper-slot-right")}
		self.assertEqual({"landmark.front-right-corner", "landmark.left-step", "landmark.left-wire-hole", "landmark.right-wire-hole"} | slots, set(points))
		moved = copy.deepcopy(seed)
		moved["pages"]["main-m"]["reads"]["left-step"]["pixel"][0] += 100
		with self.assertRaises(ValueError):
			register.landmarks(moved, recorded)
		lost = copy.deepcopy(seed)
		del lost["landmarks"]["landmark.left-wire-hole"]
		with self.assertRaisesRegex(ValueError, "depend on each other or on one the seed lacks"):
			register.landmarks(lost, recorded)

	def test_the_playfield_strings_place_every_socket_of_the_register(self) -> None:
		for game, count in (("centaur-1981", 22), ("kiss-1979", 25), ("skateball-1980", 29)):
			string = self.outputs(game, "physical.output.gi")[1]
			names = {point["id"] for point in string["spatial"]["placements"]}
			self.assertEqual({name for name in self.seeds[game]["positions"] if name.startswith("gi.")}, names)
			self.assertEqual((count, count), (len(names), string["physical"]["quantity"]), game)

	def test_back_box_and_coin_door_strings(self) -> None:
		quantities = {game: {address: item["physical"].get("quantity") for address, item in self.outputs(game, "physical.output.gi").items()} for game in register.GAMES}
		self.assertEqual({"centaur-1981": {1: 22, 2: 28, 4: 3}, "kiss-1979": {1: 25, 2: None, 3: None, 4: 3},
			"skateball-1980": {1: 29, 2: None, 3: None, 4: 3}, "elektra-1981": {2: None, 4: 3}}, quantities)

	def test_auxiliary_mirrors(self) -> None:
		"""The AS-2518-43 takes two selector bits, and no scanned program strobes a selector beyond 3."""
		for game in AUXILIARY:
			lamps = self.outputs(game, "pinmame.output.lamp")
			for line in range(4):
				for selector in range(4, 15):
					address, twin = 65 + 16 * line + selector, 65 + 16 * line + selector % 4
					self.assertEqual(("unused", f"Unused Mirror of Lamp {twin}"), (lamps[address]["availability"], lamps[address]["label"]))
			scan = load(ROOT / "tools" / "seeds" / "bally" / f"{game}-auxiliary-lamp-scan.json")
			self.assertEqual({(0, 1, 2, 3)}, {tuple(item["selectors"]) for item in scan["drivers"].values()}, game)
			self.assertEqual(set(aux_scan.GAMES[game]), set(scan["drivers"]))

	def test_flipper_and_kicker_evidence_is_the_cited_one(self) -> None:
		for game, spec in runs.GAMES.items():
			slug = spec["folder"]
			path = runs.output_path(game)
			source = next(s for s in self.definitions[slug]["sources"] if s["id"] == f"runtime.{game}.flippers-and-kickers")
			self.assertEqual(digest(path), source["sha256"])
			switches = {item["binding"]["device"]: item for item in self.definitions[slug]["inputs"] if item["binding"]["group"] == "pinmame.input.switch"}
			coils = self.outputs(slug, "pinmame.output.solenoid")
			for switch, coil in SLINGSHOTS_AND_BUMPERS[slug].items():
				self.assertEqual(switches[switch]["id"].split(".")[1], coils[coil]["id"].split(".")[1])

	def test_retained_runs_and_photographs_when_configured(self) -> None:
		roots = {name: os.environ.get(variable) for name, variable in {**register.ROOT_VARIABLES, "review": "PINMAME_REVIEW_ARTIFACTS_ROOT"}.items()}
		if not all(roots.values()):
			self.skipTest("evidence roots are not configured")
		paths = {name: Path(value) for name, value in roots.items()}
		for game, machine_id in register.GAMES.items():
			register.verify_images(self.seeds[game], paths)
			folder = paths["manuals"] / "by-machine" / machine_id / "pinside"
			cited = [s for s in self.definitions[game]["sources"] if s["id"].startswith("photo.")]
			self.assertGreaterEqual(len(cited), 8)
			for source in cited:
				self.assertEqual(source["sha256"], digest(folder / source["original_filename"]), source["id"])
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "by35_flipper_and_kicker_summary.py"), "--check", "--runs", str(paths["review"])], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr + result.stdout)

	def test_kiss_spatial_report_matches_the_definition(self) -> None:
		result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "kiss_spatial_report.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, result.returncode, result.stderr + result.stdout)


if __name__ == "__main__":
	unittest.main()
