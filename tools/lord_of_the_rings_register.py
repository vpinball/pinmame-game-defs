"""Placements of Stern The Lord of the Rings (2003) measured on a bare board and on the manual's wiring drawing.

``lord-of-the-rings-2003-register.json`` holds four pages of a playfield register (``playfield_register.py``): a scan of a bare board,
the vector wiring page of the manual, a photograph of a wired underside and one of an assembled playfield from above. The scan, the
wiring page and the view from above are tied to the lamps, the underside only to holes and slots of the scan.

A place counts as checked when two of these pages show it independently. ``positions`` are such parts. ``held`` are parts under the board
that stand off it or are hidden, so a photograph shifts or misses them; the wiring page places them, and the screws that hold the same
assembly are found on the underside at the place where that page draws them. ``openings`` are parts that have to stand in a certain
opening of the board. ``confirmed`` are places measured elsewhere that a photograph shows too. ``drawn`` parts are shown by the
manual alone.
"""

from __future__ import annotations

import hashlib
import math
import os
from pathlib import Path
from typing import Any

import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
REGISTER_SEED = "tools/seeds/stern/lord-of-the-rings-2003-register.json"
DRIVER = "lotr"
# How far a held part may lie from the screws of its assembly: the length of a flipper assembly.
ASSEMBLY = 0.2
EDGE_TOLERANCE = 0.05
RAMP_LIMIT = 4.0

Point = tuple[float, float]


def _round(point: Point) -> dict[str, float]:
	return {"x": round(point[0], 3), "y": round(point[1], 3)}


def _in_opening(point: Point, outline: list[Point]) -> bool:
	crossed = False
	for (ax, ay), (bx, by) in zip(outline, outline[1:] + outline[:1]):
		if (ay > point[1]) != (by > point[1]) and point[0] < (bx - ax) * (point[1] - ay) / (by - ay) + ax:
			crossed = not crossed
	return crossed


def _resolved(seed: dict[str, Any], objects: dict[str, Point]) -> tuple[dict[str, Any], dict[str, Point]]:
	"""The seed with every control tied to an object; the parts read on the bare board become objects."""
	board = register.homography(register._pairs(seed, "board", objects))
	known = dict(objects) | {name: tuple(place) for name, place in seed["table_objects"].items()} | {f"board:{name}": register.project(board, tuple(read["pixel"])) for name, read in seed["pages"]["board"]["reads"].items()}
	pages = {}
	for key, page in seed["pages"].items():
		controls = []
		for control in page["controls"]:
			if "page" in control:
				if control["page"] != "board" or key == "board":
					raise ValueError(f"{key}: a control may only be tied to a lamp or to the bare board")
				control = {"pixel": control["pixel"], "object": f"board:{control['read']}"}
			controls.append(control)
		pages[key] = page | {"controls": controls}
	return seed | {"pages": pages}, known


def ramp_switch(seed: dict[str, Any]) -> dict[str, Any]:
	"""Carry the ramp's switch from the ramp parts page to the same ramp on the switch location drawing."""
	ramp = seed["ramp"]
	pairs = [(tuple(item["pixel"]), tuple(item["target"])) for item in ramp["features"]]
	worst = max(register._left_out(pairs))
	if worst > RAMP_LIMIT:
		raise ValueError(f"the two drawings of the ramp disagree by {worst:.1f} pixels")
	x, y = register.project(register.homography(pairs), tuple(ramp["part"]["pixel"]))
	return {"pixel": [round(x, 1), round(y, 1)], "features": len(pairs), "leave_one_out_max": round(worst, 1)}


def measure(objects: dict[str, Point], root: Path = ROOT) -> dict[str, Any]:
	"""Run every check. ``objects`` holds the lamps as ``lamp-<number>`` and the ring's LEDs as ``led-<designator>``.

	Returns the figures of the pages and, per part, its place and what shows it. Raises when a check fails.
	"""
	seed, known = _resolved(load_json(root / REGISTER_SEED), objects)
	wiring.refuse_repeated_controls(seed)
	figures = register.evaluate(seed, known)
	result: dict[str, Any] = {"pages": figures["pages"], "limit": seed["limit"], "checked": {}, "held": {}, "in_opening": {}, "confirmed": wiring.confirm(seed, known), "drawn": {}, "ramp_switch": ramp_switch(seed)}
	for name, item in figures["positions"].items():
		# Beyond the lamps a place needs the register's terms for extrapolation, or an object of a table, whose frame reaches everywhere.
		if not item["enclosed"] and "extrapolation" not in item and not any("object" in check for check in item["checks"]):
			raise ValueError(f"{name}: the controls do not enclose it")
		result["checked"][name] = {key: item[key] for key in ("x", "y", "page", "checks", "extrapolation") if key in item}

	def on_wiring(name: str) -> Point:
		point, enclosed = wiring.locate(seed, known, "wiring-ends", name)
		if not enclosed:
			raise ValueError(f"{name}: the controls of the wiring page do not enclose it")
		return point

	for name, screws in seed["held"].items():
		point = on_wiring(name)
		for screw in screws:
			if math.dist(point, on_wiring(screw)) > ASSEMBLY:
				raise ValueError(f"{name}: {screw} is too far away to hold it")
		result["held"][name] = _round(point) | {"screws": {screw: result["checked"][screw]["checks"][0]["offset"] for screw in screws}}
	board = register.homography(register._pairs(seed, "board", known))
	for name, opening in seed["openings"]["parts"].items():
		point = on_wiring(name)
		if not _in_opening(point, [register.project(board, tuple(pixel)) for pixel in seed["openings"]["outlines"][opening]]):
			raise ValueError(f"{name}: it does not stand in the opening {opening}")
		result["in_opening"][name] = _round(point) | {"opening": opening}
	for name in seed["drawn"]:
		result["drawn"][name] = _round(on_wiring(name))
	return result


def report(figures: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and of every check."""
	seed = load_json(root / REGISTER_SEED)
	pages = {key: {"locator": page["locator"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()}
	return {"seed": REGISTER_SEED, "limit": seed["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"], "pages": pages, **{key: figures[key] for key in ("checked", "held", "in_opening", "confirmed", "drawn", "ramp_switch")}}


def verify_drawing(page: dict[str, Any], pdf: Path) -> None:
	"""Raise unless every point of the wiring page is drawn there."""
	circles, paths, _ = wiring.read_pdf(pdf, page["pdf_page"])
	centres = [circle["point"] for circle in circles]
	ends = [end for path in paths for end in path["ends"]]
	marks = centres + ends
	for name, read in page["reads"].items():
		if "ends" in read:
			points, target = read["ends"], ends
			middle = tuple(sum(point[axis] for point in points) / len(points) for axis in (0, 1))
		elif "boxes" in read or "extent" in read:
			points, target = [], marks
			boxes = read.get("boxes") or [read["extent"]]
			for box in boxes:
				if any(min(abs(path["box"][side] - box[side]) for path in paths) > EDGE_TOLERANCE for side in range(4)):
					raise ValueError(f"{name}: the page draws no such outline")
			middle = tuple((min(box[axis] for box in boxes) + max(box[axis + 2] for box in boxes)) / 2 for axis in (0, 1))
		else:
			points, target, middle = [read["pixel"]], centres, tuple(read["pixel"])
		if any(min(math.dist(point, mark) for mark in target) > EDGE_TOLERANCE for point in points) or math.dist(middle, read["pixel"]) > EDGE_TOLERANCE:
			raise ValueError(f"{name}: the page does not draw it at {read['pixel']}")
	for control in page["controls"]:
		if min(math.dist(control["pixel"], centre) for centre in centres) > EDGE_TOLERANCE:
			raise ValueError(f"wiring: no drawn part is at the control {control['pixel']}")


def verify_external(root: Path = ROOT) -> None:
	"""Check the pages against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("manuals", "PINMAME_MANUALS_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed = load_json(root / REGISTER_SEED)
	if "review-artifacts" in roots:
		retained = seed["retained_artifacts"]
		if check_manifest(roots["review-artifacts"] / retained["directory"], DRIVER) != retained["manifest_sha256"]:
			raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for key, page in seed["pages"].items():
		image = page["image"]
		if image["root"] not in roots:
			continue
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != image["sha256"]:
			raise RuntimeError(f"{key}: picture absent or changed: {image['path']}")
		if "pdf_page" in page:
			try:
				import pymupdf  # noqa: F401
			except ImportError:
				continue
			verify_drawing(page, path)
