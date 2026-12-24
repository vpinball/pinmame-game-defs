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

import math
from typing import Any

from photo_cameras import image_of, least_squares, solve_camera
from playfield_register import homography, hull, inside, project

CAMERAS_FORMAT = "white-water-photo-cameras"
STRINGS_FORMAT = "white-water-gi-strings"
MIN_CONTROLS = 12
# A bulb inside a jet bumper stands well above the playfield, so its image is displaced.
BUMPER_LIMIT = 0.08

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
		controls = [((u, v), [x * bounds[0], y * bounds[1], -float(height)]) for x, y, height, u, v in photo["controls"]]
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
