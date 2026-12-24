#!/usr/bin/env python3
"""Freeze the retained table's geometry for the Transformers Pro spatial curator.

``tools/curate_transformers_pro_spatial.py`` must reproduce without the retained table, so every table object that it places a
device on, and every object that a drawing, photograph or board-scan fit uses as a control, is stored with its normalized
position in ``tools/seeds/stern/transformers-pro-2011-spatial.json``, with the objects that the table's script and lamp numbers
tie to each address. This tool rebuilds that seed from the vpxtool extraction and refuses a table whose hash or bounds, or an
extraction whose manifest, differ from the pinned ones.

    python tools/transformers_pro_2011_spatial_seed.py --extracted <vpw-2.3.1/extracted> --vpx <table.vpx> [--check]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for import_root in (ROOT / "src", ROOT / "tools"):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

from build_external_evidence_manifest import check_manifest  # noqa: E402
from curate_transformers_pro_spatial import BACK_PANEL_BULBS, BOUNDS, EMBEDDED_SCRIPT_SHA256, EXTRACTION_MANIFEST_SHA256, MACHINE_ID, SPATIAL_SEED_PATH, TABLE_SHA256, needed_objects  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256, load_json, write_json  # noqa: E402
from pinmame_game_defs.spatial import extract_spatial_candidates  # noqa: E402


def _sub_body(script: str, name: str) -> str:
	found = re.search(rf"(?ims)^Sub {re.escape(name)}\b.*?\bEnd Sub", script)
	if found is None:
		raise ValueError(f"the script has no sub {name}")
	return found.group(0)


def _solenoid_object(script: str, callback: str) -> str | None:
	"""The one table object that a solenoid callback fires."""
	if found := re.fullmatch(r"vpmFlasher (\w+),|vpmSolGate (\w+),false,", callback):
		return found.group(1) or found.group(2)
	if found := re.fullmatch(r"(\w+)\.SolOut", callback):
		return re.search(rf"{found.group(1)}\.Init(?:Saucer|Kick) (\w+)", script).group(1)
	if not re.fullmatch(r"\w+", callback):
		return None
	body = _sub_body(script, callback)
	if re.search(r"bsTrough\.ExitSol_On", body):
		return re.search(r"\.InitExit (\w+)", script).group(1)
	found = re.search(r"Sound_Flash_Relay enabled, (\w+)|FlipperActivate (\w+),|^\s*(\w+)\.ObjRotX = ", body, re.MULTILINE)
	return next(filter(None, found.groups())) if found else None


def bindings(extracted: Path) -> dict[str, dict[str, list[str]]]:
	"""The objects that the table ties to each public address."""
	if file_sha256(extracted / "script.vbs") != EMBEDDED_SCRIPT_SHA256:
		raise ValueError("not the pinned embedded script")
	script = (extracted / "script.vbs").read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
	result: dict[str, dict[str, set[str]]] = {"switch": {}, "solenoid": {}, "lamp": {}}
	for name, body in re.findall(r"(?ims)^Sub (\w+)_(?:Hit|Spin)\b(.*?)\bEnd Sub", script):
		for address in re.findall(r"(?:Controller\.Switch\(|PulseSw |STHit )(\d+)", body):
			result["switch"].setdefault(address, set()).add(name)
	name, address = re.search(r"\.InitSaucer (\w+), (\d+),", script).groups()
	result["switch"].setdefault(address, set()).add(name)
	for address, callback in re.findall(r'(?m)^\s*SolCallback\((\d+)\)\s*=\s*"([^"]*(?:""[^"]*)*)"', script):
		if name := _solenoid_object(script, callback):
			result["solenoid"].setdefault(address, set()).add(name)
	mapped = next(item["items"] for item in load_json(extracted / "collections.json") if item["name"] == "AllLamps")
	for name in mapped:
		light = load_json(extracted / "gameitems" / f"Light.{name}.json")["Light"]
		result["lamp"].setdefault(str(light["timer_interval"]), set()).add(name)
	return {kind: {address: sorted(names) for address, names in sorted(items.items(), key=lambda item: int(item[0]))} for kind, items in result.items()}


def build(extracted: Path, vpx: Path) -> dict[str, object]:
	if file_sha256(vpx) != TABLE_SHA256:
		raise ValueError(f"not the pinned table: {vpx}")
	if check_manifest(extracted, "tf_180") != EXTRACTION_MANIFEST_SHA256:
		raise ValueError(f"not the pinned extraction: {extracted}")
	candidates = extract_spatial_candidates(extracted, vpx)
	if candidates["bounds"] != {"left": 0.0, "top": 0.0, "right": BOUNDS[0], "bottom": BOUNDS[1]}:
		raise ValueError(f"unexpected playfield bounds: {candidates['bounds']}")
	found: dict[str, dict[str, object]] = {}
	for item in candidates["objects"]:
		if item["name"] in found:
			raise ValueError(f"two table objects are called {item['name']}")
		found[item["name"]] = item
	objects = {}
	for name in needed_objects():
		item = found[name]
		objects[name] = {"type": item["type"], "x": item["x"], "y": item["y"]}
	for name in BACK_PANEL_BULBS:
		# The bulbs stand at the rear edge, just outside the bounds, where the shared extractor lists nothing.
		position = load_json(extracted / "gameitems" / f"Primitive.{name}.json")["Primitive"]["position"]
		objects[name] = {"type": "Primitive", "x": round(position["x"] / BOUNDS[0], 6), "y": round(position["y"] / BOUNDS[1], 6)}
	return {"format": "pinmame-table-geometry", "version": 1, "machine_id": MACHINE_ID, "table_sha256": TABLE_SHA256, "bounds": list(BOUNDS), "bindings": bindings(extracted), "objects": objects}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--extracted", type=Path, required=True)
	parser.add_argument("--vpx", type=Path, required=True)
	parser.add_argument("--check", action="store_true", help="compare instead of writing")
	args = parser.parse_args()
	seed = build(args.extracted, args.vpx)
	if args.check:
		if load_json(SPATIAL_SEED_PATH) != seed:
			raise SystemExit(f"{SPATIAL_SEED_PATH} differs from the retained table")
		print("The geometry seed matches the retained table.")
		return
	write_json(SPATIAL_SEED_PATH, seed)
	print(f"Wrote {SPATIAL_SEED_PATH}")


if __name__ == "__main__":
	main()
