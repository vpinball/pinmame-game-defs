#!/usr/bin/env python3
"""Measure placements of Frank Thomas' Big Hurt on photographs of a bare board and of wired undersides.

``tools/seeds/gottlieb/frank-thomas-big-hurt-1995-photo-register.json`` holds the pixel reads. The frame is the flat scan of the bare
factory playfield, mapped onto the retained table by the curator's own fit; ``scan_points`` lists the holes, slots and inserts read on
it, and every photograph is fitted to those it shows. ``tools/playfield_register.py`` does the arithmetic and states the rules for
``positions``: a lamp stands at the hole or insert that a second bare board shows, and undersides of other machines must show its socket,
bulb or lamp board there; a switch lever and the shooter lane kicker, which the bare boards do not carry, are read on several machines.
A part beyond a photograph's controls needs an ``extrapolation`` claim.

    python tools/big_hurt_register.py [--images]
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

import photo_fit  # noqa: E402
from bally_board_register import verify_images  # noqa: E402
from playfield_register import evaluate  # noqa: E402

SEED = ROOT / "tools" / "seeds" / "gottlieb" / "frank-thomas-big-hurt-1995-photo-register.json"
ROOT_VARIABLES = {"review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT", "manuals": "PINMAME_MANUALS_ROOT"}
# A coil that kicks the ball off a measured switch: the ROM names both OUTHOLE.
FOLLOWS = {"device.outhole-kicker.effect": "switch.matrix-24.sensor"}


def load(path: Path = SEED) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def measure(seed: dict[str, Any], fit: tuple[float, ...]) -> dict[str, Any]:
	"""Evaluate the seed; ``fit`` maps the bare-board scan onto the table. Raises on any claim that the reads do not support."""
	result = evaluate(seed, {f"scan.{name}": tuple(photo_fit.apply(fit, tuple(pixel))) for name, pixel in seed["scan_points"].items()})
	for name, item in result["positions"].items():
		if not item["enclosed"] and "extrapolation" not in item:
			raise ValueError(f"{name}: no controls enclose it and no extrapolation supports it")
	return result


def places(result: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Every measured placement; a coil that acts on a measured part carries that part's figures."""
	positions = result["positions"]
	if set(FOLLOWS) & set(positions):
		raise ValueError("a placement is measured twice")
	return {**positions, **{name: {**positions[part], "acts_on": part} for name, part in FOLLOWS.items()}}


def report(seed: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
	"""The register's part of the spatial report."""
	return {
		"seed": SEED.relative_to(ROOT).as_posix(), "limit": seed["limit"],
		"pages": {key: {"board": page["board"], "image_sha256": page["image"]["sha256"], **result["pages"][key]} for key, page in seed["pages"].items()},
		"measured": {name: {**item, "largest_offset": round(max(check["offset"] for check in item["checks"]), 4)} for name, item in result["positions"].items()},
		"follow_a_measured_part": FOLLOWS,
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--images", action="store_true", help="also check the retained pictures under the evidence roots")
	args = parser.parse_args()
	import curate_big_hurt
	seed = load()
	result = measure(seed, curate_big_hurt.board_fit())
	if args.images:
		verify_images(seed, {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()})
	print(f"{len(places(result))} placements measured")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
