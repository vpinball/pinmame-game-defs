"""Where the upright upper playfield of Banzai Run (1988) stands on the machine, from photographs that show both boards.

Each photograph shows parts of the lower playfield, whose places are known, and parts of the upper one, whose places on
their own board are known. One fit finds the camera and, with it, the place and the tilt of the upper board: its points may lie
on any plane. A photograph's ``focal`` length comes from its EXIF data, in lengths of the full picture's long side, and ``offset`` is what the
reads need when the retained picture was cut from the full one.

The definition takes the upper board to be as wide as the lower one, edge above edge: a part at the fraction ``x`` of the upper
board's width stands at the ``x`` of the lower playfield. ``evaluate`` measures how far the ends of the upper board's foot lie from
that place and, unless a photograph is marked ``foot_only``, how far every upper part does. That mark is for a photograph with
so few reads of the lower playfield that one of them turns the whole board about its foot.
"""
from __future__ import annotations

import math
from typing import Any

import photo_cameras

FORMAT = "pinmame-upright-board"
Point = tuple[float, float]


def board_x(seed: dict[str, Any], u: float) -> float:
	"""A fraction of the upper board's picture as a fraction of the board's own width."""
	left, right = seed["picture_edges"]
	return (u - left) / (right - left)


def _on_board(seed: dict[str, Any], point: Point) -> list[float]:
	left, right = seed["picture_edges"]
	scale = seed["bounds"][0] / (right - left)
	return [board_x(seed, point[0]) * seed["bounds"][0], point[1] * seed["picture_aspect"] * scale, 0.0]


def _move(pose: list[float], point: list[float]) -> list[float]:
	return [a + 1000 * b for a, b in zip(photo_cameras._rotate(pose[:3], point), pose[3:])]


def _pose(seed: dict[str, Any], photo: dict[str, Any], lower: dict[str, Point], upper: dict[str, Point]) -> tuple[list[float], list[float], list[float]]:
	width, height = photo["full_size"]
	lens = [photo["focal"] * max(width, height) / 1000, 0.0]
	ground = [(pixel, [lower[name][0] * seed["bounds"][0], lower[name][1] * seed["bounds"][1], 0.0]) for name, pixel in photo["lower"].items()]
	upright = [(pixel, _on_board(seed, upper[name])) for name, pixel in photo["upper"].items()]
	shift = photo["offset"]

	def misses(values: list[float]) -> list[float]:
		camera, pose, out = [*lens, *values[:6]], values[6:], []
		for pixel, point in [*ground, *((pixel, _move(pose, point)) for pixel, point in upright)]:
			seen = photo_cameras.image_of(camera, (width, height), point)
			out += [seen[axis] - pixel[axis] - shift[axis] for axis in (0, 1)]
		return out
	steps = [*photo_cameras.CAMERA_STEPS[2:], *photo_cameras.CAMERA_STEPS[2:]]
	values = photo_cameras.least_squares(misses, [float(v) for v in photo["start"]], steps)
	off = misses(values)
	return values[:6], values[6:], [math.hypot(*off[i:i + 2]) for i in range(0, len(off), 2)]


def evaluate(seed: dict[str, Any], lower: dict[str, Point], upper: dict[str, Point]) -> dict[str, Any]:
	if seed.get("format") != FORMAT:
		raise ValueError("not an upright board seed")
	photos = {}
	for name, photo in seed["photos"].items():
		_, pose, residuals = _pose(seed, photo, lower, upper)
		if max(residuals) > photo["pixel_limit"]:
			raise ValueError(f"{name}: a read lies {max(residuals):.1f} pixels from its image")
		offsets, depths = {}, {}
		for part, point in upper.items():
			x, y, _ = _move(pose, _on_board(seed, point))
			offsets[part], depths[part] = x / seed["bounds"][0] - board_x(seed, point[0]), y / seed["bounds"][1]
		worst = max(offsets, key=lambda part: abs(offsets[part]))
		if not photo.get("foot_only") and abs(offsets[worst]) > seed["limit"]:
			raise ValueError(f"{name}: {worst} stands {offsets[worst]:.3f} from its place on a board as wide as the playfield")
		foot = {}
		for side, edge in zip(("left", "right"), seed["picture_edges"]):
			foot[side] = _move(pose, _on_board(seed, (edge, 1.0)))[0] / seed["bounds"][0] - board_x(seed, edge)
			if abs(foot[side]) > seed["limit"]:
				raise ValueError(f"{name}: the {side} end of the upper board's foot stands {foot[side]:.3f} from the playfield's edge")
		photos[name] = {"lower_reads": len(photo["lower"]), "upper_reads": len(photo["upper"]), "mean_pixels": round(sum(residuals) / len(residuals), 1), "largest_pixels": round(max(residuals), 1),
			"largest_offset": {"part": worst, "x": round(offsets[worst], 3)}, "foot": {side: round(x, 3) for side, x in foot.items()}, "foot_only": photo.get("foot_only", False), "mean_offset": round(sum(offsets.values()) / len(offsets), 3),
			"rear_edge_distance": {"nearest": round(max(depths.values()), 3), "farthest": round(min(depths.values()), 3)}}
	return {"limit": seed["limit"], "photos": photos}
