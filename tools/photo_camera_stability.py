"""How far a part placed by ``photo_cameras.py`` moves when the lens and the reads are not quite as assumed.

The controls of a photograph fix its focal length and distortion only loosely. Every photograph is therefore solved again
with the focal length ``FOCAL_CHANGE`` shorter and longer than its best value, and each of these with and without
distortion, and every part is located with every combination of these cameras.

How far a read can be off is measured, not assumed: ``second_reads`` of a photograph holds the same points read
again without knowledge of the first reads. The error of a part is the largest distance between its two reads on one
photograph, and at least one pixel. ``evaluate`` returns, for each part,

- ``worst``: the largest distance from its recorded place with all its reads moved by the error at once, in the worst
  directions;
- ``mixed``: the largest distance over every mixture of the two sets of reads, and ``lowest`` and ``highest``, the
  heights that come out of these mixtures.

A part whose place depends on such a choice is no evidence, however well its reads agree under one lens.
"""

from __future__ import annotations

import itertools
import math
from typing import Any

import photo_cameras

FOCAL_CHANGE = 0.05
DIRECTIONS = [(math.cos(math.tau * i / 36), math.sin(math.tau * i / 36)) for i in range(36)]

Vector = list[float]


def lenses(photo: dict[str, Any], levels: dict[str, float], bounds: tuple[float, float], objects: dict[str, tuple[float, float]]) -> list[Vector]:
	"""The photograph's camera at three focal lengths, each with and without distortion."""
	if "focal" in photo:
		raise ValueError("a photograph with a given focal length has no best one to move away from")
	size = (photo["image"]["width"], photo["image"]["height"])
	level_of = photo.get("levels", {})
	controls = [
		(photo["reads"][read], [objects[name][0] * bounds[0], objects[name][1] * bounds[1], -levels[level_of[read]] if read in level_of else 0.0])
		for read, name in photo["controls"].items()
	]

	def fit(fixed: dict[int, float]) -> Vector:
		free = [i for i in range(8) if i not in fixed]

		def camera(values: Vector) -> Vector:
			given = {**fixed, **dict(zip(free, values))}
			return [given[i] for i in range(8)]

		def residuals(values: Vector) -> Vector:
			seen = [(photo_cameras.image_of(camera(values), size, point), pixel) for pixel, point in controls]
			return [a[axis] - b[axis] for a, b in seen for axis in (0, 1)]
		return camera(photo_cameras.least_squares(residuals, [photo["start"][i] for i in free], [photo_cameras.CAMERA_STEPS[i] for i in free]))

	result = []
	for distortion in ({}, {1: 0.0}):
		best = fit(distortion)
		result += [best, *(fit({**distortion, 0: best[0] * (1 + change)}) for change in (-FOCAL_CHANGE, FOCAL_CHANGE))]
	return result


def _solve(views: list[tuple[Vector, tuple[float, float], Vector]], start: Vector) -> tuple[Vector, list[Vector]]:
	"""The point seen by the views, found from ``start``, and what each pixel of a read moves it by."""
	point = list(start)
	for _ in range(6):
		rows, offsets = [], []
		for camera, size, pixel in views:
			seen = photo_cameras.image_of(camera, size, point)
			sides = []
			for axis in range(3):
				ahead = [value + (i == axis) for i, value in enumerate(point)]
				behind = [value - (i == axis) for i, value in enumerate(point)]
				a, b = photo_cameras.image_of(camera, size, ahead), photo_cameras.image_of(camera, size, behind)
				sides.append([(a[0] - b[0]) / 2, (a[1] - b[1]) / 2])
			rows += [[side[k] for side in sides] for k in (0, 1)]
			offsets += [seen[k] - pixel[k] for k in (0, 1)]
		normal = [[sum(row[i] * row[j] for row in rows) for j in range(3)] for i in range(3)]
		# Column by column the pseudo-inverse: the move of the point for one pixel in one read coordinate.
		moves = [photo_cameras._linear(normal, row) for row in rows]
		change = [-sum(move[i] * offset for move, offset in zip(moves, offsets)) for i in range(3)]
		point = [value + change[i] for i, value in enumerate(point)]
		if max(map(abs, change)) < 1e-3:
			break
	return point, moves


def _worst(point: Vector, moves: list[Vector], shift: float, bounds: tuple[float, float], place: tuple[float, float]) -> float:
	"""The largest distance from ``place`` with every read moved ``shift`` pixels in the direction that hurts most."""
	offset = [point[axis] / bounds[axis] - place[axis] for axis in (0, 1)]
	reach = [[move[axis] / bounds[axis] for axis in (0, 1)] for move in moves]
	return max(
		offset[0] * x + offset[1] * y + shift * sum(math.hypot(*(reach[i + k][0] * x + reach[i + k][1] * y for k in (0, 1))) for i in range(0, len(reach), 2))
		for x, y in DIRECTIONS
	)


def read_error(seed: dict[str, Any], name: str) -> float:
	"""The largest distance between the two reads of a part on one photograph, in pixels, and at least one."""
	distances = [1.0]
	for key, read in seed["parts"][name]["reads"].items():
		photo = seed["photos"][key]
		if read not in photo.get("second_reads", {}):
			raise ValueError(f"{name}: a second reader has not read it on {key}")
		distances.append(math.dist(photo["reads"][read], photo["second_reads"][read]))
	return max(distances)


def evaluate(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, float]]:
	"""The read error, worst cases and range of heights of every part of a camera seed; ``objects`` as for ``photo_cameras``."""
	bounds = tuple(seed["bounds"])
	located = photo_cameras.evaluate(seed, objects)["parts"]
	cameras = {key: lenses(photo, seed.get("levels", {}), bounds, objects) for key, photo in seed["photos"].items()}
	sizes = {key: (photo["image"]["width"], photo["image"]["height"]) for key, photo in seed["photos"].items()}
	result: dict[str, dict[str, float]] = {}
	for name, part in seed["parts"].items():
		if set(part) & {"ends", "panel", "agrees_with", "level_with"}:
			raise ValueError(f"{name}: only parts read at one point on several photographs are tested")
		found, error = located[name], read_error(seed, name)
		place = objects[part["object"]] if "object" in part else (found["x"], found["y"])
		start = [found["x"] * bounds[0], found["y"] * bounds[1], -found["height"]]
		worst = mixed = 0.0
		lowest, highest = math.inf, -math.inf
		for chosen in itertools.product(*(cameras[key] for key in part["reads"])):
			views = [(camera, sizes[key], seed["photos"][key]["reads"][read]) for camera, (key, read) in zip(chosen, part["reads"].items())]
			point, moves = _solve(views, start)
			worst = max(worst, _worst(point, moves, error, bounds, place))
			# What the second reader's read on each photograph moves the point by.
			steps = []
			for i, (key, read) in enumerate(part["reads"].items()):
				change = [b - a for a, b in zip(seed["photos"][key]["reads"][read], seed["photos"][key]["second_reads"][read])]
				steps.append([sum(moves[2 * i + k][axis] * change[k] for k in (0, 1)) for axis in range(3)])
			for taken in itertools.product((0, 1), repeat=len(steps)):
				mixture = [value + sum(step[axis] for step, use in zip(steps, taken) if use) for axis, value in enumerate(point)]
				mixed = max(mixed, math.dist((mixture[0] / bounds[0], mixture[1] / bounds[1]), place))
				lowest, highest = min(lowest, -mixture[2]), max(highest, -mixture[2])
		result[name] = {
			"read_error_pixels": round(error, 1), "worst": math.ceil(worst * 1000 - 1e-6) / 1000, "mixed": math.ceil(mixed * 1000 - 1e-6) / 1000,
			"lowest": round(lowest), "highest": round(highest),
		}
	return result
