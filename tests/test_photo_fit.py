from __future__ import annotations

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import photo_fit

# A known perspective from pixels (in thousands) to table coordinates.
TRUE = (0.9, 0.05, -0.1, 0.02, 0.6, 0.03, 0.04, 0.2, 1.0)
PIXELS = [(100, 100), (1300, 150), (200, 1900), (1400, 1800), (700, 900), (400, 500), (1000, 1400)]


class PhotoFitTests(unittest.TestCase):
	def test_a_perspective_is_recovered_from_its_control_points(self):
		pairs = [(pixel, photo_fit.apply(TRUE, pixel)) for pixel in PIXELS]
		for fitted, expected in zip(photo_fit.fit(pairs), TRUE):
			self.assertAlmostEqual(expected, fitted, places=6)
		self.assertLess(max(photo_fit.leave_one_out(pairs)), 1e-6)

	def test_leave_one_out_exposes_a_misread_control(self):
		pairs = [(pixel, photo_fit.apply(TRUE, pixel)) for pixel in PIXELS]
		pairs[4] = ((760, 900), pairs[4][1])
		errors = photo_fit.leave_one_out(pairs)
		self.assertGreater(errors[4], 0.03)

	def test_a_control_may_know_only_one_coordinate(self):
		pairs = [(pixel, photo_fit.apply(TRUE, pixel)) for pixel in PIXELS]
		partial = [(pixel, (x, None) if index in (2, 6) else (None, y) if index == 3 else (x, y)) for index, (pixel, (x, y)) in enumerate(pairs)]
		for fitted, expected in zip(photo_fit.fit(partial), TRUE):
			self.assertAlmostEqual(expected, fitted, places=6)
		self.assertLess(max(photo_fit.leave_one_out(partial)), 1e-6)
		# The unknown coordinate is not missed; the known one is.
		self.assertEqual(0.0, photo_fit.miss((0.4, 9.0), (0.4, None)))
		self.assertAlmostEqual(0.2, photo_fit.miss((0.4, 9.0), (0.6, None)))
		with self.assertRaises(ValueError):
			photo_fit.fit([(pixel, (x, None)) for pixel, (x, _) in pairs])

	def test_too_few_or_collinear_controls_are_rejected(self):
		pairs = [((index * 100, index * 100), (index / 10, index / 10)) for index in range(5)]
		with self.assertRaises(ValueError):
			photo_fit.fit(pairs[:3])
		with self.assertRaises(ValueError):
			photo_fit.fit(pairs)

	def test_position_on_a_segment(self):
		position, offset = photo_fit.position_on_segment((0.5, 0.1), (0.0, 0.0), (2.0, 0.0))
		self.assertAlmostEqual(0.25, position)
		self.assertAlmostEqual(0.1, offset)

	def test_inside_follows_a_concave_outline(self):
		outline = [(0, 0), (4, 0), (4, 4), (2, 4), (2, 2), (0, 2)]
		self.assertTrue(photo_fit.inside((1, 1), outline))
		self.assertTrue(photo_fit.inside((3, 3), outline))
		self.assertFalse(photo_fit.inside((1, 3), outline))

	def test_convex_hull_drops_inner_points(self):
		hull = photo_fit.convex_hull([(0, 0), (2, 0), (1, 1), (2, 2), (0, 2), (1, 0)])
		self.assertEqual([(0, 0), (0, 2), (2, 0), (2, 2)], sorted(hull))
		self.assertTrue(photo_fit.inside((1, 1), hull))


if __name__ == "__main__":
	unittest.main()
