#!/usr/bin/env python3
"""Deterministic curator for Bally Evel Knievel (1977).

Regenerates the definition, its knowledge note and its spatial audit report from the tables below and
the pinned seeds, so the artifacts reproduce byte for byte and drift is detected. ``--check`` refuses
drift and never writes; ``--regenerate`` writes. Generation never reads the external evidence roots;
``tests/test_evel_knievel.py`` rechecks the seeds against them when they are present.
``--write-extraction-manifest`` and ``--verify-extraction`` write and check the canonical full-file
manifest of the retained table extraction under ``PINMAME_VPX_SOURCES_ROOT``.

The tables are the curated result of the evidence in the priority the runbook sets out: the ROM's own
self tests and gameplay for the public-address translation and runtime semantics, the factory manual
and schematics for construction, wiring and the printed identification numbers, the retained table for
runtime bindings and the coordinate frame, and pinned PinMAME for emulator topology. Three facts here
look like tidy-ups and are not:

- the printed solenoid numbers are self-test numbers, not public addresses (the ROM pairs them);
- the retained table numbers its five drop targets from the front, the manual from the rear, so
  switch 1 is placed at the table's object SW5;
- the lamp positions are the sockets themselves, measured on photographs of a bare board and a wired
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

MACHINE_ID = "bally.evel-knievel.1977"
SLUG = "evel-knievel-1977"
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
OPTION_SEED_PATH = SEEDS / f"{SLUG}-option-switch-reads.json"
KNOWLEDGE_SOURCE_PATH = SEEDS / f"{SLUG}-knowledge.md"
RUNTIME_SUMMARY = f"evidence/runtime/by17/{SLUG}-harness.json"
EXCERPT_DIR = f"evidence/excerpts/{MACHINE_ID}"
TABLE_NAME = "Evel Knievel (Bally 1977) HF 32A v4.0.1"
EXTRACTION_RELATIVE_PATH = Path("bally") / SLUG / TABLE_NAME
EXTRACTION_GAME = "evelknie"
EXTRACTION_FILE_COUNT = 764
EXTRACTION_BYTE_COUNT = 37848883

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PINMAME_COMMITTED_AT = "2026-10-25T20:16:49Z"
PROFILE_REVISION = "42ed3c7c2b42b622a5edc86f9b4e7b4ee6d122dd"
PROFILE_COMMITTED_AT = "2026-12-23T17:20:26Z"
CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
CORPUS_COMMITTED_AT = "2026-07-07T06:37:05Z"
CORPUS_SCRIPT_SHA = "ba11b0567da8d91afb9fe6bf2bc75d42ca914abf2cc6d3a602dc5d10b3fff8f3"
CORPUS_LATER_SCRIPT_SHA = "8885b6bd216c5c5cd3a2cabc2fcca4c245c599d4a009b614d283c18d9e852f8f"
EMBEDDED_SCRIPT_SHA = "054424c103ed7a24230af91daf5431daad9ca3730f53b44e416198a307d81046"
MANUAL_SHA = "38fc2de21299d199c859700350e5c6a9b27eba002a3d0dab75b1550cec71e04a"
IPDB_PAGE_SHA = "a65ccdba647b637b1f4c2e0ba89a5887e5473ff37a2a52066334d188ca545f08"
BALLY_VBS_SHA = "d3ff448412b07a97722f7c34ad36e4364955d09595c381133eb24eabfaf7c18c"
CORE_VBS_SHA = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
FREE_PLAY_ARCHIVE_SHA = "4bb41947e4f7ec46cf93ebc3aa623a00f636fab55b7b5131c695ef6eabe39ed5"
FREE_PLAY_NOTE_SHA = "0eaa1a58ec17117f420e1e0757daa068ff786ebcbab889ceff62598ee973ad0c"

S_CATALOG = "pinmame.catalog.46e1a01a0f73"
S_CORE = "pinmame.core.46e1a01a0f73"
S_PROFILE = "controller-profile.pinmame-by17"
S_IPDB = "ipdb.4499"
S_MANUAL = "manual.bally.evel-knievel.1977"
S_LIBRARY = "vpinmame-library.bally-vbs"
S_CORPUS = "vpx-script.evel-knievel.corpus"
S_TABLE_SCRIPT = "vpx-script.evel-knievel.4-0-1"
S_TABLE = "vpx-table.evel-knievel.4-0-1"
S_CALLOUTS = "drawing.evel-knievel.figure-callouts"
S_RUNTIME = "runtime.evel-knievel.harness"
S_OPTIONS = "rom-static.evel-knievel.option-switch-reads"
S_FREE_PLAY_NOTE = "note.evel-knievel.evelknib-archive"
PHOTO_SOURCES = {
	"bare-playfield": "photo.evel-knievel.bare-playfield-ipdb-20",
	"bare-underside": "photo.evel-knievel.bare-underside-ipdb-21",
	"wired-front": "photo.evel-knievel.wired-front-ipdb-35",
	"wired-rear": "photo.evel-knievel.wired-rear-ipdb-36",
	"wired-angle": "photo.evel-knievel.wired-angle-ipdb-37",
	"stripped-playfield": "photo.evel-knievel.stripped-playfield-pinside-28",
}

SEED = json.loads(SPATIAL_SEED_PATH.read_text(encoding="utf-8"))
OBJECTS = SEED["objects"]
BOUNDS = SEED["bounds"]
LEGACY = json.loads(LEGACY_ALIAS_SEED_PATH.read_text(encoding="utf-8"))["aliases"]
PHOTO_SEED = json.loads(PHOTO_SEED_PATH.read_text(encoding="utf-8"))
CALLOUT_SEED = json.loads(CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
OPTION_READS = json.loads(OPTION_SEED_PATH.read_text(encoding="utf-8"))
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


# Table points confirmed by the hole in the bare board: object -> photo-register position.
BOARD_CHECKS = {"SW29": "saucer", "Bumper1": "bumper.top", "Bumper2": "bumper.middle", "Bumper3": "bumper.bottom", "Bumper4": "ek-bumper.left", "Bumper5": "ek-bumper.right"}


def board_placement(placement_id: str, role: str, obj: str) -> dict:
	"""The table's own point, confirmed by the cut-out in the bare board or the stripped playfield."""
	return confirmed(placement_id, role, obj, BOARD_CHECKS[obj])


def confirmed(placement_id: str, role: str, obj: str, name: str, *refs: str) -> dict:
	"""The point of table object ``obj``, which photo-register position ``name`` must check on a photograph that encloses it."""
	seeded = PHOTO_SEED["positions"][name]
	pages = [check["page"] for check in seeded["checks"] if "page" in check]
	if {"object": obj} not in seeded["checks"] or not pages or not REGISTER["positions"][name]["enclosed"]:
		raise SystemExit(f"the photo register no longer checks {name} against {obj}")
	return placement(placement_id, role, at(obj), "validated", S_TABLE, *refs, *(PHOTO_SOURCES[page] for page in pages))


def located(status: str, *placements: dict) -> dict:
	return {"status": status, "placements": list(placements)}


def not_applicable(reason: str, *refs: str) -> dict:
	return {"status": "not_applicable", "reason": reason, "provenance": prov("validated", *refs)}


LEAF_NOTE = "The manual's assembly adjustments say that, in general, all leaf springs are \"adjusted for a 1/16\" gap in the open position\", so the contact rests open."
READ_NOTE = "The CPU reads the matrix uninverted: the ROM's switch test shows this number only while the host closes the address."
CAPACITOR_NOTE = "The playfield sheet draws a .05 MFD capacitor across this matrix cell, which stretches a brief closure; of the playfield switches only 22, 39 and 40 have one."

# ----------------------------------------------------------------------------------------------
# Switches
# ----------------------------------------------------------------------------------------------

# number -> (label, switch_type, pulse, roles, location, printed description, playfield sheet cell, table objects)
SWITCHES = {
	**{number: (f"Drop target {letter}", "leaf", False, [], f"Drop target bank on the left wall, {place}", f"DROP TARGET {letter}", f"DROP {letter}", (f"SW{6 - number}",)) for number, letter, place in (
		(1, "A", "rearmost of five"), (2, "B", "second from the rear"), (3, "C", "middle"), (4, "D", "second from the front"), (5, "E", "frontmost"),
	)},
	6: ("Credit button", "button", False, ["cabinet.credit-button"], "Coin door", "CREDIT BUTTON", None, None),
	7: ("Tilt (panel, plumb bob and ball tilts)", "tilt", False, ["cabinet.tilt"], "Panel tilt under the playfield; plumb bob and ball tilt on the left cabinet side near the front door", "TILT", "TILT", None),
	8: ("Outhole", "leaf", False, ["internal.trough"], "Outhole below the flippers, under the apron", "OUTHOLE", "OUTHOLE", None),
	9: ("Coin III (right)", "other", True, ["cabinet.coin-door"], "Coin door, right chute (chute #3)", "COIN III (RIGHT)", None, None),
	10: ("Coin I (left)", "other", True, ["cabinet.coin-door"], "Coin door, left chute (chute #1, hinge side)", "COIN I (LEFT)", None, None),
	11: ("Coin II (if used)", "other", True, ["cabinet.coin-door"], "Coin door, chute #2, if used", "COIN II (IF USED)", None, None),
	16: ("Slam", "tilt", False, ["cabinet.slam-tilt"], "Weighted slam switch on the front door, wired in parallel with a cabinet position", "SLAM", None, None),
	17: ('"E" target', "leaf", True, [], "C-L-E stand-up targets on the right wall, frontmost", "'E' TARGET", '"E"', ("SW17",)),
	18: ('"L" target', "leaf", True, [], "C-L-E stand-up targets on the right wall, middle", "'L' TARGET", '"L"', ("SW18",)),
	19: ('"C" target', "leaf", True, [], "C-L-E stand-up targets on the right wall, rearmost", "'C' TARGET", '"C"', ("SW19",)),
	20: ('Top "Y" lane', "leaf", True, [], "Right one of the two top rollover lanes", "'Y' LANE (TOP)", '"Y" LANE', ("SW20",)),
	21: ('Top "C" lane', "leaf", True, [], "Left one of the two top rollover lanes", "'C' LANE (TOP)", '"C" LANE', ("SW21",)),
	22: ("Center target", "leaf", True, [], "Stand-up target facing the flippers, in front of the bottom thumper bumper", "CENTER TARGET", "CENTER TARGET", ("SW22",)),
	23: ("Right outlane", "leaf", True, [], "Right outlane", "RIGHT OUT LANE", "R.OUTLANE", ("SW23",)),
	24: ("Left outlane", "leaf", True, [], "Left outlane", "LEFT OUT LANE", "L.OUT LANE", ("SW24",)),
	25: ("E.K. scoring bumpers", "leaf", True, [], "The two passive bumpers with \"E.K.\" caps behind the top saucer", "L & R 'E.K.' SCORING BUMPER", "(2) L&R SCORE BUMPER", ("Bumper4", "Bumper5")),
	26: ("Top red targets", "leaf", True, [], "Two stand-up targets in front of the E.K. bumpers", "TOP RED TARGETS & GP* 100", "G.P.100", ("SW26A", "SW26B")),
	29: ("Top saucer", "leaf", False, [], "Kick-out hole at the top centre, between and in front of the E.K. bumpers", "TOP HOLE SAUCER", "TOP HOLE SAUCER", ("SW29",)),
	30: ("Right spinner", "leaf", True, [], "Spinner at the right wall", "RIGHT SPINNER", "R.SPINNER", ("sw30",)),
	31: ("Left spinner", "leaf", True, [], "Spinner at the left wall", "LEFT SPINNER", "L.SPINNER", ("sw31",)),
	32: ("Flipper feeder lanes", "leaf", True, [], "The two flipper return (feeder) lanes", "L & R FLIPPER FEEDER LANES", "L&R FEEDER LANE", ("SW32A", "SW32B")),
	36: ("Right slingshot", "leaf", True, [], "Right slingshot, two leaf switches behind the rubber", "RIGHT SLINGSHOT", "(2) RIGHT SLINGSHOT", None),
	37: ("Left slingshot", "leaf", True, [], "Left slingshot, two leaf switches behind the rubber", "LEFT SLINGSHOT", "(2) LEFT SLINGSHOT", None),
	38: ("Bottom thumper bumper", "leaf", True, [], "Bottom (centre) thumper bumper skirt", "BOTTOM BUMPER", "BOTTOM BUMPER", ("Bumper3",)),
	39: ("Middle thumper bumper", "leaf", True, [], "Middle (left) thumper bumper skirt", "MIDDLE BUMPER", "MIDDLE BUMPER", ("Bumper2",)),
	40: ("Top thumper bumper", "leaf", True, [], "Top (right) thumper bumper skirt", "TOP BUMPER", "TOP BUMPER", ("Bumper1",)),
}
QUANTITY = {7: 3, 16: 1, 25: 2, 26: 2, 32: 2, 36: 2, 37: 2}
CABINET = {6, 9, 10, 11, 16}
CAPACITOR = {22, 39, 40}
MEASURED_SWITCHES = {
	7: (("panel", "switch.7"),),
	8: (("sensor", "outhole"),),
	36: (("rear", "switch.36.rear"), ("front", "switch.36.front")), 37: (("rear", "switch.37.rear"), ("front", "switch.37.front")),
}
PLAYFIELD_STROBE_WIRES = ("51", "93", "52", "53", "31")
PLAYFIELD_RETURN_WIRES = ("54", "56", "57", "58", "60", "63", "65", "70")
CABINET_STROBE_WIRES = ("13", "14")
CABINET_RETURN_WIRES = ("15", "65", "20", "21", "23", "25", "27", "30")
DROP_NOTE = (
	"In play the target's fall scored 500 and advanced the bonus. The switch stays closed while the target is down; when the fifth one falls the ROM fires the reset (13), and it also fires the reset before every ball. "
	"The retained table has the bank the other way round: its SW1 is the front target and pulses 1, while the manual's Figure V prints 01 at the rear bar and 05 at the front one, and so places this record's {number} at the table's SW{obj}. The ROM treats the five alike, so only the numbering differs."
)
CYCLE_LAMP = {21: 9, 20: 25, 19: 10, 18: 26, 17: 42}
CYCLE_NOTE = "In play its closure scored 500, advanced the bonus and put out its C-Y-C-L-E lamp ({lamp}), which stays out until the next ball."
TEN_POINT_NOTE = "Every closure worth 10 points moves the lit S-U-P-E-R arrow one place, toggles the lamp of the top and middle bumpers (53) and moves a lit outlane special to the other side."

SWITCH_NOTES = {
	**{number: DROP_NOTE.format(number=number, obj=6 - number) for number in range(1, 6)},
	6: "Pressing it with a credit and the ball in the outhole starts a game: the ROM resets the drop targets (13), pulses the saucer kicker (8), raises the flipper-enable relay (19) and fires the outhole kicker (7). The cabinet sheet names it CREDIT RESET.",
	7: (
		"The manual's installation page lists three normally open tilt switches on this address: the panel tilt on the bottom of the playfield panel, the plumb bob on the left side of the cabinet near the front door, and the ball tilt above it. "
		"The playfield sheet draws the panel tilt in the ST0/I6 cell of the playfield connector (A4J2-1, wire 51, and A4J2-14, wire 65), which the wiring below records; the cabinet sheet draws TILT PLUMB BOB and TILT ROLL CAGE in parallel "
		"on the cabinet connector's ST0 (A4J3-2, wire 13, through CR10) and I6 (A4J3-15, wire 27), with a .05 capacitor across them. The placement is the panel tilt, a weighted blade switch under the right side of the playfield, measured on three photographs of a wired underside. "
		"Figure V's legend puts 07 in the cabinet and prints it once, on the apron at the lower left, for the other two contacts, which have no playfield position. "
		"Closing it in play makes the ROM drop the flipper-enable relay (19) and light the TILT lamp (61). The coils and scores then stay dead until the ball drains; the drain works, and serves the next ball, even with the contact still closed."
	),
	8: (
		"The ball drains into the outhole and closes this switch; the ROM counts down the bonus, resets the drop targets (13) and, unless that was the last ball of the game, fires the outhole kicker (7). Its placement is the outhole opening in the wood under the apron, measured on both faces of a bare board."
	),
	9: "The cabinet sheet draws COIN NO.3 on return I0. The VPinMAME Bally library calls public 9 swCoin3.",
	10: "The cabinet sheet draws COIN NO.1 on return I1. The VPinMAME Bally library calls public 10 swCoin2 and public 11 swCoin1; this game's manual and cabinet sheet make 10 Coin I (left), and the coin options call that chute #1 (hinge side).",
	11: "The cabinet sheet draws COIN NO.2 on return I2. The VPinMAME Bally library calls public 11 swCoin1; the manual calls it Coin II (if used).",
	16: "The manual's general operation page says there is one factory-installed slam switch, on the front door, and that operators may add any number, so the quantity is one. The cabinet sheet wires a second position in the cabinet (CR11) in parallel with the door's (CR12) on this address: that contact is the optional one. In the retained run the slam ended the game: the lamps went out, and after almost six seconds the ROM ran its power-up sequence, tune included, and lit GAME OVER (45).",
	**{number: CYCLE_NOTE.format(lamp=lamp) for number, lamp in CYCLE_LAMP.items()},
	22: "In play its closure scored 3,000, lit the S-U-P-E-R letter of the lit arrow, moved the arrow one place and advanced the bonus.",
	23: "In play its closure scored 1,000. With its SPECIAL lamp (41) lit it scored nothing and struck no chime in the retained novelty-mode runs; options S31 and S32 make the lit lane award a credit, an extra ball or both.",
	24: "In play its closure scored 1,000. With its SPECIAL lamp (57) lit it scored nothing and struck no chime in the retained novelty-mode runs; options S31 and S32 make the lit lane award a credit, an extra ball or both.",
	25: "In play its closure scored 10. " + TEN_POINT_NOTE + " These bumpers have no coil: the photographs of a wired underside show no solenoid behind them, and neither the solenoid table nor the playfield sheet lists one.",
	26: "In play its closure scored 100. The switch table's asterisk reads \"general purpose or multiple\".",
	29: "The ROM scores 3,000, lights the S-U-P-E-R letter of the lit arrow, moves the arrow, advances the bonus and fires the saucer kicker (8) about 0.9 s after the ball closes this switch.",
	30: "In play each closure scored 1,000 while its lamp (40) was lit and 10 while it was not. At the start of a ball this side is lit. Each 500-point score moves the light to the other spinner. " + TEN_POINT_NOTE + " A lit closure changed none of them.",
	31: "In play each closure scored 1,000 while its lamp (56) was lit and 10 while it was not. Each 500-point score moves the light between this spinner and the right one. " + TEN_POINT_NOTE + " A lit closure changed none of them.",
	32: "In play its closure scored 500 and advanced the bonus.",
	36: "The ROM fires the right slingshot coil (14) for a closure and scores 10. " + TEN_POINT_NOTE + " Two separate leaf-switch stacks stand on this slingshot, one at each hole behind the rubber, as the photographs of a wired underside and the playfield sheet's (2) agree; Figure V prints 36 once.",
	37: "The ROM fires the left slingshot coil (12) for a closure and scores 10. " + TEN_POINT_NOTE + " Two separate leaf-switch stacks stand on this slingshot, one at each hole behind the rubber, as the photographs of a wired underside and the playfield sheet's (2) agree; Figure V prints 37 once.",
	38: "The ROM fires the bottom thumper bumper coil (11) for a closure. It scores 10, or 1,000 once its cap lamp (37) is lit. An unlit closure is a 10-point score. " + TEN_POINT_NOTE,
	39: "The ROM fires the middle thumper bumper coil (10) for a closure. It scores 10, or 100 while the lamp it shares with the top bumper (53) is lit. " + TEN_POINT_NOTE + " A lit closure changed none of them.",
	40: "The ROM fires the top thumper bumper coil (9) for a closure. It scores 10, or 100 while the lamp it shares with the middle bumper (53) is lit. " + TEN_POINT_NOTE + " A lit closure changed none of them.",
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
	refs = [S_MANUAL, S_RUNTIME]
	if number not in CABINET:
		refs.append(S_TABLE_SCRIPT)
	if number in (6, 7, 9, 10, 11, 16):
		refs.append(S_LIBRARY)
	return refs


def switch_placements(number: int) -> dict:
	label, objects = SWITCHES[number][0], SWITCHES[number][7]
	base = f"switch.{slug(label)}"
	if number in MEASURED_SWITCHES:
		return located("validated", *(measured(f"{base}.{suffix}", "sensor", key) for suffix, key in MEASURED_SWITCHES[number]))
	if objects is None:
		return not_applicable("cabinet_or_service", S_MANUAL)
	names = ("sensor",) if len(objects) == 1 else ("left", "right")
	if all(obj in BOARD_CHECKS for obj in objects):
		return located("validated", *(board_placement(f"{base}.{name}", "sensor", obj) for name, obj in zip(names, objects)))
	return located("observed", *(placement(f"{base}.{name}", "sensor", at(obj), "observed", S_TABLE, S_TABLE_SCRIPT, S_MANUAL) for name, obj in zip(names, objects)))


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
	if number <= 40:
		column, row = (number - 1) // 8, (number - 1) % 8
		note = (
			f"The manual's switch table prints {number} with no description, Figure V has no {number}, the playfield sheet names no switch in the ST{column}/I{row} cell"
			+ (", the cabinet sheet draws nothing there either" if number < 17 else "")
			+ ", and the retained table binds nothing to it. The ROM's switch test still shows the number when the host closes it, which proves only that the matrix position is readable, not that a switch is fitted."
		)
		refs = (S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME)
	else:
		note = (
			"Evel Knievel wires five switch columns: the manual's switch table stops at 40, the MPU's playfield and cabinet strobe connectors carry ST0-ST4 and ST0-ST1 only, "
			"and the retained table binds nothing above 40. The ROM's switch test showed nothing when the host closed 41-48; PinMAME's sixth column has nothing behind it on this game."
		)
		refs = (S_MANUAL, S_CORE, S_RUNTIME)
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
		"provenance": prov("validated", S_LIBRARY, S_CORE, S_PROFILE, *((S_MANUAL, S_RUNTIME) if number == -7 else (S_MANUAL,) if number == -6 else ())),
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
				f"Public {number} is the {side} cabinet flipper button. The buttons are not in the switch matrix: the cabinet and back box sheets wire them to the solenoid driver ({pin}) with their common side on A2J2-9 (wire 70), "
				"and each reaches its coil line only through a contact of the K1 flipper-enable relay. "
				+ FLIPPER_COLUMN_NOTE.format(number=number, bit=FLIPPER_COLUMN_BITS[number], macro=macro)
				+ f" The driver declares FLIP_SW(FLIP_L) without FLIP_SOL or FLIP_SWNO, so core_updateSw raises the {side} flipper outputs {outputs[0]} and {outputs[1]} from this bit while the button is held and the relay (19) is up, "
				"and never copies it into the game matrix: the ROM never reads it. "
				+ f"In play, holding {number} raised {outputs[0]} and {outputs[1]}, and after a tilt it raised nothing."
			),
		},
		"roles": [f"flipper.lower.{side}.button"],
		"provenance": prov("validated", S_CORE, S_PROFILE, S_LIBRARY, S_MANUAL, S_RUNTIME),
		"spatial": not_applicable("cabinet_or_service", S_CORE, S_MANUAL),
	})


def unused_flipper_column(number: int) -> dict:
	label, macro = UNUSED_FLIPPER_COLUMN[number]
	notes = [
		FLIPPER_COLUMN_NOTE.format(number=number, bit=FLIPPER_COLUMN_BITS[number], macro=macro),
		"The driver declares FLIP_SW(FLIP_L) with no FLIP_SWNO, FLIP_SOL or FLIP_EOS, so core_updateSw's flipper mask holds only the two lower button bits (82 and 84): "
		"it never sets this bit, copies nothing from the column into the game matrix, and whatever a host writes here is kept but never read.",
	]
	if number in (81, 83):
		notes.append("The flippers' end-of-stroke contacts are in their coil circuits, not MPU inputs: the playfield sheet draws a normally closed contact across the lower, hold winding of each flipper coil.")
	elif macro.endswith("EOSBIT"):
		notes.append("The game has no upper flippers, so no contact stands behind this position.")
	else:
		notes.append("The game has no upper flippers and no upper flipper buttons.")
	refs = [S_CORE, S_PROFILE, S_MANUAL]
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
	6: "High score feature, the award at the score levels set from the front door (ON replay, OFF extra ball)",
	8: "Melody option (ON tunes played, OFF tunes off)",
	**{n: "Credits per coin, coin chute #3, bit of S9-S13" for n in range(9, 14)},
	14: "High score to date award, with S15 (both OFF none, S14 ON one credit, S15 ON two, both ON three)",
	15: "High score to date award, with S14",
	16: "Balls per game (ON 5, OFF 3)",
	**{n: "Maximum credits, bit of S17-S19 (5 to 40 in steps of 5)" for n in range(17, 20)},
	20: "Credit display (ON shown)",
	21: "Match feature (ON enabled)",
	**{n: "Credits per coin, coin chute #2, with the other of S22 and S23 (both OFF 1, S22 ON 6, S23 ON as chute #1, both ON 12)" for n in (22, 23)},
	24: "C-Y-C-L-E outlane special (ON both outlanes lit, OFF one, alternating with every 10-point score)",
	**{n: "Award for completing S-U-P-E-R, with the other of S25 and S26 (both OFF none, S25 ON extra ball, S26 ON one credit, both ON two)" for n in (25, 26)},
	**{n: "Drop targets, award for the second time down, with the other of S27 and S28 (both OFF none, S27 ON 5,000 points, S28 ON 5,000 points and extra ball, both ON extra ball)" for n in (27, 28)},
	**{n: "Drop targets, award for the third time down, with the other of S29 and S30 (both OFF none, S29 ON 5,000 points, S30 ON extra ball, both ON one credit)" for n in (29, 30)},
	**{n: "Lit outlane award, with the other of S31 and S32 (both OFF none, S31 ON extra ball, S32 ON one credit, both ON both)" for n in (31, 32)},
}
UNREAD_OPTIONS = tuple(OPTION_READS["roms"]["evelknie"]["never_tested"])


# What the runs showed against a printed function.
DIP_OBSERVED = {8: "With S8 off, both ROMs that were run still played the start-up tune at power-up. "}


def option_reads(number: int) -> list[str]:
	return [item["address"] for item in OPTION_READS["roms"]["evelknie"]["reads"] if number in item["switches"]]


def dip_switch(number: int) -> dict:
	item = {
		"id": f"dip.option-switch-{number}",
		"label": f"MPU option switch S{number}",
		"kind": "dip_switch",
		"binding": {"group": "pinmame.input.dip", "device": number},
		"aliases": aliases(("pinmame.dip", number), ("manual.address", f"S{number}")),
		"availability": "used",
		"physical": {"switch_type": "dip", "location": "MPU module A4, back box"},
		"provenance": prov("validated", S_MANUAL, S_OPTIONS, S_CORE, *((S_RUNTIME,) if number in DIP_OBSERVED else ())),
		"spatial": not_applicable("dip_switch", S_MANUAL),
	}
	if number in UNREAD_OPTIONS:
		item["availability"] = "unused"
		item["physical"]["notes"] = (
			f"The manual's adjustment pages describe no function for S{number}. The ROM copies the four banks into RAM when it starts, and no later instruction reads this switch's bit, "
			"by name or through the index register, in the program of evelknie or evelknib (tools/evel_knievel_option_switches.py). unused therefore rests on the manual and the production ROM set, in the operation the manual describes: "
			"pressing S33 during the first four self-tests makes the program call an address without a ROM, and nothing after that is covered. The ROM of evelknic was not available to examine."
		)
		return item
	item["physical"]["notes"] = (
		f"Printed function: {DIP_FUNCTIONS[number]}. {DIP_OBSERVED.get(number, '')}The manual's tables are transcribed in the game-adjustment excerpt. "
		f"The production ROM tests the bit at {' and '.join(option_reads(number))}."
	)
	return item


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
			"The push button S33 on the MPU module. The manual's score-level procedure uses it: with a score level or the high score to date selected through the self-test button, pressing S33 sets it quickly to 00. "
			"It drives the processor's non-maskable interrupt; PinMAME reads it from public -6, which the retained VPinMAME Bally library names swCPUDiag.",
			"service.diagnostic",
		),
		service_switch(-5, "Sound diagnostic button", "None on this machine", "", "service.diagnostic"),
	]
	items[2].update({
		"availability": "unused",
		"physical": {"notes": "Named swSoundDiag in the retained VPinMAME Bally library, which declares it for every Bally MPU game. Evel Knievel has a four-coil chime box and no sound board, so no such button is fitted and nothing receives the input."},
		"provenance": prov("validated", S_LIBRARY, S_CORE, S_MANUAL),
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
PLAYFIELD_SUPPLY, CABINET_SUPPLY, KNOCKER_SUPPLY, RELAY_SUPPLY = "30", "40", "53", "relay"
BUMPER_WIRE_NOTE = "The playfield sheet's wire number is recorded; the back box diagram prints {other} for the same pin."

# public -> (self-test number, label, kind, driver connector pin, wire, transistor, printed load, part, placement, roles, supply, notes)
COILS = {
	2: (4, "10 point chime", "coil", "A3J2-9", "58", "Q1", "CHIME 10", "CN-31-2000", None, ["cabinet.chime"], CABINET_SUPPLY,
		"One of four chime coils in the cabinet. The cabinet sheet prints its pin A3J2-4 where the solenoid driver sheet and the back box diagram print A3J2-9, with the same wire 58."),
	3: (5, "100 point chime", "coil", "A3J2-10", "57", "Q5", "CHIME 100", "CN-31-2000", None, ["cabinet.chime"], CABINET_SUPPLY, "In the cabinet."),
	4: (6, "1000 point chime", "coil", "A3J2-11", "56", "Q6", "CHIME 1000", "CN-31-2000", None, ["cabinet.chime"], CABINET_SUPPLY,
		"In the cabinet. The ROM also strikes it for each 1,000 of the outhole bonus count, twice as often when the bonus is doubled."),
	5: (7, "Extra chime", "coil", "A3J2-12", "54", "Q7", "EXTRA CHIME", "CN-31-2000", None, ["cabinet.chime"], CABINET_SUPPLY,
		"In the cabinet, CHIME X on the cabinet sheet. The ROM strikes it for a coin and for each credit played."),
	6: (2, "Knocker", "coil", "A3J3-4", "83", "Q3", "KNOCKER", "AR-26-1200", None, ["cabinet.knocker"], KNOCKER_SUPPLY,
		"In the back box: the back box diagram draws it on the insert between A2J3-13 (wire 53, 43 V DC) and A3J3-4. The same transistor also reaches A3J2-5, which is not used. In the retained evelknie run it fired once, at the end of a game whose match number equalled the last two digits of the score."),
	7: (1, "Outhole kicker", "coil", "A3J1-5", "63", "Q4", "OUTHOLE", "AN-26-1200", "outhole", ["internal.trough"], PLAYFIELD_SUPPLY,
		"Kicks the ball from the outhole to the shooter alley. The ROM fires it when a credit starts a game and, while switch 8 is closed, after each drain that leaves a ball to play; the drain that ends the game leaves the ball in the outhole. Its placement is the outhole opening in the wood under the apron, measured on both faces of a bare board; the photograph of the wired front shows the kicker arm in it."),
	8: (3, "Saucer kicker", "coil", "A3J5-10", "74", "Q8", "SAUCER", "AO-26-1200", "SW29", [], PLAYFIELD_SUPPLY,
		"Kicks the ball out of the top saucer, fired by the ball resting on switch 29. The ROM also pulses it at power-up, at the start of a game and before each new ball. " + BUMPER_WIRE_NOTE.format(other="40")),
	9: (8, "Top thumper bumper", "coil", "A3J5-12", "75", "Q13", "TOP THUMPER-BUMPER", "AN-26-1200", "Bumper1", [], PLAYFIELD_SUPPLY,
		"Fired by switch 40. BUMPER #1 on the playfield sheet. " + BUMPER_WIRE_NOTE.format(other="65")),
	10: (9, "Middle thumper bumper", "coil", "A3J5-11", "78", "Q14", "MIDDLE THUMPER-BUMPER", "AN-26-1200", "Bumper2", [], PLAYFIELD_SUPPLY,
		"Fired by switch 39. BUMPER #2 on the playfield sheet. " + BUMPER_WIRE_NOTE.format(other="70")),
	11: (10, "Bottom thumper bumper", "coil", "A3J5-9", "71", "Q9", "BOTTOM THUMPER-BUMPER", "AN-26-1200", "Bumper3", [], PLAYFIELD_SUPPLY, "Fired by switch 38. BUMPER #3 on the playfield sheet."),
	12: (11, "Left slingshot", "coil", "A3J5-15", "85", "Q10", "LEFT SLING SHOT", "AN-26-1200", "LeftSlingShot", [], PLAYFIELD_SUPPLY, "Fired by switch 37. Placed at the centre of the table's slingshot wall."),
	13: (13, "Drop target reset", "coil", "A3J5-13", "80", "Q12", "DROP TARGET RESET", "NO-27-2300", "drop-bank", [], PLAYFIELD_SUPPLY,
		"Two coils in parallel on one driver, one at each end of the bank: the playfield sheet draws L12 and L9 and the parts list gives two. Together they lift all five targets. The ROM fires them when the fifth target falls, at power-up, at the start of a game and before each new ball. "
		"Each is placed at its own end of the bank's routed slot, measured on both faces of a bare board; Figure V prints 13 at both ends. On the machine in the photographs of a wired underside only the front coil is fitted: at the rear end the link hangs free and the leads are taped off, a repair of that machine and not the factory's build."),
	14: (12, "Right slingshot", "coil", "A3J5-14", "83", "Q11", "RIGHT SLING SHOT", "AN-26-1200", "RightSlingShot", [], PLAYFIELD_SUPPLY, "Fired by switch 36. Placed at the centre of the table's slingshot wall."),
	18: (14, "Coin lockout", "coil", "A3J2-8", "36", "Q19", "COIN LOCK-OUT", "FO-36-7000", None, ["cabinet.coin-door"], CABINET_SUPPLY,
		"On the coin door. A continuous output: the A3 sheet's CONT. 4 driver (PB5). The ROM holds it energized in attract mode and play; while the outhole bonus counts down it drops and raises it."),
	19: (15, "K1 relay (flipper enable)", "relay", None, None, "Q15", "K1 RELAY (FLIPPER ENABLE)", None, None, ["cabinet.relay"], RELAY_SUPPLY,
		"A continuous output: the A3 sheet's CONT. 1 driver (PB6), whose A3J4-8 line it labels FLIPPER DISABLE and whose relay coil it labels \"FLIPPER ENABLE RLY.\", fed with 43 V DC through A3J3-5 with diode CR20 across it; the relay sits on the A3 board in the back box. "
		"Raised by the ROM when a credit starts a game and held until game over; a tilt drops it and the flipper buttons then do nothing. The retained table routes it to vpmNudge.SolGameOn."),
}
SPARE_DRIVERS = {
	1: ("Q2", "A3J2-4 and A3J1-3", ""),
	15: ("Q16", "A3J5-8 (wire 18), A3J2-6 and A3J3-7", " The playfield sheet draws a coil symbol L11 on A3J5-8 and prints it N/U."),
	17: ("Q17", "A3J5-7 (wire 81)", ""),
	20: ("Q18", "A3J5-3, A3J2-15 and A3J3-9", ""),
}


def coil_output(address: int) -> dict:
	test, label, kind, connection, wire, transistor, printed, part, obj, roles, supply, notes = COILS[address]
	device_id = f"device.{slug(label)}"
	physical: dict = {"location": label}
	if part:
		physical["part_number"] = part
	if obj == "drop-bank":
		physical["quantity"] = 2
	physical["notes"] = (
		f"Printed self-test number {test:02d}, \"{printed}\". The printed number is the order in which the ROM's solenoid test fires the coils, not a public address; "
		f"the retained solenoid test fires public {address} while it shows {test:02d}, identically on both drivers that were run. " + notes
	)
	refs = [S_MANUAL, S_RUNTIME]
	if address in (2, 3, 4, 5, 6, 7, 8, 13, 19):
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
		item["spatial"] = not_applicable("cabinet_or_service", S_MANUAL)
	elif obj == "outhole":
		item["spatial"] = located("validated", measured(placement_id, "effect", "outhole"))
	elif obj == "drop-bank":
		item["spatial"] = located("validated", *(measured(f"{device_id}.{end}", "effect", f"drop-bank.{end}") for end in ("rear", "front")))
	elif obj in BOARD_CHECKS:
		item["spatial"] = located("validated", board_placement(placement_id, "effect", obj))
	else:
		item["spatial"] = located("observed", placement(placement_id, "effect", at(obj), "observed", S_TABLE, S_MANUAL))
	return with_legacy(item)


def unused_coil(address: int) -> dict:
	transistor, pins, extra = SPARE_DRIVERS[address]
	if address in (17, 20):
		note = (
			f"A spare continuous output of the solenoid driver: {transistor} runs to {pins}, each printed N/U or reserved, and the manual's fifteen solenoids leave it out. "
			"The retained runs show it asserted only in the pulse that drives all four continuous outputs together at power-up and after a slam, never during the self tests or in play."
		)
		label = f"Unused continuous output {address}"
	else:
		note = f"A spare momentary driver: {transistor} runs to {pins}, printed N/U or reserved. The ROM's solenoid test fires public 2-14, 18 and 19 and never {address}, and no retained run asserts it." + extra
		label = f"Unused solenoid output {address}"
	return {
		"id": f"device.unused-solenoid-{address}",
		"label": label,
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "unused",
		"physical": {"notes": note},
		"provenance": prov("validated", S_MANUAL, S_RUNTIME),
		"spatial": not_applicable("unused", S_MANUAL, S_RUNTIME),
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
				"The coil has a power and a hold winding with a normally closed end-of-stroke contact across the hold winding, and takes +43 V DC from the playfield coil supply (A2J1-6, wire 30). "
				f"PinMAME publishes the generic lower-{side} flipper output {address} while the {side} button ({button}) is held with the relay up; the known-working script moves {table_object} from it. " + FLIPPER_SYNTHETIC_NOTE
				+ " Its placement is the table's flipper pivot, which the flipper shaft's hole on both faces of a bare board confirms; Figure II draws the flipper there."
			),
		},
		"wiring": {
			"board": "Hard-wired flipper circuit switched by the K1 relay", "control_connection": pin, "control_wire": wire,
			"drive_connection": drive, "drive_wire": drive_wire, "power_wire": "30", "nominal_voltage_v": 43, "voltage_type": "dc",
		},
		"provenance": prov("validated", S_MANUAL, S_TABLE_SCRIPT, S_CORE, S_PROFILE, S_RUNTIME),
		"spatial": located("validated", flipper_placement(side, table_object)),
	})


def flipper_placement(side: str, table_object: str) -> dict:
	"""The table's pivot, confirmed by the shaft hole measured on both faces of the bare board, whose fits use no flipper control."""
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

# public -> (label, SCR, A5 connector pin, wire, function printed on the lamp driver sheet W-1182-2c)
LAMPS = {
	1: ("1K bonus", "Q14", "J1-18", "58", "BONUS 1K"),
	2: ("5K bonus", "Q12", "J1-19", "60", "BONUS 5K"),
	3: ("9K bonus", "Q13", "J1-17", "57", "BONUS 9K"),
	4: ('Top "S" letter and arrow', "Q8", "J1-23", "56", '"S" TOP'),
	5: ('Top "R" letter and arrow', "Q9", "J1-14", "54", '"R" TOP'),
	7: ('S-U-P-E-R "S"', "Q11", "J1-16", "12", '"S"'),
	8: ('S-U-P-E-R "R"', "Q4", "J1-28", "78", "NOTE 1"),
	9: ('C-Y-C-L-E "C" top lane', "Q1", "J1-24", "50", '"C" TOP'),
	10: ('C-Y-C-L-E "C" target', "Q2", "J1-25", "90", '"C"'),
	11: ("Shoot again (back box)", "Q3", "J2-21", "47", "SHOOT AGAIN"),
	12: ("Jump 1 (back box)", "Q7", "J2-13", "53", "JUMP 1"),
	13: ("Ball in play", "Q16", "J2-22", "62", "BALL IN PLAY"),
	14: ("One player", "Q5", "J2-16", "34", "N PLAY 1"),
	15: ("1st player up", "Q6", "J2-14", "12", "PUP 1"),
	17: ("2K bonus", "Q29", "J1-1", "41", "BONUS 2K"),
	18: ("6K bonus", "Q27", "J1-9", "52", "BONUS 6K"),
	19: ("10K bonus", "Q28", "J1-8", "51", "BONUS 10K"),
	20: ('Top "U" letter and arrow', "Q35", "J1-3", "45", '"U" TOP'),
	22: ("Drop target special", "Q22", "J1-10", "32", '"P" SPEC TGT'),
	23: ('S-U-P-E-R "U"', "Q26", "J1-7", "34", '"U"'),
	25: ('C-Y-C-L-E "Y" top lane', "Q24", "J1-5", "48", '"Y" TOP'),
	26: ('C-Y-C-L-E "L" target', "Q17", "J1-11", "65", '"L"'),
	27: ("Match", "Q23", "J2-8", "93", "MATCH"),
	28: ("Jump 2 (back box)", "Q21", "J2-12", "61", "JUMP 2"),
	29: ("High score to date", "Q15", "J2-23", "97", "HI SCORE"),
	30: ("Two players", "Q18", "J2-20", "35", "N PLAY 2"),
	31: ("2nd player up", "Q19", "J2-15", "32", "PUP 2"),
	33: ("3K bonus", "Q36", "J3-26", "38", "BONUS 3K"),
	34: ("7K bonus", "Q38", "J3-25", "36", "BONUS 7K"),
	36: ('Top "P" letter and arrow', "Q49", "J3-17", "27", '"P" TOP'),
	37: ("Bottom thumper bumper", "Q48", "J3-16", "25", "BOTTOM BUMPER"),
	38: ("Drop target extra ball", "Q37", "J3-23", "98", "EX. BALL TARGET"),
	39: ('S-U-P-E-R "P"', "Q32", "J3-27", "40", '"P"'),
	40: ("Right spinner 1000", "Q20", "J1-13", "96", "RT SPINNER"),
	41: ("Right outlane special", "Q42", "J3-21", "30", "RT OUTLANE"),
	42: ('C-Y-C-L-E "E" target', "Q41", "J3-20", "64", '"E"'),
	43: ("Same player shoots again", "Q40", "J3-22", "23", "SPSA"),
	44: ("Jump 3 (back box)", "Q39", "J2-4", "72", "JUMP 3"),
	45: ("Game over", "Q33", "J2-11", "95", "GAME OVER"),
	46: ("Three players", "Q30", "J2-6", "85", "N PLAY 3"),
	47: ("3rd player up", "Q31", "J2-2", "20", "PUP 3"),
	49: ("4K bonus", "Q57", "J3-1", "10", "BONUS 4K"),
	50: ("8K bonus", "Q50", "J3-12", "21", "BONUS 8K"),
	51: ("Double bonus", "Q51", "J3-15", "53", "D.B."),
	52: ('Top "E" letter and arrow', "Q54", "J3-11", "20", '"E" TOP'),
	53: ("Top and middle thumper bumpers", "Q55", "J3-9", "15", "TOP & MIDDLE BUMPER"),
	54: ("Drop target double bonus", "Q60", "J3-3", "81", "D.B. TARGET"),
	55: ('S-U-P-E-R "E"', "Q59", "J3-4", "14", '"E"'),
	56: ("Left spinner 1000", "Q58", "J3-2", "95", "LF SPINNER"),
	57: ("Left outlane special", "Q56", "J3-10", "91", "LF OUTLANE SP"),
	59: ("Credit indicator", "Q52", "J3-13", "13", "CREDIT"),
	60: ("Jump 4 (back box)", "Q53", "J2-3", "84", "JUMP 4"),
	61: ("Tilt", "Q47", "J2-10", "98", "TILT"),
	62: ("Four players", "Q43", "J2-7", "91", "N PLAY 4"),
	63: ("4th player up", "Q45", "J2-1", "60", "PUP 4"),
}
# public -> (SCR, A5 pin, wire): circuits every sheet prints as NOTE 1, not used.
UNUSED_LAMPS = {6: ("Q10", "J1-15", "13"), 21: ("Q34", "J1-2", "43"), 24: ("Q25", "J1-6", "25"), 35: ("Q44", "J3-19", "67"), 58: ("Q46", "J3-18", "56")}
BACKBOX_LAMPS = {*range(11, 16), *range(27, 32), *range(44, 48), *range(60, 64)}
# A second pin on the same SCR that carries no lamp.
NOT_USED_BRANCH = {11: "J1-26", 12: "J1-27", 27: "J1-4", 28: "J1-12", 43: "J2-9", 44: "J3-24", 59: "J2-5", 60: "J3-14"}
# The two placements of each S-U-P-E-R arrow output: the letter in the rear sprocket wheel and the arrow above the letter row.
ARROW_LAMPS = {4: 7, 20: 23, 36: 39, 52: 55, 5: 8}
CAP_LAMPS = {37: (("emitter", "L37", "bumper.bottom"),), 53: (("top", "L53", "bumper.top"), ("middle", "L53a", "bumper.middle"))}
_ARROW = (
	"Two bulbs on one output: the letter in the sprocket wheel at the rear and the arrow in front of the bottom bumper. One of the five is lit at a time, in the order 4, 20, 36, 52, 5 (S, U, P, E, R). "
	"Every 10-point score, the center target (22) and the saucer (29) move it one place in play; the last two also light the letter it points at ({letter})."
)
_LETTER = "It lit when the center target (22) or the saucer (29) was made with its arrow lit. The fifth letter completes S-U-P-E-R: all five then went out, and the award is set by options S25 and S26. A new ball starts without letters."
_BONUS = "One of the ten bonus ladder lamps (1K-10K), which add up to the outhole bonus of 1,000 to 15,000. A ball starts with 1K lit."
_CYCLE = "Lit at the start of a ball; its lane or target (switch {switch}) put it out in play, and it stays out until the next ball."
_JUMP = "One of four back box lamps of the jump picture. The ROM chases the four without a pause, in attract mode and in play, whatever the game does."
_PLAYERS = "One of four lamps for the number of players. Each further credit played moved the light up in the four-player run."
RUNTIME_LAMP_NOTES = {
	**{lamp: _ARROW.format(letter=letter) for lamp, letter in ARROW_LAMPS.items()},
	**{lamp: _LETTER for lamp in ARROW_LAMPS.values()},
	**{lamp: _CYCLE.format(switch=switch) for switch, lamp in CYCLE_LAMP.items()},
	**{lamp: _BONUS for lamp in (1, 17, 33, 49, 2, 18, 34, 50, 3, 19)},
	**{lamp: _JUMP for lamp in (12, 28, 44, 60)},
	**{lamp: _PLAYERS for lamp in (14, 30, 46, 62)},
	37: "Making the C, L and E targets lit it in play, and the bottom bumper (38) then scored 1,000 instead of 10.",
	53: "Two bulbs on one output, the caps of the top and the middle bumper. Every 10-point score toggled it in play, and while it is lit the two bumpers score 100 instead of 10.",
	40: "Lit at the start of a ball. Every 500-point score moved the light between the right spinner and the left one (56) in play. The lit spinner scores 1,000 a turn.",
	56: "Every 500-point score moved the light between the left spinner and the right one (40) in play. The lit spinner scores 1,000 a turn.",
	54: "Lit at the start of a ball: the award for knocking down the drop targets the first time, 5,000 points and double bonus.",
	38: "Lit after the first set of drop targets, for the second set's award (options S27 and S28).",
	22: "Lit after the second set of drop targets, for the award of the third and later sets (options S29 and S30).",
	51: "The first set of drop targets lit it in play, and the outhole bonus then counted twice. The next ball starts without it.",
	41: "Completing C-Y-C-L-E lit one outlane special in play, and each 10-point score moved it between 41 and 57; option S24 lights both.",
	57: "Completing C-Y-C-L-E lit one outlane special in play, and each 10-point score moved it between 57 and 41; option S24 lights both.",
	59: "It lit when a coin gave a credit and went out when the start used the last one.",
	13: "It is lit while a game is in play and goes out at game over.",
	15: "Lit during player 1's turn; the four player lamps followed each other through a four-player ball.",
	31: "Lit during player 2's turn in the four-player run.",
	47: "Lit during player 3's turn in the four-player run.",
	63: "Lit during player 4's turn in the four-player run.",
	27: "It lit with GAME OVER (45) at the end of the game.",
	29: "It flashes in attract mode, while the player displays show the high score to date.",
	45: "It is lit in attract mode and went out when a game started.",
	61: "A tilt lit it in play, and the drain of the tilted ball put it out.",
}
AUTHORED_LAMP_NOTES = {
	11: "The ROM drives it and the playfield lamp 43 as separate public lamps. Both blink in the self-test's lamp test and stayed dark in play, because no option switch awarded an extra ball. Its identity rests on the sheets' printed names; the retained script has its line for this lamp commented out.",
	43: "Between the flippers. It blinks in the self-test's lamp test and stayed dark in play, because no option switch awarded an extra ball. Its identity rests on the sheets' printed names, the insert's own legend SAME PLAYER SHOOTS AGAIN and the retained script's binding.",
	8: "The lamp driver sheet and the back box diagram print NOTE 1, not used, at this pin; the playfield sheet prints \"R\" there with wire 78. The ROM lights it as the letter R and the retained script binds it to the insert, so the lamp is fitted.",
	55: "The sheets print \"E\" for this output and for 42 alike. The ROM lights 55 as the E of S-U-P-E-R and puts out 42 for the E target of C-Y-C-L-E.",
	42: "The sheets print \"E\" for this output and for 55 alike. The ROM puts out 42 for the E target of C-Y-C-L-E and lights 55 as the E of S-U-P-E-R.",
	59: "It lights the credit window in the apron at the front left, through a hole in the bare front board. Figure II draws the window itself, beside and in front of the hole.",
}
LAMP_CHAIN = (
	"PinMAME publishes the lamp board as public = 16 * d + a + 1 (d the lamp-data line PD0-PD3, a the latched decoder address 0-14). "
	"The decoder output, SCR and connector pins of each lamp are read from this game's own lamp driver sheet (W-1182-2c), and the wires and functions compared with its back box and playfield sheets."
)


def lamp_placements(public: int, device_id: str) -> dict:
	if public in CAP_LAMPS:
		# The cap bulb of a bumper stands at the bumper's centre, which the photo register checks against the table's cap light.
		return located("validated", *(confirmed(f"{device_id}.{name}", "emitter", obj, position) for name, obj, position in CAP_LAMPS[public]))
	if public in ARROW_LAMPS:
		return located("validated", *(measured(f"{device_id}.{name}", "emitter", f"lamp.{public}.{name}") for name in ("wheel", "arrow")))
	return located("validated", measured(f"{device_id}.emitter", "emitter", f"lamp.{public}"))


def lamp_output(public: int) -> dict:
	label, transistor, pin, wire, printed = LAMPS[public]
	connection = f"A5{pin}"
	device_id = f"lamp.{slug(label)}"
	backbox = public in BACKBOX_LAMPS
	notes = [f'SCR {transistor} to connector pin {connection} (wire {wire}), printed "{printed}" on the lamp driver sheet.']
	if backbox:
		notes.append("The back box diagram draws this lamp on the A1 insert, so it has no playfield position.")
	if public in NOT_USED_BRANCH:
		notes.append(f"The same SCR also reaches A5{NOT_USED_BRANCH[public]}, which carries no lamp on this game.")
	if public in AUTHORED_LAMP_NOTES:
		notes.append(AUTHORED_LAMP_NOTES[public])
	if public in RUNTIME_LAMP_NOTES:
		notes.append(RUNTIME_LAMP_NOTES[public])
	if public in CAP_LAMPS:
		notes.append("The bulb sits in the bumper's cap, at the bumper's centre: its placement is the table's cap light, which the bumper's cut-out in the bare board confirms.")
	elif not backbox:
		notes.append("Its placement is the bulb's own hole or insert in the wood, measured on photographs of both faces of a bare board and, where the photographs show it, on its socket under a wired playfield; the retained table draws only an overlay, which marks no socket.")
	notes.append(LAMP_CHAIN)
	sources = [S_MANUAL, S_RUNTIME]
	if not backbox:
		sources.extend((S_TABLE_SCRIPT, S_TABLE))
	physical: dict = {"location": "backglass" if backbox else "playfield"}
	if public in ARROW_LAMPS or public == 53:
		physical["quantity"] = 2
	physical["notes"] = " ".join(notes)
	item = {
		"id": device_id,
		"label": label,
		"kind": "lamp",
		"binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(("pinmame.lamp", public), ("manual.address", connection)),
		"availability": "used",
		"physical": physical,
		"wiring": {"board": "Lamp driver A5 (AS-2518-14)", "driver_transistor": transistor, "drive_connection": connection, "drive_wire": wire, "power_wire": "20", "nominal_voltage_v": 5.4, "voltage_type": "dc"},
		"provenance": prov("validated", *sources),
	}
	if backbox:
		item["roles"] = ["cabinet.backglass"]
		item["spatial"] = not_applicable("cabinet_or_service", S_MANUAL)
	else:
		item["spatial"] = lamp_placements(public, device_id)
	return with_legacy(item)


def unused_lamp(public: int) -> dict:
	transistor, pin, wire = UNUSED_LAMPS[public]
	if public == 58:
		seen = (
			"In the retained runs the ROM kept it lit in attract mode and play. It stayed lit after the C-Y-C-L-E lamps 10, 26 and 42, the other three data lines of its decoder address, had gone out, so the ROM asserts it on its own; the runs do not show why. The lamp driver sheet marks its SCR (Q46) and pin unused, so the state reaches no lamp."
		)
	else:
		seen = "In the retained runs it blinked in the self-test's lamp test, which drives every address, and never lit otherwise."
	return {
		"id": f"lamp.unused-{public}",
		"label": f"Unused lamp output {public}",
		"kind": "lamp",
		"binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(("pinmame.lamp", public)),
		"availability": "unused",
		"physical": {"notes": f"SCR {transistor} runs to A5{pin} (wire {wire}), which the lamp driver sheet, the back box diagram and the playfield sheet all print as NOTE 1, not used; the retained table binds nothing to it. {seen}"},
		"provenance": prov("validated", S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME),
		"spatial": not_applicable("unused", S_MANUAL),
	}


ILLUMINATION_NOTE = "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address."


def general_illumination() -> dict:
	sockets = [measured(f"gi.general-illumination.{key.removeprefix('gi.')}", "emitter", key) for key in sorted(PHOTO_SEED["positions"]) if key.startswith("gi.")]
	return {
		"id": "gi.general-illumination",
		"label": "General illumination",
		"kind": "gi",
		"binding": {"group": "physical.output.gi", "device": 1},
		"aliases": [],
		"availability": "used",
		"physical": {
			"part_number": "E-125-22", "location": "Playfield", "quantity": len(sockets),
			"notes": (
				f"The playfield's #44 bulbs outside the lamp matrix. {ILLUMINATION_NOTE} The playfield sheet draws one lamp symbol for the whole string and prints no count, so the {len(sockets)} sockets are counted on photographs: "
				"each is measured at its drilled hole in a bare board and checked on the other face, and most also on the socket itself under a wired playfield. Every hole of lamp size in the bare board is accounted for. "
				"The two passive E.K. bumpers have no bulb: their cut-outs hold only the bumper's mounting. The caps of the three thumper bumpers are lit by the controlled lamps 37 and 53. "
				"The playfield sheet's wires are recorded; the back box diagram prints 30 for A2J1-1 and 50 for A2J1-8."
			),
		},
		"wiring": {
			"board": "Transformer and rectifier A2, uncontrolled", "power_connection": "A2J1-8, A2J1-5", "power_wire": "10 (A2J1-8), 70 (A2J1-5)",
			"return_connection": "A2J1-2, A2J1-1", "return_wire": "40 (A2J1-2), 50 (A2J1-1)", "nominal_voltage_v": 5.9, "voltage_type": "ac",
		},
		"provenance": prov("validated", S_MANUAL, *PHOTO_SOURCES.values(), S_TABLE, S_PROFILE),
		"spatial": located("validated" if all(item["provenance"]["status"] == "validated" for item in sockets) else "observed", *sockets),
	}


GI_STRINGS = (
	("back-box-fourteen", "Back box general illumination, fourteen lamps", 2, 14, "Back box insert A1", "cabinet.backglass", "A2J3-11", "10", "A2J3-2", "50", "The back box diagram draws \"GEN. ILL. LAMPS (14)\" between these two pins in the A1 insert."),
	("back-box-thirteen", "Back box general illumination, thirteen lamps", 3, 13, "Back box insert A1", "cabinet.backglass", "A2J3-10", "70", "A2J3-1", "40",
		"The back box diagram draws \"GEN ILL LAMPS (13)\" in the A1 insert between A2J3-10 and a pin it prints A3J3-1. Its own A3 connector list leaves A3J3-1 unused and its A2 list makes A2J3-1 the general illumination return, so that is the pin meant."),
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
		"provenance": prov("validated", S_MANUAL, S_PROFILE),
		"spatial": not_applicable("cabinet_or_service", S_MANUAL),
	}


def all_outputs() -> list[dict]:
	items = [coil_output(address) for address in sorted(COILS)]
	items.append(general_illumination())
	items.extend(illumination_string(*row) for row in GI_STRINGS)
	items.extend(unused_coil(address) for address in SPARE_DRIVERS)
	items.extend([synthetic_flipper(45, "right"), flipper_output(46, "right"), synthetic_flipper(47, "left"), flipper_output(48, "left")])
	items.extend(lamp_output(public) for public in sorted(LAMPS))
	items.extend(unused_lamp(public) for public in sorted(UNUSED_LAMPS))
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
			"On an untilted drain the ROM counts the bonus into the score, striking the 1000 chime (4); a tilted ball's bonus is not counted. If another ball is to be played, it then resets the drop targets (13), pulses the saucer kicker (8) and kicks the ball. The drain that ends the game fires none of 13, 8 and 7: it drops the flipper relay (19) and leaves the ball in the outhole, ready for the next credit. The coin lockout (18) toggles on every drain. "
			"A credit with the ball in the outhole starts the game: it resets the targets, pulses the saucer kicker, raises the flipper relay (19) and fires 7.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AN-26-1200"),
		mechanism(
			"mechanism.top-saucer", "Top saucer", "kicker", [did(8)], [sid(29)],
			"A kick-out hole at the top centre, between the two E.K. bumpers and a little in front of them. The ball resting on switch 29 scores 3,000, lights the S-U-P-E-R letter of the lit arrow, moves the arrow, advances the bonus and is kicked out by public 8 about 0.9 s after it lands. "
			"The ROM fires the kicker by itself, so a recreation only has to hold the switch closed until the kick.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AO-26-1200"),
		mechanism(
			"mechanism.drop-target-bank", "Five-bank drop targets", "drop_target_bank", [did(13)], [sid(number) for number in range(1, 6)],
			"Five drop targets in line along the left wall, A at the rear to E at the front, each closing its own switch while it is down. One pair of reset coils (public 13), one at each end of the bank, lifts all five. Each target scores 500 and advances the bonus. "
			"When the fifth falls the ROM fires the reset. In the retained runs the first set scored 5,000 and lit DOUBLE BONUS (51), and the lit award moved from the double bonus insert (54) to the extra ball (38) and then the special (22), where it stays; options S27-S30 set what the second and later sets award. "
			"A new ball resets the targets and starts again at 54.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AS-2795-54"),
		mechanism(
			"mechanism.cycle-lanes-and-targets", "C-Y-C-L-E lanes and targets", "other", [], [sid(21), sid(20), sid(19), sid(18), sid(17)],
			"Two rollover lanes at the top, C left and Y right, and three stand-up targets on the right wall, C rearmost, L and E. Each scores 500, advances the bonus and puts out its lamp for the rest of the ball. "
			"In the retained runs the three targets together lit the bottom bumper's cap (37), and all five lit an outlane special; a second set on the same ball lit nothing more. The manual says that the targets alone also light the outlane special; the ROM waited for the whole word.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AS-2911-20"),
		mechanism(
			"mechanism.center-target", "Center target", "other", [], [sid(22)],
			"One stand-up target facing the player, in front of the bottom bumper. It does what the top saucer does: 3,000 points, the letter of the lit arrow, the next arrow and a bonus step.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AS-2911-19"),
		mechanism(
			"mechanism.super-letters", "S-U-P-E-R arrow and letters", "other", [], [sid(22), sid(29)],
			"Nothing moves. Five arrow outputs (4, 20, 36, 52, 5) each light a letter in the sprocket wheel at the rear and an arrow above the letter row, one at a time. Every 10-point score moves the arrow one place, and the center target and the saucer light the letter it points at and move it too. "
			"Completing the word clears all five letters and gives the award set by options S25 and S26; the retained runs had it set to none.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.spinners", "Two spinners", "other", [], [sid(31), sid(30)],
			"One spinner gate at each side wall. A turn scores 1,000 on the lit side and 10 on the other. In the retained 3-ball runs the right one is lit at the start of a ball and every 500-point score moves the light to the other side. The manual says that in a 5-ball game both start unlit and score 10 until the drop targets have been knocked down.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AS-2250-44 (left), AS-2250-45 (right)"),
		mechanism(
			"mechanism.ek-bumpers", "Two E.K. scoring bumpers", "other", [], [sid(25)],
			"Two passive bumpers with E.K. caps behind the saucer: a skirt switch each, in parallel on 25, and neither coil nor lamp. They score 10 and leave the ball's motion to the rubber and the body.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, S_IPDB),
		mechanism(
			"mechanism.top-red-targets", "Two top red targets", "other", [], [sid(26)],
			"One stand-up target in front of each E.K. bumper, in parallel on 26; they score 100 and drive nothing else.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AS-2911-3"),
		mechanism(
			"mechanism.lower-lanes", "Feeder lanes and outlanes", "other", [], [sid(32), sid(24), sid(23)],
			"One flipper feeder lane and one outlane per side. The feeder lanes share switch 32, score 500 and advance the bonus. An outlane scores 1,000 while unlit; with its SPECIAL lit it gives the award of options S31 and S32 instead, which in the retained runs was none, so the lit lane scored nothing. "
			"With option S24 off only one side is lit, and each 10-point score moves it to the other.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AS-2806-1"),
		mechanism(
			"mechanism.thumper-bumpers", "Three thumper bumpers", "other", [did(9), did(10), did(11)], [sid(40), sid(39), sid(38)],
			"The top one stands right of the centre, the middle one left and the bottom one in the centre in front of them. Each skirt switch makes the ROM fire its own coil: 40 fires 9, 39 fires 10 and 38 fires 11. "
			"The top and middle ones score 10, or 100 while their shared cap lamps (53) are lit, which every 10-point score toggles. The bottom one scores 10, or 1,000 once the C, L and E targets have lit its cap (37).",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AN-26-1200"),
		mechanism(
			"mechanism.slingshots", "Two slingshots", "other", [did(12), did(14)], [sid(37), sid(36)],
			"The pair above the flippers, each with two leaf switches behind its rubber: 37 makes the ROM fire the left coil (12) and 36 the right (14). They score 10 and, like every closure worth 10 points, move the arrow and a lit outlane and toggle the upper bumpers' caps. After a tilt the left one fired no coil and scored nothing, and still moved the arrow and lit the caps.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="AN-26-1200"),
		mechanism(
			"mechanism.flippers", "Two flippers", "other", ["device.left-flipper", "device.right-flipper", did(19)],
			["switch.left-flipper-button", "switch.right-flipper-button"],
			"Two flippers whose buttons switch the coils directly through the K1 relay (public 19), without a CPU input. The ROM raises the relay from game start to game over and drops it on a tilt.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, S_IPDB, part="AQ-25-500/34-5050"),
		mechanism(
			"mechanism.chime-box", "Four-tone chime box", "other", [did(2), did(3), did(4), did(5)], [],
			"Four chime coils in the cabinet, no sound board. The ROM plays a tune on them at power-up and strikes them for scores, coins and the bonus count. The manual gives S8 as the switch for the melodies; with S8 off both ROMs that were run still played the power-up tune, so S8 does not silence that one.",
			S_MANUAL, S_TABLE_SCRIPT, S_RUNTIME, part="CN-31-2000"),
	]


def relationships() -> list[dict]:
	items = [
		("rel.left-slingshot", "direct", sid(37), did(12)),
		("rel.right-slingshot", "direct", sid(36), did(14)),
		("rel.top-thumper-bumper", "direct", sid(40), did(9)),
		("rel.middle-thumper-bumper", "direct", sid(39), did(10)),
		("rel.bottom-thumper-bumper", "direct", sid(38), did(11)),
		("rel.saucer", "pulse", sid(29), did(8)),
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
		{"id": "evelknie", "description": "Evel Knievel", "year": "1977", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "The 1977 production ROM set (U2 722-17_2.716, U6 720-20_6.716) and the reference for this definition: GEN_BY17, six-digit displays (dispBy6), FLIP_SW(FLIP_L), chimes, no sound board."},
		{"id": "evelknib", "clone_of": "evelknie", "description": "Evel Knievel (Free Play)", "year": "2008", "manufacturer": "Bally / Oliver", "flags": 0, "physical_compatibility": "compatible",
		 "variant_notes": (
			 "A Bally/Oliver replacement set (one 2732 game ROM evel2732.u2 and a 2732 U6 72132fn.u6) for the same machine. The info.txt in its archive says free play is on when S17, S18 and S19 are all on, that credits then never fall below 01, and that player 1's display shows the version number after power-on. It also says to burn the file on a 2732 EPROM. PinMAME loads both ROMs as 4 KiB images, where the production set has two 2 KiB 2716s, so a physical installation needs an MPU board configured for 2732s. "
			 "In the retained runs it fires the same solenoid-test outputs in the same order, shows the same solenoid and switch numbers, blinks the same lamps in the lamp test and answers the same gameplay stimuli with the same points, coils and lamps. Player 1's display shows that version, 02, in turn with 00 until the start of a game clears it, where evelknie shows only 00. "
			 "The one other difference is the random match number at the end of a game. Free play was off in every run."
		 )},
		{"id": "evelknic", "clone_of": "evelknie", "description": "Evel Knievel (Free Play+)", "year": "2019", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "compatible",
		 "variant_notes": (
			 "A 2019 replacement set of the same two 2716 sizes (U2 EvelKnievel_U2.2716 and U6 System-17_U6.2716) for the same machine. PinMAME gives it the same generation, displays, flipper and input definition as evelknie, and its source comment says the set \"also features for example 'Remove Tilt exploit bug'\". "
			 "The authorized ROM library does not hold it, so it was not run; nothing here claims how else its rules differ."
		 )},
	]


def excerpt_entries(source_id: str) -> list[dict]:
	seed = json.loads(EXCERPT_SEED_PATH.read_text(encoding="utf-8"))
	entries = []
	for item in seed["excerpts"]:
		if item["source"] != source_id:
			continue
		entry = {
			"id": f"excerpt.evel-knievel.{item['name']}",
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


# photo-register page -> (URI, acquisition time, retained file, SHA-256, attribution, what the photograph shows)
PHOTO_FOLDER = "by-machine/bally.evel-knievel.1977"
PINSIDE_GALLERY = "https://pinside.com/pinball/forum/topic/evel-knievel-restore-has-started/gallery"
PHOTO_RECORDS = {
	"bare-playfield": ("https://www.ipdb.org/images/4499/image-20.jpg", "2026-12-23T23:28:10Z", "ipdb-4499/image-20.jpg", "Mark Clayton, via the Internet Pinball Database",
		"IPDB 4499 photo \"Blank Playfield\", 1024x1997: a bare playfield board from above, square on, with every cut-out, insert and drilled hole and no parts."),
	"bare-underside": ("https://www.ipdb.org/images/4499/image-21.jpg", "2026-12-23T23:28:11Z", "ipdb-4499/image-21.jpg", "Mark Clayton, via the Internet Pinball Database",
		"IPDB 4499 photo \"Blank Playfield - Reverse\", 1024x1924: the underside of a bare board, player's end at the bottom, left and right mirrored."),
	"wired-front": ("https://www.ipdb.org/images/4499/image-35.jpg", "2026-12-23T23:28:23Z", "ipdb-4499/image-35.jpg", "John Gray, via the Internet Pinball Database",
		"IPDB 4499 photo of a wired underside, 1200x1600, front two thirds, player's end at the top."),
	"wired-rear": ("https://www.ipdb.org/images/4499/image-36.jpg", "2026-12-23T23:28:22Z", "ipdb-4499/image-36.jpg", "John Gray, via the Internet Pinball Database",
		"IPDB 4499 photo of the same wired underside, 1200x1600, rear two thirds, player's end at the top."),
	"wired-angle": ("https://www.ipdb.org/images/4499/image-37.jpg", "2026-12-23T23:28:21Z", "ipdb-4499/image-37.jpg", "John Gray, via the Internet Pinball Database",
		"IPDB 4499 photo of the same wired underside, 1200x1600, the whole board seen at an angle, player's end at the top."),
	"stripped-playfield": (PINSIDE_GALLERY, "2026-12-23T23:40:32Z", "pinside-evel-knievel-restore/28-pinside_forum_4226654_db8e7b9a6032.jpg", "tatman9999 on Pinside",
		"Photo 28 of the Pinside topic \"Evel Knievel restore new NOS playfield (finished)9/4/18\", 1537x2048: the rear half of another machine's playfield from above, stripped of plastics and bumpers, bulbs still in some lane sockets."),
}


def photo_sources() -> list[dict]:
	items = []
	for page, (uri, acquired, path, attribution, locator) in PHOTO_RECORDS.items():
		image = PHOTO_SEED["pages"][page]["image"]
		if image["path"] != f"{PHOTO_FOLDER}/{path}":
			raise SystemExit(f"{page}: the source record and the photo register name different files")
		items.append({
			"id": PHOTO_SOURCES[page], "kind": "human_review", "uri": uri, "acquired_at": acquired, "sha256": image["sha256"], "original_filename": path.rsplit("/", 1)[-1],
			"locator": f"{locator} Retained as external:pinmame-manuals/{PHOTO_FOLDER}/{path}. The pixel reads and the fit are in tools/seeds/bally/{SLUG}-photo-register.json.",
			"license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": attribution,
		})
	return items


def sources() -> list[dict]:
	folder = "external:pinmame-manuals/by-machine/bally.evel-knievel.1977"
	return [
		{"id": S_CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": "PinmameGetGames entries evelknie, evelknib and evelknic (both clones of evelknie); acquired_at is the pinned revision's commit time", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": (
			 "src/wpc/by35games.c lines 18-22 (dispBy6 layout) and 107-131 (the three drivers: INITGAME GEN_BY17, dispBy6, FLIP_SW(FLIP_L), no sound board, GAME_USES_CHIMES); src/wpc/driver.c lines 156-158 (BY17-722, dated 06/77, 10/08 and 01/19); "
			 "src/wpc/by35.c (PIA handlers, by35_lampStrobe, the -7 to -5 diagnostic inputs at lines 477-484, core_updateSw(core_getSol(19))); "
			 "src/wpc/core.c lines 1793-1870 (core_updateSw: the flipper column and the synthetic flipper outputs), 2832-2838 (flipMask) and 2208 (core_swSeq2m: public = matrix index - 7); "
			 "src/wpc/core.h line 332 (CORE_FLIPPERSWCOL 11), lines 351-358 (the eight flipper-column bits). acquired_at is the pinned revision's commit time"
		 ),
		 "license": "BSD-3-Clause for src/wpc/by35games.c, by35.c and by35.h, whose first line carries the marker; PinMAME old MAME license for the unmarked src/wpc/core.c, core.h and driver.c (pinned LICENSE)", "attribution": "PinMAME contributors"},
		{"id": S_PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by17.json", "revision": PROFILE_REVISION, "acquired_at": PROFILE_COMMITTED_AT,
		 "locator": "Controller profile pinmame.by17 as last changed at the revision given: public ranges for switches (-7..-5, 1..48, 81..88), option switches 1..32, solenoids 1..15, 17..20 and 45..48, and lamps; momentary address = selector + 1, continuous outputs at 17-20, the synthetic flipper pairs 45/46 and 47/48, and the profile-local identities 1..4 for general illumination, which no controller output drives",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors"},
		{"id": S_IPDB, "kind": "human_review", "uri": "https://web.archive.org/web/20250209014332id_/https://www.ipdb.org/machine.cgi?id=4499", "acquired_at": "2026-12-23T23:25:35Z", "sha256": IPDB_PAGE_SHA, "original_filename": "machine-4499.html",
		 "locator": "IPDB machine id 4499, https://www.ipdb.org/machine.cgi?id=4499, as captured by the Wayback Machine on 2025-02-09: Evel Knievel, Bally Manufacturing Corporation, solid state, project date July 06, 1976, manufactured June 1977, model number 1094-E, MPU Bally AS-2518-17, 14,000 units (confirmed); design Gary Gayton, art Paul Faris.",
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database", "rights": "Rights not asserted; the retained copy is kept locally for curation", "excerpts": excerpt_entries(S_IPDB)},
		{"id": S_MANUAL, "kind": "manual", "uri": f"{folder}/ipdb-4499/Bally_1977_Evel_Knievel_Manual.pdf", "sha256": MANUAL_SHA, "original_filename": "Bally_1977_Evel_Knievel_Manual.pdf",
		 "source_id": "ipdb.4499", "acquired_at": "2026-12-23T23:25:35Z", "rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed",
		 "locator": (
			 "49-page image-only scan of the Bally game #1094-E Evel Knievel instructions, FO-541, with its schematics, from https://www.ipdb.org/files/4499/Bally_1977_Evel_Knievel_Manual.pdf (Wayback Machine capture of 2024-12-15). "
			 "PDF pages 4-7: installation, operation, bookkeeping and features; 8-11 and 14: game adjustments; 12: Figure II playfield parts; 16: self tests; 20: solenoid and switch identification; 21: Figure V switch and solenoid locations; 22-23: assembly adjustments and parts list; "
			 "36-37: lamp driver A5 W-1182-2c; 38-39: solenoid driver A3 W-1183-2c; 44-45: back box wiring W-1186-2C sheet 1; 46-47: playfield wiring sheet 2; 48-49: cabinet wiring sheet 3."
		 ),
		 "license": "NOASSERTION", "attribution": "Bally Manufacturing Corporation; hosted by IPDB", "excerpts": excerpt_entries(S_MANUAL)},
		*photo_sources(),
		{"id": S_FREE_PLAY_NOTE, "kind": "human_review", "uri": "external:pinmame-roms/evelknib.zip", "sha256": FREE_PLAY_ARCHIVE_SHA, "acquired_at": "2026-12-23T23:30:00Z", "original_filename": "evelknib.zip",
		 "locator": f"The member info.txt (1030 bytes, SHA-256 {FREE_PLAY_NOTE_SHA}) of the user-authorized ROM archive evelknib.zip, the ROM author's note; acquired_at is the time it was read",
		 "license": "NOASSERTION", "rights": "Rights not asserted; ROM bytes remain external", "attribution": "Oliver, author of the replacement ROM", "excerpts": excerpt_entries(S_FREE_PLAY_NOTE)},
		{"id": S_LIBRARY, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/bally/{SLUG}/library/Bally.vbs", "sha256": BALLY_VBS_SHA, "acquired_at": "2026-12-23T23:42:38Z",
		 "locator": f"Bally.vbs (header 'Last Updated in VBS v3.61') and core.vbs (SHA-256 {CORE_VBS_SHA}), the VPinMAME libraries the table loads: cabinet-switch constants (lines 21-37), flipper key handlers and core.vbs's flipper solenoid constants (lines 2862-2865).",
		 "license": "NOASSERTION", "attribution": "VPinMAME contributors", "excerpts": excerpt_entries(S_LIBRARY)},
		{"id": S_TABLE_SCRIPT, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/bally/{SLUG}/{TABLE_NAME}/script.vbs", "sha256": EMBEDDED_SCRIPT_SHA, "known_working": True, "acquired_at": "2026-12-23T23:25:36Z",
		 "locator": "The retained table's embedded script (605 lines): cGameName evelknie (line 9), SolCallback and flipper callbacks (28-39), general illumination (63), tilt, trough, saucer and drop targets (95-109), switch handlers (132-173), lamp bindings (179-228), the option-switch form (303-323) and slingshots (338 and 356).",
		 "license": "NOASSERTION", "attribution": "HauntFreaks and 32assassin; Inkochnito (option-switch form)", "excerpts": excerpt_entries(S_TABLE_SCRIPT)},
		{"id": S_CORPUS, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{CORPUS_REVISION}/Evel%20Knievel%20%28Bally%201977%29%20HF%2032A%20v4.0.1.vbs",
		 "revision": CORPUS_REVISION, "sha256": CORPUS_SCRIPT_SHA, "known_working": False, "acquired_at": CORPUS_COMMITTED_AT,
		 "locator": f"Thalamus's 2018 patch of the retained table's script, not a copy of it: its header says 'Table not verified yet'. It sets UseSolenoids to 2 where the embedded script has 1, adds a ball mass, an exit handler and positional sound, and keeps every switch, solenoid and lamp binding. The same corpus holds the script of a later build, 'Evel Knievel (Bally 1977) 5.0.vbs' (SHA-256 {CORPUS_LATER_SCRIPT_SHA}), which binds the same switches, solenoids and lamps. acquired_at is the pinned corpus revision's commit time.",
		 "license": "NOASSERTION", "attribution": "HauntFreaks and 32assassin; patched by Thalamus; pinned copy in sverrewl/vpxtable_scripts"},
		{"id": S_TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/bally/{SLUG}/{TABLE_NAME}.vpx", "sha256": SEED["table_sha256"], "original_filename": f"{TABLE_NAME}.vpx", "known_working": True, "acquired_at": "2026-12-23T23:25:36Z",
		 "locator": (
			 f"HauntFreaks and 32assassin's VPX table, file version 4.0.1 (34,643,968 bytes), copied from the user's tables archive; vpxtool git:v0.33.3 extraction of {EXTRACTION_FILE_COUNT} files and {EXTRACTION_BYTE_COUNT:,} bytes, canonical manifest {SEED['extraction_manifest_sha256']}; "
			 f"playfield bounds left=0 top=0 right={BOUNDS['right']:g} bottom={BOUNDS['bottom']:g}, so normalized coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g}. Every object used is frozen in tools/seeds/bally/{SLUG}-spatial.json."
		 ),
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "HauntFreaks and 32assassin", "excerpts": excerpt_entries(S_TABLE)},
		{"id": S_CALLOUTS, "kind": "human_review", "uri": f"internal:tools/seeds/bally/{SLUG}-callouts.json", "sha256": file_sha256(CALLOUT_SEED_PATH), "acquired_at": "2026-12-23T23:27:23Z",
		 "locator": "Independent pixel reads of the numbered callouts on the manual's Figure V (PDF page 21, printed page 18) and of the parts and keys on its Figure II (PDF page 12, printed page 9), with the fits, checks and exclusions that tools/drawing_callouts.py evaluates; acquired_at is the time the page renders were made.",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors, read from Bally Manufacturing Corporation's drawings"},
		{"id": S_OPTIONS, "kind": "rom_static_analysis", "uri": f"internal:tools/seeds/bally/{SLUG}-option-switch-reads.json", "revision": PINMAME_REVISION, "sha256": file_sha256(OPTION_SEED_PATH), "acquired_at": "2026-12-23T23:50:00Z",
		 "locator": "Every instruction of the evelknie and evelknib programs that reads a RAM copy of the option switches, with the switches its mask tests, by tools/evel_knievel_option_switches.py from the hash-pinned ROM images; revision is the PinMAME revision whose ROM hashes and memory map it uses, acquired_at the time of the analysis.",
		 "license": "NOASSERTION", "attribution": "Local analysis of the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": S_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": "2026-12-23T23:35:00Z",
		 "locator": "Pinned LibPinMAME harness runs from empty NVRAM: the solenoid test of evelknie and evelknib paired with its displayed numbers, the switch test over the matrix addresses, the lamp test, and gameplay, S-U-P-E-R, C-Y-C-L-E, drop target, game-end, four-player and tilt probes. Raw runs, scenarios and hashes are listed in the summary; acquired_at is the time its last run was written.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
	]


def build_definition() -> tuple[dict, dict]:
	definition = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Evel Knievel", "manufacturer": "Bally", "year": 1977, "kind": "physical_pinball",
			"ipdb_id": 4499, "opdb_id": "G59wx-MLnZ3",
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
	callouts = drawing_callouts.apply_to_definition(definition, CALLOUT_SEED, S_CALLOUTS)
	if unvalidated(definition):
		definition["coverage"].update(status="partial", missing=["spatial_placement"])
		definition["coverage"]["dimensions"]["spatial_placement"] = "observed"
		definition["knowledge"]["status"] = "partial"
	return definition, callouts


# Parts this close together are one assembly: a bumper's coil, skirt switch and cap bulb, or a lane slot and its switch.
ASSEMBLY_RADIUS = 0.02


def held_out_assemblies(definition: dict, seed: dict) -> list[dict]:
	"""Re-check every placement that shares its place with another one checked on its page, or with a control, on fits without them.

	Two placements of one assembly, or a placement and a control on the same part, would otherwise
	confirm each other. Raises when a placement no longer agrees once the rest of its assembly is out.
	"""
	points = drawing_callouts.placements_of(definition)
	near = lambda a, b: drawing_callouts.distance(a, b) < ASSEMBLY_RADIUS
	items = []
	for key, check in sorted(seed["checks"].items()):
		page = seed["pages"][check["page"]]
		twins = sorted(other for other, value in seed["checks"].items() if other != key and value["page"] == check["page"] and near(points[other], points[key]))
		controls = [control for control in page["controls"] if not near(control["xy"], points[key])]
		if not twins and len(controls) == len(page["controls"]):
			continue
		reduced = {
			**seed, "checks": {other: value for other, value in seed["checks"].items() if other not in twins},
			"pages": {**seed["pages"], check["page"]: {**page, "controls": controls}},
		}
		decision = drawing_callouts.evaluate(reduced, points)["placements"][key]
		if not decision["agrees"]:
			raise SystemExit(f"{key}: the drawing confirms it only with help from its own assembly: {decision}")
		items.append({
			"placement": key, "page": check["page"], "without_placements": twins, "without_controls": [control["feature"] for control in page["controls"] if control not in controls],
			"control_offset": decision["control_offset"], "callout_offset": decision["callout_offset"],
		})
	return items


def placed(definition: dict) -> list[dict]:
	return [item for collection in ("inputs", "outputs") for device in definition[collection] for item in (device.get("spatial") or {}).get("placements", [])]


def unvalidated(definition: dict) -> list[str]:
	return sorted(item["id"] for item in placed(definition) if item["provenance"]["status"] != "validated")


def build_report(definition: dict, callouts: dict) -> tuple[dict, str]:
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
	illumination = {key: item for key, item in sorted(REGISTER["positions"].items()) if key.startswith("gi.")}
	used_positions = sorted(key for key in REGISTER["positions"] if key not in illumination)
	held_out = held_out_assemblies(definition, CALLOUT_SEED)
	projections = [
		{"devices": ["switch.outhole", "device.outhole-kicker"], "class": "one assembly: the switch and the kicker share the outhole opening in the wood under the apron"},
		{"devices": ["device.left-slingshot", "device.right-slingshot"], "class": "hidden coil projected onto the centre of the table's slingshot wall"},
		{"devices": ["switch.right-slingshot", "switch.left-slingshot"], "class": "two parallel contacts on one address, one placement per contact at its hole through the wood"},
		{"devices": ["switch.top-saucer", "device.saucer-kicker", *(f"{kind}.{name}-thumper-bumper" for kind in ("device", "switch") for name in ("top", "middle", "bottom")), "lamp.bottom-thumper-bumper", "lamp.top-and-middle-thumper-bumpers"],
		 "class": "coil, switch and cap lamp of one assembly at that assembly's centre"},
		{"devices": ["device.drop-target-reset"], "class": "one placement per reset coil, at the coil's own end of the bank's routed slot"},
		{"devices": ["switch.tilt-panel-plumb-bob-and-ball-tilts"], "class": "the panel tilt alone, the one of its three contacts that sits under the playfield"},
	]
	excluded = [
		"The insert lights L1-L57 are overlays with no bulb and mark no socket; the measured sockets are used instead. The ones the photo register names as an object check are the bumpers' cap lights L37, L53 and L53a and the credit window's L59.",
		"L59 is a bulb light with no bulb model; the drilled hole is used.",
		"gi10-gi14, Light1-Light9, Light13-Light19 and Light23-Light25 are general illumination, whose sockets are measured on the photographs instead. GI_Bumper_4 and GI_Bumper_5 light the two E.K. bumpers, which hold no bulb on the machine.",
		"The table numbers its drop targets from the front, SW1 to SW5; the manual numbers them from the rear. The placements follow the manual.",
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
			"photo_register_seed_sha256": file_sha256(PHOTO_SEED_PATH), "callout_seed_sha256": file_sha256(CALLOUT_SEED_PATH), "manual_sha256": MANUAL_SHA,
		},
		"extraction": {"tool": "vpxtool git:v0.33.3", "file_count": EXTRACTION_FILE_COUNT, "byte_count": EXTRACTION_BYTE_COUNT, "manifest_game": EXTRACTION_GAME},
		"placement_count": len(placed(definition)),
		"placement_status_counts": dict(sorted(by_status.items())),
		"not_applicable_counts": counts,
		"not_applicable_inputs": reasons["inputs"],
		"not_applicable_outputs": reasons["outputs"],
		"photo_register": {
			"rule": (
				"The retained table's playfield picture is a clean redraw of the playfield that the table draws edge to edge, so its pixels are table coordinates and need no fit. Each photograph is fitted to that frame with a least-squares homography over at least "
				f"{playfield_register.MIN_CONTROLS} controls. Every check of a position on another page must lie within {PHOTO_SEED['limit']} normalized, or generation fails, and a fit leaves out all controls within {playfield_register.HOLD_OUT} of the position it measures or checks. "
				"A position is enclosed when the remaining controls surround it both where it is measured and in at least one photograph that checks it; the register validates only enclosed positions."
			),
			"limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "retained_artifacts": PHOTO_SEED["retained_artifacts"], "pages": REGISTER["pages"],
			"positions": {key: item for key, item in REGISTER["positions"].items() if key not in illumination},
		},
		"general_illumination": {"device": "gi.general-illumination", "sockets": illumination, "open_holes": REGISTER["open_holes"]},
		"callout_check": drawing_callouts.summary(CALLOUT_SEED, callouts, CALLOUT_SEED_PATH.relative_to(ROOT).as_posix(), file_sha256(CALLOUT_SEED_PATH)),
		"callout_held_out_assemblies": held_out,
		"callout_exclusions": CALLOUT_SEED["excluded_checks"],
		"projections": projections,
		"excluded_objects": excluded,
		"unresolved": open_items,
		"promotion_decision": (
			"Author ready: every playfield device has a validated placement, from the photo register or from a table object that the manual's drawings or a photograph confirms, and no authoring question is open."
			if status == "author_ready" else "Not promotable: the placements listed as unresolved have no confirming evidence."
		),
	}
	page_rows = [
		f"| `{key}` | {PHOTO_SEED['pages'][key]['locator']} | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in REGISTER["pages"].items()
	]
	summary = report["callout_check"]
	lines = [
		"# Evel Knievel (Bally 1977) spatial audit",
		"",
		f"Coverage: **{status}**. {report['promotion_decision']}",
		"",
		f"The coordinate frame is the retained `{TABLE_NAME}.vpx` (HauntFreaks and 32assassin) at SHA-256 `{SEED['table_sha256']}`, extracted with vpxtool git:v0.33.3 "
		f"({EXTRACTION_FILE_COUNT} files, {EXTRACTION_BYTE_COUNT:,} bytes, canonical manifest `{SEED['extraction_manifest_sha256']}`). Its bounds are `left=0 top=0 right={BOUNDS['right']:g} bottom={BOUNDS['bottom']:g}`, "
		f"so table coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g} rounded to six places; measured coordinates carry three.",
		"",
		f"There are {len(placed(definition))} placements: {', '.join(f'{count} {name}' for name, count in sorted(by_status.items()))}. Every other device carries a controlled `not_applicable` record "
		f"({', '.join(f'{count} {reason}' for reason, count in counts.items())}).",
		"",
		"## Positions measured on photographs",
		"",
		"The table draws its inserts as lights without bulbs, which mark no socket, and the manual has no lamp drawing. The sockets were therefore measured on photographs. "
		"The frame is the table's own playfield picture, `Playfield2.png`: a clean redraw of the artwork, the inserts and the cut-outs, which the table draws edge to edge. It shows no drilled holes, so it serves as the frame and measures nothing. "
		"The measurements come from a bare board photographed from both sides, and the checks from three photographs of a wired underside and one of another machine's stripped playfield. "
		"Independent readers took the pixels without seeing any table or definition data. Each photograph is fitted to the picture through the inserts, cut-outs and lane slots it shares with it. "
		"The two faces of the bare board also use the corners where the side edges meet the front edge; the front corners themselves are notched, so each corner is the intersection of the extended edges.",
		"",
		"| Page | Photograph | Controls | Largest residual | Largest leave-one-out |",
		"| --- | --- | ---: | ---: | ---: |",
		*page_rows,
		"",
		f"{len(used_positions)} positions besides the general illumination come from this register: {sum(1 for key in used_positions if key.startswith('lamp.'))} lamp sockets, both contacts of each slingshot, the panel tilt, the outhole, the two ends of the drop target bank and, as a check on the table's own points, the saucer, the five bumpers and the two flipper shafts. "
		f"Each is confirmed on another page or by the table's object, and the largest offset is {largest} against a limit of {PHOTO_SEED['limit']} normalized; generation fails beyond it. "
		+ ("The controls enclose every position, both where it is measured and in a photograph that checks it." if all(item["enclosed"] for item in REGISTER["positions"].values()) else "The controls do not enclose every position, which keeps the record partial."),
		"",
		"Two sets of positions rest on fewer views. The sockets of the U and R letters in the rear wheel and the left spinner's lamp are checked only between the two faces of the bare board, because the saucer's coil and the wiring hide them on the wired one. "
		"The panel tilt is a weighted blade switch screwed under the wood, so it is measured on one photograph of the wired underside and checked on two others.",
		"",
		"## Figure V and Figure II check",
		"",
		f"The manual's Figure V numbers every playfield switch and solenoid, and Figure II draws the parts themselves. {summary['validated']} of {summary['checked']} checked placements agree with their own callout or part within {summary['limit']} normalized under both fits of `tools/drawing_callouts.py`.",
		"",
		f"{len(held_out)} checked placements share their place with another placement checked on the same drawing, or with a control of the fit. Each was checked again on fits without the rest of its assembly: "
		f"all agree, the largest offset being {max(max(item['control_offset'], item['callout_offset']) for item in held_out)}.",
		"",
		"Placements left out of this check, all confirmed by the photo register instead:",
		"",
		*(f"- `{key}`: {why}." for key, why in CALLOUT_SEED["excluded_checks"].items()),
		"",
		"## General illumination",
		"",
		f"The playfield string `gi.general-illumination` has {len(illumination)} bulbs. {ILLUMINATION_NOTE} The back box and coin door strings have their own devices and no playfield position.",
		"",
		"Each socket is measured at its drilled hole in the bare board seen from above and checked on the board's other face, on the wired undersides or on the stripped playfield. The offsets:",
		"",
		"| Socket | x | y | Check offsets |",
		"| --- | ---: | ---: | --- |",
		*(f"| `{key}` | {item['x']} | {item['y']} | {', '.join(str(value) for value in offsets(item))}{'' if item['enclosed'] else ' (extrapolated)'} |" for key, item in illumination.items()),
		"",
		f"The inventory is closed from the wood's side. A reader listed every open hole of lamp size or larger in the bare board that is not an insert, {len(REGISTER['open_holes'])} in all. "
		f"{sum(1 for hole in REGISTER['open_holes'] if hole.get('position', '').startswith('gi.'))} are illumination sockets and {sum(1 for hole in REGISTER['open_holes'] if not hole.get('position', 'gi.').startswith('gi.'))} are other positions of the register. The remaining {sum(1 for hole in REGISTER['open_holes'] if 'part' in hole)}:",
		"",
		*(f"- {hole['part']}." for hole in REGISTER["open_holes"] if "part" in hole),
		"",
		"Three bright round parts near the rear edge of the wired underside look like sockets at first sight; they are the nuts of the three arch-rail posts that Figure II draws there. The cut-outs of the two E.K. bumpers hold no socket on the wired board or the stripped one.",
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
		raise SystemExit("PINMAME_VPX_SOURCES_ROOT is required to write or verify the retained Evel Knievel extraction manifest")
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
		raise SystemExit(f"Evel Knievel retained extraction identity mismatch: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")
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
		print(f"Evel Knievel extraction manifest written: {write_extraction_manifest()}")
		return 0
	if args.verify_extraction:
		print(f"Evel Knievel retained extraction matches its pinned manifest identity: {verify_extraction()}")
		return 0
	built, callouts = build_definition()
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
	report, report_md = build_report(built, callouts)
	outputs = ((args.knowledge, note), (args.report_json, canonical_bytes(report)), (args.report_md, report_md.encode("utf-8")), (target, definition))
	if args.check:
		drifted = False
		for path, want in outputs:
			if not path.exists() or path.read_bytes() != want:
				print(f"canonical content mismatch: {path}", file=sys.stderr)
				drifted = True
		if drifted:
			return 1
		print("Evel Knievel definition, knowledge note and spatial report match the deterministic curator.")
		return 0
	for path, want in outputs:
		write_bytes(path, want)
		print(f"wrote {shown(path)}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
