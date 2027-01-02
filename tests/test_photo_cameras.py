from __future__ import annotations

import copy
import math
import sys
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402

SIZE = (3000, 2250)
FOCAL = 0.75
SHAPE = (1000.0, 2000.0)
FLAT = [(x, y) for x in (0.05, 0.35, 0.65, 0.95) for y in (0.05, 0.3, 0.6, 0.9)]
# A part 250 above the playfield; the tool counts z downwards.
PART = [300.0, 400.0, -250.0]
# Two views almost square on to the playfield; the places are in thousands.
POSES = ([0.08, 0.02, 0.01, -0.5, -0.7, 2.6], [-0.06, 0.05, -0.02, -0.45, -1.4, 2.5])


def controls(camera: list[float], shape: tuple[float, float], noise: float = 0.0) -> list[tuple[tuple[float, float], list[float]]]:
	"""Pixels of points on the real playfield, paired with where a playfield of ``shape`` would have them."""
	pairs = []
	for index, (x, y) in enumerate(FLAT):
		u, v = photo_cameras.image_of(camera, SIZE, [x * SHAPE[0], y * SHAPE[1], 0.0])
		pairs.append(((u + noise * math.sin(7 * index), v + noise * math.cos(5 * index)), [x * shape[0], y * shape[1], 0.0]))
	return pairs


class PhotoCamerasTests(unittest.TestCase):
	def setUp(self) -> None:
		self.cameras = [[FOCAL * max(SIZE) / 1000, 0.0, *pose] for pose in POSES]
		self.reads = [photo_cameras.image_of(camera, SIZE, PART) for camera in self.cameras]

	def place(self, shape: tuple[float, float], focal: float, noise: float = 0.0) -> tuple[list[float], list[list[float]]]:
		solved = [photo_cameras.solve_camera(camera, SIZE, controls(camera, shape, noise), focal) for camera in self.cameras]
		found, _ = photo_cameras.locate([(camera, SIZE, read) for camera, read in zip(solved, self.reads)], shape)
		return found, solved

	def test_a_given_focal_length_is_kept_and_finds_the_part(self) -> None:
		found, solved = self.place(SHAPE, FOCAL)
		for camera in solved:
			self.assertEqual([FOCAL * max(SIZE) / 1000, 0.0], camera[:2])
		self.assertLess(math.dist(found[:2], (0.3, 0.2)), 0.001)
		self.assertAlmostEqual(-PART[2], found[2], delta=1.0)

	def test_a_start_that_runs_away_is_passed_over(self) -> None:
		views = [(camera, SIZE, read) for camera, read in zip(self.cameras, self.reads)]
		solve, calls = photo_cameras.least_squares, []

		def first_fails(*arguments: object) -> list[float]:
			calls.append(arguments)
			if len(calls) == 1:
				raise ValueError("degenerate camera system")
			return solve(*arguments)

		with mock.patch.object(photo_cameras, "least_squares", first_fails):
			found, _ = photo_cameras.locate(views, SHAPE)
		self.assertLess(math.dist(found[:2], (0.3, 0.2)), 0.001)
		with mock.patch.object(photo_cameras, "least_squares", side_effect=ValueError("degenerate camera system")), self.assertRaises(ValueError):
			photo_cameras.locate(views, SHAPE)

	def test_views_square_on_need_the_focal_length(self) -> None:
		# Reads three pixels off leave the focal length of such views open; the fixed one stays near the truth.
		free = [photo_cameras.solve_camera(camera, SIZE, controls(camera, SHAPE, 3.0)) for camera in self.cameras]
		found, _ = self.place(SHAPE, FOCAL, noise=3.0)
		self.assertGreater(max(abs(camera[0] / (max(SIZE) / 1000) - FOCAL) for camera in free), 0.02)
		self.assertLess(math.dist(found[:2], (0.3, 0.2)), 0.01)

	def test_a_stretched_playfield_misplaces_a_raised_part(self) -> None:
		found, _ = self.place((SHAPE[0] * 1.075, SHAPE[1]), FOCAL)
		self.assertGreater(math.dist(found[:2], (0.3, 0.2)), 0.01)

	def levels_seed(self, height: float) -> tuple[dict, dict[str, tuple[float, float]]]:
		"""Two views of the flat points and of six points on a level 80 below them, which the seed puts at ``height``."""
		sunken = [(x, y) for x in (0.3, 0.5, 0.7) for y in (0.35, 0.65)]
		objects = {**{f"flat-{i}": point for i, point in enumerate(FLAT)}, **{f"low-{i}": point for i, point in enumerate(sunken)}}
		photos = {}
		for number, camera in enumerate(self.cameras):
			reads = {name: list(photo_cameras.image_of(camera, SIZE, [x * SHAPE[0], y * SHAPE[1], 80.0 if name.startswith("low") else 0.0])) for name, (x, y) in objects.items()}
			photos[f"view-{number}"] = {
				"image": {"sha256": str(number + 1) * 64, "width": SIZE[0], "height": SIZE[1]}, "start": camera, "controls": {name: name for name in objects},
				"levels": {name: "lower" for name in objects if name.startswith("low")}, "reads": {**reads, "part": list(self.reads[number])},
			}
		seed = {"format": photo_cameras.FORMAT, "bounds": list(SHAPE), "limit": 0.02, "pixel_limit": 5, "levels": {"lower": height}, "photos": photos,
			"parts": {"part": {"reads": {key: "part" for key in photos}}}}
		return seed, objects

	def test_controls_on_a_sunken_level_carry_its_height(self) -> None:
		seed, objects = self.levels_seed(-80.0)
		part = photo_cameras.evaluate(seed, objects)["parts"]["part"]
		self.assertLess(math.dist((part["x"], part["y"]), (0.3, 0.2)), 0.002)
		seed, objects = self.levels_seed(-40.0)
		with self.assertRaisesRegex(ValueError, "a control lies|reads disagree"):
			photo_cameras.evaluate(seed, objects)

	def test_a_camera_needs_its_controls_on_the_playfield(self) -> None:
		seed, objects = self.levels_seed(-80.0)
		seed["photos"]["view-0"]["levels"].update({f"flat-{i}": "lower" for i in range(11)})
		with self.assertRaisesRegex(ValueError, "at least"):
			photo_cameras.evaluate(seed, objects)

	def test_the_worst_case_covers_reads_and_lenses(self) -> None:
		seed, objects = self.levels_seed(-80.0)
		def second(shifts: tuple[tuple[float, float], ...]) -> dict:
			for photo, (across, down) in zip(seed["photos"].values(), shifts):
				u, v = photo["reads"]["part"]
				photo["second_reads"] = {"part": [u + across, v + down]}
			return photo_camera_stability.evaluate(seed, objects)["part"]
		still, moved = second(((0, 0), (0, 0))), second(((4, 0), (0, -3)))
		self.assertEqual((1.0, 4.0), (still["read_error_pixels"], moved["read_error_pixels"]))
		self.assertLess(still["mixed"], still["worst"])
		self.assertLess(still["worst"], moved["worst"])
		self.assertLess(moved["mixed"], moved["worst"])
		self.assertLessEqual(moved["lowest"], still["lowest"])
		self.assertGreaterEqual(moved["highest"], still["highest"])
		# Reads that are really off by this much stay inside the worst case.
		place = photo_cameras.evaluate(seed, objects)["parts"]["part"]
		for steps in (((4, 0), (0, 4)), ((0, -4), (-4, 0)), ((-4, 0), (4, 0)), ((0, 4), (0, -4))):
			views = [(camera, SIZE, [value + move for value, move in zip(read, step)]) for camera, read, step in zip(self.cameras, self.reads, steps)]
			found, _ = photo_cameras.locate(views, SHAPE)
			self.assertLessEqual(math.dist(found[:2], (place["x"], place["y"])), moved["worst"] + 0.001)

	def test_the_worst_case_needs_a_second_reader(self) -> None:
		seed, objects = self.levels_seed(-80.0)
		with self.assertRaisesRegex(ValueError, "second reader has not read"):
			photo_camera_stability.evaluate(seed, objects)


class StabilityTests(unittest.TestCase):
	"""Four views of one playfield from four sides, with parts that a camera seed can describe in every way."""

	POINTS = {"post": [300.0, 400.0, -250.0], "left": [450.0, 700.0, -120.0], "right": [650.0, 760.0, -140.0], "dome": [500.0, 20.0, -200.0], "low": [380.0, 500.0, -250.0]}
	VIEWS = {
		"a": [2.25, 0.0, 0.08, 0.02, 0.01, -0.5, -0.7, 2.6], "b": [2.25, 0.0, -0.5, 0.05, -0.02, -0.45, -0.9, 2.8],
		"c": [2.25, 0.0, -0.2, 0.3, 0.05, -0.6, -0.8, 2.9], "d": [2.25, 0.0, -0.4, -0.3, -0.05, -0.4, -0.9, 2.7],
	}

	def seed(self, parts: dict[str, dict], shift: float = 2.0) -> tuple[dict, dict[str, tuple[float, float]]]:
		objects = {f"flat-{i}": point for i, point in enumerate(FLAT)}
		photos = {}
		for number, (key, camera) in enumerate(self.VIEWS.items()):
			flat = {name: photo_cameras.image_of(camera, SIZE, [x * SHAPE[0], y * SHAPE[1], 0.0]) for name, (x, y) in objects.items()}
			# Reads a little off, so that the lens is not known exactly.
			reads = {name: [u + math.sin(7 * i + number), v + math.cos(5 * i + number)] for i, (name, (u, v)) in enumerate(flat.items())}
			seen = {name: list(photo_cameras.image_of(camera, SIZE, point)) for name, point in self.POINTS.items()}
			photos[key] = {
				"image": {"sha256": str(number + 1) * 64, "width": SIZE[0], "height": SIZE[1]}, "start": camera, "controls": {name: name for name in objects},
				"reads": {**reads, **seen}, "second_reads": {name: [u + shift, v] for name, (u, v) in seen.items()},
			}
		seed = {"format": photo_cameras.FORMAT, "bounds": list(SHAPE), "limit": 0.03, "pixel_limit": 8, "photos": photos, "parts": parts}
		return seed, objects

	@staticmethod
	def on(photos: str, read: str) -> dict[str, str]:
		return {key: read for key in photos}

	def moved(self, seed: dict, objects: dict, name: str, moves: dict[tuple[str, str], tuple[float, float]]) -> tuple[float, float]:
		"""The part's place from ``photo_cameras`` itself with some reads moved."""
		altered = copy.deepcopy(seed)
		for (key, read), (across, down) in moves.items():
			u, v = altered["photos"][key]["reads"][read]
			altered["photos"][key]["reads"][read] = [u + across, v + down]
		found = photo_cameras.evaluate(altered, objects)["parts"][name]
		return found["x"], found.get("located_y", found["y"])

	def test_two_ends_move_as_their_middle(self) -> None:
		seed, objects = self.seed({"wire": {"ends": [self.on("ab", "left"), self.on("ab", "right")]}})
		result = photo_camera_stability.evaluate(seed, objects)
		place = self.moved(seed, objects, "wire", {})
		for down in (2, -2):
			there = self.moved(seed, objects, "wire", {(key, read): (0, down) for key in "ab" for read in ("left", "right")})
			self.assertLessEqual(math.dist(there, place), result["wire"]["worst"] + 0.001)
		self.assertGreaterEqual(result["wire"]["worst"], result["wire"]["mixed"])
		self.assertGreater(result["wire"]["mixed"], 0)

	def test_a_panel_part_is_measured_along_the_panel_and_in_depth(self) -> None:
		seed, objects = self.seed({"dome": {"reads": self.on("abc", "dome"), "panel": True}})
		dome = photo_camera_stability.evaluate(seed, objects)["dome"]
		self.assertLessEqual(dome["worst_along"], dome["worst"])
		self.assertLessEqual(dome["mixed_along"], dome["worst_along"])
		located = photo_cameras.evaluate(seed, objects)["parts"]["dome"]["located_y"]
		low, high = dome["depth"]
		self.assertLess(low, located)
		self.assertGreater(high, located)

	def test_two_sources_that_agree_are_both_moved(self) -> None:
		seed, objects = self.seed({"one": {"reads": self.on("ab", "post")}, "two": {"reads": self.on("cd", "post"), "agrees_with": "one"}})
		result = photo_camera_stability.evaluate(seed, objects)
		self.assertGreater(result["two"]["apart_worst"], max(result["one"]["worst"], result["two"]["worst"]))
		self.assertGreaterEqual(result["two"]["apart_worst"], result["two"]["apart_mixed"])
		self.assertNotIn("apart_worst", result["one"])
		alone = photo_camera_stability.evaluate({**seed, "parts": {"two": {"reads": self.on("cd", "post")}}}, objects)["two"]
		self.assertEqual({key: result["two"][key] for key in ("worst", "mixed")}, {key: alone[key] for key in ("worst", "mixed")})
		moves = {("a", "post"): (0, 2), ("b", "post"): (0, -2)}
		apart = math.dist(self.moved(seed, objects, "one", moves), self.moved(seed, objects, "two", {("c", "post"): (0, -2), ("d", "post"): (0, 2)}))
		self.assertLessEqual(apart, result["two"]["apart_worst"] + 0.001)

	def test_a_borrowed_height_carries_its_error(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("ab", "post")}, "low": {"reads": {"b": "low"}, "level_with": "post"}})
		result = photo_camera_stability.evaluate(seed, objects)
		self.assertAlmostEqual(result["post"]["highest"], result["low"]["highest"], delta=1)
		there = self.moved(seed, objects, "low", {("a", "post"): (0, 2), ("b", "post"): (0, -2), ("b", "low"): (0, 2)})
		self.assertLessEqual(math.dist(there, self.moved(seed, objects, "low", {})), result["low"]["worst"] + 0.001)
		alone = photo_camera_stability._Seed(seed, objects, False, "change")
		_, moves = alone.place("low", alone.best("low"), alone.start("low"))
		self.assertEqual({"post", "low"}, {owner for owner, *_ in moves})

	def test_a_given_focal_length_is_changed_as_well(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("ab", "post")}})
		for key in "ab":
			seed["photos"][key]["focal"] = FOCAL
		tried = photo_camera_stability.lenses(seed["photos"]["a"], {}, SHAPE, objects)
		self.assertEqual([FOCAL * 3, 0.0], tried[0][:2])
		self.assertEqual([1.0, 0.95, 1.05] * 2, [round(camera[0] / FOCAL / 3, 6) for camera in tried])
		self.assertTrue(all(camera[1] for camera in tried[3:]))
		self.assertGreater(photo_camera_stability.evaluate(seed, objects)["post"]["worst"], 0.002)

	def test_photographs_of_one_camera_share_its_lens(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("abc", "post")}})
		def measured() -> float:
			"""How far off the part is with the best lenses."""
			part = photo_camera_stability.measure(seed, objects, ["post"])["post"]
			return math.dist((part["x"], part["y"]), (0.3, 0.2))
		own = measured()
		for key in "abc":
			seed["photos"][key]["camera"] = "one"
		for state in photo_camera_stability.shared_lenses({key: seed["photos"][key] for key in "abc"}, {}, SHAPE, objects):
			self.assertEqual(1, len({(round(camera[0], 9), round(camera[1], 9)) for camera in state.values()}))
		self.assertLess(measured(), own)

	def test_lenses_changed_together_move_a_part_no_farther_than_each_by_itself(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("abcd", "post")}})
		own, same = (photo_camera_stability._Seed(seed, objects, together, "change").reach("post") for together in (False, True))
		for kind in ("worst", "mixed"):
			wide, narrow = getattr(own, kind), getattr(same, kind)
			self.assertTrue(all(narrow[direction] <= wide[direction] for direction in wide))
			self.assertTrue(any(narrow[direction] < wide[direction] - 1e-5 for direction in wide))

	def test_the_controls_can_bound_the_lens(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("ab", "post")}})
		photo = seed["photos"]["b"]
		controls = photo_camera_stability._controls(photo, {}, SHAPE, objects)
		residual = lambda camera: math.sqrt(photo_camera_stability._squares(photo_camera_stability._misses(camera, SIZE, controls)))  # noqa: E731
		tried = photo_camera_stability.lenses(photo, {}, SHAPE, objects, "controls")
		self.assertGreater(len(tried), 1)
		for camera in tried:
			self.assertLessEqual(residual(camera), 1.1 * residual(tried[0]) + 1e-6)
		found = photo_camera_stability.lens_ranges(seed, objects)["b"]
		self.assertEqual(["controls", "controls"], found["ended_by"])
		self.assertLess(found["shortest"], FOCAL)
		self.assertGreater(found["longest"], FOCAL)
		with self.assertRaisesRegex(ValueError, "unknown lens range"):
			photo_camera_stability.lenses(photo, {}, SHAPE, objects, "any")

	def test_a_range_that_the_controls_leave_open_goes_to_the_edge(self) -> None:
		"""A view square on cannot tell the focal length from the distance."""
		seed, objects = self.seed({"post": {"reads": self.on("ab", "post")}})
		square = [2.25, 0.0, 0.0, 0.0, 0.0, -0.5, -1.0, 2.8]
		photo = seed["photos"]["a"]
		photo["start"] = square
		for i, (name, (x, y)) in enumerate(objects.items()):
			u, v = photo_cameras.image_of(square, SIZE, [x * SHAPE[0], y * SHAPE[1], 0.0])
			photo["reads"][name] = [u + 3 * math.sin(7 * i), v + 3 * math.cos(5 * i)]
		found = photo_camera_stability.lens_ranges(seed, objects)["a"]
		self.assertEqual("edge", found["ended_by"][1])
		self.assertEqual(photo_camera_stability.ORDINARY_LENSES[1], found["longest"])
		self.assertGreaterEqual(found["shortest"], photo_camera_stability.ORDINARY_LENSES[0])
		self.assertIn("but for the long end of `a`: there", photo_camera_stability.describe_ranges({"a": {**found, "ended_by": ["controls", "edge"]}}))
		self.assertTrue(photo_camera_stability.describe_ranges({"a": {**found, "ended_by": ["controls", "controls"]}}).endswith("grown by 10 %."))

	def test_a_lens_that_no_camera_has_is_not_the_best_one(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("ab", "post")}})
		photo = seed["photos"]["a"]
		with mock.patch.object(photo_cameras, "ORDINARY_LENSES", (0.8, 3.0)), mock.patch.object(photo_camera_stability, "ORDINARY_LENSES", (0.8, 3.0)):
			tried = photo_camera_stability.lenses(photo, {}, SHAPE, objects, "controls")
		self.assertAlmostEqual(0.8 * 3, tried[0][0], delta=0.002)
		self.assertGreaterEqual(min(camera[0] for camera in tried), 0.8 * 3 - 1e-9)

	def test_a_given_focal_length_that_the_controls_contradict_is_refused(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("ab", "post")}})
		seed["photos"]["a"]["focal"] = FOCAL
		photo_camera_stability.lens_ranges(seed, objects)
		seed["photos"]["a"]["focal"] = FOCAL * 1.6
		for measured in (photo_camera_stability.lens_ranges, lambda *given: photo_camera_stability.measure(*given, ["post"])):
			with self.assertRaisesRegex(ValueError, "^a: the controls contradict the given focal length"):
				measured(seed, objects)

	def test_every_change_of_a_photograph_is_fitted_again(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("ab", "post")}})
		photo = seed["photos"]["a"]
		solve, fits = photo_cameras.least_squares, []

		def counted(*given: object) -> list[float]:
			fits.append(1)
			return solve(*given)

		def tried(photo: dict, objects: dict, lens_range: str = "change", bounds: tuple[float, float] = SHAPE) -> tuple[list[list[float]], int]:
			del fits[:]
			return photo_camera_stability.lenses(photo, {}, bounds, objects, lens_range), len(fits)
		with mock.patch.object(photo_cameras, "least_squares", counted):
			first, times = tried(photo, objects)
			self.assertGreater(times, 0)
			self.assertEqual((first, 0), tried(copy.deepcopy(photo), dict(objects)))
			# What a caller does with the cameras stays with the caller.
			kept = copy.deepcopy(first)
			first[0][0] = 99.0
			first.pop()
			self.assertEqual((kept, 0), tried(photo, objects))
			name = next(iter(objects))
			read, place, start = photo["reads"][name], objects[name], photo["start"]
			changes = {
				"a read": ({**photo, "reads": {**photo["reads"], name: [read[0] + 0.5, read[1]]}}, objects),
				"a control's place": (photo, {**objects, name: (place[0] + 1e-4, place[1])}),
				"a focal length": ({**photo, "focal": FOCAL}, objects),
				"the range": (photo, objects, "controls"),
				"the bounds": (photo, objects, "change", (SHAPE[0] + 1, SHAPE[1])),
			}
			for label, change in changes.items():
				with self.subTest(label):
					found, times = tried(*change)
					self.assertGreater(times, 0)
					self.assertNotEqual(kept, found)
			self.assertGreater(tried({**photo, "start": [start[0] * 1.001, *start[1:]]}, objects)[1], 0)
			with mock.patch.object(photo_camera_stability, "FOCAL_CHANGE", 0.1):
				found, times = tried(photo, objects)
			self.assertGreater(times, 0)
			self.assertNotEqual(kept, found)
		# A replaced solver is asked, whatever is remembered.
		with mock.patch.object(photo_cameras, "least_squares", side_effect=ValueError("asked")), self.assertRaisesRegex(ValueError, "asked"):
			photo_camera_stability.lenses(photo, {}, SHAPE, objects)

	def test_every_change_of_photographs_of_one_camera_is_fitted_again(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("abc", "post")}})
		photos = {key: {**seed["photos"][key], "camera": "one"} for key in "abc"}
		raised = next(iter(photos["b"]["controls"]))
		photos["b"]["levels"] = {raised: "flat"}
		solve, fits = photo_cameras.least_squares, []

		def counted(*given: object) -> list[float]:
			fits.append(1)
			return solve(*given)

		def tried(photos: dict, objects: dict, lens_range: str = "change", bounds: tuple[float, float] = SHAPE, levels: dict[str, float] = {"flat": 0.0}) -> tuple[list[dict[str, list[float]]], int]:
			del fits[:]
			return photo_camera_stability.shared_lenses(photos, levels, bounds, objects, lens_range), len(fits)
		with mock.patch.object(photo_cameras, "least_squares", counted):
			first, times = tried(photos, objects)
			self.assertGreater(times, 0)
			self.assertEqual((first, 0), tried(copy.deepcopy(photos), dict(objects)))
			# What a caller does with the cameras stays with the caller.
			kept = copy.deepcopy(first)
			first[0]["a"][0] = 99.0
			first.pop()
			self.assertEqual((kept, 0), tried(photos, objects))
			photo, name = photos["b"], next(iter(objects))
			read, place, start = photo["reads"][name], objects[name], photo["start"]
			changes = {
				"a read": ({**photos, "b": {**photo, "reads": {**photo["reads"], name: [read[0] + 0.5, read[1]]}}}, objects),
				"a control's place": (photos, {**objects, name: (place[0] + 1e-4, place[1])}),
				"a photograph less": ({key: photos[key] for key in "ab"}, objects),
				"the size of a picture": ({**photos, "b": {**photo, "image": {**photo["image"], "width": photo["image"]["width"] + 2}}}, objects),
				"a control's level": (photos, objects, "change", SHAPE, {"flat": 5.0}),
				"the range": (photos, objects, "controls"),
				"the bounds": (photos, objects, "change", (SHAPE[0] + 1, SHAPE[1])),
			}
			for label, change in changes.items():
				with self.subTest(label):
					found, times = tried(*change)
					self.assertGreater(times, 0)
					self.assertNotEqual(kept, found)
			self.assertGreater(tried({**photos, "b": {**photo, "start": [start[0] * 1.001, *start[1:]]}}, objects)[1], 0)
			self.assertGreater(tried({key: photos[key] for key in "acb"}, objects)[1], 0)
			with mock.patch.object(photo_camera_stability, "FOCAL_CHANGE", 0.1):
				found, times = tried(photos, objects)
			self.assertGreater(times, 0)
			self.assertNotEqual(kept, found)
		# A replaced solver is asked, whatever is remembered.
		with mock.patch.object(photo_cameras, "least_squares", side_effect=ValueError("asked")), self.assertRaisesRegex(ValueError, "asked"):
			photo_camera_stability.shared_lenses(photos, {"flat": 0.0}, SHAPE, objects)
		# A given focal length is refused, whatever is remembered.
		with self.assertRaisesRegex(ValueError, "fitted, not given"):
			photo_camera_stability.shared_lenses({**photos, "b": {**photo, "focal": FOCAL}}, {}, SHAPE, objects)

	def test_points_left_out_are_never_the_farthest(self) -> None:
		"""Mixtures of moves, as ``reach`` has them, and points on a line, on a circle and in one place."""
		moves = [(0.01 * math.cos(3 * i), 0.01 * math.sin(5 * i)) for i in range(8)]
		mixtures = [(0.4 + sum(move[0] for i, move in enumerate(moves) if taken >> i & 1), 0.6 + sum(move[1] for i, move in enumerate(moves) if taken >> i & 1)) for taken in range(256)]
		circle = [(0.5 + 0.1 * math.cos(i / 20), 0.5 + 0.1 * math.sin(i / 20)) for i in range(126)]
		line = [(0.001 * i, 0.002 * i) for i in range(100)]
		for points in (mixtures, circle, circle + mixtures, line, [(0.5, 0.5)] * 100, mixtures[:10]):
			outer = photo_camera_stability._outer(points)
			for u, v in photo_camera_stability.FINE_DIRECTIONS:
				farthest = max(a * u + b * v for a, b in points)
				self.assertEqual(farthest, max(a * u + b * v for a, b in outer))
				self.assertEqual(farthest, photo_camera_stability._farthest(tuple(zip(*outer)), u, v))
		self.assertLess(len(photo_camera_stability._outer(mixtures)), 64)
		self.assertEqual(circle, photo_camera_stability._outer(circle))

	def test_misses_are_the_distances_from_the_images(self) -> None:
		"""The turned points are kept only for the directions they were turned to."""
		pairs = [((100.0 * i, 50.0 * i), [x * SHAPE[0], y * SHAPE[1], -3.0 * i]) for i, (x, y) in enumerate(FLAT)]
		misses = photo_cameras.misses_of(SIZE, pairs)
		lenses = ((2.25, 0.0), (2.5, 0.03))
		turns = [[0.01 * i, 0.02, -0.01 * i] for i in range(12)] + [[0.0, 0.0, 0.0]]
		for turn in turns + turns[:3]:
			for lens in lenses:
				camera = [*lens, *turn, -0.5, -0.7, 2.6]
				expected = [seen - read for pixel, point in pairs for seen, read in zip(photo_cameras.image_of(camera, SIZE, point), pixel)]
				self.assertEqual(expected, misses(camera))

	def test_a_fit_that_has_not_converged_is_refused(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("ab", "post")}})
		full = photo_cameras.least_squares

		def early(residuals, start, steps):
			"""Stops a third of the way, as a fit does whose steps are too short for a value that the others hide."""
			end = full(residuals, start, steps)
			return [a + (b - a) / 3 for a, b in zip(start, end)]
		with mock.patch.object(photo_cameras, "least_squares", early), self.assertRaisesRegex(ValueError, "does not converge"):
			photo_camera_stability.lenses(seed["photos"]["a"], {}, SHAPE, objects)

	def test_many_photographs_add_their_moves(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("abc", "post")}})
		exact = photo_camera_stability.evaluate(seed, objects)["post"]
		with mock.patch.object(photo_camera_stability, "COMBINATIONS", 1):
			added = photo_camera_stability.evaluate(seed, objects)["post"]
			self.assertIsNone(photo_camera_stability._Seed(seed, objects, False, "change").reach("post").points)
		for kind in ("worst", "mixed"):
			self.assertAlmostEqual(exact[kind], added[kind], delta=0.0015)
		for kind in ("lowest", "highest"):
			self.assertAlmostEqual(exact[kind], added[kind], delta=2)

	def test_parts_read_once_move_by_a_pixel(self) -> None:
		seed, objects = self.seed({"post": {"reads": self.on("abc", "post")}, "wire": {"ends": [self.on("ab", "left"), self.on("ab", "right")]}}, shift=4.0)
		twice = photo_camera_stability.spreads(seed, objects)
		self.assertEqual(set(seed["photos"]), set(twice["lenses"]))
		self.assertEqual({"post": True, "wire": True}, {name: part["read_twice"] for name, part in twice["parts"].items()})
		del seed["photos"]["a"]["second_reads"]["post"]
		once = photo_camera_stability.spreads(seed, objects)["parts"]
		self.assertEqual({"post": False, "wire": True}, {name: part["read_twice"] for name, part in once.items()})
		self.assertEqual(twice["parts"]["wire"], once["wire"])
		for photo in seed["photos"].values():
			photo["second_reads"].pop("post", None)
		alone = photo_camera_stability.spreads(seed, objects)["parts"]["post"]
		self.assertEqual(1, alone["read_error_pixels"])
		self.assertLess(alone["worst"], twice["parts"]["post"]["worst"])

	def test_a_panel_may_stand_in_front_of_the_rear_edge(self) -> None:
		seed, objects = self.seed({"dome": {"reads": self.on("abc", "low"), "panel": 0.24}})
		dome = photo_cameras.evaluate(seed, objects)["parts"]["dome"]
		self.assertEqual(0.24, dome["y"])
		self.assertAlmostEqual(0.25, dome["located_y"], delta=0.005)
		seed["parts"]["dome"]["panel"] = 0.2
		with self.assertRaisesRegex(ValueError, "does not lie on the back panel"):
			photo_cameras.evaluate(seed, objects)

	def test_a_part_that_photo_cameras_refuses_can_still_be_measured(self) -> None:
		seed, objects = self.seed({"dome": {"reads": self.on("abc", "low"), "panel": True}})
		with self.assertRaisesRegex(ValueError, "does not lie on the back panel"):
			photo_camera_stability.evaluate(seed, objects)
		dome = photo_camera_stability.measure(seed, objects, ["dome"])["dome"]
		self.assertLess(math.dist((dome["x"], dome["y"]), (0.38, 0.25)), 0.005)
		self.assertGreater(dome["depth"][0], photo_cameras.PANEL_DEPTH)


if __name__ == "__main__":
	unittest.main()
