#!/usr/bin/env python3
"""Measure Freddy: A Nightmare on Elm Street placements on pictures of real playfields.

``tools/seeds/gottlieb/freddy-a-nightmare-on-elm-street-1994-photo-register.json`` holds the pixel reads. The frame is the playfield picture of
the retained table, which spans the whole playfield and was redrawn by the table's makers. The page ``scan`` is a flat scan of a real bare
playfield, and four photographs show four other machines or their playfields from above. Two readers read the picture and the scan without table
data; their reads are on separate pages (``picture``, ``picture-second``, ``scan``, ``scan-second``). Each real page is fitted to the frame by the inserts, holes, slots
and printed details that both show. ``tools/playfield_register.py`` does the arithmetic and states the rules for ``positions``.

A published coordinate is the table object's. ``measure`` decides which of them the real playfields confirm.

    python tools/freddy_register.py [--images]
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

SEED = ROOT / "tools" / "seeds" / "gottlieb" / "freddy-a-nightmare-on-elm-street-1994-photo-register.json"
ROOT_VARIABLES = {"review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT", "vpx-sources": "PINMAME_VPX_SOURCES_ROOT"}
# The boards behind the real pages. The two picture pages show the table's own drawing.
DRAWN = frozenset({"picture", "picture-second"})
SECOND = "-second"
# Coils that act on a confirmed part.
FOLLOWS = {
	"device.top-pop-bumper.effect": "switch.matrix-10.sensor", "device.bottom-pop-bumper.effect": "switch.matrix-11.sensor",
	"device.left-kicking-target.effect": "switch.matrix-14.sensor", "device.right-kicking-target.effect": "switch.matrix-15.sensor",
	"device.top-left-upkicker.effect": "switch.matrix-21.sensor", "device.freddy-s-head-upkicker.effect": "switch.matrix-80.sensor",
	"device.bottom-left-upkicker.effect": "switch.matrix-20.sensor", "device.drop-target-bank-reset.effect": "switch.matrix-27.sensor",
	"device.boiler-door-motor.effect": "switch.matrix-110.sensor",
}


def load(path: Path = SEED) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def measure(seed: dict[str, Any], points: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""Evaluate the seed against the table's normalized ``points``; raises on any claim the reads do not support."""
	result = playfield_register.evaluate(seed, points)
	for name, item in result["positions"].items():
		if not item["enclosed"]:
			raise ValueError(f"{name}: no controls enclose it")
		if sum("object" in check for check in item["checks"]) != 1:
			raise ValueError(f"{name}: it is not compared with the table's object")
		pages = {item["page"], *(check["page"] for check in item["checks"] if "page" in check)}
		real = pages - DRAWN
		if not real:
			raise ValueError(f"{name}: no real playfield shows it")
		boards = {seed["pages"][page]["board"] for page in real}
		if len(boards) < 2 and not (any(page.endswith(SECOND) for page in real) and any(not page.endswith(SECOND) for page in real)):
			raise ValueError(f"{name}: neither a second reader nor a second machine shows it")
		item["boards"] = len(boards)
		item["opening"] = seed["positions"][name]["opening"]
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
				"x": item["x"], "y": item["y"], "opening": item["opening"], "boards": item["boards"], "checks": len(item["checks"]),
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
	import curate_freddy

	seed = load()
	if args.images:
		verify_images(seed, {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()})
	result = report(measure(seed, curate_freddy.normalized_points()))
	print(json.dumps(result["pages"], indent=1))
	for name, item in result["measured"].items():
		print(f"{name:52} {item['x']:.3f} {item['y']:.3f} {item['opening']:36} {item['checks']} checks, {item['boards']} boards, largest offset {item['largest_offset']}")


if __name__ == "__main__":
	main()
