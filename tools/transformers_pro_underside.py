"""Parts under the playfield of Stern Transformers Pro (2011) on three photographs of one machine.

``transformers-pro-2011-underside.json`` holds the photographs, the drilled holes that tie each to the scan of the bare board, and the
pixels at which two readers, each without knowledge of the other's reads, found the holes and the parts. Coils and motors hang well below
the board, so one photograph shows them beside their place; ``measure`` finds each part where the lines of sight of two photographs meet.

The photographs look almost square on to the board, which leaves their focal length open. So each part is located with every focal length
of the seed, always the same for all three photographs, once without lens distortion and once with the distortion that fits best. A part
holds its place when it stays within the seed's limit of the drawing of the playfield bottom, whatever the lens and with every read moved
by the readers' largest disagreement in the directions that hurt most.
"""

from __future__ import annotations

import itertools
import math
import os
from pathlib import Path
from typing import Any, Callable

import photo_cameras
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
SEED = "tools/seeds/stern/transformers-pro-2011-underside.json"
DRIVER = "tf_180"

Point = tuple[float, float]


def _middle(reads: list[list[float]]) -> Point:
	return tuple(sum(values) / len(reads) for values in zip(*reads, strict=True))


def _camera(start: list[float], size: Point, controls: list[tuple[Point, list[float]]], focal: float, distorted: bool) -> list[float]:
	"""The camera with a given focal length, in lengths of the picture's long side."""
	first = [focal * max(size) / 1000]
	plain = photo_cameras.solve_camera([*first, 0.0, *start], size, controls, focal)
	if not distorted:
		return plain

	def residuals(free: list[float]) -> list[float]:
		return [seen - read for pixel, point in controls for seen, read in zip(photo_cameras.image_of(first + free, size, point), pixel)]

	return first + photo_cameras.least_squares(residuals, plain[1:], photo_cameras.CAMERA_STEPS[1:])


def _cameras(seed: dict[str, Any], on_board: Callable[[Point], Point]) -> dict[str, dict[str, Any]]:
	width, height = seed["bounds"]
	holes = {name: on_board(tuple(pixel)) for name, pixel in seed["holes"].items()}
	result = {}
	for key, photo in seed["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = [(_middle(reads), [holes[name][0] * width, holes[name][1] * height, 0.0]) for name, reads in photo["controls"].items()]
		if len(controls) < photo_cameras.MIN_CONTROLS:
			raise ValueError(f"{key}: a camera needs at least {photo_cameras.MIN_CONTROLS} controls")
		lenses = {(focal, distorted): (_camera(photo["start"], size, controls, focal, distorted), size) for focal in seed["focal_lengths"] for distorted in (False, True)}
		offsets = [math.dist(photo_cameras.image_of(*camera, point), pixel) for camera in lenses.values() for pixel, point in controls]
		if max(offsets) > seed["pixel_limit"]:
			raise ValueError(f"{key}: a hole lies {max(offsets):.1f} pixels from its image")
		result[key] = {"cameras": lenses, "controls": len(controls), "largest_pixels": round(max(offsets), 1)}
	return result


def _solve(views: list[tuple[list[float], Point, Point]], start: list[float]) -> list[float]:
	def residuals(point: list[float]) -> list[float]:
		return [seen - read for camera, size, pixel in views for seen, read in zip(photo_cameras.image_of(camera, size, point), pixel)]

	return photo_cameras.least_squares(residuals, start, [1.0, 1.0, 1.0])


def _reach(views: list[tuple[list[float], Point, Point]], point: list[float], bounds: Point) -> list[Point]:
	"""How far one pixel more in each read coordinate moves the part, in normalized x and y."""
	moves = []
	for index, (camera, size, (u, v)) in enumerate(views):
		for pixel in ((u + 1, v), (u, v + 1)):
			there = _solve([*views[:index], (camera, size, pixel), *views[index + 1 :]], point)
			moves.append(tuple((there[axis] - point[axis]) / bounds[axis] for axis in (0, 1)))
	return moves


def _worst(place: Point, moves: list[Point], error: float, other: Point) -> float:
	"""The largest distance from ``other`` with every read moved by ``error`` pixels in the direction that hurts most."""
	offset = (place[0] - other[0], place[1] - other[1])
	directions = [(math.cos(math.tau * i / 36), math.sin(math.tau * i / 36)) for i in range(36)]
	return max(
		offset[0] * x + offset[1] * y + error * sum(math.hypot(*(move[0] * x + move[1] * y for move in moves[i : i + 2])) for i in range(0, len(moves), 2))
		for x, y in directions
	)


def _part(reads: dict[str, list[list[float]]], views: dict[str, dict[str, Any]], drawn: Point | None, bounds: Point) -> dict[str, Any]:
	"""One part's place and how far it can be from the drawn one; a part that is not drawn is compared with its own middle place."""
	if len(reads) < 2:
		raise ValueError("a part below the board needs two photographs")
	error = max(1.0, *(math.dist(*pair) for pair in reads.values()))
	found = []
	for lens in next(iter(views.values()))["cameras"]:
		sights = [(*views[key]["cameras"][lens], _middle(pair)) for key, pair in reads.items()]
		found.append((sights, _solve(sights, [bounds[0] / 2, bounds[1] / 2, 60.0])))
	places = [(point[0] / bounds[0], point[1] / bounds[1]) for _, point in found]
	other = drawn or _middle(places)
	depths, worst, mixed = [], [], []
	for (sights, point), place in zip(found, places):
		depths.append(point[2])
		worst.append(_worst(place, _reach(sights, point, bounds), error, other))
		for choice in itertools.product(*reads.values()):
			there = _solve([(camera, size, tuple(pixel)) for (camera, size, _), pixel in zip(sights, choice)], point)
			mixed.append(math.dist((there[0] / bounds[0], there[1] / bounds[1]), other))
	return {
		"photographs": list(reads), "read_error_pixels": round(error, 1),
		"x": round(sum(x for x, _ in places) / len(places), 3), "y": round(sum(y for _, y in places) / len(places), 3),
		"x_range": [round(min(x for x, _ in places), 3), round(max(x for x, _ in places), 3)],
		"y_range": [round(min(y for _, y in places), 3), round(max(y for _, y in places), 3)],
		"depth_below_board": [round(min(depths)), round(max(depths))], **({"drawn": [round(value, 3) for value in drawn]} if drawn else {}),
		"worst_offset": {
			"lenses": round(max(math.dist(place, other) for place in places), 3),
			"lenses_and_read_error": round(max(worst), 3), "lenses_and_mixed_reads": round(max(mixed), 3)},
	}


def measure(on_board: Callable[[Point], Point], on_drawing: Callable[[Point], Point], root: Path = ROOT) -> dict[str, Any]:
	"""``on_board`` turns a pixel of the board scan into a normalized point, ``on_drawing`` one of the drawing of the playfield bottom."""
	seed = load_json(root / SEED)
	bounds, limit = tuple(seed["bounds"]), seed["limit"]
	views = _cameras(seed, on_board)
	parts = {}
	for name, part in seed["parts"].items():
		entry = _part(part["reads"], views, on_drawing(_middle(part["drawn"])) if "drawn" in part else None, bounds)
		entry["holds"] = entry["worst_offset"]["lenses_and_read_error"] <= limit
		parts[name] = {"what": part["what"], **entry}
	return {"limit": limit, "photos": {key: {"controls": view["controls"], "largest_pixels": view["largest_pixels"]} for key, view in views.items()}, "parts": parts}


def report(figures: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	seed = load_json(root / SEED)
	photos = {key: {"locator": photo["locator"], "image": photo["image"], **figures["photos"][key]} for key, photo in seed["photos"].items()}
	return {**figures, "seed": SEED, "focal_lengths": seed["focal_lengths"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"], "photos": photos}


def verify_external(root: Path = ROOT) -> bool:
	"""Check the retained photographs when the evidence root is configured; returns whether it did."""
	retained = load_json(root / SEED)["retained_artifacts"]
	manuals = os.environ.get(retained["root_variable"])
	if not manuals:
		return False
	if check_manifest(Path(manuals) / retained["directory"], DRIVER) != retained["manifest_sha256"]:
		raise ValueError("the retained sale photographs differ from the seed's manifest")
	return True
