"""Places and G.I. strings of White Water's bulbs from owners' photographs.

Two seeds are evaluated here. The camera seed holds twelve photographs. The retained table has pictures of the bare
playfield and of the mini-playfield, 132 table units above it; patches of both were found on the photographs, so each
camera is fitted to controls at their own heights and a raised bulb is placed where the sight lines of its reads meet.
``photo_cameras.evaluate`` takes controls on the playfield only, which is why the seed is read here. The other rules are
the same: a part with an ``object`` is a check and must land within the limit of that table object, any other part must
lie inside the controls and the checked parts, and reads that miss the located point by more than the pixel limit are
refused. Every read was made twice; the second reading has to give the same place within the limit.

The string seed holds photographs of two machines with one G.I. string lit, each named by the owner. Every bulb has to be
seen lit on its own string and may not be seen lit on another.
"""

from __future__ import annotations

import itertools
import math
from typing import Any

from photo_cameras import CAMERA_STEPS, image_of, least_squares, solve_camera
from playfield_register import homography, hull, inside, project

CAMERAS_FORMAT = "white-water-photo-cameras"
STRINGS_FORMAT = "white-water-gi-strings"
MIN_CONTROLS = 12
# A bulb inside a jet bumper stands well above the playfield, so its image is displaced.
BUMPER_LIMIT = 0.08
# The lenses a raised part is located with again: the focal length as a share of the fitted one, and whether the
# distortion is fitted or left out.
LENSES = [(share, distorted) for share in (None, 0.95, 0.97, 1.03, 1.05) for distorted in (True, False)]
# Of these, the ones that each photograph takes by itself, in every combination.
OWN_LENSES = [(None, False), (0.95, True), (1.05, True)]
READ_ERROR = 1.0
MOVE_LIMIT = 0.02

Point = tuple[float, float]


def _locate(views: list[tuple[list[float], tuple[float, float], Point]], bounds: tuple[float, float]) -> tuple[list[float], float]:
	"""``photo_cameras.locate`` for close-ups, where a start point behind a camera has no solution and is left out."""
	def offsets(point: list[float]) -> list[float]:
		return [seen - read for camera, size, pixel in views for seen, read in zip(image_of(camera, size, point), pixel)]

	found = []
	for x in (0.25, 0.75):
		for y in (0.15, 0.55):
			try:
				found.append(least_squares(offsets, [bounds[0] * x, bounds[1] * y, -100.0], [1.0, 1.0, 1.0]))
			except (ValueError, ZeroDivisionError, OverflowError):
				continue
	if not found:
		raise ValueError("no start point leads to a place")
	point = min(found, key=lambda value: sum(o * o for o in offsets(value)))
	misses = offsets(point)
	return [point[0] / bounds[0], point[1] / bounds[1], -point[2]], max(math.hypot(*misses[i:i + 2]) for i in range(0, len(misses), 2))


def _enough_controls(photos: dict[str, Any]) -> None:
	for key, photo in photos.items():
		if len(photo["controls"]) < MIN_CONTROLS:
			raise ValueError(f"{key}: a photograph needs at least {MIN_CONTROLS} controls")


def cameras(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, Any]:
	"""Solve every camera and locate every part; ``objects`` holds the table objects' normalized points."""
	if seed.get("format") != CAMERAS_FORMAT:
		raise ValueError("not a White Water camera seed")
	bounds, limit, pixel_limit = tuple(seed["bounds"]), seed["limit"], seed["pixel_limit"]
	_enough_controls(seed["photos"])
	if len({photo["image"]["sha256"] for photo in seed["photos"].values()}) != len(seed["photos"]):
		raise ValueError("two photographs of the camera seed are the same image")
	result: dict[str, Any] = {"photos": {}, "parts": {}}
	solved, ground = {}, []
	for key, photo in seed["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = _controls(photo, bounds)
		camera = solve_camera(photo["start"], size, controls)
		offsets = [math.dist(image_of(camera, size, point), pixel) for pixel, point in controls]
		if max(offsets) > pixel_limit:
			raise ValueError(f"{key}: a control lies {max(offsets):.1f} pixels from its image")
		solved[key] = (camera, size)
		ground += [(x, y) for x, y, *_ in photo["controls"]]
		result["photos"][key] = {
			"controls": len(controls),
			"rms_pixels": round(math.sqrt(sum(o * o for o in offsets) / len(offsets)), 1),
			"largest_pixels": round(max(offsets), 1),
		}

	def place(name: str, reads: dict[str, list[float]]) -> tuple[list[float], float]:
		if len(reads) < 2:
			raise ValueError(f"{name}: a raised part needs reads on two photographs")
		point, spread = _locate([(*solved[key], tuple(pixel)) for key, pixel in reads.items()], bounds)
		if spread > pixel_limit:
			raise ValueError(f"{name}: its reads disagree by {spread:.1f} pixels")
		return point, spread

	for name, part in seed["parts"].items():
		point, spread = place(name, part["reads"])
		entry = {"x": round(point[0], 4), "y": round(point[1], 4), "height": round(point[2]), "photos": len(part["reads"]), "largest_pixels": round(spread, 1)}
		if "second_reads" in part:
			second, _ = place(f"{name} read again", part["second_reads"])
			entry["second_reading_offset"] = round(math.dist(point[:2], second[:2]), 3)
			if entry["second_reading_offset"] > limit:
				raise ValueError(f"{name}: the second reading is {entry['second_reading_offset']} away")
		if "object" in part:
			entry["object"], entry["offset"] = part["object"], round(math.dist(point[:2], objects[part["object"]]), 3)
			if entry["offset"] > limit:
				raise ValueError(f"{name}: {entry['offset']} from {part['object']}")
			ground.append((point[0], point[1]))
		result["parts"][name] = entry
	corners = hull(ground)
	for name, part in seed["parts"].items():
		entry = result["parts"][name]
		if "agrees_with" in part:
			other = part["agrees_with"]
			if set(part["reads"]) & set(seed["parts"][other]["reads"]):
				raise ValueError(f"{name}: it shares a photograph with {other}")
			entry["agrees_with"] = other
			entry["offset"] = round(math.dist((entry["x"], entry["y"]), (result["parts"][other]["x"], result["parts"][other]["y"])), 3)
			if entry["offset"] > limit:
				raise ValueError(f"{name}: {entry['offset']} from {other}")
		elif "object" not in part and not inside((entry["x"], entry["y"]), corners):
			raise ValueError(f"{name}: it lies outside the controls and the checked parts")
	return result


def _controls(photo: dict[str, Any], bounds: tuple[float, float]) -> list[tuple[Point, list[float]]]:
	return [((u, v), [x * bounds[0], y * bounds[1], -float(height)]) for x, y, height, u, v in photo["controls"]]


def _with_lens(camera: list[float], size: tuple[float, float], controls: list[tuple[Point, list[float]]], share: float | None, distorted: bool) -> list[float]:
	"""Fit a solved camera again with a share of its focal length, or without distortion."""
	fixed = {**({} if share is None else {0: camera[0] * share}), **({} if distorted else {1: 0.0})}
	free = [i for i in range(len(camera)) if i not in fixed]

	def whole(values: list[float]) -> list[float]:
		given = dict(zip(free, values))
		return [fixed.get(i, given.get(i, 0.0)) for i in range(len(camera))]

	def offsets(values: list[float]) -> list[float]:
		trial = whole(values)
		return [seen - read for pixel, point in controls for seen, read in zip(image_of(trial, size, point), pixel)]

	return whole(least_squares(offsets, [camera[i] for i in free], [CAMERA_STEPS[i] for i in free])) if fixed else camera


def stability(seed: dict[str, Any], against: dict[str, Point]) -> dict[str, dict[str, Any]]:
	"""How far each raised part moves when its reads and the lenses are changed together.

	Every read moves by the part's read error, the largest distance between its two readings on one photograph and at
	least ``READ_ERROR`` pixels, in the worst directions. ``one_lens`` gives every photograph the same change of
	``LENSES``, ``own_lens`` every combination of ``OWN_LENSES``. ``mixed_reads`` takes every mixture of the two readings
	with the fitted lenses. ``farthest`` is the largest distance to the point of ``against`` in any of them. A part is
	``stable`` when it never moves more than ``MOVE_LIMIT``.
	"""
	bounds = tuple(seed["bounds"])
	views: dict[str, dict[tuple[float | None, bool], tuple[list[float], tuple[float, float]]]] = {}
	for key, photo in seed["photos"].items():
		size, controls = (photo["image"]["width"], photo["image"]["height"]), _controls(photo, bounds)
		camera = solve_camera(photo["start"], size, controls)
		views[key] = {lens: (_with_lens(camera, size, controls, *lens), size) for lens in LENSES}
	result = {}
	for name, part in seed["parts"].items():
		reads, second = part["reads"], part["second_reads"]
		keys = list(reads)
		error = max(READ_ERROR, *(math.dist(reads[key], second[key]) for key in keys))

		def place(lenses: Any, points: Any) -> list[float]:
			return _locate([(*views[key][lens], tuple(point)) for key, lens, point in zip(keys, lenses, points)], bounds)[0]

		def reached(lenses: Any) -> list[tuple[float, float]]:
			"""The farthest places in 72 directions when all reads move by the error, each read's effect taken as linear."""
			points = [reads[key] for key in keys]
			middle = place(lenses, points)
			heights.append(middle[2])
			slopes = []
			for index, (x, y) in enumerate(points):
				across, down = (place(lenses, [*points[:index], moved, *points[index + 1 :]]) for moved in ((x + error, y), (x, y + error)))
				slopes.append([(across[k] - middle[k], down[k] - middle[k]) for k in (0, 1)])
			found = []
			for ux, uy in ((math.cos(k * math.pi / 36), math.sin(k * math.pi / 36)) for k in range(72)):
				at = [middle[0], middle[1]]
				for slope in slopes:
					pull = [ux * slope[0][k] + uy * slope[1][k] for k in (0, 1)]
					size = math.hypot(*pull) or 1.0
					at = [at[k] + (slope[k][0] * pull[0] + slope[k][1] * pull[1]) / size for k in (0, 1)]
				found.append((at[0], at[1]))
			return found

		heights: list[float] = []
		here = place([LENSES[0]] * len(keys), reads.values())
		target = against.get(name, tuple(here[:2]))
		tried = {
			"one_lens": [point for lens in LENSES for point in reached([lens] * len(keys))],
			"own_lens": [point for lenses in itertools.product(OWN_LENSES, repeat=len(keys)) for point in reached(lenses)],
			"mixed_reads": [tuple(place([LENSES[0]] * len(keys), points)[:2]) for points in itertools.product(*((reads[key], second[key]) for key in keys))],
		}
		result[name] = {
			"read_error": round(error, 1),
			**{kind: round(max(math.dist(point, here[:2]) for point in points), 3) for kind, points in tried.items()},
			"heights": [round(min(heights)), round(max(heights))],
			"farthest": round(max(math.dist(point, target) for points in tried.values() for point in points), 3),
		}
		result[name]["stable"] = max(result[name][kind] for kind in tried) <= MOVE_LIMIT
	return result


def strings(seed: dict[str, Any], placements: dict[str, Point], bumpers: set[str]) -> dict[str, dict[str, list[str]]]:
	"""The photographs that show each G.I. bulb lit on its own string, and dark on another one."""
	if seed.get("format") != STRINGS_FORMAT:
		raise ValueError("not a White Water string seed")
	_enough_controls(seed["photos"])
	seen: dict[str, dict[str, list[str]]] = {name: {"lit": [], "glow": [], "dark": []} for name in placements}
	for key, photo in seed["photos"].items():
		transform = homography([((u, v), (x, y)) for x, y, u, v in photo["controls"]])
		if max(math.dist(project(transform, (u, v)), (x, y)) for x, y, u, v in photo["controls"]) > seed["control_limit"]:
			raise ValueError(f"{key}: a control is off")
		for state in ("lit", "glow", "dark"):
			for name, pixel in photo.get(state, {}).items():
				own = name.startswith(f"gi.string-{photo['string']}.")
				if own == (state == "dark"):
					raise ValueError(f"{name}: read as {state} on {key}, where string {photo['string']} is lit")
				here = project(transform, tuple(pixel))
				allowed = BUMPER_LIMIT if name in bumpers else seed["limit"]
				if math.dist(here, placements[name]) > allowed:
					raise ValueError(f"{name}: its read on {key} is {math.dist(here, placements[name]):.3f} away")
				if name in bumpers and min(bumpers, key=lambda other: math.dist(here, placements[other])) != name:
					raise ValueError(f"{name}: its read on {key} is nearer to another jet bumper")
				seen[name][state].append(key)
	for name, states in seen.items():
		if not states["lit"] and not states["glow"]:
			raise ValueError(f"{name}: no photograph shows it lit on its string")
	return seen
