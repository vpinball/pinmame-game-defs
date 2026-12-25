#!/usr/bin/env python3
"""Regenerate the retained-table geometry seed for the Stern Monopoly (2001) curator.

The curator must reproduce byte for byte without the retained table, so the objects it places are frozen in
``tools/seeds/stern/monopoly-2001-spatial.json``. This tool rebuilds that seed from the retained vpxtool extraction
with the repository's own normalizing helper and refuses to write when the table hash or bounds differ from the pinned
table.

Every placement is one of two kinds. A table placement names the object its coordinate comes from, chosen through the
table's embedded script binding. A measured placement has no usable table object, as with the lamps, whose table lights
sit on the insert artwork and model no socket: its coordinate comes from a factory drawing through the callout seed
(``tools/seeds/stern/monopoly-2001-callouts.json``). ``projection`` marks a table placement whose own part the table
does not model and that sits on the object of the mechanism it belongs to.

    python tools/monopoly_2001_spatial_seed.py --extracted <derived/monopoly-gate-type> --vpx <derived/monopoly-gate-type.vpx> [--check]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.spatial import extract_spatial_candidates  # noqa: E402

SEED_PATH = ROOT / "tools/seeds/stern/monopoly-2001-spatial.json"
# The patched copy that vpxtool can read; it differs from the retained table in one gate's type value only.
DERIVED_TABLE_SHA256 = "b88b37d6a2ac3f490197bc8867921550599d4ac53cfd34aa8099d69184e1a613"
TABLE_SHA256 = "f3daad3b47aa22edb8b91c06c56ad889b7e6d6e3cb0aa29a658f5c0343265505"
BOUNDS = {"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 2115.0}

TROUGH_OPTO = "the beam crosses the trough's up-kicker position; projected onto the table's trough release kicker"
FLIPPER_COIL = "the bat's pivot, where the coil acts"
BUMPER_LAMP = "the bulb stands in the bumper's body under its cap; projected onto the bumper"
BANK_COIL = "the coil turns the vault door; projected onto the table wall above the vault opening, whose middle is the middle of the closed door"
WATER_WORKS = "the mini flipper's shaft, which the motor turns and whose driven wheel works the home switch; projected onto the table's mini flipper"
LOCK_KICKER = "the coil kicks the balls in the lock lane from its front end; projected onto the table's front lock position"
FLASHING_INSERT = "lamp 50 and flasher 20 light the same insert; projected onto the table's light in it, because the drawings show only the flasher's socket"
STANDUPS = "a square stand-up target in the slot left of the COP insert"

# Suffix or empty, VPX type, object, projection or None. A string row is a drawing measurement: (suffix, what was measured).
Row = tuple
SWITCHES: dict[int, list[Row]] = {
	9: [("", "Kicker", "sw9", None)],
	10: [("", "Gate", "sw10", None)],
	**{10 + n: [("", f"roller switch {n} of the trough, counted from its left end and carried over from the assembly drawing on PDF page 84")] for n in range(1, 4)},
	14: [("", "Kicker", "BallRelease", TROUGH_OPTO)],
	15: [("", "Kicker", "BallRelease", TROUGH_OPTO)],
	16: [("", "Trigger", "sw16", None)],
	**{n: [("", "Trigger", f"sw{n}", None)] for n in (17, 18, 19, 20, 21, 22, 25)},
	26: [("", "Kicker", "sw26", None)],
	27: [("", "Trigger", "sw27", None)],
	28: [("", "Trigger", "sw28", None)],
	29: [("", "Kicker", "kick_29", None)],
	30: [("", "Flipper", "WWFlipper", WATER_WORKS)],
	31: [("", "Gate", "sw31", None)],
	**{n: [("", "Trigger", f"sw{n}", None)] for n in range(33, 37)},
	38: [("", "HitTarget", "sw38", None)],
	39: [("", "Gate", "sw39", None)],
	41: [("", "the blade switch stack of the lower bottom bumper, at the end of its arm")],
	42: [("", "the blade switch stack of the lower right bumper, at the end of its arm")],
	43: [("", "the blade switch stack of the lower left bumper, at the end of its arm")],
	44: [("", "HitTarget", "sw44", None)],
	45: [("", "Spinner", "Spinner1", None)],
	46: [("rear", f"{STANDUPS}, the one nearer the backbox"), ("front", f"{STANDUPS}, the one nearer the front")],
	47: [("", "HitTarget", "sw47", None)],
	48: [("", "Gate", "sw48", None)],
	49: [("", "the blade switch stack of the upper left bumper, at the end of its arm")],
	50: [("", "the blade switch stack of the upper right bumper, at the end of its arm")],
	51: [("", "the blade switch stack of the upper bottom bumper, at the end of its arm")],
	57: [("", "Trigger", "sw57", None)],
	58: [("", "Trigger", "sw58", None)],
	59: [("upper", "the hole for the left slingshot's blade switch nearer the backbox"), ("lower", "the hole for the left slingshot's blade switch nearer the front")],
	60: [("", "Trigger", "sw60", None)],
	61: [("", "Trigger", "sw61", None)],
	62: [("upper", "the hole for the right slingshot's blade switch nearer the backbox"), ("lower", "the hole for the right slingshot's blade switch nearer the front")],
	81: [("", "the contact of the end-of-stroke switch on the right flipper assembly, carried over from the assembly drawing on PDF page 86")],
	83: [("", "the contact of the end-of-stroke switch on the left flipper assembly, carried over from the assembly drawing on PDF page 85")],
}

DOME = "the flash lamp under the clear dome above the ramp"
LENS = "the lens cap at the front end of the ramp"
GLOBE = "the #89 bulb below the insert"
SOLENOIDS: dict[int, list[Row]] = {
	1: [("", "Kicker", "BallRelease", None)],
	2: [("", "Trigger", "sw16", "the coil's arm strikes the ball resting on the shooter lane switch; projected onto that switch")],
	3: [("", "Bumper", "sw43", None)],
	4: [("", "Bumper", "sw42", None)],
	5: [("", "Bumper", "sw41", None)],
	6: [("", "Wall", "Wall57", BANK_COIL)],
	7: [("", "HitTarget", "sw38", None)],
	8: [("", "Kicker", "Lock1", LOCK_KICKER)],
	9: [("", "Bumper", "sw49", None)],
	10: [("", "Bumper", "sw50", None)],
	11: [("", "Bumper", "sw51", None)],
	12: [("", "Kicker", "sw9", None)],
	13: [("", "Wall", "Wall57", BANK_COIL)],
	14: [("", "Flipper", "RightFlipper1", FLIPPER_COIL)],
	17: [("", "Wall", "sw59", None)],
	18: [("", "Wall", "sw62", None)],
	19: [("", DOME)],
	20: [("above", DOME), ("below", GLOBE)],
	21: [("above", DOME), ("below", GLOBE)],
	22: [("above", DOME), ("below", GLOBE)],
	23: [("", LENS)],
	25: [("", "Flipper", "WWFlipper", WATER_WORKS)],
	26: [("", "Kicker", "sw26", None)],
	27: [("", "the relay board under the playfield")],
	28: [("", "Kicker", "sw52", None)],
	29: [("", LENS)],
	30: [("", "Flipper", "DivLeft", None)],
	31: [("", "Flipper", "DivRight", None)],
	32: [("", "Wall", "UpDnPost", None)],
	33: [("", "the UK assembly drawn beside the left outlane's entrance")],
	34: [("", "the UK assembly drawn between the lower flippers")],
	35: [("", "the UK assembly drawn beside the right outlane's entrance")],
	46: [("", "Flipper", "RightFlipper", FLIPPER_COIL)],
	48: [("", "Flipper", "LeftFlipper", FLIPPER_COIL)],
}
FLASHERS = {19, 20, 21, 22, 23, 29}
SWITCHES[52] = [("", "Kicker", "sw52", None)]

SOCKET = "the centre of the lamp's socket, drawn from below"
SIGN = "the bulb of the sign above the playfield"
BUMPER_CAPS = {41: "sw41", 42: "sw43", 46: "sw42", 60: "sw49", 61: "sw50", 62: "sw51"}
LAMPS: dict[int, list[Row]] = {
	**{n: [("", SOCKET)] for n in range(1, 81) if n not in BUMPER_CAPS and n not in {43, 44, 47, 48, 49, 50, 63, 64}},
	**{n: [("", "Bumper", name, BUMPER_LAMP)] for n, name in BUMPER_CAPS.items()},
	**{n: [("", SIGN)] for n in (43, 44, 48, 63, 64)},
	**{n: [("board", SOCKET), ("sign", SIGN)] for n in (47, 49)},
	50: [("", "Light", "l50", FLASHING_INSERT)],
}

# The sockets the factory G.I. wiring drawing letters, by circuit.
GI = [f"{circuit}{number}" for circuit, count in (("g", 5), ("y", 9), ("v", 8)) for number in range(1, count + 1)]


def _entries(by_key: dict, prefix: str, role: str, rows: list[Row]) -> list[dict]:
	entries = []
	for row in rows:
		identifier = ".".join(part for part in (prefix, row[0], role) if part)
		if len(row) == 2:
			entries.append({"id": identifier, "measured": row[1]})
			continue
		_, kind, name, projection = row
		found = by_key.get((kind, name))
		if found is None:
			raise SystemExit(f"missing table object {kind} {name}")
		entry = {"id": identifier, "type": kind, "object": name, "x": found["x"], "y": found["y"]}
		if projection:
			entry["projection"] = projection
		entries.append(entry)
	return entries


def build(extracted: Path, vpx: Path) -> dict:
	candidates = extract_spatial_candidates(extracted, vpx)
	if candidates["source"]["vpx_sha256"] != DERIVED_TABLE_SHA256:
		raise SystemExit("the table is not the pinned readable copy of the retained Monopoly table")
	if candidates["bounds"] != BOUNDS:
		raise SystemExit(f"unexpected table bounds {candidates['bounds']}")
	by_key = {(item["type"], item["name"]): item for item in candidates["objects"]}
	return {
		"format": "pinmame-monopoly-spatial-seed",
		"version": 1,
		"machine_id": "stern.monopoly.2001",
		"table": {"sha256": TABLE_SHA256, "readable_copy_sha256": DERIVED_TABLE_SHA256, "width": BOUNDS["right"], "height": BOUNDS["bottom"], "units": "vpx"},
		"switch": {str(n): _entries(by_key, f"switch.{n}", "sensor", rows) for n, rows in sorted(SWITCHES.items())},
		"solenoid": {str(n): _entries(by_key, f"solenoid.{n}", "emitter" if n in FLASHERS else "effect", rows) for n, rows in sorted(SOLENOIDS.items())},
		"lamp": {str(n): _entries(by_key, f"lamp.{n}", "emitter", rows) for n, rows in sorted(LAMPS.items())},
		"gi": {"0": [entry for socket in GI for entry in _entries(by_key, f"gi.relay.{socket}", "emitter", [("", f"socket {socket.upper()} of the G.I. wiring drawing, counted from the front")])]},
		"display": {"1": [{"id": "display.electric-company.display", "measured": "the middle of the dotted panel on the sign above the speed bump ramp"}]},
	}


def canonical(value: dict) -> str:
	return json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--extracted", type=Path, required=True)
	parser.add_argument("--vpx", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	text = canonical(build(args.extracted, args.vpx))
	if args.check:
		if not SEED_PATH.is_file() or SEED_PATH.read_bytes() != text.encode("utf-8"):
			raise SystemExit(f"Monopoly spatial seed drift: {SEED_PATH}")
		print("Monopoly spatial seed matches the retained extraction.")
		return
	SEED_PATH.write_bytes(text.encode("utf-8"))
	print(f"Wrote {SEED_PATH}")


if __name__ == "__main__":
	main()
