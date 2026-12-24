from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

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

	def test_views_square_on_need_the_focal_length(self) -> None:
		# Reads three pixels off leave the focal length of such views open; the fixed one stays near the truth.
		free = [photo_cameras.solve_camera(camera, SIZE, controls(camera, SHAPE, 3.0)) for camera in self.cameras]
		found, _ = self.place(SHAPE, FOCAL, noise=3.0)
		self.assertGreater(max(abs(camera[0] / (max(SIZE) / 1000) - FOCAL) for camera in free), 0.02)
		self.assertLess(math.dist(found[:2], (0.3, 0.2)), 0.01)

	def test_a_stretched_playfield_misplaces_a_raised_part(self) -> None:
		found, _ = self.place((SHAPE[0] * 1.075, SHAPE[1]), FOCAL)
		self.assertGreater(math.dist(found[:2], (0.3, 0.2)), 0.01)


if __name__ == "__main__":
	unittest.main()
