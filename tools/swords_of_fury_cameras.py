"""Raised parts of Swords of Fury: its loose mini-playfields, and how firmly the photographs hold every part.

``photo_cameras.py`` locates the parts of the assembled games. This module adds what that tool does not do:

- ``mini_playfield`` locates the three G.I. bulbs on photographs of mini-playfields that were taken out of their games. Their
  plane is the printed surface of the mini-playfield, which lies at its place on the playfield in the table and, as
  ``artwork_in_place`` shows, in the photographed games. Two photographs of one mini-playfield place each bulb; the single
  photographs of two others are read at the height found there and have to agree.
- ``stability`` hands every part with a second reading to ``photo_camera_stability.py`` and measures it against its published point.
- ``level_checks`` reads a part on photographs of another game at the height the first game gave it.
- ``insert_check`` compares the cameras, which are fitted to printed corners, with the insert windows a reader found.
"""

from __future__ import annotations

import math
from typing import Any

import photo_camera_stability
from photo_cameras import FORMAT, MIN_CONTROLS, image_of, least_squares, locate_level, solve_camera

Point = tuple[float, float]
Camera = tuple[list[float], tuple[float, float]]


def _size(photo: dict[str, Any]) -> tuple[float, float]:
	return photo["image"]["width"], photo["image"]["height"]


def _controls(photo: dict[str, Any], objects: dict[str, Point], bounds: Point) -> list[tuple[Point, list[float]]]:
	if len(photo["controls"]) < MIN_CONTROLS:
		raise ValueError(f"a camera needs at least {MIN_CONTROLS} controls")
	return [(tuple(photo["reads"][read]), [objects[name][0] * bounds[0], objects[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]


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


def _twice_read(seed: dict[str, Any]) -> dict[str, Any]:
	"""The seed's parts with a second reading, in the form ``photo_camera_stability`` takes, and every photograph with a lens of its own."""
	photos = {key: {**{field: value for field, value in photo.items() if field != "camera"}, "second_reads": {}} for key, photo in seed["photos"].items()}
	parts = {}
	for name, part in seed["parts"].items():
		if "second_reads" not in part and "second_ends" not in part:
			continue
		first, second = part.get("ends", [part.get("reads")]), part.get("second_ends", [part.get("second_reads")])
		if [set(reads) for reads in first] != [set(reads) for reads in second]:
			raise ValueError("a second reading covers other photographs than the first")
		for reads, pixels in zip(first, second):
			for key, read in reads.items():
				if photos[key]["second_reads"].setdefault(read, pixels[key]) != pixels[key]:
					raise ValueError(f"{read} on {key} has two second readings")
		parts[name] = {**{field: part[field] for field in ("ends", "reads") if field in part}, "object": f"published.{name}"}
	return {**seed, "photos": photos, "parts": parts}


def stability(seed: dict[str, Any], objects: dict[str, Point], against: dict[str, Point]) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
	"""How far each part with a second reading can lie from its point in ``against``, over every lens its photographs' controls allow, and these lenses.

	A part ``holds`` when that stays within the seed's limit with all its reads moved in the worst directions.
	"""
	twice = _twice_read(seed)
	places = {**objects, **{f"published.{name}": tuple(against[name]) for name in twice["parts"]}}
	result = photo_camera_stability.measure(twice, places, twice["parts"], lens_range="controls")
	used = {key for part in twice["parts"].values() for reads in part.get("ends", [part.get("reads")]) for key in reads}
	ranges = photo_camera_stability.lens_ranges({**twice, "photos": {key: photo for key, photo in twice["photos"].items() if key in used}}, places)
	return {
		name: {
			"read_error": item["read_error_pixels"], "worst": item["worst"], "mixed_reads": item["mixed"], "heights": [item["lowest"], item["highest"]],
			"holds": item["worst"] <= seed["limit"],
		}
		for name, item in result.items()
	}, ranges
