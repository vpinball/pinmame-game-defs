"""Raised parts of Swords of Fury: its loose mini-playfields, and how firmly the photographs hold every part.

``photo_cameras.py`` locates the parts of the assembled games. This module adds what that tool does not do:

- ``mini_playfield`` locates the three G.I. bulbs on photographs of mini-playfields that were taken out of their games. Their
  plane is the printed surface of the mini-playfield, which lies at its place on the playfield in the table and, as
  ``artwork_in_place`` shows, in the photographed games. Two photographs of one mini-playfield place each bulb; the single
  photographs of two others are read at the height found there and have to agree.
- ``stability`` locates every part with a second reading again, with its reads and the lenses changed together.
  ``photo_camera_stability.py`` does the same for parts read at one point; here parts are read at both ends too, and some have
  no second reading.
- ``level_checks`` reads a part on photographs of another game at the height the first game gave it.
- ``insert_check`` compares the cameras, which are fitted to printed corners, with the insert windows a reader found.
"""

from __future__ import annotations

import itertools
import math
from typing import Any

from photo_cameras import CAMERA_STEPS, FORMAT, MIN_CONTROLS, image_of, least_squares, locate_level, solve_camera

Point = tuple[float, float]
Camera = tuple[list[float], tuple[float, float]]

# Shares of the fitted focal length, None leaving it to the fit, with and without distortion.
LENSES = [(share, distorted) for share in (None, 0.95, 0.97, 1.03, 1.05) for distorted in (True, False)]
# Of these, the ones each camera takes by itself, in every combination.
OWN_LENSES = [(None, False), (0.95, True), (1.05, True)]
READ_ERROR = 1.0


def _size(photo: dict[str, Any]) -> tuple[float, float]:
	return photo["image"]["width"], photo["image"]["height"]


def _controls(photo: dict[str, Any], objects: dict[str, Point], bounds: Point) -> list[tuple[Point, list[float]]]:
	if len(photo["controls"]) < MIN_CONTROLS:
		raise ValueError(f"a camera needs at least {MIN_CONTROLS} controls")
	return [(tuple(photo["reads"][read]), [objects[name][0] * bounds[0], objects[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]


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


def _locate(views: list[tuple[list[float], tuple[float, float], Point]], bounds: Point, start: list[float]) -> tuple[list[float], float]:
	"""The normalized place and height seen at the views' pixels, searched from ``start``, and the largest miss in pixels."""
	def residuals(point: list[float]) -> list[float]:
		return [seen - read for camera, size, pixel in views for seen, read in zip(image_of(camera, size, point), pixel)]
	point = least_squares(residuals, [start[0] * bounds[0], start[1] * bounds[1], -start[2]], [1.0, 1.0, 1.0])
	offsets = residuals(point)
	return [point[0] / bounds[0], point[1] / bounds[1], -point[2]], max(math.hypot(*offsets[i : i + 2]) for i in range(0, len(offsets), 2))


def _solve(photo: dict[str, Any], objects: dict[str, Point], bounds: Point, pixel_limit: float) -> tuple[Camera, dict[str, Any]]:
	size, controls = _size(photo), _controls(photo, objects, bounds)
	camera = solve_camera(photo["start"], size, controls, photo.get("focal"))
	offsets = [math.dist(image_of(camera, size, point), pixel) for pixel, point in controls]
	if max(offsets) > pixel_limit:
		raise ValueError(f"a control lies {max(offsets):.1f} pixels from its image")
	return (camera, size), {"controls": len(controls), "rms_pixels": round(math.sqrt(sum(o * o for o in offsets) / len(offsets)), 1), "largest_pixels": round(max(offsets), 1)}


def mini_playfield(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, Any]:
	"""Locate the bulbs of the loose mini-playfields; ``objects`` holds the printed points and the table's lights."""
	if seed.get("format") != FORMAT:
		raise ValueError("not a photo camera seed")
	bounds, limit = tuple(seed["bounds"]), seed["limit"]
	photos = {**seed["photos"], **seed["other_machines"]}
	if len({photo["image"]["sha256"] for photo in photos.values()}) != len(photos):
		raise ValueError("two photographs of a camera seed are the same image")
	cameras, result = {}, {"limit": limit, "photos": {}, "parts": {}}
	for key, photo in photos.items():
		cameras[key], result["photos"][key] = _solve(photo, objects, bounds, seed["pixel_limit"])
	for name, part in seed["parts"].items():
		if len(part["reads"]) < 2:
			raise ValueError(f"{name}: a raised part needs reads on two photographs")
		place, spread = _locate([(*cameras[key], tuple(seed["photos"][key]["reads"][read])) for key, read in part["reads"].items()], bounds, [*objects[part["object"]], 0.0])
		if spread > seed["pixel_limit"]:
			raise ValueError(f"{name}: its reads disagree by {spread:.1f} pixels")
		offset = math.dist(place[:2], objects[part["object"]])
		if offset > limit:
			raise ValueError(f"{name}: {offset:.3f} from {part['object']}")
		others = {}
		for key, photo in seed["other_machines"].items():
			if name in photo["parts"]:
				seen = locate_level(*cameras[key], tuple(photo["reads"][name]), place[2], bounds)
				others[key] = round(math.dist(seen[:2], place[:2]), 3)
				if others[key] > limit:
					raise ValueError(f"{name}: {others[key]} away on {key}")
		if not others:
			raise ValueError(f"{name}: no other machine shows it")
		result["parts"][name] = {
			"x": round(place[0], 3), "y": round(place[1], 3), "height_above_the_print": round(place[2]), "largest_pixels": round(spread, 1),
			"object": part["object"], "offset": round(offset, 3), "other_machines": others,
		}
	return result


def focal_trials(seed: dict[str, Any], objects: dict[str, Point], parts: dict[str, dict[str, Any]]) -> dict[str, float]:
	"""How far each bulb moves at most when every photograph gets another of the seed's ``focal_trials``.

	These views are nearly square on to the print and do not fix the focal length, so the seed gives one.
	"""
	moves = dict.fromkeys(parts, 0.0)
	for focal in seed["focal_trials"]:
		tried = {**seed, "pixel_limit": math.inf}
		for group in ("photos", "other_machines"):
			tried[group] = {
				key: {**photo, "focal": focal, "start": [value * (focal / photo["focal"] if i in (0, 7) else 1) for i, value in enumerate(photo["start"])]}
				for key, photo in seed[group].items()
			}
		for name, part in mini_playfield(tried, objects)["parts"].items():
			moves[name] = max(moves[name], math.dist((part["x"], part["y"]), (parts[name]["x"], parts[name]["y"])))
	return {name: round(move, 3) for name, move in moves.items()}


def artwork_in_place(seed: dict[str, Any], points: dict[str, Any], objects: dict[str, Point]) -> dict[str, Any]:
	"""Locate printed points of the mini-playfield on the assembled games and compare them with the table's."""
	bounds, result = tuple(seed["bounds"]), {}
	cameras = {key: _solve(seed["photos"][key], objects, bounds, seed["pixel_limit"])[0] for key in {key for reads in points["reads"].values() for key in reads}}
	for name, reads in points["reads"].items():
		target = objects[f"mini-print.{name}"]
		place, spread = _locate([(*cameras[key], tuple(pixel)) for key, pixel in reads.items()], bounds, [*target, points["height"]])
		offset = math.dist(place[:2], target)
		if offset > points["limit"]:
			raise ValueError(f"{name}: the mini-playfield's print lies {offset:.3f} from the table's")
		result[name] = {"photos": len(reads), "offset": round(offset, 4), "height": round(place[2]), "largest_pixels": round(spread, 1)}
	return result


def insert_check(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, dict[str, Any]]:
	"""Distances in pixels between the insert windows a reader found and their images in the fitted cameras."""
	bounds, result = tuple(seed["bounds"]), {}
	for key, reads in seed["insert_reads"].items():
		camera, size = _solve(seed["photos"][key], objects, bounds, seed["pixel_limit"])[0]
		offsets = sorted(math.dist(image_of(camera, size, [objects[item["object"]][0] * bounds[0], objects[item["object"]][1] * bounds[1], 0.0]), item["pixel"]) for item in reads.values())
		result[key] = {"inserts": len(offsets), "median_pixels": round(offsets[len(offsets) // 2], 1), "largest_pixels": round(offsets[-1], 1)}
		if offsets[-1] > seed["insert_limit"]:
			raise ValueError(f"{key}: an insert lies {offsets[-1]:.1f} pixels from its image")
	return result


def level_checks(seed: dict[str, Any], objects: dict[str, Point], parts: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""Read a located part on photographs of another game, each alone, at the height the first game gave it."""
	bounds, result = tuple(seed["bounds"]), {}
	for name, check in seed["level_checks"].items():
		here, result[name] = parts[name], {}
		for key, read in check["reads"].items():
			photo = seed["photos"][key]
			if photo["camera"] in {seed["photos"][own]["camera"] for own in seed["parts"][name]["reads"]}:
				raise ValueError(f"{name}: {key} shows the game that placed the part")
			camera, size = _solve(photo, objects, bounds, seed["pixel_limit"])[0]
			offsets = [math.dist(locate_level(camera, size, tuple(pixel), here["height"], bounds)[:2], (here["x"], here["y"])) for pixel in (photo["reads"][read], check["second_reads"][key])]
			result[name][key] = [round(offset, 3) for offset in offsets]
			if max(offsets) > seed["limit"]:
				raise ValueError(f"{name}: {max(offsets):.3f} away on {key}")
	return result


def _pixels(part: dict[str, Any], photos: dict[str, Any]) -> tuple[list[dict[str, Point]], list[dict[str, Point]]]:
	"""The first and the second reads of a part, each a list with one set or, for a part read at both ends, two."""
	first = [{key: tuple(photos[key]["reads"][read]) for key, read in reads.items()} for reads in part.get("ends", [part.get("reads")])]
	second = [{key: tuple(pixel) for key, pixel in reads.items()} for reads in part.get("second_ends", [part.get("second_reads")])]
	if [set(reads) for reads in first] != [set(reads) for reads in second]:
		raise ValueError("a second reading covers other photographs than the first")
	return first, second


def stability(seed: dict[str, Any], objects: dict[str, Point], against: dict[str, Point]) -> dict[str, dict[str, Any]]:
	"""How far each part with a second reading moves when its reads and the lenses are changed together.

	Every read moves by the part's read error, the largest distance between its two readings on one photograph and at least
	``READ_ERROR`` pixels, in the worst directions. ``one_lens`` gives every photograph the same change of ``LENSES``;
	``own_lens`` takes every combination of ``OWN_LENSES`` over the cameras, all photographs of one ``camera`` alike;
	``mixed_reads`` takes every mixture of the two readings with the fitted lenses. ``farthest`` is the largest distance to
	the point of ``against`` in any of them, and a part ``holds`` when that stays within the seed's limit.
	"""
	bounds, limit = tuple(seed["bounds"]), seed["limit"]
	parts = {name: part for name, part in seed["parts"].items() if "second_reads" in part or "second_ends" in part}
	views: dict[str, dict[tuple[float | None, bool], Camera]] = {}
	for key in {key for part in parts.values() for reads in part.get("ends", [part.get("reads")]) for key in reads}:
		photo = seed["photos"][key]
		size, controls = _size(photo), _controls(photo, objects, bounds)
		camera = solve_camera(photo["start"], size, controls, photo.get("focal"))
		views[key] = {lens: (_with_lens(camera, size, controls, *lens), size) for lens in LENSES}
	result = {}
	for name, part in parts.items():
		first, second = _pixels(part, seed["photos"])
		keys = list(first[0])
		error = max(READ_ERROR, *(math.dist(one[key], two[key]) for one, two in zip(first, second) for key in keys))
		starts = [[*against[name], 100.0]] * len(first)
		starts = [_locate([(*views[key][LENSES[0]], reads[key]) for key in keys], bounds, start)[0] for reads, start in zip(first, starts)]
		heights: list[float] = []

		def place(lenses: dict[str, Any], sets: list[dict[str, Point]]) -> list[float]:
			ends = [_locate([(*views[key][lenses[key]], reads[key]) for key in keys], bounds, start)[0] for reads, start in zip(sets, starts)]
			return [sum(values) / len(ends) for values in zip(*ends)]

		def reached(lenses: dict[str, Any]) -> list[Point]:
			"""The farthest places in 72 directions when all reads move by the error, each read's effect taken as linear."""
			middle = place(lenses, first)
			heights.append(middle[2])
			slopes = []
			for index, reads in enumerate(first):
				for key in keys:
					x, y = reads[key]
					across, down = (place(lenses, [{**r, key: moved} if i == index else r for i, r in enumerate(first)]) for moved in ((x + error, y), (x, y + error)))
					slopes.append([(across[k] - middle[k], down[k] - middle[k]) for k in (0, 1)])
			found = []
			for ux, uy in ((math.cos(k * math.pi / 36), math.sin(k * math.pi / 36)) for k in range(72)):
				at = [middle[0], middle[1]]
				for slope in slopes:
					pull = [ux * slope[0][k] + uy * slope[1][k] for k in (0, 1)]
					length = math.hypot(*pull) or 1.0
					at = [at[k] + (slope[k][0] * pull[0] + slope[k][1] * pull[1]) / length for k in (0, 1)]
				found.append((at[0], at[1]))
			return found

		here = place(dict.fromkeys(keys, LENSES[0]), first)
		cameras_used = sorted({seed["photos"][key]["camera"] for key in keys})
		tried = {
			"one_lens": [point for lens in LENSES for point in reached(dict.fromkeys(keys, lens))],
			"own_lens": [point for lenses in itertools.product(OWN_LENSES, repeat=len(cameras_used)) for point in reached({key: lenses[cameras_used.index(seed["photos"][key]["camera"])] for key in keys})],
			"mixed_reads": [
				tuple(place(dict.fromkeys(keys, LENSES[0]), [{key: (one, two)[choice][key] for key, choice in zip(keys, choices)} for one, two in zip(first, second)])[:2])
				for choices in itertools.product((0, 1), repeat=len(keys))
			],
		}
		result[name] = {
			"read_error": round(error, 1), "cameras": len(cameras_used),
			**{kind: round(max(math.dist(point, here[:2]) for point in points), 3) for kind, points in tried.items()},
			"heights": [round(min(heights)), round(max(heights))],
			"farthest": round(max(math.dist(point, against[name]) for points in tried.values() for point in points), 3),
		}
		result[name]["holds"] = result[name]["farthest"] <= limit
	return result
