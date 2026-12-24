import copy
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_simpsons_party as curator  # noqa: E402
import playfield_register as register  # noqa: E402
import simpsons_party_uk_posts as uk_posts  # noqa: E402
from pinmame_game_defs.jsonio import load_json  # noqa: E402


class SimpsonsPartyUkPostsTests(unittest.TestCase):
	def setUp(self) -> None:
		self.seed = load_json(curator.UK_POSTS_PATH)

	def measure(self, seed: dict) -> dict:
		return uk_posts.measure(seed, curator.LAMP_POSITIONS)

	def test_the_drawn_assemblies_place_the_three_outputs(self) -> None:
		measured = self.measure(self.seed)
		self.assertEqual(19, measured["page"]["controls"])
		self.assertLess(measured["page"]["leave_one_out_max"], 0.015)
		outputs = {item["binding"]["device"]: item for item in curator.solenoid_outputs()}
		for address, place in measured["places"].items():
			device = outputs[address]
			placement, = device["spatial"]["placements"]
			self.assertEqual(place, (placement["x"], placement["y"]))
			self.assertEqual("optional", device["availability"])
			self.assertTrue(device["physical"]["location"].startswith("below the playfield"))
			self.assertIn("rests on that one drawing alone", device["physical"]["notes"])

	def test_the_deflectors_stand_above_the_outlane_slots(self) -> None:
		places = self.measure(self.seed)["places"]
		board = self.seed["pages"]["board"]
		for address, slot in ((33, "left-outlane-slot"), (35, "right-outlane-slot")):
			x, y = register._on_scan(board, slot)
			self.assertLess(abs(places[address][0] - x), 0.04)
			self.assertLess(places[address][1], y)

	def test_the_front_corners_are_needed_to_enclose_the_center_post(self) -> None:
		seed = copy.deepcopy(self.seed)
		seed["pages"]["coil-map"]["controls"] = [item for item in seed["pages"]["coil-map"]["controls"] if "corner" not in item.get("read", "") and "slope" not in item.get("read", "")]
		with self.assertRaisesRegex(ValueError, "aux-2: the controls do not enclose it"):
			self.measure(seed)

	def test_a_wrong_control_or_swapped_reads_are_refused(self) -> None:
		seed = copy.deepcopy(self.seed)
		seed["pages"]["coil-map"]["controls"][-1]["pixel"][0] -= 80
		with self.assertRaisesRegex(ValueError, "misses its place"):
			self.measure(seed)
		seed = copy.deepcopy(self.seed)
		reads = seed["pages"]["coil-map"]["reads"]
		reads["aux-1"], reads["aux-3"] = reads["aux-3"], reads["aux-1"]
		with self.assertRaisesRegex(ValueError, "out of order"):
			self.measure(seed)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional review artifacts not configured")
	def test_the_retained_pictures_are_unchanged(self) -> None:
		uk_posts.verify_external(self.seed)


if __name__ == "__main__":
	unittest.main()
