#!/usr/bin/env python3
"""Freeze the Eight Ball table objects the curator places devices on.

Reads the retained ``vpxtool`` extraction of ``Eight Ball  new plastics (Bally 1977).vpx`` and writes
``tools/seeds/bally/eight-ball-1977-spatial.json``: the playfield bounds and, for every object the
definition uses, its raw centre and normalized coordinate. It also writes the table-geometry excerpt
``evidence/excerpts/bally.eight-ball.1977/vpx-table.md`` from the same data. ``--check`` refuses drift in
either file and writes nothing.

    python tools/eight_ball_spatial_seed.py --extracted <vpx-sources/bally/eight-ball-1977/extracted-vpxtool> --vpx <...vpx> [--check]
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
sys.path.insert(0, str(ROOT / "src"))
from build_external_evidence_manifest import MANIFEST_FILENAME, check_manifest  # noqa: E402
from pinmame_game_defs.spatial import extract_spatial_candidates  # noqa: E402

OUTPUT = ROOT / "tools" / "seeds" / "bally" / "eight-ball-1977-spatial.json"
EXCERPT = ROOT / "evidence" / "excerpts" / "bally.eight-ball.1977" / "vpx-table.md"
# Collidable walls the script binds: the three ten-point rebounds and the two slingshots.
WALLS = {"sw1a", "sw1b", "sw1c", "LeftSlingShot", "RightSlingShot"}
TRIGGERS = {"sw3", "sw26", "sw29", "sw30", "sw31", "sw32", "sw33", "sw34"}
TARGETS = {"sw2", "sw25", "sw27", "sw28"}
KICKERS = {"Drain"}
SPINNERS = {"sw17"}
# The plunger object the script fires for the side return kicker; its head ends its stroke at the lane's foot.
PLUNGERS = {"KickBack"}
GAME = "eightbll"
# The retained table and its extraction, pinned as a pair: regeneration refuses any other table or extraction.
TABLE_SHA256 = "1a457d863c4d1950f3b4b7701062150a121d0235f9baaf80c5a95535afa6f8fe"
EXTRACTION_MANIFEST_SHA256 = "d89011d75a450e48dd2f87121fc67c9206f8adf0b024b01f441cc017d95683ed"


def item(gameitems: Path, file: str) -> dict:
	return next(iter(json.loads((gameitems / file).read_text(encoding="utf-8")).values()))


def script_lights(extracted: Path) -> dict[int, list[str]]:
	"""Lamp number -> the lights the script binds it to; lamp 43 is bound to an array of two."""
	script = (extracted / "script.vbs").read_text(encoding="utf-8", errors="replace")
	lights = {int(number): [name] for number, name in re.findall(r"^\s*Set Lights\((\d+)\)\s*=\s*(\w+)", script, re.M)}
	for number, names in re.findall(r"^\s*Lights\((\d+)\)\s*=\s*array\(([^)]*)\)", script, re.M | re.I):
		lights[int(number)] = [name.strip() for name in names.split(",")]
	return lights


def build(extracted: Path, vpx: Path) -> dict:
	gamedata = json.loads((extracted / "gamedata.json").read_text(encoding="utf-8"))
	left, top, right, bottom = gamedata["left"], gamedata["top"], gamedata["right"], gamedata["bottom"]
	if (left, top) != (0.0, 0.0):
		raise SystemExit("the table's playfield no longer starts at the origin")
	table_sha256 = hashlib.sha256(vpx.read_bytes()).hexdigest()
	if table_sha256 != TABLE_SHA256:
		raise SystemExit(f"--vpx is not the retained table: SHA-256 {table_sha256}")
	try:
		manifest_sha256 = check_manifest(extracted, GAME)
	except ValueError as error:
		raise SystemExit(f"the extraction does not match its manifest: {error}") from error
	if manifest_sha256 != EXTRACTION_MANIFEST_SHA256:
		raise SystemExit(f"--extracted is not the retained table's extraction: manifest {manifest_sha256}")
	# The repository's shared helper normalizes every object; this tool only selects them and keeps the raw points.
	candidates = extract_spatial_candidates(extracted, vpx)
	if candidates["bounds"] != {"left": left, "top": top, "right": right, "bottom": bottom}:
		raise SystemExit("the shared helper read different playfield bounds")
	normalized = {(c["type"].casefold(), c["name"].casefold()): (c["x"], c["y"]) for c in candidates["objects"]}
	gameitems = extracted / "gameitems"
	lights = script_lights(extracted)
	# VBScript names are case-insensitive: the script writes l43 for the light the table stores as L43.
	light_names = {name.casefold() for names in lights.values() for name in names}
	stored: dict[str, str] = {}
	gi_lights: list[str] = []  # the general illumination lights that show a bulb; their twins without one only add glow
	objects = {}

	def norm(x: float, y: float) -> tuple[float, float]:
		return round((x - left) / (right - left), 6), round((y - top) / (bottom - top), 6)

	def add(name: str, vtype: str, x: float, y: float, method: str, file: str, **extra: object) -> None:
		point = normalized.get((vtype.casefold(), name.casefold()))
		if point is None:
			raise SystemExit(f"the shared helper has no candidate for {vtype} {name}")
		if point != norm(x, y):
			raise SystemExit(f"{vtype} {name}: this tool's point differs from the shared helper's {point}")
		objects[name] = {
			"type": vtype, "file": f"gameitems/{file}", "method": method, "raw_x": round(x, 4), "raw_y": round(y, 4),
			"x": point[0], "y": point[1], **extra,
		}

	wanted = {"Wall": WALLS, "Trigger": TRIGGERS, "HitTarget": TARGETS, "Kicker": KICKERS, "Spinner": SPINNERS, "Plunger": PLUNGERS}
	for file in sorted(path.name for path in gameitems.glob("*.json")):
		vtype, name = file.split(".", 1)[0], file.split(".", 1)[1][:-5]
		if vtype == "Light":
			if name.casefold() in light_names:
				stored[name.casefold()] = name
			elif not (name.startswith("GI_") and item(gameitems, file)["show_bulb_mesh"]):
				continue
			else:
				gi_lights.append(name)
		elif vtype not in {"Bumper", "Flipper"} and name not in wanted.get(vtype, ()):
			continue
		value = item(gameitems, file)
		if vtype == "Wall":
			points = value["drag_points"]
			add(name, vtype, sum(p["x"] for p in points) / len(points), sum(p["y"] for p in points) / len(points), "drag_point_centroid", file)
		elif vtype == "Light":
			add(name, vtype, value["center"]["x"], value["center"]["y"], "center", file,
				is_bulb_light=value["is_bulb_light"], show_bulb_mesh=value["show_bulb_mesh"], image=value["image"])
		elif vtype == "HitTarget":
			add(name, vtype, value["position"]["x"], value["position"]["y"], "position", file)
		elif vtype == "Plunger":
			x, y, stroke = value["center"]["x"], value["center"]["y"], value["stroke"]
			point = norm(x, y - stroke)
			objects[name] = {
				"type": vtype, "file": f"gameitems/{file}", "method": "stroke_end", "raw_x": round(x, 4), "raw_y": round(y - stroke, 4),
				"x": point[0], "y": point[1], "center_y": round(y, 4), "stroke": stroke,
			}
		else:
			add(name, vtype, value["center"]["x"], value["center"]["y"], "center", file)
	missing = sorted((light_names | {n.casefold() for names in wanted.values() for n in names}) - {n.casefold() for n in objects})
	if missing:
		raise SystemExit(f"objects absent from the extraction: {missing}")
	inventory = json.loads((extracted / MANIFEST_FILENAME).read_text(encoding="utf-8"))["files"]
	return {
		"bounds": {"left": left, "top": top, "right": right, "bottom": bottom},
		"extraction_inventory": {"bytes": sum(entry["size"] for entry in inventory), "files": len(inventory)},
		"extraction_manifest_sha256": manifest_sha256,
		"gi_lights": sorted(gi_lights),
		"lamp_lights": {str(number): [stored[name.casefold()] for name in names] for number, names in sorted(lights.items())},
		"objects": dict(sorted(objects.items(), key=lambda pair: pair[0].lower())),
		"table_sha256": table_sha256,
		"transformation": (
			f"x = raw_x / {right:g}, y = raw_y / {bottom:g}, rounded to six places. Wall objects use the mean of their drag points; Light, Trigger, Bumper, Flipper, Kicker and Spinner objects "
			"their stored centre; HitTarget objects their stored position; the KickBack plunger the point where its head ends its stroke (stored centre y minus stroke)."
		),
	}


EXCLUDED = (
	"- `BallRelease`: the kicker in the shooter lane from which the script's `bsTrough` serves a ball; the machine has no trough, and its outhole kicker (7) acts at the outhole, the `Drain` kicker.",
	"- `Gate1`, `Gate2` and `BallReleaseGate`: invisible one-way gates of the top arch and the shooter lane. The first two stand for the ball gates Figure II lists (A-1475-10 L., A-1475-9 R.); none has a switch.",
	"- The `GI` collection's lights as placements: the script sets them on once when the table loads (`For each xx in GI:xx.State = 1`) and no lamp or solenoid output drives them.",
	"- The `LED*` lights: the desktop view's score, credit and ball displays.",
	"- `_star` and the rubbers, posts and plastics: scenery without a switch.",
)


def excerpt(seed: dict, info: dict, vpx: Path) -> str:
	bounds = seed["bounds"]
	lines = [
		"# Eight Ball - retained table geometry",
		"",
		f"The retained table is `{vpx.name}` ({vpx.stat().st_size:,} bytes, SHA-256 `{seed['table_sha256']}`), copied from the local table library. "
		f"Its info block names it \"{info['table_name']}\" by {info['author_name']}, table version {info['table_version']}, described as \"{info['table_description']}\"; the first is a title left over from another table: "
		"the script runs `eightbll` and the playfield art, inserts and switches are Eight Ball's. "
		f"It was extracted with `vpxtool git:v0.33.3` into {seed['extraction_inventory']['files']:,} files totalling {seed['extraction_inventory']['bytes']:,} bytes, "
		f"verified against the canonical extraction manifest `{seed['extraction_manifest_sha256']}`. "
		f"Its playfield bounds are `left={bounds['left']:g} top={bounds['top']:g} right={bounds['right']:g} bottom={bounds['bottom']:g}`, so {seed['transformation'][0].lower()}{seed['transformation'][1:]}",
		"",
		"The objects are frozen in `tools/seeds/bally/eight-ball-1977-spatial.json` so the curator reproduces without the table; `tools/eight_ball_spatial_seed.py --check` rebuilds both that seed and this excerpt from the extraction.",
		"",
		"## Objects",
		"",
		"Every object the definition places a switch or coil on, with the gameitem it was read from. Switches sit on the objects the script binds; coils sit on the parts they drive.",
		"",
		"| object | VPX type | gameitem | point | raw x | raw y | x | y |",
		"| --- | --- | --- | --- | ---: | ---: | ---: | ---: |",
	]
	for name, entry in seed["objects"].items():
		if entry["type"] == "Light":
			continue
		how = entry["method"] if entry["type"] != "Plunger" else f"stroke_end (centre y {entry['center_y']} minus stroke {entry['stroke']:g})"
		lines.append(f"| {name} | {entry['type']} | `{entry['file']}` | {how} | {entry['raw_x']} | {entry['raw_y']} | {entry['x']:.6f} | {entry['y']:.6f} |")
	lines += [
		"",
		"## Lamp lights",
		"",
		"The Light or Lights each `Set Lights(n)` or `Lights(n) = array(...)` line binds, with their stored bulb flags. None shows a bulb mesh, so each point is the insert it lights, not a measured socket.",
		"",
		"| lamp | light | gameitem | image | is_bulb_light | show_bulb_mesh | raw x | raw y | x | y |",
		"| ---: | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |",
	]
	for number, names in sorted(seed["lamp_lights"].items(), key=lambda pair: int(pair[0])):
		for name in names:
			entry = seed["objects"][name]
			lines.append(
				f"| {number} | {name} | `{entry['file']}` | {entry['image'] or '(blank)'} | {str(entry['is_bulb_light']).lower()} | {str(entry['show_bulb_mesh']).lower()} | {entry['raw_x']} | {entry['raw_y']} | {entry['x']:.6f} | {entry['y']:.6f} |"
			)
	lines += [
		"",
		"`L11` is not used for a placement: the script binds lamp 11, the back box SHOOT AGAIN lamp, to a light under the bank shot rollover button (`sw3`), with the comment \"Light is also Extra Ball Backglass\".",
		"",
		"## General illumination lights", "",
		"The lights of the `GI` collection that show a bulb mesh. The table's other `GI_` lights stand beside them without a bulb and only add glow. They check the sockets measured on the photographs and place none.", "",
		"| light | gameitem | raw x | raw y | x | y |",
		"| --- | --- | ---: | ---: | ---: | ---: |",
		*(f"| {name} | `{entry['file']}` | {entry['raw_x']} | {entry['raw_y']} | {entry['x']:.6f} | {entry['y']:.6f} |" for name, entry in ((name, seed["objects"][name]) for name in seed["gi_lights"])),
		"",
		"## Objects not used", "", *EXCLUDED, "",
	]
	return "\n".join(lines)


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--extracted", type=Path, required=True)
	parser.add_argument("--vpx", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	seed = build(args.extracted, args.vpx)
	info = json.loads((args.extracted / "info.json").read_text(encoding="utf-8"))
	outputs = {
		OUTPUT: (json.dumps(seed, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"),
		EXCERPT: excerpt(seed, info, args.vpx).encode("utf-8"),
	}
	if args.check:
		drift = [path.relative_to(ROOT).as_posix() for path, text in outputs.items() if not path.is_file() or path.read_bytes() != text]
		if drift:
			print(f"spatial seed drift: {', '.join(drift)}", file=sys.stderr)
			return 1
		print("spatial seed and table excerpt match the retained extraction")
		return 0
	for path, text in outputs.items():
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(text)
		print(f"wrote {path.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
