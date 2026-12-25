#!/usr/bin/env python3
"""Measure Dungeons & Dragons placements on photographs of its boards and on Figure IIa.

``tools/seeds/bally/dungeons-dragons-1987-photo-register.json`` holds the pixel reads. The retained table's playfield picture is the
frame. Three bare boards (a reproduction and two factory boards) are fitted to it by points of the printed artwork, two undersides and the
factory drawing by the placements that the boards and the table give, and two photographs of the raised Bell Tower playfield by its parts.
``tools/playfield_register.py`` does the arithmetic and states the rules.

A position with an ``object`` check on its own placement keeps the table's coordinate, which the pages confirm. One without takes the
measured coordinate, rounded to three decimals. ``drawn`` lists parts that Figure IIa draws and no photograph measures: the drawing's
controls must enclose the part, and the table object named beside it must lie within the limit. A part whose object is its own placement
keeps the table's coordinate.

    python tools/dungeons_dragons_register.py [--images]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]

from bally_board_register import landmarks, verify_images  # noqa: E402
from playfield_register import HOLD_OUT, MIN_CONTROLS, distance, evaluate, extrapolation_figures, homography, hull, inside, project  # noqa: E402

SLUG = "dungeons-dragons-1987"
SEED = ROOT / "tools" / "seeds" / "bally" / f"{SLUG}-photo-register.json"
GEOMETRY = ROOT / "tools" / "seeds" / "bally" / f"{SLUG}-geometry.json"
DEFINITION = ROOT / "machines" / "partial" / "bally" / f"{SLUG}.json"
DRAWING = "figure-iia"
ROOT_VARIABLES = {"manuals": "PINMAME_MANUALS_ROOT", "review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT", "vpx-sources": "PINMAME_VPX_SOURCES_ROOT"}

Points = dict[str, tuple[float, float]]


def load(path: Path = SEED) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def measure(seed: dict[str, Any], recorded: Points, objects: Points) -> dict[str, Any]:
	"""Evaluate the seed; ``recorded`` holds the placements and ``objects`` the table's objects by name."""
	known = {**objects, **recorded}
	for name in (*seed["positions"], *seed["drawn"]):
		if name not in recorded:
			raise ValueError(f"the register measures a placement the definition lacks: {name}")
	marks, measured = landmarks(seed, known)
	known.update(marks)
	result = evaluate(seed, known)
	result["landmarks"] = measured
	for name, item in result["positions"].items():
		if any(check.get("object", name) != name for check in item["checks"]):
			raise ValueError(f"{name}: an object check must name the placement itself")
		if not item["enclosed"] and "extrapolation" not in item:
			raise ValueError(f"{name}: no photograph's controls enclose it")
		item["keeps_table"] = any("object" in check for check in item["checks"])
	result["drawn"] = {}
	for name, item in seed["drawn"].items():
		here = _drawn(seed, known, item["read"], name)
		offset = round(distance(here, known[item["object"]]), 4)
		if offset > seed["limit"]:
			raise ValueError(f"{name}: the drawing lies {offset} from {item['object']}")
		result["drawn"][name] = {"x": round(here[0], 3), "y": round(here[1], 3), "object": item["object"], "offset": offset, "keeps_table": item["object"] == name}
	return result


def _drawn(seed: dict[str, Any], known: Points, read: str, name: str) -> tuple[float, float]:
	"""The place of a drawn part, which the drawing's controls must enclose."""
	page = seed["pages"][DRAWING]
	pixel = tuple(page["reads"][read]["pixel"])
	pairs = [(tuple(control["pixel"]), known[control["object"]]) for control in page["controls"]]
	here = project(homography(pairs), pixel)
	kept = [pair for pair in pairs if distance(pair[1], here) >= HOLD_OUT]
	if len(kept) < MIN_CONTROLS or not inside(pixel, hull([p for p, _ in kept])):
		raise ValueError(f"{name}: the drawing's controls do not enclose it")
	return project(homography(kept), pixel)


def table_objects() -> Points:
	return {name: (item["x"], item["y"]) for name, item in load(GEOMETRY)["objects"].items()}


def placements(definition: dict[str, Any]) -> Points:
	return {point["id"]: (point["x"], point["y"]) for item in definition["inputs"] + definition["outputs"] for point in item["spatial"].get("placements", [])}


def verify(definition: dict[str, Any], seed: dict[str, Any], objects: Points) -> dict[str, Any]:
	"""Measure against the definition's own coordinates; raises on any placement that the register does not support."""
	if seed["machine_id"] != definition["machine"]["id"]:
		raise ValueError(f"the register belongs to {seed['machine_id']}")
	recorded = placements(definition)
	result = measure(seed, recorded, objects)
	for name, item in {**result["positions"], **result["drawn"]}.items():
		if not item["keeps_table"] and recorded[name] != (item["x"], item["y"]):
			raise ValueError(f"{name}: recorded at {recorded[name]} but measured at {(item['x'], item['y'])}")
	return result


def place(seed: dict[str, Any], recorded: Points, objects: Points) -> Points:
	"""The coordinate of every position that does not keep the table's, measured page by page.

	The bare boards need no placement, so they come first; the undersides, the drawing and the Bell Tower pages then use what the boards gave.
	"""
	known = {**objects, **recorded}
	bare = {key: page for key, page in seed["pages"].items() if not any("object" in control for control in page.get("controls", []))}
	first = {
		name: {"page": item["page"], "read": item["read"], "checks": [check for check in item["checks"] if check.get("page") in bare]}
		for name, item in seed["positions"].items() if item["page"] in bare and not any("object" in check for check in item["checks"])
	}
	placed = {name: (item["x"], item["y"]) for name, item in evaluate({**seed, "pages": bare, "positions": first}, known)["positions"].items()}
	known.update(placed)
	result = measure(seed, {**recorded, **placed, **{name: recorded.get(name, (0.0, 0.0)) for name in seed["positions"] if name not in placed}}, objects)
	return {name: (item["x"], item["y"]) for name, item in {**result["positions"], **result["drawn"]}.items() if not item["keeps_table"]}


def report(seed: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
	"""The register's part of the spatial report."""
	def words(item: dict[str, Any]) -> str:
		data = item["extrapolation"]
		return f"{extrapolation_figures(data)}; the two boards agree within {data['disagreement']}"
	positions = result["positions"]
	return {
		"confirmed_table_positions": sorted(name for name, item in positions.items() if item["keeps_table"]),
		"drawn": {name: {key: item[key] for key in ("object", "offset", "x", "y")} for name, item in sorted(result["drawn"].items())},
		"extrapolated": {name: words(item) for name, item in sorted(positions.items()) if "extrapolation" in item},
		"landmarks": {name: f"({item['x']}, {item['y']}): {words(item)}" for name, item in result["landmarks"].items()},
		"limit": seed["limit"],
		"measured_positions": sorted(name for name, item in positions.items() if not item["keeps_table"]),
		"pages": {key: {"image_sha256": page["image"]["sha256"], **result["pages"][key]} for key, page in seed["pages"].items()},
		"worst_page_offset": max(check["offset"] for item in positions.values() for check in item["checks"] if "page" in check),
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--images", action="store_true", help="also check the retained pictures under the evidence roots")
	args = parser.parse_args()
	seed = load()
	result = verify(load(DEFINITION), seed, table_objects())
	if args.images:
		verify_images(seed, {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()})
	print(f"{len(result['positions'])} placements agree with the photo register, {len(result['drawn'])} with the drawing and the table")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
