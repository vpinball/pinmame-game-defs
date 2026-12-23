#!/usr/bin/env python3
"""Freeze the Atlantis table objects the curator places devices on.

Reads the retained ``vpxtool`` extraction of ``Atlantis (Bally 1989) w VR Room v2.0.vpx`` and writes
``tools/seeds/bally/atlantis-1989-spatial.json``: the playfield bounds and, for every object the
definition uses, its raw point and normalized coordinate. It also writes the table-geometry excerpt
``evidence/excerpts/bally.atlantis.1989/vpx-table.md`` from the same data. ``--check`` refuses drift in
either file and writes nothing.

    python tools/atlantis_spatial_seed.py --base <vpx-sources/bally/atlantis-1989> [--check]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))
from build_external_evidence_manifest import MANIFEST_FILENAME, check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402
from pinmame_game_defs.spatial import extract_spatial_candidates  # noqa: E402

OUTPUT = ROOT / "tools" / "seeds" / "bally" / "atlantis-1989-spatial.json"
EXCERPT = ROOT / "evidence" / "excerpts" / "bally.atlantis.1989" / "vpx-table.md"
GAME = "atlantis"
TABLE_NAME = "Atlantis (Bally 1989) w VR Room v2.0.vpx"
# The retained table and its extraction, pinned as a pair: regeneration refuses any other table or extraction.
TABLE_SHA256 = "50567f5b924e8e5c600b057a65083d7e19266090ef7b60c3e662995c22d07076"
EXTRACTION_MANIFEST_SHA256 = "fc3d76fee5bdbb375aca853190640aac8e3e4cd075f671f95cb35c8cf278c2b4"

# Device -> the objects it stands on, one placement each. An inner list is averaged into one point.
SWITCH_OBJECTS = {
	**{n: [f"Wall.sw{n}"] for n in (1, 2, 3, 4)},
	12: ["Trigger.sw12"], 13: ["Trigger.sw13"], 16: ["Trigger.sw16"],
	17: ["Bumper.Bumper17"], 18: ["Bumper.Bumper18"], 19: ["Bumper.Bumper19"],
	22: ["Primitive.cprod"], 23: ["Trigger.sw23"], 24: ["Trigger.sw24"],
	**{n: [f"HitTarget.sw{n}"] for n in (25, 26, 27, 28, 29, 30, 33, 34, 35)},
	31: ["Wall.sw31a", "Wall.sw31b", "Wall.sw31c"], 32: ["Trigger.sw32"], 36: ["Spinner.sw36"],
	38: ["Trigger.sw38a", "Trigger.sw38b"], 39: ["Trigger.sw39"], 40: ["Trigger.sw40"],
	42: ["Trigger.sw42"], 43: ["Trigger.sw43"], 44: ["Kicker.sw44"], 45: ["Trigger.sw45b", "Trigger.sw45a"],
	46: ["Kicker.sw46"], 47: ["Kicker.sw47"], 48: ["Kicker.BallRelease"],
}
SOLENOID_OBJECTS = {
	1: ["Kicker.kVUKKicker"], 2: [["Wall.sw1", "Wall.sw2", "Wall.sw3", "Wall.sw4"]],
	4: ["Bumper.Bumper17"], 5: ["Bumper.Bumper18"], 6: ["Bumper.Bumper19"], 9: ["Primitive.cprod"],
	11: ["Kicker.kSaucerKicker"], 46: ["Flipper.RightFlipper"], 48: ["Flipper.LeftFlipper"],
}
# Lamps the script lights through something other than a light named after the address.
LAMP_OBJECTS = {
	13: ["Light.FlasherBulb13"], 43: ["Primitive.Flasherbase4"], 45: ["Primitive.Flasherbase2"], 46: ["Light.l46", "Light.l1"],
	62: ["Primitive.Flasherbase3"], 76: ["Primitive.Flasherbase5"], 77: ["Primitive.Flasherbase1"], 78: ["Light.lp2"],
	85: ["Flasher.l85"], 91: ["Light.FlasherBulb91"], 92: ["Light.FlasherBulb92"],
}
INSERT_LAMPS = (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 30, 31, 34, 35, 36, 37, 38, 39, 40, 41, 42, 47,
	51, 52, 53, 55, 56, 66, 67, 68, 69, 70, 71, 72, 82, 83, 84, 86, 87, 88)
# The general illumination bulbs the script switches with each relay lamp.
GI_WHITE = ("3", "4", "7", "8", "9", "10", "11", "12b", "13b", "14b", "15b", "16b", "17b", "19b", "20b", "21b", "22b", "23b", "24b", "25", "26", "27", "28", "29", "30b")
GI_RED = ("9r", "10r", "11r", "12r", "13r", "14r", "15r", "16r", "17r", "19r", "20r", "21r", "22r", "23r", "24r", "25r", "26r", "27r", "28r", "29r", "30r")
GI_LEFT_OUT = ("1x", "2x", "5x", "6x")
# The table's jackpot-flasher light, which is not a placement: the drawing puts the bulb elsewhere.
UNPLACED_OBJECTS = ("Light.l60",)


def bindings() -> dict[str, list]:
	result = {f"switch.{n}": names for n, names in SWITCH_OBJECTS.items()}
	result |= {f"solenoid.{n}": names for n, names in SOLENOID_OBJECTS.items()}
	result |= {f"lamp.{n}": LAMP_OBJECTS.get(n, [f"Light.l{n}"]) for n in sorted({*LAMP_OBJECTS, *INSERT_LAMPS})}
	result["lamp.17"] = [f"Light.GIBulb{n}" for n in GI_RED]
	result["lamp.33"] = [f"Light.GIBulb{n}" for n in GI_WHITE]
	return result


def object_point(kind: str, value: dict) -> tuple[float, float, str]:
	if kind in ("Wall", "Flasher"):
		points = value["drag_points"]
		if kind == "Wall":
			return sum(p["x"] for p in points) / len(points), sum(p["y"] for p in points) / len(points), "mean of the drag points"
		xs, ys = [p["x"] for p in points], [p["y"] for p in points]
		return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, "middle of the drag points' extent"
	if kind in ("HitTarget", "Primitive"):
		return value["position"]["x"], value["position"]["y"], "position"
	return value["center"]["x"], value["center"]["y"], "center"


def build(base: Path) -> dict:
	vpx, extracted = base / "source" / TABLE_NAME, base / "extracted-vpxtool"
	if file_sha256(vpx) != TABLE_SHA256:
		raise SystemExit(f"{vpx} is not the retained table")
	try:
		manifest = check_manifest(extracted, GAME)
	except ValueError as error:
		raise SystemExit(f"the extraction does not match its manifest: {error}") from error
	if manifest != EXTRACTION_MANIFEST_SHA256:
		raise SystemExit(f"this is not the retained table's extraction: manifest {manifest}")
	candidates = extract_spatial_candidates(extracted, vpx)
	bounds = candidates["bounds"]
	if (bounds["left"], bounds["top"]) != (0, 0):
		raise SystemExit("the table's playfield no longer starts at the origin")
	normalized = {(c["type"].casefold(), c["name"]): (c["x"], c["y"]) for c in candidates["objects"]}
	names = {name for entries in bindings().values() for entry in entries for name in (entry if isinstance(entry, list) else [entry])}
	objects = {}
	for key in sorted(names | set(UNPLACED_OBJECTS)):
		kind, name = key.split(".", 1)
		value = next(iter(json.loads((extracted / "gameitems" / f"{key}.json").read_text(encoding="utf-8")).values()))
		x, y, method = object_point(kind, value)
		point = (round(x / bounds["right"], 6), round(y / bounds["bottom"], 6))
		shared = normalized.get((kind.casefold(), name))
		if kind != "Flasher" and shared is not None and shared != point:
			raise SystemExit(f"{key}: this tool's point {point} differs from the shared helper's {shared}")
		record = {"method": method, "raw_x": round(x, 4), "raw_y": round(y, 4), "x": point[0], "y": point[1]}
		if not (0 <= point[0] <= 1 and 0 <= point[1] <= 1):
			record["clamped"] = [min(max(point[0], 0.0), 1.0), min(max(point[1], 0.0), 1.0)]
		if kind == "Light":
			record["show_bulb_mesh"] = value["show_bulb_mesh"]
		objects[key] = record
	inventory = json.loads((extracted / MANIFEST_FILENAME).read_text(encoding="utf-8"))["files"]
	return {
		"bindings": bindings(),
		"bounds": bounds,
		"extraction_inventory": {"bytes": sum(entry["size"] for entry in inventory), "files": len(inventory)},
		"extraction_manifest_sha256": manifest,
		"format": "atlantis-table-objects",
		"machine_id": "bally.atlantis.1989",
		"objects": objects,
		"script_sha256": file_sha256(extracted / "script.vbs"),
		"table_sha256": TABLE_SHA256,
		"transformation": f"x = raw x / {bounds['right']:g}, y = raw y / {bounds['bottom']:g}, rounded to six places",
	}


def check_gi(base: Path) -> None:
	"""Every G.I. bulb of the table's own collection is in the string its name gives it, or left out by name."""
	collections = json.loads((base / "extracted-vpxtool" / "collections.json").read_text(encoding="utf-8"))
	bulbs = {name.removeprefix("GIBulb") for name in next(c for c in collections if c["name"] == "GIBulbs")["items"]}
	expected = (sorted(n for n in bulbs if n.endswith("r")), sorted(n for n in bulbs if n[-1] not in "rx"), sorted(n for n in bulbs if n.endswith("x")))
	if (sorted(GI_RED), sorted(GI_WHITE), sorted(GI_LEFT_OUT)) != expected:
		raise SystemExit("the G.I. strings differ from the table's GIBulbs collection and its name suffixes")


def excerpt(seed: dict, base: Path) -> str:
	vpx = base / "source" / TABLE_NAME
	info = json.loads((base / "extracted-vpxtool" / "info.json").read_text(encoding="utf-8"))
	script = (base / "extracted-vpxtool" / "script.vbs").read_text(encoding="utf-8", errors="replace")
	assigned: dict[int, set[str]] = {}
	for number, name in re.findall(r"^\s*Lampz\.MassAssign\((\d+)\)\s*=\s*(\w+)", script, re.M):
		assigned.setdefault(int(number), set()).add(name)
	for number in [*INSERT_LAMPS, 46, 78]:
		for key in seed["bindings"][f"lamp.{number}"]:
			if key.split(".", 1)[1] not in assigned.get(number, set()):
				raise SystemExit(f"the script does not assign {key} to lamp {number}")
	users: dict[str, list[str]] = {}
	for device, entries in seed["bindings"].items():
		for entry in entries:
			for key in entry if isinstance(entry, list) else [entry]:
				users.setdefault(key, []).append(device)
	inventory = seed["extraction_inventory"]
	lines = [
		"# Atlantis - retained table geometry",
		"",
		f"The retained table is `{TABLE_NAME}` ({vpx.stat().st_size:,} bytes, SHA-256 `{seed['table_sha256']}`), copied from the local table library. "
		f"Its info block names it \"{info['table_name']}\" by {info['author_name']}, version {info['table_version']}. "
		f"`vpxtool git:v0.33.3` extracted {inventory['files']:,} files totalling {inventory['bytes']:,} bytes, canonical manifest `{seed['extraction_manifest_sha256']}`. "
		f"Normalized: {seed['transformation']}.",
		"",
		f"The embedded script (SHA-256 `{seed['script_sha256']}`) binds the same switches, coils and lamps as the pinned corpus script of [runtime-bindings.md](runtime-bindings.md).",
		"",
		"The objects are frozen in `tools/seeds/bally/atlantis-1989-spatial.json`; `tools/atlantis_spatial_seed.py --check` rebuilds that seed and this file from the extraction.",
		"",
		"## Objects",
		"",
		"| Object | Devices | Point | Raw x | Raw y | x | y |",
		"|---|---|---|---:|---:|---:|---:|",
	]
	for key, item in seed["objects"].items():
		lines.append(f"| {key} | {', '.join(users.get(key, ['(not placed)']))} | {item['method']} | {item['raw_x']} | {item['raw_y']} | {item['x']:.6f} | {item['y']:.6f} |")
	off = [key for key, item in seed["objects"].items() if "clamped" in item]
	lines += [
		"",
		f"{', '.join(off)} stand just behind the playfield's rear edge, on the back panel. The definition clamps their y to 0.",
		"",
		"## How the script binds them",
		"",
		"- Insert lamps: `Lampz.MassAssign(n)` binds each lamp's light, named `l` and the public address. Lamp 46 drives `l1` and `l46`. Every light is a glow under its insert without a bulb mesh.",
		"- Lamp 78 drives `lp2` at the drain post, and the post itself.",
		"- `LampzTimer_Timer` (4862-4920) flashes the domes: 77 to `Flasherbase1`, 45 to `Flasherbase2`, 62 to `Flasherbase3`, 43 to `Flasherbase4` and 76 to `Flasherbase5`. It flashes 13, 91 and 92 through the `FlasherBulb` lights of the same number (1421-1427).",
		"- `SetGIIllumination` (1776) and `InitGI` (1518) split the bulbs by name: an `r` at the end is red, switched by 17 and 65; the others are white, switched by 33 and 81.",
		"- `BallRelease`, the kicker that serves the ball, stands for switch 48 (617-618).",
		"- Switches 39 and 40 close once a ball within 20 units of `sw39` or `sw40` has almost stopped; for 39 it must also be below z 75 (1164-1182). The kickers beside those triggers belong to coils 11 and 1.",
		"- `l60`: the script lights this one and `l34`, both at the jackpot insert, with the jackpot flasher (60). The lamp drawing prints that bulb behind the left targets, so `l60` places nothing.",
		"",
		"## Not used",
		"",
		f"- `{'`, `'.join('GIBulb' + n for n in GI_LEFT_OUT)}`: bulbs under the inlanes that the author offers as an option (`EnableGIInlane`). The playfield scan shows solid wood there.",
		"- `Drain`: catches the ball at (0.475, 0.969), in front of the outhole. It is not the switch 8 position.",
		"- The table has no object for coils 3, 7, 8, 10, 12, 14 and 18, or for switches 8, 20, 21 and 37, that marks the part's position.",
		"",
	]
	return "\n".join(lines)


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--base", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	seed = build(args.base)
	check_gi(args.base)
	outputs = {
		OUTPUT: (json.dumps(seed, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"),
		EXCERPT: excerpt(seed, args.base).encode("utf-8"),
	}
	if args.check:
		drift = [path.relative_to(ROOT).as_posix() for path, data in outputs.items() if not path.is_file() or path.read_bytes() != data]
		if drift:
			print(f"spatial seed drift: {', '.join(drift)}", file=sys.stderr)
			return 1
		print("spatial seed and table excerpt match the retained extraction")
		return 0
	for path, data in outputs.items():
		path.write_bytes(data)
		print(f"wrote {path.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
