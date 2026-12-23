#!/usr/bin/env python3
"""Regenerate the retained-table geometry seed for the Stern Sharkey's Shootout (2000) curator.

The curator must reproduce byte for byte without the retained table, so the objects it places are frozen in
``tools/seeds/stern/sharkey-s-shootout-2000-spatial.json``. This tool rebuilds that seed from the retained vpxtool
extraction with the repository's own normalizing helper and refuses to write when the table hash or bounds differ
from the pinned table.

Every placement is one of two kinds. A table placement names the object its coordinate comes from, chosen through the
table's embedded script binding (its hit handler, saucer or drop-target registration, SolCallback target or lamp
call), or, for general illumination, a bulb the table models at a socket the factory wiring drawing shows. A measured
placement has no usable table object, as with the lamps, whose table lights sit on the insert artwork and model no bulb: its coordinate comes from a factory drawing through the callout seed
(``tools/seeds/stern/sharkey-s-shootout-2000-callouts.json``). ``projection`` marks a table placement whose own part
the table does not model and that sits on the object of the mechanism it belongs to.

    python tools/sharkey_s_shootout_spatial_seed.py --extracted <extracted-1.2> --vpx <table.vpx> [--check]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.spatial import extract_spatial_candidates  # noqa: E402

SEED_PATH = ROOT / "tools/seeds/stern/sharkey-s-shootout-2000-spatial.json"
TABLE_SHA256 = "3b75789feab1da142bd0e74160c317218b7956b85f472de6028e253d57309147"
BOUNDS = {"left": 0.0, "top": 0.0, "right": 935.0, "bottom": 2162.0}

TROUGH_OPTO = "the beam crosses the trough's up-kicker position; projected onto the table's trough release kicker"
SPHERE = "the part sits inside the Mystery Ball assembly; projected onto the ball the table draws"
UPPER_COIL = "the bat's pivot, where the coil acts, checked against the drawn pivot; the coil's own box on the coil drawing is 0.07 to 0.09 away"
BUMPER_LAMP = "the bulb stands in the bumper's body under its cap; projected onto the bumper"
SEVEN_BANK = "the coil raises all seven targets and is placed where it acts, on the middle one; its body hangs behind the bank between targets 4 and 5 (assembly drawing, PDF page 86)"
SINGLE_BANK = "the coil acts on the bank's one target and is placed there; its body hangs below the playfield"

# Suffix or empty, VPX type, object, projection or None. A string row is a drawing measurement: (suffix, what was measured).
Row = tuple
SWITCHES: dict[int, list[Row]] = {
	11: [("", "the roller switch body at the end of leader 11")],
	12: [("", "the roller switch body at the end of leader 12")],
	13: [("", "the roller switch body at the end of leader 13")],
	14: [("", "Kicker", "BallRelease", TROUGH_OPTO)],
	15: [("", "Kicker", "BallRelease", TROUGH_OPTO)],
	16: [("", "Trigger", "sw16", None)],
	**{16 + n: [("", "Wall", f"B{n}", None)] for n in range(1, 8)},
	24: [("", "Wall", "W8", None)],
	**{24 + n: [("", "Wall", f"W{n}", None)] for n in range(1, 7)},
	31: [("", "Trigger", "LL", None)],
	32: [("", "Trigger", "Trigger2", None)],
	**{32 + n: [("", f"opto OP{n} of the Mystery Ball's board, carried over from the assembly drawing on PDF page 93")] for n in range(1, 5)},
	38: [("", "Spinner", "LLoop", None)],
	39: [("", "Trigger", "Trigger7", None)],
	40: [("", "Trigger", "Trigger3", None)],
	41: [("", "Trigger", "Trigger4", None)],
	42: [("", "Trigger", "Trigger5", None)],
	43: [("", "the under-trough microswitch")],
	44: [("", "the micro switch at the left of the up-kicker")],
	45: [("", "Trigger", "Trigger1", None)],
	46: [("", "Trigger", "trigLaneA", None)],
	47: [("", "Trigger", "trigLaneB", None)],
	48: [("", "Trigger", "TrigLaneC", None)],
	49: [("", "the blade switch stack under the left bumper")],
	50: [("", "the blade switch stack under the right bumper")],
	51: [("", "the blade switch stack under the bottom bumper")],
	53: [("", "Wall", "CTARGET", None)],
	57: [("", "Trigger", "LeftOutlane", None)],
	58: [("", "Trigger", "LeftInlane", None)],
	59: [("upper", "the left slingshot's blade switch nearer the backbox"), ("lower", "the left slingshot's blade switch nearer the front")],
	60: [("", "Trigger", "RightOutlane", None)],
	61: [("", "Trigger", "RightInlane", None)],
	62: [("upper", "the right slingshot's blade switch nearer the backbox, placed like the left slingshot's because wires hide it in the photograph of the underside"), ("lower", "the right slingshot's blade switch nearer the front")],
	81: [("", "the contact of the end-of-stroke switch on the right flipper assembly, carried over from the assembly drawing on PDF page 81")],
	83: [("", "the contact of the end-of-stroke switch on the left flipper assembly")],
}

SOLENOIDS: dict[int, list[Row]] = {
	1: [("", "Kicker", "BallRelease", None)],
	2: [("", "Trigger", "swPlunger", None)],
	3: [("", "Kicker", "Kicker3", None)],
	4: [("", "Wall", "W8", SINGLE_BANK)],
	5: [("", "Wall", "B4", SEVEN_BANK)],
	6: [("", "Wall", "W8", SINGLE_BANK)],
	7: [("super-vuk", "Light", "l107a", None), ("right-orbit", "Light", "l107b", None)],
	8: [("ramp", "the bayonet socket beside the ramp"), ("bumpers", "the bayonet socket at the right bumper"), ("mystery-ball", "the bayonet socket beside the Mystery Ball")],
	9: [("", "Bumper", "Bumper1", None)],
	10: [("", "Bumper", "Bumper2", None)],
	11: [("", "Bumper", "Bumper3", None)],
	12: [("", "Trigger", "OrbitMag", None)],
	13: [("", "Trigger", "MyMag", None)],
	14: [("", "Flipper", "Flipper1", UPPER_COIL)],
	17: [("", "Wall", "LeftSlingShot", None)],
	18: [("", "Wall", "RightSlingShot", None)],
	19: [("", "Wall", "LoopPost", None)],
	20: [("", "Primitive", "Primitive64", SPHERE)],
	21: [("corner", "Light", "l121", None), ("inner", "Primitive", "Primitive131", None)],
	22: [("", "the bayonet socket of the right orbit flasher")],
	23: [("left", "the left of the two bulbs drawn at the Mystery Ball"), ("right", "the right of the two bulbs drawn at the Mystery Ball")],
	**{24 + n: [("", "Wall", f"B{n}", None)] for n in range(1, 8)},
	32: [("", "the bayonet socket of the 9 Ball flasher")],
	33: [("", "Wall", "LeftPost", None)],
	34: [("", "Wall", "Post", None)],
	35: [("", "Wall", "RightPost", None)],
	46: [("", "Flipper", "RightFlipper", UPPER_COIL)],
	48: [("", "Flipper", "LeftFlipper", UPPER_COIL)],
}

# The table draws these sign bulbs as separate meshes; the lights l55, l56 and l64 beside them only paint the glow.
SIGN_BULBS = {55: "Primitive18", 56: "Primitive17", 64: "Primitive19"}

LAMPS: dict[int, list[Row]] = {
	**{n: [("", f"the bulb at the end of leader {n} on the apron arch")] for n in range(1, 7)},
	**{n: [("", "the centre of the lamp's socket, drawn from below")] for n in range(7, 68) if n not in {24, 61, 62, 63, *SIGN_BULBS}},
	**{60 + n: [("", "Bumper", f"Bumper{n}", BUMPER_LAMP)] for n in range(1, 4)},
	**{n: [("", "Primitive", name, None)] for n, name in SIGN_BULBS.items()},
	24: [("", "Wall", "Post", "the bulb lights the centre post from below; projected onto the post")],
}

# Socket on the factory G.I. wiring drawing -> table bulb object, or None where the table models no separate bulb.
GI: dict[str, str | None] = {
	"g01": "Light18", "g02": "Light17", "g03": None, "g04": "GILight2", "g05": "GILight1", "g06": "Light26", "g07": "Light27", "g08": "Light50", "g09": None, "g10": "Light8",
	"y01": "Light15", "y02": "Light16", "y03": "GILight4", "y04": None, "y05": "GILight3", "y06": "Light23", "y07": "Light35", "y08": "Light36", "y09": "Light37", "y10": "Light38", "y11": "Light13", "y12": None,
	"v01": "Light34", "v02": "Light4", "v03": "Light39", "v04": "Light6", "v05": None, "v06": "newlighttest11", "v07": "newlighttest2", "v08": "newlighttest3", "v09": "newlighttest1", "v10": "Light14", "v11": "Light25", "v12": "Light10",
	"b01": "Light12", "b02": "Light11",
}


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


def _gi(extracted: Path, by_key: dict) -> list[dict]:
	entries = []
	for socket, name in GI.items():
		if name is None:
			entries += _entries(by_key, f"gi.relay.{socket}", "emitter", [("", f"socket {socket.upper()} of the G.I. wiring drawing")])
			continue
		light = json.loads((extracted / "gameitems" / f"Light.{name}.json").read_text(encoding="utf-8"))["Light"]
		if not light.get("show_bulb_mesh"):
			raise SystemExit(f"{name} models no bulb, so it cannot place socket {socket}")
		entries += _entries(by_key, f"gi.relay.{socket}", "emitter", [("", "Light", name, None)])
	return entries


FLASHERS = {7, 8, 21, 22, 23, 32}


def build(extracted: Path, vpx: Path) -> dict:
	candidates = extract_spatial_candidates(extracted, vpx)
	if candidates["source"]["vpx_sha256"] != TABLE_SHA256:
		raise SystemExit("the retained table is not the pinned Sharkey's Shootout table")
	if candidates["bounds"] != BOUNDS:
		raise SystemExit(f"unexpected table bounds {candidates['bounds']}")
	by_key = {(item["type"], item["name"]): item for item in candidates["objects"]}
	return {
		"format": "pinmame-sharkey-s-shootout-spatial-seed",
		"version": 1,
		"machine_id": "stern.sharkey-s-shootout.2000",
		"table": {"sha256": TABLE_SHA256, "width": BOUNDS["right"], "height": BOUNDS["bottom"], "units": "vpx"},
		"switch": {str(n): _entries(by_key, f"switch.{n}", "sensor", rows) for n, rows in sorted(SWITCHES.items())},
		"solenoid": {str(n): _entries(by_key, f"solenoid.{n}", "emitter" if n in FLASHERS else "effect", rows) for n, rows in sorted(SOLENOIDS.items())},
		"lamp": {str(n): _entries(by_key, f"lamp.{n}", "emitter", rows) for n, rows in sorted(LAMPS.items())},
		"gi": {"0": _gi(extracted, by_key)},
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
			raise SystemExit(f"Sharkey's Shootout spatial seed drift: {SEED_PATH}")
		print("Sharkey's Shootout spatial seed matches the retained extraction.")
		return
	SEED_PATH.write_bytes(text.encode("utf-8"))
	print(f"Wrote {SEED_PATH}")


if __name__ == "__main__":
	main()
