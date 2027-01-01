"""The upright wheel of Stern Wheel of Fortune (2007): where its board stands, measured from the lamps that photographs show.

The wheel's circuit board 520-5283-00 carries 38 LEDs, four flash LEDs and the home opto at fixed places that the manual's
drawing of the board gives to scale. So the whole board has one pose: the place of its centre, its height and how it leans.
``measure`` finds that pose from the LEDs around the rim, which two readers read on photographs of three machines whose cameras
``photo_cameras`` solved, and gives every part of the board its place from the drawing. It raises unless

- every photograph shows the LEDs where the common pose puts them, within the limit at the wheel's distance,
- the poses of the single machines, of each reader and with every lens that a photograph's controls allow put every part
  within the limit of its place, and
- the manual's drawing of the playfield from above puts the home opto and the wheel's hub within the limit too.

Seed: ``tools/seeds/stern/wheel-of-fortune-2007-wheel.json``. ``board`` holds the parts in points of the PDF page, ``scale`` the
table units in a point and ``centre`` the shaft. A pose is ``[x, y, height, rx, ry, rz]`` in table units and radians: the board's
axes are right, towards the player and up, turned by the rotation vector.
"""

from __future__ import annotations

import functools
import json
import math
from typing import Any

import photo_camera_stability as stability
import photo_cameras as cameras

FORMAT = "wheel-board-pose"
STEPS = [0.5, 0.5, 0.5, 2e-3, 2e-3, 2e-3]


def _on_board(seed: dict[str, Any], name: str) -> tuple[float, float]:
	"""A part of the board, right of and above the shaft, in table units."""
	(x, y), (u, v), scale = seed["board"][name], seed["centre"], seed["scale"]
	return (x - u) * scale, (v - y) * scale


def _point(pose: list[float], across: float, up: float) -> list[float]:
	"""The part in the frame of ``photo_cameras``, whose third axis points down."""
	turned = cameras._rotate(pose[3:], [across, 0.0, up])
	return [pose[0] + turned[0], pose[1] + turned[1], -(pose[2] + turned[2])]


def _fit(seed: dict[str, Any], solved: dict[str, Any], reads: dict[str, dict[str, list[float]]], start: list[float]) -> list[float]:
	parts = {name: _on_board(seed, name) for name in seed["board"]}

	def residuals(pose: list[float]) -> list[float]:
		found = []
		for key, pixels in reads.items():
			camera, size = solved[key]
			for name, pixel in pixels.items():
				u, v = cameras.image_of(camera, size, _point(pose, *parts[name]))
				found += [u - pixel[0], v - pixel[1]]
		return found
	return cameras.least_squares(residuals, start, STEPS)


def _places(seed: dict[str, Any], pose: list[float]) -> dict[str, tuple[float, float]]:
	width, length = seed["bounds"]
	return {name: (point[0] / width, point[1] / length) for name, point in ((name, _point(pose, *_on_board(seed, name))) for name in [*seed["board"]])}


def _apart(one: dict[str, tuple[float, float]], other: dict[str, tuple[float, float]]) -> float:
	return max(math.dist(one[name], other[name]) for name in one)


def _mean(first: dict[str, Any], second: dict[str, Any]) -> dict[str, dict[str, list[float]]]:
	return {key: {name: [(a + b) / 2 for a, b in zip(pixel, second[key][name])] for name, pixel in pixels.items()} for key, pixels in first.items()}


@functools.lru_cache(maxsize=2)
def _measure(text: str) -> str:
	seed, views, objects, drawn = json.loads(text)
	if seed["format"] != FORMAT:
		raise ValueError("not a wheel seed")
	bounds, limit = tuple(seed["bounds"]), seed["limit"]
	first, second = seed["reads"], seed["second_reads"]
	if {key: set(pixels) for key, pixels in first.items()} != {key: set(pixels) for key, pixels in second.items()}:
		raise ValueError("the two readers read different lamps")
	gap = max(math.dist(pixel, second[key][name]) for key, pixels in first.items() for name, pixel in pixels.items())
	if gap > seed["reader_limit"]:
		raise ValueError(f"the two readers are {gap:.1f} pixels apart")
	groups: dict[str, dict[str, Any]] = {}
	for key, photo in views["photos"].items():
		groups.setdefault(photo["camera"], {})[key] = photo
	states = {name: stability.shared_lenses(photos, views["levels"], bounds, objects, "controls") for name, photos in groups.items() if set(photos) & set(first)}
	sizes = {key: (photo["image"]["width"], photo["image"]["height"]) for key, photo in views["photos"].items()}

	def views_with(found: dict[str, Any]) -> dict[str, Any]:
		return {key: (camera, sizes[key]) for key, camera in found.items() if key in first}
	solved = {}
	for name, found in states.items():
		if len(groups[name]) > 1:
			solved |= views_with(found[0])
			continue
		# A photograph by itself keeps the lens its controls give, a very wide one too, and is tried with every ordinary one.
		(key, photo), = groups[name].items()
		controls = [(tuple(photo["reads"][read]), [objects[place][0] * bounds[0], objects[place][1] * bounds[1], 0.0]) for read, place in photo["controls"].items()]
		solved[key] = (cameras.solve_camera(photo["start"], sizes[key], controls), sizes[key])
		found.insert(0, {key: solved[key][0]})
	reads = _mean(first, second)
	pose = _fit(seed, solved, reads, seed["start"])
	places = _places(seed, pose)
	pixels_off, units_off = 0.0, 0.0
	for key, pixels in reads.items():
		for name, pixel in pixels.items():
			point = _point(pose, *_on_board(seed, name))
			seen = cameras.image_of(*solved[key], point)
			unit = math.dist(seen, cameras.image_of(*solved[key], [point[0] + 1.0, *point[1:]]))
			off = math.dist(seen, pixel)
			pixels_off, units_off = max(pixels_off, off), max(units_off, off / unit / bounds[0])
	if units_off > limit:
		raise ValueError(f"a lamp is seen {units_off:.4f} of the width from where the board's pose puts it")
	machines: dict[str, list[str]] = {}
	for key in reads:
		machines.setdefault(views["photos"][key]["locator"].split(",")[0], []).append(key)
	alone = {machine: _fit(seed, solved, {key: reads[key] for key in keys}, pose) for machine, keys in machines.items()}
	moved = {
		"machines": {machine: _apart(places, _places(seed, other)) for machine, other in alone.items()},
		"readers": max(_apart(places, _places(seed, _fit(seed, solved, one, pose))) for one in (first, second)),
		"lenses": max(_apart(places, _places(seed, _fit(seed, {**solved, **views_with(other)}, reads, pose))) for found in states.values() for other in found[1:]),
	}
	worst = max(*moved["machines"].values(), moved["readers"], moved["lenses"])
	if len(machines) < 2 or worst > limit:
		raise ValueError(f"the wheel stands up to {worst:.4f} elsewhere on one machine, for one reader or with another lens")
	checks = {name: math.dist(places[name], drawn[name]) for name in seed["drawn"]}
	if not checks or max(checks.values()) > limit:
		raise ValueError(f"the drawing from above puts a part elsewhere: {checks}")
	return json.dumps({
		"pose": [round(pose[0] / bounds[0], 4), round(pose[1] / bounds[1], 4), round(pose[2], 1), *(round(math.degrees(angle), 1) for angle in pose[3:])],
		"photographs": {key: len(pixels) for key, pixels in reads.items()}, "readers_apart_pixels": round(gap, 1), "largest_pixels": round(pixels_off, 1), "largest_of_width": round(units_off, 4),
		"machines": {machine: {"x": round(other[0] / bounds[0], 4), "y": round(other[1] / bounds[1], 4), "moves": round(moved["machines"][machine], 4)} for machine, other in alone.items()},
		"readers": round(moved["readers"], 4), "lenses": round(moved["lenses"], 4), "drawn": {name: round(value, 4) for name, value in checks.items()},
		"places": {name: [round(value, 3) for value in place] for name, place in places.items()},
	})


def measure(seed: dict[str, Any], views: dict[str, Any], objects: dict[str, Any], drawn: dict[str, Any]) -> dict[str, Any]:
	"""The board's pose, how far anything moves it, and the place of every part. ``drawn`` holds the same parts from the drawing from above."""
	return json.loads(_measure(json.dumps([seed, views, objects, drawn], sort_keys=True)))
