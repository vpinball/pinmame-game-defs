from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import photo_register_placements as placements  # noqa: E402
import playfield_register as register  # noqa: E402

LIMIT = 0.03
# The part under test lies 0.05 in front of the last row of controls.
PART = (0.5, 0.75)
GRID = [(x / 10, y / 10) for x in (1, 3, 5, 7, 9) for y in range(1, 8)]


def camera(tilt: float):
	"""A photograph's exact map from the board to its pixels."""
	def pixel(point: tuple[float, float]) -> list[float]:
		w = 1 + tilt * point[1]
		return [1000 * (point[0] + 0.1 * point[1]) / w, 2000 * point[1] / w]
	return pixel


def page(digit: str, board: str | None, tilt: float) -> dict:
	view = camera(tilt)
	out = {"image": {"sha256": digit * 64, "width": 1200, "height": 2200}, "reads": {"part": {"pixel": view(PART)}},
		"controls": [{"object": f"c{i}", "pixel": view(point)} for i, point in enumerate(GRID)]}
	return out | ({"board": board} if board else {})


class ExtrapolationTests(unittest.TestCase):
	def setUp(self):
		self.objects = {f"c{i}": point for i, point in enumerate(GRID)}
		self.seed = {"format": register.FORMAT, "limit": LIMIT, "pages": {"first": page("a", "board one", 0.2), "second": page("b", "board two", 0.4)},
			"positions": {"part": {"page": "first", "read": "part", "checks": [{"page": "second", "read": "part"}], "extrapolation": ["first", "second"]}}}

	def evaluate(self) -> dict:
		return register.evaluate(self.seed, self.objects)["positions"]["part"]

	def refused(self, message: str) -> None:
		with self.assertRaisesRegex(ValueError, message):
			self.evaluate()
		# Without the claim the same evidence is accepted as unconfirmed, so it was the claim that failed.
		claim = self.seed["positions"]["part"].pop("extrapolation")
		self.assertFalse(self.evaluate()["enclosed"])
		self.seed["positions"]["part"]["extrapolation"] = claim

	def shift(self, key: str, controls: list[int], by: float) -> None:
		"""Move controls of one photograph away from where the board has them, towards the front."""
		view = camera({"first": 0.2, "second": 0.4}[key])
		for i in controls:
			self.seed["pages"][key]["controls"][i]["pixel"] = view((GRID[i][0], GRID[i][1] + by))

	def test_two_boards_carry_a_point_past_their_controls(self):
		found = self.evaluate()
		self.assertFalse(found["enclosed"])
		self.assertEqual(found["extrapolation"]["disagreement"], 0.0)
		for figures in found["extrapolation"]["pages"].values():
			self.assertEqual(figures["beyond_hull"], 0.05)
			self.assertGreaterEqual(figures["hold_out_distance"], 0.1)
			self.assertEqual(figures["worst_held_out_error"], 0.0)

	def test_a_moved_control_gives_another_fit_and_outline(self):
		pairs = [(tuple(camera(0.2)(point)), point) for point in GRID]
		fit, corners = register.homography(pairs), register.hull(GRID)
		kept = copy.deepcopy((fit, corners))
		fit["h"][0] = 9.0
		corners.pop()
		self.assertEqual(kept, (register.homography(pairs), register.hull(GRID)))
		pairs[7] = ((pairs[7][0][0] + 1, pairs[7][0][1]), pairs[7][1])
		self.assertNotEqual(kept[0]["h"], register.homography(pairs)["h"])
		pairs[7] = (pairs[7][0], (0.31, 0.5))
		self.assertNotEqual(kept[0]["target"], register.homography(pairs)["target"])
		self.assertNotEqual(kept[1], register.hull([(0.05, 0.05), *GRID[1:]]))

	def test_a_position_without_the_claim_stays_unconfirmed(self):
		del self.seed["positions"]["part"]["extrapolation"]
		found = self.evaluate()
		self.assertFalse(found["enclosed"])
		self.assertNotIn("extrapolation", found)

	def test_one_photograph_is_refused(self):
		for claim in (["first"], ["first", "first"], [], ["first", "second", "first"]):
			self.seed["positions"]["part"]["extrapolation"] = claim
			self.refused("needs two photographs")

	def test_two_photographs_of_one_board_are_refused(self):
		self.seed["pages"]["second"]["board"] = "board one"
		self.refused("two named, different boards")

	def test_an_unnamed_board_is_refused(self):
		for key in ("first", "second"):
			board = self.seed["pages"][key].pop("board")
			self.refused("two named, different boards")
			self.seed["pages"][key]["board"] = board

	def test_one_picture_under_two_board_names_is_refused(self):
		"""Measured on a scan, a part may be checked on two pages, and both may turn out to be one file."""
		self.seed["pages"]["scan"] = {"frame": "table", "image": {"sha256": "c" * 64, "width": 1000, "height": 1000}, "reads": {"part": {"pixel": [500, 750]}}}
		self.seed["positions"]["part"].update(page="scan", checks=[{"page": "first", "read": "part"}, {"page": "second", "read": "part"}])
		self.assertIn("extrapolation", self.evaluate())
		self.seed["pages"]["second"]["image"]["sha256"] = "a" * 64
		self.refused("two named, different boards")

	def test_a_scan_page_does_not_stand_in_for_a_photograph(self):
		self.seed["pages"]["scan"] = {"frame": "table", "board": "board three", "image": {"sha256": "c" * 64, "width": 1000, "height": 1000}, "reads": {"part": {"pixel": [500, 750]}}}
		self.seed["positions"]["part"]["checks"].append({"page": "scan", "read": "part"})
		self.seed["positions"]["part"]["extrapolation"] = ["first", "scan"]
		self.refused("not a scan page")

	def test_a_photograph_without_its_own_read_is_refused(self):
		self.seed["pages"]["third"] = page("d", "board three", 0.3)
		self.seed["positions"]["part"]["extrapolation"] = ["first", "third"]
		self.refused("one direct read")

	def test_a_shifted_check_is_not_a_direct_read(self):
		self.seed["positions"]["other"] = {"page": "first", "read": "other", "checks": [{"page": "second", "read": "other"}]}
		for key, tilt in (("first", 0.2), ("second", 0.4)):
			self.seed["pages"][key]["reads"]["other"] = {"pixel": camera(tilt)((0.4, 0.45))}
		self.seed["positions"]["part"]["checks"][0]["like"] = {"other": "other"}
		self.refused("one direct read")

	def test_a_hold_out_that_is_too_short_is_refused(self):
		"""With only the three front rows left, no hold-out that keeps six controls reaches 0.1 past the rest."""
		rows = [i for i, point in enumerate(GRID) if point[1] >= 0.65 or abs(point[1] - 0.62) < 0.001]
		extra = [(x, y) for x in (0.1, 0.5, 0.9) for y in (0.62, 0.65, 0.68)]
		self.objects |= {f"e{i}": point for i, point in enumerate(extra)}
		view = camera(0.4)
		kept = [self.seed["pages"]["second"]["controls"][i] for i in rows]
		self.seed["pages"]["second"]["controls"] = kept + [{"object": f"e{i}", "pixel": view(point)} for i, point in enumerate(extra)]
		self.refused("no controls to hold out")

	def test_too_few_controls_to_hold_any_out_is_refused(self):
		keep = [0, 6, 14, 20, 28, 34]
		self.seed["pages"]["second"]["controls"] = [self.seed["pages"]["second"]["controls"][i] for i in keep]
		self.refused("no controls to hold out")

	def test_a_held_out_control_over_the_limit_is_refused(self):
		"""One bad control of the front row is enough, on either photograph."""
		for key in ("first", "second"):
			clean = copy.deepcopy(self.seed)
			self.shift(key, [i for i, point in enumerate(GRID) if point == (0.1, 0.7)], 0.05)
			self.refused(f"{key} misses a held-out control")
			self.seed = clean

	def test_photographs_that_disagree_are_refused(self):
		"""0.025 apart passes the seed's limit as a check, but not the agreement that extrapolation needs."""
		self.seed["pages"]["second"]["reads"]["part"]["pixel"] = camera(0.4)((PART[0] + 0.025, PART[1]))
		self.refused("0.0250 apart")

	def test_a_point_inside_the_controls_is_not_extrapolated(self):
		for key, tilt in (("first", 0.2), ("second", 0.4)):
			self.seed["pages"][key]["reads"]["part"]["pixel"] = camera(tilt)((0.4, 0.45))
		with self.assertRaisesRegex(ValueError, "both photographs enclose it"):
			self.evaluate()

	def test_one_photograph_may_enclose_the_point(self):
		"""Only the other one then has a distance to prove, and the terms of agreement and two boards stay."""
		first = self.seed["pages"]["first"]
		self.objects["front"] = (0.5, 0.95)
		first["controls"].append({"object": "front", "pixel": camera(0.2)((0.5, 0.95))})
		found = self.evaluate()
		self.assertEqual({"beyond_hull": 0.0, "leave_one_out_max": 0.0}, found["extrapolation"]["pages"]["first"])
		self.assertEqual(0.05, found["extrapolation"]["pages"]["second"]["beyond_hull"])
		self.assertIn("first: 0 beyond its controls, largest leave-one-out error 0.0", register.extrapolation_figures(found["extrapolation"]))
		self.assertFalse(found["enclosed"])
		clean = copy.deepcopy(self.seed)
		self.seed["pages"]["second"]["reads"]["part"]["pixel"] = camera(0.4)((PART[0] + 0.025, PART[1]))
		self.refused("0.0250 apart")
		self.seed = copy.deepcopy(clean)
		self.shift("second", [i for i, point in enumerate(GRID) if point == (0.1, 0.7)], 0.05)
		self.refused("second misses a held-out control")
		self.seed = copy.deepcopy(clean)
		self.seed["pages"]["second"]["board"] = "board one"
		self.refused("two named, different boards")

	def test_an_enclosing_photograph_must_predict_its_own_controls(self):
		"""One bad control far from the part leaves it enclosed and in place, but the fit is not to be trusted."""
		self.objects["front"] = (0.5, 0.95)
		self.seed["pages"]["first"]["controls"].append({"object": "front", "pixel": camera(0.2)((0.5, 0.95))})
		self.assertIn("extrapolation", self.evaluate())
		self.shift("first", [GRID.index((0.1, 0.1))], 0.05)
		self.refused("first encloses it but misses a control left out of its fit")

	def test_a_point_a_hair_outside_still_owes_the_hold_out(self):
		"""The figures round its distance to 0; the claim and its wording go by the calculation, not by the rounded figure."""
		self.objects |= {"left": (0.3, 0.74999), "right": (0.7, 0.74999)}
		for key, tilt in (("first", 0.2), ("second", 0.4)):
			self.seed["pages"][key]["controls"] += [{"object": name, "pixel": camera(tilt)(self.objects[name])} for name in ("left", "right")]
		data = self.evaluate()["extrapolation"]
		for key, figures in data["pages"].items():
			self.assertEqual((0.0, 2), (figures["beyond_hull"], figures["held_out"]), key)
		self.assertEqual(2, register.extrapolation_figures(data).count("2 controls held out over"))

	def test_a_recorded_object_far_from_one_photograph_stops_the_build(self):
		"""Each photograph lies within reach of the measurement, but the second one lies too far from the table object."""
		self.objects["part"] = (PART[0], PART[1] + 0.025)
		self.seed["positions"]["part"]["checks"].append({"object": "part"})
		self.seed["pages"]["second"]["reads"]["part"]["pixel"] = camera(0.4)((PART[0], PART[1] - 0.015))
		self.assertIn("extrapolation", self.evaluate())
		geometry = {"objects": {name: {"x": x, "y": y} for name, (x, y) in self.objects.items()}}
		game = SimpleNamespace(table=SimpleNamespace(source="table"))
		with mock.patch.object(placements, "read_seeds", return_value=(geometry, self.seed)), mock.patch.object(placements, "page_source", return_value="photo"):
			with self.assertRaisesRegex(RuntimeError, "part: the recorded coordinate lies 0.0400 from second's read of it"):
				placements.positions(game, ROOT)
			self.seed["pages"]["second"]["reads"]["part"]["pixel"] = camera(0.4)(PART)
			found = placements.positions(game, ROOT)["positions"]["part"]
		self.assertEqual(("validated", 0.775), (found["status"], found["y"]))
		self.assertEqual(0.075, found["extrapolation"]["pages"]["first"]["beyond_hull"])

	def test_the_recorded_object_sets_the_distance(self):
		self.objects["part"] = (PART[0], PART[1] + 0.02)
		self.assertEqual(self.evaluate()["extrapolation"]["pages"]["first"]["beyond_hull"], 0.07)

	def test_the_note_states_every_figure(self):
		data = {"pages": {"first": {"beyond_hull": 0.05, "held_out": 5, "hold_out_distance": 0.1, "worst_held_out_error": 0.004}}, "disagreement": 0.006}
		note = placements.extrapolation_note(data)
		for value in ("0.05", "0.1", "0.004", "0.006", "5 controls"):
			self.assertIn(value, note)


if __name__ == "__main__":
	unittest.main()
