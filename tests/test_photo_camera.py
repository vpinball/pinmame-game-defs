from __future__ import annotations

import sys
import unittest
from math import cos, radians, sin
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import photo_camera  # noqa: E402

SIZE = (2000, 1500)
FLAT = [(2.0, 10.0), (18.0, 9.0), (4.0, 24.0), (16.0, 26.0), (9.0, 15.0), (12.0, 33.0), (6.0, 30.0)]


def shown(point: tuple[float, float, float], centre: tuple[float, float, float], tilt: float, turn: float, focal: float = 2400.0) -> tuple[float, float]:
	"""Pixel of a point (height counted upwards) for a camera above the board that looks rearwards and down."""
	x, y, z = point[0] - centre[0], point[1] - centre[1], point[2] - centre[2]
	a, b = radians(turn), radians(tilt)
	right = cos(a) * x + sin(a) * y
	ahead = sin(a) * x - cos(a) * y
	depth = cos(b) * ahead - sin(b) * z
	up = sin(b) * ahead + cos(b) * z
	return SIZE[0] / 2 + focal * right / depth, SIZE[1] / 2 - focal * up / depth


class PhotoCameraTests(unittest.TestCase):
	def setUp(self) -> None:
		self.poses = (((10.0, 50.0, 36.0), 50.0, 0.0), ((30.0, 36.0, 24.0), 42.0, -45.0), ((-8.0, 40.0, 26.0), 45.0, 35.0))
		self.views = [photo_camera.camera([(shown((*point, 0.0), *pose), point) for point in FLAT], SIZE) for pose in self.poses]

	def test_photographs_give_the_place_and_height_of_a_raised_part(self) -> None:
		for view, (centre, _, _) in zip(self.views, self.poses):
			self.assertLess(view.residual, 0.01)
			self.assertAlmostEqual(2400.0, view.focal, delta=1.0)
			self.assertAlmostEqual(centre[0], view.centre[0], delta=0.05)
		part = (9.7, 8.5, 4.0)
		found, gap = photo_camera.locate([(view, shown(part, *pose)) for view, pose in zip(self.views, self.poses)])
		for expected, value in zip(part, found):
			self.assertAlmostEqual(expected, value, delta=0.02)
		self.assertLess(gap, 0.02)

	def test_three_photographs_agree_and_show_a_wrong_read(self) -> None:
		part = (9.7, 8.5, 4.0)
		sights = [(view, shown(part, *pose)) for view, pose in zip(self.views, self.poses)]
		found, gap = photo_camera.locate(sights)
		for expected, value in zip(part, found):
			self.assertAlmostEqual(expected, value, delta=0.02)
		view, (u, v) = sights[2]
		_, off = photo_camera.locate([*sights[:2], (view, (u + 60, v))])
		self.assertLess(gap, 0.02)
		self.assertGreater(off, 0.2)

	def test_reads_of_different_parts_leave_a_gap(self) -> None:
		_, gap = photo_camera.locate([(self.views[0], shown((9.7, 8.5, 4.0), *self.poses[0])), (self.views[1], shown((9.7, 8.5, 7.0), *self.poses[1]))])
		self.assertGreater(gap, 0.25)

	def test_a_moved_control_gives_another_camera(self) -> None:
		pairs = [(list(shown((*point, 0.0), *self.poses[0])), list(point)) for point in FLAT]
		first = photo_camera.camera(pairs, SIZE)
		self.assertEqual(first, photo_camera.camera(pairs, SIZE))
		self.assertEqual(SIZE, first.size)
		pairs[3][0][0] += 2
		moved = photo_camera.camera(pairs, SIZE)
		self.assertGreater(moved.residual, first.residual + 0.1)
		pairs[3][1][1] += 0.1
		self.assertNotEqual(moved, photo_camera.camera(pairs, SIZE))
		self.assertNotEqual(first.rows, photo_camera.camera([*pairs[:3], *pairs[4:]], SIZE).rows)
		self.assertNotEqual(first.focal, photo_camera.camera([(shown((*point, 0.0), *self.poses[0]), point) for point in FLAT], (SIZE[0] + 40, SIZE[1])).focal)

	def test_too_few_controls_and_unusable_views_are_refused(self) -> None:
		with self.assertRaises(ValueError):
			photo_camera.camera([(shown((*point, 0.0), *self.poses[0]), point) for point in FLAT[:5]], SIZE)
		pixel = shown((9.7, 8.5, 4.0), *self.poses[0])
		with self.assertRaisesRegex(ValueError, "at least two"):
			photo_camera.locate([(self.views[0], pixel)])
		with self.assertRaisesRegex(ValueError, "same line"):
			photo_camera.locate([(self.views[0], pixel), (self.views[0], pixel)])
		# Each picture's far edge, on the side away from the other camera: the lines part in front of the cameras.
		with self.assertRaisesRegex(ValueError, "behind a camera"):
			photo_camera.locate([(self.views[0], (0.0, 100.0)), (self.views[1], (SIZE[0], 100.0))])


if __name__ == "__main__":
	unittest.main()
