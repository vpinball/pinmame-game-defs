#!/usr/bin/env python3
"""Deterministic curator for Bally Eight Ball (1977).

Regenerates the Eight Ball definition, its knowledge note and its spatial blocker report from the
tables below and the pinned seeds, so the artifacts reproduce byte for byte and drift is detected.
``--check`` refuses drift and never writes; ``--regenerate`` writes. Generation never reads the
external evidence roots; ``tests/test_eight_ball.py`` rechecks the seeds against them when they are
present.

The tables are the curated result of the evidence in the priority the runbook sets out: the retained
ROM's own self tests and gameplay for the public-address translation and runtime semantics, the
manual, schematics and service bulletin for construction, wiring and the printed identification
numbers, the known-working script for runtime bindings, and pinned PinMAME for emulator topology.
Four facts here look like tidy-ups and are not:

- the printed solenoid numbers are self-test numbers, not public addresses (the ROM pairs them);
- the playfield sheet swaps the left and right bumper names on A3J5-11 and A3J5-12: the solenoid
  driver sheet, the back box sheet and the ROM agree on the other order;
- lamps 54 and 59 follow the playfield sheet and the service bulletin, which corrects the pair the
  lamp driver sheet prints exchanged;
- option switches S14, S15 and S29 are unused because the ROM never reads them, not because the
  manual leaves them out.

Switch and coil positions are the objects of the retained table, frozen in
``tools/seeds/bally/eight-ball-1977-spatial.json`` and checked against the manual's Figure V with
``tools/drawing_callouts.py`` and ``eight-ball-1977-callouts.json``. The table's lights are inserts
without bulbs, so the lamps, both contacts of each slingshot and the side return kicker are measured on
photographs of the bare playfield instead: ``tools/photo_register.py`` evaluates
``eight-ball-1977-photo-register.json`` and refuses a position without a second, independent view.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import drawing_callouts  # noqa: E402
import photo_register  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, write_bytes  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

MACHINE_ID = "bally.eight-ball.1977"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / "eight-ball-1977.json"
AUTHOR_READY_DIR = ROOT / "machines" / "author-ready"
AUTHOR_READY_PATH = AUTHOR_READY_DIR / "bally" / "eight-ball-1977.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "eight-ball-1977.md"
REPORT_JSON_PATH = ROOT / "reports" / "spatial" / "bally" / "eight-ball-1977.json"
REPORT_MD_PATH = ROOT / "reports" / "spatial" / "bally" / "eight-ball-1977.md"
SEEDS = ROOT / "tools" / "seeds" / "bally"
EXCERPT_SEED_PATH = SEEDS / "eight-ball-1977-excerpts.json"
KNOWLEDGE_SOURCE_PATH = SEEDS / "eight-ball-1977-knowledge.md"
SPATIAL_SEED_PATH = SEEDS / "eight-ball-1977-spatial.json"
CALLOUT_SEED_PATH = SEEDS / "eight-ball-1977-callouts.json"
INSERT_SEED_PATH = SEEDS / "eight-ball-1977-insert-checks.json"
PHOTO_SEED_PATH = SEEDS / "eight-ball-1977-photo-register.json"
OPTION_SEED_PATH = SEEDS / "eight-ball-1977-option-switch-reads.json"
RUNTIME_SUMMARY = "evidence/runtime/by35/eight-ball-1977-harness.json"
EXCERPT_DIR = "evidence/excerpts/bally.eight-ball.1977"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PINMAME_COMMITTED_AT = "2026-10-25T20:16:49Z"
PROFILE_REVISION = "ba1b089c91925f497a7adf93f5a31632bd2116a1"
PROFILE_COMMITTED_AT = "2026-11-20T10:23:26Z"
SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
SCRIPT_COMMITTED_AT = "2026-07-07T06:37:05Z"
SCRIPT_SHA = "b4b686052321410095761485001087920b7f870a9396e86125990069ccb8367c"
MANUAL_SHA = "b5e17b0f46fc502f5d84036aaf243bd892ba4b1e060a0b1f672faab955a13bb0"
SCHEMATICS_SHA = "64fa698718e25969f78f0b521f1729a3f549ce0fa08c17427a94a0d285a0bc18"
BULLETIN_SHA = "05e35e37fe24542d681fcf97b7309c588e06b46af5bd1abcc305730641e416ea"
IPDB_PAGE_SHA = "425bf6c809acc19ba2d6e28888c79674e4adfc05fb4d2e6fc4eef37de7fdaebe"
BALLY_VBS_SHA = "d3ff448412b07a97722f7c34ad36e4364955d09595c381133eb24eabfaf7c18c"
CORE_VBS_SHA = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"

S_CATALOG = "pinmame.catalog.46e1a01a0f73"
S_CORE = "pinmame.core.46e1a01a0f73"
S_PROFILE = "controller-profile.pinmame-by17"
S_IPDB = "ipdb.760"
S_MANUAL = "manual.bally.eight-ball.1977"
S_SCHEMATICS = "schematics.bally.eight-ball.1977"
S_BULLETIN = "bulletin.bally.eight-ball.1977-10-01"
S_LIBRARY = "vpinmame-library.bally-vbs"
S_SCRIPT = "vpx-script.eight-ball.jpsalas-v600"
S_TABLE = "vpx-table.eight-ball.32assassin"
S_CALLOUTS = "drawing-callouts.eight-ball.2026-12-23"
S_RUNTIME = "runtime.eight-ball.harness"
S_WIRED = "photo.eight-ball.wired-underside-pinside-0"
S_APRON = "photo.eight-ball.apron-pinside-50"
S_WIRED_IPDB = "photo.eight-ball.wired-underside-ipdb-c32"
S_BUMPER = "photo.eight-ball.bumper-parts-pinside-7963"
S_OPTIONS = "rom-static.eight-ball.option-switch-reads"
S_FREE_PLAY_NOTE = "note.eight-ball.eightblb-archive"
# When the documents were fetched, the table copied from the local library, and each retained manifest written.
DOCUMENTS_ACQUIRED_AT = "2026-12-23T14:15:36Z"
TABLE_ACQUIRED_AT = "2026-12-23T14:13:37Z"
RUNTIME_MANIFEST_AT = "2026-12-23T15:02:48Z"
CALLOUTS_ACQUIRED_AT = "2026-12-23T15:47:07Z"
OPTIONS_ACQUIRED_AT = "2026-12-23T15:45:00Z"

SEED = json.loads(SPATIAL_SEED_PATH.read_text(encoding="utf-8"))
OPTION_READS = json.loads(OPTION_SEED_PATH.read_text(encoding="utf-8"))
OBJECTS = SEED["objects"]
BOUNDS = SEED["bounds"]
PHOTO_SEED = json.loads(PHOTO_SEED_PATH.read_text(encoding="utf-8"))
# What the photographs are fitted to: the table's objects and the four corners of its playfield, which is the board's own outline.
REGISTER_POINTS = {name: (item["x"], item["y"]) for name, item in OBJECTS.items()} | {name: tuple(point) for name, point in PHOTO_SEED["frame_points"].items()}
REGISTER = photo_register.evaluate(PHOTO_SEED, REGISTER_POINTS)
PHOTO_SOURCES = {
	"pinside-underside-20": "photo.eight-ball.bare-underside-pinside-20",
	"pinside-top-23": "photo.eight-ball.bare-top-pinside-23",
	"pinside-fitted-7949": "photo.eight-ball.fitted-rear-pinside-7949",
	"pinside-fitted-7948": "photo.eight-ball.fitted-middle-pinside-7948",
	"pinside-fitted-7947": "photo.eight-ball.fitted-front-pinside-7947",
	"ipdb-lit-9": "photo.eight-ball.illuminated-ipdb-9",
}
BARE_PAGES = ("pinside-underside-20", "pinside-top-23")


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def prov(status: str, *refs: str) -> dict:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def aliases(*pairs: tuple[str, object]) -> list[dict]:
	return [{"namespace": namespace, "value": str(value)} for namespace, value in pairs]


def not_applicable(reason: str, *refs: str) -> dict:
	return {"status": "not_applicable", "reason": reason, "provenance": prov("validated", *refs)}


LEAF_NOTE = "The manual says that in general all leaf springs \"are adjusted for a 1/16\" gap in the open position\", and the sheet draws the switch open, so the contact rests open."
READ_NOTE = "The CPU reads the matrix uninverted: the ROM's switch test shows this number only while the host closes the address."
CAPACITOR_NOTE = "The playfield sheet draws a .05 MFD capacitor across this switch; of the fitted ones only 3, 25, 27, 28, 38, 39 and 40 have one."


def at(name: str) -> tuple[float, float]:
	item = OBJECTS[name]
	return item["x"], item["y"]


def placement(placement_id: str, role: str, point: tuple[float, float], status: str, *refs: str) -> dict:
	return {"id": placement_id, "role": role, "space": "playfield", "x": point[0], "y": point[1], "provenance": prov(status, *refs)}


def measured(placement_id: str, role: str, key: str, *refs: str) -> dict:
	"""A placement measured on the photographs: validated, because ``evaluate`` raises unless every independent check of it agrees."""
	item, seeded = REGISTER["positions"][key], PHOTO_SEED["positions"][key]
	pages = [seeded["page"], *(check["page"] for check in seeded["checks"] if "page" in check), *(sight["page"] for sight in seeded.get("seen_on", []))]
	table = (S_TABLE,) if any("object" in check for check in seeded["checks"]) else ()
	return placement(placement_id, role, (item["x"], item["y"]), "validated", *(PHOTO_SOURCES[page] for page in pages), *table, *refs)


def located(*placements: dict) -> dict:
	return {"status": "observed", "placements": list(placements)}


def table_object(name: str) -> str:
	item = OBJECTS[name]
	how = {"drag_point_centroid": "the mean of its drag points", "center": "its stored centre", "position": "its stored position", "stroke_end": "the end of its plunger stroke"}[item["method"]]
	return f"{item['type']} {name} ({how})"


# The table objects each playfield switch is placed on: the objects whose events the table's script hands the switch to.
SWITCH_OBJECTS = {
	1: ("sw1b", "sw1a", "sw1c"), 2: ("sw2",), 3: ("sw3",), 8: ("Drain",), 17: ("sw17",), 25: ("sw25",), 26: ("sw26",), 27: ("sw27",), 28: ("sw28",), 29: ("sw29",), 30: ("sw30",),
	31: ("sw31",), 32: ("sw32",), 33: ("sw33",), 34: ("sw34",), 38: ("Bumper3",), 39: ("Bumper2",), 40: ("Bumper1",),
}
SWITCH_SUFFIX = {1: ("upper-left", "upper-right", "right-of-bumpers")}
COIL_OBJECTS = {7: "Drain", 9: "Bumper1", 10: "Bumper2", 11: "Bumper3", 12: "LeftSlingShot", 14: "RightSlingShot"}
BUMPER_BINDING = "Neither script has a callback for this coil; the table's Bumper object kicks the ball itself, and its hit event pulses the switch and plays a sound."
SLINGSHOT_BINDING = "Neither script has a callback for this coil; the table's slingshot wall kicks the ball itself, and its Slingshot event pulses the switch, plays a sound and animates the arm."
# How the scripts drive each placed coil: the placement is the part the coil drives, not a script binding.
COIL_BINDING = {
	7: "Both scripts hand the coil to a ball stack's SolOut, which serves the ball from the BallRelease kicker in the shooter lane, the kick's result; the coil sits at the outhole, the Drain kicker that is also switch 8.",
	9: BUMPER_BINDING, 10: BUMPER_BINDING, 11: BUMPER_BINDING, 12: SLINGSHOT_BINDING, 14: SLINGSHOT_BINDING,
}

# ----------------------------------------------------------------------------------------------
# Switches
# ----------------------------------------------------------------------------------------------

# number -> (label, switch_type, pulse, roles, location, printed description, bindings in the known-working script and the retained table)
SWITCHES = {
	1: ("Ten-point rebounds", "leaf", True, [], "Behind three long rubbers: upper left, upper right above the top right lane, and right of the bumpers", "10 POINT REBOUNDS (3)", "sw1, sw1a and sw1b in the script; sw1a, sw1b and sw1c in the table"),
	2: ("Top left target", "leaf", True, [], "Round stand-up target at the upper left", "TOP LEFT TARGET", "sw2"),
	3: ("Bank shot rollover button", "leaf", True, [], "Rollover button at the head of the bank shot lane, upper right", "BANK SHOT ROLLOVER BUTTON", "sw3"),
	6: ("Credit button", "button", False, ["cabinet.credit-button"], "Coin door", "CREDIT BUTTON", None),
	7: ("Tilt (panel, plumb bob and ball tilts)", "tilt", False, ["cabinet.tilt"], "Panel tilt under the playfield; plumb bob and ball tilt in the cabinet", "TILT", None),
	8: ("Outhole", "leaf", False, ["internal.trough"], "Outhole below the flippers", "OUTHOLE", "the bsTrough ball stack"),
	9: ("Coin III (right)", "other", True, ["cabinet.coin-door"], "Coin door, right chute (chute #3)", "COIN III (RIGHT)", None),
	10: ("Coin I (left)", "other", True, ["cabinet.coin-door"], "Coin door, left chute (chute #1, hinge side)", "COIN I (LEFT)", None),
	11: ("Coin II (middle)", "other", True, ["cabinet.coin-door"], "Coin door, middle chute (chute #2)", "COIN II (MIDDLE) (IF USED)", None),
	16: ("Slam", "tilt", False, ["cabinet.slam-tilt"], "Coin door", "SLAM", None),
	17: ("Spinner", "leaf", True, [], "Spinning target at the left, above the left target", "SPINNER", "Spinner1 in the script and sw17 in the table"),
	25: ("8-ball target", "leaf", True, [], "Stand-up target at the upper right, above the large 8-ball insert", "8-BALL TARGET", "sw25"),
	26: ("7/15 right return lane", "leaf", True, [], "Inner of the two right lanes, the flipper return lane", "7/15 RIGHT RETURN LANE", "sw26"),
	27: ("6/14 target (right)", "leaf", True, [], "Stand-up target on the right wall", "6/14 TARGET (RIGHT)", "sw27"),
	28: ("5/13 target (left)", "leaf", True, [], "Stand-up target on the left wall", "5/13 TARGET (LEFT)", "sw28"),
	29: ("4/12 top lane", "leaf", True, [], "Top rollover lanes, rightmost of four", "4/12 TOP LANE", "sw29"),
	30: ("3/11 top lane", "leaf", True, [], "Top rollover lanes, third from the left", "3/11 TOP LANE", "sw30"),
	31: ("2/10 top lane", "leaf", True, [], "Top rollover lanes, second from the left", "2/10 TOP LANE", "sw31"),
	32: ("1/9 top lane", "leaf", True, [], "Top rollover lanes, leftmost of four", "1/9 TOP LANE", "sw32"),
	33: ("Right outlane", "leaf", True, [], "Outer of the two right lanes", "RIGHT OUTLANE", "sw33"),
	34: ("Left lane (break shot lane)", "leaf", True, [], "The single left lane down the left wall, above the side return kicker", "BANK SHOT OUTLANE", "sw34"),
	36: ("Right slingshot", "leaf", True, [], "Right slingshot", "RIGHT SLINGSHOT", "RightSlingShot"),
	37: ("Left slingshot", "leaf", True, [], "Left slingshot", "LEFT SLINGSHOT", "LeftSlingShot"),
	38: ("Bottom thumper bumper", "leaf", True, [], "Lower of the three thumper bumpers, its skirt switch", "BOTTOM THUMPER-BUMPER", "Bumper1 in the script and Bumper3 in the table"),
	39: ("Right thumper bumper", "leaf", True, [], "Upper right thumper bumper, its skirt switch", "RIGHT THUMPER-BUMPER", "Bumper2"),
	40: ("Left thumper bumper", "leaf", True, [], "Upper left thumper bumper, its skirt switch", "LEFT THUMPER-BUMPER", "Bumper3 in the script and Bumper1 in the table"),
}
QUANTITY = {1: 3, 7: 3, 36: 2, 37: 2}
CABINET = {6, 9, 10, 11, 16}
CAPACITOR = {3, 25, 27, 28, 38, 39, 40}
# The slingshots' two contacts each, which neither the drawing nor the table separates: measured on the photographs.
SLINGSHOTS = {36, 37}
PLAYFIELD_STROBE_WIRES = ("51", None, "52", "53", "31")
PLAYFIELD_RETURN_WIRES = ("54", "56", "57", "58", "60", "63", "65", "70")
CABINET_STROBE_WIRES = ("13", "14")
CABINET_RETURN_WIRES = ("15", "65", "20", "21", "23", "25", "27", "30")
PLAYFIELD_SHEET_NAMES = {
	1: "SCORE 10 (3) REBOUND", 2: "SCORE 500 ROUND TARGET", 3: "ALLEY ROLL-OVER", 7: "TILT", 8: "OUTHOLE", 17: "SPINNER", 25: "TARGET 8-BALL", 26: "TARGET 7/15", 27: "TARGET 6/14",
	28: "TARGET 5/13", 29: "TARGET 4/12", 30: "TARGET 3/11", 31: "TARGET 2/10", 32: "TARGET 1/9", 33: "RIGHT OUT-LANE", 34: "LEFT KICKER RETURN", 36: "RIGHT SLINGSHOT", 37: "LEFT SLINGSHOT",
	38: "BOTTOM BUMPER", 39: "RIGHT BUMPER", 40: "LEFT BUMPER",
}
CABINET_SHEET_NAMES = {6: "CREDIT RESET", 9: "COIN NO.3", 10: "COIN NO.1", 11: "COIN NO.2", 16: "SLAM"}

# Ball switch -> (name, solid ball, its unlit-ball lamp, its racked lamp, striped ball, its unlit-ball lamp, its racked lamp).
BALL_SWITCHES = {
	32: ("1/9 top lane", 1, 1, 7, 9, 3, 9), 31: ("2/10 top lane", 2, 17, 23, 10, 19, 25), 30: ("3/11 top lane", 3, 33, 39, 11, 35, 41), 29: ("4/12 top lane", 4, 49, 55, 12, 51, 57),
	28: ("5/13 target", 5, 2, 8, 13, 4, 10), 27: ("6/14 target", 6, 18, 24, 14, 20, 26), 26: ("7/15 return lane", 7, 34, 40, 15, 36, 42),
}


def ball_note(number: int) -> str:
	_, solid, solid_light, solid_rack, stripe, stripe_light, stripe_rack = BALL_SWITCHES[number]
	return (
		f"Players 1 and 3 collect the solid {solid} ball here and players 2 and 4 the striped {stripe} ball. In play a lit closure scored 500, put the ball's light out and lit the ball in the rack: {solid_light} to {solid_rack} for player 1 and {stripe_light} to {stripe_rack} for player 2."
	)


LANE_ARROW = "The lit {side} arrow ({lamp}) marks this lane: with it lit the closure also scored the lit bank shot value and stepped the bank shot, as the rollover button 3 does."
SWITCH_NOTES = {
	1: "Scores 10. Each closure also swaps the two centre-lane arrows (52 and 58) while one is lit.",
	2: "Scores 500 and changed no lamp in play.",
	3: (
		"Scores the lit bank shot value and steps the ladder one place: 300, 600 with 2X, 900 with 3X, 1,200 with 5X, 1,500 with an extra ball or 15,000 (option S31), then 5,000 on every further closure of the same ball. "
		"The manual says 500 points are awarded as well; in play the button scored the lit value only, and just the arrow lanes added their own 500."
	),
	6: "Pressing it with credits and the ball in the outhole starts a game: the ROM raises the flipper-enable relay (19), kicks the ball with 7 and lights the ball in play. A further press before the first ball ends adds a player.",
	7: (
		"The manual lists three normally open tilt switches on this address: the panel tilt on the bottom of the playfield panel, the plumb bob on the left side of the cabinet near the front door, and the ball tilt above it. "
		"The playfield sheet draws TILT in the ST0/I6 cell of the playfield connector, which the wiring below records; the cabinet sheet draws TILT PLUMB BOB and TILT ROLL CAGE in parallel, with capacitor C1 across both, through CR10 on the cabinet connector's ST0 (A4J3-2, wire 13) and I6 (A4J3-15, wire 27). "
		"Closing it in play dropped the flipper-enable relay (19), lit TILT (61) and stopped all scoring until the ball drained; the drain scored no bonus. Held closed through the drain, it kept the ROM from kicking the next ball until it opened. "
		"The script hands 7 to vpmNudge. None of the three sits on the playing surface or meets the ball, so the address carries a cabinet-or-service spatial record and no playfield position."
	),
	8: "The ball drains into the outhole and closes this switch; the ROM counts the bonus and then kicks the ball with 7. The outhole wire is Figure II's AS-2806-21.",
	9: "Figure V's legend puts 09 on the door. The VPinMAME Bally library calls public 9 swCoin3.",
	10: "Figure V's legend puts 10 on the door. The VPinMAME Bally library calls public 10 swCoin2 and public 11 swCoin1; the game's own manual calls 10 Coin I (left), and its option tables call that chute #1 (hinge side).",
	11: "Printed \"(IF USED)\": the middle chute is optional, though the cabinet sheet draws COIN NO.2. The VPinMAME Bally library calls public 11 swCoin1.",
	16: (
		"The manual says there is one factory slam switch, on the front door, and that the operator can add more; the cabinet sheet draws one SLAM on the door side through CR12 and a second on the cabinet side through CR11, both on this cell. "
		"For the return A4J3-16 the sheet prints wire 30 on the door side, as the back box sheet does, and wire 21 on the cabinet side. "
		"Closing it in play ended the game and restarted the power-up."
	),
	17: "Scores 10 per closure, or 1,000 while the 8-ball target has the spinner lit (43). Each closure also swaps the lit centre-lane arrow (52 and 58).",
	25: (
		"Scores 500 and lights the spinner and the left lane (43) at any time. With its own insert lit (50), after balls 1 to 7 or 9 to 15 are racked, it also racks the 8 ball (56), lights the right outlane's special (38) and sets up the super bonus for that player's next ball."
	),
	26: ball_note(26) + " It is the seventh ball: in play it completed the seven and lit the 8-ball target (50).",
	27: ball_note(27),
	28: ball_note(28),
	29: ball_note(29) + " It was the last of the four top lanes in play, and lit the right centre-lane arrow (58).",
	30: ball_note(30) + " " + LANE_ARROW.format(side="right", lamp=58),
	31: ball_note(31) + " " + LANE_ARROW.format(side="left", lamp=52),
	32: ball_note(32),
	33: "Scores 1,000. With OUTLANE SPECIAL lit (38) it scored 16,000 in play, the 1,000 plus the 15,000 of option S30 off, and put 38 out.",
	34: (
		"The manual's switch table calls it BANK SHOT OUTLANE, but its rules name the lane it sits in the Break Shot Lane; the Bank Shot Lane is at the upper right. The ball rolls over it on the way down to the side return kicker. "
		"In play a closure with the lane lit (43) scored 5,000, fired the kicker (8) and put 43 out; unlit it scored 1,000 and fired nothing, so the ball runs on to the outhole."
	),
	36: "Scores 10; the ROM fires the right slingshot coil (14) for the closure.",
	37: "Scores 10; the ROM fires the left slingshot coil (12) for the closure.",
	38: "Scores 100; the ROM fires the bottom thumper bumper coil (11) for the closure.",
	39: "Scores 100; the ROM fires the right thumper bumper coil (10) for the closure.",
	40: "Scores 100; the ROM fires the left thumper bumper coil (9) for the closure.",
}
SWITCH_NOTES_AFTER_LEAF = {30: "The playfield sheet also prints RIGHT SPINNER under this cell's name; the game has one spinner, on 17, and nothing else in the manual names a second."}


def matrix_wiring(number: int) -> dict:
	column, row = (number - 1) // 8, (number - 1) % 8
	if number in CABINET:
		return {
			"board": "MPU module A4", "control_connection": f"A4J3-{2 + column}", "control_wire": CABINET_STROBE_WIRES[column],
			"return_connection": f"A4J3-{9 + row}", "return_wire": CABINET_RETURN_WIRES[row],
		}
	wiring = {"board": "MPU module A4", "control_connection": f"A4J2-{1 + column}", "return_connection": f"A4J2-{8 + row}", "return_wire": PLAYFIELD_RETURN_WIRES[row]}
	if PLAYFIELD_STROBE_WIRES[column]:
		wiring["control_wire"] = PLAYFIELD_STROBE_WIRES[column]
	return dict(sorted(wiring.items()))


def switch_sources(number: int) -> list[str]:
	refs = [S_MANUAL, S_SCHEMATICS, S_RUNTIME]
	if SWITCHES[number][6] or number == 7:
		refs.append(S_SCRIPT)
	if number in SWITCH_OBJECTS:
		refs.append(S_TABLE)
	if number in (6, 7, 9, 10, 11, 16):
		refs.append(S_LIBRARY)
	return refs


def matrix_switch(number: int) -> dict:
	label, switch_type, pulse, roles, location, printed, binding = SWITCHES[number]
	physical: dict = {"switch_type": switch_type, "location": location}
	notes = [f'Printed switch description "{printed}", self-test display number {number:02d}; the ROM\'s switch test shows {number:02d} when public {number} closes.']
	if number in PLAYFIELD_SHEET_NAMES:
		notes.append(f'The playfield sheet names the cell "{PLAYFIELD_SHEET_NAMES[number]}".')
	if number in CABINET_SHEET_NAMES:
		notes.append(f'The cabinet sheet names it "{CABINET_SHEET_NAMES[number]}".')
	notes.append(SWITCH_NOTES[number])
	if number in SWITCH_NOTES_AFTER_LEAF:
		notes.append(SWITCH_NOTES_AFTER_LEAF[number])
	if number in CAPACITOR:
		notes.append(CAPACITOR_NOTE)
	if number in QUANTITY:
		notes.append(f"{QUANTITY[number]} physical contacts are wired in parallel on this one address, so the controller cannot tell which closed.")
		physical["quantity"] = QUANTITY[number]
	if switch_type == "leaf":
		notes.append(LEAF_NOTE)
	if binding:
		notes.append(f"The known-working script and the retained table both bind it, as {binding}.")
	if number in SLINGSHOTS:
		notes.append(
			"The photograph of a wired underside shows the two leaf-switch stacks, one over the rear and one over the front of the two round holes nearer the ball rack; the other hole of each pair holds a general illumination socket. "
			"Each contact is placed at its own hole, measured on photographs of the bare playfield; Figure V prints one number inside the slingshot and the table models one wall."
		)
	elif number in SWITCH_OBJECTS:
		objects = SWITCH_OBJECTS[number]
		where = ", ".join(table_object(name) for name in objects)
		notes.append(f"Placed at the retained table's {where}" + (", one placement per contact." if len(objects) > 1 else "."))
	notes.append(READ_NOTE)
	physical["notes"] = " ".join(notes)
	item = {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number), ("manual.address", f"{number:02d}")),
		"normally_closed": False,
		"pulse": pulse,
		"availability": "optional" if number == 11 else "used",
		"physical": physical,
		"wiring": matrix_wiring(number),
		"provenance": prov("validated", *switch_sources(number)),
	}
	if number in CABINET or number == 7:
		item["spatial"] = not_applicable("cabinet_or_service", S_MANUAL, S_SCHEMATICS)
	elif number in SLINGSHOTS:
		item["spatial"] = located(*(measured(f"switch.{slug(label)}.{end}-contact", "sensor", f"switch.{number}.{end}", S_WIRED if number == 37 else S_WIRED_IPDB) for end in ("rear", "front")))
	else:
		base = f"switch.{slug(label)}"
		suffixes = SWITCH_SUFFIX.get(number, ("sensor",))
		item["spatial"] = located(*(
			placement(f"{base}.{suffix}", "sensor", at(name), "observed", S_TABLE, S_MANUAL) for suffix, name in zip(suffixes, SWITCH_OBJECTS[number], strict=True)
		))
	if roles:
		item["roles"] = roles
	return item


def unused_switch(number: int) -> dict:
	if number <= 40:
		note = (
			f"The manual's switch table has no row for {number:02d}, Figure V has no {number:02d}, no sheet names a switch on the cell, and neither the known-working script nor the retained table binds anything to it. "
			f"The ROM's switch test still shows {number:02d} when the host closes it, which proves only that the matrix position is readable, not that a switch is fitted."
		)
		if number in (4, 5):
			note += " The playfield sheet draws a switch and a diode in the cell, like every other cell of its template, and prints no name."
		elif 9 <= number <= 16:
			note += " Column 2 (9-16) holds only door and cabinet switches; the playfield sheet prints its ST1 strobe, A4J2-2 (wire 93), N/U and the cell N/U."
		elif number == 35:
			note += " The playfield sheet prints the cell N/U and draws it without the diode the other cells have."
		else:
			note += " The playfield sheet prints the cell N/U."
		refs = (S_MANUAL, S_SCHEMATICS, S_SCRIPT, S_TABLE, S_RUNTIME)
	else:
		note = (
			"Eight Ball wires five switch columns: the manual's switch table stops at 40, and the MPU's playfield and cabinet strobe connectors carry ST0-ST4 and ST0-ST1 only. "
			"The ROM's switch test showed nothing when the host closed 41-48; PinMAME's sixth column has nothing behind it on this game."
		)
		refs = (S_MANUAL, S_SCHEMATICS, S_CORE, S_RUNTIME)
	return {
		"id": f"switch.unused-{number}",
		"label": f"Unused switch matrix position {number}",
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"availability": "unused",
		"physical": {"notes": note},
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("unused", *refs),
	}


def service_switch(number: int, label: str, location: str, notes: str, role: str) -> dict:
	refs = [S_LIBRARY, S_CORE, S_MANUAL]
	if number == -7:
		refs.extend([S_SCHEMATICS, S_RUNTIME])
	return {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"normally_closed": False,
		"pulse": False,
		"availability": "used",
		"physical": {"switch_type": "button", "location": location, "notes": notes},
		"roles": [role],
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("cabinet_or_service", S_LIBRARY, S_CORE),
	}


def sound_diagnostic_input() -> dict:
	"""Public -5 reaches the sound board's diagnostic callback, and this game has no sound board."""
	notes = (
		"The retained VPinMAME Bally library names it swSoundDiag. Pinned by35.c passes this input to sndbrd_0_diag on every switch update, and sndbrd_diag calls a board's diag handler only when a board is set; "
		"all four drivers declare no sound board (0), so nothing reads the input. The game plays its sounds on four chimes and has no sound module."
	)
	return {
		"id": "switch.sound-diagnostic-button",
		"label": "Sound diagnostic button",
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": -5},
		"aliases": aliases(("pinmame.switch", -5)),
		"availability": "unused",
		"physical": {"notes": notes},
		"provenance": prov("validated", S_CORE, S_LIBRARY, S_MANUAL),
		"spatial": not_applicable("unused", S_CORE),
	}


FLIPPER_COLUMN_BITS = {81: 0x01, 82: 0x02, 83: 0x04, 84: 0x08, 85: 0x10, 86: 0x20, 87: 0x40, 88: 0x80}
# public -> (label, core.h bit name) for the flipper-column positions this machine does not use.
UNUSED_FLIPPER_COLUMN = {
	81: ("Lower-right flipper end-of-stroke position", "CORE_SWLRFLIPEOSBIT"),
	83: ("Lower-left flipper end-of-stroke position", "CORE_SWLLFLIPEOSBIT"),
	85: ("Upper-right flipper end-of-stroke position", "CORE_SWURFLIPEOSBIT"),
	86: ("Upper-right flipper button position", "CORE_SWURFLIPBUTBIT"),
	87: ("Upper-left flipper end-of-stroke position", "CORE_SWULFLIPEOSBIT"),
	88: ("Upper-left flipper button position", "CORE_SWULFLIPBUTBIT"),
}
FLIPPER_COLUMN_NOTE = (
	"PinMAME keeps a generic flipper column at internal column 11 (CORE_FLIPPERSWCOL), which core_swSeq2m publishes at 81-88 (public = matrix index - 7), "
	"so public {number} is bit 0x{bit:02X}, {macro}."
)


def flipper_button(number: int, label: str, side: str) -> dict:
	outputs = (45, 46) if side == "right" else (47, 48)
	pin = "A3J2-1, wire 10" if side == "right" else "A3J2-2, wire 20"
	macro = "CORE_SWLRFLIPBUTBIT" if side == "right" else "CORE_SWLLFLIPBUTBIT"
	return {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"normally_closed": False,
		"pulse": False,
		"availability": "used",
		"physical": {
			"switch_type": "button",
			"location": "Cabinet side",
			"notes": (
				f"Public {number} is the {side} cabinet flipper button. The buttons are not in the switch matrix: the cabinet sheet draws {side.upper()} FLIPPER SWITCH, open, between the solenoid driver ({pin}) and the return A2J2-9 (wire 70), "
				"and the solenoid driver sheet takes each to its flipper coil only through a contact of the K1 flipper-enable relay. "
				+ FLIPPER_COLUMN_NOTE.format(number=number, bit=FLIPPER_COLUMN_BITS[number], macro=macro)
				+ f" The driver declares FLIP_SW(FLIP_L) without FLIP_SOL or FLIP_SWNO, so core_updateSw raises the {side} flipper outputs {outputs[0]} and {outputs[1]} from this bit while the button is held and the relay (19) is up, "
				"and never copies it into the game matrix: the ROM never reads it. "
				+ ("In play, holding 82 raised 45 and 46, and a tilt dropped them while it was held." if side == "right" else "In play, holding 84 raised 47 and 48, and after a tilt holding it raised nothing.")
			),
		},
		"roles": [f"flipper.lower.{side}.button"],
		"provenance": prov("validated", S_CORE, S_PROFILE, S_LIBRARY, S_SCHEMATICS, S_RUNTIME),
		"spatial": not_applicable("cabinet_or_service", S_CORE, S_SCHEMATICS),
	}


def unused_flipper_column(number: int) -> dict:
	label, macro = UNUSED_FLIPPER_COLUMN[number]
	notes = [
		FLIPPER_COLUMN_NOTE.format(number=number, bit=FLIPPER_COLUMN_BITS[number], macro=macro),
		"The driver declares FLIP_SW(FLIP_L) with no FLIP_SWNO, FLIP_SOL or FLIP_EOS, so core_updateSw's flipper mask holds only the two lower button bits (82 and 84): "
		"it never sets this bit, copies nothing from the column into the game matrix, and drives the synthetic flipper outputs 45-48 from the lower button bits only; "
		"whatever a host writes here is kept but never read.",
	]
	if macro.endswith("EOSBIT"):
		notes.append("The flippers' end-of-stroke contacts are in their coil circuits, not MPU inputs: the playfield sheet draws a contact across the lower winding of each flipper.")
	else:
		notes.append("The game has two flippers and no upper flipper button.")
	if number in (81, 83):
		notes.append("The VPinMAME Bally library names it as an upper flipper switch and may write it for a staged flipper key; in play, holding it changed no output.")
	refs = [S_CORE, S_PROFILE, S_SCHEMATICS]
	if number in (81, 83):
		refs.extend([S_LIBRARY, S_RUNTIME])
	return {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"availability": "unused",
		"physical": {"notes": " ".join(notes)},
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("unused", S_CORE, S_PROFILE),
	}


DIP_FUNCTIONS = {
	**{n: "credits per coin, coin chute #1 (hinge side), one bit of S1-S5" for n in range(1, 6)},
	6: "high game to date award, with S7: both off none, S6 one credit, S7 two, both three",
	7: "high game to date award, with S6: both off none, S6 one credit, S7 two, both three",
	8: "melody option (the manual's tunes on or off; the power-up and game-over tunes play either way)",
	**{n: "credits per coin, coin chute #3, one bit of S9-S13" for n in range(9, 14)},
	16: "balls per game (ON 5, OFF 3)",
	**{n: "maximum credits, one bit of S17-S19 (5 to 40)" for n in range(17, 20)},
	20: "credit display (ON shown)",
	21: "match feature (ON enabled)",
	22: "outlane special (ON stays lit for the player's remaining turns, OFF lit for one ball)",
	23: "bank shot start (ON at 600 and 2X, OFF at 300)",
	24: "top lanes spotted (ON pairs 1/9 with 4/12 and 2/10 with 3/11, OFF each lane alone)",
	**{n: "credits per coin, coin chute #2, one bit of S25-S28 (all off follows chute #1)" for n in range(25, 29)},
	30: "outlane special award (ON replay, OFF 15,000 points)",
	31: "bank shot award (ON extra ball, OFF 15,000 points)",
	32: "score level award (ON replay, OFF extra ball)",
}
UNREAD_OPTIONS = tuple(OPTION_READS["roms"]["eightbll"]["never_tested"])


def option_reads(number: int) -> list[str]:
	return [item["address"] for item in OPTION_READS["roms"]["eightbll"]["reads"] if number in item["switches"]]


def dip_switch(number: int) -> dict:
	item = {
		"id": f"dip.option-switch-{number}",
		"label": f"MPU option switch S{number}",
		"kind": "dip_switch",
		"binding": {"group": "pinmame.input.dip", "device": number},
		"aliases": aliases(("pinmame.dip", number), ("manual.address", f"S{number}")),
		"availability": "used",
		"physical": {"switch_type": "dip", "location": "MPU module A4, back box"},
	}
	if number in UNREAD_OPTIONS:
		item["availability"] = "unused"
		item["physical"]["notes"] = (
			f"The manual's adjustment pages describe no function for S{number}. The ROM copies the four banks into RAM at $4D-$50 when it starts, and no later instruction reads this switch's bit, "
			"by name or through the index register, in the program of eightbll or eightblb (tools/eight_ball_option_switches.py). unused therefore rests on the manual and the production ROM set, in the operation the manual describes: "
			"pressing S33 during the first four self-tests makes the program call an address without a ROM, and nothing after that is covered. "
			"eightblo has the same U6 as eightbll; its U2 and both ROMs of eightblc were not available to examine, and their driver notes say so."
		)
		item["provenance"] = prov("validated", S_MANUAL, S_OPTIONS, S_CORE)
		item["spatial"] = not_applicable("dip_switch", S_MANUAL)
		return item
	where = " and ".join(option_reads(number))
	item["physical"]["notes"] = f"Function: {DIP_FUNCTIONS[number]}. The manual's tables are transcribed in the game-adjustment excerpt. The production ROM tests the bit at {where}."
	item["provenance"] = prov("validated", S_MANUAL, S_OPTIONS, S_CORE)
	item["spatial"] = not_applicable("dip_switch", S_MANUAL)
	return item


def all_inputs() -> list[dict]:
	items = [
		service_switch(
			-7, "Self-test button", "Inside the coin door",
			"The manual's self-test button inside the front door. Successive presses run the lamp, display, solenoid and stuck-switch tests, then step the match display through entries 01 to 11, the score levels and bookkeeping totals, and end in the power-up test; "
			"in the retained runs the third press reached the solenoid test, the fourth the switch test, the fifth entry 01 and the sixteenth the power-up. The cabinet sheet wires it to A4J3-1 (wire 10), returned through A3J2-7 (wire 31).",
			"service.self-test",
		),
		service_switch(-6, "CPU diagnostic button", "MPU module",
			"The switch button S33 on the MPU module A4 (manual Figure III). The manual uses it to set a bookkeeping register or a score level to zero while the self-test button has it on display. "
			"Pinned by35.c drives the CPU NMI line from this input (line 477), and its LISY build reads S33 for the same line (line 479). Named swCPUDiag in the retained VPinMAME Bally library.", "service.diagnostic"),
		sound_diagnostic_input(),
	]
	for number in range(1, 49):
		items.append(matrix_switch(number) if number in SWITCHES else unused_switch(number))
	items.extend([
		unused_flipper_column(81),
		flipper_button(82, "Right flipper button", "right"),
		unused_flipper_column(83),
		flipper_button(84, "Left flipper button", "left"),
	])
	items.extend(unused_flipper_column(number) for number in range(85, 89))
	items.extend(dip_switch(number) for number in range(1, 33))
	return items

# ----------------------------------------------------------------------------------------------
# Solenoids
# ----------------------------------------------------------------------------------------------

PLAYFIELD_SUPPLY, CABINET_SUPPLY, BACKBOX_SUPPLY = "playfield", "cabinet", "back box"
SUPPLIES = {PLAYFIELD_SUPPLY: ("A2J1-6", "30"), CABINET_SUPPLY: ("A2J2-2", "40"), BACKBOX_SUPPLY: ("A2J3-13", "53")}
FUSE_NOTE = (
	"The coil hangs on the playfield's +43 VDC line, A2J1-6. From game serial #1907 on, the service bulletin adds a 1 A slow-blow fuse (E-133-44) in that line after the two flippers, "
	"with wire 60 on the supply side and wire 30 on this side."
)
CHIME = "One of the four chimes of the cabinet's chime box, which IPDB calls a 4-note MPU controlled chimebox; the game has no sound board. "

# public -> (self-test number, label, connection, wire, printed names, part, roles, supply, transistor, notes)
COILS = {
	2: (4, "Chime 10", "A3J2-9", "58", "CHIME 10", "CN-31-2000", ["cabinet.chime"], CABINET_SUPPLY, "Q1",
		CHIME + "It sounded for each 10 points in play. The cabinet sheet prints its pin A3J2-4, a pin the solenoid driver sheet marks N/U; the solenoid driver and back box sheets both print A3J2-9 with the same wire 58."),
	3: (5, "Chime 100", "A3J2-10", "57", "CHIME 100", "CN-31-2000", ["cabinet.chime"], CABINET_SUPPLY, "Q5", CHIME + "It sounded for the scores in hundreds in play, 100 to 1,200 points."),
	4: (6, "Chime 1000", "A3J2-11", "56", "CHIME 1000", "CN-31-2000", ["cabinet.chime"], CABINET_SUPPLY, "Q6", CHIME + "It sounded for the scores in thousands and for the bonus count in play."),
	5: (7, "Chime extra", "A3J2-12", "54", "CHIME EXTRA", "CN-31-2000", ["cabinet.chime"], CABINET_SUPPLY, "Q7",
		CHIME + "The cabinet sheet calls it CHIME X. It sounded for a coin and a credit, and with the other three in the power-up and game-over tunes."),
	6: (2, "Knocker", "A3J3-4", "83", "KNOCKER", "AR-26-1200", ["cabinet.knocker"], BACKBOX_SUPPLY, "Q3",
		"The back box sheet draws the coil in the A1 insert. Both scripts bind it to a knocker sound. Its driver also reaches A3J2-5, printed N/U."),
	7: (1, "Outhole kicker", "A3J1-5", "63", "OUT HOLE KICKER", "AN-26-1200", ["internal.trough"], PLAYFIELD_SUPPLY, "Q4",
		"Kicks the ball from the outhole to the shooter lane. The ROM fires it after a credit starts a game and after each drain while switch 8 is closed; an open tilt is a condition too, since a tilt held closed kept it from firing. The playfield sheet calls it OUTHOLE BALL EJECT."),
	8: (3, "Side return kicker (left)", "A3J5-10", "74", "SIDE RETURN KICKER", "AR-26-1200", [], PLAYFIELD_SUPPLY, "Q8",
		"The kickback at the foot of the left lane; the playfield sheet and the parts list call it LEFT KICKER. The ROM fired it for a closure of the left lane switch 34 with the lane lit (43), for 5,000 points, and not for an unlit closure. "
		"The back box sheet prints the pin with wire 40 where the playfield sheet prints 74."),
	9: (8, "Left thumper bumper", "A3J5-12", "75", "LEFT BUMPER", "AN-26-1200", [], PLAYFIELD_SUPPLY, "Q13",
		"The ROM fires it for switch 40. The playfield sheet, repeated by the service bulletin, prints A3J5-11 (78) under LEFT BUMPER and A3J5-12 (75) under RIGHT BUMPER; "
		"the solenoid driver and back box sheets print J5-12 LEFT BUMPER and J5-11 RIGHT BUMPER, and the ROM settles it: public 9, whose driver the solenoid driver sheet routes to J5-12, is the self test's 08, left thumper bumper, and answers the left bumper's switch. The structured wire is the playfield sheet's, which the service bulletin's redrawing repeats; the back box sheet prints wire 65 on this pin."),
	10: (9, "Right thumper bumper", "A3J5-11", "78", "RIGHT BUMPER", "AN-26-1200", [], PLAYFIELD_SUPPLY, "Q14",
		"The ROM fires it for switch 39. The playfield sheet, repeated by the service bulletin, exchanges the names of this pin and A3J5-12 (see the left thumper bumper). The structured wire is the playfield sheet's, which the service bulletin's redrawing repeats; the back box sheet prints wire 70 on this pin."),
	11: (10, "Bottom thumper bumper", "A3J5-9", "71", "BOTTOM BUMPER", "AN-26-1200", [], PLAYFIELD_SUPPLY, "Q9", "The ROM fires it for switch 38."),
	12: (11, "Left slingshot", "A3J5-15", "85", "LEFT SLINGSHOT", "AN-26-1200", [], PLAYFIELD_SUPPLY, "Q10", "The ROM fires it for switch 37. The playfield sheet prints it SLINGSHOT without a side."),
	14: (12, "Right slingshot", "A3J5-14", "83", "RIGHT SLINGSHOT", "AN-26-1200", [], PLAYFIELD_SUPPLY, "Q11", "The ROM fires it for switch 36."),
	18: (13, "Coin lockout door", "A3J2-8", "36", "COIN LD.", "FO-36-7000", ["cabinet.coin-door"], CABINET_SUPPLY, "Q19",
		"A continuous output, the solenoid driver sheet's CONT. 4 (PB5), labelled COIN LOCK OUT at A3J4-9. The ROM raises it about eight seconds after power-on and holds it in attract mode and play; it dropped and rose again while a drain was served."),
	19: (14, "K1 relay (flipper enable)", None, None, None, None, ["cabinet.relay"], None, "Q15",
		"A continuous output, the solenoid driver sheet's CONT. 1 (PB6), whose A3J4-8 line it labels FLIPPER DISABLE and whose relay it labels FLIPPER ENABLE RLY.: a relay on the A3 board itself, fed from 43 VDC at A3J3-5. The solenoid driver sheet takes that feed from A2J3-8 and the back box diagram from A2J3-9. "
		"One contact stands in each flipper button's path to its coil. The ROM raises it when a credit starts a game and drops it at a tilt and at game over. Both scripts bind it to vpmNudge.SolGameOn."),
}
UNUSED_COILS = {
	1: ("Q2", "A3J2-4 and A3J1-3, both printed N/U", ""),
	13: ("Q12", "A3J5-13, printed N/U", " The playfield sheet draws two coils in parallel on A3J5-13 (80) and prints N/U under them; the parts list has no such coil."),
	15: ("Q16", "A3J5-8, A3J2-6 and A3J3-7, all printed N/U", " The playfield sheet draws a coil L11 on A3J5-8 (18) and prints N/U under it; the parts list has no such coil."),
	17: ("Q17", "A3J5-7, printed N/U", ""),
	20: ("Q18", "A3J2-15, A3J5-3 and A3J3-9, each printed N/U", ""),
}
KICKER_NOTE = "The kicker is bolted on top of the board, its plunger pointing up the lane, over the slot in the board at the front left: a photograph of that corner with the apron off shows it. The placement is that slot, measured on photographs of the bare playfield from both sides, so it is where the coil stands. The plunger meets the ball farther up the lane, about where the table's KickBack plunger ends its stroke (x 0.046, y 0.821)."
CONTINUOUS = {17: "CONT. 2, PB4", 20: "CONT. 3, PB7"}


def coil_id(address: int) -> str:
	suffix = {9: "-coil", 10: "-coil", 11: "-coil", 12: "-coil", 14: "-coil"}.get(address, "")
	return f"device.{slug(COILS[address][1])}{suffix}"


def coil_output(address: int) -> dict:
	test, label, connection, wire, printed, part, roles, supply, transistor, notes = COILS[address]
	device_id = coil_id(address)
	playfield = supply == PLAYFIELD_SUPPLY
	physical: dict = {"location": {None: "Solenoid driver module A3, back box", PLAYFIELD_SUPPLY: "Playfield", CABINET_SUPPLY: "Coin door" if address == 18 else "Cabinet", BACKBOX_SUPPLY: "Back box"}[supply]}
	if part:
		physical["part_number"] = part
	text = f"Printed self-test number {test:02d}; the ROM's solenoid test fires public {address} while it shows {test:02d}. The printed number is the order of the test, not a public address."
	if printed:
		text += f' The solenoid driver sheet prints pin {connection} "{printed}".'
	text += " " + notes
	if playfield:
		text += " " + FUSE_NOTE
	if address == 8:
		text += " " + KICKER_NOTE
	if address in COIL_OBJECTS:
		text += f" Placed at the retained table's {table_object(COIL_OBJECTS[address])}, the part the coil drives. {COIL_BINDING[address]}"
	physical["notes"] = text
	refs = [S_MANUAL, S_SCHEMATICS, S_RUNTIME]
	if playfield:
		refs.append(S_BULLETIN)
	if address in (2, 3, 4, 5, 6, 7, 8, 19):
		refs.append(S_SCRIPT)
	if playfield:
		refs.append(S_TABLE)
	if address in (2, 3, 4, 5):
		refs.append(S_IPDB)
	wiring: dict = {"board": "Solenoid driver / voltage regulator A3 (AS-2518-16)", "driver_transistor": transistor}
	if connection:
		wiring.update({"drive_connection": connection, "drive_wire": wire})
	if supply:
		wiring["power_connection"], wiring["power_wire"] = SUPPLIES[supply]
	wiring.update({"nominal_voltage_v": 43, "voltage_type": "dc"})
	item = {
		"id": device_id,
		"label": label,
		"kind": "relay" if address == 19 else "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address), ("manual.self-test", f"{test:02d}")),
		"availability": "used",
		"physical": physical,
		"wiring": wiring,
		"provenance": prov("validated", *refs),
	}
	if roles:
		item["roles"] = roles
	if playfield:
		item["spatial"] = located(
			measured(f"{device_id}.effect", "effect", "device.8", S_APRON) if address == 8 else placement(f"{device_id}.effect", "effect", at(COIL_OBJECTS[address]), "observed", S_TABLE, S_MANUAL)
		)
	else:
		item["spatial"] = not_applicable("cabinet_or_service", S_MANUAL, S_SCHEMATICS)
	return item


def unused_coil(address: int) -> dict:
	transistor, pins, extra = UNUSED_COILS[address]
	if address in CONTINUOUS:
		note = (
			f"A continuous output, the solenoid driver sheet's {CONTINUOUS[address]}, through {transistor} to {pins}. The manual's solenoid table names no load for it. "
			"The runs show it only in the power-on pulse that raises 17-20 together for a moment, never in the solenoid test or a game."
		)
	else:
		note = (
			f"The solenoid driver sheet routes this output (U2 output {address - 1}) through {transistor} to {pins}. The manual's solenoid table names fourteen loads, and the ROM's solenoid test fires public 2-12, 14, 18 and 19, never {address}; "
			f"no run asserted {address}.{extra}"
		)
	refs = (S_MANUAL, S_SCHEMATICS, S_RUNTIME)
	return {
		"id": f"device.unused-solenoid-{address}",
		"label": f"Unused {'continuous' if address in CONTINUOUS else 'solenoid'} output {address}",
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "unused",
		"physical": {"notes": note},
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("unused", *refs),
	}


FLIPPER_SYNTHETIC_NOTE = "PinMAME raises 45 with 46 (right) and 47 with 48 (left) from the cabinet button while the relay is up; neither member of a pair reports a coil winding or an end-of-stroke contact."


def flipper_output(address: int, side: str) -> dict:
	connection, wire, button, button_wire, obj, coil = ("A3J1-8", "40", "A3J2-2", "20", "LeftFlipper", "L1") if side == "left" else ("A3J1-9", "70", "A3J2-1", "10", "RightFlipper", "L2")
	device_id = f"device.{side}-flipper"
	notes = (
		f'The {side} flipper\'s coil. The parts list prints "Flipper Left & Right (2)", AQ-25-500/34-5050, and Figure II the flipper and shaft assembly ASE-2214-24. '
		f"No driver transistor fires it: the solenoid driver sheet takes the {side} button from {button} (wire {button_wire}) through a contact of the K1 relay (19) to {connection}, and the playfield sheet draws the coil {coil} between {connection} (wire {wire}) and +43 VDC, "
		"as two windings with a contact across the lower one. The +43 VDC line is wire 30 on early games and wire 60 from game serial #1907 on, where the bulletin's added fuse comes after both flippers. "
		f"PinMAME publishes the generic lower-{side} flipper output {address} while the {side} button ({84 if side == 'left' else 82}) is held with the relay up, and both scripts move the flipper from it. "
		+ FLIPPER_SYNTHETIC_NOTE + f" Placed at the retained table's {table_object(obj)}, the flipper pivot."
	)
	return {
		"id": device_id,
		"label": f"{side.title()} flipper",
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "used",
		"physical": {"location": "Playfield", "part_number": "AQ-25-500/34-5050", "assembly_part_number": "ASE-2214-24", "quantity": 1, "notes": notes},
		"wiring": {
			"board": "Flipper circuit switched by the K1 relay on A3", "control_connection": button, "control_wire": button_wire, "drive_connection": connection, "drive_wire": wire,
			"power_connection": "A2J1-6", "power_wire": "30", "nominal_voltage_v": 43, "voltage_type": "dc",
		},
		"provenance": prov("validated", S_MANUAL, S_SCHEMATICS, S_BULLETIN, S_SCRIPT, S_TABLE, S_CORE, S_PROFILE, S_RUNTIME),
		"spatial": located(placement(f"{device_id}.effect", "effect", at(obj), "observed", S_TABLE, S_MANUAL)),
	}


def synthetic_flipper(address: int, side: str) -> dict:
	return {
		"id": f"device.{side}-flipper-synthetic-duplicate",
		"label": f"{side.title()} flipper synthetic duplicate",
		"kind": "virtual",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "used",
		"physical": {"notes": FLIPPER_SYNTHETIC_NOTE + f" In play, holding {82 if side == 'right' else 84} raised {address} with {address + 1}; neither script binds {address}."},
		"provenance": prov("validated", S_CORE, S_PROFILE, S_SCRIPT, S_RUNTIME),
		"spatial": not_applicable("virtual", S_CORE, S_RUNTIME),
	}


# ----------------------------------------------------------------------------------------------
# Lamps
# ----------------------------------------------------------------------------------------------

# public -> (label, SCR, connector pin, wire, function as the lamp driver sheet prints it)
LAMPS = {
	1: ("1 ball lane light", "Q14", "A5J1-18", "58", "1 BALL"),
	2: ("5 ball target light", "Q12", "A5J1-19", "60", "5 BALL"),
	3: ("9 ball lane light", "Q13", "A5J1-17", "57", "9 BALL"),
	4: ("13 ball target light", "Q8", "A5J1-23", "56", "13 BALL"),
	5: ("Bank shot 300", "Q9", "A5J1-14", "54", "ALLEY 1"),
	6: ("Bank shot 1,500 and extra ball", "Q10", "A5J1-15", "13", "ALLEY 5"),
	7: ("Racked 1 ball", "Q11", "A5J1-16", "12", "Δ1"),
	8: ("Racked 5 ball", "Q4", "A5J1-28", "78", "Δ5"),
	9: ("Racked 9 ball", "Q1", "A5J1-24", "50", "Δ9"),
	10: ("Racked 13 ball", "Q2", "A5J1-25", "90", "Δ13"),
	11: ("Shoot again", "Q3", "A5J2-21", "47", "SHOOT AGAIN"),
	12: ("Super bonus", "Q7", "A5J1-27", "53", "SUPER BONUS"),
	13: ("Ball in play", "Q16", "A5J2-22", "62", "BALL IN PLAY"),
	14: ("One player", "Q5", "A5J2-16", "34", "N PLAY 1"),
	15: ("Player 1 up", "Q6", "A5J2-14", "12", "P UP 1"),
	17: ("2 ball lane light", "Q29", "A5J1-1", "41", "2 BALL"),
	18: ("6 ball target light", "Q27", "A5J1-9", "52", "6 BALL"),
	19: ("10 ball lane light", "Q28", "A5J1-8", "51", "10 BALL"),
	20: ("14 ball target light", "Q35", "A5J1-3", "45", "14 BALL"),
	21: ("Bank shot 600 and 2X", "Q34", "A5J1-2", "43", "ALLEY 2"),
	22: ("Bank shot 5,000", "Q22", "A5J1-10", "32", "ALLEY 6"),
	23: ("Racked 2 ball", "Q26", "A5J1-7", "34", "Δ2"),
	24: ("Racked 6 ball", "Q25", "A5J1-6", "25", "Δ6"),
	25: ("Racked 10 ball", "Q24", "A5J1-5", "48", "Δ10"),
	26: ("Racked 14 ball", "Q17", "A5J1-11", "65", "Δ14"),
	27: ("Match", "Q23", "A5J2-8", "93", "MATCH"),
	28: ("5X bonus", "Q21", "A5J1-12", "61", "5X"),
	29: ("High score to date", "Q15", "A5J2-23", "97", "HIGH SCORE"),
	30: ("Two players", "Q18", "A5J2-20", "35", "N PLAY 2"),
	31: ("Player 2 up", "Q19", "A5J2-15", "32", "P UP 2"),
	33: ("3 ball lane light", "Q36", "A5J3-26", "38", "3 BALL"),
	34: ("7 ball lane light", "Q38", "A5J3-25", "36", "7 BALL"),
	35: ("11 ball lane light", "Q44", "A5J3-19", "67", "11 BALL"),
	36: ("15 ball lane light", "Q49", "A5J3-17", "27", "15 BALL"),
	37: ("Bank shot 900 and 3X", "Q48", "A5J3-16", "25", "ALLEY 3"),
	38: ("Right outlane special", "Q37", "A5J3-23", "98", "OUTLANE SPECIAL"),
	39: ("Racked 3 ball", "Q32", "A5J3-27", "40", "Δ3"),
	40: ("Racked 7 ball", "Q20", "A5J1-13", "96", "Δ7"),
	41: ("Racked 11 ball", "Q42", "A5J3-21", "30", "Δ11"),
	42: ("Racked 15 ball", "Q41", "A5J3-20", "64", "Δ15"),
	43: ("Spinner and break shot lane arrows", "Q40", "A5J3-22", "23", "SPINNER & RETURN ARROW"),
	44: ("3X bonus", "Q39", "A5J3-24", "72", "3X"),
	45: ("Game over", "Q33", "A5J2-11", "95", "GAME OVER"),
	46: ("Three players", "Q30", "A5J2-6", "85", "N PLAY 3"),
	47: ("Player 3 up", "Q31", "A5J2-2", "20", "P UP 3"),
	49: ("4 ball lane light", "Q57", "A5J3-1", "10", "4 BALL"),
	50: ("8-ball target light", "Q50", "A5J3-12", "21", "8 BALL"),
	51: ("12 ball lane light", "Q51", "A5J3-15", "53", "12 BALL"),
	52: ("Left centre-lane arrow", "Q54", "A5J3-11", "20", "LEFT ARROW"),
	53: ("Bank shot 1,200 and 5X", "Q55", "A5J3-9", "15", "ALLEY 4"),
	54: ("Same player shoots again", "Q60", "A5J3-3", "81", "S.P.S.A."),
	55: ("Racked 4 ball", "Q59", "A5J3-4", "14", "Δ4"),
	56: ("Racked 8 ball", "Q58", "A5J3-2", "95", "Δ8"),
	57: ("Racked 12 ball", "Q56", "A5J3-10", "91", "Δ12"),
	58: ("Right centre-lane arrow", "Q46", "A5J3-18", "56", "RIGHT ARROW"),
	59: ("Credit indicator", "Q52", "A5J3-13", "13", "CREDIT IND."),
	60: ("2X bonus", "Q53", "A5J3-14", "84", "2X"),
	61: ("Tilt", "Q47", "A5J2-10", "98", "TILT"),
	62: ("Four players", "Q43", "A5J2-7", "91", "N PLAY 4"),
	63: ("Player 4 up", "Q45", "A5J2-1", "60", "P UP 4"),
}
BACKBOX_LAMPS = {11, 13, 14, 15, 27, 29, 30, 31, 45, 46, 47, 61, 62, 63}
# The second pin of every SCR the lamp driver sheet routes to two pins; no lamp hangs on any of them.
SECOND_BRANCH = {11: "A5J1-26", 12: "A5J2-13", 27: "A5J1-4", 28: "A5J2-12", 43: "A5J2-9", 44: "A5J2-4", 59: "A5J2-5", 60: "A5J2-3"}
SWAPPED_PAIR = (
	"The lamp driver and back box sheets exchange the names of A5J3-3 and A5J3-13. The service bulletin corrects them (J3-3 S.P.S.A., J3-13 CREDIT IND.), the playfield sheet prints them that way, and the ROM agrees: "
	"public 59 lights with a credit, and public 54 lights with the back box SHOOT AGAIN (11) when an extra ball is won."
)
LADDER = "The bank shot ladder lights one value at a time. "


def _runtime_lamp_notes() -> dict[int, str]:
	notes = {}
	for number, (name, solid, solid_light, solid_rack, stripe, stripe_light, stripe_rack) in BALL_SWITCHES.items():
		notes[solid_light] = f"Lit at the start of player 1's ball; the {name} ({number}) put it out and lit the racked {solid} ball ({solid_rack})."
		notes[stripe_light] = f"Lit at the start of player 2's ball; the {name} ({number}) put it out and lit the racked {stripe} ball ({stripe_rack})."
		notes[solid_rack] = f"Lit by the {name} ({number}) for player 1; it scored 3,000 times the multiplier at the drain."
		notes[stripe_rack] = f"Lit by the {name} ({number}) for player 2; it scored 3,000 at the drain."
	notes.update({
		5: LADDER + "Lit at the start of the first ball; its collection moved the light to 600 (21).",
		21: LADDER + "Collecting it moved the light to 900 (37) and lit 2X (60).",
		37: LADDER + "Collecting it moved the light to 1,200 (53) and lit 3X (44) in place of 2X.",
		53: LADDER + "Collecting it moved the light to 1,500 (6) and lit 5X (28) in place of 3X.",
		6: LADDER + "Collecting it with option S31 off scored 15,000 more and moved the light to 5,000 (22).",
		22: LADDER + "It stayed lit until the drain and scored 5,000 at every closure.",
		11: "It lit with 54 when a score level gave an extra ball, and both went out at the next drain.",
		12: "It lit for the ball after a completed 8-ball sequence, and the drain then added 24,000 times the multiplier.",
		13: "Lit from game start to game over.",
		14: "Lit after one press of the credit button.",
		15: "Lit while player 1 was up.",
		27: "Lit at game over with the match number.",
		28: "Lit by the 1,200 value of the bank shot ladder.",
		29: "In attract mode it flashed while the displays alternated between the scores and the high score to date.",
		30: "Lit after the second press of the credit button.",
		31: "Lit while player 2 was up.",
		38: "Lit by the 8-ball target (25) with its own insert lit; the right outlane (33) collected the special and put it out.",
		43: "One output for two inserts. The 8-ball target (25) lit it, and the lit left lane (34) put it out.",
		44: "Lit by the 900 value of the bank shot ladder.",
		45: "Lit at game over and out when a credit started a game.",
		46: "Lit after the third press of the credit button.",
		47: "Lit while player 3 was up.",
		50: "Lit by the seventh racked ball; the 8-ball target (25) put it out.",
		52: "With all four top lanes made, one of the two arrows is lit; each closure of the rebounds (1) or the spinner (17) swapped it with 58.",
		54: "It lit with 11 when a score level gave an extra ball, and both went out at the next drain.",
		56: "Lit by the 8-ball target (25) after the seven balls, for both players; the drain counted it with the others.",
		58: "The fourth top lane lit it; each closure of the rebounds (1) or the spinner (17) then swapped it with 52.",
		59: "Lit while credits were left.",
		60: "Lit by the 600 value of the bank shot ladder.",
		61: "Lit by a tilt and out again after the drain.",
		62: "Lit after the fourth press of the credit button.",
		63: "Lit while player 4 was up.",
	})
	return notes


RUNTIME_LAMP_NOTES = _runtime_lamp_notes()
LAMP_CHAIN = (
	"PinMAME publishes the lamp board as public = 16 * d + a + 1, d the lamp-data line PD0-PD3 and a the decoder output 0-14, and this game's lamp driver sheet draws each decoder output through its SCR to the pin; "
	"the ROM's lamp test lights the sixty circuits, and the lamp's behaviour in the retained games matches its printed function."
)
SOCKET_NOTE = "is an insert without a bulb. The lamp is placed at the opening for its bulb, measured on a photograph of the bare underside and confirmed by the insert on a photograph of the top and by that light."
ARROWS = ("break-shot-lane-arrow", "spinner-arrow")


def lamp_id(public: int) -> str:
	return f"lamp.{slug(LAMPS[public][0])}"


def lamp_output(public: int) -> dict:
	label, scr, connection, wire, printed = LAMPS[public]
	device_id = lamp_id(public)
	backbox = public in BACKBOX_LAMPS
	notes = [f'The lamp driver sheet lists the function "{printed}"; its SCR {scr} drives {connection} (wire {wire}).']
	physical: dict = {"part_number": "E-125-22", "location": "Back box insert" if backbox else "Playfield"}
	if public in (54, 59):
		notes.append(SWAPPED_PAIR)
	if public == 6:
		notes.append("The back box sheet prints this pin ALLEY 2, like A5J1-2; the lamp driver and playfield sheets print ALLEY 5.")
	if public == 35:
		notes.append("The back box sheet prints this pin 14 BALL, like A5J1-3; the lamp driver and playfield sheets print 11 BALL.")
	if public in SECOND_BRANCH:
		notes.append(f"The same SCR also reaches {SECOND_BRANCH[public]}, a pin no sheet gives a lamp.")
	notes.append(RUNTIME_LAMP_NOTES[public])
	refs = [S_SCHEMATICS, S_MANUAL, S_RUNTIME]
	if public in (54, 59):
		refs.insert(1, S_BULLETIN)
	if backbox:
		notes.append("The back box sheet draws it in the A1 insert, one lamp on the line.")
		if public == 11:
			notes.append("The retained table's script lights a playfield light under the bank shot rollover button from this number; that light is the table's own addition, since the sheets give the circuit one lamp, in the back box.")
			refs.append(S_TABLE)
	else:
		names = SEED["lamp_lights"][str(public)]
		if public == 43:
			physical["quantity"] = 2
			notes.append("The playfield sheet names one line for both arrows, and Figure V draws an arrow insert at each place. The table's script binds the lights L43, at the arrow in the left lane, and L43a, at the arrow below the spinner, both inserts without bulbs. "
				"Each lamp is placed at the opening for its bulb, measured on a photograph of the bare underside and confirmed by the insert on a photograph of the top and by its light.")
		elif public == 59:
			notes.append(
				"It lights the credit window in the apron. A photograph of a wired underside shows its socket in the round hole beside the left lane's switch, and one of the front corner with the apron off a short tube standing in that hole. "
				"The lamp is placed at the hole, measured on photographs of the bare playfield from both sides and confirmed by the light L59 the table's script binds. Figure V draws a circle about 0.1 normalized to its left, and the window in the apron shows about 0.06 to its right in a photograph of an assembled playfield, by a coarse fit; the placement is the socket, not the window."
			)
			refs.extend([S_WIRED, S_APRON])
		else:
			notes.append(f"The table's script binds the light {names[0]} there, which " + SOCKET_NOTE)
		refs.extend([S_SCRIPT, S_TABLE])
	notes.append(LAMP_CHAIN)
	physical["notes"] = " ".join(notes)
	supply = ("A2J3-6", "20") if backbox else ("A2J1-7", "20")
	item = {
		"id": device_id,
		"label": label,
		"kind": "lamp",
		"binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(("pinmame.lamp", public), ("manual.address", connection)),
		"availability": "used",
		"physical": physical,
		"wiring": {
			"board": "Lamp driver A5 (AS-2518-14)", "driver_transistor": scr, "drive_connection": connection, "drive_wire": wire,
			"power_connection": supply[0], "power_wire": supply[1], "nominal_voltage_v": 5.4, "voltage_type": "dc",
		},
		"provenance": prov("validated", *refs),
	}
	if backbox:
		item["roles"] = ["cabinet.backglass"]
		item["spatial"] = not_applicable("cabinet_or_service", S_SCHEMATICS)
	else:
		item["spatial"] = located(*(
			[measured(f"{device_id}.{arrow}", "emitter", f"lamp.{public}.{arrow}") for arrow in ARROWS] if public == 43 else [measured(f"{device_id}.emitter", "emitter", f"lamp.{public}")]
		))
	return item


GI_SOCKETS = [key for key in PHOTO_SEED["positions"] if key.startswith("gi.")]
GI_BUMPERS = {"left-bumper": "Bumper1", "right-bumper": "Bumper2", "bottom-bumper": "Bumper3"}
OPEN_HOLE = REGISTER["points"]["pinside-top-23"]["hole-25"]


def general_illumination() -> dict:
	sockets = [measured(f"gi.general-illumination.{key.removeprefix('gi.')}", "emitter", key) for key in GI_SOCKETS]
	bumpers = [placement(f"gi.general-illumination.{name}", "emitter", at(obj), "validated", S_BUMPER, S_TABLE, S_CALLOUTS) for name, obj in GI_BUMPERS.items()]
	return {
		"id": "gi.general-illumination",
		"label": "General illumination",
		"kind": "gi",
		"binding": {"group": "physical.output.gi", "device": 1},
		"aliases": [],
		"availability": "used",
		"physical": {
			"part_number": "E-125-22", "location": "Playfield", "quantity": len(sockets) + len(bumpers),
			"notes": (
				"The playfield's general illumination, on whenever the game is on. It has no driver and no PinMAME address, so the binding is this record's own. The playfield sheet draws one lamp symbol for the whole circuit and prints no count; the parts list names one bulb, #44. "
				f"The {len(sockets) + len(bumpers)} sockets are counted on photographs. {len(sockets)} stand in holes of the board: a playfield with its plastics and posts off shows a socket in each of them and a switch blade in the other holes of the same size, "
				f"and each is measured on a bare board from both sides. {len(bumpers)} stand in the thumper bumpers, one in each: a photograph of a bumper taken apart shows a lamp socket on its own two leads, no sheet gives the bumpers a switched lamp, and the table draws a general illumination bulb at each centre. "
				"Each stands at the centre of its hole. The hole at the rear right corner is more than twice as wide as the others, so the socket has play in it: on an assembled machine with its bulbs lit the bulb stands within 0.002 of the centre, and on the stripped playfield the empty socket leans about 0.015 to the right. The lit bulbs confirm the other three rear sockets too. "
				f"One more hole of the same size, between the socket above the spinner arrow and that arrow's own ({OPEN_HOLE[0]:.3f}, {OPEN_HOLE[1]:.3f}), holds no socket: a wired underside shows it empty, and on the stripped playfield a loose bulb lies in it. "
				"The table draws bulbs for all of these but the one beside the 8-ball target. The back box and coin door strings have their own records."
			),
		},
		"wiring": {
			"board": "Transformer and rectifier A2, uncontrolled", "power_connection": "A2J1-8, A2J1-5", "power_wire": "10 (A2J1-8), 70 (A2J1-5)",
			"return_connection": "A2J1-2, A2J1-1", "return_wire": "40 (A2J1-2), 50 (A2J1-1)", "nominal_voltage_v": 5.9, "voltage_type": "ac",
		},
		"provenance": prov("validated", S_SCHEMATICS, S_MANUAL, *(PHOTO_SOURCES.values()), S_BUMPER, S_WIRED, S_WIRED_IPDB, S_TABLE),
		"spatial": located(*sockets, *bumpers),
	}


GI_STRINGS = (
	("back-box-seventeen", "Back box general illumination, seventeen lamps", 2, 17, "Back box insert A1", "cabinet.backglass", "A2J3-11", "10", "A2J3-2", "50",
		"The back box diagram draws \"GEN ILL. LAMPS (17)\" between these two pins in the A1 insert."),
	("back-box-twelve", "Back box general illumination, twelve lamps", 3, 12, "Back box insert A1", "cabinet.backglass", "A2J3-10", "70", "A2J3-1", "40",
		"The back box diagram draws \"GEN ILL. (12) LAMPS\" in the A1 insert. It disagrees with itself on this string: the insert drawing prints the return as A3J3-1, wire 40, the transformer's own J3 list prints pin 1 as GEN. ILL. RET., wire 40, and TABEL A prints A2J3-10 with wire 40 and A2J3-1 with wire 70. The wiring below follows the transformer's list."),
	("coin-door", "Coin door general illumination", 4, 3, "Coin door", "cabinet.coin-door", "A2J2-1", "38", "A2J2-5", "41",
		"The cabinet sheet draws three lamps on the door side between these two pins, on the GEN. ILL. BUS."),
)


def illumination_string(name: str, label: str, device: int, quantity: int, location: str, role: str, feed: str, feed_wire: str, back: str, back_wire: str, drawn: str) -> dict:
	return {
		"id": f"gi.{name}",
		"label": label,
		"kind": "gi",
		"binding": {"group": "physical.output.gi", "device": device},
		"aliases": [],
		"availability": "used",
		"roles": [role],
		"physical": {"part_number": "E-125-22", "location": location, "quantity": quantity, "notes": f"{drawn} It is on whenever the game is on, has no driver and no PinMAME address, so the binding is this record's own."},
		"wiring": {
			"board": "Transformer and rectifier A2, uncontrolled", "power_connection": feed, "power_wire": feed_wire, "return_connection": back, "return_wire": back_wire, "nominal_voltage_v": 5.9, "voltage_type": "ac",
		},
		"provenance": prov("validated", S_SCHEMATICS, S_MANUAL),
		"spatial": not_applicable("cabinet_or_service", S_SCHEMATICS),
	}


def all_outputs() -> list[dict]:
	items = [coil_output(address) for address in COILS]
	items.append(general_illumination())
	items.extend(illumination_string(*row) for row in GI_STRINGS)
	items.extend(unused_coil(address) for address in UNUSED_COILS)
	items.extend([synthetic_flipper(45, "right"), flipper_output(46, "right"), synthetic_flipper(47, "left"), flipper_output(48, "left")])
	items.extend(lamp_output(public) for public in LAMPS)
	items.sort(key=lambda item: (item["binding"]["group"], item["binding"]["device"]))
	return items


# ----------------------------------------------------------------------------------------------
# Mechanisms, relationships, displays, drivers, sources
# ----------------------------------------------------------------------------------------------

def sid(number: int) -> str:
	return f"switch.{slug(SWITCHES[number][0])}"


def mechanism(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str, part: str | None = None) -> dict:
	item = {"id": mechanism_id, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": prov("validated", *refs)}
	if part:
		item["assembly_part_number"] = part
	return item


def mechanisms() -> list[dict]:
	return [
		mechanism(
			"mechanism.outhole", "Outhole and shooter feed", "kicker", [coil_id(7)], [sid(8)],
			"A one-ball game with no trough. The ball drains into the outhole below the flippers and closes switch 8; the ROM counts the racked balls, 3,000 points each times the lit multiplier, putting their lamps out one by one, "
			"and then fires the outhole kicker (7), which sends the ball to the shooter lane. A credit with the ball in the outhole raises the flipper relay (19) and fires 7 in the same way. A tilt that is still closed when the ball drains holds the kick back until it opens.",
			S_MANUAL, S_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.break-shot-lane", "Break shot lane and side return kicker", "kicker", [coil_id(8)], [sid(34)],
			"The single left lane, with the side return kicker at its foot. The ball rolls down over the lane switch 34. With the lane lit (43, lit by the 8-ball target) the ROM fires the kicker (8), scores 5,000 and puts the light out: the ball is kicked back up the lane. "
			"With the lane unlit it scores 1,000 and fires nothing, and the ball runs on into the outhole, so the kicker must leave the way down open at rest. The kicker has no switch of its own.",
			S_MANUAL, S_SCHEMATICS, S_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.eight-ball-rack", "Ball rack: four top lanes, two targets and the return lane", "other", [], [sid(number) for number in (32, 31, 30, 29, 28, 27, 26, 25)],
			"Fifteen rack inserts in the lower centre show the balls made. The four top lanes (32, 31, 30, 29), the left target (28), the right target (27) and the right return lane (26) each carry one solid and one striped ball: players 1 and 3 collect 1 to 7, players 2 and 4 collect 9 to 15. "
			"A lit one scores 500, goes out and lights its ball in the rack. The seventh lights the 8-ball target (50); hitting that target (25) racks the 8 ball and lights the right outlane special (38). "
			"The rack is kept for the player's next ball. A completed sequence clears it at the drain and lights SUPER BONUS (12) for that player's next ball, whose drain adds 24,000 times the multiplier. "
			"With all four top lanes made, one of the two centre-lane arrows lights and the rebounds and the spinner swap it from side to side; the lane under the lit arrow also collects the bank shot value. "
			"Option S24 on ties 1/9 to 4/12 and 2/10 to 3/11, so one lane of a pair makes both.",
			S_MANUAL, S_RUNTIME, S_OPTIONS),
		mechanism(
			"mechanism.bank-shot-lane", "Bank shot lane", "other", [], [sid(3)],
			"A lane at the upper right with a rollover button (3) and a ladder of six inserts below it: 300 (5), 600 and 2X (21), 900 and 3X (37), 1,200 and 5X (53), 1,500 and extra ball (6) and 5,000 (22). "
			"Each closure scores the lit value, sets the bonus multiplier the value carries and lights the next one; 5,000 then repeats. Option S23 starts each ball at 600 instead of 300, and option S31 gives the extra ball or 15,000 points at the 1,500 step. "
			"The drain resets the ladder and the multiplier.",
			S_MANUAL, S_RUNTIME, S_OPTIONS),
		mechanism(
			"mechanism.spinner", "Spinner", "other", [], [sid(17)],
			"A spinning target at the left. Each turn pulses switch 17 and scores 10, or 1,000 while the 8-ball target has it lit (43). Each pulse also swaps the lit centre-lane arrow. The light goes out when the lit left lane is collected or the ball drains.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="ASE-2250-49"),
		mechanism(
			"mechanism.thumper-bumpers", "Three thumper bumpers", "other", [coil_id(9), coil_id(10), coil_id(11)], [sid(40), sid(39), sid(38)],
			"Two bumpers side by side in the upper playfield and one below them. Each skirt switch makes the ROM fire its own coil and score 100: 40 fires 9 (left), 39 fires 10 (right) and 38 fires 11 (bottom). No sheet lists a switched lamp for them.",
			S_MANUAL, S_SCHEMATICS, S_RUNTIME),
		mechanism(
			"mechanism.slingshots", "Two slingshots", "other", [coil_id(12), coil_id(14)], [sid(37), sid(36)],
			"The pair above the flippers, each with two contacts in parallel behind its rubber. Switch 37 makes the ROM fire the left coil (12) and switch 36 the right (14), for 10 points.",
			S_MANUAL, S_SCHEMATICS, S_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.flippers", "Two flippers", "other", ["device.left-flipper", "device.right-flipper", coil_id(19)], ["switch.left-flipper-button", "switch.right-flipper-button"],
			"Two flippers at the bottom. Each cabinet button closes its own coil circuit through a contact of the K1 relay (19), so the CPU does not see the buttons. The ROM holds the relay from game start to game over and drops it at a tilt.",
			S_MANUAL, S_SCHEMATICS, S_SCRIPT, S_RUNTIME, part="ASE-2214-24"),
		mechanism(
			"mechanism.chimes", "Four-note chime box", "other", [coil_id(2), coil_id(3), coil_id(4), coil_id(5)], [],
			"Four chime coils in the cabinet are the whole sound of the game. 10, 100 and 1000 follow the points scored, and the fourth, EXTRA, sounds for a coin and a credit. All four play the power-up and game-over tunes. The manual's melody option S8 turns \"tunes\" on or off, but not those two: the retained runs leave S8 off and play both. In the ROM S8 only chooses between two chime cues at two points of the program.",
			S_MANUAL, S_SCHEMATICS, S_IPDB, S_RUNTIME),
	]


def relationships() -> list[dict]:
	items = [
		("rel.outhole", "pulse", sid(8), coil_id(7)),
		("rel.break-shot-lane", "pulse", sid(34), coil_id(8)),
		("rel.left-thumper-bumper", "pulse", sid(40), coil_id(9)),
		("rel.right-thumper-bumper", "pulse", sid(39), coil_id(10)),
		("rel.bottom-thumper-bumper", "pulse", sid(38), coil_id(11)),
		("rel.left-slingshot", "pulse", sid(37), coil_id(12)),
		("rel.right-slingshot", "pulse", sid(36), coil_id(14)),
		("rel.left-flipper", "relay_gated", "switch.left-flipper-button", "device.left-flipper"),
		("rel.right-flipper", "relay_gated", "switch.right-flipper-button", "device.right-flipper"),
	]
	return [{"id": rid, "kind": kind, "source": source, "destination": destination, "provenance": prov("validated", S_SCHEMATICS, S_RUNTIME)} for rid, kind, source, destination in items]


def displays() -> list[dict]:
	refs = (S_CORE, S_MANUAL, S_RUNTIME)
	rows = [(f"display.player-{number}-score", f"Player {number} score, six digits", number - 1, start, 6) for number, start in enumerate((2, 10, 18, 26), start=1)]
	rows.append(("display.credits", "Credits, two digits", 4, 35, 2))
	rows.append(("display.ball-in-play-match", "Match and ball in play, two digits", 5, 38, 2))
	return [
		{"id": did, "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "provenance": prov("validated", *refs), "spatial": not_applicable("cabinet_or_service", S_CORE, S_MANUAL)}
		for did, label, index, start, width in rows
	]


SHARED_CIRCUIT = "Pinned PinMAME runs it with the same GEN_BY17 board, display layout and flipper declaration as eightbll"


def drivers() -> list[dict]:
	return [
		{"id": "eightbll", "description": "Eight Ball", "year": "1977", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "The production ROM set, two 2 KiB images (723-20_2.716 at U2 and 720-20_6.716 at U6), and the reference for this definition: GEN_BY17, six-digit displays (dispBy6), FLIP_SW(FLIP_L), no sound board, chimes. IPDB lists it as \"tilt bug fixed\"."},
		{"id": "eightblo", "clone_of": "eightbll", "description": "Eight Ball (Old/Tilt Bug)", "year": "1977", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": (
			 "Bally's earlier U2 (E723-17.U2) with the same U6. " + SHARED_CIRCUIT + ". The pinned source's comment describes a tilt exploit: with the tilt switch held closed while the ball drains, this ROM serves the next ball, clears the tilt and ignores the switch until it opens, "
			 "where the later ROM does not serve until the tilt opens. The retained runs show that later behaviour on eightbll and eightblb. This ROM set was not available to run, so its behaviour rests on that comment. The shared U6 never reads the option switches the manual leaves without a function (S14, S15, S29); whether this U2 does is unexamined."
		 )},
		{"id": "eightblb", "clone_of": "eightbll", "description": "Eight Ball (Free Play)", "year": "2008", "manufacturer": "Bally / Oliver", "flags": 0, "physical_compatibility": "compatible",
		 "variant_notes": (
			 "Oliver's free-play set, two 4 KiB images (8bal2732.u2 and 72132fn.u6) that need an MPU set up for 2732 EPROMs. The author's note in the ROM archive (info.txt, excerpt eightblb-archive-note) says that S17, S18 and S19 on together enable free play, with the credits never falling below 01, and that the version number shows in player 1's display at power-on. "
			 + SHARED_CIRCUIT + ". In the retained runs it paired the same self-test numbers and outputs, showed the same forty switches and played the same games as eightbll: from the ball leaving the outhole on, the same outputs, lamp changes and display values at every step, apart from one 32 ms flash of lamp 52 that only eightbll made. During the coin and credit presses before that, some lamps flash on one set and not on the other."
		 )},
		{"id": "eightblc", "clone_of": "eightbll", "description": "Eight Ball (Free Play+)", "year": "2018", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "A later free-play firmware in the stock two 2 KiB sockets (EightBall_U2.2716 and System-17_U6.2716). " + SHARED_CIRCUIT + ". This ROM set was not available to run, so nothing beyond the loader and the shared board is claimed for it; its use of the option switches the manual leaves without a function (S14, S15, S29) is unexamined."},
	]


def excerpt_entries(source_id: str) -> list[dict]:
	seed = json.loads(EXCERPT_SEED_PATH.read_text(encoding="utf-8"))
	entries = []
	for item in seed["excerpts"]:
		if item["source"] != source_id:
			continue
		path = ROOT / EXCERPT_DIR / f"{item['name']}.md"
		entry = {
			"id": f"excerpt.eight-ball.{item['name']}",
			"locator": item["locator"],
			"path": f"{EXCERPT_DIR}/{item['name']}.md",
			"sha256": file_sha256(path),
			"method": item.get("method", "manual"),
			"transcribed_by": item.get("transcribed_by", "curator, read from the rendered page"),
			"reviewed": True,
		}
		if item.get("image_derivation"):
			entry["image"] = f"{EXCERPT_DIR}/{item['name']}.webp"
			entry["image_sha256"] = file_sha256(ROOT / EXCERPT_DIR / f"{item['name']}.webp")
			entry["image_derivation"] = item["image_derivation"]
		entries.append(entry)
	return entries


IPDB_DIRECTORY = "external:pinmame-manuals/by-machine/bally.eight-ball.1977/ipdb-760/"
WAYBACK = "Fetched through the Wayback Machine, since IPDB does not serve unattended clients."
MANUAL_FILE = "Bally_1977_Eight_Ball_Installation_and_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf"
SCHEMATICS_FILE = "Bally_1977_Eight_Ball_Schematic_Diagram_paginated_but_not_split_into_halves.pdf"
BULLETIN_FILE = "Bally_1977_Eight_Ball_Service_Bulletin_Schematic_Errors_October_1_1977.pdf"


def ipdb_document(source_id: str, name: str, sha256: str, size: str, locator: str) -> dict:
	return {
		"id": source_id, "kind": "manual", "uri": IPDB_DIRECTORY + name, "sha256": sha256, "original_filename": name, "source_id": "ipdb.760", "acquired_at": DOCUMENTS_ACQUIRED_AT,
		"rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed",
		"locator": f"{locator} IPDB file {name}, {size} bytes, https://www.ipdb.org/files/760/{name}. {WAYBACK}",
		"license": "NOASSERTION", "attribution": "Bally Manufacturing Corporation; hosted by IPDB", "excerpts": excerpt_entries(source_id),
	}


GALLERY_URI = "https://pinside.com/pinball/machine/eight-ball/gallery"
GALLERY_ACQUIRED_AT = "2026-12-23T15:30:42Z"
TOPIC_URI = "https://pinside.com/pinball/forum/topic/bally-eight-ball-restoration"
TOPIC_ACQUIRED_AT = "2026-12-23T16:05:13Z"
PHOTO_DIR = "by-machine/bally.eight-ball.1977"


def photo_source(source_id: str, uri: str, acquired: str, path: str, sha256: str, locator: str, attribution: str) -> dict:
	return {
		"id": source_id, "kind": "human_review", "uri": uri, "acquired_at": acquired, "sha256": sha256, "original_filename": path.rsplit("/", 1)[-1],
		"locator": f"{locator} Retained as external:pinmame-manuals/{path}.",
		"license": "NOASSERTION", "attribution": attribution, "rights": "Rights not asserted; the retained copy is kept locally for curation",
	}


def photo_sources() -> list[dict]:
	"""The photographs the register measures, then those that show which part stands at which opening."""
	contributor, restorer = "Pinside gallery contributor", "Pinside forum contributor LWB250"
	gallery, topic = (contributor, GALLERY_URI, GALLERY_ACQUIRED_AT), (restorer, TOPIC_URI, TOPIC_ACQUIRED_AT)
	origin = {key: gallery if key in BARE_PAGES else topic for key in PHOTO_SEED["page_order"]} | {"ipdb-lit-9": ("Kevin Wayte, via the Internet Pinball Database", "https://www.ipdb.org/images/760/image-9.jpg", "2026-12-23T14:16:18Z")}
	return [
		*(photo_source(
			PHOTO_SOURCES[key], *origin[key][1:], page["image"]["path"], page["image"]["sha256"],
			f"{page['locator']}, {page['image']['width']}x{page['image']['height']}. The pixel reads and the fit are in tools/seeds/bally/eight-ball-1977-photo-register.json.", origin[key][0],
		) for key, page in ((key, PHOTO_SEED["pages"][key]) for key in PHOTO_SEED["page_order"])),
		photo_source(S_WIRED, GALLERY_URI, GALLERY_ACQUIRED_AT, f"{PHOTO_DIR}/pinside-gallery/gallery-00.jpg", "e8e4215ba4f5e4026777168e2e22b1e82d1391b4ae01131c3ebdd1cfdbb3df04",
			"Pinside gallery photo SWAP 2, 480x640: a wired underside on a stand, seen from the player's left. It shows the left slingshot's two leaf-switch stacks over the inner holes, its general illumination sockets in the outer ones, the lamp sockets over their openings, the credit lamp's socket at the front and an empty round hole beside the spinner arrow's socket.", contributor),
		photo_source(S_BUMPER, TOPIC_URI, "2026-12-23T16:06:23Z", f"{PHOTO_DIR}/pinside-topic/img-7963.jpg", "c01ac884a422076fa4b74a8bdc21ff3b4d80a2f96f2640042d92653f97daed50",
			"Pinside topic Bally Eight Ball Restoration, post 8949113, photo IMG_7963, 2048x1536: parts of the thumper bumpers off the playfield, one body with its lamp socket hanging out of it on two blue leads.", restorer),
		photo_source(S_APRON, GALLERY_URI, GALLERY_ACQUIRED_AT, f"{PHOTO_DIR}/pinside-gallery/gallery-50.jpg", "7504eb7d6a21e8ed1115c096827b11b2b748df28f4cdcbeb0e14f641cff49bd7",
			"Pinside gallery photo IMG_8134, 2048x1365: the front left corner of a complete machine from above with the apron off. It shows the side return kicker bolted on top of the board over the horizontal slot, its plunger pointing up the lane, the tube in the credit lamp's hole and the outhole kicker.", contributor),
		photo_source(S_WIRED_IPDB, "https://www.ipdb.org/images/760/image-C32.jpg", "2026-12-23T14:17:15Z", f"{PHOTO_DIR}/ipdb-760/image-C32.jpg", "988f4a6dec825ba24616a404a00e38cd6a97c6918a041a5bd77f5a3a08641202",
			"IPDB 760 image 34351, \"Eight Ball Under Playfield\", 1024x1365: the wired underside with the playfield raised, front at the top. It shows the two leaf-switch stacks of both slingshots and the lower lamp sockets.", "Vic Camp, via the Internet Pinball Database"),
	]


def sources() -> list[dict]:
	return [
		{"id": S_CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": "PinmameGetGames entries eightbll, eightblo, eightblb and eightblc (the last three clones of eightbll); acquired_at is the pinned revision's commit time", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": (
			 "src/wpc/by35games.c lines 17-21 (the dispBy6 layout) and 131-167 (the four Eight Ball drivers: INITGAME GEN_BY17, dispBy6, FLIP_SW(FLIP_L), no sound board, GAME_USES_CHIMES, their ROM sets, and the tilt exploit comment); src/wpc/driver.c lines 159-162 (their date comments); "
			 "src/wpc/by35.h (BY17_ROMSTARTx88 and BY35_ROMSTARTx00, the two address maps); src/wpc/by35.c lines 224-227 (the option-switch banks), 477-481 (switch -6 drives the CPU NMI line, the LISY build reading S33 for it, and switch -5 is passed to sndbrd_0_diag) and 593-596 (the BY17 hardware flags); "
			 "src/wpc/sndbrd.c lines 81-85 (sndbrd_diag calls a board's handler only when there is one); "
			 "src/wpc/core.c lines 1793-1870 (core_updateSw: the flipper column and the synthetic flipper outputs), 2832-2838 (flipMask) and 2208 (core_swSeq2m: public = matrix index - 7); "
			 "src/wpc/core.h lines 332 (CORE_FLIPPERSWCOL) and 351-358 (the eight flipper-column bits). acquired_at is the pinned revision's commit time"
		 ),
		 "license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
		 "rights": "The pinned LICENSE puts files whose first line reads \"// license:BSD-3-Clause\" under the 3-Clause BSD License and leaves every other file under the inherited old MAME license."},
		{"id": S_PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by17.json", "revision": PROFILE_REVISION, "acquired_at": PROFILE_COMMITTED_AT,
		 "locator": "Controller profile pinmame.by17 as last changed at the revision given: public ranges for switches (-7..-5, 1..48, 81..88), option switches 1..32, solenoids 1..15, 17..20 and 45..48, and lamps; momentary address = selector + 1, continuous outputs at 17-20, the synthetic flipper pairs 45/46 and 47/48",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors"},
		{"id": S_IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=760", "acquired_at": DOCUMENTS_ACQUIRED_AT, "sha256": IPDB_PAGE_SHA, "original_filename": "ipdb-760-machine-page.html",
		 "locator": "IPDB machine id 760: Eight Ball, Bally Manufacturing Corporation, project date January 17, 1977, manufactured September 1977, model number 1118-E, MPU Bally AS-2518-17, 20,230 units. Retained as the Wayback Machine capture of 2025-11-29 (54,371 bytes).",
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database", "rights": "Rights not asserted; the retained copy is kept locally for curation", "excerpts": excerpt_entries(S_IPDB)},
		ipdb_document(S_MANUAL, MANUAL_FILE, MANUAL_SHA, "2,110,615",
			"42-page scan of Bally's game #1118-E Eight Ball installation and general game operation instructions. PDF pages 5-8: installation, operation, bookkeeping, features and scoring; 9-12: game adjustments; 13: Figure II parts lists; 17-18: self diagnostic tests; "
			"21: solenoid and switch identification; 22: Figure V switch and solenoid locations; 23-24: assembly adjustments and parts list."),
		ipdb_document(S_SCHEMATICS, SCHEMATICS_FILE, SCHEMATICS_SHA, "11,318,546",
			"9-page scan of the Eight Ball schematics. PDF page 2: A5 lamp driver W-1182-3c; 3: A3 solenoid driver and voltage regulator W-1183-3c; 6: back box diagram, 7: playfield diagram and 8: cabinet wiring, the three sheets of W-1186-3c."),
		ipdb_document(S_BULLETIN, BULLETIN_FILE, BULLETIN_SHA, "82,589",
			"Bally service bulletin No. 1118-E, \"Schematic Errors\", October 1, 1977, three pages: corrections to the Eight Ball schematics and the 1 A slow-blow fuse added to the playfield coil line from game serial #1907."),
		{"id": S_LIBRARY, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/bally/eight-ball-1977/library/Bally.vbs", "sha256": BALLY_VBS_SHA, "acquired_at": TABLE_ACQUIRED_AT,
		 "locator": f"Bally.vbs and core.vbs (SHA-256 {CORE_VBS_SHA}), the VPinMAME libraries the table loads, copied from the local VPinMAME scripts folder: cabinet-switch constants, flipper key handlers and the flipper solenoid constants.",
		 "license": "NOASSERTION", "attribution": "VPinMAME contributors", "excerpts": excerpt_entries(S_LIBRARY)},
		{"id": S_SCRIPT, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{SCRIPT_REVISION}/Eight%20Ball%20%28Bally%201977%29%20v600.vbs",
		 "revision": SCRIPT_REVISION, "sha256": SCRIPT_SHA, "known_working": True, "acquired_at": SCRIPT_COMMITTED_AT,
		 "locator": "Eight Ball (Bally 1977) v600.vbs (973 lines), JPSalas's 2022 VPX table script, version 6.0.0: cGameName eightbll, SolCallback and flipper callbacks, the outhole ball stack, switch handlers and the lamp routine. acquired_at is the pinned corpus revision's commit time. It is another table's script than the retained table's, whose geometry gives the coordinates.",
		 "license": "NOASSERTION", "attribution": "JPSalas and vpxtable_scripts contributors", "excerpts": excerpt_entries(S_SCRIPT)},
		{"id": S_TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/eight-ball-1977/source/Eight Ball  new plastics (Bally 1977).vpx",
		 "sha256": SEED["table_sha256"], "original_filename": "Eight Ball  new plastics (Bally 1977).vpx", "known_working": True, "acquired_at": TABLE_ACQUIRED_AT,
		 "locator": (
			 f"32assassin's table, version 1.0, copied from the local table library; vpxtool git:v0.33.3 extraction, canonical manifest {SEED['extraction_manifest_sha256']}. "
			 f"Playfield bounds left=0 top=0 right={BOUNDS['right']:g} bottom={BOUNDS['bottom']:g}, so normalized coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g}. "
			 "Switch positions are the objects its script binds, coil positions the parts the coils drive, and the lights its Set Lights lines bind, which check the measured lamp positions, frozen in tools/seeds/bally/eight-ball-1977-spatial.json; acquired_at is when the copy was retained."
		 ),
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "32assassin", "excerpts": excerpt_entries(S_TABLE)},
		{"id": S_CALLOUTS, "kind": "human_review", "uri": "internal:tools/seeds/bally/eight-ball-1977-callouts.json", "sha256": file_sha256(CALLOUT_SEED_PATH), "acquired_at": CALLOUTS_ACQUIRED_AT,
		 "locator": (
			 "2026-12-23 callout check of the manual's Figure V (PDF 22, printed 18), switch circles and solenoid squares checked as two pages of one render: every number transcribed independently on gridded tiles of the retained render, per-page control and callout fits; "
			 "a table placement whose own callout lands within 0.07 normalized under both fits is validated (tools/drawing_callouts.py). Reads and overlays are retained under review-artifacts with a pinned manifest; acquired_at is when that manifest was written."
		 ),
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors", "rights": "NOASSERTION"},
		*photo_sources(),
		{"id": S_FREE_PLAY_NOTE, "kind": "human_review", "uri": "external:rom-archive/eightblb.zip/info.txt", "sha256": "0eaa1a58ec17117f420e1e0757daa068ff786ebcbab889ceff62598ee973ad0c", "original_filename": "info.txt", "acquired_at": "2026-12-23T17:19:34Z",
		 "locator": "Member info.txt of the eightblb ROM archive, SHA-256 9f9bd645b8bb34d22326eb12dc6919df7b671d2947ca07b961e469cd91068bb6: the installation notes for the free play U6", "license": "NOASSERTION", "attribution": "Oliver, author of the eightblb ROM set", "rights": "Rights not asserted; the archive is user-supplied and stays outside the repository", "excerpts": excerpt_entries(S_FREE_PLAY_NOTE)},
		{"id": S_OPTIONS, "kind": "rom_static_analysis", "uri": "internal:tools/seeds/bally/eight-ball-1977-option-switch-reads.json", "revision": PINMAME_REVISION, "sha256": file_sha256(OPTION_SEED_PATH), "acquired_at": OPTIONS_ACQUIRED_AT,
		 "locator": (
			 "tools/eight_ball_option_switches.py over the eightbll and eightblb ROM archives, whose SHA-256 and member CRC32 it checks: every load of the four RAM bytes the start-up copies the option-switch banks into, with the bits the program keeps, and the bounds of every indexed read on every path from the vectors, none of which reaches those bytes after the copy. "
			 "Both sets test every switch except S14, S15 and S29. acquired_at is when the result was generated."
		 ),
		 "license": "NOASSERTION", "attribution": "Local analysis of the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": S_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": RUNTIME_MANIFEST_AT,
		 "locator": "Pinned LibPinMAME harness runs from empty NVRAM: the solenoid test paired with its displayed numbers and the switch test over all forty-eight matrix addresses on eightbll and eightblb, one- and two-player games and a tilt probe on both, and game-end, four-player, extra-ball and super-bonus games on eightbll. Raw runs, scenarios and hashes are listed in the summary; acquired_at is the time its retained run manifest was written.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
	]

# ----------------------------------------------------------------------------------------------
# Callout decisions, definition, report
# ----------------------------------------------------------------------------------------------

FLIPPER_CONTROLS = {"device.left-flipper.effect": "LeftFlipper", "device.right-flipper.effect": "RightFlipper"}
FLIPPER_PAGE = "figure-v-solenoids"

def control_offsets(seed: dict, page: str) -> dict[str, float]:
	controls = seed["pages"][page]["controls"]
	offsets = drawing_callouts.leave_one_out([(tuple(c["pixel"]), tuple(c["xy"])) for c in controls])
	return {c["object"]: offset for c, offset in zip(controls, offsets)}


def placed_devices(definition: dict):
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			for item in (device.get("spatial") or {}).get("placements") or []:
				yield device, item


def decide_flippers(definition: dict, seed: dict) -> None:
	"""Validate each flipper coil by its drawn pivot's own leave-one-out offset as a control: Figure V prints no number for a flipper."""
	limit = seed["limit"]
	offsets = control_offsets(seed, FLIPPER_PAGE)
	for device, item in placed_devices(definition):
		obj = FLIPPER_CONTROLS.get(item["id"])
		if obj is None:
			continue
		control = next(c for c in seed["pages"][FLIPPER_PAGE]["controls"] if c["object"] == obj)
		if tuple(control["xy"]) != (item["x"], item["y"]) or offsets[obj] > limit:
			continue
		device["physical"]["notes"] += (
			f" Figure V numbers no flipper; the drawn flipper pivot is a control of the drawing fit, and the fit on the other four controls puts it {offsets[obj]:.3f} normalized from the table's {obj} pivot, within the {limit} limit."
		)
		item["provenance"]["status"] = "validated"
		item["provenance"]["source_refs"].append(S_CALLOUTS)


def insert_agreement(definition: dict) -> dict:
	"""How the measured lamp placements compare with the inserts drawn on Figure V and photographed on another bare playfield.

	Each view is evaluated like a callout page over its own controls. The result is reported and decides nothing: the photo register does.
	"""
	seed = json.loads(INSERT_SEED_PATH.read_text(encoding="utf-8"))
	points = drawing_callouts.placements_of(definition)
	result = {}
	for key, view in sorted(seed["views"].items()):
		page_seed = {"format": drawing_callouts.FORMAT, "pages": {key: view}, "checks": {pid: {"label": label, "page": key} for pid, label in view["checks"].items()}}
		decisions = drawing_callouts.evaluate(page_seed, points, seed["limit"])
		offsets = {pid: max(d["control_offset"], d["callout_offset"]) for pid, d in decisions["placements"].items() if d["read"] is not None}
		agreeing = {pid: value for pid, value in offsets.items() if decisions["placements"][pid]["agrees"]}
		result[key] = {
			"locator": view["locator"], "image": view["image"], "checked": len(decisions["placements"]), "agreeing": len(agreeing), "worst_agreeing_offset": max(agreeing.values()),
			"disagreeing": {pid: offsets.get(pid) for pid, d in sorted(decisions["placements"].items()) if not d["agrees"]},
		}
	return result


def unvalidated_placements(definition: dict) -> list[str]:
	return sorted(item["id"] for _, item in placed_devices(definition) if item["provenance"]["status"] != "validated")


def build_definition() -> dict:
	definition = _build_definition()
	seed = json.loads(CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
	drawing_callouts.apply_to_definition(definition, seed, S_CALLOUTS)
	decide_flippers(definition, seed)
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			spatial = device["spatial"]
			if spatial["status"] != "not_applicable":
				spatial["status"] = "validated" if all(p["provenance"]["status"] == "validated" for p in spatial["placements"]) else "observed"
	if unvalidated_placements(definition):
		definition["coverage"].update(status="partial", missing=["spatial_placement"])
		definition["coverage"]["dimensions"]["spatial_placement"] = "observed"
		definition["knowledge"]["status"] = "partial"
	return definition


def conflicts() -> list[dict]:
	return [{
		"id": "conflict.lamp-11-playfield-proxy",
		"path": "outputs[binding.group=pinmame.output.lamp,device=11]",
		"description": (
			"The back box sheet puts SHOOT AGAIN (public 11, A5J2-21) in the A1 insert, one lamp on the line, and no playfield sheet carries it. The retained table's script binds public 11 to light L11, which the table draws under the bank shot rollover button on the playfield. "
			"Resolution path: none is needed for a recreation; a photograph of a wired underside at the rollover button would show whether any socket hangs there."
		),
		"source_refs": [S_SCHEMATICS, S_TABLE],
		"status": "ignored",
		"rationale": "The sheets settle where the lamp is and both sources agree on the public address, so the lamp stays a back box lamp and the table's light is a proxy that gives no placement.",
	}]


def _build_definition() -> dict:
	return {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Eight Ball", "manufacturer": "Bally", "year": 1977, "kind": "physical_pinball",
			"ipdb_id": 760, "opdb_id": "GrN7J-MJ78q",
			"playfield": {"width": BOUNDS["right"], "height": BOUNDS["bottom"], "units": "vpx", "provenance": prov("validated", S_TABLE)},
		},
		"coverage": {
			"status": "author_ready",
			"missing": [],
			"dimensions": {
				"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated",
				"mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "display_inventory": "validated",
				"spatial_placement": "validated",
			},
		},
		"controller": {"platform": "pinmame.by17", "hardware_generation": "0x200000", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": all_inputs(),
		"outputs": all_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": sources(),
		"knowledge": {"path": "knowledge/bally/eight-ball-1977.md", "status": "complete"},
		"conflicts": conflicts(),
	}


def build_report(definition: dict) -> tuple[dict, str]:
	seed = json.loads(CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"])
	by_status: dict[str, int] = {}
	for _, item in placed_devices(definition):
		by_status[item["provenance"]["status"]] = by_status.get(item["provenance"]["status"], 0) + 1
	not_applicable_counts: dict[str, int] = {}
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			if device["spatial"]["status"] == "not_applicable":
				reason = device["spatial"]["reason"]
				not_applicable_counts[reason] = not_applicable_counts.get(reason, 0) + 1
	unvalidated = unvalidated_placements(definition)
	status = definition["coverage"]["status"]
	positions = REGISTER["positions"]
	lamps = [key for key in positions if key.startswith("lamp.")]
	sockets = [key for key in positions if key.startswith("gi.")]
	largest = max(max(item["check_offsets"]) for item in positions.values())
	summary = drawing_callouts.summary(seed, decisions, "tools/seeds/bally/eight-ball-1977-callouts.json", file_sha256(CALLOUT_SEED_PATH))
	agreement = insert_agreement(definition)
	drawing, photo = agreement["figure-v-inserts"], agreement["bare-playfield-photograph"]
	controls = control_offsets(seed, FLIPPER_PAGE)
	report = {
		"format": "pinmame-spatial-audit" if status == "author_ready" else "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view", "y": "0=rear/backglass end, 1=apron end in player view"},
		"coverage": {"status": status, "missing": definition["coverage"]["missing"]},
		"definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
		"transformation": SEED["transformation"] + " Objects are frozen in tools/seeds/bally/eight-ball-1977-spatial.json.",
		"source_hashes": {
			"vpx_table_sha256": SEED["table_sha256"],
			"extraction_manifest_sha256": SEED["extraction_manifest_sha256"],
			"spatial_seed_sha256": file_sha256(SPATIAL_SEED_PATH),
			"callout_seed_sha256": file_sha256(CALLOUT_SEED_PATH),
			"insert_check_seed_sha256": file_sha256(INSERT_SEED_PATH),
			"photo_register_seed_sha256": file_sha256(PHOTO_SEED_PATH),
			"manual_sha256": MANUAL_SHA,
			"schematics_sha256": SCHEMATICS_SHA,
			"script_sha256": SCRIPT_SHA,
		},
		"retained_evidence": {
			"vpx_table": "external:pinmame-vpx-sources/bally/eight-ball-1977/source/Eight Ball  new plastics (Bally 1977).vpx",
			"extraction_manifest": "external:pinmame-vpx-sources/bally/eight-ball-1977/extracted-vpxtool/manifest.json",
			"extraction_inventory": SEED["extraction_inventory"],
			"callout_artifacts_manifest": "external:pinmame-review-artifacts/eight-ball-1977/callout-check/manifest.json",
			"photo_artifacts_manifest": "external:pinmame-review-artifacts/eight-ball-1977/photo-check/manifest.json",
			"photo_register_artifacts_manifest": "external:pinmame-review-artifacts/eight-ball-1977/photo-register/manifest.json",
			"callout_render": "external:pinmame-manuals/by-machine/bally.eight-ball.1977/callout-renders/figure-v-pdf-22.png",
		},
		"placement_status_counts": dict(sorted(by_status.items())),
		"not_applicable_counts": dict(sorted(not_applicable_counts.items())),
		"callout_check": summary | {"excluded": seed["excluded_checks"]},
		"insert_check": agreement,
		"photo_register": {
			"rule": (
				f"Each photograph is fitted to the table frame with a least-squares homography over at least six controls. A position is accepted only when every independent check of it, a second photograph or the table's object, lies within {PHOTO_SEED['limit']} normalized; "
				"generation fails otherwise. No measured position is a control on the page that measures it. "
				f"The four corners of the board, read on both bare photographs, enclose everything measured on them; a measurement or a check read outside the convex hull of its page's controls by more than the page's own largest residual is refused. "
				"Under seen_on stand the reads of a socket on a stripped-playfield photograph that lie outside that photograph's controls: they show what the hole holds and check no coordinate."
			),
			"limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "retained_artifacts": PHOTO_SEED["retained_artifacts"], "pages": REGISTER["pages"], "positions": positions, "seen_on": {key: item["seen_on"] for key, item in sorted(PHOTO_SEED["positions"].items()) if "seen_on" in item},
		},
		"projection_disclosures": [
			{"devices": [coil_id(12), coil_id(14)], "class": "each slingshot coil placed at the centroid of the table's slingshot wall, the assembly it kicks from; the coil hangs under it"},
			{"devices": [sid(8), coil_id(7)], "class": "one assembly: the outhole switch and its kicker share the outhole's point"},
			{"devices": [sid(38), sid(39), sid(40), coil_id(9), coil_id(10), coil_id(11)], "class": "the coil and the skirt switch of one thumper bumper share its centre"},
			{"devices": ["gi.general-illumination"], "class": "the socket of each thumper bumper placed at the bumper's centre, which its body holds; every other socket is placed at the centre of its hole; in the larger hole at the rear right corner the socket itself stands about 0.015 to the right of that centre"},
			{"devices": [coil_id(8)], "class": "the side return kicker placed at the slot under it, measured on the photographs, which is where the coil stands; its plunger meets the ball about 0.06 farther up the lane"},
		],
		"unplaced_physical_devices": [],
		"unvalidated_placements": unvalidated,
		"promotion_decision": (
			"Author ready: every playfield device has a validated placement, from the photo register or from a table object that the manual's Figure V confirms, and no authoring question is open."
			if status == "author_ready" else "Not promotable: the placements listed as unvalidated have no confirming evidence."
		),
	}
	rear_bulbs = max(
		offset for key in GI_SOCKETS for check, offset in zip(PHOTO_SEED["positions"][key]["checks"], positions[key]["check_offsets"], strict=True) if check.get("page") == "ipdb-lit-9"
	)
	page_rows = [f"| `{key}` | {PHOTO_SEED['pages'][key]['locator']} | {page['controls']} | {page['residual_max']} | {page['leave_one_out_max']} |" for key, page in REGISTER["pages"].items()]
	lines = [
		"# Eight Ball (Bally 1977) spatial audit",
		"",
		f"Coverage: **{status}**. {report['promotion_decision']}",
		"",
		f"The coordinate source is the retained `Eight Ball  new plastics (Bally 1977).vpx` (32assassin, version 1.0) at SHA-256 `{SEED['table_sha256']}`, bounds `left=0 top=0 right={BOUNDS['right']:g} bottom={BOUNDS['bottom']:g}`, "
		f"so table coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g} rounded to six places; measured ones carry three. It was extracted with vpxtool into `extracted-vpxtool` ({SEED['extraction_inventory']['files']:,} files, {SEED['extraction_inventory']['bytes']:,} bytes), "
		f"whose `manifest.json` has the canonical digest `{SEED['extraction_manifest_sha256']}`.",
		"",
		f"Placements by status: {', '.join(f'{count} {status}' for status, count in sorted(by_status.items()))}. Cabinet, back box, option-switch, virtual and unused devices carry controlled `not_applicable` records "
		f"({', '.join(f'{count} {reason}' for reason, count in sorted(not_applicable_counts.items()))}).",
		"",
		"## Evidence decisions",
		"",
		"- Switch placements are the objects the table's script binds. The three contacts of switch 1 have one placement each. Coil placements are the parts the coils drive: the outhole kicker on the Drain kicker (the scripts serve the ball from BallRelease instead), "
		"the bumper coils on their bumpers, the slingshot coils on their slingshot walls and the flipper coils on the flipper pivots. The slingshot switches and the side return kicker are measured instead.",
		f"- Both are checked against the manual's Figure V with `tools/drawing_callouts.py`: {summary['validated']} of {summary['checked']} checked placements land within {decisions['limit']} normalized of their own callout under both the control fit "
		"(three bumper rings and two flipper pivots) and the leave-one-out callout fit. Figure V prints switch numbers in circles and solenoid self-test numbers in squares, so the two were read by separate readers and are checked as two pages of one render.",
		f"- Figure V numbers no flipper. The flipper pivots are controls of the solenoid page, and each flipper coil is validated by its own leave-one-out offset ({controls['LeftFlipper']:.3f} left, {controls['RightFlipper']:.3f} right).",
		"- The two scripts name the bumpers differently: the known-working script's Bumper1 pulses 38, the retained table's Bumper1 pulses 40. Positions come from the retained table, whose own binding puts 40 on the left, 39 on the right and 38 at the bottom, as Figure V does.",
		"",
		"## Positions measured on photographs",
		"",
		"The table draws its lamps as inserts without bulbs, and neither the manual nor the table separates a slingshot's two contacts. Neither names the general illumination sockets, though the table draws most of them. All were read on photographs of the bare playfield, from below and from above, by independent readers who saw no table or definition data. "
		"Below, every lamp has its own opening through the wood; above, its insert carries the printed number or value that names it. The table's lights check both. "
		"Both photographs are fitted to the table's lane switches and bumpers and to the four corners of the board, so every measured point lies inside its controls. Three photographs of a stripped playfield, with the sockets and switches still fitted, show what stands in each hole, and a photograph of an assembled machine with its plastics off and its bulbs lit, fitted to 36 printed inserts and the four rear holes, shows the four rear bulbs in place.",
		"",
		"| Page | Photograph | Controls | Largest residual | Largest leave-one-out |",
		"| --- | --- | ---: | ---: | ---: |",
		*page_rows,
		"",
		f"{len(positions)} positions come from this register: {len(lamps)} lamp openings, {len(sockets)} general illumination sockets, both contacts of each slingshot, the side return kicker and, as a check on the table's pivots, the two flipper shafts. The largest offset of any check is {largest} against a limit of {PHOTO_SEED['limit']} normalized; generation fails beyond it. "
		"Every measurement and every photographed check lies inside the convex hull of its page's controls, or no farther out than the page's largest residual. "
		f"{sum('seen_on' in item for item in PHOTO_SEED['positions'].values())} sockets are also seen on a stripped-playfield photograph beyond that photograph's controls; those sightings show what the hole holds and check no coordinate.",
		"",
		f"- General illumination: the stripped playfield shows a lamp socket in {len(sockets)} holes and switch blades in the others of that size. The socket in the rear end of the 8-ball target's slot is not in the table, and the table's four rear corner bulbs stand 0.03 to 0.06 from the holes, so neither checks those; the lit machine's bulbs stand within {rear_bulbs} of the four rear placements. In the large hole at the rear right corner the stripped playfield's empty socket leans about 0.015 to the right. "
		f"The hole at ({OPEN_HOLE[0]:.3f}, {OPEN_HOLE[1]:.3f}) holds no socket: a wired underside shows it empty, and on the stripped playfield a loose bulb lies in it. The three thumper bumpers hold one socket each, placed at their centres.",
		"- Photographs of two wired undersides show what hangs over the openings: lamp sockets over the insert openings, two leaf-switch stacks over the inner holes of each slingshot, general illumination sockets in the outer ones, and the credit lamp's socket in the round hole at the front left.",
		"- The side return kicker is placed at the slot it is bolted over, as a photograph of the front left corner with the apron off shows. Its plunger meets the ball about 0.06 farther up the lane, where the table's KickBack object ends its stroke.",
		f"- As a further check that decides nothing, the lamp positions were compared with the inserts on two other views. On Figure V {drawing['agreeing']} of {drawing['checked']} agree, the worst {drawing['worst_agreeing_offset']:.3f} away; "
		f"on a photograph of another bare playfield (IPDB image 39) {photo['agreeing']} of {photo['checked']} agree, the worst {photo['worst_agreeing_offset']:.3f} away. The one that disagrees with Figure V is the credit indicator (59). Its socket hole is measured on both bare photographs, but the drawing's circle stands about 0.1 to its left, and a coarse fit of an assembled playfield (IPDB image 34, leave-one-out up to 0.045) puts the window in the apron about 0.06 to its right. The placement is the socket; what Figure V's circle marks stays open.",
		"",
		"## Objects not used",
		"",
		"The table excerpt `evidence/excerpts/bally.eight-ball.1977/vpx-table.md` lists them: the BallRelease kicker, the gates, the general illumination lights, which check the sockets and place none, the display lights, and light L11, which the table puts under the rollover button for the back box SHOOT AGAIN lamp.",
		"",
		*(["## Unvalidated placements", "", *(f"- `{item}`" for item in unvalidated), ""] if unvalidated else []),
	]
	return report, chr(10).join(lines)


def build_knowledge() -> str:
	return KNOWLEDGE_SOURCE_PATH.read_text(encoding="utf-8")


def shown(path: Path) -> str:
	"""A path for the console: repository-relative when it lies inside the repository."""
	try:
		return path.resolve().relative_to(ROOT.resolve()).as_posix()
	except ValueError:
		return str(path)


def inside(path: Path, directory: Path) -> bool:
	try:
		path.resolve().relative_to(directory.resolve())
	except ValueError:
		return False
	return True


def author_ready_refusal(status: str, explicit: Path | None, target: Path, definition: bytes, writing: bool, others: tuple[tuple[str, Path], ...] = ()) -> str | None:
	"""Why this run must not touch the author-ready tree, or None.

	Checked before anything is written or removed. A build that is not author ready never replaces,
	removes or shadows an author-ready definition: demoting one is a reviewed change, never a side
	effect of regeneration. An explicit ``--definition`` exists for test copies and may never point
	into ``machines/author-ready/``, and neither may the knowledge note or either report. Even an author-ready build refuses to overwrite an author-ready
	definition whose bytes differ from what it would write.
	"""
	if status != "author_ready" and AUTHOR_READY_PATH.exists():
		return (
			f"refusing: this build is {status}, but an author-ready definition exists at {shown(AUTHOR_READY_PATH)}; "
			"demote it through a reviewed change instead of regenerating over it"
		)
	if explicit is not None and inside(explicit, AUTHOR_READY_DIR):
		return f"refusing: --definition {shown(explicit)} points into {shown(AUTHOR_READY_DIR)}; use a copy outside the author-ready tree"
	for option, path in others:
		if inside(path, AUTHOR_READY_DIR):
			return f"refusing: {option} {shown(path)} points into {shown(AUTHOR_READY_DIR)}; it never writes into the author-ready tree"
	if writing and status == "author_ready" and target.exists() and target.read_bytes() != definition:
		return f"refusing to overwrite a changed author-ready definition: {shown(target)}"
	return None


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--definition", type=Path, default=None, help="definition path to check or write instead of the one its coverage status names (tests use a copy)")
	parser.add_argument("--knowledge", type=Path, default=KNOWLEDGE_PATH)
	parser.add_argument("--report-json", type=Path, default=REPORT_JSON_PATH)
	parser.add_argument("--report-md", type=Path, default=REPORT_MD_PATH)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="fail on drift; never write")
	mode.add_argument("--regenerate", action="store_true", help="rewrite the artifacts")
	args = parser.parse_args()
	built = build_definition()
	status = built["coverage"]["status"]
	named = AUTHOR_READY_PATH if status == "author_ready" else PARTIAL_PATH
	target = args.definition or named
	errors = validate_machine(built, ROOT)
	if errors:
		print("refusing: the definition fails the completeness validator: " + "; ".join(errors[:8]), file=sys.stderr)
		return 2
	definition = canonical_bytes(built)
	others = (("--knowledge", args.knowledge), ("--report-json", args.report_json), ("--report-md", args.report_md))
	refusal = author_ready_refusal(status, args.definition, target, definition, writing=args.regenerate, others=others)
	if refusal:
		print(refusal, file=sys.stderr)
		return 2
	note = build_knowledge().encode("utf-8")
	report, report_md = build_report(built)
	outputs = ((target, definition), (args.knowledge, note), (args.report_json, canonical_bytes(report)), (args.report_md, report_md.encode("utf-8")))
	# Only a promotion retires the other status's file, and only the partial one: nothing here ever removes an author-ready definition.
	stale = PARTIAL_PATH if status == "author_ready" and args.definition is None else None
	if args.check:
		drifted = stale is not None and stale.exists()
		if drifted:
			print(f"stale partial definition beside the author-ready one: {stale}", file=sys.stderr)
		for path, want in outputs:
			if not path.exists() or path.read_bytes() != want:
				print(f"canonical content mismatch: {path}", file=sys.stderr)
				drifted = True
		if drifted:
			return 1
		print("Eight Ball definition, knowledge note and spatial report match the deterministic curator.")
		return 0
	# Each file is replaced whole, and the definition goes after its companions. Then the partial one it replaces is retired.
	for path, want in (*outputs[1:], outputs[0]):
		write_bytes(path, want)
		print(f"wrote {shown(path)}")
	if stale is not None and stale.exists():
		stale.unlink()
		print(f"removed {shown(stale)}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
