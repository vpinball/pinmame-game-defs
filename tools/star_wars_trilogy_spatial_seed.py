#!/usr/bin/env python3
"""Regenerate the retained-table geometry seed for the Sega Star Wars Trilogy (1997) curator.

The curator must reproduce byte for byte without the retained table, so the objects it places are frozen in
``tools/seeds/sega/star-wars-trilogy-1997-spatial.json``. This tool rebuilds that seed from the retained vpxtool
extraction with the repository's own normalizing helper. It reads no coordinate until the extraction matches the file
count, byte count and manifest digest the curator pins, and it refuses to write when the table hash or bounds differ
from the pinned table.

An insert lamp is placed on the bulb light UpdateLamps drives for it, which lights that insert and draws no bulb mesh,
so the point is the insert's position, not a measured socket. A turbo bumper lamp is placed on the Light that draws the
bumper's bulb. The G.I. sockets are the lights of the table's GI collection that draw a bulb. The parts the table does
not model, or models away from where the factory drawings put them, have no entry here: the curator takes them from the
drawing measurements in ``tools/seeds/sega/star-wars-trilogy-1997-callouts.json``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402
from pinmame_game_defs.spatial import extract_spatial_candidates  # noqa: E402

SEED_PATH = ROOT / "tools" / "seeds" / "sega" / "star-wars-trilogy-1997-spatial.json"
BOUNDS = {"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 2162.0}
STACK_DISTANCE = 0.010  # normalized

INSERT = "the insert's bulb light, which draws no bulb: the point is the insert's position, not a measured socket"
BUMPER_BULB = "the bumper's own bulb, drawn with a bulb mesh"
HAN_SOLO = "the VPX Flasher UpdateLamps drives for this LED on the Han Solo figure"
FLASH = "the flash lamp's Light, which draws no bulb: the point is the drawn flash position, not a measured socket"
EOS = "this end-of-stroke contact sits on the flipper assembly, so it is projected onto the flipper the table animates"
THREE_BANK = "the target object the table stands at this position; the script's sw{0}_Hit handler names an object the table does not have, so the target is identified by the switch location drawing"
LANE = "the table's rollover object; its script has no handler for it, so the lane is identified by the switch location drawing"

SWITCHES: dict[int, list[tuple[str, str, str | None]]] = {
	16: [("Trigger", "sw16", None)],
	**{number: [("HitTarget", f"sw{number}", None)] for number in (17, 18, 19, 20, 28, 29, 30, 31, 32)},
	**{number: [("Trigger", f"sw{number}", None)] for number in (22, 23, 24, 43, 44, 47, 57, 58, 60)},
	38: [("HitTarget", "Target2", THREE_BANK.format(38))],
	39: [("HitTarget", "Target3", THREE_BANK.format(39))],
	40: [("HitTarget", "Target1", THREE_BANK.format(40))],
	45: [("Kicker", "sw45", None)],
	49: [("Bumper", "Bumper1", None)],
	50: [("Bumper", "Bumper2", None)],
	51: [("Bumper", "Bumper3", None)],
	52: [("Bumper", "Bumper4", None)],
	61: [("Trigger", "sw61", LANE)],
	81: [("Flipper", "RightFlipper", EOS)],
	83: [("Flipper", "LeftFlipper", EOS)],
}
SOLENOIDS: dict[int, list[tuple[str, str, str | None]]] = {
	4: [("Kicker", "sw45", None)],
	9: [("Bumper", "Bumper1", None)],
	10: [("Bumper", "Bumper2", None)],
	11: [("Bumper", "Bumper3", None)],
	12: [("Wall", "LeftSlingShot", None)],
	13: [("Wall", "RightSlingShot", None)],
	14: [("Bumper", "Bumper4", None)],
	27: [("Light", "F103a", FLASH), ("Light", "F103b", FLASH)],
	28: [("Light", "F104", FLASH)],
	29: [("Light", "F105", FLASH)],
	30: [("Light", f"F106{letter}", FLASH) for letter in "abcd"],
	31: [("Light", "F107", FLASH)],
	32: [("Light", f"F108{letter}", FLASH) for letter in "abcd"],
	46: [("Flipper", "RightFlipper", None)],
	48: [("Flipper", "LeftFlipper", None)],
}
INSERT_LAMPS = tuple([*range(3, 10), 11, 12, 13, *range(17, 49), 61, 62, *range(65, 81)])
LAMPS: dict[int, list[tuple[str, str, str | None]]] = {
	**{number: [("Light", f"l{number}", INSERT)] for number in INSERT_LAMPS},
	**{number: [("Flasher", f"F{number}", HAN_SOLO)] for number in range(49, 57)},
	**{number: [("Light", f"L{number}", BUMPER_BULB)] for number in (57, 58, 59, 60)},
}


def _verify_extraction(extracted: Path) -> None:
	"""Refuse an extraction that is not, file for file, the retained one the curator pins."""
	import curate_star_wars_trilogy as curator

	try:
		manifest = curator.build_extraction_manifest(extracted)
	except RuntimeError as error:
		raise SystemExit(str(error)) from error
	files = manifest["files"]
	identity = (len(files), sum(int(item["size"]) for item in files), hashlib.sha256(canonical_bytes(manifest)).hexdigest())
	if identity != (curator.EXTRACTION_FILE_COUNT, curator.EXTRACTION_TOTAL_BYTES, curator.EXTRACTION_MANIFEST_SHA256):
		raise SystemExit(f"the extraction is not the pinned retained extraction: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")


def _candidates(extracted: Path, vpx: Path) -> dict[tuple[str, str], dict]:
	import curate_star_wars_trilogy as curator

	_verify_extraction(extracted)
	candidates = extract_spatial_candidates(extracted, vpx)
	if candidates["source"]["vpx_sha256"] != curator.TABLE_SHA256:
		raise SystemExit("the retained table is not the pinned Star Wars Trilogy table")
	if candidates["bounds"] != BOUNDS:
		raise SystemExit(f"unexpected table bounds {candidates['bounds']}")
	return {(item["type"], item["name"]): item for item in candidates["objects"]}


def _light(extracted: Path, name: str) -> dict:
	return json.loads((extracted / "gameitems" / f"Light.{name}.json").read_text(encoding="utf-8"))["Light"]


def _entries(extracted: Path, by_key: dict, rows: list[tuple[str, str, str | None]]) -> list[dict]:
	entries = []
	for kind, name, note in rows:
		found = by_key.get((kind, name))
		if found is None:
			raise SystemExit(f"missing table object {kind} {name}")
		if kind == "Light" and _light(extracted, name)["show_bulb_mesh"] is not (note == BUMPER_BULB):
			raise SystemExit(f"Light {name} does not draw its bulb the way the seed says")
		entry = {"object": name, "type": kind, "x": found["x"], "y": found["y"]}
		if note:
			entry["projection" if note == EOS else "note"] = note
		entries.append(entry)
	return entries


def _gi(extracted: Path, by_key: dict) -> list[dict]:
	"""One socket per light of the GI collection that draws its bulb; UpdateGI switches the whole collection."""
	collections = {item["name"]: item["items"] for item in json.loads((extracted / "collections.json").read_text(encoding="utf-8"))}
	sockets: list[dict] = []
	for name in sorted(collections["GI"], key=str.casefold):
		if not _light(extracted, name)["show_bulb_mesh"]:
			continue
		found = by_key[("Light", name)]
		for socket in sockets:
			if math.dist((socket["x"], socket["y"]), (found["x"], found["y"])) < STACK_DISTANCE:
				raise SystemExit(f"G.I. lights {socket['object']} and {name} stack on one socket")
		sockets.append({"object": name, "x": found["x"], "y": found["y"]})
	return sorted(sockets, key=lambda item: (item["y"], item["x"]))


def build(extracted: Path, vpx: Path) -> dict:
	import curate_star_wars_trilogy as curator

	by_key = _candidates(extracted, vpx)
	return {
		"format": "pinmame-star-wars-trilogy-spatial-seed",
		"version": 1,
		"machine_id": curator.MACHINE_ID,
		"table": {"sha256": curator.TABLE_SHA256, "width": BOUNDS["right"], "height": BOUNDS["bottom"], "units": "vpx"},
		"switch": {str(address): _entries(extracted, by_key, rows) for address, rows in SWITCHES.items()},
		"solenoid": {str(address): _entries(extracted, by_key, rows) for address, rows in SOLENOIDS.items()},
		"lamp": {str(address): _entries(extracted, by_key, rows) for address, rows in LAMPS.items()},
		"gi": {"0": _gi(extracted, by_key)},
	}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--extracted", type=Path, required=True)
	parser.add_argument("--vpx", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	content = canonical_bytes(build(args.extracted, args.vpx))
	if args.check:
		if not SEED_PATH.is_file() or SEED_PATH.read_bytes() != content:
			raise SystemExit(f"Star Wars Trilogy spatial seed drift: {SEED_PATH}")
		print("Star Wars Trilogy spatial seed matches the retained extraction.")
		return
	SEED_PATH.parent.mkdir(parents=True, exist_ok=True)
	SEED_PATH.write_bytes(content)
	print(f"Wrote {SEED_PATH}")


if __name__ == "__main__":
	main()
