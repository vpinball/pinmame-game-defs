#!/usr/bin/env python3
"""Measure the placements of Mousin' Around! on photographs of its boards and on two drawings of its manual.

``tools/seeds/bally/mousin-around-1989-photo-register.json`` holds the pixel reads. Four bare boards of four owners are fitted by the
outlines of their inserts to the lights that the retained table draws on the same inserts; ``tools/playfield_register.py`` does the
arithmetic and states the rules. Every published coordinate is a measurement, rounded to three decimals. The table's own objects
supply the frame and are compared, not copied.

``drawn`` lists parts that the switch location drawing draws and no photograph measures: the drawing is fitted to the measured
parts, its controls must enclose the part, and the table object named beside it must lie within the limit.

``panel`` holds the Back Panel Assembly drawing, an elevation seen from behind. ``mousin-around-1989-cameras.json`` holds two
photographs of one finished machine, from which ``tools/photo_cameras.py`` locates the letters and the dome on that panel. The
drawing is fitted to them along the panel, each part being left out of the fit that checks it. ``validated`` parts have both
sources within the limit, and stay within it when ``tools/photo_camera_stability.py`` changes lenses and reads. ``drawing_only``
parts have the drawing alone. Both take the y of the board's rear edge, where the panel stands.

    python tools/mousin_around_register.py [--images] [--stability]
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]

import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
from bally_board_register import landmarks, verify_images  # noqa: E402
from playfield_register import HOLD_OUT, MIN_CONTROLS, distance, evaluate, extrapolation_figures, homography, hull, inside, project  # noqa: E402

SEEDS = ROOT / "tools" / "seeds" / "bally"
SEED = SEEDS / "mousin-around-1989-photo-register.json"
CAMERAS = SEEDS / "mousin-around-1989-cameras.json"
DRAWING = "switch-drawing"
ROOT_VARIABLES = {"review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}

Points = dict[str, tuple[float, float]]


def load(path: Path = SEED) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def _on_drawing(seed: dict[str, Any], known: Points, read: str) -> tuple[tuple[float, float], bool]:
	"""Where the switch drawing puts a read, and whether its controls enclose it."""
	page = seed["pages"][DRAWING]
	pixel = tuple(page["reads"][read]["pixel"])
	pairs = [(tuple(control["pixel"]), known[control["object"]]) for control in page["controls"]]
	here = project(homography(pairs), pixel)
	kept = [pair for pair in pairs if distance(pair[1], here) >= HOLD_OUT]
	return project(homography(kept), pixel), len(kept) >= MIN_CONTROLS and inside(pixel, hull([p for p, _ in kept]))


def _line(pairs: list[tuple[float, float]]) -> tuple[float, float]:
	"""Slope and offset of the least-squares line through (pixel, x) pairs."""
	px, x = (sum(values) / len(pairs) for values in zip(*pairs))
	slope = sum((p - px) * (q - x) for p, q in pairs) / sum((p - px) ** 2 for p, _ in pairs)
	return slope, x - slope * px


def camera_objects(photos: dict[str, Any], known: Points, rear: float) -> Points:
	"""The cameras' controls, with y counted from the rear edge of the board."""
	names = {name for photo in photos["photos"].values() for name in photo["controls"].values()}
	return {name: (known[name][0], known[name][1] - rear) for name in names}


def panel(seed: dict[str, Any], photos: dict[str, Any], known: Points, rear: float) -> dict[str, Any]:
	"""Place the parts of the back panel along its width."""
	item = seed["panel"]
	result = photo_cameras.evaluate(photos, camera_objects(photos, known, rear))
	seen = {name: result["parts"][name]["x"] for name in item["validated"].values()}
	pixel = {name: read["pixel"][0] for name, read in item["reads"].items()}
	places = {}
	for placement, name in item["validated"].items():
		slope, offset = _line([(pixel[other], x) for other, x in seen.items() if other != name])
		drawn = slope * pixel[name] + offset
		apart = abs(drawn - seen[name])
		if apart > min(seed["limit"], photos["limit"]):
			raise ValueError(f"{placement}: the photographs put it at x {seen[name]} and the drawing at {drawn:.3f}")
		places[placement] = {"x": seen[name], "y": rear, "part": name, "drawing_x": round(drawn, 3), "apart": round(apart, 4), "located_y": round(result["parts"][name]["located_y"] + rear, 3), "status": "validated"}
	slope, offset = _line([(pixel[name], x) for name, x in seen.items()])
	for placement, name in item["drawing_only"].items():
		places[placement] = {"x": round(slope * pixel[name] + offset, 3), "y": rear, "part": name, "status": "observed"}
	return {"photos": result["photos"], "places": places}


def measure(seed: dict[str, Any], photos: dict[str, Any]) -> dict[str, Any]:
	"""Evaluate both seeds; raises on any claim that the reads do not support."""
	known: Points = {name: (item["x"], item["y"]) for name, item in seed["objects"].items()}
	boards = {key: page for key, page in seed["pages"].items() if key != DRAWING}
	register = {**seed, "pages": boards}
	marks, measured = landmarks(register, known)
	known.update(marks)
	result = evaluate(register, known)
	result["landmarks"] = measured
	for name, item in result["positions"].items():
		if not item["enclosed"] and "extrapolation" not in item:
			raise ValueError(f"{name}: no photograph's controls enclose it")
		item["status"] = "observed" if name in seed["open_circuits"] else "validated"
		known[name] = (item["x"], item["y"])
	pairs = [(tuple(control["pixel"]), known[control["object"]]) for control in seed["pages"][DRAWING]["controls"]]
	transform = homography(pairs)
	result["pages"][DRAWING] = {"controls": len(pairs), "residual_max": round(max(distance(project(transform, pixel), point) for pixel, point in pairs), 4)}
	result["drawn"], result["compared"] = {}, {}
	for name, item in seed["drawn"].items():
		here, enclosed = _on_drawing(seed, known, item["read"])
		offset = round(distance(here, known[item["object"]]), 4)
		if not enclosed or offset > seed["limit"]:
			raise ValueError(f"{name}: the drawing's controls do not enclose it, or it lies {offset} from {item['object']}")
		result["drawn"][name] = {"x": round(here[0], 3), "y": round(here[1], 3), "object": item["object"], "offset": offset, "status": "validated"}
	for name, item in seed["compared"].items():
		here, enclosed = _on_drawing(seed, known, item["read"])
		result["compared"][name] = {"x": round(here[0], 3), "y": round(here[1], 3), "object": item["object"], "offset": round(distance(here, known[item["object"]]), 4), "enclosed": enclosed}
	rear = round(sum(marks[name][1] for name in seed["panel"]["rear_edge"]) / len(seed["panel"]["rear_edge"]), 3)
	result["panel"] = {"rear_edge": rear, **panel(seed, photos, known, rear)}
	result["known"] = known
	return result


def places(result: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Every measured placement with its x, y and status."""
	merged: dict[str, dict[str, Any]] = {}
	for group in (result["positions"], result["drawn"], result["panel"]["places"]):
		if set(group) & set(merged):
			raise ValueError(f"measured twice: {sorted(set(group) & set(merged))}")
		merged.update(group)
	return merged


def stability(seed: dict[str, Any], photos: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
	"""How far the panel's parts move along the panel with other lenses and reads; raises beyond the limit."""
	figures = photo_camera_stability.evaluate(photos, camera_objects(photos, result["known"], result["panel"]["rear_edge"]))
	moved = {name: round(max(item["worst_along"], item["mixed_along"]), 3) for name, item in figures.items()}
	if max(moved.values()) > photos["limit"]:
		raise ValueError(f"parts of the back panel move too far: {moved}")
	return moved


def verify_objects(seed: dict[str, Any], extraction: Path) -> int:
	"""Rebuild the table coordinates of the seed from the extracted table."""
	width, height = bounds = tuple(load(CAMERAS)["bounds"])
	for name, item in seed["objects"].items():
		kind = name.split(".", 1)[0]
		data = json.loads((extraction / "gameitems" / f"{name}.json").read_text(encoding="utf-8"))[kind]
		if kind == "Light":
			xs, ys = ([point[axis] for point in data["drag_points"]] for axis in ("x", "y"))
			x, y = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
		else:
			centre = data["position"] if "position" in data else data["center"]
			x, y = centre["x"], centre["y"]
		if math.dist((x / width, y / height), (item["x"], item["y"])) > 2e-6:
			raise ValueError(f"{name}: the table has it at {(x / width, y / height)} in bounds {bounds}")
	return len(seed["objects"])


def report(seed: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
	"""The register's part of the spatial report."""
	def words(item: dict[str, Any]) -> str:
		return f"{extrapolation_figures(item['extrapolation'])}; the two boards agree within {item['extrapolation']['disagreement']}"
	positions = result["positions"]
	return {
		"back_panel": {
			"drawing_sha256": seed["panel"]["image"]["sha256"], "photographs": result["panel"]["photos"], "rear_edge": result["panel"]["rear_edge"],
			"places": {name: {key: value for key, value in item.items() if key not in ("y",)} for name, item in sorted(result["panel"]["places"].items())},
		},
		"compared_with_the_drawing": result["compared"],
		"drawn": {name: {key: item[key] for key in ("object", "offset", "x", "y")} for name, item in sorted(result["drawn"].items())},
		"extrapolated": {name: words(item) for name, item in sorted(positions.items()) if "extrapolation" in item},
		"landmarks": {name: f"({item['x']}, {item['y']}): {words(item) if 'extrapolation' in item else 'enclosed'}" for name, item in result["landmarks"].items()},
		"limit": seed["limit"],
		"measured_on_boards": len(positions),
		"open_circuits": seed["open_circuits"],
		"pages": {key: {"image_sha256": page["image"]["sha256"], **result["pages"][key]} for key, page in seed["pages"].items()},
		"worst_disagreement_of_two_boards": max(check["offset"] for item in positions.values() for check in item["checks"]),
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--images", action="store_true", help="also check the retained pictures under the evidence roots")
	parser.add_argument("--stability", action="store_true", help="also move the lenses and reads of the panel's photographs")
	args = parser.parse_args()
	seed, photos = load(), load(CAMERAS)
	result = measure(seed, photos)
	if args.images:
		roots = {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()}
		verify_images(seed, roots)
		verify_images({"pages": {**photos["photos"], "panel": seed["panel"]}}, roots)
	if args.stability:
		print(stability(seed, photos, result))
	print(f"{len(result['positions'])} placements measured on boards, {len(result['drawn'])} on the switch drawing, {len(result['panel']['places'])} on the back panel")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
