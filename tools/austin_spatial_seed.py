#!/usr/bin/env python3
"""Regenerate the retained-table geometry seed for the Stern Austin Powers (2001) curator.

Freezes the normalized playfield coordinates of every switch, solenoid, flasher, and lamp sourced from
``Austin Powers (Stern 2001) 1.01.vpx`` (Javier / 32Assassin / Ninuzzu) into
``tools/seeds/stern/austin-powers-2001-spatial.json`` so ``tools/curate_austin_powers.py`` reproduces
byte-for-byte without requiring the external 49 MB table.

Usage:
    python tools/austin_spatial_seed.py --extracted <extracted-1.01> --vpx <table.vpx> --obj <world.obj> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
	sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.jsonio import canonical_bytes, write_json  # noqa: E402
from pinmame_game_defs.spatial import extract_spatial_candidates  # noqa: E402

SEED_PATH = ROOT / "tools/seeds/stern/austin-powers-2001-spatial.json"
TABLE_NAME = "Austin Powers (Stern 2001) 1.01.vpx"
TABLE_SHA256 = "e590de940b46c12da36008518ed16df4f9b088dc373bf59643a42df881b9bfbf"
WORLD_OBJ_SHA256 = "7d16f8a635142d27a87ef4e6b4c1d9d025d3c00aa9608935f69e80468105ec95"
BOUNDS = {"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 2115.0}

TROUGH = "cvpmTrough bsTrough (InitSwitches 14, 13, 12, 11) has no individual switch objects; projected onto its release kicker Ballrelease"
STACKING = "SolTrough pulses switch 15 in code without a switch object; projected onto the trough release kicker Ballrelease"
DR_EVIL_LIMIT = "cvpmMech mEvil writes switch {sw} from its mechanical position without a dedicated switch object; projected onto the world-space OBJ bounds center of Primitive Sw24P"
LASER_LIMIT = "cvpmMech mLaserGun writes switch {sw} from its mechanical position without a dedicated switch object; projected onto the world-space OBJ bounds center of Primitive PCannon"
DANCING_AUSTIN_SW = "switch 52 is not bound in the 1.01 script; projected onto the world-space OBJ bounds center of Primitive AustinDancerP"
EOS = "the end-of-stroke contact sits on the flipper assembly; projected onto the flipper the table animates"

# Public switch -> [(VPX type, object_name, projection_or_None, use_obj_bounds)]
SWITCHES: dict[int, list[tuple[str, str, str | None, bool]]] = {
	11: [("Kicker", "Ballrelease", TROUGH, False)],
	12: [("Kicker", "Ballrelease", TROUGH, False)],
	13: [("Kicker", "Ballrelease", TROUGH, False)],
	14: [("Kicker", "Ballrelease", TROUGH, False)],
	15: [("Kicker", "Ballrelease", STACKING, False)],
	16: [("Trigger", "swPlunger", None, False)],
	18: [("Trigger", "Sw18", None, False)],
	21: [("Kicker", "Sw21", None, False)],
	22: [("Primitive", "Sw24P", DR_EVIL_LIMIT.format(sw=22), True)],
	23: [("Primitive", "Sw24P", DR_EVIL_LIMIT.format(sw=23), True)],
	24: [("Wall", "Sw24", None, False)],
	25: [("Wall", "sw25", None, False)],
	26: [("Wall", "sw26", None, False)],
	27: [("Wall", "sw27", None, False)],
	28: [("Wall", "sw28", None, False)],
	29: [("Wall", "sw29", None, False)],
	30: [("Wall", "sw30", None, False)],
	31: [("HitTarget", "sw31", None, False)],
	32: [("HitTarget", "sw32", None, False)],
	33: [("Trigger", "Sw33", None, False)],
	34: [("Spinner", "Sw34", None, False)],
	35: [("Trigger", "Sw35", None, False)],
	37: [("Trigger", "Sw37", None, False)],
	38: [("Trigger", "Sw38", None, False)],
	39: [("Trigger", "Sw39", None, False)],
	41: [("Trigger", "Sw41", None, False)],
	42: [("Trigger", "Sw42", None, False)],
	43: [("Primitive", "PCannon", LASER_LIMIT.format(sw=43), True)],
	44: [("Primitive", "PCannon", LASER_LIMIT.format(sw=44), True)],
	45: [("Kicker", "Sw45", None, False)],
	46: [("Kicker", "Sw46b", None, False)],
	47: [("Trigger", "Sw47", None, False)],
	48: [("Trigger", "Sw48", None, False)],
	49: [("Bumper", "Bumper1", None, False)],
	50: [("Bumper", "Bumper2", None, False)],
	51: [("Bumper", "Bumper3", None, False)],
	52: [("Primitive", "AustinDancerP", DANCING_AUSTIN_SW, True)],
	57: [("Trigger", "Sw57", None, False)],
	58: [("Trigger", "Sw58", None, False)],
	59: [("Wall", "Leftslingshot", None, False)],
	60: [("Trigger", "Sw60", None, False)],
	61: [("Trigger", "Sw61", None, False)],
	62: [("Wall", "Rightslingshot", None, False)],
	81: [("Flipper", "RightFlipper", EOS, False)],
	83: [("Flipper", "LeftFlipper", EOS, False)],
}

# Public solenoid -> [(VPX type, object_name, projection_or_None, use_obj_bounds)]
# Omitted intentionally (spatial blockers):
# - 5 (Flash: Time Machine, manual qty 1 vs two flanking table lights F105/F105a)
# - 27 (Flash: Left Ramp, table FlasherLight27/F127a is on the right side vs manual upper-left)
# - 31 (Flash: Pops X2, manual qty 2 vs single table light FlasherLight31)
# - 33, 34, 35 (UK-only Post Save Up/Down Posts, not modelled in US-layout table or US drawing)
SOLENOIDS: dict[int, list[tuple[str, str, str | None, bool]]] = {
	1: [("Kicker", "Ballrelease", None, False)],
	2: [("Plunger", "Plunger", None, False)],
	3: [("Kicker", "Sw46b", None, False)],
	4: [("Kicker", "Sw45", None, False)],
	6: [("Primitive", "Primitive68", "modelled #906 flasher dome (domeflasher2) co-located with script-driven FlasherL6", False)],
	7: [("Primitive", "AustinDancerP", "under-playfield Dancing Austin coil projected onto world-space OBJ bounds center of Primitive AustinDancerP", True)],
	8: [("Kicker", "Sw21", None, False)],
	9: [("Bumper", "Bumper1", None, False)],
	10: [("Bumper", "Bumper2", None, False)],
	11: [("Bumper", "Bumper3", None, False)],
	12: [("Primitive", "Primitive10", "modelled #906 flasher dome (domeflasher2) co-located with script-driven FlasherL12", False)],
	13: [("Primitive", "Primitive9", "modelled #906 flasher dome (domeflasher2) co-located with script-driven FlasherL13", False)],
	14: [("Trigger", "Magnet", None, False)],
	17: [("Wall", "Leftslingshot", None, False)],
	18: [("Wall", "Rightslingshot", None, False)],
	19: [("Primitive", "Sw24P", "under-playfield Dr. Evil motor/cam projected onto world-space OBJ bounds center of Primitive Sw24P", True)],
	20: [("Primitive", "TimeMachineP", "under-playfield Time Machine motor projected onto world-space OBJ bounds center of Primitive TimeMachineP", True)],
	21: [("Primitive", "PCannon", "Laser Beam turret motor projected onto world-space OBJ bounds center of Primitive PCannon", True)],
	22: [("Primitive", "Primitive_RampDiverter", "Laser Beam diverter projected onto world-space OBJ bounds center of Primitive_RampDiverter", True)],
	23: [("Gate", "Gate", None, False)],
	25: [("Light", "FlasherLight25", None, False)],
	26: [("Light", "FlasherLight26", None, False)],
	28: [("Light", "FlasherLight28", None, False)],
	29: [("Light", "FlasherLight29", None, False)],
	30: [("Light", "FlasherLight30", None, False)],
	32: [("Primitive", "Primitive11", "modelled #906 flasher dome (domeflasher2) co-located with script-driven FlasherL32", False)],
	46: [("Flipper", "RightFlipper", None, False)],
	48: [("Flipper", "LeftFlipper", None, False)],
}

# Public lamp -> [(VPX type, object_name, note_or_None)]
# Omitted intentionally:
# - 53 (Fire Button: cabinet front top molding, not_applicable)
# - 54 (Dr. Evil Spotlight X2: manual qty 2 above Dr. Evil vs single misplaced Light54 in pops; spatial blocker)
# - 55, 56, 69-72, 77-80 (unused)
LAMPS: dict[int, list[tuple[str, str, str | None]]] = {}
for _n in range(1, 81):
	if _n in (53, 54, 55, 56, 69, 70, 71, 72, 77, 78, 79, 80):
		continue
	if _n == 13:
		LAMPS[_n] = [("Light", "BumperL_Flasher_a", "smaller-radius (50 VPU) member of the script's BumperL_Flasher render pair")]
	elif _n == 14:
		LAMPS[_n] = [("Light", "BumperR_Flasher_a", "smaller-radius (50 VPU) member of the script's BumperR_Flasher render pair")]
	elif _n == 15:
		LAMPS[_n] = [("Light", "BumperT_Flasher_a", "smaller-radius (50 VPU) member of the script's BumperT_Flasher render pair")]
	else:
		LAMPS[_n] = [("Light", f"Light{_n}", None)]


def _load_obj_centers(obj_path: Path) -> dict[str, tuple[float, float]]:
	bounds: dict[str, list[float]] = {}
	cur: str | None = None
	with obj_path.open("r", encoding="utf-8", errors="replace") as f:
		for line in f:
			if line.startswith(("o ", "g ")):
				cur = line[2:].strip()
			elif line.startswith("v ") and cur:
				parts = line.split()
				x, y = float(parts[1]), float(parts[2])
				if cur not in bounds:
					bounds[cur] = [x, x, y, y]
				else:
					b = bounds[cur]
					if x < b[0]: b[0] = x
					if x > b[1]: b[1] = x
					if y < b[2]: b[2] = y
					if y > b[3]: b[3] = y
	return {name: ((b[0] + b[1]) / 2.0, (b[2] + b[3]) / 2.0) for name, b in bounds.items()}


def _load_gameitems(extracted: Path) -> dict[tuple[str, str], tuple[str, float, float]]:
	gi_dir = extracted / "gameitems"
	items = json.loads((extracted / "gameitems.json").read_text(encoding="utf-8"))
	lookup: dict[tuple[str, str], tuple[str, float, float]] = {}
	for entry in items:
		fn = entry["file_name"]
		data = json.loads((gi_dir / fn).read_text(encoding="utf-8"))
		kind = next(iter(data))
		obj = data[kind]
		name = obj["name"]
		x = y = None
		if "center" in obj and isinstance(obj["center"], dict):
			x, y = float(obj["center"]["x"]), float(obj["center"]["y"])
		elif "position" in obj and isinstance(obj["position"], dict):
			x, y = float(obj["position"]["x"]), float(obj["position"]["y"])
		elif "pos" in obj and isinstance(obj["pos"], dict):
			x, y = float(obj["pos"]["x"]), float(obj["pos"]["y"])
		elif "x" in obj and "y" in obj:
			x, y = float(obj["x"]), float(obj["y"])
		elif "drag_points" in obj and obj["drag_points"]:
			pts = obj["drag_points"]
			x = sum(float(p["x"]) for p in pts) / len(pts)
			y = sum(float(p["y"]) for p in pts) / len(pts)
		if x is not None and y is not None:
			lookup[(kind.casefold(), name.casefold())] = (name, x, y)
	return lookup


def _norm(x: float, y: float) -> tuple[float, float]:
	nx = round((x - BOUNDS["left"]) / (BOUNDS["right"] - BOUNDS["left"]), 6)
	ny = round((y - BOUNDS["top"]) / (BOUNDS["bottom"] - BOUNDS["top"]), 6)
	if not (0.0 <= nx <= 1.0 and 0.0 <= ny <= 1.0):
		raise ValueError(f"Out-of-range normalized coordinate ({nx}, {ny}) from ({x}, {y})")
	return nx, ny


def build_seed(extracted: Path, vpx: Path, obj_path: Path) -> dict[str, Any]:
	vpx_sha = hashlib.sha256(vpx.read_bytes()).hexdigest()
	if vpx_sha != TABLE_SHA256:
		raise SystemExit(f"VPX sha256 {vpx_sha} != expected {TABLE_SHA256}")
	obj_sha = hashlib.sha256(obj_path.read_bytes()).hexdigest()
	if obj_sha != WORLD_OBJ_SHA256:
		raise SystemExit(f"OBJ sha256 {obj_sha} != expected {WORLD_OBJ_SHA256}")
	gd = json.loads((extracted / "gamedata.json").read_text(encoding="utf-8"))
	for k, v in BOUNDS.items():
		if float(gd[k]) != v:
			raise SystemExit(f"Bound {k} mismatch: {gd[k]} != {v}")

	# Touch extract_spatial_candidates to ensure extractor compatibility
	_ = extract_spatial_candidates(extracted, vpx)
	gi_lookup = _load_gameitems(extracted)
	obj_centers = _load_obj_centers(obj_path)

	def resolve(kind: str, name: str, proj: str | None, use_obj: bool) -> dict[str, Any]:
		key = (kind.casefold(), name.casefold())
		if key not in gi_lookup:
			raise KeyError(f"Missing {kind} {name!r} in extracted gameitems")
		exact_name, raw_x, raw_y = gi_lookup[key]
		if use_obj:
			if exact_name not in obj_centers:
				raise KeyError(f"Missing {exact_name!r} in world-space OBJ")
			raw_x, raw_y = obj_centers[exact_name]
		nx, ny = _norm(raw_x, raw_y)
		rec: dict[str, Any] = {
			"vpx_type": kind,
			"object": exact_name,
			"raw_x": round(raw_x, 4),
			"raw_y": round(raw_y, 4),
			"x": nx,
			"y": ny,
			"coord_source": "world_obj_bounds" if use_obj else "gameitem",
		}
		if proj is not None:
			rec["projection"] = proj
		return rec

	switches_out = {
		str(sw): [resolve(k, n, p, u) for (k, n, p, u) in entries]
		for sw, entries in sorted(SWITCHES.items())
	}
	solenoids_out = {
		str(sol): [resolve(k, n, p, u) for (k, n, p, u) in entries]
		for sol, entries in sorted(SOLENOIDS.items())
	}
	lamps_out = {}
	for lamp, entries in sorted(LAMPS.items()):
		out_list = []
		for k, n, note in entries:
			rec = resolve(k, n, None, False)
			if note:
				rec["note"] = note
			out_list.append(rec)
		lamps_out[str(lamp)] = out_list

	return {
		"format": "pinmame-spatial-seed",
		"version": 1,
		"machine_id": "stern.austin-powers.2001",
		"table_name": TABLE_NAME,
		"table_sha256": TABLE_SHA256,
		"world_obj_sha256": WORLD_OBJ_SHA256,
		"bounds": BOUNDS,
		"switches": switches_out,
		"solenoids": solenoids_out,
		"lamps": lamps_out,
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--extracted", type=Path, required=True)
	parser.add_argument("--vpx", type=Path, required=True)
	parser.add_argument("--obj", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()

	seed = build_seed(args.extracted, args.vpx, args.obj)
	rendered = canonical_bytes(seed)
	if args.check:
		if not SEED_PATH.exists():
			raise SystemExit(f"Missing {SEED_PATH}")
		if SEED_PATH.read_bytes() != rendered:
			raise SystemExit(f"Drift detected in {SEED_PATH}")
		print(f"OK: {SEED_PATH.relative_to(ROOT)} matches retained table.")
		return 0
	write_json(SEED_PATH, seed)
	print(f"Wrote {SEED_PATH.relative_to(ROOT)} ({len(rendered)} bytes).")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
