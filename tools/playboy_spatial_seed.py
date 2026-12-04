#!/usr/bin/env python3
"""Freeze the Playboy table objects the curator places devices on.

Reads the retained ``vpxtool`` extraction of ``Playboy (Bally 1978).vpx`` and writes
``tools/seeds/bally/playboy-1978-spatial.json``: the playfield bounds and, for every object the
definition uses, its raw centre and normalized coordinate. It also writes the table-geometry excerpt
``evidence/excerpts/bally.playboy.1978/vpx-table.md`` from the same data. ``--check`` refuses drift in
either file and writes nothing.

    python tools/playboy_spatial_seed.py --extracted <vpx-sources/bally/playboy-1978/extracted-vpxtool> --vpx <...vpx> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))
from build_external_evidence_manifest import MANIFEST_FILENAME, check_manifest  # noqa: E402
from pinmame_game_defs.spatial import extract_spatial_candidates  # noqa: E402

OUTPUT = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-spatial.json"
EXCERPT = ROOT / "evidence" / "excerpts" / "bally.playboy.1978" / "vpx-table.md"
# Collidable walls the script binds: the five drop targets, the drop target rebound and the two slingshots.
WALLS = {"sw1", "sw2", "sw3", "sw4", "sw5", "sw33", "LeftSlingShot", "RightSlingShot"}
TRIGGERS = {"sw18", "sw19", "sw20", "sw21", "sw22", "sw23", "sw24", "sw24a", "sw30", "sw31"}
TARGETS = {"sw17", "sw25", "sw26", "sw27", "sw28", "sw29"}
KICKERS = {"Drain", "sw32"}
# Not a placement: the apron primitive behind which lamp 59's light sits, named in that lamp's note.
PRIMITIVES = {"creditlight_prim"}
GAME = "playboy"
# The retained table and its extraction, pinned as a pair: regeneration refuses any other table or extraction.
TABLE_SHA256 = "fe8d6199fbeaf1b5ed7673e3420897fa2a7d2776f53898e2f5cc0daa473eb8f6"
EXTRACTION_MANIFEST_SHA256 = "5fc91e7d76757343856a7c843d809b584b907f16f4d28cae6d843a1553102a69"


def item(gameitems: Path, file: str) -> dict:
	return next(iter(json.loads((gameitems / file).read_text(encoding="utf-8")).values()))


def script_lights(extracted: Path) -> dict[int, str]:
	script = (extracted / "script.vbs").read_text(encoding="utf-8", errors="replace")
	return {int(number): name for number, name in re.findall(r"^\s*Set Lights\((\d+)\)\s*=\s*(\w+)", script, re.M)}


def keep(vtype: str, name: str, lights: set[str]) -> bool:
	return (
		(vtype == "Light" and name in lights)
		or (vtype == "Wall" and name in WALLS)
		or (vtype == "Trigger" and name in TRIGGERS)
		or (vtype == "HitTarget" and name in TARGETS)
		or (vtype == "Kicker" and name in KICKERS)
		or (vtype == "Primitive" and name in PRIMITIVES)
		or vtype in {"Bumper", "Flipper"}
	)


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
	normalized = {(c["type"].casefold(), c["name"]): (c["x"], c["y"]) for c in candidates["objects"]}
	gameitems = extracted / "gameitems"
	lights = script_lights(extracted)
	objects = {}

	def add(name: str, vtype: str, x: float, y: float, method: str, file: str, **extra: object) -> None:
		point = normalized.get((vtype.casefold(), name))
		if point is None:
			raise SystemExit(f"the shared helper has no candidate for {vtype} {name}")
		if point != (round((x - left) / (right - left), 6), round((y - top) / (bottom - top), 6)):
			raise SystemExit(f"{vtype} {name}: this tool's point differs from the shared helper's {point}")
		objects[name] = {
			"type": vtype, "file": f"gameitems/{file}", "method": method, "raw_x": round(x, 4), "raw_y": round(y, 4),
			"x": point[0], "y": point[1], **extra,
		}

	for file in sorted(path.name for path in gameitems.glob("*.json")):
		vtype, name = file.split(".", 1)[0], file.split(".", 1)[1][:-5]
		if not keep(vtype, name, set(lights.values())):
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
		elif vtype == "Primitive":
			add(name, vtype, value["position"]["x"], value["position"]["y"], "position", file, image=value["image"])
		else:
			add(name, vtype, value["center"]["x"], value["center"]["y"], "center", file)
	missing = sorted((set(lights.values()) | WALLS | TRIGGERS | TARGETS | KICKERS | PRIMITIVES) - set(objects))
	if missing:
		raise SystemExit(f"objects absent from the extraction: {missing}")
	inventory = json.loads((extracted / MANIFEST_FILENAME).read_text(encoding="utf-8"))["files"]
	return {
		"bounds": {"left": left, "top": top, "right": right, "bottom": bottom},
		"extraction_inventory": {"bytes": sum(entry["size"] for entry in inventory), "files": len(inventory)},
		"extraction_manifest_sha256": manifest_sha256,
		"lamp_lights": {str(number): name for number, name in sorted(lights.items())},
		"objects": dict(sorted(objects.items(), key=lambda pair: pair[0].lower())),
		"table_sha256": table_sha256,
		"transformation": (
			f"x = raw_x / {right:g}, y = raw_y / {bottom:g}, rounded to six places. Wall objects use the mean of their drag points; Light, Trigger, Bumper, Flipper and Kicker objects "
			"their stored centre; HitTarget objects their stored position."
		),
	}


EXCLUDED = (
	"- `Trigger001`: a visible wire rollover in the Grotto lane beside the `sw32` kicker. The script names it nowhere; its only part is membership of the Rollovers collection, whose `Rollovers_Hit` plays a rollover sound. Switch 32 is read from the `sw32` kicker the script's saucer stack holds the ball in.",
	"- `TriggerLF` and `TriggerRF`: invisible flipper physics helpers with no switch.",
	"- `BallRelease`: the kicker the script's `bsTrough` kicks a new ball from (`bsTrough.InitKick BallRelease`); the machine has no trough, and its outhole kicker (7) acts at the outhole, the `Drain` kicker.",
	"- The `GI_*`, `gi001`-`gi050` and `gi_extra_*` lights: general illumination; the script's UpdateMultipleLamps switches the GI_a, GI_b and GI_Extra collections from lamp 13, and none is a lamp output of its own.",
	"- `pl1`-`pl4`: player lights the script copies from the back box lamps 15, 31, 47 and 63.",
	"- `sw1a`-`sw5a` (walls) and `sw1p`-`sw5p` (primitives), which the script's DT1-DT5 arrays pair with the `sw1`-`sw5` walls, and the `psw17` and `psw25`-`psw29` primitives its ST arrays pair with the hit targets: animation parts the script moves. The `sw` walls and hit targets carry the switches.",
)


def excerpt(seed: dict, info: dict, vpx: Path) -> str:
	bounds = seed["bounds"]
	lights = {name: number for number, name in seed["lamp_lights"].items()}
	lines = [
		"# Playboy - retained table geometry",
		"",
		f"The retained table is `{vpx.name}` ({vpx.stat().st_size:,} bytes, SHA-256 `{seed['table_sha256']}`), copied from the local table library. "
		f"Its info block names it \"{info['table_name']}\" by {info['author_name']}, table version {info['table_version']}, saved {info['table_save_date']} (save revision {info['table_save_rev']}); "
		"its description reads \"mods as of 8-25\" and credits Teisen's insert, lighting and target adjustments, DGrimmReaper's VR assets and HauntFreaks's small adjustments. "
		f"It was extracted with `vpxtool git:v0.33.3` into {seed['extraction_inventory']['files']:,} files totalling {seed['extraction_inventory']['bytes']:,} bytes, "
		f"verified against the canonical extraction manifest `{seed['extraction_manifest_sha256']}`. "
		f"Its playfield bounds are `left={bounds['left']:g} top={bounds['top']:g} right={bounds['right']:g} bottom={bounds['bottom']:g}`, so {seed['transformation'][0].lower()}{seed['transformation'][1:]}",
		"",
		"The objects are frozen in `tools/seeds/bally/playboy-1978-spatial.json` so the curator reproduces without the table; `tools/playboy_spatial_seed.py --check` rebuilds both that seed and this excerpt from the extraction.",
		"",
		"## Objects",
		"",
		"Every object the definition places a device on, with the gameitem it was read from, and the `creditlight_prim` primitive lamp 59's note names. Switches sit on the objects the script binds, except 38 and 39, whose handlers it crosses; coils sit on the parts they drive, which the script does not always bind (the outhole kicker on `Drain`, while the trough serves from `BallRelease`; the bumpers and slingshot walls, which kick the ball themselves). The script excerpt quotes the lines.",
		"",
		"| object | VPX type | gameitem | point | raw x | raw y | x | y |",
		"| --- | --- | --- | --- | ---: | ---: | ---: | ---: |",
	]
	for name, item in seed["objects"].items():
		if item["type"] == "Light":
			continue
		shown = f"{name} (image `{item['image']}`)" if item["type"] == "Primitive" else name
		lines.append(f"| {shown} | {item['type']} | `{item['file']}` | {item['method']} | {item['raw_x']} | {item['raw_y']} | {item['x']:.6f} | {item['y']:.6f} |")
	lines += [
		"",
		"## Lamp lights",
		"",
		"The Light each `Set Lights(n)` line binds. Every one is a bulb light (`is_bulb_light` true) that shows no bulb mesh, under the insert or feature it lights.",
		"",
		"| lamp | light | gameitem | image | is_bulb_light | show_bulb_mesh | raw x | raw y | x | y |",
		"| ---: | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |",
	]
	for name, item in sorted(((n, i) for n, i in seed["objects"].items() if i["type"] == "Light"), key=lambda pair: int(lights[pair[0]])):
		image = item["image"] or "(blank)"
		lines.append(
			f"| {lights[name]} | {name} | `{item['file']}` | {image} | {str(item['is_bulb_light']).lower()} | {str(item['show_bulb_mesh']).lower()} | {item['raw_x']} | {item['raw_y']} | {item['x']:.6f} | {item['y']:.6f} |"
		)
	objects = seed["objects"]
	button = math.dist((objects["l25"]["x"], objects["l25"]["y"]), (objects["sw30"]["x"], objects["sw30"]["y"]))
	window = math.dist((objects["l59"]["x"], objects["l59"]["y"]), (objects["creditlight_prim"]["x"], objects["creditlight_prim"]["y"]))
	lines += [
		"",
		f"Two of them light a feature rather than an insert: `l25` (lamp 25) lights the star rollover button, {button:.6f} normalized from the `sw30` trigger of switch 30 that the button is, "
		f"and `l59` (lamp 59) lights the apron's credit window, {window:.6f} normalized from the `creditlight_prim` primitive whose image is `Apron Credit`.",
	]
	lines += ["", "## Objects not used", "", *EXCLUDED, ""]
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
		path.write_bytes(text)
		print(f"wrote {path.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
