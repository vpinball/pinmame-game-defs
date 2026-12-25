"""Raised lights of Stern The Lord of the Rings (2003) on photographs of two assembled machines.

``lord-of-the-rings-2003-photographs.json`` holds the photographs, the points that tie each to a scan of a bare board, and the pixels at which
two readers, each without knowledge of the other's reads, found the bulbs along the top of the back panel and the rims of the two light
reflectors over the return lanes. ``measure`` fits every photograph with several lenses (``tron_panel_stability.py``), since points on the
flat board fix a lens only loosely, and compares

- each back-panel bulb with its place on the manual's drawing: the largest distance along the panel over all lenses with the read error, and
  how far in front of or behind the rear edge the photographs put it;
- the mouth of each reflector, halfway between the ends of its rim, with the mouth on the manual's drawing.
"""

from __future__ import annotations

import itertools
import math
import os
from pathlib import Path
from typing import Any

import drawing_callouts
import lord_of_the_rings_register as playfield_register
import photo_cameras
import tron_panel_stability as stability
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
SEED = "tools/seeds/stern/lord-of-the-rings-2003-photographs.json"
DRIVER = "lotr"

Point = tuple[float, float]


def _cameras(seed: dict[str, Any], objects: dict[str, Point], root: Path) -> dict[str, dict[str, Any]]:
	"""Every photograph's camera per lens. The controls are points of the scanned board that the photograph shows too."""
	scan, known = playfield_register._resolved(load_json(root / playfield_register.REGISTER_SEED), objects)
	board = playfield_register.register.homography(playfield_register.register._pairs(scan, "board", known))
	width, height = seed["bounds"]
	result = {}
	for key, photo in seed["photos"].items():
		controls = []
		for pixel, on_scan in photo["controls"]:
			x, y = playfield_register.register.project(board, tuple(on_scan))
			controls.append((tuple(pixel), [x * width, y * height, 0.0]))
		size = (photo["image"]["width"], photo["image"]["height"])
		cameras = stability.cameras({"size": size, "start": photo["start"], "focal": photo["focal"], "controls": controls})
		offsets = [math.dist(photo_cameras.image_of(cameras["with distortion"][0], size, point), pixel) for pixel, point in controls]
		if max(offsets) > seed["pixel_limit"]:
			raise ValueError(f"{key}: a control lies {max(offsets):.1f} pixels from its image")
		result[key] = {"cameras": cameras, "controls": len(controls), "rms_pixels": round(math.sqrt(sum(o * o for o in offsets) / len(offsets)), 1)}
	return result


def _reads(part: dict[str, Any]) -> dict[str, tuple[Point, Point]]:
	return {key: (tuple(first), tuple(second)) for key, (first, second) in part.items()}


def _places(views: dict[str, dict[str, Any]], reads: dict[str, tuple[Point, Point]], bounds: Point, near: Point) -> tuple[list[list[list[float]]], float]:
	"""Per lens the places of every mixture of the two readers' reads, and the largest distance from a read to the image of its place."""
	places, off = [], 0.0
	for lens in stability.LENSES:
		mixtures = []
		for choice in itertools.product(*reads.values()):
			place, distance = stability._solve([(*views[key]["cameras"][lens], pixel) for key, pixel in zip(reads, choice)], bounds, [near[0] * bounds[0], near[1] * bounds[1], -80.0])
			mixtures.append(place)
			off = max(off, distance)
		places.append(mixtures)
	return places, off


def _reflector(part: dict[str, Any], views: dict[str, dict[str, Any]], bounds: Point, page: Any) -> dict[str, Any]:
	"""The mouth of a reflector on the photographs and on the drawing."""
	drawn = [drawing_callouts.apply(page, pixel) for pixel in part["drawn_rim"]]
	ends = {name: _places(views, _reads(reads), bounds, drawn[-1]) for name, reads in part["ends"].items()}
	names = list(ends)
	# The same lens and the same mixture for both ends: a photograph has one lens, and a reader read both.
	mouths = [
		[sum(place[axis] for place in both) / len(names) for axis in range(3)]
		for lens in zip(*(ends[name][0] for name in names)) for both in zip(*lens)
	]
	target = [sum(point[axis] for point in drawn) / len(drawn) for axis in (0, 1)] if len(names) == 2 else drawn[part["seen_end"]]
	distances = [math.dist(mouth[:2], target) for mouth in mouths]
	middle = [sum(mouth[axis] for mouth in mouths) / len(mouths) for axis in range(3)]
	return {
		"x": round(middle[0], 3), "y": round(middle[1], 3), "height": round(middle[2]), "seen": "the middle of the rim" if len(names) == 2 else "one end of the rim",
		"drawn": [round(value, 3) for value in target], "offset": {"least": round(min(distances), 3), "largest": round(max(distances), 3)},
		"largest_pixels_off": round(max(off for _, off in ends.values()), 1),
	}


def measure(objects: dict[str, Point], callouts: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""``objects`` as for the register; ``callouts`` is the callout seed, which holds the drawings' places."""
	seed = load_json(root / SEED)
	bounds = tuple(seed["bounds"])
	views = _cameras(seed, objects, root)
	panel = {}
	for name, part in seed["panel"].items():
		drawn = callouts["elevation_measurements"][name]["normalized"][0]
		reads = _reads(part)
		if len(reads) < 2:
			panel[name] = {"other_source_x": drawn, "photographs": len(reads)}
			continue
		result = stability.stability({key: view["cameras"] for key, view in views.items()}, reads, bounds)
		panel[name] = {"photographs": len(reads)} | stability.along(result, drawn)
		if stability.passes(panel[name], seed["limit"]):
			raise ValueError(f"{name}: the photographs hold it in place now; its status has to be decided again")
	page = callouts["pages"][seed["drawing_page"]]
	transform = drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in page["controls"]])
	reflectors = {name: _reflector(part, views, bounds, transform) for name, part in seed["reflectors"].items()}
	return {"limit": seed["limit"], "photos": {key: {"controls": view["controls"], "rms_pixels": view["rms_pixels"]} for key, view in views.items()}, "panel": panel, "reflectors": reflectors}


def report(figures: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	seed = load_json(root / SEED)
	photos = {key: {"locator": photo["locator"], "image": photo["image"], **figures["photos"][key]} for key, photo in seed["photos"].items()}
	return {"seed": SEED, "limit": seed["limit"], "lenses": list(stability.LENSES), "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"photos": photos, "panel": figures["panel"], "reflectors": figures["reflectors"]}


def verify_external(root: Path = ROOT) -> bool:
	"""Check the retained photographs when the evidence roots are configured; returns whether it did."""
	seed = load_json(root / SEED)
	manuals = os.environ.get(seed["retained_artifacts"]["root_variable"])
	if not manuals:
		return False
	if check_manifest(Path(manuals) / seed["retained_artifacts"]["directory"], DRIVER) != seed["retained_artifacts"]["manifest_sha256"]:
		raise ValueError("the retained gallery photographs differ from the seed's manifest")
	return True
