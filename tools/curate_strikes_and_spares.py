#!/usr/bin/env python3
"""Deterministic curator for Bally Strikes and Spares (1978).

Regenerates the definition, its knowledge note and its spatial audit report from the tables below and
the pinned seeds, so the artifacts reproduce byte for byte and drift is detected. ``--check`` refuses
drift and never writes; ``--regenerate`` writes. Generation never reads the external evidence roots;
``tests/test_strikes_and_spares.py`` rechecks the seeds against them when they are present.
``--write-extraction-manifest`` and ``--verify-extraction`` write and check the canonical full-file
manifest of the retained table extraction under ``PINMAME_VPX_SOURCES_ROOT``.

The tables are the curated result of the evidence in the priority the runbook sets out: the ROM's own
self tests and gameplay for the public-address translation and runtime semantics, the factory manual
and schematics for construction, wiring and the printed identification numbers, the retained table for
runtime bindings and the coordinate frame, and pinned PinMAME for emulator topology. Three facts here
look like tidy-ups and are not:

- the printed solenoid numbers are self-test numbers, not public addresses (the ROM pairs them);
- the retained table pulses the three thumper bumper switches in a rotated order, and draws the "R" and
  "E" lights on each other's inserts; the manual, the ROM and the photographs decide both;
- the lamp positions are the sockets themselves, measured on photographs of the bare and the wired
  playfield, because the table draws its inserts as overlays that mark no socket.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import drawing_callouts  # noqa: E402
import playfield_register  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, write_bytes  # noqa: E402

MACHINE_ID = "bally.strikes-and-spares.1978"
SLUG = "strikes-and-spares-1978"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / f"{SLUG}.json"
AUTHOR_READY_DIR = ROOT / "machines" / "author-ready"
AUTHOR_READY_PATH = AUTHOR_READY_DIR / "bally" / f"{SLUG}.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / f"{SLUG}.md"
REPORT_JSON_PATH = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.json"
REPORT_MD_PATH = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.md"
SEEDS = ROOT / "tools" / "seeds" / "bally"
SPATIAL_SEED_PATH = SEEDS / f"{SLUG}-spatial.json"
PHOTO_SEED_PATH = SEEDS / f"{SLUG}-photo-register.json"
CALLOUT_SEED_PATH = SEEDS / f"{SLUG}-callouts.json"
EXCERPT_SEED_PATH = SEEDS / f"{SLUG}-excerpts.json"
LEGACY_ALIAS_SEED_PATH = SEEDS / f"{SLUG}-legacy-aliases.json"
KNOWLEDGE_SOURCE_PATH = SEEDS / f"{SLUG}-knowledge.md"
RUNTIME_SUMMARY = f"evidence/runtime/by17/{SLUG}-harness.json"
EXCERPT_DIR = f"evidence/excerpts/{MACHINE_ID}"
TABLE_NAME = "Strikes and Spares (Bally 1978)"
EXTRACTION_RELATIVE_PATH = Path("bally") / SLUG / TABLE_NAME
EXTRACTION_GAME = "stk_sprs"
EXTRACTION_FILE_COUNT = 791
EXTRACTION_BYTE_COUNT = 24560750

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PINMAME_COMMITTED_AT = "2026-10-25T20:16:49Z"
PROFILE_REVISION = "42ed3c7c2b42b622a5edc86f9b4e7b4ee6d122dd"
PROFILE_COMMITTED_AT = "2026-12-23T17:20:26Z"
CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
CORPUS_COMMITTED_AT = "2026-07-07T06:37:05Z"
CORPUS_SCRIPT_SHA = "b98dfc917b41aadd21ede94ef1ffae263d7974b944476c66dafca2e3153d829b"
EMBEDDED_SCRIPT_SHA = "86340251d983c43a63e92af4aec551fb2bfe10c71955cc9c122c3e104213f0d2"
MANUAL_SHA = "af37f37baadb105d337365049c55ccd0468ccb18a36375f352e3a64792a4461a"
SCHEMATIC_SHA = "65d78cc387a6075f59626be1671d0731192a6d9b9cb0fed014be90d498129393"
IPDB_PAGE_SHA = "6998f38e428fdbce84ea1a05000f51b1d1e95e477107e50054a502770324c038"
BALLY_VBS_SHA = "d3ff448412b07a97722f7c34ad36e4364955d09595c381133eb24eabfaf7c18c"
CORE_VBS_SHA = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"

S_CATALOG = "pinmame.catalog.46e1a01a0f73"
S_CORE = "pinmame.core.46e1a01a0f73"
S_PROFILE = "controller-profile.pinmame-by17"
S_IPDB = "ipdb.2406"
S_MANUAL = "manual.bally.strikes-and-spares.1978"
S_SCHEMATIC = "schematic.bally.strikes-and-spares.1978"
S_LIBRARY = "vpinmame-library.bally-vbs"
S_CORPUS = "vpx-script.strikes-and-spares.2-0"
S_TABLE_SCRIPT = "vpx-script.strikes-and-spares.1-1"
S_TABLE = "vpx-table.strikes-and-spares.1-1"
S_CALLOUTS = "drawing.strikes-and-spares.figure-v-callouts"
S_RUNTIME = "runtime.strikes-and-spares.harness"
PHOTO_SOURCES = {
	"pinside-underside-8": "photo.strikes-and-spares.underside-pinside",
	"pinside-underside-5": "photo.strikes-and-spares.second-underside-pinside",
}
S_BARE = "photo.strikes-and-spares.bare-apron-ipdb-25"
S_LIT = ("photo.strikes-and-spares.lit-playfield-pinside-49", "photo.strikes-and-spares.lit-playfield-pinside-51")

SEED = json.loads(SPATIAL_SEED_PATH.read_text(encoding="utf-8"))
OBJECTS = SEED["objects"]
BOUNDS = SEED["bounds"]
LEGACY = json.loads(LEGACY_ALIAS_SEED_PATH.read_text(encoding="utf-8"))["aliases"]
PHOTO_SEED = json.loads(PHOTO_SEED_PATH.read_text(encoding="utf-8"))
CALLOUT_SEED = json.loads(CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
REGISTER = playfield_register.evaluate(PHOTO_SEED, {name: (item["x"], item["y"]) for name, item in OBJECTS.items()})


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def prov(status: str, *refs: str) -> dict:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def aliases(*pairs: tuple[str, object]) -> list[dict]:
	return [{"namespace": namespace, "value": str(value)} for namespace, value in pairs]


def with_legacy(device: dict) -> dict:
	"""Append the replaced record's aliases for this binding, kept while compatibility needs them."""
	legacy = LEGACY.get(device["binding"]["group"], {}).get(str(device["binding"]["device"]))
	if legacy:
		device["aliases"] = list(device["aliases"]) + [{"namespace": namespace, "value": value} for namespace, value in legacy]
	return device


def at(name: str) -> tuple[float, float]:
	item = OBJECTS[name]
	return item["x"], item["y"]


def placement(placement_id: str, role: str, point: tuple[float, float], status: str, *refs: str) -> dict:
	return {"id": placement_id, "role": role, "space": "playfield", "x": point[0], "y": point[1], "provenance": prov(status, *refs)}


def measured(placement_id: str, role: str, key: str) -> dict:
	"""A placement from the photo register: validated only when the controls enclose both the measurement and a check of it."""
	item, seeded = REGISTER["positions"][key], PHOTO_SEED["positions"][key]
	pages = [seeded["page"], *(check["page"] for check in seeded["checks"] if "page" in check)]
	refs = [PHOTO_SOURCES[page] for page in pages if page in PHOTO_SOURCES]
	return placement(placement_id, role, (item["x"], item["y"]), "validated" if item["enclosed"] else "observed", *refs, S_TABLE)


# Table points confirmed by the hole in the bare playfield and the assembly below it: object -> photo-register position.
BARE_HOLE_CHECKS = {"sw32": "saucer", "Bumper1": "left-bumper"}


def bare_hole_placement(placement_id: str, role: str, obj: str) -> dict:
	"""The table's own point, confirmed by the hole in the bare playfield and by the assembly on the underside."""
	return confirmed(placement_id, role, obj, BARE_HOLE_CHECKS[obj])


def confirmed(placement_id: str, role: str, obj: str, name: str, *refs: str) -> dict:
	"""The point of table object ``obj``, which photo-register position ``name`` must check on an underside that encloses it."""
	seeded = PHOTO_SEED["positions"][name]
	pages = [check["page"] for check in seeded["checks"] if "page" in check]
	if {"object": obj} not in seeded["checks"] or not pages or not REGISTER["positions"][name]["enclosed"]:
		raise SystemExit(f"the photo register no longer checks {name} against {obj}")
	return placement(placement_id, role, at(obj), "validated", S_TABLE, *refs, *(PHOTO_SOURCES[page] for page in pages))


def located(status: str, *placements: dict) -> dict:
	return {"status": status, "placements": list(placements)}


def not_applicable(reason: str, *refs: str) -> dict:
	return {"status": "not_applicable", "reason": reason, "provenance": prov("validated", *refs)}


LEAF_NOTE = "The manual's switch assembly adjustments say all leaf springs are \"adjusted for a 1/16\" gap in the open position\", so the contact rests open."
READ_NOTE = "The CPU reads the matrix uninverted: the ROM's switch test shows this number only while the host closes the address."
CAPACITOR_NOTE = "The playfield sheet draws a .05 MFD capacitor across this matrix cell, which stretches a brief closure; the outlanes, return lanes, spinner, saucer, slingshots, rebounds, tilt and outhole have none."

# ----------------------------------------------------------------------------------------------
# Switches
# ----------------------------------------------------------------------------------------------

# number -> (label, switch_type, pulse, roles, location, printed description, playfield sheet cell, table object)
SWITCHES = {
	1: ('Top "B" rollover lane', "leaf", True, [], "Centre one of the three top rollover lanes", "TOP 'B' R.O. LANE", '"B" TOP MIDDLE AUTO STRIKE', "sw1"),
	2: ('Top "C" rollover lane', "leaf", True, [], "Right one of the three top rollover lanes", "TOP 'C' R.O. LANE", '"C" TOP RIGHT', "sw2"),
	3: ('Top "A" rollover lane', "leaf", True, [], "Left one of the three top rollover lanes", "TOP 'A' R.O. LANE", '"A" TOP LEFT', "sw3"),
	4: ("Right return lane", "leaf", True, [], "Right flipper return (feeder) lane", "RT. FLIPPER FEEDER LANE", "RT RETURN LANE", "sw4"),
	5: ("Left return lane", "leaf", True, [], "Left flipper return (feeder) lane", "LEFT FLIPPER FEEDER LANE", "LT RETURN LANE", "sw5"),
	6: ("Credit button", "button", False, ["cabinet.credit-button"], "Coin door", "CREDIT BUTTON", None, None),
	7: ("Tilt (panel, plumb bob and ball tilts)", "tilt", False, ["cabinet.tilt"], "Panel tilt under the playfield; plumb bob and ball tilt on the left cabinet side near the front door", "TILT (3)", "TILT", None),
	8: ("Outhole", "leaf", False, ["internal.trough"], "Outhole below the flippers, under the apron", "OUTHOLE", "OUT HOLE", None),
	9: ("Coin III (right)", "other", True, ["cabinet.coin-door"], "Coin door, right chute (chute #3)", "COIN III (RIGHT)", None, None),
	10: ("Coin I (left)", "other", True, ["cabinet.coin-door"], "Coin door, left chute (chute #1, hinge side)", "COIN I (LEFT)", None, None),
	11: ("Coin II (middle)", "other", True, ["cabinet.coin-door"], "Coin door, middle chute (chute #2)", "COIN II (MIDDLE)", None, None),
	12: ("500 side target", "leaf", True, [], "Stand-up target on the left wall, below the spinner", "500 SIDE TARGET", "500 SIDE TARGET", "sw12"),
	13: ("10 point rebound", "leaf", True, [], "Rebound rubber on the left edge, below the 500 side target", "10 PT. REBOUND", "10 POINT REBOUND", None),
	14: ("50 point rebound", "leaf", True, [], "Rebound rubber on the left edge, between the spinner and the 500 side target", "50 PT. REBOUND", "50 POINT REBOUND", None),
	16: ("Slam", "tilt", False, ["cabinet.slam-tilt"], "Weighted slam switch on the front door, wired in parallel with a cabinet position", "SLAM (2)", None, None),
	**{16 + pin: (f"Pin {pin}", "leaf", True, [], place, f"{pin} PIN", f'PIN "{pin}"', f"sw{16 + pin}") for pin, place in {
		1: "Star rollover button of the bowling rack, first row (front)", 2: "Star rollover button of the rack, second row, left", 3: "Star rollover button of the rack, second row, right",
		4: "Star rollover button of the rack, third row, left", 5: "Star rollover button of the rack, third row, middle", 6: "Star rollover button of the rack, third row, right",
		7: "Star rollover button of the rack, back row, leftmost", 8: "Star rollover button of the rack, back row, second from the left",
	}.items()},
	25: ("Spinner", "leaf", True, [], "Spinner in the upper left lane", "SPINNER", "SPINNER", "sw25"),
	26: ("Pin 9", "leaf", True, [], "Star rollover button of the rack, back row, third from the left", "9 PIN", 'PIN "9"', "sw26"),
	27: ("Pin 10", "leaf", True, [], "Star rollover button of the rack, back row, rightmost", "10 PIN", 'PIN "10"', "sw27"),
	28: ('"E" target', "leaf", True, [], "S-P-A-R-E stand-up targets on the right wall, frontmost", "'E' TARGET", '"E" TARGET', "sw28"),
	29: ('"R" target', "leaf", True, [], "S-P-A-R-E stand-up targets on the right wall, second from the front", "'R' TARGET", '"R" TARGET', "sw29"),
	30: ('"A" target', "leaf", True, [], "S-P-A-R-E stand-up targets on the right wall, middle", "'A' TARGET", '"A" TARGET', "sw30"),
	31: ('"P" target', "leaf", True, [], "S-P-A-R-E stand-up targets on the right wall, second from the rear", "'P' TARGET", '"P" TARGET', "sw31"),
	32: ("Saucer", "leaf", False, [], "Kick-out hole in the upper right", "SAUCER", "SAUCER", "sw32"),
	33: ('"S" target', "leaf", True, [], "S-P-A-R-E stand-up targets on the right wall, rearmost", "'S' TARGET", '"S" TARGET', "sw33"),
	34: ("Right outlane", "leaf", True, [], "Right outlane", "RIGHT OUTLANE", "RT OUT LANE", "sw34"),
	35: ("Left outlane", "leaf", True, [], "Left outlane", "LEFT OUTLANE", "LT OUT LINE", "sw35"),
	36: ("Right slingshot", "leaf", True, [], "Right slingshot, two leaf switches behind the rubber", "RIGHT SLINGSHOT", "RT SLING SHOT", None),
	37: ("Left slingshot", "leaf", True, [], "Left slingshot, two leaf switches behind the rubber", "LEFT SLINGSHOT", "LT SLING SHOT", None),
	38: ("Bottom thumper bumper", "leaf", True, [], "Bottom (centre) thumper bumper skirt", "BOTTOM THUMPER BUMPER", "BOTTOM BUMPER", "Bumper3"),
	39: ("Left thumper bumper", "leaf", True, [], "Upper left thumper bumper skirt", "LEFT THUMPER BUMPER", "LT BUMPER", "Bumper1"),
	40: ("Right thumper bumper", "leaf", True, [], "Upper right thumper bumper skirt", "RIGHT THUMPER BUMPER", "RT BUMPER", "Bumper2"),
}
QUANTITY = {7: 3, 16: 1, 36: 2, 37: 2}
CABINET = {6, 9, 10, 11, 16}
CAPACITOR = {1, 2, 3, 12, *range(17, 25), 26, 27, 28, 29, 30, 31, 33, 38, 39, 40}
MEASURED_SWITCHES = {
	7: (("panel", "switch.7"),),
	8: (("sensor", "outhole"),), 13: (("sensor", "switch.13"),), 14: (("sensor", "switch.14"),),
	36: (("rear", "switch.36.rear"), ("front", "switch.36.front")), 37: (("rear", "switch.37.rear"), ("front", "switch.37.front")),
}
PLAYFIELD_STROBE_WIRES = ("51", "93", "52", "53", "31")
PLAYFIELD_RETURN_WIRES = ("54", "56", "57", "58", "60", "63", "65", "70")
CABINET_STROBE_WIRES = ("13", "14")
CABINET_RETURN_WIRES = ("15", "65", "20", "21", "23", "25", "27", "30")
PIN_LAMP = {17: 6, 18: 22, 19: 38, 20: 54, 21: 7, 22: 23, 23: 39, 24: 55, 26: 8, 27: 24}
PIN_NOTE = (
	"In play, rolling over it while its pin lamp ({lamp}) was lit scored 1,000 and put the lamp out; the manual gives 100 when unlit and says the pins stay on memory from ball to ball. "
	"Option S29 ties pins 1-3, 2-5 and 8-9. A completed rack relights all ten lamps and advances the strike value."
)
TARGET_LAMP = {33: 52, 31: 36, 30: 20, 29: 4, 28: 5}
TARGET_NOTE = "In play its closure scored 500, advanced the bonus and put out its S-P-A-R-E lamp ({lamp}); knocking out all five relit them and lit the next award."
BUMPER_NOTE = (
	"The ROM fires the {side} thumper bumper coil ({coil}) for a closure. The manual's switch table, Figure V and the playfield sheet agree on the assignment. The retained table does not: its script pulses 38 from its left bumper, "
	"39 from its right and 40 from its bottom one, one step round, which is a table defect. The 2.0 script in the pinned corpus pulses 40, 39 and 38 from its Bumper1, Bumper2 and Bumper3; if that table keeps this one's object layout, which is not retained, it swaps left and right. A recreation should follow this record."
)

SWITCH_NOTES = {
	1: (
		"In play its closure scored 500, advanced the bonus, put out its lane lamp (21) and lit the spinner's 1,000 lamp (51). With AUTO STRIKE WHEN LIT (58) lit it also scored the lit strike value and advanced it, as a full rack does. "
		"Option S31 keeps 58 lit all the time; off, every 10-point closure and every bottom thumper bumper closure (38) toggles it."
	),
	2: "In play its closure scored 500, advanced the bonus and put out its lane lamp (37).",
	3: "In play its closure scored 500, advanced the bonus and put out its lane lamp (53).",
	4: "In play its closure scored 500 and advanced the bonus; with its EXTRA BALL lamp (62) lit it awards an extra ball, or 20,000 in novelty mode. In extra-ball mode the manual gives 20,000 instead while SAME PLAYER SHOOTS AGAIN (43) is lit.",
	5: "In play its closure scored 500 and advanced the bonus; with its EXTRA BALL lamp (46) lit it scored 20,000 more in the retained novelty-mode run, where the other modes award an extra ball. In extra-ball mode the manual gives 20,000 instead while SAME PLAYER SHOOTS AGAIN (43) is lit.",
	6: "Pressing it with a credit and the ball in the outhole starts a game: the ROM fires the outhole kicker (7) and raises the flipper-enable relay (19). The cabinet sheet names it CREDIT RESET.",
	7: (
		"The manual's installation page lists three normally open tilt switches on this address: the panel tilt on the bottom of the playfield panel, the plumb bob on the left side of the cabinet near the front door, and the ball tilt above it. "
		"The playfield sheet draws the panel tilt in the ST0/I6 cell of the playfield connector (A4J2-1, wire 51, and A4J2-14, wire 65), which the wiring below records; the cabinet sheet draws TILT PLUMB BOB and TILT ROLL CAGE in parallel "
		"on the cabinet connector's ST0 (A4J3-2, wire 13, through CR10) and I6 (A4J3-15, wire 27). Figure V prints 07 at the front left of the playfield, where the underside photographs of two machines show a weighted blade switch, and again at the left cabinet side, and lists 07 under CABINET. The placement is the panel tilt's contact stack, measured on both photographs; the other two contacts are in the cabinet and have no playfield position. Closing it in play makes the ROM drop the flipper-enable relay (19) and light the TILT lamp (61)."
	),
	8: (
		"The ball drains into the outhole and closes this switch; the ROM counts down the bonus and, unless that was the last ball of the game, fires the outhole kicker (7). Its placement is the outhole opening in the apron wood, measured on the bare playfield and checked on the underside, "
		"because the switch is part of the outhole assembly there; Figure V prints 08 beside the dashed outline of the same assembly, Figure II's part 25, OUTHOLE WIRE ASSY."
	),
	9: "The cabinet sheet draws COIN NO.3 on return I0. The VPinMAME Bally library calls public 9 swCoin3.",
	10: "The cabinet sheet draws COIN NO.1 on return I1. The VPinMAME Bally library calls public 10 swCoin2 and public 11 swCoin1; this game's manual and cabinet sheet make 10 Coin I (left), and the coin options call that chute #1 (hinge side).",
	11: "The cabinet sheet draws COIN NO.2 on return I2. The VPinMAME Bally library calls public 11 swCoin1; the manual calls it Coin II (middle).",
	12: "In play its closure scored 500.",
	13: "In play its closure scored 10. Every 10-point closure (this switch, both slingshots and the spinner while it is unlit) toggles AUTO STRIKE WHEN LIT (58) and moves the alternating return-lane and outlane lamps from side to side. The retained table has a sw13 handler but no object of that name; the placement is the switch's own hole through the wood, measured on photographs.",
	14: "In play its closure scored 50 and, unlike the 10-point switches, alternated nothing. The retained table has a sw14 handler but no object of that name; the placement is the switch's own hole through the wood, measured on photographs.",
	16: "The manual's general operation page says there is one factory-installed slam switch, on the front door, and that operators may add any number, so the quantity is one. The switch table prints (2), and the cabinet sheet wires a second position in the cabinet (CR11) in parallel with the door's (CR12) on this address: that contact is the optional one. Closing it ends the game: the manual says the feature lights go out and the game stays dead for a while before GAME OVER lights and the power-up tune plays.",
	**{number: PIN_NOTE.format(lamp=lamp) for number, lamp in PIN_LAMP.items()},
	25: "In play each closure scored 10, and 1,000 once the \"B\" lane had lit its lamp (51). An unlit closure is a 10-point closure: it toggles AUTO STRIKE WHEN LIT (58) and moves the alternating lane lamps. A lit one changed no lamp.",
	**{number: TARGET_NOTE.format(lamp=lamp) for number, lamp in TARGET_LAMP.items()},
	32: "The ROM fires the saucer kicker (8) while the ball rests on this switch, after scoring the lit strike value (500 with none lit) and advancing the bonus three steps. The manual says the strike value also advances to its next step. In the retained runs it did not: two visits in a row scored the lit 10,000 and left its lamp lit.",
	34: "In play its closure scored 1,000; with its SPECIAL lamp (30) lit it scored 50,000 in the retained novelty-mode run, where the other modes award a replay or an extra ball. In extra-ball mode the manual gives 50,000 instead while SAME PLAYER SHOOTS AGAIN (43) is lit.",
	35: "In play its closure scored 1,000; with its SPECIAL lamp (14) lit it scored 50,000 in the retained novelty-mode run, where the other modes award a replay or an extra ball. In extra-ball mode the manual gives 50,000 instead while SAME PLAYER SHOOTS AGAIN (43) is lit. The playfield sheet prints LT OUT LINE, a misspelling of the out lane.",
	36: "The ROM fires the right slingshot coil (14) for a closure and scores 10. The underside photograph shows two separate leaf-switch stacks on this slingshot, one at each through-hole behind the rubber; Figure V prints 36 once.",
	37: "The ROM fires the left slingshot coil (12) for a closure and scores 10. The underside photograph shows two separate leaf-switch stacks on this slingshot, one at each through-hole behind the rubber; Figure V prints 37 once.",
	38: BUMPER_NOTE.format(side="bottom", coil=11) + " It scores 100 in the retained runs, and 1,000 once its cap lamp (42) is lit. Each closure, lit or not, also toggled AUTO STRIKE WHEN LIT (58) without moving the lane lamps.",
	39: BUMPER_NOTE.format(side="left", coil=9) + " It scores 100 and alternates nothing.",
	40: BUMPER_NOTE.format(side="right", coil=10) + " It scores 100 and alternates nothing.",
}


def matrix_wiring(number: int) -> dict:
	column, row = (number - 1) // 8, (number - 1) % 8
	if number in CABINET:
		return {
			"board": "MPU module A4", "control_connection": f"A4J3-{2 + column}", "control_wire": CABINET_STROBE_WIRES[column],
			"return_connection": f"A4J3-{9 + row}", "return_wire": CABINET_RETURN_WIRES[row],
		}
	return {
		"board": "MPU module A4", "control_connection": f"A4J2-{1 + column}", "control_wire": PLAYFIELD_STROBE_WIRES[column],
		"return_connection": f"A4J2-{8 + row}", "return_wire": PLAYFIELD_RETURN_WIRES[row],
	}


def switch_sources(number: int) -> list[str]:
	refs = [S_MANUAL, S_SCHEMATIC, S_RUNTIME]
	if number not in CABINET:
		refs.append(S_TABLE_SCRIPT)
	if number in (6, 7, 9, 10, 11, 16):
		refs.append(S_LIBRARY)
	if number in (38, 39, 40):
		refs.append(S_CORPUS)
	return refs


def switch_placements(number: int) -> dict:
	label, obj = SWITCHES[number][0], SWITCHES[number][7]
	base = f"switch.{slug(label)}"
	if number in MEASURED_SWITCHES:
		return located("validated", *(measured(f"{base}.{suffix}", "sensor", key) for suffix, key in MEASURED_SWITCHES[number]))
	if obj is None:
		return not_applicable("cabinet_or_service", S_MANUAL)
	if obj in BARE_HOLE_CHECKS:
		return located("validated", bare_hole_placement(f"{base}.sensor", "sensor", obj))
	return located("observed", placement(f"{base}.sensor", "sensor", at(obj), "observed", S_TABLE, S_TABLE_SCRIPT, S_MANUAL))


def matrix_switch(number: int) -> dict:
	label, switch_type, pulse, roles, location, printed, sheet, _ = SWITCHES[number]
	physical: dict = {"switch_type": switch_type, "location": location}
	notes = [f'Printed switch description "{printed}", self-test display number {number:02d}; the ROM\'s switch test shows {number:02d} when public {number} closes.']
	if sheet:
		notes.append(f"The playfield wiring sheet prints {sheet} in its cell.")
	if number in SWITCH_NOTES:
		notes.append(SWITCH_NOTES[number])
	if number in CAPACITOR:
		notes.append(CAPACITOR_NOTE)
	if number in QUANTITY:
		if QUANTITY[number] > 1:
			notes.append(f"{QUANTITY[number]} physical contacts are wired in parallel on this one address, so the controller cannot tell which closed.")
		physical["quantity"] = QUANTITY[number]
	if switch_type == "leaf":
		notes.append(LEAF_NOTE)
	notes.append(READ_NOTE)
	physical["notes"] = " ".join(notes)
	item = {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number), ("manual.address", number)),
		"normally_closed": False,
		"pulse": pulse,
		"availability": "used",
		"physical": physical,
		"wiring": matrix_wiring(number),
		"provenance": prov("validated", *switch_sources(number)),
		"spatial": switch_placements(number),
	}
	if roles:
		item["roles"] = roles
	return with_legacy(item)


def unused_switch(number: int) -> dict:
	if number == 15:
		note = (
			"The manual's switch table prints 15 with no description, Figure V has no 15, the playfield sheet draws the ST1/I6 cell with no label, the cabinet sheet takes I6 on ST0 only, and the retained table binds nothing to it. "
			"The ROM's switch test still shows 15 when the host closes it, which proves only that the matrix position is readable, not that a switch is fitted."
		)
		refs = (S_MANUAL, S_SCHEMATIC, S_TABLE_SCRIPT, S_RUNTIME)
	else:
		note = (
			"Strikes and Spares wires five switch columns: the manual's switch table stops at 40, the MPU's playfield and cabinet strobe connectors carry ST0-ST4 and ST0-ST1 only, "
			"and the retained table binds nothing above 40. The ROM's switch test showed nothing when the host closed 41-48; PinMAME's sixth column has nothing behind it on this game."
		)
		refs = (S_MANUAL, S_SCHEMATIC, S_CORE, S_RUNTIME)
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
	return with_legacy({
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
		"provenance": prov("validated", S_LIBRARY, S_CORE, S_PROFILE, *((S_MANUAL, S_SCHEMATIC, S_RUNTIME) if number == -7 else (S_MANUAL,) if number == -6 else ())),
		"spatial": not_applicable("cabinet_or_service", S_LIBRARY, S_CORE),
	})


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
	pin = "A3J2-1 RT FLIPPER SW (wire 10)" if side == "right" else "A3J2-2 LT FLIPPER SW (wire 20)"
	macro = "CORE_SWLRFLIPBUTBIT" if side == "right" else "CORE_SWLLFLIPBUTBIT"
	return with_legacy({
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
				f"Public {number} is the {side} cabinet flipper button. The buttons are not in the switch matrix: the cabinet and plug-connector sheets wire them to the solenoid driver ({pin}) with their common side on A2J2-9 (wire 70), "
				"and each reaches its coil line only through a contact of the K1 flipper-enable relay. "
				+ FLIPPER_COLUMN_NOTE.format(number=number, bit=FLIPPER_COLUMN_BITS[number], macro=macro)
				+ f" The driver declares FLIP_SW(FLIP_L) without FLIP_SOL or FLIP_SWNO, so core_updateSw raises the {side} flipper outputs {outputs[0]} and {outputs[1]} from this bit while the button is held and the relay (19) is up, "
				"and never copies it into the game matrix: the ROM never reads it. "
				+ f"In play, holding {number} raised {outputs[0]} and {outputs[1]}, and after a tilt it raised nothing."
			),
		},
		"roles": [f"flipper.lower.{side}.button"],
		"provenance": prov("validated", S_CORE, S_PROFILE, S_LIBRARY, S_SCHEMATIC, S_RUNTIME),
		"spatial": not_applicable("cabinet_or_service", S_CORE, S_SCHEMATIC),
	})


def unused_flipper_column(number: int) -> dict:
	label, macro = UNUSED_FLIPPER_COLUMN[number]
	notes = [
		FLIPPER_COLUMN_NOTE.format(number=number, bit=FLIPPER_COLUMN_BITS[number], macro=macro),
		"The driver declares FLIP_SW(FLIP_L) with no FLIP_SWNO, FLIP_SOL or FLIP_EOS, so core_updateSw's flipper mask holds only the two lower button bits (82 and 84): "
		"it never sets this bit, copies nothing from the column into the game matrix, and whatever a host writes here is kept but never read.",
	]
	if macro.endswith("EOSBIT"):
		notes.append("The flippers' end-of-stroke contacts are in their coil circuits, not MPU inputs: the playfield sheet draws a normally closed contact across the upper winding of each flipper coil.")
	else:
		notes.append("The game has no upper flippers and no upper flipper buttons.")
	refs = [S_CORE, S_PROFILE, S_SCHEMATIC]
	if number in (81, 83):
		name, key, sol = ("swURFlip", "right", 34) if number == 81 else ("swULFlip", "left", 36)
		notes.append(
			f"The VPinMAME Bally library calls public {number} {name} and writes it for the staged {key} flipper key while its upper {key} flipper solenoid number is non-zero; "
			f"core.vbs defaults that number to {sol} and this table never clears it, so a staged {key} key does write {number}, which nothing on this driver reads."
		)
		refs.append(S_LIBRARY)
	return with_legacy({
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"availability": "unused",
		"physical": {"notes": " ".join(notes)},
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("unused", S_CORE, S_PROFILE),
	})


DIP_FUNCTIONS = {
	**{n: "Credits per coin, coin chute #1 (hinge side), bit of S1-S5" for n in range(1, 6)},
	6: "High game to date award, with S7 (none, one, two or three credits)",
	7: "High game to date award, with S6",
	8: "Melody option (ON tunes played, OFF tunes off)",
	**{n: "Credits per coin, coin chute #3, bit of S9-S13" for n in range(9, 14)},
	14: "Special and high score award mode, with S15 (S15 ON and S14 ON replay, S15 ON and S14 OFF extra ball, both OFF novelty points and no threshold award)",
	15: "Special and high score award mode, with S14",
	16: "Balls per game (ON 5, OFF 3)",
	**{n: "Maximum credits, bit of S17-S19 (5 to 40 in steps of 5)" for n in range(17, 20)},
	20: "Credit display (ON shown)",
	21: "Match feature (ON enabled)",
	22: "ABC adjustment (ON bonus multiplier held in memory, OFF reset)",
	23: "Strike value start (ON the 5,000 lite starts on, OFF it starts off)",
	24: "Return lane extra ball lites (ON both, OFF alternating)",
	**{n: "Credits per coin, coin chute #2, bit of S25-S28 (all off = same as chute #1)" for n in range(25, 29)},
	29: "Pin adjustment (ON pins 1-3, 2-5 and 8-9 tied, OFF separate)",
	30: "Multiplier adjustment (ON the third A-B-C set lites 5X, 5,000 and SPECIAL, OFF SPECIAL lites on the fourth)",
	31: "Automatic strike on the centre lane (ON lit all the time, OFF alternating)",
	32: "Outlane special lites (ON both, OFF alternating)",
}


# What the runs showed against a printed function.
DIP_OBSERVED = {8: "With S8 off, both ROMs that were run still played the start-up tune at power-up. "}


def dip_switch(number: int) -> dict:
	return {
		"id": f"dip.option-switch-{number}",
		"label": f"MPU option switch S{number}",
		"kind": "dip_switch",
		"binding": {"group": "pinmame.input.dip", "device": number},
		"aliases": aliases(("pinmame.dip", number), ("manual.address", f"S{number}")),
		"availability": "used",
		"physical": {
			"switch_type": "dip", "location": "MPU module A4, back box",
			"notes": f"Printed function: {DIP_FUNCTIONS[number]}. {DIP_OBSERVED.get(number, '')}The manual's feature and game-adjustment pages assign all thirty-two switches; their tables are transcribed in the feature and game-adjustment excerpts.",
		},
		"provenance": prov("validated", S_MANUAL, S_CORE, *((S_RUNTIME,) if number in DIP_OBSERVED else ())),
		"spatial": not_applicable("dip_switch", S_MANUAL),
	}


def all_inputs() -> list[dict]:
	items = [
		service_switch(
			-7, "Self-test button", "Inside the coin door",
			"The manual's self-test button inside the front door (cabinet sheet: TEST SW, A4J3-1 wire 10 to A3J2-7 wire 31). Successive presses run the lamp, display, solenoid and stuck-switch tests; in the retained runs three presses reach the solenoid test "
			"and the fourth starts the switch test. Further presses step through the score thresholds and bookkeeping.",
			"service.self-test",
		),
		service_switch(
			-6, "CPU diagnostic button", "MPU module A4, back box",
			"The push button S33 on the MPU module. The manual's score-level procedure uses it: with a score level or the high game to date selected through the self-test button, pressing S33 sets it quickly to 00. "
			"It drives the processor's non-maskable interrupt; PinMAME reads it from public -6, which the retained VPinMAME Bally library names swCPUDiag.",
			"service.diagnostic",
		),
		service_switch(-5, "Sound diagnostic button", "None on this machine", "", "service.diagnostic"),
	]
	items[2].update({
		"availability": "unused",
		"physical": {"notes": "Named swSoundDiag in the retained VPinMAME Bally library, which declares it for every Bally MPU game. Strikes and Spares has a four-coil chime box and no sound board, so no such button is fitted and nothing receives the input."},
		"provenance": prov("validated", S_LIBRARY, S_CORE, S_MANUAL, S_SCHEMATIC),
		"spatial": not_applicable("unused", S_CORE, S_MANUAL),
	})
	for key in ("normally_closed", "pulse", "roles"):
		items[2].pop(key)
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

A3_BOARD = "Solenoid driver / voltage regulator A3"
FUSED, CABINET_SUPPLY, KNOCKER_SUPPLY, RELAY_SUPPLY = "30", "40", "53", "relay"

# public -> (self-test number, label, kind, driver connector pin, wire, transistor, printed load, part, table object, roles, supply, notes)
COILS = {
	2: (4, "10 point chime", "coil", "A3J2-9", "58", "Q1", "TONE 10", None, None, ["cabinet.chime"], CABINET_SUPPLY,
		"The chime box in the cabinet has four coils. The cabinet sheet labels this one CHIME 10."),
	3: (5, "100 point chime", "coil", "A3J2-10", "57", "Q5", "TONE 100", None, None, ["cabinet.chime"], CABINET_SUPPLY,
		"The cabinet sheet labels it CHIME 100."),
	4: (6, "1000 point chime", "coil", "A3J2-11", "56", "Q6", "TONE 1000", None, None, ["cabinet.chime"], CABINET_SUPPLY,
		"The cabinet sheet labels it CHIME 1000. The ROM also strikes it for each step of the outhole bonus count."),
	5: (7, "Extra chime (10,000)", "coil", "A3J2-12", "54", "Q7", "TONE 10,000 (EXTRA)", None, None, ["cabinet.chime"], CABINET_SUPPLY,
		"The cabinet sheet labels it CHIME X and the plug-connector sheet EXTRA CHIME. The ROM strikes it for a coin."),
	6: (2, "Knocker", "coil", "A3J3-4", "83", "Q3", "KNOCKER", "AR-26-1200", None, ["cabinet.knocker"], KNOCKER_SUPPLY,
		"In the back box: the plug-connector sheet draws it on the insert between A2J3-13 (wire 53, 43 V DC) and A3J3-4. The same transistor also reaches A3J2-5, which the sheet reserves for future use."),
	7: (1, "Outhole kicker", "coil", "A3J1-5", "95", "Q4", "OUTHOLE KICKER", "AN-26-1200", "outhole", ["internal.trough"], FUSED,
		"Kicks the ball from the outhole to the shooter alley. The ROM fires it when a credit starts a game and, while switch 8 is closed, after each drain that leaves a ball to play; the drain that ends the game leaves the ball in the outhole. Its placement is the outhole opening in the apron wood, measured on the bare playfield and checked on the kicker's own bracket on the underside."),
	8: (3, "Saucer kicker", "coil", "A3J5-10", "74", "Q8", "SAUCER", "AO-27-1300", "sw32", [], FUSED,
		"Kicks the ball out of the top saucer. Fired by the ball resting on switch 32; the ROM also fires it once at power-up."),
	9: (8, "Left thumper bumper", "coil", "A3J5-12", "75", "Q13", "LEFT THUMPER BUMPER", "AN-26-1200", "Bumper1", [], FUSED, "Fired by switch 39."),
	10: (9, "Right thumper bumper", "coil", "A3J5-11", "78", "Q14", "RIGHT THUMPER BUMPER", "AN-26-1200", "Bumper2", [], FUSED, "Fired by switch 40."),
	11: (10, "Bottom thumper bumper", "coil", "A3J5-9", "71", "Q9", "BOTTOM THUMPER BUMPER", "AN-26-1200", "Bumper3", [], FUSED, "Fired by switch 38."),
	12: (11, "Left slingshot", "coil", "A3J5-15", "85", "Q10", "LEFT SLINGSHOT", "AN-26-1200", "LeftSlingShot", [], FUSED, "Fired by switch 37. Placed at the centre of the table's slingshot wall."),
	14: (12, "Right slingshot", "coil", "A3J5-14", "83", "Q11", "RIGHT SLINGSHOT", "AN-26-1200", "RightSlingShot", [], FUSED, "Fired by switch 36. Placed at the centre of the table's slingshot wall."),
	18: (13, "Coin lockout door", "coil", "A3J2-8", "36", "Q19", "COIN LOCKOUT DOOR", "FO-36-7000", None, ["cabinet.coin-door"], CABINET_SUPPLY,
		"A continuous output: the A3 sheet's CONT. 4 driver (PB5). The ROM holds it energized in attract mode and play; while the outhole bonus counts down it drops and raises it several times."),
	19: (14, "K1 relay (flipper enable)", "relay", None, None, "Q15", "K1 RELAY (FLIPPER ENABLE)", None, None, ["cabinet.relay"], RELAY_SUPPLY,
		"A continuous output: the A3 sheet's CONT. 1 driver (PB6), whose A3J4-8 line it labels FLIPPER DISABLE and whose relay coil it labels \"FLIPPER ENABLE RLY.\", fed with 43 V DC through A3J3-5 with diode CR20 across it; the relay sits on the A3 board in the back box. "
		"Raised by the ROM when a credit starts a game and held until game over; a tilt drops it and the flipper buttons then do nothing. Figure V prints its number, 14, beside both flippers, whose coil lines its contacts switch. The retained table routes it to vpmNudge.SolGameOn."),
}
SPARE_DRIVERS = {
	1: ("Q2", "A3J2-4 and A3J1-3", ""),
	13: ("Q12", "A3J5-13 (wire 80)", " The playfield sheet still draws an unlabelled coil symbol on this pin; the plug-connector sheet prints it N/U and neither the manual's solenoid table nor the parts list has a load for it."),
	15: ("Q16", "A3J5-8 (wire 18), A3J2-6 and A3J3-7", " The playfield sheet still draws an unlabelled coil symbol on A3J5-8; the plug-connector sheet prints it N/U and neither the manual's solenoid table nor the parts list has a load for it."),
	17: ("Q17", "A3J5-7 (wire 81)", ""),
	20: ("Q18", "A3J5-3, A3J2-15 and A3J3-9", ""),
}


def coil_output(address: int) -> dict:
	test, label, kind, connection, wire, transistor, printed, part, obj, roles, supply, notes = COILS[address]
	device_id = f"device.{slug(label)}"
	physical: dict = {"location": label}
	if part:
		physical["part_number"] = part
	physical["notes"] = (
		f"Printed self-test number {test:02d}, \"{printed}\". The printed number is the order in which the ROM's solenoid test fires the coils, not a public address; "
		f"the retained solenoid test fires public {address} while it shows {test:02d}, identically on both drivers that were run. " + notes
	)
	refs = [S_MANUAL, S_SCHEMATIC, S_RUNTIME]
	if address in (2, 3, 4, 5, 6, 7, 8, 19):
		refs.append(S_TABLE_SCRIPT)
	wiring: dict = {"board": A3_BOARD, "driver_transistor": transistor}
	if connection:
		wiring.update({"drive_connection": connection, "drive_wire": wire})
	if supply == RELAY_SUPPLY:
		wiring.update({"power_wire": "30", "nominal_voltage_v": 43, "voltage_type": "dc"})
	else:
		wiring.update({"power_wire": supply, "nominal_voltage_v": 43, "voltage_type": "dc"})
	item = {
		"id": device_id,
		"label": label,
		"kind": kind,
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address), ("manual.self-test", test)),
		"availability": "used",
		"physical": physical,
		"wiring": wiring,
		"provenance": prov("validated", *refs),
	}
	if roles:
		item["roles"] = roles
	placement_id = f"{device_id}.effect"
	if obj is None:
		item["spatial"] = not_applicable("cabinet_or_service", S_MANUAL, S_SCHEMATIC)
	elif obj == "outhole":
		item["spatial"] = located("validated", measured(placement_id, "effect", "outhole"))
	elif obj in BARE_HOLE_CHECKS:
		item["spatial"] = located("validated", bare_hole_placement(placement_id, "effect", obj))
	else:
		item["spatial"] = located("observed", placement(placement_id, "effect", at(obj), "observed", S_TABLE, S_MANUAL))
	return with_legacy(item)


def unused_coil(address: int) -> dict:
	transistor, pins, extra = SPARE_DRIVERS[address]
	if address in (17, 20):
		note = (
			f"A spare continuous output of the solenoid driver: {transistor} runs to {pins}, each printed N/U or reserved, and the manual's fourteen solenoids leave it out. "
			"The retained runs show it asserted only in the pulse that drives all four continuous outputs together at power-up and after a slam, never during the self tests or in play."
		)
		label = f"Unused continuous output {address}"
	else:
		note = f"A spare momentary driver: {transistor} runs to {pins}, printed N/U or reserved. The ROM's solenoid test fires public 2-12, 14, 18 and 19 and never {address}, and no retained run asserts it." + extra
		label = f"Unused solenoid output {address}"
	return {
		"id": f"device.unused-solenoid-{address}",
		"label": label,
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "unused",
		"physical": {"notes": note},
		"provenance": prov("validated", S_MANUAL, S_SCHEMATIC, S_RUNTIME),
		"spatial": not_applicable("unused", S_SCHEMATIC, S_RUNTIME),
	}


FLIPPER_SYNTHETIC_NOTE = "PinMAME raises its generic flipper outputs in pairs, 45 with 46 for the right button and 47 with 48 for the left; neither output of a pair reports a winding or the end-of-stroke contact."


def flipper_output(address: int, side: str) -> dict:
	upper = side.title()
	button, pin, wire, drive, drive_wire, table_object = (
		(84, "A3J2-2", "20", "A3J1-8", "40", "LeftFlipper") if side == "left" else (82, "A3J2-1", "10", "A3J1-9", "70", "RightFlipper")
	)
	return with_legacy({
		"id": f"device.{side}-flipper",
		"label": f"{upper} flipper",
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "used",
		"physical": {
			"location": f"{upper} flipper assembly", "part_number": "AQ-25-500/34-5050",
			"notes": (
				f"The coil is not on a driver transistor: the {side} button closes {pin} (wire {wire}) and the K1 flipper-enable relay (19) passes it to {drive} (wire {drive_wire}). "
				"The coil has a power and a hold winding with a normally closed end-of-stroke contact across the hold winding, and takes +43 V DC (wire 60) ahead of the playfield fuse. "
				f"PinMAME publishes the generic lower-{side} flipper output {address} while the {side} button ({button}) is held with the relay up; the known-working script moves {table_object} from it. " + FLIPPER_SYNTHETIC_NOTE
				+ " Its placement is the table's flipper pivot, which the flipper's shaft on the underside photograph confirms."
			),
		},
		"wiring": {
			"board": "Hard-wired flipper circuit switched by the K1 relay", "control_connection": pin, "control_wire": wire,
			"drive_connection": drive, "drive_wire": drive_wire, "power_wire": "60", "nominal_voltage_v": 43, "voltage_type": "dc",
		},
		"provenance": prov("validated", S_MANUAL, S_SCHEMATIC, S_TABLE_SCRIPT, S_CORE, S_PROFILE, S_RUNTIME),
		"spatial": located("validated", flipper_placement(side, table_object)),
	})


def flipper_placement(side: str, table_object: str) -> dict:
	"""The table's pivot, confirmed by the shaft measured on the underside photograph, whose fit uses no flipper control."""
	return confirmed(f"device.{side}-flipper.effect", "effect", table_object, f"flipper.{side}", S_MANUAL)


def synthetic_flipper(address: int, side: str) -> dict:
	return with_legacy({
		"id": f"device.{side}-flipper-synthetic-duplicate",
		"label": f"{side.title()} flipper synthetic duplicate",
		"kind": "virtual",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "used",
		"physical": {"notes": FLIPPER_SYNTHETIC_NOTE + f" In play, holding {'82' if side == 'right' else '84'} raised {address} with {address + 1}; the known-working script binds nothing to {address}."},
		"provenance": prov("validated", S_CORE, S_PROFILE, S_RUNTIME),
		"spatial": not_applicable("virtual", S_CORE, S_RUNTIME),
	})


# ----------------------------------------------------------------------------------------------
# Lamps
# ----------------------------------------------------------------------------------------------

# public -> (label, SCR, A5 connector pin, wire, function printed on the lamp driver sheet W-1182-8c)
LAMPS = {
	1: ("1K bonus", "Q14", "J1-18", "58", "BONUS 1K"),
	2: ("5K bonus", "Q12", "J1-19", "60", "BONUS 5K"),
	3: ("9K bonus", "Q13", "J1-17", "57", "BONUS 9K"),
	4: ('S-P-A-R-E "R"', "Q8", "J1-23", "56", '"R"'),
	5: ('S-P-A-R-E "E"', "Q9", "J1-14", "54", '"E"'),
	6: ("Pin 1", "Q10", "J1-15", "13", 'PIN "1"'),
	7: ("Pin 5", "Q11", "J1-16", "12", 'PIN "5"'),
	8: ("Pin 9", "Q4", "J1-28", "78", 'PIN "9"'),
	9: ("Strike value 5,000", "Q1", "J1-24", "50", "STRIKE VAL. 5,000"),
	10: ("Strike value 30,000", "Q2", "J1-25", "90", "STRIKE VAL. 30,000"),
	11: ("Shoot again (back box)", "Q3", "J2-21", "47", "SHOOT AGAIN"),
	12: ("A-B-C special", "Q7", "J1-27", "53", "ABC SPECIAL"),
	13: ("Ball in play", "Q16", "J2-22", "62", "BALL IN PLAY"),
	14: ("Left outlane special", "Q5", "J2-16", "35", "LEFT OUT LANE"),
	15: ("1st player up", "Q6", "J2-14", "12", "1ST PLAYER UP"),
	17: ("2K bonus", "Q29", "J1-1", "41", "BONUS 2K"),
	18: ("6K bonus", "Q27", "J1-9", "52", "BONUS 6K"),
	19: ("10K bonus", "Q28", "J1-8", "51", "BONUS 10K"),
	20: ('S-P-A-R-E "A"', "Q35", "J1-3", "45", '"A"'),
	21: ('Top "B" lane', "Q34", "J1-2", "43", '"B" TOP CENTER'),
	22: ("Pin 2", "Q22", "J1-10", "32", 'PIN "2"'),
	23: ("Pin 6", "Q26", "J1-7", "34", 'PIN "6"'),
	24: ("Pin 10", "Q25", "J1-6", "25", 'PIN "10"'),
	25: ("Strike value 10,000", "Q24", "J1-5", "48", "STRIKE VAL. 10,000"),
	26: ("Strike value special", "Q17", "J1-11", "65", 'STRIKE VAL. "SPEC"'),
	27: ("Match", "Q23", "J2-8", "93", "MATCH"),
	28: ("Spare special", "Q21", "J1-12", "61", "SPARE SPECIAL"),
	29: ("High game to date", "Q15", "J2-23", "97", "HIGH GAME TO DATE"),
	30: ("Right outlane special", "Q18", "J2-20", "34", "RIGHT OUT LANE"),
	31: ("2nd player up", "Q19", "J2-15", "32", "2ND PLAYER UP"),
	33: ("3K bonus", "Q36", "J3-26", "38", "BONUS 3K"),
	34: ("7K bonus", "Q38", "J3-25", "36", "BONUS 7K"),
	35: ("20K bonus", "Q44", "J3-19", "67", "BONUS 20K"),
	36: ('S-P-A-R-E "P"', "Q49", "J3-17", "27", '"P"'),
	37: ('Top "C" lane', "Q48", "J3-16", "25", '"C" TOP RT'),
	38: ("Pin 3", "Q37", "J3-23", "98", 'PIN "3"'),
	39: ("Pin 7", "Q32", "J3-27", "40", 'PIN "7"'),
	40: ("3X bonus", "Q20", "J1-13", "96", "3X"),
	41: ("Strike value 15,000", "Q42", "J3-21", "30", "STRIKE VAL. 15,000"),
	42: ("Bottom thumper bumper", "Q41", "J3-20", "64", "BOTTOM BUMPER"),
	43: ("Same player shoots again", "Q40", "J3-22", "23", "SAME PLAYER SHOOTS AGAIN"),
	44: ("5X bonus", "Q39", "J3-24", "72", "5X"),
	45: ("Game over", "Q33", "J2-11", "95", "GAME OVER"),
	46: ("Left return lane extra ball", "Q30", "J2-6", "85", "LEFT RETURN LANE"),
	47: ("3rd player up", "Q31", "J2-2", "20", "3RD PLAYER UP"),
	49: ("4K bonus", "Q57", "J3-1", "10", "BONUS 4K"),
	50: ("8K bonus", "Q50", "J3-12", "21", "BONUS 8K"),
	51: ("Spinner 1,000 when lit", "Q51", "J3-15", "53", "SPINNER"),
	52: ('S-P-A-R-E "S"', "Q54", "J3-11", "20", '"S"'),
	53: ('Top "A" lane', "Q55", "J3-9", "15", '"A" TOP LT'),
	54: ("Pin 4", "Q60", "J3-3", "81", 'PIN "4"'),
	55: ("Pin 8", "Q59", "J3-4", "14", 'PIN "8"'),
	56: ("2X bonus", "Q58", "J3-2", "95", "2X"),
	57: ("Strike value 20,000", "Q56", "J3-10", "91", "STRIKE VAL. 20,000"),
	58: ("Auto strike when lit", "Q46", "J3-18", "56", "AUTO. STRIKE W/L"),
	59: ("Credit indicator", "Q52", "J3-13", "13", "CREDIT INDICATOR"),
	60: ("A-B-C 5,000", "Q53", "J3-14", "84", "ABC 5000"),
	61: ("Tilt", "Q47", "J2-10", "98", "TILT"),
	62: ("Right return lane extra ball", "Q43", "J2-7", "91", "RIGHT RETURN LANE"),
	63: ("4th player up", "Q45", "J2-1", "60", "4TH PLAYER UP"),
}
BACKBOX_LAMPS = {11, 13, 15, 27, 29, 31, 45, 47, 61, 63}
J2_PLAYFIELD = {14, 30, 46, 62}
# A second pin on the same SCR that the lamp driver sheet prints N/U, or for MATCH leaves blank.
NOT_USED_BRANCH = {11: "J1-26", 12: "J2-13", 27: "J1-4", 28: "J2-12", 43: "J2-9", 44: "J2-4", 59: "J2-5", 60: "J2-3"}
_RACK = "Lit while its pin (switch {switch}) still stands: rolling over the pin put it out in play, and completing the rack relit all ten."
_STRIKE = "One of the six strike value lamps, lit one at a time. In play a completed rack and the B lane with AUTO STRIKE WHEN LIT (58) lit scored the lit value and advanced it; the saucer scored it but left it lit, although the manual says the saucer advances it too. The 30,000 that came back after the special stayed lit through both the saucer and the B lane."
_BONUS = "One of the eleven bonus ladder lamps (1K-10K and 20K), which add up to the outhole bonus of 1,000 to 29,000."
RUNTIME_LAMP_NOTES = {
	**{lamp: _RACK.format(switch=switch) for switch, lamp in PIN_LAMP.items()},
	**{lamp: "Lit while its S-P-A-R-E target (switch " + str(switch) + ") is still wanted: hitting the target put it out in play, and completing the five relit it." for switch, lamp in TARGET_LAMP.items()},
	**{lamp: _STRIKE for lamp in (9, 25, 41, 57, 10, 26)},
	**{lamp: _BONUS for lamp in (1, 17, 33, 49, 2, 18, 34, 50, 3, 19, 35)},
	53: "Lit while the A lane (switch 3) is still wanted; the closure put it out in play and completing A-B-C relit it.",
	21: "Lit while the B lane (switch 1) is still wanted; the closure put it out in play and completing A-B-C relit it.",
	37: "Lit while the C lane (switch 2) is still wanted; the closure put it out in play and completing A-B-C relit it.",
	12: "The fourth A-B-C set of a ball lit it in the retained run, where option S30 was off; the fifth set scored it.",
	60: "The third A-B-C set lit it together with 5X in play; the fourth set scored the 5,000.",
	56: "The first A-B-C set lit it in play.",
	40: "The second A-B-C set lit it in play.",
	44: "The third A-B-C set lit it in play.",
	42: "The first A-B-C set lit it in play, and the bottom bumper (38) then scored 1,000 instead of 100.",
	51: "The B lane (switch 1) lit it in play, and each spinner closure (25) then scored 1,000 instead of 10.",
	58: "In play it toggled on every 10-point closure (13, 36, 37 and the unlit spinner 25) and on every bottom thumper bumper closure (38), lit or unlit. The other two bumpers and the 50, 500 and 1,000 point closures left it alone. While it is lit, the B lane scores the strike value.",
	28: "The second S-P-A-R-E set lit it in play, together with one outlane special; further sets then scored 50,000 in the retained novelty-mode runs.",
	46: "The first S-P-A-R-E set lit one return lane in play, and each 10-point closure (13, 36, 37, unlit 25) moved it between 46 and 62; option S24 lights both.",
	62: "The first S-P-A-R-E set lit one return lane in play, and each 10-point closure (13, 36, 37, unlit 25) moved it between 46 and 62; option S24 lights both.",
	14: "The second S-P-A-R-E set lit one outlane in play, and each 10-point closure (13, 36, 37, unlit 25) moved it between 14 and 30; option S32 lights both.",
	30: "The second S-P-A-R-E set lit one outlane in play, and each 10-point closure (13, 36, 37, unlit 25) moved it between 14 and 30; option S32 lights both.",
	59: "It lit when a coin gave a credit and went out when the start used it.",
	13: "It is lit while a game is in play and goes out at game over.",
	15: "Lit during player 1's turn; the four player lamps followed each other through a four-player game.",
	31: "Lit during player 2's turn in the four-player run.",
	47: "Lit during player 3's turn in the four-player run.",
	63: "Lit during player 4's turn in the four-player run.",
	27: "It lit with GAME OVER (45) at the end of the game.",
	29: "It lit in attract mode after the end of the game.",
	45: "It is lit in attract mode and went out when a game started.",
	61: "A tilt lit it in play, and the drain of the tilted ball put it out.",
}
AUTHORED_LAMP_NOTES = {
	11: "The ROM drives it and the playfield lamp 43 as separate public lamps. Both blink in the self-test's lamp test and stayed dark in play, because the option switches rested in novelty mode, which awards no extra ball. Its identity rests on the sheets' printed names; the retained script has its line for this lamp commented out.",
	43: "Between the flippers. It blinks in the self-test's lamp test and stayed dark in play, because the option switches rested in novelty mode, which awards no extra ball. Its identity rests on the sheets' printed names, the insert's own legend SAME PLAYER SHOOTS AGAIN and the retained script's binding.",
	12: "The playfield sheet prints its wire 53-1, the plug-connector sheet 53; the spinner lamp on J3-15 is wire 53 as well.",
	14: "The plug-connector sheet prints wire 35 for this pin in both its connector list and its panel plug table; the playfield sheet prints 34 here and 35 for the right outlane, the reverse.",
	30: "The plug-connector sheet prints wire 34 for this pin in both its connector list and its panel plug table; the playfield sheet prints 35 here and 34 for the left outlane, the reverse.",
	13: "The plug-connector sheet prints this pin N/U in its connector list but BALL IN PLAY, wire 62, in its list of insert lamps, and the lamp driver sheet prints BALL IN PLAY.",
	4: "The retained table draws lights l4 and l5 on each other's inserts: its l4 lies on the E bowling pin and its l5 on the R. The photographs of the wired and the bare playfield, whose sockets follow the letters, decide the placement here.",
	5: "The retained table draws lights l4 and l5 on each other's inserts: its l5 lies on the R bowling pin and its l4 on the E. The photographs of the wired and the bare playfield, whose sockets follow the letters, decide the placement here.",
	53: "The playfield sheet misprints it \"A\" TOP LELT.",
	59: "It lights the credit window in the apron at the front left, through a hole in the bare front board; the retained table puts its light l59 there.",
	42: "The bottom bumper's cap bulb is the only bumper lamp on an output; the caps of the two upper bumpers have no controlled lamp.",
}
LAMP_CHAIN = (
	"PinMAME publishes the lamp board as public = 16 * d + a + 1 (d the lamp-data line PD0-PD3, a the latched decoder address 0-14). "
	"The decoder output, SCR and connector pins of each lamp are read from this game's own lamp driver sheet (W-1182-8c), whose functions the plug-connector sheet (W-1187-4c) and the playfield sheet (W-1192-4c) repeat pin for pin."
)


def lamp_output(public: int) -> dict:
	label, transistor, pin, wire, printed = LAMPS[public]
	connection = f"A5{pin}"
	device_id = f"lamp.{slug(label)}"
	backbox = public in BACKBOX_LAMPS
	notes = [f'SCR {transistor} to connector pin {connection} (wire {wire}), printed "{printed}" on the lamp driver sheet.']
	if backbox:
		notes.append("The A5 J2 connector is marked TO BACKBOX and the plug-connector sheet lists this wire among the insert (back box) lamps, so it has no playfield position.")
	if public in J2_PLAYFIELD:
		notes.append("Its pin is on A5 J2, which the lamp driver sheet marks TO BACKBOX, but it is a playfield lamp: the plug-connector sheet's panel plug table routes this pin on to the playfield, and the playfield sheet draws the lamp there.")
	if public in NOT_USED_BRANCH:
		printed_there = "left blank on the lamp driver sheet (W-1182-8c) and printed N/U on the plug-connector sheet (W-1187-4c)" if public == 27 else "printed N/U"
		notes.append(f"The same SCR also reaches A5{NOT_USED_BRANCH[public]}, {printed_there}, which carries no lamp on this game.")
	if public in AUTHORED_LAMP_NOTES:
		notes.append(AUTHORED_LAMP_NOTES[public])
	if public in RUNTIME_LAMP_NOTES:
		notes.append(RUNTIME_LAMP_NOTES[public])
	if public == 42:
		notes.append("Its placement is the table's bumper-cap bulb L42, the only controlled lamp the table draws with a bulb, and Figure V's callout of the same bumper confirms it.")
	elif not backbox:
		notes.append("Its placement is the lamp's own socket, measured on photographs of the wired underside and the bare playfield; the retained table draws only an insert overlay, which marks no socket.")
	notes.append(LAMP_CHAIN)
	sources = [S_SCHEMATIC, S_RUNTIME]
	if not backbox:
		sources.extend((S_TABLE_SCRIPT, S_TABLE))
	item = {
		"id": device_id,
		"label": label,
		"kind": "lamp",
		"binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(("pinmame.lamp", public), ("manual.address", connection)),
		"availability": "used",
		"physical": {"location": "backglass" if backbox else "playfield", "notes": " ".join(notes)},
		"wiring": {"board": "Lamp driver A5 (AS-2518-23)", "driver_transistor": transistor, "drive_connection": connection, "drive_wire": wire, "power_wire": "20", "nominal_voltage_v": 5.4, "voltage_type": "dc"},
		"provenance": prov("validated", *sources),
	}
	if backbox:
		item["roles"] = ["cabinet.backglass"]
		item["spatial"] = not_applicable("cabinet_or_service", S_SCHEMATIC)
	elif public == 42:
		item["spatial"] = located("observed", placement(f"{device_id}.emitter", "emitter", at("L42"), "observed", S_TABLE, S_TABLE_SCRIPT, S_MANUAL))
	else:
		item["spatial"] = located("validated", measured(f"{device_id}.emitter", "emitter", f"lamp.{public}"))
	return with_legacy(item)


# The two bulbs whose sockets the bumper coils hide from below, placed at the bumpers' own centres.
ILLUMINATION_CAPS = {"left-bumper-cap": "Bumper1", "right-bumper-cap": "Bumper2"}
ILLUMINATION_CAP_EVIDENCE = (
	"The bulbs of the two upper thumper bumper caps sit inside the bumpers, at their centres. The coils hide their sockets from below, but two photographs of a powered game show both \"100\" caps glowing from inside while the bottom bumper's cap, "
	"the only one with a controlled lamp (42), is dark. So both upper caps carry a bulb on the unswitched illumination."
)
ILLUMINATION_NOTE = "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address."


def general_illumination() -> dict:
	sockets = [measured(f"gi.general-illumination.{key.removeprefix('gi.')}", "emitter", key) for key in sorted(PHOTO_SEED["positions"]) if key.startswith("gi.")]
	# The left bumper's centre is confirmed by its cut-out and bracket, the right one's by Figure V's callouts.
	left, right = (f"gi.general-illumination.{name}" for name in ILLUMINATION_CAPS)
	caps = [
		confirmed(left, "emitter", ILLUMINATION_CAPS["left-bumper-cap"], BARE_HOLE_CHECKS["Bumper1"], *S_LIT),
		placement(right, "emitter", at(ILLUMINATION_CAPS["right-bumper-cap"]), "validated", *S_LIT, S_TABLE, S_CALLOUTS),
	]
	return {
		"id": "gi.general-illumination",
		"label": "General illumination",
		"kind": "gi",
		"binding": {"group": "physical.output.gi", "device": 1},
		"aliases": [],
		"availability": "used",
		"physical": {
			"part_number": "E-125-22", "location": "Playfield", "quantity": len(sockets) + len(caps),
			"notes": (
				f"The playfield's #44 bulbs outside the lamp matrix. {ILLUMINATION_NOTE} The playfield sheet draws one lamp symbol for the whole string and prints no count, so the {len(sockets) + len(caps)} sockets are counted on photographs. "
				f"{len(sockets)} are measured at their drilled holes or, for the S, A and E targets, on the targets' brackets, and every hole of lamp size in the bare playfield is accounted for. {ILLUMINATION_CAP_EVIDENCE}"
			),
		},
		"wiring": {
			"board": "Transformer and rectifier A2, uncontrolled", "power_connection": "A2J1-8, A2J1-5", "power_wire": "10 (A2J1-8), 70 (A2J1-5)",
			"return_connection": "A2J1-2, A2J1-1", "return_wire": "40 (A2J1-2), 50 (A2J1-1)", "nominal_voltage_v": 5.9, "voltage_type": "ac",
		},
		"provenance": prov("validated", S_SCHEMATIC, S_MANUAL, *PHOTO_SOURCES.values(), *S_LIT, S_TABLE, S_PROFILE),
		"spatial": located("validated" if all(item["provenance"]["status"] == "validated" for item in sockets) else "observed", *sockets, *caps),
	}


GI_STRINGS = (
	("back-box-eleven", "Back box general illumination, eleven lamps", 2, 11, "Back box insert A1", "cabinet.backglass", "A2J3-11", "10", "A2J3-2", "50", "The plug-connector sheet draws \"GEN ILL. LAMPS (11)\" between these two pins in the A1 insert."),
	("back-box-fourteen", "Back box general illumination, fourteen lamps", 3, 14, "Back box insert A1", "cabinet.backglass", "A2J3-10", "70", "A2J3-1", "40", "The plug-connector sheet draws \"GEN ILL. LAMPS (14)\" between these two pins in the A1 insert."),
	("coin-door", "Coin door general illumination", 4, 3, "Coin door", "cabinet.coin-door", "A2J2-1", "38", "A2J2-5", "41", "The cabinet sheet draws three lamps between these two pins, on the GEN. ILL. BUS."),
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
		"physical": {"part_number": "E-125-22", "location": location, "quantity": quantity, "notes": f"{drawn} {ILLUMINATION_NOTE}"},
		"wiring": {
			"board": "Transformer and rectifier A2, uncontrolled", "power_connection": feed, "power_wire": feed_wire, "return_connection": back, "return_wire": back_wire, "nominal_voltage_v": 5.9, "voltage_type": "ac",
		},
		"provenance": prov("validated", S_SCHEMATIC, S_MANUAL, S_PROFILE),
		"spatial": not_applicable("cabinet_or_service", S_SCHEMATIC),
	}


def all_outputs() -> list[dict]:
	items = [coil_output(address) for address in sorted(COILS)]
	items.append(general_illumination())
	items.extend(illumination_string(*row) for row in GI_STRINGS)
	items.extend(unused_coil(address) for address in SPARE_DRIVERS)
	items.extend([synthetic_flipper(45, "right"), flipper_output(46, "right"), synthetic_flipper(47, "left"), flipper_output(48, "left")])
	items.extend(lamp_output(public) for public in sorted(LAMPS))
	items.sort(key=lambda item: (item["binding"]["group"], item["binding"]["device"]))
	return items


# ----------------------------------------------------------------------------------------------
# Mechanisms, relationships, displays, drivers, sources
# ----------------------------------------------------------------------------------------------

def sid(number: int) -> str:
	return f"switch.{slug(SWITCHES[number][0])}"


def did(address: int) -> str:
	return f"device.{slug(COILS[address][1])}"


def mechanism(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str, part: str | None = None) -> dict:
	item = {"id": mechanism_id, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": prov("validated", *refs)}
	if part:
		item["assembly_part_number"] = part
	return item


def mechanisms() -> list[dict]:
	return [
		mechanism(
			"mechanism.outhole", "Outhole and shooter feed", "kicker", [did(7)], [sid(8)],
			"A one-ball game with no trough: the ball drains into the outhole, closing switch 8, and the outhole kicker (public 7) serves it to the shooter alley, where the player launches it with the plunger. "
			"On a drain the ROM counts the bonus into the score, striking the 1000 chime (4) and toggling the coin lockout (18), and then kicks the ball if another ball is to be played. The drain that ends the game drops the flipper relay (19) and leaves the ball in the outhole, ready for the next credit. "
			"A credit with the ball in the outhole starts the game: it fires 7 and raises the flipper relay (19).",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AN-26-1200"),
		mechanism(
			"mechanism.top-saucer", "Top saucer", "kicker", [did(8)], [sid(32)],
			"A kick-out hole in the upper right. The ball resting on switch 32 scores the lit strike value (500 with none lit), advances the bonus three steps and is kicked out by public 8. The manual says the strike value then advances; in the retained runs it stayed where it was. "
			"The ROM fires the kicker by itself, so a recreation only has to hold the switch closed until the kick.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AO-27-1300"),
		mechanism(
			"mechanism.bowling-rack", "Ten-pin bowling rack", "other", [], [sid(n) for n in (17, 18, 19, 20, 21, 22, 23, 24, 26, 27)],
			"Ten star rollover buttons set in the playfield as a rack of bowling pins, pin 1 nearest the player, each with a lamp under its own insert. Nothing moves: a lit pin scores 1,000 and goes out, an unlit one is already down. "
			"Knocking out all ten is a strike, which scores the lit strike value, advances it and relights the rack; with no value lit it scores 500 and lights the 5,000. The standing pins are remembered from ball to ball, and option S29 ties 1 with 3, 2 with 5 and 8 with 9.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.abc-lanes", "Top A-B-C lanes", "other", [], [sid(3), sid(1), sid(2)],
			"Three top rollover lanes, A left, B centre and C right. Each scores 500, advances the bonus and puts out its lamp. In the retained runs (S30 off) the first set lit 2X, the bottom bumper's cap and 1,000 bumper scoring, the second 3X, "
			"the third 5X and the 5,000 lite, the fourth scored 5,000 and lit the special, and the fifth scored it. The B lane also lights the spinner and, while AUTO STRIKE WHEN LIT is on, scores and advances the strike value, or with none lit scores 500 more and lights the 5,000.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.spare-targets", "S-P-A-R-E targets", "other", [], [sid(33), sid(31), sid(30), sid(29), sid(28)],
			"Five stand-up targets down the right wall, S at the rear to E at the front, each scoring 500, advancing the bonus and putting out its lamp. The first set lights an EXTRA BALL return lane, the second the SPARE special and an outlane special, "
			"and later sets score the special.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="ASE-2911-20"),
		mechanism(
			"mechanism.side-target", "500 side target", "other", [], [sid(12)],
			"A single stand-up target of the same type on the left wall; it scores 500 and drives nothing else.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="ASE-2911-20"),
		mechanism(
			"mechanism.spinner", "Spinner", "other", [], [sid(25)],
			"A spinner gate in the upper left lane. Each revolution closes switch 25 for 10 points, or 1,000 once the B lane has lit it. While unlit it alternates the lit lanes and the automatic strike like every other 10-point closure.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="ASE-2250-52"),
		mechanism(
			"mechanism.lower-lanes", "Return lanes and outlanes", "other", [], [sid(5), sid(4), sid(35), sid(34)],
			"One return lane and one outlane per side. The return lanes score 500 and advance the bonus, the outlanes score 1,000; a lit return lane gives an extra ball and a lit outlane a special: a replay in replay mode, an extra ball in extra-ball mode. In novelty mode they score 20,000 and 50,000, and the manual gives the same points in extra-ball mode while SAME PLAYER SHOOTS AGAIN (43) is already lit. "
			"With options S24 and S32 off only one side is lit, and each 10-point closure moves it to the other.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.thumper-bumpers", "Three thumper bumpers", "other", [did(9), did(10), did(11)], [sid(39), sid(40), sid(38)],
			"Two bumpers at the top (left and right) and one below them in the centre (bottom). Each skirt switch makes the ROM fire its own coil: 39 fires 9, 40 fires 10 and 38 fires 11. "
			"They score 100, and the bottom one 1,000 once its cap lamp (42) is lit. The bottom one also toggles the automatic strike lamp (58) with every closure.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AN-26-1200"),
		mechanism(
			"mechanism.slingshots", "Two slingshots", "other", [did(12), did(14)], [sid(37), sid(36)],
			"The pair above the flippers, each with two leaf switches behind its rubber: 37 makes the ROM fire the left coil (12) and 36 the right (14). They score 10 and, like every 10-point closure, alternate the lit lanes and the automatic strike.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AN-26-1200"),
		mechanism(
			"mechanism.rebounds", "Left edge rebound switches", "other", [], [sid(14), sid(13)],
			"Two leaf switches behind rebound rubbers on the left edge: the 50 point one (14) between the spinner and the 500 side target, and the 10 point one (13) below that target.",
			S_MANUAL, S_RUNTIME),
		mechanism(
			"mechanism.flippers", "Two flippers", "other", ["device.left-flipper", "device.right-flipper", did(19)],
			["switch.left-flipper-button", "switch.right-flipper-button"],
			"Two flippers whose buttons switch the coils directly through the K1 relay (public 19), without a CPU input. The ROM raises the relay from game start to game over and drops it on a tilt.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, S_IPDB, part="AQ-25-500/34-5050"),
		mechanism(
			"mechanism.chime-box", "Four-tone chime box", "other", [did(2), did(3), did(4), did(5)], [],
			"Four chime coils in the cabinet, no sound board. The ROM plays its start-up tune, the \"Call to the Post\", on them at power-up and strikes them for scores, coins and the bonus count. The manual gives S8 as the switch for the power-up, game-up and other tunes; with S8 off both ROMs run still played the power-up tune, so S8 does not silence that one.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, S_IPDB),
	]


def relationships() -> list[dict]:
	items = [
		("rel.left-slingshot", "direct", sid(37), did(12)),
		("rel.right-slingshot", "direct", sid(36), did(14)),
		("rel.left-thumper-bumper", "direct", sid(39), did(9)),
		("rel.right-thumper-bumper", "direct", sid(40), did(10)),
		("rel.bottom-thumper-bumper", "direct", sid(38), did(11)),
		("rel.saucer", "pulse", sid(32), did(8)),
		("rel.outhole", "pulse", sid(8), did(7)),
		("rel.left-flipper", "relay_gated", "switch.left-flipper-button", "device.left-flipper"),
		("rel.right-flipper", "relay_gated", "switch.right-flipper-button", "device.right-flipper"),
	]
	return [{"id": rid, "kind": kind, "source": source, "destination": destination, "provenance": prov("validated", S_MANUAL, S_RUNTIME)} for rid, kind, source, destination in items]


def displays() -> list[dict]:
	refs = (S_CORE, S_MANUAL, S_RUNTIME)
	spatial = not_applicable("cabinet_or_service", S_CORE, S_MANUAL)
	items = [(f"display.player-{number}-score", f"Player {number} score, six digits", start, 6) for number, start in enumerate((2, 10, 18, 26), start=1)]
	items += [("display.credits", "Credits, two digits", 35, 2), ("display.ball-in-play-match", "Match and ball in play, two digits", 38, 2)]
	return [
		{"id": display_id, "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "provenance": prov("validated", *refs), "spatial": spatial}
		for index, (display_id, label, start, width) in enumerate(items)
	]


def drivers() -> list[dict]:
	return [
		{"id": "stk_sprs", "description": "Strikes and Spares", "year": "1978", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "The 1978 production ROM set (U2 740-16_2.716, U6 720-20_6.716) and the reference for this definition: GEN_BY17, six-digit displays (dispBy6), FLIP_SW(FLIP_L), chimes, no sound board. Pinned driver.c also notes that Bell's The Hunter used these ROMs; no driver of that machine belongs here."},
		{"id": "stk_sprb", "clone_of": "stk_sprs", "description": "Strikes and Spares (Free Play)", "year": "2008", "manufacturer": "Bally / Oliver", "flags": 0, "physical_compatibility": "compatible",
		 "variant_notes": (
			 "A Bally/Oliver replacement set (one 2732 game ROM st&s2732.u2 and a 2732 U6 72132fn.u6) for the same machine with a jumper change for the larger ROMs; its info.txt (SHA-256 0eaa1a58ec17117f420e1e0757daa068ff786ebcbab889ceff62598ee973ad0c) says free play is on when S17, S18 and S19 are all on, that credits then never fall below 01, and that player 1's display shows the version number after power-on. "
			 "In the retained runs it fires the same fourteen solenoid-test outputs in the same order, shows the same solenoid and switch numbers, blinks the same lamps in the lamp test and answers the same gameplay stimuli with the same points, coils and lamps. Player 1's display shows that version, 02, in turn with 00 until the start of a game clears it, where stk_sprs shows only 00. Free play was off in every run."
		 )},
		{"id": "stk_sprc", "clone_of": "stk_sprs", "description": "Strikes and Spares (Free Play+)", "year": "2018", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "compatible",
		 "variant_notes": (
			 "A 2018 replacement set of the same two 2716 sizes (U2 StrikesAndSpares_U2.2716 and U6 System-17_U6.2716, a system ROM it shares with a Mata Hari set) for the same machine. "
			 "PinMAME gives it the same generation, displays, flipper and input definition as stk_sprs. The authorized ROM library does not hold it, so it was not run; nothing here claims how its rules differ."
		 )},
	]


def excerpt_entries(source_id: str) -> list[dict]:
	seed = json.loads(EXCERPT_SEED_PATH.read_text(encoding="utf-8"))
	entries = []
	for item in seed["excerpts"]:
		if item["source"] != source_id:
			continue
		entry = {
			"id": f"excerpt.strikes-and-spares.{item['name']}",
			"locator": item["locator"],
			"path": f"{EXCERPT_DIR}/{item['name']}.md",
			"sha256": file_sha256(ROOT / EXCERPT_DIR / f"{item['name']}.md"),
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


# source -> (URI, acquisition time, retained file, SHA-256, attribution, what the photograph shows)
PHOTO_FOLDER = "by-machine/bally.strikes-and-spares.1978"
PINSIDE_GALLERY = "https://pinside.com/pinball/machine/strikes-and-spares/gallery"
PHOTO_RECORDS = {
	PHOTO_SOURCES["pinside-underside-8"]: (PINSIDE_GALLERY, "2026-12-23T14:39:04Z", "pinside-gallery/underside-8.jpg", "aea2ce0ce6a10957eb94ad00168e9680648a451b13fcf5be515cefd19c2ad8b9", "Pinside gallery contributor",
		"Pinside gallery photo IMG_3443.JPG, 2048x2731: the complete wired underside of a Strikes and Spares playfield, square on, player's end at the top."),
	PHOTO_SOURCES["pinside-underside-5"]: (PINSIDE_GALLERY, "2026-12-23T14:39:04Z", "pinside-gallery/underside-5.jpg", "7397e30b69433c746e6e9694a9ab22ecf3fd1c88857c19d46f96a4a418c6cb3e", "Pinside gallery contributor",
		"Pinside gallery photo, 2048x1536: the complete wired underside of another Strikes and Spares playfield, player's end at the left."),
	S_BARE: ("https://www.ipdb.org/images/2406/image-25.jpg", "2026-12-23T14:15:35Z", "ipdb-image-25.jpg", "0c720d59f1b495afa7ce4b0cb28570abf9fc7f963732fd89daff9777082b2028", "Internet Pinball Database contributor",
		"IPDB 2406 photo of the blank lower playfield, 1024x710: the same board, down to its grain and scuffs, as the retained table's playfield picture, which shows that the picture is a photograph of a real playfield."),
	S_LIT[0]: (PINSIDE_GALLERY, "2026-12-23T16:20:00Z", "pinside-gallery/playfield-lit-49.jpg", "213e44a6a4c2b6ad6760087bef6b5ff063a527d8f07261494620f031dc790cfc", "Pinside gallery contributor",
		"Pinside gallery photo, 1024x768: a powered game from the player's left. Both upper bumper caps glow from inside; the bottom bumper's cap is dark."),
	S_LIT[1]: (PINSIDE_GALLERY, "2026-12-23T16:20:00Z", "pinside-gallery/playfield-lit-51.jpg", "4a2b6218f1d7acd36e8852e4c24c6300b3b6d593fd6795c5d49a367e78540530", "Pinside gallery contributor",
		"Pinside gallery photo, 1024x768: a powered game from its left side. Both upper bumper caps glow from inside; the bottom bumper's cap is dark."),
}


def photo_sources() -> list[dict]:
	items = []
	for source, (uri, acquired, path, sha256, attribution, locator) in PHOTO_RECORDS.items():
		reads = f" The pixel reads and the fit are in tools/seeds/bally/{SLUG}-photo-register.json." if source in PHOTO_SOURCES.values() else ""
		items.append({
			"id": source, "kind": "human_review", "uri": uri, "acquired_at": acquired, "sha256": sha256, "original_filename": path.rsplit("/", 1)[-1],
			"locator": f"{locator} Retained as external:pinmame-manuals/{PHOTO_FOLDER}/{path}.{reads}",
			"license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": attribution,
			**({"excerpts": excerpt_entries(source)} if excerpt_entries(source) else {}),
		})
	return items


def sources() -> list[dict]:
	folder = "external:pinmame-manuals/by-machine/bally.strikes-and-spares.1978"
	return [
		{"id": S_CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": "PinmameGetGames entries stk_sprs, stk_sprb and stk_sprc (both clones of stk_sprs); acquired_at is the pinned revision's commit time", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": (
			 "src/wpc/by35games.c lines 18-22 (dispBy6 layout) and 237-259 (the three drivers: INITGAME GEN_BY17, dispBy6, FLIP_SW(FLIP_L), no sound board, GAME_USES_CHIMES); src/wpc/driver.c lines 176-178 (BY17-740, dated 06/78, 10/08 and 12/18) and 397 (The Hunter); "
			 "src/wpc/by35.c (PIA handlers, by35_lampStrobe, the -7 to -5 diagnostic inputs at lines 477-484, core_updateSw(core_getSol(19))); "
			 "src/wpc/core.c lines 1793-1870 (core_updateSw: the flipper column and the synthetic flipper outputs), 2832-2838 (flipMask) and 2208 (core_swSeq2m: public = matrix index - 7); "
			 "src/wpc/core.h line 332 (CORE_FLIPPERSWCOL 11), lines 351-358 (the eight flipper-column bits). acquired_at is the pinned revision's commit time"
		 ),
		 "license": "BSD-3-Clause for src/wpc/by35games.c, by35.c and by35.h, whose first line carries the marker; PinMAME old MAME license for the unmarked src/wpc/core.c, core.h and driver.c (pinned LICENSE)", "attribution": "PinMAME contributors"},
		{"id": S_PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by17.json", "revision": PROFILE_REVISION, "acquired_at": PROFILE_COMMITTED_AT,
		 "locator": "Controller profile pinmame.by17 as last changed at the revision given: public ranges for switches (-7..-5, 1..48, 81..88), option switches 1..32, solenoids 1..15, 17..20 and 45..48, and lamps; momentary address = selector + 1, continuous outputs at 17-20, the synthetic flipper pairs 45/46 and 47/48, and the profile-local identities 1..4 for general illumination, which no controller output drives",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors"},
		{"id": S_IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=2406", "acquired_at": "2026-12-23T14:15:06Z", "sha256": IPDB_PAGE_SHA, "original_filename": "ipdb2406.html",
		 "locator": "IPDB machine id 2406: Strikes and Spares, Bally Manufacturing Corporation, project date August 11, 1977, manufactured June 1978, model number 1135-E, MPU Bally AS-2518-17, 12,820 units (confirmed); design Gary Gayton, art Kevin O'Connor.",
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database", "rights": "Rights not asserted; the retained copy is kept locally for curation", "excerpts": excerpt_entries(S_IPDB)},
		{"id": S_MANUAL, "kind": "manual", "uri": f"{folder}/Bally_1978_Strikes_and_Spares_Manual_w_Schematics.pdf", "sha256": MANUAL_SHA, "original_filename": "Bally_1978_Strikes_and_Spares_Manual_w_Schematics.pdf",
		 "source_id": "ipdb.2406", "acquired_at": "2026-12-23T14:15:48Z", "rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed",
		 "locator": (
			 "50-page image-only scan of the Bally game #1135-E Strikes and Spares instructions, FO-587, with paginated schematics, from https://www.ipdb.org/files/2406/Bally_1978_Strikes_and_Spares_Manual_w_Schematics.pdf. "
			 "PDF pages 4-5: installation and general operation; 7-11: features, scoring and game adjustments; 12: Figure II playfield parts; 15: recommended settings; 16: self tests; 20: solenoid and switch identification; 21: Figure V switch and solenoid locations; 22-23: assembly adjustments and parts list."
		 ),
		 "license": "NOASSERTION", "attribution": "Bally Manufacturing Corporation; hosted by IPDB", "excerpts": excerpt_entries(S_MANUAL)},
		{"id": S_SCHEMATIC, "kind": "manual", "uri": f"{folder}/Bally_1978_Strikes_and_Spares_Schematic_Diagram_paginated_but_not_split_into_halves.pdf", "sha256": SCHEMATIC_SHA,
		 "original_filename": "Bally_1978_Strikes_and_Spares_Schematic_Diagram_paginated_but_not_split_into_halves.pdf", "source_id": "ipdb.2406", "acquired_at": "2026-12-23T14:15:50Z",
		 "rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed",
		 "locator": (
			 "9-page scan of the game's schematic sheets, from https://www.ipdb.org/files/2406/Bally_1978_Strikes_and_Spares_Schematic_Diagram_paginated_but_not_split_into_halves.pdf. PDF page 2: lamp driver A5 W-1182-8c; 3: solenoid driver A3 W-1183-8c; "
			 "5: plug connectors W-1187-4c (8 is a second copy); 7: cabinet wiring W-1186-4c; 9: playfield switch matrix, coils and lamps W-1192-4c."
		 ),
		 "license": "NOASSERTION", "attribution": "Bally Manufacturing Corporation; hosted by IPDB", "excerpts": excerpt_entries(S_SCHEMATIC)},
		*photo_sources(),
		{"id": S_LIBRARY, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/bally/{SLUG}/library/Bally.vbs", "sha256": BALLY_VBS_SHA, "acquired_at": "2026-10-31T09:48:34Z",
		 "locator": f"Bally.vbs (header 'Last Updated in VBS v3.61') and core.vbs (SHA-256 {CORE_VBS_SHA}), the VPinMAME libraries the table loads: cabinet-switch constants (lines 21-37), flipper key handlers and core.vbs's flipper solenoid constants (lines 2862-2865).",
		 "license": "NOASSERTION", "attribution": "VPinMAME contributors", "excerpts": excerpt_entries(S_LIBRARY)},
		{"id": S_TABLE_SCRIPT, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/bally/{SLUG}/{TABLE_NAME}/script.vbs", "sha256": EMBEDDED_SCRIPT_SHA, "known_working": True, "acquired_at": "2026-12-23T14:14:18Z",
		 "locator": "The retained table's embedded script (820 lines): cGameName stk_sprs, SolCallback and flipper callbacks (lines 27-54), tilt, trough and saucer (92-106), switch handlers (132-191), lamp bindings (224-283), the option-switch form (482-506) and slingshots (519-540).",
		 "license": "NOASSERTION", "attribution": "32assassin; Inkochnito (option-switch form)", "excerpts": excerpt_entries(S_TABLE_SCRIPT)},
		{"id": S_CORPUS, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{CORPUS_REVISION}/Strikes%20And%20Spares%20%28Bally%201978%29%202.0.vbs",
		 "revision": CORPUS_REVISION, "sha256": CORPUS_SCRIPT_SHA, "known_working": True, "acquired_at": CORPUS_COMMITTED_AT,
		 "locator": "Strikes And Spares (Bally 1978) 2.0.vbs, a later table's script for the same ROM, used only to compare the thumper bumper switches (Bumper1 40, Bumper2 39, Bumper3 38); its geometry is not retained, so which bumper each name stands for is not known. acquired_at is the pinned corpus revision's commit time.",
		 "license": "NOASSERTION", "attribution": "HiRez00 and Apophis (2023 update, script header); vpxtable_scripts contributors"},
		{"id": S_TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/bally/{SLUG}/{TABLE_NAME}.vpx", "sha256": SEED["table_sha256"], "original_filename": f"{TABLE_NAME}.vpx", "known_working": True, "acquired_at": "2026-12-23T14:14:18Z",
		 "locator": (
			 f"32assassin's VPX version 1.1 (18,444,288 bytes), copied from the user's tables archive; vpxtool git:v0.33.3 extraction of {EXTRACTION_FILE_COUNT} files and {EXTRACTION_BYTE_COUNT:,} bytes, canonical manifest {SEED['extraction_manifest_sha256']}; "
			 f"playfield bounds left=0 top=0 right={BOUNDS['right']:g} bottom={BOUNDS['bottom']:g}, so normalized coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g}. Every object used is frozen in tools/seeds/bally/{SLUG}-spatial.json."
		 ),
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "32assassin", "excerpts": excerpt_entries(S_TABLE)},
		{"id": S_CALLOUTS, "kind": "human_review", "uri": f"internal:tools/seeds/bally/{SLUG}-callouts.json", "sha256": file_sha256(CALLOUT_SEED_PATH), "acquired_at": "2026-12-23T14:32:13Z",
		 "locator": "Independent pixel reads of every numbered callout on the manual's Figure V (PDF page 21, printed page 18), with the fit, checks and exclusions that tools/drawing_callouts.py evaluates; acquired_at is the time the page render was made.",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors, read from Bally Manufacturing Corporation's drawing"},
		{"id": S_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": "2026-12-23T14:59:42Z",
		 "locator": "Pinned LibPinMAME harness runs from empty NVRAM: the solenoid test of stk_sprs and stk_sprb paired with its displayed numbers, the switch test over the matrix addresses, and gameplay, rack, S-P-A-R-E, lane, award, four-player and tilt probes. Raw runs, scenarios and hashes are listed in the summary; acquired_at is the time its retained run manifest was written.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
	]


# The cap bulb and the coil of the bottom bumper share one drawn part, so the bulb is checked in the coil's place in a second evaluation of the same reads.
BUMPER_LAMP, BUMPER_COIL = "lamp.bottom-thumper-bumper.emitter", "device.bottom-thumper-bumper.effect"
LAMP_CALLOUT_SEED = {**CALLOUT_SEED, "checks": {(BUMPER_LAMP if key == BUMPER_COIL else key): value for key, value in CALLOUT_SEED["checks"].items()}}


def build_definition() -> tuple[dict, dict, dict]:
	definition = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Strikes and Spares", "manufacturer": "Bally", "year": 1978, "kind": "physical_pinball",
			"ipdb_id": 2406, "opdb_id": "GrleW-MYeod",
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
		"controller": {"platform": "pinmame.by17", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": all_inputs(),
		"outputs": all_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": sources(),
		"knowledge": {"path": f"knowledge/bally/{SLUG}.md", "status": "complete"},
		"conflicts": [],
	}
	lamp_check = drawing_callouts.apply_to_definition(definition, LAMP_CALLOUT_SEED, S_CALLOUTS)
	callouts = drawing_callouts.apply_to_definition(definition, CALLOUT_SEED, S_CALLOUTS)
	if unvalidated(definition):
		definition["coverage"].update(status="partial", missing=["spatial_placement"])
		definition["coverage"]["dimensions"]["spatial_placement"] = "observed"
		definition["knowledge"]["status"] = "partial"
	return definition, callouts, lamp_check


# Parts this close together are one assembly: a bumper's coil, skirt switch and cap bulb, or a lane slot and its switch.
ASSEMBLY_RADIUS = 0.02


def held_out_assemblies(definition: dict, seed: dict, only: set[str] | None = None) -> list[dict]:
	"""Re-check every placement that shares its place with another checked one or with a control, on fits without them.

	Two placements of one assembly, or a placement and a control on the same part, would otherwise
	confirm each other. Raises when a placement no longer agrees once the rest of its assembly is out.
	"""
	points = drawing_callouts.placements_of(definition)
	near = lambda a, b: drawing_callouts.distance(a, b) < ASSEMBLY_RADIUS
	items = []
	for key, check in sorted(seed["checks"].items()):
		if key not in points or (only is not None and key not in only):
			continue
		page = seed["pages"][check["page"]]
		twins = sorted(other for other in seed["checks"] if other != key and other in points and near(points[other], points[key]))
		controls = [control for control in page["controls"] if not near(control["xy"], points[key])]
		if not twins and len(controls) == len(page["controls"]):
			continue
		reduced = {
			**seed, "checks": {other: value for other, value in seed["checks"].items() if other not in twins},
			"pages": {**seed["pages"], check["page"]: {**page, "controls": controls}},
		}
		decision = drawing_callouts.evaluate(reduced, points)["placements"][key]
		if not decision["agrees"]:
			raise SystemExit(f"{key}: Figure V confirms it only with help from its own assembly: {decision}")
		items.append({
			"placement": key, "without_placements": twins, "without_controls": [control["feature"] for control in page["controls"] if control not in controls],
			"control_offset": decision["control_offset"], "callout_offset": decision["callout_offset"],
		})
	return items


def placed(definition: dict) -> list[dict]:
	return [item for collection in ("inputs", "outputs") for device in definition[collection] for item in (device.get("spatial") or {}).get("placements", [])]


def unvalidated(definition: dict) -> list[str]:
	return sorted(item["id"] for item in placed(definition) if item["provenance"]["status"] != "validated")


def rim_prediction(read: str | None = None) -> float:
	"""How far the first underside's fit without its rim holes puts one of them, or the worst, from the picture's read."""
	points = {name: (item["x"], item["y"]) for name, item in OBJECTS.items()}
	controls = PHOTO_SEED["pages"]["pinside-underside-8"]["controls"]
	pairs = list(zip((control.get("read", "") for control in controls), playfield_register._pairs(PHOTO_SEED, "pinside-underside-8", points)))
	fit = playfield_register.homography([pair for name, pair in pairs if not name.startswith("hole-rim-")])
	offsets = {name: playfield_register.distance(playfield_register.project(fit, pixel), target) for name, (pixel, target) in pairs if name.startswith("hole-rim-")}
	return round(max(offsets.values()) if read is None else offsets[read], 4)


def build_report(definition: dict, callouts: dict, lamp_check: dict) -> tuple[dict, str]:
	by_status: dict[str, int] = {}
	for item in placed(definition):
		by_status[item["provenance"]["status"]] = by_status.get(item["provenance"]["status"], 0) + 1
	reasons: dict[str, dict[str, list[int]]] = {"inputs": {}, "outputs": {}}
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			if device["spatial"]["status"] == "not_applicable":
				key = f"{device['binding']['group']}:{device['binding']['device']}"
				reasons[collection].setdefault(device["spatial"]["reason"], []).append(key)
	counts = {reason: sum(len(reasons[collection].get(reason, [])) for collection in reasons) for reason in sorted({*reasons["inputs"], *reasons["outputs"]})}
	open_items = unvalidated(definition)
	status = definition["coverage"]["status"]
	offsets = lambda item: [check["offset"] for check in item["checks"]]
	largest = max(max(offsets(item)) for item in REGISTER["positions"].values())
	(lamp_decision,) = held_out_assemblies(definition, LAMP_CALLOUT_SEED, {BUMPER_LAMP})
	illumination = {key: item for key, item in sorted(REGISTER["positions"].items()) if key.startswith("gi.")}
	used_positions = sorted(key for key in REGISTER["positions"] if key not in illumination)
	held_out = held_out_assemblies(definition, CALLOUT_SEED)
	projections = [
		{"devices": ["switch.outhole", "device.outhole-kicker"], "class": "one assembly: the switch and the kicker share the outhole opening in the apron wood"},
		{"devices": ["device.left-slingshot", "device.right-slingshot"], "class": "hidden coil projected onto the centre of the table's slingshot wall"},
		{"devices": ["switch.right-slingshot", "switch.left-slingshot"], "class": "two parallel contacts on one address, one placement per contact at its hole through the wood"},
		{"devices": ["switch.saucer", "device.saucer-kicker", "device.left-thumper-bumper", "device.right-thumper-bumper", "device.bottom-thumper-bumper", "switch.left-thumper-bumper", "switch.right-thumper-bumper", "switch.bottom-thumper-bumper"],
		 "class": "coil and switch of one assembly at that assembly's centre"},
		{"devices": ["gi.general-illumination"], "class": "the bulb of each upper thumper bumper placed at the bumper's centre, which its cap holds; every other socket is placed where it was measured"},
	]
	excluded = [
		"The insert lights l1-l60 are overlays with no bulb and mark no socket; the photo register does not use them. Lights l4 and l5 lie on each other's inserts.",
		"L59 is a bulb light with no bulb model; the drilled hole is used.",
		"GI_1-GI_36, GI_Bumper_1, GI_Bumper_2 and the GI_LaneGuide lights are general illumination, whose sockets are measured on the photographs instead. GI_31-GI_34, on the right wall, mark no socket: the real ones there sit on the S, A and E target brackets. The table has no light for the socket beside the right bumper.",
		"RubberTemp1 and RubberTemp3 are the rubbers beside the rebound switches 13 and 14, not the switches.",
		"Drain and BallRelease are the table's own ball-handling helpers.",
	]
	report = {
		"format": "pinmame-spatial-audit" if status == "author_ready" else "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": MACHINE_ID,
		"status": status,
		"coordinate_convention": {
			"space": "playfield", "x": "x/952; 0=left, 1=right in player view", "y": "y/1974; 0=rear/backglass end, 1=apron end in player view",
			"source_bounds": BOUNDS,
		},
		"coverage": {"status": status, "missing": definition["coverage"]["missing"]},
		"definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
		"transformation": SEED["transformation"],
		"source_hashes": {
			"vpx_table_sha256": SEED["table_sha256"], "extraction_manifest_sha256": SEED["extraction_manifest_sha256"], "spatial_seed_sha256": file_sha256(SPATIAL_SEED_PATH),
			"photo_register_seed_sha256": file_sha256(PHOTO_SEED_PATH), "callout_seed_sha256": file_sha256(CALLOUT_SEED_PATH), "manual_sha256": MANUAL_SHA, "schematic_sha256": SCHEMATIC_SHA,
		},
		"extraction": {"tool": "vpxtool git:v0.33.3", "file_count": EXTRACTION_FILE_COUNT, "byte_count": EXTRACTION_BYTE_COUNT, "manifest_game": EXTRACTION_GAME},
		"placement_count": len(placed(definition)),
		"placement_status_counts": dict(sorted(by_status.items())),
		"not_applicable_counts": counts,
		"not_applicable_inputs": reasons["inputs"],
		"not_applicable_outputs": reasons["outputs"],
		"photo_register": {
			"rule": (
				"The retained table's playfield picture is a rectified photograph of a real bare playfield, so its pixels are table coordinates and need no fit. Each underside photograph is fitted to that frame with a least-squares homography over at least "
				f"{playfield_register.MIN_CONTROLS} controls. Every check of a position on another page must lie within {PHOTO_SEED['limit']} normalized, or generation fails, and a fit leaves out all controls within {playfield_register.HOLD_OUT} of the position it measures or checks. "
				"A position is enclosed when the remaining controls surround it both where it is measured and in at least one photograph that checks it; the register validates only enclosed positions. The outhole is not one; Figure V validates it."
			),
			"limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "retained_artifacts": PHOTO_SEED["retained_artifacts"], "pages": REGISTER["pages"],
			"positions": {key: item for key, item in REGISTER["positions"].items() if key not in illumination},
		},
		"general_illumination": {"device": "gi.general-illumination", "sockets": illumination, "cap_bulbs": {f"gi.{key}": {"x": at(name)[0], "y": at(name)[1], "table_object": name} for key, name in ILLUMINATION_CAPS.items()}, "cap_evidence": ILLUMINATION_CAP_EVIDENCE,
			"open_holes": REGISTER["open_holes"],
		},
		"callout_check": drawing_callouts.summary(CALLOUT_SEED, callouts, CALLOUT_SEED_PATH.relative_to(ROOT).as_posix(), file_sha256(CALLOUT_SEED_PATH)),
		"bumper_lamp_check": {"placement": BUMPER_LAMP, "in_place_of": BUMPER_COIL, "label": lamp_check["placements"][BUMPER_LAMP]["label"], "agrees": True, "control_offset": lamp_decision["control_offset"], "callout_offset": lamp_decision["callout_offset"]},
		"callout_held_out_assemblies": held_out,
		"callout_exclusions": CALLOUT_SEED["excluded_checks"],
		"projections": projections,
		"excluded_objects": excluded,
		"unresolved": open_items,
		"promotion_decision": (
			"Author ready: every playfield device has a validated placement, from the photo register or from a table object that Figure V's callouts or a photograph confirms, and no authoring question is open."
			if status == "author_ready" else "Not promotable: the placements listed as unresolved have no confirming evidence."
		),
	}
	page_rows = [
		f"| `{key}` | {PHOTO_SEED['pages'][key]['locator']} | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in REGISTER["pages"].items()
	]
	summary = report["callout_check"]
	lines = [
		"# Strikes and Spares (Bally 1978) spatial audit",
		"",
		f"Coverage: **{status}**. {report['promotion_decision']}",
		"",
		f"The coordinate frame is the retained `{TABLE_NAME}.vpx` (32assassin, version 1.1) at SHA-256 `{SEED['table_sha256']}`, extracted with vpxtool git:v0.33.3 "
		f"({EXTRACTION_FILE_COUNT} files, {EXTRACTION_BYTE_COUNT:,} bytes, canonical manifest `{SEED['extraction_manifest_sha256']}`). Its bounds are `left=0 top=0 right={BOUNDS['right']:g} bottom={BOUNDS['bottom']:g}`, "
		f"so table coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g} rounded to six places; measured coordinates carry three.",
		"",
		f"There are {len(placed(definition))} placements: {', '.join(f'{count} {name}' for name, count in sorted(by_status.items()))}. Every other device carries a controlled `not_applicable` record "
		f"({', '.join(f'{count} {reason}' for reason, count in counts.items())}).",
		"",
		"## Lamp sockets measured on photographs",
		"",
		"The table draws its inserts as lights without bulbs, which mark no socket, and the manual has no lamp drawing. The sockets were therefore measured on photographs. "
		"The frame is the table's own playfield picture: a rectified photograph of a real bare playfield, with every drilled hole and the printed number 1135-E, and the same board as IPDB image 25. The evidence for what sits below the wood is two photographs of other machines' wired undersides. "
		"Independent readers took the pixels without seeing any table or definition data. Each underside is fitted to the picture through parts visible from both sides, such as rollover slots, pin buttons, drilled lamp holes, board corners and the screw holes in the board's rim.",
		"",
		"| Page | Photograph | Controls | Largest residual | Largest leave-one-out |",
		"| --- | --- | ---: | ---: | ---: |",
		*page_rows,
		"",
		f"{len(used_positions)} positions come from this register: {sum(1 for key in used_positions if key.startswith('lamp.'))} lamp sockets, the two rebound switches, both contacts of each slingshot, the panel tilt, the outhole and, as a check on the table's own points, the saucer, the left bumper and the two flipper shafts. "
		f"Each is confirmed on another page, and the largest offset is {largest} against a limit of {PHOTO_SEED['limit']} normalized; generation fails beyond it. "
		"The controls enclose every position a device uses except the outhole, which lies at the front edge of the wood. It is measured in the picture, so only its check below is an extrapolation, and it rests on Figure V as well: callouts 08 and SOL 01 confirm it, each on a fit without the other. "
		"The photographs also settle the table's swapped lights: the R and E sockets follow the printed letters, so l4 and l5 are on each other's inserts.",
		"",
		"## Figure V check",
		"",
		f"The manual's Figure V numbers every playfield switch and solenoid. {summary['validated']} of {summary['checked']} checked placements agree with their own callout within {summary['limit']} normalized under both fits of `tools/drawing_callouts.py`. "
		f"The bottom bumper's cap bulb is checked against the same bumper's solenoid callout in the coil's place, {max(lamp_decision['control_offset'], lamp_decision['callout_offset']):.3f} from it.",
		"",
		f"{len(held_out)} checked placements share their place with another checked part of the same assembly, or are themselves a control of the fit (the lane slots). Each was checked again on fits without the rest of its assembly: "
		f"all agree, the largest offset being {max(max(item['control_offset'], item['callout_offset']) for item in held_out)}.",
		"",
		"Placements left out of this check, all confirmed by the photo register instead:",
		"",
		*(f"- `{key}`: {why}." for key, why in CALLOUT_SEED["excluded_checks"].items()),
		"",
		"## General illumination",
		"",
		f"The playfield string `gi.general-illumination` has {len(illumination) + len(ILLUMINATION_CAPS)} bulbs. {ILLUMINATION_NOTE} The back box and coin door strings have their own devices and no playfield position.",
		"",
		f"{len(illumination)} sockets are measured: {sum(1 for key in illumination if not key.endswith('-target'))} at their drilled holes in the playfield picture, and the three on the brackets of the S, A and E targets on the first underside photograph. "
		"Each is confirmed on an underside photograph. "
		+ ("The controls enclose all of them. At the rim that rests on the screw holes drilled through the board, which show from both sides. "
			f"A fit of the first underside without those holes already predicts each of them within {rim_prediction()}. The hole in the rear left corner lies in worn paint in the picture; the same fit puts the underside's hole {rim_prediction('hole-rim-rear-left')} from it." if all(item["enclosed"] for item in illumination.values()) else "The controls do not enclose the ones marked as extrapolated, which keeps the record partial.") + " The offsets:",
		"",
		"| Socket | x | y | Check offsets |",
		"| --- | ---: | ---: | --- |",
		*(f"| `{key}` | {item['x']} | {item['y']} | {', '.join(str(value) for value in offsets(item))}{'' if item['enclosed'] else ' (extrapolated)'} |" for key, item in illumination.items()),
		"",
		ILLUMINATION_CAP_EVIDENCE + f" The photographs are the sources {' and '.join(S_LIT)}." + " The bulbs are " + " and ".join(f"`gi.{key}` ({at(name)[0]:.3f}, {at(name)[1]:.3f})" for key, name in ILLUMINATION_CAPS.items()) + ".",
		"",
		f"The inventory is closed from the wood's side. A reader listed every hole of lamp size or larger in the playfield picture, {len(REGISTER['open_holes'])} in all. "
		f"{sum(1 for hole in REGISTER['open_holes'] if hole.get('position', '').startswith('gi.'))} are illumination sockets; the others are the kick-out hole, the slingshot and rebound switches, the flipper shafts, the credit window lamp, the spinner's switch blade and two holes in the front apron wood. No hole is left over. "
		"The underside photograph was read again for sockets by another reader, whose only other entries are the bulbs of the credit window and of lamps 21, 37, 53 and 58. The sockets of the S, A and E targets stand in the targets' own cut-outs; the P and R targets carry none on either machine.",
		"",
		"## Projections",
		"",
		*(f"- {', '.join(f'`{device}`' for device in item['devices'])}: {item['class']}." for item in projections),
		"",
		"## Excluded objects",
		"",
		*(f"- {item}" for item in excluded),
		"",
		*(["## Unresolved", "", *(f"- `{item}`" for item in open_items), ""] if open_items else []),
	]
	return report, "\n".join(lines)


def build_knowledge() -> str:
	return KNOWLEDGE_SOURCE_PATH.read_text(encoding="utf-8")


def _source_root() -> Path:
	root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not root:
		raise SystemExit("PINMAME_VPX_SOURCES_ROOT is required to write or verify the retained Strikes and Spares extraction manifest")
	return Path(root)


def write_extraction_manifest() -> str:
	from build_external_evidence_manifest import write_manifest

	return write_manifest(_source_root() / EXTRACTION_RELATIVE_PATH, EXTRACTION_GAME)


def verify_extraction() -> str:
	"""Recompute the retained extraction's canonical manifest and refuse any identity that is not the pinned one."""
	from build_external_evidence_manifest import build_manifest, check_manifest

	extracted = _source_root() / EXTRACTION_RELATIVE_PATH
	digest = check_manifest(extracted, EXTRACTION_GAME)
	files = build_manifest(extracted, EXTRACTION_GAME)["files"]
	identity = (len(files), sum(item["size"] for item in files), digest)
	if identity != (EXTRACTION_FILE_COUNT, EXTRACTION_BYTE_COUNT, SEED["extraction_manifest_sha256"]):
		raise SystemExit(f"Strikes and Spares retained extraction identity mismatch: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")
	return digest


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


def author_ready_refusal(explicit: Path | None, target: Path, definition: bytes, writing: bool) -> str | None:
	"""Why this run must not touch the author-ready tree, or None.

	Checked before anything is written or removed. A build that is not author ready is refused before
	this: demoting a definition is a reviewed change, never a side effect of regeneration. An explicit
	``--definition`` exists for test copies and may never point into ``machines/author-ready/``, and an
	author-ready definition whose bytes differ from the build is never overwritten.
	"""
	if explicit is not None and inside(explicit, AUTHOR_READY_DIR):
		return f"refusing: --definition {shown(explicit)} points into {shown(AUTHOR_READY_DIR)}; use a copy outside the author-ready tree"
	if explicit is not None and explicit.resolve() == PARTIAL_PATH.resolve():
		return f"refusing: --definition {shown(explicit)} is the path of the retired partial definition"
	if writing and target.exists() and target.read_bytes() != definition:
		return f"refusing to overwrite a changed author-ready definition: {shown(target)}"
	return None


def output_refusal(target: Path, others: dict[str, Path]) -> str | None:
	"""Why the note and report paths are unsafe, or None: they may not meet each other, the definition or the author-ready tree."""
	seen = {PARTIAL_PATH.resolve(): "the retired partial definition", AUTHOR_READY_PATH.resolve(): "the author-ready definition", target.resolve(): "the definition"}
	for option, path in others.items():
		if path.resolve() in seen:
			return f"refusing: {option} {shown(path)} is also the path of {seen[path.resolve()]}"
		if inside(path, AUTHOR_READY_DIR):
			return f"refusing: {option} {shown(path)} points into {shown(AUTHOR_READY_DIR)}, which holds definitions only"
		seen[path.resolve()] = option
	return None


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--definition", type=Path, default=None, help="definition path to check or write instead of the canonical one (tests use a copy)")
	parser.add_argument("--knowledge", type=Path, default=KNOWLEDGE_PATH)
	parser.add_argument("--report-json", type=Path, default=REPORT_JSON_PATH)
	parser.add_argument("--report-md", type=Path, default=REPORT_MD_PATH)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="fail on drift; never write")
	mode.add_argument("--regenerate", action="store_true", help="rewrite the artifacts")
	mode.add_argument("--write-extraction-manifest", action="store_true", help="write the retained full-file VPX extraction manifest")
	mode.add_argument("--verify-extraction", action="store_true", help="verify the retained extraction against its pinned manifest identity")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		print(f"Strikes and Spares extraction manifest written: {write_extraction_manifest()}")
		return 0
	if args.verify_extraction:
		print(f"Strikes and Spares retained extraction matches its pinned manifest identity: {verify_extraction()}")
		return 0
	built, callouts, lamp_check = build_definition()
	status = built["coverage"]["status"]
	target = args.definition or AUTHOR_READY_PATH
	definition = canonical_bytes(built)
	if status != "author_ready":
		open_items = ", ".join(unvalidated(built))
		print(f"refusing: this build is {status} ({open_items}), and the knowledge note describes an author-ready record; demote it through a reviewed change that revises the note", file=sys.stderr)
		return 2
	refusal = author_ready_refusal(args.definition, target, definition, writing=args.regenerate)
	if refusal:
		print(refusal, file=sys.stderr)
		return 2
	if PARTIAL_PATH.exists():
		print(f"refusing: a partial definition of the machine exists at {shown(PARTIAL_PATH)}; this tool never deletes a definition, so remove it by hand", file=sys.stderr)
		return 2
	collision = output_refusal(target, {"--knowledge": args.knowledge, "--report-json": args.report_json, "--report-md": args.report_md})
	if collision:
		print(collision, file=sys.stderr)
		return 2
	note = build_knowledge().encode("utf-8")
	report, report_md = build_report(built, callouts, lamp_check)
	outputs = ((args.knowledge, note), (args.report_json, canonical_bytes(report)), (args.report_md, report_md.encode("utf-8")), (target, definition))
	if args.check:
		drifted = False
		for path, want in outputs:
			if not path.exists() or path.read_bytes() != want:
				print(f"canonical content mismatch: {path}", file=sys.stderr)
				drifted = True
		if drifted:
			return 1
		print("Strikes and Spares definition, knowledge note and spatial report match the deterministic curator.")
		return 0
	for path, want in outputs:
		write_bytes(path, want)
		print(f"wrote {shown(path)}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
