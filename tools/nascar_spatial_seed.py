#!/usr/bin/env python3
"""Regenerate the retained-table geometry seed for the Stern NASCAR (2005) curator.

The curator must reproduce byte for byte without the 157 MB table, so the objects it places are frozen in
``tools/seeds/stern/nascar-2005-spatial.json``. This tool rebuilds that seed from the retained vpxtool
extraction with the repository's own normalizing helper and refuses to write when the table hash or bounds differ
from the pinned Zedonius 1.01 / PMDsurround 1.02 table.

Each device lists the table objects its placement comes from. An object is chosen through the table's embedded
script binding (its Hit/Spin/Slingshot handler, cvpmBallStack/cvpmVLock/cvpmDropTarget registration,
SolCallback target or lamp fader call), never from its name alone. A ``projection`` text marks a device whose
sensor or actuator the table does not model and that is projected onto the object of the mechanism it belongs to;
a ``midpoint`` entry is the mean of two named objects and is always a projection.

    python tools/nascar_spatial_seed.py --extracted <extracted-zedonius-1.01> --vpx <table.vpx> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.spatial import extract_spatial_candidates  # noqa: E402

SEED_PATH = ROOT / "tools/seeds/stern/nascar-2005-spatial.json"
TABLE_SHA256 = "1bb18772126a5a64fc5e67eaca9d33a09c465485323271ecbde9ac802d8d41d3"
WORLD_OBJ_RELATIVE = Path("export-zedonius-1.01-vpu/Nascar (Stern 2005) 1.01_PMDsurround 1.02.obj")
WORLD_OBJ_SHA256 = "751b57e7b646add77d62fc182391eead4b55a622819f7c0542d418d38060ddbb"
BOUNDS = {"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 2180.0}

TROUGH = "cvpmBallStack bsTrough (InitSw 0, 14, 13, 12, 11) has no individual switch objects; projected onto its release kicker BallRelease"
STACKING = "SolTrough pulses switch 15 in code without a switch object; projected onto the trough release kicker BallRelease"
WINDMILL_OPTO = "RotorAnimation_Timer writes switch 20 while rotating Rotor (Trigger sw20 sits off-playfield and its handler is commented out); projected onto Primitive Rotor"
CAR_DOWN = "SolGarageUp/SolGarageDown writes switch 39 while animating TestCar; no switch object, projected onto Primitive TestCar"
EOS = "the end-of-stroke contact sits on the flipper assembly; projected onto the flipper the table animates"
GARAGE_COIL = "the {coil} coil actuates the Car Target Up-Down Scoop; projected onto Primitive TestCar"
DROP_RESET = "the 3-bank reset coil raises sw17, sw18 and sw19; projected onto the middle drop target sw18"
TRACK_POPPER = "cvpmBallStack bsTE (InitSw 0, 30) collects balls from Drain and Drain1-Drain6; projected onto the center-drain kicker Drain at the lower trough popper"
MIDWAY_SIGN = "under-playfield mini-coil Q29 (500-6845-00) projected onto the transformed world-space mesh bounds center of oscillating Primitive Flag (vpxtool export obj --units vpu)"
FLASHER_DOME_19 = "modelled back-panel green Mini-Mars dome primitive (FlasherT4), driven by SolCallback(19) via Flash19"
FLASHER_DOME_SLING = "modelled Mini-Mars dome primitive ({name}); the script's NFadeL 130/131 calls collide with l60b/l60a and also drive flasher sprites"

# Public switch -> [(VPX type, object, projection or None)].
SWITCHES = {
	11: [("Kicker", "BallRelease", TROUGH)],
	12: [("Kicker", "BallRelease", TROUGH)],
	13: [("Kicker", "BallRelease", TROUGH)],
	14: [("Kicker", "BallRelease", TROUGH)],
	15: [("Kicker", "BallRelease", STACKING)],
	16: [("Trigger", "sw16", None)],
	17: [("Wall", "sw17", None)],
	18: [("Wall", "sw18", None)],
	19: [("Wall", "sw19", None)],
	20: [("Primitive", "Rotor", WINDMILL_OPTO)],
	21: [("Trigger", "sw21", None)],
	23: [("Kicker", "sw23", None)],
	24: [("Gate", "sw24", None)],
	25: [("Trigger", "sw25", None)],
	26: [("Trigger", "sw26", None)],
	27: [("Trigger", "sw27", None)],
	28: [("Trigger", "sw28", None)],
	29: [("Kicker", "sw29", None)],
	30: [("Kicker", "Drain", TRACK_POPPER)],
	32: [("Trigger", "sw32", None)],
	33: [("Spinner", "sw33", None)],
	34: [("Trigger", "sw34", None)],
	35: [("Trigger", "sw35", None)],
	36: [("Wall", "sw36a", None), ("Wall", "sw36b", None)],
	37: [("Trigger", "sw37", None)],
	38: [("Wall", "sw38", None)],
	39: [("Primitive", "TestCar", CAR_DOWN)],
	40: [("Wall", "sw40", None)],
	42: [("Spinner", "sw42", None)],
	43: [("Wall", "sw43", None)],
	44: [("Wall", "sw44", None)],
	45: [("Wall", "sw45", None)],
	47: [("Trigger", "sw47", None)],
	48: [("Trigger", "sw48", None)],
	49: [("Bumper", "sw49", None)],
	50: [("Bumper", "sw50", None)],
	51: [("Bumper", "sw51", None)],
	52: [("Kicker", "sw52", None)],
	57: [("Trigger", "sw57", None)],
	58: [("Trigger", "sw58", None)],
	59: [("Wall", "LeftSlingShot", None)],
	60: [("Trigger", "sw60", None)],
	61: [("Trigger", "sw61", None)],
	62: [("Wall", "RightSlingShot", None)],
	81: [("Flipper", "RightFlipper", EOS)],
	83: [("Flipper", "LeftFlipper", EOS)],
}

# Public solenoid -> [(VPX type, object, projection or None)].
# Note: public 25/26 placements follow the ROM's proven firing order (public 26 fires after sw35 for Left lower
# accelerator magnet; public 25 fires after sw34 for Right lower accelerator magnet), while both stay conflicted
# and observed due to the open Q25/Q26 conflict against the manual and script callbacks.
SOLENOIDS = {
	1: [("Kicker", "BallRelease", None)],
	2: [("Plunger", "AutoPlunger", None)],
	3: [("Kicker", "sw23", None)],
	4: [("Primitive", "Rotor", None)],
	5: [("Primitive", "TestCar", GARAGE_COIL.format(coil="Garage Release"))],
	6: [("Kicker", "sw52", None)],
	7: [("Kicker", "Drain", TRACK_POPPER)],
	8: [("Kicker", "sw29", None)],
	9: [("Bumper", "sw49", None)],
	10: [("Bumper", "sw50", None)],
	11: [("Bumper", "sw51", None)],
	12: [("Wall", "sw18", DROP_RESET)],
	13: [("Flipper", "diverterRamp", None)],
	14: [("Primitive", "TestCar", GARAGE_COIL.format(coil="Garage Raise"))],
	17: [("Wall", "LeftSlingShot", None)],
	18: [("Wall", "RightSlingShot", None)],
	19: [("Primitive", "FlasherT4", ("note", FLASHER_DOME_19))],
	20: [("Trigger", "TopMagnet", None)],
	21: [("Flipper", "RDiverter", None)],
	22: [("Flipper", "LDiverter", None)],
	23: [("Wall", "OrbitPost", None)],
	25: [("Trigger", "BottomMagnet", None)],
	26: [("Trigger", "LeftMagnet", None)],
	27: [("Wall", "LRL", None)],
	28: [("Wall", "LRR", None)],
	29: [("Primitive", "Flag", MIDWAY_SIGN)],
	30: [("Primitive", "FlasherT1", ("note", FLASHER_DOME_SLING.format(name="FlasherT1")))],
	31: [("Primitive", "FlasherT2", ("note", FLASHER_DOME_SLING.format(name="FlasherT2")))],
	46: [("Flipper", "RightFlipper", None)],
	48: [("Flipper", "LeftFlipper", None)],
}

# Public lamp -> [(VPX type, object, note or None)]: the Light each lamp's NFadeL call drives.
LAMPS: dict[int, list[tuple[str, str, str | None]]] = {}
for _address in range(1, 79):
	if _address == 8:
		LAMPS[_address] = [("Light", "l8a", "left outlane Special & Millions bulb"), ("Light", "l8b", "right outlane Special & Millions bulb")]
	elif _address == 60:
		LAMPS[_address] = [("Light", "l60b", "left spinner Spinners X2 bulb"), ("Light", "l60a", "right spinner Spinners X2 bulb")]
	elif _address in (7, 15, 23):
		LAMPS[_address] = [("Light", f"l{_address}", f"primary pop-bumper LED light (table pairs render double l{_address}b 20 VPU below)")]
	else:
		LAMPS[_address] = [("Light", f"l{_address}", None)]


def _candidates(extracted: Path, vpx: Path) -> dict[tuple[str, str], dict]:
	candidates = extract_spatial_candidates(extracted, vpx)
	if candidates["source"]["vpx_sha256"] != TABLE_SHA256:
		raise SystemExit("the retained table is not the pinned NASCAR Zedonius 1.01 table")
	if candidates["bounds"] != BOUNDS:
		raise SystemExit(f"unexpected table bounds {candidates['bounds']}")
	return {(item["type"], item["name"]): item for item in candidates["objects"]}


def _point(by_key: dict, kind: str, name: str) -> tuple[float, float]:
	found = by_key.get((kind, name))
	if found is None:
		raise SystemExit(f"missing table object {kind} {name}")
	return found["x"], found["y"]


def _world_obj_bounds(world_obj: Path, names: set[str]) -> dict[str, tuple[float, float]]:
	if not world_obj.is_file():
		raise SystemExit(f"missing retained world-space OBJ export: {world_obj}")
	digest = hashlib.sha256(world_obj.read_bytes()).hexdigest()
	if digest != WORLD_OBJ_SHA256:
		raise SystemExit(f"world-space OBJ export hash mismatch: {digest} != {WORLD_OBJ_SHA256}")
	current: str | None = None
	extents: dict[str, list[float]] = {}
	for line in world_obj.read_text(encoding="utf-8", errors="replace").splitlines():
		if line.startswith(("o ", "g ")):
			current = line.split(None, 1)[1].strip()
		elif line.startswith("v ") and current in names:
			_, x_s, y_s = line.split()[:3]
			x, y = float(x_s), float(y_s)
			box = extents.get(current)
			if box is None:
				extents[current] = [x, x, y, y]
			else:
				if x < box[0]:
					box[0] = x
				if x > box[1]:
					box[1] = x
				if y < box[2]:
					box[2] = y
				if y > box[3]:
					box[3] = y
	missing = sorted(names - set(extents))
	if missing:
		raise SystemExit(f"world-space OBJ export is missing vertices for: {missing}")
	return {
		name: (round(((box[0] + box[1]) / 2.0) / BOUNDS["right"], 6), round(((box[2] + box[3]) / 2.0) / BOUNDS["bottom"], 6))
		for name, box in extents.items()
	}


def _entries(
	by_key: dict,
	rows: list[tuple[str, str, str | tuple[str, str] | None]],
	world_overrides: dict[tuple[str, str], tuple[float, float]] | None = None,
) -> list[dict]:
	entries = []
	for kind, name, note in rows:
		if world_overrides and (kind, name) in world_overrides:
			x, y = world_overrides[(kind, name)]
		else:
			x, y = _point(by_key, kind, name)
		entry: dict = {"object": name, "type": kind, "x": x, "y": y}
		if isinstance(note, tuple):
			entry[note[0]] = note[1]
		elif note:
			entry["projection" if kind != "Light" else "note"] = note
		entries.append(entry)
	return entries


def _gi(extracted: Path, by_key: dict) -> list[dict]:
	collections = {item["name"]: item["items"] for item in json.loads((extracted / "collections.json").read_text(encoding="utf-8"))}
	# Exclude Opto1 (Pit Lock opto LED indicator) and lights without a bulb mesh (gi1, gi21 have show_bulb_mesh=false
	# and lack physical socket evidence on Page 109 or in the retained geometry).
	lights = []
	for name in collections["aGILights"]:
		if not name.lower().startswith("gi") or ("Light", name) not in by_key:
			continue
		light_data = json.loads((extracted / "gameitems" / f"Light.{name}.json").read_text(encoding="utf-8"))["Light"]
		if not light_data.get("show_bulb_mesh"):
			continue
		lights.append(name)
	lights.sort(key=lambda s: (int(s[2:]) if s[2:].isdigit() else 999, s.casefold()))
	return [{"object": name, "collapsed": [name], "x": _point(by_key, "Light", name)[0], "y": _point(by_key, "Light", name)[1]} for name in lights]


def build(extracted: Path, vpx: Path, world_obj: Path | None = None) -> dict:
	by_key = _candidates(extracted, vpx)
	obj_path = world_obj if world_obj is not None else (vpx.parent / WORLD_OBJ_RELATIVE)
	obj_centers = _world_obj_bounds(obj_path, {"Flag", "sw49Ring", "sw50Ring", "sw51Ring"})
	control_checks = []
	for bumper_name, ring_name in (("sw49", "sw49Ring"), ("sw50", "sw50Ring"), ("sw51", "sw51Ring")):
		tx, ty = _point(by_key, "Bumper", bumper_name)
		ox, oy = obj_centers[ring_name]
		offset = round(((tx - ox) ** 2 + (ty - oy) ** 2) ** 0.5, 6)
		if offset > 0.001:
			raise SystemExit(f"world-space OBJ control mismatch on {bumper_name}/{ring_name}: {offset}")
		control_checks.append({"table_object": bumper_name, "obj_object": ring_name, "offset": offset})
	world_overrides = {("Primitive", "Flag"): obj_centers["Flag"]}
	return {
		"format": "pinmame-nascar-spatial-seed",
		"version": 1,
		"machine_id": "stern.nascar.2005",
		"table": {
			"sha256": TABLE_SHA256,
			"width": BOUNDS["right"],
			"height": BOUNDS["bottom"],
			"units": "vpx",
			"world_obj_export": {
				"path": f"external:pinmame-vpx-sources/stern/nascar-2005/{WORLD_OBJ_RELATIVE.as_posix()}",
				"sha256": WORLD_OBJ_SHA256,
				"control_cross_check": control_checks,
			},
		},
		"switch": {str(address): _entries(by_key, rows) for address, rows in sorted(SWITCHES.items())},
		"solenoid": {str(address): _entries(by_key, rows, world_overrides) for address, rows in sorted(SOLENOIDS.items())},
		"lamp": {str(address): _entries(by_key, rows) for address, rows in sorted(LAMPS.items())},
		"gi": {"0": _gi(extracted, by_key)},
	}


def canonical(value: dict) -> str:
	return json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--extracted", type=Path, required=True)
	parser.add_argument("--vpx", type=Path, required=True)
	parser.add_argument("--world-obj", type=Path, default=None)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	text = canonical(build(args.extracted, args.vpx, args.world_obj))
	if args.check:
		if not SEED_PATH.is_file() or SEED_PATH.read_bytes() != text.encode("utf-8"):
			raise SystemExit(f"NASCAR spatial seed drift: {SEED_PATH}")
		print("NASCAR spatial seed matches the retained extraction.")
		return
	SEED_PATH.parent.mkdir(parents=True, exist_ok=True)
	SEED_PATH.write_bytes(text.encode("utf-8"))
	print(f"Wrote {SEED_PATH}")


if __name__ == "__main__":
	main()
