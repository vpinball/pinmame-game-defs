#!/usr/bin/env python3
"""Freeze the Strikes and Spares table objects the curator uses.

Reads the retained ``vpxtool`` extraction of ``Strikes and Spares (Bally 1978).vpx`` and writes
``tools/seeds/bally/strikes-and-spares-1978-spatial.json``: the playfield bounds and, for every object
the definition places a device on, checks a photograph against or cites, its raw centre and normalized
coordinate. Light objects keep whether the table draws a bulb for them, because only a light with a
modelled bulb marks a lamp socket. ``--check`` refuses drift.

    python tools/strikes_and_spares_spatial_seed.py --extracted <extraction folder> --vpx <...vpx> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import check_manifest  # noqa: E402

OUTPUT = ROOT / "tools" / "seeds" / "bally" / "strikes-and-spares-1978-spatial.json"
GAME = "stk_sprs"
WALLS = {"LeftSlingShot", "RightSlingShot"}
RUBBERS = {"RubberTemp1", "RubberTemp3"}


def keep(vtype: str, name: str) -> bool:
	return (
		(vtype == "Light" and re.fullmatch(r"[lL]\d+|GI_\w+", name) is not None)
		or (vtype == "Wall" and name in WALLS)
		or (vtype == "Rubber" and name in RUBBERS)
		or vtype in {"Bumper", "Flipper", "Spinner", "HitTarget", "Gate", "Kicker"}
		or (vtype == "Trigger" and name.startswith("sw"))
	)


def build(extracted: Path, vpx: Path) -> dict:
	gamedata = json.loads((extracted / "gamedata.json").read_text(encoding="utf-8"))
	left, top, right, bottom = gamedata["left"], gamedata["top"], gamedata["right"], gamedata["bottom"]
	objects = {}
	for path in sorted((extracted / "gameitems").glob("*.json")):
		vtype, name = path.stem.split(".", 1)
		if not keep(vtype, name):
			continue
		value = next(iter(json.loads(path.read_text(encoding="utf-8")).values()))
		if "center" in value:
			x, y, method = value["center"]["x"], value["center"]["y"], "center"
		elif "position" in value:
			x, y, method = value["position"]["x"], value["position"]["y"], "position"
		else:
			points = value["drag_points"]
			x, y, method = sum(p["x"] for p in points) / len(points), sum(p["y"] for p in points) / len(points), "drag_point_centroid"
		entry = {
			"type": vtype, "file": f"gameitems/{path.name}", "method": method, "raw_x": round(x, 4), "raw_y": round(y, 4),
			"x": round((x - left) / (right - left), 6), "y": round((y - top) / (bottom - top), 6),
		}
		if vtype == "Light":
			entry["is_bulb_light"] = value["is_bulb_light"]
			entry["show_bulb_mesh"] = value["show_bulb_mesh"]
		objects[name] = entry
	return {
		"bounds": {"left": left, "top": top, "right": right, "bottom": bottom},
		"extraction_manifest_sha256": check_manifest(extracted, GAME),
		"objects": dict(sorted(objects.items(), key=lambda pair: (pair[0].lower(), pair[0]))),
		"table_sha256": hashlib.sha256(vpx.read_bytes()).hexdigest(),
		"transformation": (
			f"x = (raw_x - {left:g}) / ({right:g} - {left:g}), y = (raw_y - {top:g}) / ({bottom:g} - {top:g}), rounded to six places. Wall and Rubber objects use the mean of their drag points; "
			"HitTarget objects their stored position; every other object its stored centre."
		),
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--extracted", type=Path, required=True)
	parser.add_argument("--vpx", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	text = (json.dumps(build(args.extracted, args.vpx), indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
	if args.check:
		if not OUTPUT.exists() or OUTPUT.read_bytes() != text:
			print("spatial seed drift", file=sys.stderr)
			return 1
		print("spatial seed matches the retained extraction")
		return 0
	OUTPUT.write_bytes(text)
	print(f"wrote {OUTPUT.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
