from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_lord_of_the_rings as curator  # noqa: E402
import lord_of_the_rings_register as register  # noqa: E402


def objects() -> dict[str, tuple[float, float]]:
	"""The lamps and the ring's LEDs where the published definition has them."""
	places = {}
	for device in curator.definition["outputs"]:
		for place in device.get("spatial", {}).get("placements", []):
			if place["id"].startswith("lamp.matrix-"):
				places[f"lamp-{device['binding']['device']}"] = (place["x"], place["y"])
			elif place["id"].startswith("lamp.led-board-"):
				places[f"led-{place['id'].split('-')[-1].split('.')[0]}"] = (place["x"], place["y"])
	return places


class LordOfTheRingsRegisterTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.seed = json.loads((ROOT / register.REGISTER_SEED).read_text(encoding="utf-8"))
		cls.objects = objects()

	def measure(self, seed: dict) -> dict:
		with tempfile.TemporaryDirectory() as scratch:
			path = Path(scratch) / register.REGISTER_SEED
			path.parent.mkdir(parents=True)
			path.write_text(json.dumps(seed), encoding="utf-8")
			return register.measure(self.objects, Path(scratch))

	def refused(self, change, message: str) -> None:
		seed = copy.deepcopy(self.seed)
		change(seed)
		with self.assertRaisesRegex(ValueError, message):
			self.measure(seed)

	def test_the_published_places_come_from_the_register(self) -> None:
		result = self.measure(self.seed)
		self.assertEqual(22, sum(name.startswith("gi-") for name in result["checked"]))
		self.assertEqual((8, 4, 5, 19), tuple(len(result[group]) for group in ("held", "in_opening", "drawn", "confirmed")))
		places = {place["id"]: place for collection in ("inputs", "outputs") for device in curator.definition[collection] for place in device.get("spatial", {}).get("placements", [])}
		self.assertEqual(39, len(curator.REGISTER_PLACEMENTS))
		for place_id, (group, name) in curator.REGISTER_PLACEMENTS.items():
			self.assertEqual((result[group][name]["x"], result[group][name]["y"]), (places[place_id]["x"], places[place_id]["y"]), place_id)

	def test_the_front_holes_of_the_parts_drawing_are_those_of_the_bare_board(self) -> None:
		callouts = json.loads(curator.CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
		controls = callouts["pages"]["pdf-83"]["controls"]
		holes = [control for control in controls if "board_scan_pixel" in control]
		self.assertEqual(2, len(holes))
		seed, known = register._resolved(self.seed, self.objects)
		board = register.register.homography(register.register._pairs(seed, "board", known))
		others = curator.drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in controls if control not in holes])
		for hole in holes:
			place = register.register.project(board, tuple(hole["board_scan_pixel"]))
			self.assertLess(register.math.dist(place, hole["xy"]), 0.00001)
			# The page's other controls already predict the hole.
			self.assertLess(register.math.dist(place, curator.drawing_callouts.apply(others, tuple(hole["pixel"]))), 0.006)

	def test_a_socket_that_two_pages_put_apart_is_refused(self) -> None:
		def move(seed: dict) -> None:
			seed["pages"]["board"]["reads"]["gi-y01"]["pixel"][0] += 60

		self.refused(move, "gi-y01")

	def test_a_screw_that_is_not_where_the_drawing_has_it_is_refused(self) -> None:
		screw = self.seed["held"]["left-flipper-coil"][0]

		def move(seed: dict) -> None:
			seed["pages"]["underside"]["reads"][screw]["pixel"][0] += 60

		self.refused(move, screw)

	def test_a_contact_outside_its_opening_is_refused(self) -> None:
		def swap(seed: dict) -> None:
			seed["openings"]["parts"]["left-sling-contact-lower"] = "left-upper"

		self.refused(swap, "left-sling-contact-lower: it does not stand in the opening left-upper")

	def test_a_distant_screw_holds_nothing(self) -> None:
		def borrow(seed: dict) -> None:
			seed["held"]["loop-diverter-coil"] = seed["held"]["right-flipper-coil"]

		self.refused(borrow, "too far away to hold it")

	def test_two_drawings_of_the_ramp_have_to_agree(self) -> None:
		def bend(seed: dict) -> None:
			seed["ramp"]["features"][0]["target"][0] += 30

		self.refused(bend, "the two drawings of the ramp disagree")

	def test_the_pages_match_the_retained_files(self) -> None:
		register.verify_external(ROOT)


if __name__ == "__main__":
	unittest.main()
