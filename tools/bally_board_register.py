#!/usr/bin/env python3
"""Check the placements of Centaur, Kiss and Skateball against photographs of their boards.

``tools/seeds/bally/<machine>-photo-register.json`` holds the pixel reads. The retained table's own playfield
picture is the frame (``frame: table``): its openings are the board's drilled and routed holes, so a hole's pixel
divided by the picture's size is a table coordinate. Photographs of bare boards and of undersides are registered to
those openings by homographies (``tools/playfield_register.py``).

A position is named after the placement it belongs to. One with an ``object`` check keeps the coordinate that the
retained table gives it, and the opening and the photographs confirm it within the seed's limit. One without takes
the measured coordinate, rounded to three decimals. Every position must be enclosed by the controls of a photograph
that shows it, or meet the register's terms for a point beyond them.

    python tools/bally_board_register.py [--images]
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

from pinmame_game_defs.jsonio import file_sha256  # noqa: E402
from playfield_register import evaluate, extrapolation_figures  # noqa: E402

GAMES = {"centaur-1981": "bally.centaur.1981", "kiss-1979": "bally.kiss.1979", "skateball-1980": "bally.skateball.1980"}
ROOT_VARIABLES = {"manuals": "PINMAME_MANUALS_ROOT", "vpx-sources": "PINMAME_VPX_SOURCES_ROOT"}


def load(game: str) -> dict[str, Any]:
	return json.loads((ROOT / "tools" / "seeds" / "bally" / f"{game}-photo-register.json").read_text(encoding="utf-8"))


def placements(definition: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {point["id"]: (point["x"], point["y"]) for item in definition["inputs"] + definition["outputs"] for point in (item.get("spatial") or {}).get("placements", [])}


def verify(definition: dict[str, Any], seed: dict[str, Any]) -> dict[str, Any]:
	"""Evaluate the register against the definition's own coordinates; raises on any placement it does not support."""
	if seed["machine_id"] != definition["machine"]["id"]:
		raise ValueError(f"the register belongs to {seed['machine_id']}")
	recorded = placements(definition)
	unknown = sorted(set(seed["positions"]) - set(recorded))
	if unknown:
		raise ValueError(f"the register measures placements the definition lacks: {unknown}")
	result = evaluate(seed, recorded)
	for name, item in result["positions"].items():
		kept = [check for check in item["checks"] if "object" in check]
		if any(check["object"] != name for check in kept):
			raise ValueError(f"{name}: an object check must name the placement itself")
		if not kept and recorded[name] != (item["x"], item["y"]):
			raise ValueError(f"{name}: recorded at {recorded[name]} but measured at {(item['x'], item['y'])}")
		if not item["enclosed"] and "extrapolation" not in item:
			raise ValueError(f"{name}: no photograph's controls enclose it")
	return result


def verify_images(seed: dict[str, Any], roots: dict[str, Path]) -> None:
	"""Require every page's retained picture, by digest."""
	for key, page in seed["pages"].items():
		image = page["image"]
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or file_sha256(path) != image["sha256"]:
			raise ValueError(f"{key}: missing or changed picture {path}")


def report(definition: dict[str, Any], seed: dict[str, Any]) -> dict[str, Any]:
	"""The register's part of a spatial report: the pages, the measured placements and the extrapolated ones."""
	result = verify(definition, seed)
	confirmed = sorted(name for name, item in result["positions"].items() if any("object" in check for check in item["checks"]))
	return {
		"confirmed_table_positions": confirmed,
		"extrapolated": {name: f"{extrapolation_figures(item['extrapolation'])}; the two boards agree within {item['extrapolation']['disagreement']}" for name, item in sorted(result["positions"].items()) if "extrapolation" in item},
		"limit": result["limit"],
		"measured_positions": sorted(set(result["positions"]) - set(confirmed)),
		"pages": {key: {"image_sha256": page["image"]["sha256"], **result["pages"][key]} for key, page in seed["pages"].items()},
	}


def report_lines(section: dict[str, Any], seed_path: str) -> list[str]:
	pages = [f"{key} ({page['controls']} controls, leave-one-out error at most {page['leave_one_out_max']})" for key, page in section["pages"].items() if page.get("controls")]
	return [
		"## Photographs of the boards",
		"",
		f"`{seed_path}` registers photographs of real boards to the openings of the table's own playfield picture, and `tools/bally_board_register.py` checks "
		f"every position against them with a limit of {section['limit']}. The photographs are {', '.join(pages)}. They confirm "
		f"{len(section['confirmed_table_positions'])} of the table's positions and give {len(section['measured_positions'])} that the table does not have or has wrong. "
		"A measured position is rounded to three decimals.",
		"",
		"These positions lie outside the controls of a photograph and are accepted by the extrapolation rule of `docs/SPATIAL.md`:",
		"",
		*(f"- `{name}`: {text}." for name, text in section["extrapolated"].items()),
		"",
	]


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--images", action="store_true", help="also check the retained pictures under the evidence roots")
	args = parser.parse_args()
	for game in GAMES:
		seed = load(game)
		result = verify(json.loads((ROOT / "machines" / "author-ready" / "bally" / f"{game}.json").read_text(encoding="utf-8")), seed)
		if args.images:
			verify_images(seed, {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()})
		print(f"{game}: {len(result['positions'])} placements agree with the photo register")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
