"""How far a part that photographs place moves with the lens that the camera fits assume and with the error of its reads.

A camera fitted to points of the flat board says little about parts that stand high above it. So every camera is fitted
several times: with its own focal length, with that length made shorter and longer, and with lens distortion. The part is
located with each lens, always the same one for all photographs. ``read_error`` is the largest distance between two
readers' reads of the part on one photograph, at least one pixel. All reads move by it at once, in the directions that
shift the part most; ``mixed_reads`` instead takes every mixture of the two readers' reads.
"""

from __future__ import annotations

import itertools
import math
from typing import Any

import photo_cameras

FACTORS = (0.95, 0.97, 1.03, 1.05)
LENSES = ("own focal length", "with distortion", *(f"focal length x {factor}" for factor in FACTORS))

Point = tuple[float, float]
Camera = tuple[list[float], Point]


def cameras(photo: dict[str, Any]) -> dict[str, Camera]:
	"""One camera per lens. ``photo`` has ``size``, ``start``, ``focal`` and ``controls``, pairs of a pixel and a point in table units."""
	size, controls, focal = photo["size"], photo["controls"], photo["focal"]
	if len(controls) < photo_cameras.MIN_CONTROLS:
		raise ValueError(f"a camera needs at least {photo_cameras.MIN_CONTROLS} controls")
	own = photo_cameras.solve_camera(photo["start"], size, controls, focal)
	solved = [own, photo_cameras.solve_camera(own, size, controls), *(photo_cameras.solve_camera(own, size, controls, focal * factor) for factor in FACTORS)]
	return {lens: (camera, size) for lens, camera in zip(LENSES, solved, strict=True)}


def _solve(views: list[tuple[list[float], Point, Point]], bounds: Point, start: list[float]) -> tuple[list[float], float]:
	def residuals(point: list[float]) -> list[float]:
		return [seen - read for camera, size, pixel in views for seen, read in zip(photo_cameras.image_of(camera, size, point), pixel)]

	point = photo_cameras.least_squares(residuals, start, [1.0, 1.0, 1.0])
	offsets = residuals(point)
	return [point[0] / bounds[0], point[1] / bounds[1], -point[2]], max(math.hypot(*offsets[i : i + 2]) for i in range(0, len(offsets), 2))


def _locate(views: list[tuple[list[float], Point, Point]], bounds: Point) -> tuple[list[float], float]:
	"""``photo_cameras.locate`` for parts at the rear edge, with starts there: one farther forward can lie behind a camera."""
	solved = []
	for x in (0.25, 0.75):
		for height in (100.0, 250.0):
			try:
				solved.append(_solve(views, bounds, [bounds[0] * x, bounds[1] * 0.02, -height]))
			except ValueError:
				continue
	if not solved:
		raise ValueError("the photographs' lines of sight do not meet")
	return min(solved, key=lambda result: result[1])


def _nearby(views: list[tuple[list[float], Point, Point]], bounds: Point, place: list[float]) -> list[float]:
	"""The place for reads that differ little from those that gave ``place``."""
	return _solve(views, bounds, [place[0] * bounds[0], place[1] * bounds[1], -place[2]])[0]


def _gradient(views: list[tuple[list[float], Point, Point]], bounds: Point, place: list[float]) -> list[float]:
	"""How far the part can move along x and along y when every read moves by one pixel."""
	reach = [0.0, 0.0]
	for index, (camera, size, (u, v)) in enumerate(views):
		moved = []
		for pixel in ((u + 1, v), (u, v + 1)):
			there = _nearby([*views[:index], (camera, size, pixel), *views[index + 1 :]], bounds, place)
			moved.append([there[axis] - place[axis] for axis in (0, 1)])
		for axis in (0, 1):
			reach[axis] += math.hypot(moved[0][axis], moved[1][axis])
	return reach


def stability(photos: dict[str, dict[str, Camera]], reads: dict[str, tuple[Point, Point]], bounds: Point) -> dict[str, Any]:
	"""The part's place with every lens, and how far the read error moves it. ``reads`` gives both readers' pixels per photograph."""
	if len(reads) < 2:
		raise ValueError("a part above the board needs two photographs")
	error = max(1.0, *(math.dist(first, second) for first, second in reads.values()))
	lenses = []
	for lens in LENSES:
		views = [(*photos[key][lens], tuple(first)) for key, (first, _) in reads.items()]
		place, off = _locate(views, bounds)
		reach = _gradient(views, bounds, place)
		mixed = [_nearby([(camera, size, tuple(pixel)) for (camera, size, _), pixel in zip(views, choice)], bounds, place) for choice in itertools.product(*reads.values())]
		lenses.append({"lens": lens, "x": place[0], "y": place[1], "pixels_off": off, "x_reach": reach[0] * error, "y_reach": reach[1] * error,
			"mixed_x": [min(point[0] for point in mixed), max(point[0] for point in mixed)]})
	return {"read_error": error, "lenses": lenses}


def along(result: dict[str, Any], drawn: float) -> dict[str, Any]:
	"""The largest distances along x from another source's place, and the range of y."""
	lenses = result["lenses"]
	return {
		"other_source_x": round(drawn, 3), "read_error_pixels": round(result["read_error"], 1),
		"x": {row["lens"]: round(row["x"], 3) for row in lenses},
		"worst_x_offset": {
			"lenses": round(max(abs(row["x"] - drawn) for row in lenses), 3),
			"lenses_and_read_error": round(max(abs(row["x"] - drawn) + row["x_reach"] for row in lenses), 3),
			"lenses_and_mixed_reads": round(max(abs(x - drawn) for row in lenses for x in row["mixed_x"]), 3)},
		"y_range": {
			"lenses": [round(min(row["y"] for row in lenses), 3), round(max(row["y"] for row in lenses), 3)],
			"lenses_and_read_error": [round(min(row["y"] - row["y_reach"] for row in lenses), 3), round(max(row["y"] + row["y_reach"] for row in lenses), 3)]},
		"largest_pixels_off": round(max(row["pixels_off"] for row in lenses), 1),
	}


def passes(summary: dict[str, Any], limit: float) -> bool:
	"""Whether the part stays on the panel and within the limit of the other source, whatever the lens and the reads."""
	return summary["worst_x_offset"]["lenses_and_read_error"] <= limit and all(abs(y) <= photo_cameras.PANEL_DEPTH for y in summary["y_range"]["lenses_and_read_error"])
