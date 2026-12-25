"""Raised lights of Stern Transformers Limited Edition (2011) on photographs of four assembled machines.

``transformers-limited-edition-2011-photographs.json`` holds the photographs, the points that tie each to the scan of the bare board, and
the pixels at which two readers, each without knowledge of the other's reads, found the bulbs and the dome of the back panel and the two
flasher caps above the slingshots. ``measure`` fits every photograph with several lenses (``tron_panel_stability.py``), since points on the
flat board fix a lens only loosely, and tests

- each light of the back panel. It holds its place when the two photographs of machine 1 put it on the panel and within the limit of the
  published place, whatever the lens and the reads, and both other sources agree within the limit: single photographs of two more machines,
  taken anywhere on the panel's depth, and the drawing of the panel, whose printed sheet is as wide as its right end on machine 2 allows;
- each flasher cap: the point where the lines of sight meet, against its place on the assembly drawing.
"""

from __future__ import annotations

import itertools
import math
import os
from pathlib import Path
from typing import Any, Callable

import photo_cameras
import tron_panel_stability as stability
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
SEED = "tools/seeds/stern/transformers-limited-edition-2011-photographs.json"
DRIVER = "tf_180h"
DEPTHS = (-photo_cameras.PANEL_DEPTH, 0.0, photo_cameras.PANEL_DEPTH)

Point = tuple[float, float]


def _cameras(seed: dict[str, Any], on_board: Callable[[Point], Point]) -> dict[str, dict[str, Any]]:
	"""Every photograph's camera per lens. The controls are points of the scanned board that the photograph shows too."""
	width, height = seed["bounds"]
	result = {}
	for key, photo in seed["photos"].items():
		controls = []
		for pixel, on_scan in photo["controls"]:
			x, y = on_board(tuple(on_scan))
			controls.append((tuple(pixel), [x * width, y * height, 0.0]))
		size = (photo["image"]["width"], photo["image"]["height"])
		cameras = stability.cameras({"size": size, "start": photo["start"], "focal": photo["focal"], "controls": controls})
		offsets = [math.dist(photo_cameras.image_of(cameras["with distortion"][0], size, point), pixel) for pixel, point in controls]
		if max(offsets) > seed["pixel_limit"]:
			raise ValueError(f"{key}: a control lies {max(offsets):.1f} pixels from its image")
		result[key] = {"cameras": cameras, "controls": len(controls), "rms_pixels": round(math.sqrt(sum(o * o for o in offsets) / len(offsets)), 1)}
	return result


def _reads(part: dict[str, Any], keys: list[str]) -> dict[str, tuple[Point, Point]]:
	return {key: (tuple(part[key][0]), tuple(part[key][1])) for key in keys}


def _along_the_panel(cameras: dict[str, Any], pixels: list[Point], bounds: Point) -> list[float]:
	"""The least and largest x of a point of the panel that one photograph shows, over the lenses, the reads and the panel's depth."""
	found = []
	for (camera, size), pixel, depth in itertools.product(cameras.values(), pixels, DEPTHS):
		def residuals(point: list[float]) -> list[float]:
			return [seen - read for seen, read in zip(photo_cameras.image_of(camera, size, [point[0], depth * bounds[1], point[1]]), pixel)]

		point = photo_cameras.least_squares(residuals, [bounds[0] / 2, -300.0], [1.0, 1.0])
		if math.hypot(*residuals(point)) > 0.1:
			raise ValueError("a line of sight does not meet the back panel")
		found.append(point[0] / bounds[0])
	return [round(min(found), 3), round(max(found), 3)]


def _worst(reach: list[float], published: float) -> float:
	return round(max(abs(x - published) for x in reach), 3)


def _drawn(seed: dict[str, Any], views: dict[str, dict[str, Any]], bounds: Point) -> dict[str, Any]:
	"""The reach of each hole of the printed sheet, which stands centred on the board and is at most as wide as the board."""
	drawing = seed["panel_drawing"]
	ends = {key: _along_the_panel(views[key]["cameras"], [tuple(pixel)], bounds) for key, pixel in drawing["right_end_on_photographs"].items()}
	widths = [2 * (min(low for low, _ in ends.values()) - 0.5), 1.0]
	start, end = drawing["sheet"]
	middle = (start + end) / 2
	reach = {number: sorted(0.5 + (hole - middle) / (end - start) * width for width in widths) for number, hole in enumerate(drawing["holes"], 1)}
	return {"locator": drawing["locator"], "right_end": ends, "sheet_width": [round(width, 3) for width in widths], "x": {number: [round(x, 3) for x in pair] for number, pair in reach.items()}}


def measure(on_board: Callable[[Point], Point], drawn: Callable[[str], Point], published: dict[str, Point], root: Path = ROOT) -> dict[str, Any]:
	"""``on_board`` turns a pixel of the board scan into a normalized point, ``drawn`` names a part of the assembly drawing."""
	seed = load_json(root / SEED)
	bounds, limit = tuple(seed["bounds"]), seed["panel_limit"]
	views = _cameras(seed, on_board)
	by_photo = {key: view["cameras"] for key, view in views.items()}
	sheet = _drawn(seed, views, bounds)
	panel = {}
	for name, part in seed["panel"].items():
		x = published[name][0]
		entry: dict[str, Any] = {"published_x": x, "pairs": {}}
		for machine, keys in seed["panel_pairs"].items():
			if all(key in part for key in keys):
				entry["pairs"][machine] = stability.along(stability.stability(by_photo, _reads(part, keys), bounds), x)
				entry["pairs"][machine]["holds"] = stability.passes(entry["pairs"][machine], limit)
		entry["alone"] = {key: _along_the_panel(by_photo[key], [tuple(pixel) for pixel in part[key]], bounds) for key in seed["panel_alone"]}
		offsets = [_worst(reach, x) for reach in entry["alone"].values()]
		if name.startswith("gi."):
			entry["drawing"] = sheet["x"][int(name[-1])]
			offsets.append(_worst(entry["drawing"], x))
		else:
			offsets.append(math.inf)  # The panel's drawing shows the dome's hole behind the sheet, not on it.
		entry["other_sources_worst_offset"] = max(offset for offset in offsets if offset != math.inf)
		entry["holds"] = entry["pairs"].get("machine 1", {}).get("holds", False) and max(offsets) <= limit
		panel[name] = entry
	caps = {}
	for name, part in seed["caps"].items():
		place = drawn(part["drawn"])
		result = stability.stability(by_photo, _reads(part["reads"], list(part["reads"])), bounds)
		rows = result["lenses"]
		caps[name] = {
			"photographs": len(part["reads"]), "read_error_pixels": round(result["read_error"], 1), "largest_pixels_off": round(max(row["pixels_off"] for row in rows), 1),
			"x": round(sum(row["x"] for row in rows) / len(rows), 3), "y": round(sum(row["y"] for row in rows) / len(rows), 3), "drawn": [round(value, 3) for value in place],
			"worst_offset": {
				"lenses": round(max(math.dist((row["x"], row["y"]), place) for row in rows), 3),
				"lenses_and_read_error": round(max(math.hypot(abs(row["x"] - place[0]) + row["x_reach"], abs(row["y"] - place[1]) + row["y_reach"]) for row in rows), 3)},
		}
	return {"panel_limit": limit, "photos": {key: {"controls": view["controls"], "rms_pixels": view["rms_pixels"]} for key, view in views.items()}, "panel_drawing": sheet, "panel": panel, "caps": caps}


def report(figures: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	seed = load_json(root / SEED)
	photos = {key: {"machine": photo["machine"], "locator": photo["locator"], "image": photo["image"], **figures["photos"][key]} for key, photo in seed["photos"].items()}
	return {**figures, "seed": SEED, "lenses": list(stability.LENSES), "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"], "photos": photos}


def verify_external(root: Path = ROOT) -> bool:
	"""Check the retained photographs when the evidence root is configured; returns whether it did."""
	retained = load_json(root / SEED)["retained_artifacts"]
	manuals = os.environ.get(retained["root_variable"])
	if not manuals:
		return False
	if check_manifest(Path(manuals) / retained["directory"], DRIVER) != retained["manifest_sha256"]:
		raise ValueError("the retained sale photographs differ from the seed's manifest")
	return True
