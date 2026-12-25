#!/usr/bin/env python3
"""Measure placements of Gladiators on photographs of its boards and machines.

``tools/seeds/gottlieb/gladiators-1993-photo-register.json`` holds the pixel reads of the flat pictures. The frame is the drilled
playfield picture of the retained table; every photograph is fitted to inserts and holes read on that picture, and a photograph of a
real bare board fits it closely. ``tools/playfield_register.py`` does the arithmetic and states the rules for ``positions``: a part
stands where the picture draws its hole, or where one underside shows its blade, and photographs of the sockets, holes and blades of
other machines must agree. A part beyond a photograph's controls needs an ``extrapolation`` claim.

``-cameras.json`` holds photographs of complete machines for ``tools/photo_cameras.py``. It places the parts that stand above the board:
three of the four lamps of the left billboard, two spot targets and the three drop targets. The dome beside the spot targets, which the
factory's switch card confirms, checks the cameras and carries their controls to the left. The billboard's fourth lamp lies outside
them, so nothing here places it.

    python tools/gladiators_register.py [--images] [--stability]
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

import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
from bally_board_register import verify_images  # noqa: E402
from playfield_register import evaluate  # noqa: E402

SEEDS = ROOT / "tools" / "seeds" / "gottlieb"
SEED = SEEDS / "gladiators-1993-photo-register.json"
CAMERAS = SEEDS / "gladiators-1993-cameras.json"
FRAME = "table-picture"
ROOT_VARIABLES = {"review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT", "vpx-sources": "PINMAME_VPX_SOURCES_ROOT"}
# Raised parts and the placement each gives.
RAISED = {
	"lamp.matrix-95.emitter": "billboard-95", "lamp.matrix-96.emitter": "billboard-96", "lamp.matrix-97.emitter": "billboard-97",
	"switch.matrix-15.sensor": "drop-1", "switch.matrix-25.sensor": "drop-2", "switch.matrix-35.sensor": "drop-3",
	"switch.matrix-95.sensor": "spot-95", "switch.matrix-104.sensor": "spot-104",
}
# Coils that act on a measured part.
FOLLOWS = {"device.right-upkicker-coil.effect": "switch.matrix-32.sensor", "device.3-bank-drop-target-reset.effect": "switch.matrix-25.sensor"}
CHECKED_DOME = "dome-star-14"
# How far ``stability`` finds each raised part to move, so the report can say it without solving every camera again.
MOVED = {
	"dome-star-14": 0.014, "billboard-95": 0.009, "billboard-96": 0.009, "billboard-97": 0.008, "spot-95": 0.004, "spot-104": 0.005,
	"drop-1": 0.009, "drop-2": 0.009, "drop-3": 0.009,
}


def load(path: Path = SEED) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def camera_objects(seed: dict[str, Any], dome: tuple[float, float]) -> dict[str, tuple[float, float]]:
	"""The picture's points as controls of the cameras, and the flash dome that the switch card confirms."""
	page = seed["pages"][FRAME]
	width, height = page["image"]["width"], page["image"]["height"]
	points = {f"picture.{name}": (read["pixel"][0] / width, read["pixel"][1] / height) for name, read in page["reads"].items()}
	return {**points, "picture.fl14": dome}


def measure(seed: dict[str, Any], cameras: dict[str, Any], dome: tuple[float, float]) -> dict[str, Any]:
	"""Evaluate both seeds; raises on any claim that the reads do not support."""
	result = evaluate(seed, {})
	for name, item in result["positions"].items():
		if not item["enclosed"] and "extrapolation" not in item:
			raise ValueError(f"{name}: no controls enclose it and no extrapolation supports it")
	seen = photo_cameras.evaluate(cameras, camera_objects(seed, dome))
	if set(seen["parts"]) != {CHECKED_DOME, *RAISED.values()}:
		raise ValueError("the cameras do not locate the listed parts")
	if seen["parts"][CHECKED_DOME]["offset"] > cameras["limit"]:
		raise ValueError("the cameras miss the dome that checks them")
	result["cameras"] = {"photos": seen["photos"], "checked_dome": seen["parts"][CHECKED_DOME], "raised": {place: {**seen["parts"][name], "moves": MOVED[name]} for place, name in RAISED.items()}}
	return result


def places(result: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Every measured placement; a coil that acts on a measured part carries that part's figures."""
	merged = {**result["positions"], **result["cameras"]["raised"]}
	if len(merged) != len(result["positions"]) + len(RAISED) or set(FOLLOWS) & set(merged):
		raise ValueError("a placement is measured twice")
	return {**merged, **{name: {**merged[part], "acts_on": part} for name, part in FOLLOWS.items()}}


def stability(seed: dict[str, Any], cameras: dict[str, Any], dome: tuple[float, float]) -> dict[str, float]:
	"""How far the raised parts move with other reads and with other lenses; raises beyond the limit or off ``MOVED``."""
	objects = camera_objects(seed, dome)
	moved: dict[str, float] = {}
	for lenses in ({}, {"lens_range": "controls"}):
		for name, item in photo_camera_stability.evaluate(cameras, objects, **lenses).items():
			moved[name] = max(moved.get(name, 0.0), round(max(item["worst"], item["mixed"]), 3))
	if max(moved.values()) > cameras["limit"] or moved != MOVED:
		raise ValueError(f"parts move too far, or not as recorded: {moved}")
	return moved


def report(seed: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
	"""The register's part of the spatial report."""
	return {
		"seeds": [path.relative_to(ROOT).as_posix() for path in (SEED, CAMERAS)], "limit": seed["limit"],
		"pages": {key: {"board": page["board"], "image_sha256": page["image"]["sha256"], **result["pages"].get(key, {})} for key, page in seed["pages"].items()},
		"measured": {name: {**item, "largest_offset": round(max(check["offset"] for check in item["checks"]), 4), "checks": len(item["checks"])} for name, item in result["positions"].items()},
		"photographs": result["cameras"]["photos"], "checked_dome": result["cameras"]["checked_dome"], "raised": result["cameras"]["raised"],
		"follow_a_measured_part": FOLLOWS,
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--images", action="store_true", help="also check the retained pictures under the evidence roots")
	parser.add_argument("--stability", action="store_true", help="also move the lenses and reads of the photographs")
	args = parser.parse_args()
	import curate_gladiators
	seed, cameras, dome = load(), load(CAMERAS), curate_gladiators.norm(*curate_gladiators.object_point("fl14"))
	result = measure(seed, cameras, dome)
	if args.images:
		roots = {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()}
		verify_images(seed, roots)
		verify_images({"pages": cameras["photos"]}, roots)
	if args.stability:
		print(stability(seed, cameras, dome))
	print(f"{len(places(result))} placements measured")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
