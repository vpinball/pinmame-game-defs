#!/usr/bin/env python3
"""Measure Super Mario Bros.' placements on photographs of a bare, unused playfield.

``tools/seeds/gottlieb/super-mario-bros-1992-photo-register.json`` holds the pixel reads. The frame is the playfield picture of
the retained table, whose inserts, slots and holes were read on it. Four photographs show one bare board from above, rear to
front, and two readers each read them without table data. Each photograph is fitted to the frame by the openings both show and by patches
of printed artwork that image matching found in both (``printed artwork around x, y``, the patch's place on the table's picture).
``tools/playfield_register.py`` does the arithmetic and states the rules for ``positions``.

A published coordinate is the table object's. ``measure`` decides which of them the board confirms.

    python tools/super_mario_bros_register.py [--images]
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

SEED = ROOT / "tools" / "seeds" / "gottlieb" / "super-mario-bros-1992-photo-register.json"
FRAME = "picture"
ROOT_VARIABLES = {"review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT", "vpx-sources": "PINMAME_VPX_SOURCES_ROOT"}
# Coils that act on a confirmed part.
FOLLOWS = {
	"device.left-pop-bumper-coil.effect": "switch.matrix-10.sensor", "device.top-pop-bumper-coil.effect": "switch.matrix-11.sensor",
	"device.bottom-pop-bumper-coil.effect": "switch.matrix-12.sensor", "device.left-upkicker-coil.effect": "switch.matrix-16.sensor",
	"device.right-upkicker-coil.effect": "switch.matrix-26.sensor", "device.shield-reset.effect": "switch.matrix-30.sensor",
	"device.shield-trip.effect": "switch.matrix-30.sensor",
}
BUMPERS = frozenset({
	"switch.matrix-10.sensor", "switch.matrix-11.sensor", "switch.matrix-12.sensor", "lamp.matrix-45.emitter", "lamp.matrix-46.emitter", "lamp.matrix-47.emitter",
})
UPKICKERS = frozenset({"switch.matrix-16.sensor", "switch.matrix-26.sensor"})


def opening(name: str) -> str:
	"""What the bare board has at a placement."""
	if name in BUMPERS:
		return "pop bumper hole"
	if name in UPKICKERS:
		return "upkicker hole"
	if name.startswith("lamp."):
		return "insert"
	return "lamp hole" if name.startswith("device.") else "cut-out" if name == "switch.matrix-23.sensor" else "slot"


def load(path: Path = SEED) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def measure(seed: dict[str, Any], points: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""Evaluate the seed against the table's normalized ``points``; raises on any claim the reads do not support."""
	result = playfield_register.evaluate(seed, points)
	for name, item in result["positions"].items():
		if not item["enclosed"]:
			raise ValueError(f"{name}: no controls enclose it")
		if item["page"] != FRAME or sum("object" in check for check in item["checks"]) != 1:
			raise ValueError(f"{name}: it is not read on the table's picture and compared with the table's object")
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
	import curate_super_mario_bros

	seed = load()
	if args.images:
		verify_images(seed, {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()})
	result = report(measure(seed, curate_super_mario_bros.normalized_points()))
	print(json.dumps(result["pages"], indent=1))
	for name, item in result["measured"].items():
		print(f"{name:40} {item['x']:.3f} {item['y']:.3f} {item['opening']:16} {item['checks']} checks, largest offset {item['largest_offset']}")


if __name__ == "__main__":
	main()
