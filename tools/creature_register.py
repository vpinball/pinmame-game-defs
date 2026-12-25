#!/usr/bin/env python3
"""Measure placements of Creature from the Black Lagoon on pictures of its boards.

``tools/seeds/bally/creature-from-the-black-lagoon-1992-photo-register.json`` holds the pixel reads. Three bare boards are fitted by
their routed holes and inserts to the parts that the retained table draws in the same places. The undersides of two machines are
fitted by holes that the bare boards measure (``landmarks``). ``tools/playfield_register.py`` does the arithmetic and states the
rules. Every coordinate is a measurement, rounded to three decimals; the table's objects supply the frame.

    python tools/creature_register.py [--images]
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

from bally_board_register import landmarks, verify_images  # noqa: E402
from playfield_register import evaluate, extrapolation_figures  # noqa: E402

SEED = ROOT / "tools" / "seeds" / "bally" / "creature-from-the-black-lagoon-1992-photo-register.json"
ROOT_VARIABLES = {"review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}
BOUNDS = (964.0, 2162.0)


def load(path: Path = SEED) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def measure(seed: dict[str, Any]) -> dict[str, Any]:
	"""Evaluate the seed; raises on any claim that the reads do not support."""
	known = {name: (item["x"], item["y"]) for name, item in seed["objects"].items()}
	marks, measured = landmarks(seed, known)
	result = evaluate(seed, {**known, **marks})
	result["landmarks"] = measured
	for name, item in result["positions"].items():
		if not item["enclosed"] and "extrapolation" not in item:
			raise ValueError(f"{name}: no photograph's controls enclose it")
	return result


def verify_objects(seed: dict[str, Any], extraction: Path) -> int:
	"""Rebuild the table coordinates of the seed from the extracted table."""
	for name, item in seed["objects"].items():
		kind = name.split(".", 1)[0]
		data = json.loads((extraction / "gameitems" / f"{name}.json").read_text(encoding="utf-8"))[kind]
		if kind == "Light":
			xs, ys = ([point[axis] for point in data["drag_points"]] for axis in ("x", "y"))
			x, y = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
		else:
			centre = data["position"] if "position" in data else data["center"]
			x, y = centre["x"], centre["y"]
		if math.dist((x / BOUNDS[0], y / BOUNDS[1]), (item["x"], item["y"])) > 2e-6:
			raise ValueError(f"{name}: the table has it at {(x / BOUNDS[0], y / BOUNDS[1])}")
	return len(seed["objects"])


def figures(item: dict[str, Any]) -> str:
	"""The extrapolation figures of one measurement in words."""
	return f"{extrapolation_figures(item['extrapolation'])}; the two boards agree within {item['extrapolation']['disagreement']}"


def report(seed: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
	"""The register's part of the spatial report."""
	positions = result["positions"]
	return {
		"extrapolated": {name: figures(item) for name, item in sorted(positions.items()) if "extrapolation" in item},
		"landmarks": {name: f"({item['x']}, {item['y']}): {figures(item) if 'extrapolation' in item else 'enclosed'}" for name, item in result["landmarks"].items()},
		"limit": seed["limit"],
		"pages": {key: {"image_sha256": page["image"]["sha256"], **result["pages"][key]} for key, page in seed["pages"].items()},
		"positions": {name: {"x": item["x"], "y": item["y"], "page": item["page"], "checks": {check["page"]: check["offset"] for check in item["checks"]}} for name, item in sorted(positions.items())},
		"worst_disagreement_of_two_boards": max(check["offset"] for item in positions.values() for check in item["checks"]),
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--images", action="store_true", help="also check the retained pictures under the evidence roots")
	args = parser.parse_args()
	seed = load()
	result = measure(seed)
	if args.images:
		verify_images(seed, {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()})
	print(f"{len(result['positions'])} positions and {len(result['landmarks'])} landmarks measured")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
