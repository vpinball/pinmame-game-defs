#!/usr/bin/env python3
"""Measure Street Fighter II placements on photographs of a real machine.

``tools/seeds/gottlieb/street-fighter-ii-1993-photo-register.json`` holds the pixel reads. The frame is the playfield picture of the
retained table, which its makers baked into a perspective texture; the retained ``playfield-picture.png`` is that texture warped back
onto the table's plane. Four photographs show one complete machine from above, rear to front, and one shows its underside. Two readers each
read them without table data. Each photograph is fitted to the frame by the inserts, holes and slots that both show and by patches of
printed artwork that image matching found in both (``printed artwork around x, y``, the patch's place on the table's picture).
``tools/playfield_register.py`` does the arithmetic and states the rules for ``positions``.

A published coordinate is the table object's. ``measure`` decides which of them the machine confirms.

    python tools/street_fighter_ii_register.py [--images]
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

import playfield_register  # noqa: E402
from bally_board_register import verify_images  # noqa: E402

SEED = ROOT / "tools" / "seeds" / "gottlieb" / "street-fighter-ii-1993-photo-register.json"
FRAME = "picture"
ROOT_VARIABLES = {"review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT", "vpx-sources": "PINMAME_VPX_SOURCES_ROOT"}
# Coils that act on a confirmed part.
FOLLOWS = {
	"device.pop-bumper-coil.effect": "switch.matrix-10.sensor", "device.bottom-left-upkicker-coil.effect": "switch.matrix-33.sensor",
	"device.bottom-right-upkicker-coil.effect": "switch.matrix-34.sensor",
}
BUMPERS = frozenset({"switch.matrix-10.sensor", "lamp.matrix-57.emitter"})
UPKICKERS = frozenset({"switch.matrix-33.sensor", "switch.matrix-34.sensor"})
# Read on the photographs only: the picture does not show the targets that stand before their slots.
TARGET_FACES = frozenset({"switch.matrix-94.sensor", "switch.matrix-104.sensor"})


def opening(name: str) -> str:
	"""What the machine has at a placement."""
	if name in BUMPERS:
		return "pop bumper"
	if name in UPKICKERS:
		return "upkicker hole"
	if name in TARGET_FACES:
		return "target face"
	if name.startswith("lamp."):
		return "insert"
	return "lamp hole" if name.startswith("device.") else "target cut-out" if name == "switch.matrix-103.sensor" else "slot"


def load(path: Path = SEED) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def measure(seed: dict[str, Any], points: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""Evaluate the seed against the table's normalized ``points``; raises on any claim the reads do not support."""
	result = playfield_register.evaluate(seed, points)
	for name, item in result["positions"].items():
		if not item["enclosed"]:
			raise ValueError(f"{name}: no controls enclose it")
		if (item["page"] != FRAME) != (name in TARGET_FACES) or sum("object" in check for check in item["checks"]) != 1:
			raise ValueError(f"{name}: it is not read on the table's picture and compared with the table's object")
		photographs = {item["page"], *(check["page"] for check in item["checks"] if "page" in check)} - {FRAME}
		if not any(page + "-second" in photographs for page in photographs):
			raise ValueError(f"{name}: no photograph shows it to both readers")
		item["opening"] = opening(name)
	return result


def places(result: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Every confirmed placement; a coil that acts on a confirmed part carries that part's figures."""
	measured = result["positions"]
	if set(FOLLOWS) & set(measured):
		raise ValueError("a placement is measured twice")
	return {**measured, **{name: {**measured[part], "acts_on": part} for name, part in FOLLOWS.items()}}


def report(result: dict[str, Any]) -> dict[str, Any]:
	"""The figures for the spatial report."""
	return {
		"limit": result["limit"], "pages": result["pages"],
		"measured": {
			name: {
				"x": item["x"], "y": item["y"], "opening": item["opening"], "checks": len(item["checks"]),
				"largest_offset": max(check["offset"] for check in item["checks"]),
			}
			for name, item in result["positions"].items()
		},
		"follow_a_measured_part": dict(FOLLOWS),
	}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--images", action="store_true", help="also check every cited picture's digest and size")
	args = parser.parse_args()
	import curate_street_fighter_ii

	seed = load()
	if args.images:
		verify_images(seed, {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()})
	result = report(measure(seed, curate_street_fighter_ii.normalized_points()))
	print(json.dumps(result["pages"], indent=1))
	for name, item in result["measured"].items():
		print(f"{name:40} {item['x']:.3f} {item['y']:.3f} {item['opening']:16} {item['checks']} checks, largest offset {item['largest_offset']}")


if __name__ == "__main__":
	main()
