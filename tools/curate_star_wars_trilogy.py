"""Curate the physical Sega Star Wars Trilogy (1997) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and reads five committed seeds: the retained table's object coordinates
(tools/star_wars_trilogy_spatial_seed.py), the factory drawing readings (tools/drawing_callouts.py), and the photo register and two
sets of cameras that measure every other position (tools/star_wars_trilogy_spatial.py). Regeneration therefore reproduces the
canonical artifacts byte-for-byte without the external evidence roots. ``--check`` refuses drift, and ``--regenerate`` is the only
path that writes the definition, its knowledge note and its spatial report.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import os
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import aimed_lamps  # noqa: E402
import photo_camera_stability  # noqa: E402
import drawing_callouts  # noqa: E402
import star_wars_trilogy_spatial as spatial  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text  # noqa: E402

MACHINE_ID = "sega.star-wars-trilogy.1997"
PARTIAL_PATH = ROOT / "machines/partial/sega/star-wars-trilogy-1997.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/sega/star-wars-trilogy-1997.json"
DEFINITION_PATH = PARTIAL_PATH
KNOWLEDGE_PATH = ROOT / "knowledge/sega/star-wars-trilogy-1997.md"
KNOWLEDGE_SEED_PATH = ROOT / "tools/seeds/sega/star-wars-trilogy-1997.md"
SPOTLIGHTS = "tools/seeds/sega/star-wars-trilogy-1997-aimed-lamps.json"
SPATIAL_SEED_PATH = ROOT / "tools/seeds/sega/star-wars-trilogy-1997-spatial.json"
CALLOUT_SEED_PATH = ROOT / "tools/seeds/sega/star-wars-trilogy-1997-callouts.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/sega/star-wars-trilogy-1997.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/sega/star-wars-trilogy-1997.md"
RUNTIME_403_PATH = "evidence/runtime/whitestar/star-wars-trilogy-swtril43-service-tests-and-gameplay.json"
RUNTIME_401_PATH = "evidence/runtime/whitestar/star-wars-trilogy-swtril41-gameplay.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_SOURCE = "identity.sega.star-wars-trilogy.1997"
MANUAL_SOURCE = "manual.sega.star-wars-trilogy.1997"
CALLOUT_SOURCE = "drawing-callouts.star-wars-trilogy.2026-12-23"
PHOTO_SOURCE = spatial.PHOTOS
VPX_TABLE_SOURCE = "vpx-table.star-wars-trilogy"
VPX_SCRIPT_SOURCE = "vpx-script.star-wars-trilogy"
VPX_EXTRACTION_SOURCE = "vpx-extraction.star-wars-trilogy"
VPX_CORPUS_SOURCE = "vpx-script.cb2d3a8c8a3a9429"
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.star-wars-trilogy.swtril43"
RUNTIME_401_SOURCE = "runtime.star-wars-trilogy.swtril41"
ROM_SOURCE = "rom.sega.star-wars-trilogy.4-03"
ROM_401_SOURCE = "rom.sega.star-wars-trilogy.4-01"
RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "f91ed40c66016aeabced38aa9b437b720b6b3e9090146790317775098ac77dcb"
ROM_401_ARCHIVE_SHA256 = "ae6113097c3978757b45808d3602c63cefd5eebfe1bad6eace5a80b69c7bd91f"
BOTH_RUNS = (RUNTIME_SOURCE, RUNTIME_401_SOURCE)

TABLE_STEM = "Star Wars Trilogy (Sega 1997)"
TABLE_NAME = TABLE_STEM + ".vpx"
TABLE_SHA256 = "d326bcdf2695b66af80d45d1e9e6e16464b8cc40989f7fd1a54e0f1d10937227"
TABLE_BYTES = 46239744
SCRIPT_SHA256 = "0bb91109471a7c035d563db0c7ef1964681a3ae10d246315d483c826193ab81c"
CORPUS_SCRIPT_SHA256 = "cb2d3a8c8a3a94290363bf17d715e1fd0e1ae39e1379766ae038675a1afdd2fa"
CORPUS_PATH = "Star Wars Trilogy Siggis MOD1.1.vbs"
VPX_CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
MANUAL_NAME = "Sega_1997_Star_Wars_Trilogy_Manual.pdf"
MANUAL_SHA256 = "e8f6a95b744c7375213c7f6e8a1080f1ad186e35db2d31386354964320a4dc1d"
IPDB_PAGE_SHA256 = "620cd34048a7a3ae4f2d67e0f4547db7b0eb721426362b9cec4a5e2f26658a5d"
VPM_SEGA_SHA256 = "d6e508aac5163fc6d93155e630a1ef5e9c57c3ef3416ada8930dca046daf4924"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2162.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2162"

EXTRACTION_FILE_COUNT = 814
EXTRACTION_TOTAL_BYTES = 61392714
EXTRACTION_MANIFEST_SHA256 = "e9fddbe54f23ec9727e47a252b89a60a07ec17840afbcbadea63db2fd4368fb6"
VPX_DIRECTORY = "sega/star-wars-trilogy-1997"
EXTRACTION_RELATIVE_PATH = Path(f"{VPX_DIRECTORY}/{TABLE_STEM}")
EXTRACTION_MANIFEST_RELATIVE_PATH = Path(f"{VPX_DIRECTORY}/extracted-vpxtool.manifest.json")
# The Whitestar platform profile this record's controller facts were checked against. A change to the profile stops
# the curator until the record has been reviewed against it and this pin updated.
CONTROLLER_PROFILE_PATH = ROOT / "controllers/pinmame/whitestar.json"
CONTROLLER_PROFILE_SHA256 = "5b1684e64f6259cdfb5969b5543a2052b794524eba3ae0254e261257d06a6b12"

EXCERPT_ROOT = ROOT / f"evidence/excerpts/{MACHINE_ID}"
MANUALS_DIRECTORY = f"pinmame-manuals/by-machine/{MACHINE_ID}/ipdb-4054"
IPDB_URL = "https://www.ipdb.org/machine.cgi?id=4054"
IPDB_WAYBACK_URL = "https://web.archive.org/web/20250607171815id_/" + IPDB_URL
MANUAL_URL = "https://www.ipdb.org/files/4054/" + MANUAL_NAME
MANUAL_WAYBACK_URL = "https://web.archive.org/web/20210607093212id_/" + MANUAL_URL
EXCERPT_CREDIT = "curator, read from the rendered page"
QUOTE_CREDIT = "curator, quoted from the source file"

SWITCH_GROUP = "pinmame.input.switch"
DIP_GROUP = "pinmame.input.dip"
SOLENOID_GROUP = "pinmame.output.solenoid"
LAMP_GROUP = "pinmame.output.lamp"
GI_GROUP = "pinmame.output.gi"
CPU_BOARD = "Whitestar CPU/Sound board"
IO_BOARD = "Whitestar I/O Power Driver board 520-5137-01"


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


# --- Drivers -----------------------------------------------------------------------------------------
DRIVER_IDS = ("swtril30", "swtril41", "swtril43")
BASE_DRIVER_NOTE = (
	"segames.c builds all three drivers from one INITGAME(swtril43, GEN_WS, se_dmd128x32, 0) record (lower flippers only, no "
	"auxiliary board), one input-port set, the same sound ROMs and the same de_mSES1 machine driver, so the switch, solenoid, "
	"lamp and G.I. routing is the same; "
)
DRIVER_NOTES = {
	"swtril43": (
		"CPU 4.03 (swcpu.403) with display ROM swsedspa.400, the root set and the code the retained table loads. se.c knows this "
		"driver's fast-flip byte, so it alone publishes the game-on state at public 15."
	),
	"swtril41": (
		"CPU 4.01 (swcpu.401) with the same display ROM. Its gameplay run repeated the swtril43 scenario and drove the same "
		"coils and flashers from the same switches; flasher pulse counts and the moment of single edges differ slightly between the runs. But public 15 never changed: se.c sets the fast-flip byte only for a driver named swtril43. A host "
		"must not gate its flippers on 15 with this set."
	),
	"swtril30": (
		"CPU 3.00 (swcpu.300) with display ROM swsedspa.300. No archive of this set was available, so it was not run; the grouping "
		"rests on PinMAME's shared record. se.c sets no fast-flip byte for it, so public 15 stays silent as it does for swtril41."
	),
}


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, grid name, part cell, switch type, availability, roles, pulse)
SWITCHES: dict[int, tuple[str, str, str, str, str, tuple[str, ...], bool]] = {
	2: ("4th Coin Slot", "4TH COIN SLOT", "(Export Use)", "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT", "(Future Use)", "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", "Bill Acceptor", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT", "(Future Use)", "other", "optional", ("cabinet.coin.fifth",), True),
	12: ("4-Ball Trough 1 (Left)", "4-BALL TROUGH #1 (LEFT)", "180-5119-00", "microswitch", "used", ("ball.position",), False),
	13: ("4-Ball Trough 2", "4-BALL TROUGH #2", "180-5119-00", "microswitch", "used", ("ball.position",), False),
	14: ("4-Ball Trough 3", "4-BALL TROUGH #3", "180-5119-00", "microswitch", "used", ("ball.position",), False),
	15: ("4-Ball Trough VUK Opto", "4-BALL TROUGH VUK OPTO", "TRANS 520-5124-00 / REC 520-5125-00", "opto", "used", ("ball.position",), False),
	16: ("Shooter Lane", "SHOOTER LANE", "180-5100-01", "microswitch", "used", ("ball.position",), False),
	17: ("4-Bank Drop Target 1 (Top)", "4-BANK DROP #1 (TOP)", "180-5158-00", "microswitch", "used", ("target.down",), False),
	18: ("4-Bank Drop Target 2", "4-BANK DROP #2", "180-5158-00", "microswitch", "used", ("target.down",), False),
	19: ("4-Bank Drop Target 3", "4-BANK DROP #3", "180-5158-00", "microswitch", "used", ("target.down",), False),
	20: ("4-Bank Drop Target 4 (Bottom)", "4-BANK DROP #4 (BOTTOM)", "180-5158-00", "microswitch", "used", ("target.down",), False),
	21: ("Drop Target Hole Under-Trough", "DROP TARGET HOLE", "180-5145-02", "reed", "used", ("ball.path",), True),
	22: ("Big Ramp Enter Left", "BIG RAMP ENTER (LEFT)", "180-5145-00", "reed", "used", ("ball.path",), True),
	23: ("Big Ramp Exit", "BIG RAMP EXIT", "180-5145-00", "reed", "used", ("ball.path",), True),
	24: ("Big Ramp Enter Right", "BIG RAMP ENTER (RIGHT)", "180-5145-00", "reed", "used", ("ball.path",), True),
	28: ("(F)orce Stand-Up", "(F)ORCE S-U", "500-6138-01", "leaf", "used", (), True),
	29: ("F(o)rce Stand-Up", "F(O)RCE S-U", "500-6138-01", "leaf", "used", (), True),
	30: ("Fo(r)ce Stand-Up", "FO(R)CE S-U", "500-6138-01", "leaf", "used", (), True),
	31: ("For(c)e Stand-Up", "FOR(C)E S-U", "500-6138-01", "leaf", "used", (), True),
	32: ("Forc(e) Stand-Up", "FORC(E) S-U", "500-6138-01", "leaf", "used", (), True),
	34: ("Special Lane Under X-Wing", "SPECIAL", "500-5707-00", "microswitch", "used", (), False),
	35: ("X-Wing Home", "X-WING HOME", "180-5119-00", "microswitch", "used", ("position.home",), False),
	36: ("X-Wing Enable", "X-WING ENABLE", "180-5119-00", "microswitch", "used", ("position.safety",), False),
	37: ("X-Wing Loaded", "X-WING LOADED", "180-5145-02", "reed", "used", ("ball.position",), False),
	38: ("3-Bank Stand-Up Bottom", "3-BANK (BOTTOM)", "500-6189-03", "leaf", "used", (), True),
	39: ("3-Bank Stand-Up Middle", "3-BANK (MID)", "500-6189-03", "leaf", "used", (), True),
	40: ("3-Bank Stand-Up Top", "3-BANK (TOP)", "500-6189-03", "leaf", "used", (), True),
	43: ("Right Orbit Top", "RIGHT ORBIT TOP", "500-5707-00", "microswitch", "used", (), False),
	44: ("Right Orbit Bottom", "RIGHT ORBIT BOTTOM", "500-5706-00", "microswitch", "used", (), False),
	45: ("Top VUK", "TOP VUK", "180-5116-00", "microswitch", "used", ("ball.position",), False),
	46: ("Bottom VUK", "BOTTOM VUK", "180-5145-02", "reed", "used", ("ball.position",), False),
	47: ("Left Orbit Bottom", "LEFT ORBIT BOTTOM", "500-5707-00", "microswitch", "used", (), False),
	49: ("Top Turbo Bumper", "TOP TURBO BUMPER", "180-5015-03", "leaf", "used", (), True),
	50: ("Left Turbo Bumper", "LEFT TURBO BUMPER", "180-5015-03", "leaf", "used", (), True),
	51: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", "180-5015-03", "leaf", "used", (), True),
	52: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", "180-5015-03", "leaf", "used", (), True),
	53: ("Launch Button", "LAUNCH BUTTON", "500-6121-06", "button", "used", ("cabinet.launch",), False),
	54: ("Start Button", "START BUTTON", "500-6090-06", "button", "used", ("cabinet.start",), False),
	55: ("Slam Tilt", "SLAM TILT", "180-5022-00", "tilt", "used", ("cabinet.slam-tilt",), False),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "HANGER 535-5319-00 / CONTACT 535-7563-01", "tilt", "used", ("cabinet.tilt",), False),
	57: ("Left Outlane", "LEFT OUTLANE", "500-5707-00", "microswitch", "used", (), False),
	58: ("Left Return Lane", "LEFT RETURN LANE", "500-5707-00", "microswitch", "used", (), False),
	59: ("Left Slingshot", "LEFT SLINGSHOT", "180-5054-00", "microswitch", "used", (), True),
	60: ("Right Outlane", "RIGHT OUTLANE", "500-5707-00", "microswitch", "used", (), False),
	61: ("Right Return Lane", "RIGHT RETURN LANE", "500-5707-00", "microswitch", "used", (), False),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", "180-5054-00", "microswitch", "used", (), True),
}
UNUSED_SWITCHES = (1, 8, 9, 10, 11, 25, 26, 27, 33, 41, 42, 48, 63, 64)
CABINET_SWITCHES = (2, 3, 4, 5, 6, 7, 53, 54, 55, 56)
# Boxes the switch location drawing prints white (switch above the playfield); every other playfield switch is in a black box.
ABOVE_PLAYFIELD = (22, 23, 24, 37)
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]
_TROUGH_SCRIPT = "bsTrough.InitSw 0, 15, 14, 13, 12 with Balls = 4 (lines 185-190): the ball stack holds the address at 1 while a ball occupies that position"
# What the retained table's embedded script does with each address (line numbers of that script).
SWITCH_SCRIPT = {
	**{address: _TROUGH_SCRIPT for address in (12, 13, 14, 15)},
	16: "the impulse plunger plungerIM takes .switch 16 on the trigger swPLunger (lines 256-263)",
	**{address: f"HitTarget sw{address}'s Dropped handler reports it to the cvpmDropTarget dtRight, which holds {address} at 1 while the target is down (lines 203-205, {line})" for address, line in ((17, 319), (18, 320), (19, 321), (20, 322))},
	21: "the kickers sw21 and sw21a-sw21d behind the targets pulse 21 and hand the ball to the bottom VUK's stack 2.5 s later (lines 271-275)",
	**{address: f"trigger sw{address} holds {address} while the ball is on it (lines {lines})" for address, lines in ((22, "349-350"), (23, "351-352"), (24, "353-354"), (34, "333-334"), (43, "335-336"), (44, "337-338"), (47, "339-340"), (57, "341-342"), (58, "343-344"), (60, "345-346"))},
	**{address: f"HitTarget sw{address} pulses it (line {address + 329})" for address in range(28, 33)},
	35: "the cvpmMech mXWing holds 35 at 1 at its first step only (AddSw 35, 0, 0, line 226), and the timer fixwing sets it again near home (lines 475-479)",
	36: "the cvpmMech mXWing holds 36 at 1 from step 0 to step 80 of its 260 (AddSw 36, 0, 80, line 227), the part of the swing nearest home",
	37: "kicker sw37 adds the ball to the stack bsSaucer1, which holds 37 at 1 until the cannon fires (lines 192-195, 277)",
	**{address: f"the handler sw{address}_Hit pulses {address} (line {address + 324}), but the table has no object of that name: its three targets are called Target1-Target3 and nothing handles them, so the bank does not score there" for address in (38, 39, 40)},
	45: "kicker sw45 sets 45 to 1 until VukTopPop lifts the ball out (lines 286-304)",
	46: "the ball stack bsSaucer holds 46 at 1 while it has a ball (lines 197-201, 279); balls reach it from kicker sw46 and from the drop target hole",
	**{address: f"Bumper{address - 48}'s Hit handler pulses {address} (line {address + 276})" for address in (49, 50, 51, 52)},
	53: "the plunger key writes 53 (lines 243 and 249)",
	59: "the left slingshot wall pulses 59 (line 755)",
	61: "the table has a trigger sw61 but no handler for it, so its right return lane never closes 61",
	62: "the right slingshot wall pulses 62 (line 737)",
}
# What each closure drew in both gameplay runs (step labels in the evidence).
GAMEPLAY_RESPONSE = {
	12: "emptying it (one ball gone from the trough) drew one auto-launch pulse (2)",
	16: "a ball on it made the Launch button fire the auto launch (2)",
	17: "holding it at 1 drew the bank reset (3) three times, the Tie Fighter shake (26) four times and F3 (27)",
	18: "holding it at 1 drew the bank reset (3) three times, the Tie Fighter shake (26) four times and F3 (27)",
	19: "holding it at 1 drew the bank reset (3) three times, the Tie Fighter shake (26) four times and F3 (27)",
	20: "holding it at 1 drew the bank reset (3) three times, the Tie Fighter shake (26) four times and F3 (27)",
	21: "one closure fired no coil or flasher",
	22: "one closure flashed F8 (32); later in the game, after the cannon shot, the same closure fired the ramp magnet (7), the magnet slide (25) and the diverter (17), and the X-Wing motor (18) started about 4 s after the closure although 37 was not closed again",
	23: "one closure flashed F3 (27)",
	24: "one closure flashed F8 (32)",
	28: "one closure flashed F6 (30)", 29: "one closure flashed F6 (30)",
	34: "one closure flashed F8 (32)",
	35: "closing it at the end of the swing stopped the X-Wing motor (18)",
	36: "while it was 1 the Launch button did nothing, and once it was 0 the Launch button fired the cannon (5)",
	37: "closing it with the diverter magnet (17) on was followed by 17 going off and the X-Wing motor (18) starting; after the later ramp shot both happened without it",
	38: "one closure flashed F6 (30)", 39: "one closure flashed F6 (30)", 40: "one closure flashed F6 (30)",
	43: "one closure flashed F3 (27) and F8 (32)",
	45: "a ball held on it drew about 7 s of F4, F5 and F6 flashes (28-30) and then the top VUK (4)",
	46: "a ball held on it drew the bottom VUK (6) twice and flashed F6 (30)",
	47: "one closure flashed F3 (27) and F8 (32)",
	49: "one closure fired the top turbo bumper (9)", 50: "one closure fired the left turbo bumper (10)",
	51: "one closure fired the right turbo bumper (11)", 52: "one closure fired the bottom turbo bumper (14)",
	53: "a press fired the auto launch (2) with a ball in the shooter lane and the cannon (5) with the cannon loaded and 36 open",
	54: "a press after four coins fired the trough up-kicker (1), repeated until a ball left the trough",
	57: "one closure flashed F8 (32)", 58: "one closure flashed F6 (30)", 61: "one closure flashed F6 (30)",
	59: "one closure fired the left slingshot (12)", 62: "one closure fired the right slingshot (13)",
}
GAMEPLAY_QUIET = (30, 31, 32, 44, 60)


def switch_id(address: int) -> str:
	if address in SWITCHES:
		return f"switch.{address}-{slug(SWITCHES[address][0])}"
	return f"switch.{address}-not-used"


def provenance(status: str, *source_refs: str) -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(source_refs))}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance("validated", *source_refs)}


def _spatial_seed() -> dict[str, Any]:
	return load_json(SPATIAL_SEED_PATH)


def _callout_seed() -> dict[str, Any]:
	return load_json(CALLOUT_SEED_PATH)


def measured_placements(rows: dict[str, dict[str, Any]], role: str) -> list[dict[str, Any]]:
	return [
		{"id": name, "role": role, "space": "playfield", "x": row["x"], "y": row["y"], "provenance": provenance("validated", *spatial.references(row))}
		for name, row in rows.items()
	]


def located(category: str, address: int, identifier: str, role: str) -> tuple[dict[str, Any] | None, str]:
	"""The device's placements and the sentence saying where they come from.

	A device that the photo register or the camera seed measures takes its placements from there; every other placed device
	takes the table objects the spatial seed records for it, which the drawing check then has to validate.
	"""
	measured = spatial.of_device(ROOT, identifier)
	if measured:
		return {"status": "validated", "placements": measured_placements(measured, role)}, spatial.sentence(identifier, measured)
	entries = _spatial_seed()[category].get(str(address))
	placements = []
	parts = []
	if not entries:
		return None, ""
	for index, entry in enumerate(entries, start=1):
		suffix = f".{index}" if len(entries) > 1 else ""
		refs = [VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE] + ([MANUAL_SOURCE] if entry.get("projection") else [])
		placements.append({"id": f"{identifier}.{role}{suffix}", "role": role, "space": "playfield", "x": entry["x"], "y": entry["y"], "provenance": provenance("observed", *refs)})
		text = f"{entry['type']} {entry['object']}"
		if entry.get("projection"):
			text += f" (projection: {entry['projection']})"
		elif entry.get("note") and (index == len(entries)):
			text += f" ({entry['note']})"
		parts.append(text)
	return {"status": "observed", "placements": placements}, f" Placement from the retained table's {', '.join(parts)}."


def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], status: str = "validated", **extra: Any) -> dict[str, Any]:
	device: dict[str, Any] = {
		"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address},
		"availability": availability, "provenance": provenance(status, *refs),
	}
	device.update({key: value for key, value in extra.items() if value is not None})
	return device


# --- Inputs --------------------------------------------------------------------------------------------
def _switch_wiring(address: int) -> dict[str, Any]:
	column, row = divmod(address - 1, 8)
	drive_wire, drive_connection = MATRIX_DRIVE[column]
	return_wire, return_connection, receiver = MATRIX_RETURN[row]
	return {
		"board": f"{CPU_BOARD} switch matrix", "drive_wire": drive_wire, "drive_connection": drive_connection,
		"return_wire": return_wire, "return_connection": return_connection, "return_component": f"column drive Q{column + 1}; row receiver {receiver}",
	}


SWITCH_NOTES = {
	(12, 13, 14): (
		" One of the three Submini-Switch Roller Actuators (180-5119-00) of the 4-Ball Trough (OPTO) Assembly 500-6119-14 (printed page 71)."
	),
	(15,): (
		" The trough's ball position at the up-kicker, on the Trough Up-Kicker OPTO boards. The boards' theory of operation (printed page 90) "
		"states the construction: a clear beam leaves the receiver an open switch and a blocked beam closes it, so the contact rests open "
		"and a ball at the up-kicker reads 1."
	),
	(16,): " The Ball Launch Assembly page (printed page 70) lists it as the Shooter Lane Micro-Switch Assembly 500-5498-01.",
	(17, 18, 19, 20): (
		" One of the four Drop Target Micro Switches 180-5158-00 of the 4-Bank Drop Target Assembly with Trip Coil 500-6097-04-56 (printed "
		"pages 76-77). It reads 1 while its target is down."
	),
	(21,): (
		" The reed switch of the Under-Trough (Large) Assembly 500-6180-00-56 (printed page 84), under the playfield behind the drop targets. "
		"A ball that enters behind the bank rolls through this trough to the bottom VUK."
	),
	(22, 23, 24): " One of the three reed switches on the Plastic Ramp (Big) Assembly 500-6177-00-56 (printed page 82).",
	(35, 36): (
		" One of the two roller micro switches of the X-Wing Drive (Motor) Assembly 500-6175-00-56 (printed page 81), closed by the drive's cam. "
		"The Cannon/Diverter Test page (printed page 30) gives the contacts' positions: HOME is active at the far left loading and rest "
		"position; ENABLE is active in the safety position, where the cannon must not fire, and opens when the cannon has left it. Both are "
		"1 with the X-Wing at rest, so a host starts with both at 1. A normally open contact held closed by the cam at rest is still "
		"normally open by construction."
	),
	(37,): " The reed switch under the cannon frame of the X-Wing Assembly 515-6651-00-56 (printed page 80), 1 while a ball sits in the cannon.",
	(38, 39, 40): " One of three 1\" spherical amber stand-ups on the left side.",
	(45,): " The Micro Switch (Loop Type) of the Standard VUK Assembly 500-5839-01 (printed page 75).",
	(46,): " The reed switch of the Super VUK Assembly 500-6179-00-56 (printed page 75); the switch and coil tables call this kicker the Bottom VUK.",
	(49, 50, 51, 52): (
		" The Turbo Bumper's stack switch (printed page 74). The location drawing marks it on its bracket beside the bumper coil, 0.08 to 0.13 of "
		"the playfield from the bumper; the placement is a projection onto the bumper, the part the ball hits."
	),
	(59, 62): " The Slingshot Assembly 500-5849-01 carries two of these switches (printed page 70), and both close this one address. The general switch page (printed page 60) counts four Slingshot Micro Switches 180-5054-00 and points at both on each side.",
	(3, 7): " The coin door harness position is wired, but no coin switch is fitted by default.",
	(2,): " The position serves a fourth coin slot on export coin doors.",
	(55,): " sega.vbs's swSlamTilt = 55 is what the VPinMAME slam tilt key writes.",
	(56,): " sega.vbs's swTilt = 56, and the retained script sets vpmNudge.TiltSwitch = 56 (line 181).",
	(54,): " sega.vbs's swStartButton = 54 is what the VPinMAME start key writes.",
	(4,): " sega.vbs maps swCoin3 to it.", (5,): " sega.vbs maps swCoin1 to it. In the gameplay runs each of four coins on 5 pulsed the coin meter output 24 four times and flashed F8 (32).",
	(6,): " sega.vbs maps swCoin2 to it.",
}


def _matrix_switch(address: int) -> dict[str, Any]:
	column, row = divmod(address - 1, 8)
	identifier = switch_id(address)
	aliases = [{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.address", "value": str(address)}]
	notes = f"Printed switch-matrix drive column {column + 1}, return row {row + 1}."
	if address in UNUSED_SWITCHES:
		notes += (
			" The Switch Matrix Grid and the printed page-21 table print this cell NOT USED, the location drawing marks no switch with this "
			"number, the ROM's own Switch Test names it NOT USED, and the retained script never writes it."
		)
		return _device(
			identifier, f"Not Used Matrix Position {address}", "switch", SWITCH_GROUP, address, "unused",
			(MANUAL_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE, RUNTIME_SOURCE),
			aliases=aliases, normally_closed=False, pulse=False, physical={"notes": notes}, wiring=_switch_wiring(address),
			spatial=not_applicable("unused", MANUAL_SOURCE),
		)
	label, printed, part, switch_type, availability, roles, pulse = SWITCHES[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type}
	if re.fullmatch(r"\d{3}-\d{4}-\d{2}", part):
		physical["assembly_part_number" if part.startswith("500-") else "part_number"] = part
	notes += f' The grid prints "{printed}" and the page-21 table gives part "{part}". The ROM\'s Switch Test prints the same name and wires for this address.'
	if address == 49:
		notes += " The page-21 table misprints this row's row cell as 4; the grid and the ROM put 49 in row 1."
	if address in (59, 62):
		physical["quantity"] = 2
	if address in CABINET_SWITCHES:
		notes += " It is in the cabinet or on the coin door, not on the playfield."
	elif address in ABOVE_PLAYFIELD:
		notes += " The location drawing prints its number in a white box: mounted above the playfield."
	else:
		notes += " The location drawing prints its number in a black box: mounted below the playfield."
	for addresses, text in SWITCH_NOTES.items():
		if address in addresses:
			notes += text
	if address in (4, 5, 6, 54, 55, 56):
		refs += (VPM_LIBRARY_SOURCE,)
	if address == 5:
		refs += (RUNTIME_401_SOURCE,)
	if address == 56:
		refs += (VPX_SCRIPT_SOURCE,)
	if address in SWITCH_SCRIPT:
		notes += f" Retained table script: {SWITCH_SCRIPT[address]}."
		refs += (VPX_SCRIPT_SOURCE,)
	if address in GAMEPLAY_RESPONSE:
		notes += f" In both gameplay runs, {GAMEPLAY_RESPONSE[address]}."
		refs += BOTH_RUNS
	elif address in GAMEPLAY_QUIET:
		notes += " Both gameplay runs closed it once and the ROM fired no coil or flasher, which says nothing against its fitment."
		refs += BOTH_RUNS
	extra: dict[str, Any] = {"aliases": aliases, "normally_closed": False, "pulse": pulse, "wiring": _switch_wiring(address)}
	if roles:
		extra["roles"] = list(roles)
	if address in (12, 13, 14, 15, 35, 36):
		extra["initial_active"] = True
	if address in CABINET_SWITCHES:
		physical["location"] = "cabinet" if address in (53, 54, 56) else "coin door"
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	else:
		place, text = located("switch", address, identifier, "sensor")
		if place is None:
			raise RuntimeError(f"{identifier} has no placement")
		extra["spatial"] = place
		notes += text
		refs += tuple(ref for placement in place["placements"] for ref in placement["provenance"]["source_refs"])
	physical["notes"] = notes
	return _device(identifier, label, "switch", SWITCH_GROUP, address, availability, refs, physical=physical, **extra)


# address -> (label, printed, wire, connector, location, part, roles, normally_closed)
DEDICATED = {
	-3: ("Coin Door Memory Protect", "Memory Protect Switch", "BLK-RED", "CN6-P12", "coin door", "180-5000-00", ("cabinet.memory-protect",), False),
	-2: ("Volume / Service Left (Red)", "#6 VOLUME (RED BUTTON)", "GRY-BLU", "CN6-P8", "coin door", None, ("service.left",), False),
	-1: ("Service Credit / Service Right (Green)", "#7 SERV. CRED. (GREEN BUTTON)", "GRY-VIO", "CN6-P9", "coin door", None, ("service.right",), False),
	0: ("Begin Test / Service Enter (Black)", "#8 BEGIN TEST (BLACK BUTTON)", "GRY-BLK", "CN6-P10", "coin door", None, ("service.enter",), False),
	81: ("Right Flipper End-of-Stroke", "#4 RIGHT FLIPPER E.O.S.", "GRY-YEL", "CN6-P6", "playfield", "180-5149-00", ("flipper.lower.right.eos",), True),
	82: ("Right Flipper Button", "#3 RIGHT FLIPPER BUTTON", "GRY-ORG", "CN6-P4", "cabinet", "180-5160-00", ("flipper.lower.right.button",), False),
	83: ("Left Flipper End-of-Stroke", "#2 LEFT FLIPPER E.O.S.", "GRY-RED", "CN6-P3", "playfield", "180-5149-00", ("flipper.lower.left.eos",), True),
	84: ("Left Flipper Button", "#1 LEFT FLIPPER BUTTON", "GRY-BRN", "CN6-P2", "cabinet", "180-5160-00", ("flipper.lower.left.button",), False),
}
DEDICATED_INPUT = {-2: "DS-6", -1: "DS-7", 0: "DS-8", 81: "DS-4", 82: "DS-3", 83: "DS-2", 84: "DS-1"}


def _dedicated(address: int) -> dict[str, Any]:
	label, printed, wire, connector, location, part, roles, normally_closed = DEDICATED[address]
	name = f"n{-address}" if address < 0 else str(address)
	identifier = f"switch.{name}-{slug(label)}"
	aliases = [{"namespace": "pinmame.switch", "value": str(address)}]
	if address in DEDICATED_INPUT:
		aliases.append({"namespace": "manual.address", "value": DEDICATED_INPUT[address]})
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
	physical: dict[str, Any] = {"switch_type": "leaf" if address in (81, 82, 83, 84) else "button" if address != -3 else "microswitch", "location": location}
	if part:
		physical["part_number"] = part
	if address == -3:
		notes = (
			"The cabinet/coin door wiring diagram (printed page 96) draws the Memory Protect Switch on CPU board CN6 pin 12 (BLK-RED). se.c's "
			"ram_w refuses writes to the protected RAM while public -3 is 1, and sega.vbs names the address swMemoryProtect; a closed coin door "
			"is public -3 at 1 and an open door 0."
		)
		refs += (VPM_LIBRARY_SOURCE,)
		extra: dict[str, Any] = {"initial_active": True, "wiring": {"board": f"{CPU_BOARD} memory-protect input", "drive_wire": wire, "drive_connection": connector}}
	else:
		notes = (
			f"Printed dedicated switch {DEDICATED_INPUT[address]} ({printed}), wired {wire} to {connector} on IC U206's inputs and returned "
			"to ground (BLK, CN6-P1/-P11). se.c's dedswitch_r swaps PinMAME's flipper column into U206's order and returns the complement, "
			"so public 1 is a closed contact."
		)
		extra = {"wiring": {"board": f"{CPU_BOARD} dedicated-switch input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "CN6-P1/-P11", "return_component": "U206"}}
	if address in (-2, -1, 0):
		notes += " It is one of the three PORTALS service buttons on the coin door (set 180-5012-03); the harness runs walked the service menus with them."
		refs += (RUNTIME_SOURCE,)
	if address in (81, 83):
		notes += (
			" The 2-Flipper Circuit Wiring Diagram (printed page 89) prints the E.O.S. as an N.C. switch that opens about 1/16\" when the flipper is "
			"energized: the Power (End of Stroke) Switch 180-5149-00 of the flipper assembly. normally_closed is that construction. PinMAME does "
			"not take this input from the host: the driver declares FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L), and core.h's FLIP_SOL includes FLIP_EOS, "
			f"so core_updateSw rewrites this address on every update from the {'right' if address == 81 else 'left'} flipper output: 1 once "
			f"core_getSol({46 if address == 81 else 48}) has been on for CORE_FLIPSTROKETIME and 0 otherwise. A host write is overwritten, so a "
			"recreation does not drive it, and the published level is PinMAME's stroke model, the reverse of the real contact. sega.vbs names "
			"this address swURFlip/swULFlip, an upper-flipper label it writes only when an upper flipper solenoid is registered."
		)
		refs += (VPM_LIBRARY_SOURCE,)
		place, text = located("switch", address, identifier, "sensor")
		if place is None:
			raise RuntimeError(f"{identifier} has no placement")
		extra["spatial"] = place
		notes += text
		refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
	elif address in (82, 84):
		right = address == 82
		notes += (
			f" The ROM reads it and drives the {'right' if right else 'left'} flipper itself: se_solenoid_w moves {'Q16' if right else 'Q15'} to "
			f"the power address {45 if right else 47}, and core_getSol reports the canonical {46 if right else 48} whenever that bit is set. The "
			f"driver declares FLIP_SOL(FLIP_L), so PinMAME fakes no flipper output from this button. sega.vbs writes it from the "
			f"{'right' if right else 'left'} flipper key ({'swLRFlip = 82' if right else 'swLLFlip = 84'}). In both gameplay runs holding it held "
			f"{'45 and 46' if right else '47 and 48'} on, and the ROM's Dedicated Switch Test names this input for it."
		)
		refs += (VPM_LIBRARY_SOURCE,) + BOTH_RUNS
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	else:
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	physical["notes"] = notes
	return _device(identifier, label, "switch", SWITCH_GROUP, address, "used", refs, aliases=aliases, normally_closed=normally_closed,
		pulse=False, roles=list(roles), physical=physical, **extra)


def input_devices() -> list[dict[str, Any]]:
	items = [_dedicated(address) for address in (-3, -2, -1, 0)]
	items.extend(_matrix_switch(address) for address in range(1, 65))
	items.extend(_dedicated(address) for address in (81, 82, 83, 84))
	for address in (85, 86, 87):
		items.append(_device(
			f"switch.{address}-flipper-column-hole", f"Unused Flipper-Column Input {address}", "switch", SWITCH_GROUP, address, "unused",
			(CORE_SOURCE, CONTROLLER_SOURCE), aliases=[{"namespace": "pinmame.switch", "value": str(address)}], normally_closed=False, pulse=False,
			physical={"notes": "dedswitch_r reads only the flipper column's four low bits and its top bit (public 81-84 and 88); this bit reaches no input of U206."},
			spatial=not_applicable("unused", CORE_SOURCE),
		))
	items.append(_device(
		"switch.88-dedicated-ds-5-not-used", "Unused Dedicated Input DS-5", "switch", SWITCH_GROUP, 88, "unused",
		(MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
		aliases=[{"namespace": "pinmame.switch", "value": "88"}, {"namespace": "manual.address", "value": "DS-5"}], normally_closed=False, pulse=False,
		physical={"notes": (
			"se.c's dedswitch_r carries the flipper column's top bit to U206 input 5, so public 88 is the printed dedicated switch #5, which the "
			"Switch Matrix Grid prints NOT USED (GRY-GRN, CN6-P7). The machine has no upper flipper. The ROM's Dedicated Switch Test shows the "
			"input when 88 is closed and names it '#5 NOT USED'."
		)},
		wiring={"board": f"{CPU_BOARD} dedicated-switch input", "drive_wire": "GRY-GRN", "drive_connection": "CN6-P7", "return_wire": "BLK", "return_connection": "CN6-P1/-P11", "return_component": "U206"},
		spatial=not_applicable("unused", MANUAL_SOURCE),
	))
	for number in range(1, 9):
		used = number <= 5
		items.append(_device(
			f"switch.dip-{number}", (f"SW300 Country Selector Bit {number}" if number < 5 else "SW300 Position 5 (Printed Off for Every Country)") if used else f"Unused DIP Bit {number}", "dip_switch", DIP_GROUP, number,
			"used" if used else "unused", (CORE_SOURCE, CONTROLLER_SOURCE, MANUAL_SOURCE) + ((VPM_LIBRARY_SOURCE,) if used else ()),
			aliases=[{"namespace": "pinmame.dip", "value": str(number)}],
			physical={"switch_type": "dip", "location": CPU_BOARD, "notes": (
				"se.c's dip_r returns the complement of PinMAME DIP bank 0, and se.h's SE_COMPORTS declares 'Dip SW300' as a five-bit country "
				"selector (mask 0x001f). The manual's DR. 3 sheet sets the country with switches 1-4 of SW300 (U.S.A. all off) and keeps switch 5 "
				"off for every country, and sega.vbs's country form covers four bits." + ("" if number < 5 else " Leave this one off; what this game's "
				"ROM would do with it on was not tested.") if used else
				"se.h's SE_COMPORTS declares the country selector in bits 1-5 only (mask 0x001f), and the manual's DR. 3 country table uses none of "
				"this bit; it is padding in the eight-address public DIP bank."
			)},
			spatial=not_applicable("dip_switch", CORE_SOURCE),
		))
	return items


# --- Solenoid data -------------------------------------------------------------------------------------
YV = ("YEL-VIO", "J10-P4/5", 50)
BR = ("BRN", "J7-P1", 20)
OR = ("ORG", "J6-P10", 20)
C26 = "26-1200 / 090-5044-00T"
C32 = "32-1800 / 090-5031-00"
B89 = "#89 Bulb / 165-5000-89"
# Q number -> (label, printed name, kind, availability, coil/bulb cell, power wire, power connection, voltage, control wire, control connection)
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", "used", "24-940 / 090-5036-00B", *YV, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "used", "23-700 / 090-5022-00T", *YV, "BRN-RED", "J8-P3"),
	3: ("4-Bank Drop Target Reset", "4-BANK DROP TARGET RESET", "coil", "used", "24-940 / 090-5036-00B", *YV, "BRN-ORG", "J8-P4"),
	4: ("Top VUK", "TOP VUK", "coil", "used", "24-940 / 090-5036-00B", *YV, "BRN-YEL", "J8-P5"),
	5: ("X-Wing Cannon", "X-WING CANNON", "coil", "used", "23-800 / 090-5053-00", *YV, "BRN-GRN", "J8-P6"),
	6: ("Bottom VUK", "BOTTOM VUK", "coil", "used", "23-800 / 090-5001-00T", *YV, "BRN-BLU", "J8-P7"),
	7: ("Ramp Magnet", "RAMP MAGNET", "magnet", "used", "22-650 / 090-5042-01", "VIO-YEL", "J10-P3", 50, "BRN-VIO", "J8-P8"),
	8: ("European Token Dispenser", "EUROPEAN TOKEN DISPENSER", "coil", "optional", "N/A", *YV, "BRN-GRY", "J8-P9"),
	9: ("Top Turbo Bumper", "TOP TURBO BUMPER", "coil", "used", C26, *YV, "BLU-BRN", "J9-P1"),
	10: ("Left Turbo Bumper", "LEFT TURBO BUMPER", "coil", "used", C26, *YV, "BLU-RED", "J9-P2"),
	11: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", "coil", "used", C26, *YV, "BLU-ORG", "J9-P4"),
	12: ("Left Slingshot", "LEFT SLINGSHOT", "coil", "used", C26, *YV, "BLU-YEL", "J9-P5"),
	13: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", "used", C26, *YV, "BLU-GRN", "J9-P6"),
	14: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", "coil", "used", C26, *YV, "BLU-BLK", "J9-P7"),
	15: ("Left Flipper", "LEFT FLIPPER (50v RED/YEL)", "coil", "used", "22-1080 / 090-5032-00T", "RED-YEL / GRY-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8"),
	16: ("Right Flipper", "RIGHT FLIPPER (50v RED/YEL)", "coil", "used", "22-1080 / 090-5032-00T", "RED-YEL / BLU-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9"),
	17: ("X-Wing Diverter Magnet", "X-WING DIVERTER", "magnet", "used", "31-1500 / 090-5054-00", *BR, "VIO-BRN", "J7-P2"),
	18: ("X-Wing Motor Relay", "X-WING MOTOR RELAY", "relay", "used", "24v DC 10A DPDT / 520-5010-00", *BR, "VIO-RED", "J7-P3"),
	20: ("4-Bank Target 1 (Top) Down", "4-BANK #1 (TOP) DOWN", "coil", "used", C32, *BR, "VIO-YEL", "J7-P6"),
	21: ("4-Bank Target 2 Down", "4-BANK #2 DOWN", "coil", "used", C32, *BR, "VIO-GRN", "J7-P7"),
	22: ("4-Bank Target 3 Down", "4-BANK #3 DOWN", "coil", "used", C32, *BR, "VIO-BLU", "J7-P8"),
	23: ("4-Bank Target 4 (Bottom) Down", "4-BANK #4 (BOT) DOWN", "coil", "used", C32, *BR, "VIO-BLK", "J7-P9"),
	24: ("Optional Coin Meter", "OPTIONAL COIN METER", "coil", "optional", "5v Meter / (If Required)", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	25: ("Magnet Slide", "COIL MAGNET SLIDE", "coil", "used", "23-800 / 090-5001-00B", *BR, "BLK-BRN", "J6-P1"),
	26: ("Tie Fighter Shake", "COIL TIE FTR. SHAKE", "coil", "used", "31-1500 / 090-5054-00", *BR, "BLK-RED", "J6-P2"),
	27: ("F3 Tie Fighter Flashers (X2)", "#F3 FLASH TIE FTR.x2", "flasher", "used", B89, *OR, "BLK-ORG", "J6-P3"),
	28: ("F4 Right Ramp Flasher", "#F4 FLASH RT RAMPx1", "flasher", "used", B89, *OR, "BLK-YEL", "J6-P4"),
	29: ("F5 Top VUK Flasher", "#F5 FLASH TOP VUKx1", "flasher", "used", B89, *OR, "BLK-GRN", "J6-P5"),
	30: ("F6 Darth Vader Flashers (X4)", "#F6 FLASH DARTHx4", "flasher", "used", B89, *OR, "BLK-BLU", "J6-P6"),
	31: ("F7 Super Jackpot Flasher", "#F7 FLASH SUPER JPx1", "flasher", "used", B89, *OR, "BLK-VIO", "J6-P7"),
	32: ("F8 Pop Bumper Flashers (X4)", "#F8 FLASH POPSx4", "flasher", "used", B89, *OR, "BLK-GRY", "J6-P8"),
}
UNUSED_Q = {19: ("VIO-ORG", "J7-P4")}
PUBLIC_BINDING = {15: 48, 16: 46}
FLASHER_QUANTITY = {27: 2, 28: 1, 29: 1, 30: 4, 31: 1, 32: 4}
FLASHER_LOCATIONS = {
	27: "two at the Tie Fighter, upper right", 28: "one at the left centre of the playfield", 29: "one below the top VUK",
	30: "four across the Darth Vader artwork above the flippers", 31: "one at the centre, on the Super Jackpot insert", 32: "four among the turbo bumpers",
}
# What the retained table does with each callback (embedded script line numbers).
SOLENOID_SCRIPT = {
	1: "SolCallback(1) = \"bsTrough.SolOut\" (line 27)",
	2: "SolCallback(2) = \"AutoPlunger\" fires the impulse plunger (line 28)",
	3: "SolCallBack(3) = \"dtRight.SolDropUp\" raises all four targets (line 29)",
	4: "SolCallBack(4) = \"VukTopPop\" lifts the ball from kicker sw45 onto the wire ramp (lines 30, 291-314)",
	5: "SolCallBack(5) = \"SolFireXWing\" kicks the ball from sw37 along the X-Wing's current angle (lines 31, 79-86)",
	6: "SolCallBack(6) = \"bsSaucer.SolOut\" (line 32)",
	7: "SolCallBack(7) = \"SolRampMagnet\" enables the triggers Magnet and Magnet1-Magnet4 while energized, and each moves a ball that touches it to the head of the left ramp (lines 33, 89-103, 373-412)",
	17: "SolCallBack(17) = \"SolDiv\" rotates the flipper object Diverter between the left ramp's two branches (lines 34, 106-114)",
	18: "the cvpmMech mXWing takes .Sol1 = 18 with vpmMechOneSol + vpmMechReverse + vpmMechNonLinear, 260 steps, and turns the X-Wing back and forth (lines 218-230, 467-472)",
	20: "SolCallBack(20) = \"dtRight.SolHit 1,\" drops target sw17 (line 36)",
	21: "SolCallBack(21) = \"dtRight.SolHit 2,\" drops target sw18 (line 37)",
	22: "SolCallBack(22) = \"dtRight.SolHit 3,\" drops target sw19 (line 38)",
	23: "SolCallBack(23) = \"dtRight.SolHit 4,\" drops target sw20 (line 39)",
	25: "SolCallBack(25) = \"SolMagnetSlide\" plays the gun recoil animation (lines 40, 117-123)",
	26: "SolCallBack(26) = \"SolTieFighter\" shakes the Tie Fighter model (lines 41, 126-134)",
	27: "SolCallBack(27) = \"SetLamp 103,\" lights F103a and F103b (line 42)",
	28: "SolCallBack(28) = \"SetLamp 104,\" lights F104 (line 43)",
	29: "SolCallBack(29) = \"SetLamp 105,\" lights F105 (line 44)",
	30: "SolCallBack(30) = \"SetLamp 107,\" lights F107, the Super Jackpot light (line 46)",
	31: "SolCallBack(31) = \"SetLamp 106,\" lights F106a-F106d, the four Darth Vader lights (line 45)",
	32: "SolCallBack(32) = \"SetLamp 108,\" lights F108a-F108d (line 47)",
}
# What the gameplay runs showed for each output, the same on both sets.
SOLENOID_RUNTIME = {
	1: "the ROM fired it on Start and repeated it until a ball left the trough",
	2: "the Launch button fired it with a ball in the shooter lane, and it pulsed once as the served ball left the trough",
	3: "each target held down drew three reset pulses",
	4: "it fired about 7 s after a ball came to rest on the top VUK (45)",
	5: "the Launch button fired it only once the enable switch 36 had opened",
	6: "a ball held on the bottom VUK (46) drew two pulses",
	7: "it came on just after the top VUK kicked, and again on a big ramp entry (22) late in the game, and stayed on for about 0.9 s the first time and 0.6 s the second",
	9: "it answered the top turbo bumper switch (49)", 10: "it answered the left turbo bumper switch (50)",
	11: "it answered the right turbo bumper switch (51)", 14: "it answered the bottom turbo bumper switch (52)",
	12: "it answered the left slingshot switch (59)", 13: "it answered the right slingshot switch (62)",
	17: "it came on just after the ramp magnet let go; the first time it went off once the cannon reported a ball (37), the second time about 3.2 s later with 37 open",
	18: "it started just after the diverter magnet (17) went off, once with the cannon loaded (37) and once without, stopped when the X-Wing was home again (35), and pulsed briefly at power-up",
	24: "each coin on the center slot (5) pulsed it four times",
	25: "it fired about 0.75 s after the ramp magnet came on the first time and 0.4 to 0.5 s after it the second",
	26: "each drop target drew four pulses",
	27: "it flashed from the drop targets, the big ramp exit (23) and the orbit switches 43 and 47",
	28: "it flashed while a ball waited in the top VUK", 29: "it flashed while a ball waited in the top VUK",
	30: "it flashed from the F and O stand-ups, the 3-bank, the slingshots, the return lanes and both VUKs",
	32: "it flashed with each coin, from the bumpers, the big ramp entrances, the special lane and the orbits",
}
SOLENOID_NOT_SEEN = {
	8: "No gameplay run fired it.", 20: "No gameplay run fired it.", 21: "No gameplay run fired it.", 22: "No gameplay run fired it.",
	23: "No gameplay run fired it.", 31: "No gameplay run flashed it.",
}
Q_NOTES = {
	1: "It is the up-kicker coil of the 4-Ball Trough (OPTO) Assembly 500-6119-14 (printed page 71).",
	2: "It is the coil of the Ball Launch Assembly 500-5477-05 (printed page 70), the machine's only launcher: there is no manual plunger, and the ball is launched with the Launch button.",
	3: "It is the reset coil of the 4-Bank Drop Target Assembly 500-6097-04-56 (printed page 76).",
	4: (
		"It is the coil of the Standard VUK Assembly 500-5839-01 (printed page 75), which lifts the ball onto the VUK Wire Ramp 515-6656-03 to the "
		"left ramp. The chart prints the control colour BRY-YEL; the ROM's coil test and the power driver wiring diagram (printed page 88) both "
		"print BRN-YEL."
	),
	5: "It is the lugless coil in the cannon of the X-Wing Assembly 515-6651-00-56 (printed page 80).",
	6: (
		"It is the coil of the Super VUK Assembly 500-6179-00-56 (printed page 75); that page says the ball 'is shot from the Super VUK and "
		"brought into the Big Plastic Ramp'."
	),
	7: (
		"It is the magnet of the Magna-Diverter Assembly 500-6176-00-56 (printed page 78). The coil chart prints this row's power as YEL-VIO "
		"J10-P4/5 with the rest of its group, but the ROM's coil test prints VIO-YEL, and the power driver wiring diagram (printed page 88) and the "
		"DR. 1 fuse table feed the magnet from VIO/YEL J10-P3 (board fuse F20, 3A) through its own 3A slow-blow fuse under the playfield; the "
		"record follows those three."
	),
	8: "The coil cell reads N/A: the token dispenser is optional equipment for Europe, not on a standard machine.",
	17: (
		"The Magnet Assembly 500-6190-00-56 on the Plastic Ramp (Left) Assembly (printed page 83), which the wiring diagram calls '(Mini-Magnet)'. "
		"Energized, it pulls the ball into the ramp's X-Wing branch; otherwise the ball rolls on to the left return lane."
	),
	18: (
		"The coil of the 24v DC DPDT relay on Relay Board 520-5010-00, which switches 24 V AC (BLK/ORG J11-P2 and YEL/BLK J10-P10) to the X-Wing "
		"motor, a 24v AC 60Hz 3W 6 RPM motor 041-5058-00. The motor turns one way and a crank swings the X-Wing back and forth."
	),
	20: "One of four trip coils that drop a single target of the 4-bank.", 21: "One of four trip coils that drop a single target of the 4-bank.",
	22: "One of four trip coils that drop a single target of the 4-bank.",
	23: "One of four trip coils that drop a single target of the 4-bank. The printed page-23 table misprints this row as #1 (BOT).",
	24: "The coin meter is optional cabinet equipment.",
	25: "It pulls the Magna-Diverter's carriage and its magnet along two pins against a return spring (printed page 78). The wiring diagram (printed page 88) misnumbers it 'COIL 24'.",
	26: "It rocks the Tie Fighter with its Darth Vader figure, Tie Fighter Complete Assembly 500-6182-00-56 (printed page 79). The wiring diagram (printed page 88) misnumbers it 'COIL 25'.",
	30: "The retained table crosses this callback with 31: it lights the Super Jackpot light from 30 and the four Darth Vader lights from 31. The ROM's coil test names public 30 '#F6 FLASH DARTH' and 31 '#F7 FLASH SUPER JP', as the chart does, so the crossing is a defect of the table.",
	31: "The retained table crosses this callback with 30: it lights the four Darth Vader lights from 31 and the Super Jackpot light from 30. The ROM's coil test names public 31 '#F7 FLASH SUPER JP' and 30 '#F6 FLASH DARTH', as the chart does, so the crossing is a defect of the table.",
}


def q_output_id(number: int) -> str:
	if number in UNUSED_Q:
		return f"device.q{number}-not-used"
	return f"device.q{number}-{slug(Q_OUTPUTS[number][0])}"


def _q_output(number: int) -> dict[str, Any]:
	label, printed, kind, availability, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	address = PUBLIC_BINDING.get(number, number)
	identifier = q_output_id(number)
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {}
	coil_part = part.split(" / ")[-1]
	if re.fullmatch(r"\d{3}-\d{4}-\d{2}[A-Z]?", coil_part):
		physical["part_number"] = coil_part
	notes = f'Coils Detailed Chart Table (DR. 6) row "{printed}": drive transistor Q{number}, cell "{part}". The ROM\'s Single Coil Test prints this name and these wires at step {number}, and that step moved public {address if number not in PUBLIC_BINDING else f"{address - 1} and {address}"} alone.'
	if number in FLASHER_QUANTITY:
		physical["location"] = FLASHER_LOCATIONS[number]
		physical["quantity"] = FLASHER_QUANTITY[number]
	if number in Q_NOTES:
		notes += " " + Q_NOTES[number]
	if number in (15, 16):
		side = "left" if number == 15 else "right"
		notes += (
			f" se.c's se_solenoid_w masks Q{number} off public {number} and publishes it as the {side} flipper power bit {address - 1}, and core.c "
			f"synthesizes canonical callback {address} from it. Bind this one coil to public {address}; public {address - 1} is its power-phase "
			"state, not a second coil. The 2-Flipper Circuit Wiring Diagram (printed page 89) describes the drive: a 40 ms pulse on a button "
			"closure, then 1 ms every 12 ms while held, through a 3A slow-blow fuse under the playfield. Flipper "
			f"{'(Left) Assembly 500-5944-12 (printed page 72)' if number == 15 else '(Right) Assembly 500-5944-02 (printed page 73)'}."
		)
		refs += BOTH_RUNS
	if number in (8, 24):
		physical["location"] = "cabinet (token dispenser, when fitted)" if number == 8 else "cabinet (coin meter, when fitted)"
	if number in SOLENOID_SCRIPT:
		notes += f" Retained table script: {SOLENOID_SCRIPT[number]}."
		refs += (VPX_SCRIPT_SOURCE,)
	if number in SOLENOID_RUNTIME:
		notes += f" In both gameplay runs {SOLENOID_RUNTIME[number]}."
		refs += BOTH_RUNS
	if number in SOLENOID_NOT_SEEN:
		notes += f" {SOLENOID_NOT_SEEN[number]}"
		refs += BOTH_RUNS
	extra: dict[str, Any] = {
		"aliases": [{"namespace": "pinmame.solenoid", "value": str(address)}, {"namespace": "manual.address", "value": f"Q{number}"}],
		"wiring": {
			"board": IO_BOARD, "driver_transistor": f"Q{number}", "control_wire": control_wire, "control_connection": control_connection,
			"power_wire": power_wire, "power_connection": power_connection, "nominal_voltage_v": voltage, "voltage_type": "dc",
		},
	}
	if number in (8, 24):
		extra["roles"] = ["cabinet.coin-meter"] if number == 24 else ["cabinet.token-dispenser"]
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	else:
		place, text = located("solenoid", address, identifier, "emitter" if kind == "flasher" else "effect")
		if place is None:
			raise RuntimeError(f"{identifier} has no placement")
		extra["spatial"] = place
		notes += text
		refs += tuple(ref for placement in place["placements"] for ref in placement["provenance"]["source_refs"])
	physical["notes"] = notes
	return _device(identifier, label, kind, SOLENOID_GROUP, address, availability, refs, physical=physical, **extra)


def _virtual(address: int, name: str, label: str, availability: str, notes: str, refs: tuple[str, ...] = ()) -> dict[str, Any]:
	return _device(
		f"virtual.{address}-{name}", label, "virtual", SOLENOID_GROUP, address, availability, (CORE_SOURCE, CONTROLLER_SOURCE) + refs,
		aliases=[{"namespace": "pinmame.solenoid", "value": str(address)}], physical={"notes": notes}, spatial=not_applicable("virtual", CORE_SOURCE),
	)


def solenoid_outputs() -> list[dict[str, Any]]:
	items = [_q_output(number) for number in Q_OUTPUTS]
	for number, (control_wire, control_connection) in UNUSED_Q.items():
		items.append(_device(
			q_output_id(number), f"Not Used Driver Q{number}", "coil", SOLENOID_GROUP, number, "unused",
			(MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE) + BOTH_RUNS,
			aliases=[{"namespace": "pinmame.solenoid", "value": str(number)}, {"namespace": "manual.address", "value": f"Q{number}"}],
			physical={"notes": (
				f"The Coils Detailed Chart Table (DR. 6) prints row #{number} NOT USED, the ROM's Single Coil Test names step {number} NOT USED, "
				"the coil location drawing draws no coil with this number, the power driver wiring diagram (printed page 88) connects no load, the "
				"retained script registers no callback for it, and neither gameplay run moved it. The Single Coil Test still pulses the driver when it "
				"steps to it, which is why the public address moves there."
			)},
			wiring={"board": IO_BOARD, "driver_transistor": f"Q{number}", "control_wire": control_wire, "control_connection": control_connection},
			spatial=not_applicable("unused", MANUAL_SOURCE),
		))
	items.append(_virtual(
		15, "fast-flip-game-on", "Whitestar Fast-Flip / Game-On State", "used",
		"se.c sets public 15 while the ROM's fast-flip byte is non-zero, i.e. while the flippers are enabled in a game. MACHINE_INIT(se) knows "
		"that byte only for a driver named swtril43: in the gameplay runs 15 rose with the first served ball on swtril43 and never changed on "
		"swtril41. sega.vbs declares GameOnSolenoid = 15, but the retained table sets UseSolenoids = 1 (line 9) and does not use it. Physical Q15 "
		"is the left flipper at public 48; never wire this state to a transistor.",
		(VPM_LIBRARY_SOURCE, VPX_SCRIPT_SOURCE) + BOTH_RUNS,
	))
	items.append(_virtual(16, "remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "unused", "se_solenoid_w masks physical Q16 off public 16 and publishes it at 45/46; nothing else drives 16."))
	for address in range(33, 45):
		items.append(_virtual(address, "reserved", f"Reserved Address {address}", "unused", "A Whitestar compatibility hole: the driver declares no auxiliary board (INITGAME hw 0), and nothing in se.c drives it for this driver."))
	for address, side, canonical, number in ((45, "right", 46, 16), (47, "left", 48, 15)):
		items.append(_virtual(
			address, f"{side}-flipper-power-phase", f"{side.capitalize()} Flipper Power-Phase State", "used",
			f"se_solenoid_w publishes physical Q{number}'s drive here and core.c synthesizes canonical {canonical} from it; one {side} flipper coil is "
			f"bound at {canonical}. In the gameplay runs, holding the {side} flipper button held {address} and {canonical} on together.", BOTH_RUNS,
		))
	items.append(_virtual(49, "simulated-shooter", "Unused Simulated Ball Shooter", "unused", "PinMAME's reserved simulation output; the machine's auto launch is Q2 at public 2."))
	items.append(_virtual(50, "reserved", "Reserved Address 50", "unused", "The last address below PinMAME's custom-solenoid boundary (custSol is 0 for this driver); nothing drives it."))
	return sorted(items, key=lambda item: item["binding"]["device"])


# --- Lamps ---------------------------------------------------------------------------------------------
# address -> (label, grid name)
LAMPS: dict[int, tuple[str, str]] = {
	3: ("Grid: Super Jackpot", "GRID: SUPER JACKPOT"), 4: ("Grid: Hurry-Up", "GRID: HURRY-UP"), 5: ("Grid: Falcon Jackpot", "GRID: FALCON JACKPOT"),
	6: ("Grid: Complete Heroic", "GRID: COMPLETE HEROIC"), 7: ("Grid: Thaw Han Solo", "GRID: THAW HAN SOLO"), 8: ("Grid: Land Speeder", "GRID: LAND SPEEDER"),
	9: ("Shoot Again", "SHOOT AGAIN"), 10: ("Launch Button", "LAUNCH BUTTON"), 11: ("Left Orbit Arrow (Land Speeder)", "LEFT ORBIT ARROW"),
	12: ("Right Orbit Arrow (Land Speeder)", "RIGHT ORBIT ARROW"), 13: ("Top VUK Arrow", "TOP VUK ARROW"),
	25: ("Cantina Hurry-Up", "CANTINA HURRY-UP"), 26: ("Extra Ball Hurry-Up", "EXTRA BALL HURRY-UP"), 27: ("Special Hurry-Up", "SPECIAL HURRY-UP"),
	28: ("Bounty Hunter", "BOUNTY HUNTER"), 29: ("Probe Droids", "PROBE DROIDS"), 30: ("3-Bank Bottom", "3-BANK (BOTTOM)"), 31: ("3-Bank Middle", "3-BANK (MID)"),
	32: ("3-Bank Top", "3-BANK (TOP)"), 33: ("(F)orce", "(F)ORCE"), 34: ("F(o)rce", "F(O)RCE"), 35: ("Fo(r)ce", "FO(R)CE"), 36: ("For(c)e", "FOR(C)E"),
	37: ("Forc(e)", "FORC(E)"), 38: ("Special", "SPECIAL"), 39: ("Extra Ball", "EXTRA BALL"), 40: ("Jackpot (Mini-Loop)", "JACKPOT (MINI-LOOP)"),
	57: ("Top Turbo Bumper", "TOP TURBO BUMPER"), 58: ("Left Turbo Bumper", "LEFT TURBO BUMPER"), 59: ("Right Turbo Bumper", "RIGHT TURBO BUMPER"),
	60: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER"), 61: ("Return of the Jedi", "RETURN OF THE JEDI"), 62: ("Super Jackpot", "SUPER JACKPOT"),
	63: ("Ramp Diverter Left", "RAMP DIVERTER LEFT"), 64: ("Ramp Diverter Right", "RAMP DIVERTER RIGHT"),
	71: ("Load X-Wing (Ramp)", "LOAD X-WING (RAMP)"), 72: ("Load X-Wing (VUK)", "LOAD X-WING (VUK)"), 73: ("Left Outlane", "LEFT OUTLANE"),
	74: ("Left Return Lane", "LEFT RETURN LANE"), 75: ("Right Return Lane", "RIGHT RETURN LANE"), 76: ("Right Outlane", "RIGHT OUTLANE"),
	77: ("Left Orbit Arrow", "LEFT ORBIT ARROW"), 78: ("Right Orbit Arrow", "RIGHT ORBIT ARROW"), 79: ("Jackpot (Ramp)", "JACKPOT (RAMP)"), 80: ("Ramp Arrow", "RAMP ARROW"),
}
for _drop, _base in enumerate((17, 21, 41, 45), start=1):
	for _offset, _tie in enumerate((4, 3, 2, 1)):
		_side = {4: " (Left)", 1: " (Right)"}.get(_tie, "")
		LAMPS[_base + _offset] = (f"Drop {_drop} Tie {_tie}{_side}", f"DROP #{_drop} TIE #{_tie}{_side.upper()}")
for _index in range(4):
	_end = {0: " (TOP)", 3: " (BOT)"}.get(_index, "")
	LAMPS[49 + _index] = (f"Han Solo Left {_index + 1}", f"HAN SOLO LEFT #{_index + 1}{_end}")
	LAMPS[53 + _index] = (f"Han Solo Right {_index + 1}", f"HAN SOLO {'RT.' if _end else 'RIGHT'} #{_index + 1}{_end}")
for _index, _spelling in enumerate(("FALCO(N)", "FALC(O)N", "FAL(C)ON", "FA(L)CON", "F(A)LCON", "(F)ALCON")):
	LAMPS[65 + _index] = (_spelling.capitalize() if _spelling[0] != "(" else "(F)alcon", _spelling)
LAMPS = dict(sorted(LAMPS.items()))
UNUSED_LAMPS = (1, 2, 14, 15, 16)
BULB_44 = (5, 20, 24, 38, 44, 48, 71, 72)
RED_LEDS = tuple(range(49, 57))
GREEN_LEDS = (63, 64)
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U17"), ("YEL-RED", "J13-P8", "U16"), ("YEL-ORG", "J13-P7", "U15"), ("YEL-BLK", "J13-P6", "U14"), ("YEL-GRN", "J13-P5", "U13"), ("YEL-BLU", "J13-P4", "U12"), ("YEL-VIO", "J13-P3", "U11"), ("YEL-GRY", "J13-P1", "U10")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), ("RED", "J12-P11")]


def lamp_id(address: int) -> str:
	return f"lamp.{address}-{slug(LAMPS[address][0])}" if address in LAMPS else f"lamp.{address}-not-used"


def _lamp_wiring(address: int) -> dict[str, Any]:
	row, column = divmod(address - 1, 8)
	drive_wire, drive_connection, driver = LAMP_DRIVE[column]
	return_wire, return_connection = LAMP_RETURN[row]
	return {
		"board": f"{IO_BOARD} lamp matrix", "drive_wire": drive_wire, "drive_connection": drive_connection,
		"return_wire": return_wire, "return_connection": return_connection, "return_component": f"column driver {driver}; row transistor Q{33 + row}",
	}


def lamp_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in range(1, 81):
		row, column = divmod(address - 1, 8)
		identifier = lamp_id(address)
		aliases = [{"namespace": "pinmame.lamp", "value": str(address)}, {"namespace": "manual.address", "value": str(address)}]
		notes = f"Printed lamp-matrix row {row + 1}, column {column + 1}."
		if address in UNUSED_LAMPS:
			notes += (
				" The Lamp Matrix Grid prints this cell NOT USED, the ROM's Single Lamp Test names it NOT USED, the lamp location drawing marks no "
				"lamp with this number, and the retained script assigns no light to it. PinMAME publishes the matrix bit the ROM writes whether or "
				"not a bulb sits in the cell."
			)
			items.append(_device(identifier, f"Not Used Lamp {address}", "lamp", LAMP_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE, RUNTIME_SOURCE),
				aliases=aliases, physical={"notes": notes}, wiring=_lamp_wiring(address), spatial=not_applicable("unused", MANUAL_SOURCE)))
			continue
		label, printed = LAMPS[address]
		refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
		physical: dict[str, Any] = {"location": label}
		notes += f' The grid prints "{printed}". The ROM\'s Single Lamp Test names it so at step {address} and lights this address.'
		if address in RED_LEDS:
			physical["part_number"] = "165-5102-00"
			physical["location"] = "Han Solo in carbonite, " + ("left" if address < 53 else "right") + " side board"
			notes += " One of the four flat red LEDs on a Han Solo PCB 520-5157-00; the Han Solo Assembly 500-6191-00-56 (printed page 79) carries one board on each side."
		elif address in GREEN_LEDS:
			physical["part_number"] = "165-5101-00"
			physical["location"] = "Magna-Diverter, " + ("left" if address == 63 else "right") + " gun barrel"
			notes += " One green LED on a Cannon PCB 520-5158-00 inside a gun barrel of the Magna-Diverter (printed page 78). The barrels ride the slide, so the LED moves with coil 25."
		elif address in BULB_44:
			physical["part_number"] = "165-5000-44"
			notes += " The grid prints a #44 bulb here, where most lamps are #555."
		else:
			physical["part_number"] = "165-5002-00"
			notes += " The grid prints a #555 bulb."
		if address in (11, 12):
			notes += " The insert reads LAND SPEEDER; the grid prints the name of lamp " + ("77" if address == 11 else "78") + " for it too, so the label adds the insert's text."
		if row == 9:
			notes += " The grid and the lamp wiring diagram give row 10 the plain RED return wire, and the ROM prints RED."
		if address == 10:
			notes += (
				" It lights the cabinet's Launch button. The cabinet/coin door wiring diagram (printed page 96) draws it on YEL/BRN J13-9, but the grid, "
				"the playfield lamp wiring diagram (printed page 93) and the ROM all give YEL-RED (J13-P8), and the record follows them. The retained table has no light for it."
			)
			extra: dict[str, Any] = {"spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE), "roles": ["cabinet.launch"]}
			physical["location"] = "cabinet, Launch button"
		else:
			place, text = located("lamp", address, identifier, "emitter")
			if place is None:
				raise RuntimeError(f"{identifier} has no placement")
			extra = {"spatial": place}
			notes += " Retained table script: UpdateLamps drives it from Controller.ChangedLamps (lines 502-616)." + text
			refs += tuple(ref for placement in place["placements"] for ref in placement["provenance"]["source_refs"]) + (VPX_SCRIPT_SOURCE,)
		physical["notes"] = notes
		items.append(_device(identifier, label, "lamp", LAMP_GROUP, address, "used", refs, physical=physical, aliases=aliases, wiring=_lamp_wiring(address), **extra))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	rows = spatial.of_device(ROOT, "gi.relay")
	sockets = [row["measurement"] for row in rows.values() if "measurement" in row]
	largest = max(check["offset"] for item in sockets for check in item["checks"])
	notes = (
		"One G.I. relay on the I/O Power Driver board, driven through Q200, switches the 6.3v AC G.I. supply from J14 to four separately fused "
		"circuits on J15: F24 BRN / WHT-BRN, upper left playfield; F25 YEL / WHT-YEL, lower left playfield; F26 GRN / WHT-GRN, lower right "
		"playfield and coin door; F27 VIO / WHT-VIO, upper right playfield (each 5A slow-blow). se.c publishes the relay as GI 0; in the gameplay "
		"runs it switched on in attract mode and blinked with the coins, the drop targets, the VUKs, the outlanes and the cannon. "
		f"The quantity {len(rows)} counts the playfield. {len(sockets)} bulbs stand in socket holes of the board, each measured on {spatial.PAGE_NAMES['scan']} and found within "
		f"{largest:.3f} on a photograph of a stripped playfield, an underside or the manual's bottom view, which draws the staple-down sockets (PDF page 71). Placements 15, 18 "
		"and 35 are the bulbs of three spotlights on brackets above the board, one at the left, one right of the top centre and one at the right, each located on two to "
		"four photographs of the record's own cameras. The parts pages (printed pages 65 and "
		"66) total 64 #555 and 36 #44 bulbs; without the 57 #555 and 8 #44 of the lamp matrix, 35 bulbs are left for the G.I., the coin door's included. "
		"The retained table binds the relay to its GI collection (UpdateGI, lines 137-148). Its light GI_62 near 0.289, 0.302 has no "
		"socket on the board and is left out, and it has no light for the sockets 33 and 34 and the spotlight 35. The manual assigns no socket to a circuit."
	)
	device = _device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE, PHOTO_SOURCE, VPX_EXTRACTION_SOURCE) + BOTH_RUNS,
		aliases=[{"namespace": "pinmame.gi", "value": "0"}],
		physical={"location": "playfield and coin door", "quantity": len(rows), "notes": notes},
		wiring={"board": f"{IO_BOARD} G.I. relay", "power_wire": "BRN, YEL, GRN and VIO circuits through F24-F27", "power_connection": "J14/J15", "nominal_voltage_v": 6.3, "voltage_type": "ac"},
		spatial={"status": "validated", "placements": measured_placements(rows, "emitter")},
	)
	aimed_lamps.apply(device, SPOTLIGHTS)
	return [device]


def displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd", "label": "Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32,
		"physical_location": "cabinet_or_service",
		"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, *BOTH_RUNS),
		"spatial": not_applicable("cabinet_or_service", CORE_SOURCE, MANUAL_SOURCE),
	}]


# --- Mechanisms ----------------------------------------------------------------------------------------
def _mechanism(suffix: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, refs: tuple[str, ...], assembly: str | None = None, positions: list[dict[str, Any]] | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": f"mechanism.{suffix}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior}
	if assembly:
		result["assembly_part_number"] = assembly
	if positions:
		result["positions"] = positions
	result["provenance"] = provenance("validated", *refs)
	return result


def mechanisms() -> list[dict[str, Any]]:
	common = (MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE) + BOTH_RUNS
	s = switch_id
	q = q_output_id
	return [
		_mechanism("trough", "4-ball trough with up-kicker opto", "kicker", [q(1)], [s(12), s(13), s(14), s(15)],
			"Four balls rest on the roller micro switches 12 (left), 13 and 14 and on the up-kicker opto 15. Q1 kicks the ball on 15 up into the "
			"shooter lane and the rest roll one place toward the up-kicker; hold each occupied position at 1. With nothing moving, the ROM "
			"repeats Q1 about once a second after Start.", common, assembly="500-6119-14"),
		_mechanism("shooter", "Auto launch", "kicker", [q(2), lamp_id(10)], [s(16), s(53)],
			"The served ball rests on 16. The machine has no plunger: the lighted Launch button 53 makes the ROM fire Q2. The ROM can also launch "
			"by itself, for multiball and ball saves.", common, assembly="500-5477-05"),
		_mechanism("drop-target-bank", "4-bank drop targets in front of the Tie Fighter", "drop_target_bank", [q(3), q(20), q(21), q(22), q(23)], [s(17), s(18), s(19), s(20)],
			"Four drop targets, 1 at the top to 4 at the bottom, stand in front of the Tie Fighter hole. Each closes its switch (17-20) while it "
			"is down. Q3 raises the whole bank; the four trip coils Q20-Q23 each drop one target. In the gameplay runs a fallen target "
			"made the ROM shake the Tie Fighter, flash F3 and fire the reset, three times when the target stayed down. The trip coils fired only "
			"in the coil test. The lamps 17-24 and 41-48 show four Tie Fighters for each target.", common, assembly="500-6097-04-56"),
		_mechanism("tie-fighter", "Shaking Tie Fighter", "toy", [q(26), q(27)], [],
			"A Tie Fighter with a Darth Vader figure above the hole behind the drop targets. The coil Q26 rocks its carriage against return "
			"springs; the ROM pulses it four times for each drop target. F3 lights it with two #89 bulbs. It has no switch.", common, assembly="500-6182-00-56"),
		_mechanism("bottom-vuk", "Bottom (Super) VUK and under-troughs", "kicker", [q(6)], [s(46), s(21)],
			"The large under-trough (500-6180-00-56) takes balls that pass the drop targets, reports them on the reed 21 and brings them to the "
			"bottom VUK; the small under-trough (515-6673-00) takes balls from the hole in front of Han Solo. A ball rests on the reed 46 until Q6 "
			"shoots it up through a scoop into the big plastic ramp. In the gameplay runs a ball held on 46 drew two Q6 kicks.", common, assembly="500-6179-00-56"),
		_mechanism("top-vuk", "Top VUK", "kicker", [q(4)], [s(45)],
			"The hole at the top centre, where the player picks a Heroic feature. The ball rests on 45, the ROM runs its choice for several "
			"seconds and Q4 then lifts the ball onto a wire ramp to the magna-diverter and the left ramp.", common, assembly="500-5839-01"),
		_mechanism("magna-diverter", "Magna-diverter at the top left", "diverter", [q(7), q(25), lamp_id(63), lamp_id(64)], [s(22), s(24), s(45)],
			"A magnet (Q7) on a sliding carriage above the top left corner, under a cover with two gun barrels. It catches a ball coming "
			"up the big ramp, or off the top VUK's wire ramp, and the slide coil Q25 pulls the carriage and the ball sideways over the left "
			"ramp; when Q7 lets go the ball drops into that ramp, and a spring returns the carriage. After a top VUK kick in the "
			"gameplay runs Q25 fired about 0.75 s after Q7 came on and Q7 went off after about 0.9 s; after a big ramp entry (22) the figures were 0.4 to "
			"0.5 s and about 0.6 s. Both times the X-Wing diverter Q17 came on as Q7 let go. A ball the magnet does not catch follows the big "
			"ramp past 23. The assembly has no switch of its own; the ROM works from the ramp entrance reeds and the top VUK. Each barrel has a green LED (63, 64). The "
			"retained table moves the ball instantly to the left ramp instead of sliding it.", common + (VPX_TABLE_SOURCE,), assembly="500-6176-00-56"),
		_mechanism("x-wing-diverter", "X-Wing diverter magnet on the left ramp", "diverter", [q(17)], [s(37)],
			"A small magnet beside the fork of the left ramp. While Q17 is on, the ball is drawn into the branch that feeds the X-Wing cannon; "
			"while it is off, the ball rolls to the left return lane. In the gameplay runs Q17 went off "
			"once when the loaded reed 37 closed and once about 3.2 s after it came on, with 37 open. Operator "
			"adjustment 49, when off, disables this magnet and the cannon.", common, assembly="500-6190-00-56"),
		_mechanism("x-wing-cannon", "Swinging X-Wing cannon", "motorized", [q(18), q(5)], [s(35), s(36), s(37), s(53)],
			"An X-Wing on a vertical shaft at the lower left, with a ball cannon in it. The relay Q18 runs a 6 RPM AC motor whose crank swings "
			"the X-Wing back and forth across the playfield for as long as the relay is on. At rest it points to its loading position at the "
			"far left with HOME 35 and ENABLE 36 both 1. A ball from the left ramp closes the reed 37. In the gameplay runs the motor started just after Q17 went off: once when "
			"37 closed, and once with 37 left open after a big ramp entry. What triggers that second start, a timeout or something else, was not settled. HOME opens "
			"first, and ENABLE opens once the X-Wing has left the safety position. The Launch button 53 fires the cannon coil Q5 only while 36 is "
			"open. The ROM stops the motor when HOME closes again. The retained table models 260 steps with 35 at step 0 and 36 from 0 to 80, and its "
			"angle as the step divided by 4, i.e. a 65 degree swing; those numbers are the table's own.", common, assembly="515-6651-00-56",
			positions=[
				{"id": "mechanism.x-wing-cannon.home", "label": "Home", "sensors": [s(35), s(36)], "description": "Far left loading and rest position: both switches closed."},
				{"id": "mechanism.x-wing-cannon.safety", "label": "Safety position", "sensors": [s(36)], "description": "Just off home: HOME open, ENABLE still closed, and the cannon must not fire."},
				{"id": "mechanism.x-wing-cannon.firing", "label": "Firing range", "sensors": [], "description": "The rest of the swing: both switches open, and the Launch button fires the cannon."},
			]),
		_mechanism("han-solo", "Han Solo in carbonite", "toy", [lamp_id(address) for address in RED_LEDS], [],
			"A fixed relief of Han Solo in carbonite on the right side, with a board of four red LEDs on each side (49-52 left, 53-56 right). It does "
			"not move and has no switch; balls that enter the hole in front of it go to the bottom VUK.", (MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE, RUNTIME_SOURCE), assembly="500-6191-00-56"),
		_mechanism("flippers", "Flippers", "other", [q(15), q(16)], ["switch.84-left-flipper-button", "switch.83-left-flipper-end-of-stroke", "switch.82-right-flipper-button", "switch.81-right-flipper-end-of-stroke"],
			"Two flippers (500-5944-12 left, 500-5944-02 right) with 22-1080 coils. The CPU applies a 40 ms pulse on a button closure and then "
			"1 ms every 12 ms while the button is held; each N.C. end-of-stroke switch opens at full stroke, and a closure during a hold earns "
			"another 40 ms pulse. The ROM reads the buttons 82 and 84 and drives both coils itself. PinMAME publishes Q15 at 47/48 and Q16 at 45/46, "
			"and rewrites 81 and 83 from 46 and 48.", common),
		_mechanism("turbo-bumpers", "Four turbo bumpers", "other", [q(9), q(10), q(11), q(14)], [s(49), s(50), s(51), s(52)],
			"Four turbo bumpers: top 49 / Q9, left 50 / Q10, right 51 / Q11 and bottom 52 / Q14. Each switch made the ROM fire its own coil.", common),
		_mechanism("slingshots", "Slingshots", "other", [q(12), q(13)], [s(59), s(62)],
			"Left 59 / Q12 and right 62 / Q13; each switch made the ROM fire its own coil. A slingshot hit also moves the lit outlane Lightsaber Saver.", common, assembly="500-5849-01"),
	]


def drivers() -> list[dict[str, Any]]:
	catalog = load_json(ROOT / "catalog/pinmame.json")
	by_id = {driver["id"]: driver for driver in catalog["drivers"] if driver["id"] in DRIVER_IDS}
	if set(by_id) != set(DRIVER_IDS):
		raise RuntimeError(f"Star Wars Trilogy driver family differs from the catalog: {sorted(set(DRIVER_IDS) ^ set(by_id))}")
	records = []
	for driver_id in DRIVER_IDS:
		source = by_id[driver_id]
		record = {key: source[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if source.get("clone_of"):
			record["clone_of"] = source["clone_of"]
		record["physical_compatibility"] = "identical"
		record["variant_notes"] = BASE_DRIVER_NOTE + DRIVER_NOTES[driver_id]
		records.append(record)
	return records


# --- Sources -------------------------------------------------------------------------------------------
def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


_RENDERER = "; rendered with PyMuPDF 1.26.3 and Pillow 12.3.0"
IMAGE_DERIVATIONS = {
	"switch-locations": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 26, crop box 0.12,0.1,0.545,0.71, scanned page rendered at its native resolution (embedded image xref 75, 2496px across 8.32in), rendered at 300 dpi, grayscale, 1062x2148 WebP quality 60" + _RENDERER,
	"lamp-locations": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 32, crop box 0.12,0.21,0.8,0.91, scanned page rendered at its native resolution (embedded image xref 93, 2496px across 8.32in), rendered at 230 dpi, capped to 1300px wide, grayscale, 1301x1888 WebP quality 60" + _RENDERER,
	"coil-flash-locations": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 7, crop box 0.1,0.05,0.99,0.72, scanned page rendered at its native resolution (embedded image xref 18, 2496px across 8.32in), rendered at 230 dpi, capped to 1700px wide, grayscale, 1701x1806 WebP quality 55" + _RENDERER,
	"gi-wiring": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 91, crop box 0.1,0.755,0.4,0.89, scanned page rendered at its native resolution (embedded image xref 270, 2496px across 8.32in), rendered at 300 dpi, grayscale, 750x476 WebP quality 60" + _RENDERER,
	"flipper-circuit": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 92, crop box 0.1,0.17,0.74,0.86, scanned page rendered at its native resolution (embedded image xref 273, 2496px across 8.32in), rendered at 207 dpi, capped to 1100px wide, grayscale, 1101x1673 WebP quality 50" + _RENDERER,
	"playfield-bottom-view": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 71, crop box 0.51,0.285,0.905,0.89, scanned page rendered at its native resolution (embedded image xref 210, 2496px across 8.32in), rendered at 300 dpi, grayscale, 987x2130 WebP quality 50" + _RENDERER,
	"assemblies-top-view": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 72, crop box 0.11,0.26,0.515,0.89, scanned page rendered at its native resolution (embedded image xref 213, 2496px across 8.32in), rendered at 267 dpi, capped to 900px wide, grayscale, 901x1976 WebP quality 50" + _RENDERER,
	"general-switches": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 63, crop box 0.505,0.08,0.92,0.7, scanned page rendered at its native resolution (embedded image xref 186, 2496px across 8.32in), rendered at 261 dpi, capped to 900px wide, grayscale, 901x1897 WebP quality 50" + _RENDERER,
	"magna-diverter-plan": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 81, crop box 0.07,0.07,0.93,0.405, scanned page rendered at its native resolution (embedded image xref 240, 2496px across 8.32in), rendered at 168 dpi, capped to 1200px wide, grayscale, 1201x660 WebP quality 45" + _RENDERER,
	"x-wing-drive-plan": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 84, crop box 0.2,0.09,0.87,0.35, scanned page rendered at its native resolution (embedded image xref 249, 2496px across 8.32in), rendered at 197 dpi, capped to 1100px wide, grayscale, 1101x603 WebP quality 45" + _RENDERER,
	"x-wing-plan": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 83, crop box 0.12,0.05,0.88,0.44, scanned page rendered at its native resolution (embedded image xref 246, 2496px across 8.32in), rendered at 174 dpi, capped to 1100px wide, grayscale, 1101x797 WebP quality 45" + _RENDERER,
	"trough-side-view": "Sega_1997_Star_Wars_Trilogy_Manual.pdf page 74, crop box 0.1,0.11,0.98,0.57, scanned page rendered at its native resolution (embedded image xref 219, 2496px across 8.32in), rendered at 150 dpi, capped to 1100px wide, grayscale, 1100x812 WebP quality 45" + _RENDERER,
}


def _excerpt(name: str, locator: str, *, reviewed: bool = True, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	record: dict[str, Any] = {
		"id": f"excerpt.star-wars-trilogy.{name}", "locator": locator, "path": f"evidence/excerpts/{MACHINE_ID}/{name}.md",
		"sha256": _file_sha256(EXCERPT_ROOT / f"{name}.md"),
	}
	if name in IMAGE_DERIVATIONS:
		record["image"] = f"evidence/excerpts/{MACHINE_ID}/{name}.webp"
		record["image_sha256"] = _file_sha256(EXCERPT_ROOT / f"{name}.webp")
		record["image_derivation"] = IMAGE_DERIVATIONS[name]
	record["method"] = "manual"
	record["transcribed_by"] = credit
	record["reviewed"] = reviewed
	return record


def _manual_excerpts() -> list[dict[str, Any]]:
	return [
		_excerpt("switch-matrix", "PDF page 25, printed page 20, Switch Matrix Grid & Dedicated Switches; PDF page 26, printed page 21, Switch Matrix Grid Descriptions with Part Numbers and Locations; PDF page 63, printed page 60, General Switches (cabinet switch parts); PDF page 5, printed DR. 3, country DIP settings"),
		_excerpt("switch-locations", "PDF page 26, printed page 21, switch location drawing"),
		_excerpt("lamp-matrix", "PDF page 31, printed page 26, Lamp Matrix Grid; PDF page 32, printed page 27, bulb legend; PDF page 97, printed page 94, Cannon and Han Solo LED boards"),
		_excerpt("lamp-locations", "PDF page 32, printed page 27, Lamp Matrix Grid Locations"),
		_excerpt("coil-table", "PDF page 6, printed DR. 6, Coils Detailed Chart Table; PDF page 28, printed page 23, Playfield Coil Locations table (differences)"),
		_excerpt("coil-flash-locations", "PDF page 7, printed DR. 7, coil and flash lamp location drawings"),
		_excerpt("backbox-display", "PDF page 57, printed page 54, Backbox - General Parts (boards, display, light and speaker rows)"),
		_excerpt("power-driver-wiring", "PDF page 91, printed page 88, Backbox I/O Power Driver Board Detailed Wiring Diagram"),
		_excerpt("gi-wiring", "PDF page 91, printed page 88, G.I. relay and J14/J15; PDF page 3, printed DR. 1, Quick Reference Fuse Chart"),
		_excerpt("flipper-circuit", "PDF page 92, printed page 89, 2-Flipper Circuit Wiring Diagram"),
		_excerpt("cabinet-wiring", "PDF page 99, printed page 96, Cabinet/Coin Door Wiring Diagram"),
		_excerpt("x-wing-service-test", "PDF page 35, printed page 30, Cannon/Diverter (X-Wing) service test text"),
		_excerpt("mechanism-assemblies", "PDF pages 73-87, 93 and 94, printed pages 70-84, 90 and 91, major assemblies, ramps, under-troughs and trough opto pages (selected items)"),
		_excerpt("general-switches", "PDF page 63, printed page 60, Playfield & Cabinet - General Switches, playfield table and drawing"),
		_excerpt("playfield-bulbs", "PDF pages 68 and 69, printed pages 65 and 66, playfield bulb and socket tables"),
		_excerpt("playfield-bottom-view", "PDF page 71, printed page 68, Playfield - Miscellaneous Bulbs, bottom view of the playfield and board table"),
		_excerpt("assemblies-top-view", "PDF page 72, printed page 69, Assemblies Mounted Above"),
		_excerpt("magna-diverter-plan", "PDF page 81, printed page 78, Magna-Diverter Assembly 500-6176-00-56, plan and side view"),
		_excerpt("x-wing-drive-plan", "PDF page 84, printed page 81, X-Wing Drive (Motor) Assembly 500-6175-00-56, plan view"),
		_excerpt("x-wing-plan", "PDF page 83, printed page 80, Complete X-Wing Assembly 515-6651-00-56, plan view"),
		_excerpt("trough-side-view", "PDF page 74, printed page 71, 4-Ball Trough (OPTO) Assembly 500-6119-14, side view"),
	]


def source_records() -> list[dict[str, Any]]:
	def describe(path: str) -> str:
		raw_runs = load_json(ROOT / path)["runtime"]["raw_runs"]
		return ", ".join(f"{raw['name']} (run.json SHA-256 {raw['sha256'][:12]}...)" for raw in raw_runs)

	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for the swtril43 clone tree (" + ", ".join(DRIVER_IDS) + "); src/wpc/driver.c lines 1381-1383",
			"license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c INITGAME macro (lines 12-15: FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L), swCol 0, lampCol 2, custSol 0) and the "
				"INITGAME(swtril43, GEN_WS, se_dmd128x32, 0) block with the three ROM sets on de_mSES1 (lines 205-246); src/wpc/se.h SE_COMPORTS "
				"'Dip SW300' (line 23, mask 0x001f); src/wpc/se.c fast-flip block publishing public 15 (lines 183-191), MACHINE_INIT(se) (line 357; "
				"the fast-flip byte is set for the exact name swtril43, lines 400-401), the bulb and LED output types (lines 530-532), ram_w's "
				"memory-protect gate on -3 (lines 593-596), switch_r (~core_getSwCol, line 641), dedswitch_r (flipper column swapped into U206 "
				"order with its top bit on D4, complemented, lines 645-661), dip_r (line 664), se_solenoid_w (Q15/Q16 masked off and published at "
				"47/45, lines 668-680) and the G.I. relay at gi[0] (line 829); src/wpc/core.c core_updateSw (FLIP_SOL includes FLIP_EOS, core.h "
				"lines 160-161, so lines 1839-1870 fake no flipper output and rewrite the EOS bits 81/83 from core_getSol(46/48) after "
				"CORE_FLIPSTROKETIME). None of these files carries the BSD-3-Clause marker, so the pinned LICENSE leaves them under the older MAME terms."
			),
			"license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": CONTROLLER_PROFILE_SHA256,
			"locator": (
				"Whitestar public switch (-3..0, 1-64, 81-88), DIP 1-8, solenoid 1-50, lamp and GI 0 address rules and their notes; sha256 is "
				"the profile file this record was checked against, and the curator refuses to run when the file no longer matches it"
			),
			"license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_SOURCE, "kind": "human_review", "uri": IPDB_URL, "sha256": IPDB_PAGE_SHA256, "acquired_at": "2026-12-23T07:34:00Z",
			"locator": (
				"IPDB machine 4054 'The Star Wars Trilogy Special Edition' (Sega Pinball, March 03, 1997, model 56, Sega/Stern Whitestar, 6 players), "
				f"read from the Wayback Machine capture {IPDB_WAYBACK_URL} because the live site is Cloudflare-gated; the capture is retained under "
				f"{MANUALS_DIRECTORY}. Its documentation list carries the English manual."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"excerpts": [_excerpt("ipdb-page", f"IPDB machine 4054 page, {IPDB_WAYBACK_URL}")],
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": f"external:{MANUALS_DIRECTORY}/{MANUAL_NAME}", "original_filename": MANUAL_NAME,
			"sha256": MANUAL_SHA256, "acquired_at": "2026-12-23T07:34:00Z",
			"locator": (
				"Sega Star Wars Trilogy operations manual (125 scanned pages, no text layer). PDF 3-7 are the front-matter Dr. Pinball sheets (DR. 1 "
				"fuse chart, DR. 3 DIP settings and ROM table, DR. 6 coil chart, DR. 7 coil and flash locations); PDF 12-14 the rules; PDF 25-28 the "
				"switch grid, switch table, flash and coil locations; PDF 31-32 the lamp grid and locations; PDF 35 the X-Wing service test; PDF 57 "
				"the backbox parts; PDF 63, 68, 69 and 71 the playfield switches, bulbs and boards; PDF 72 the assemblies above the playfield; PDF 73-87 the major assemblies and ramps; PDF 91-99 the wiring diagrams. IPDB's direct resource "
				f"{MANUAL_URL} was fetched through the Wayback Machine ({MANUAL_WAYBACK_URL})."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Sega Pinball, Inc.; hosted by the Internet Pinball Machine Database",
			"excerpts": _manual_excerpts(),
		},
		{
			"id": CALLOUT_SOURCE, "kind": "human_review", "uri": "internal:tools/seeds/sega/star-wars-trilogy-1997-callouts.json", "sha256": _file_sha256(CALLOUT_SEED_PATH),
			"locator": (
				"2026-12-23 callout check of the factory location drawings on PDF 7 (DR. 7), 26, 27 and 32 (printed pages 21, 22 and 27): a table "
				"placement whose own callout lands within 0.07 normalized under both fits is validated (tools/drawing_callouts.py). The readings, overlays and generator are retained under "
				"review-artifacts/star-wars-trilogy-1997/callout-check."
			),
			"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
		},
		aimed_lamps.source(SPOTLIGHTS),
		{
			"id": PHOTO_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/star-wars-trilogy", "acquired_at": "2026-12-24T17:33:29Z",
			"sha256": spatial.FOLDERS["star-wars-trilogy-1997/photos"],
			"locator": (
				"Owners' photographs from Pinside, retained as external:pinmame-review-artifacts/star-wars-trilogy-1997/photos with their page, picture address, "
				"uploader, time and SHA-256 in index.json; the digest is that of the folder's manifest. Used: four undersides, a playfield without its "
				"slingshot plastics, a stripped playfield in its cabinet, and views of five machines from an angle. The seeds "
				"tools/seeds/sega/star-wars-trilogy-1997-photo-register.json, -cameras.json and -cameras-below.json name every photograph and the reads on it."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Pinside members who posted the photographs",
			"excerpts": [_excerpt("placement-method", "How the placements were measured on the scan, the drawings and the photographs")],
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "known_working": True,
			"uri": f"external:pinmame-vpx-sources/{VPX_DIRECTORY}/" + quote(TABLE_NAME),
			"original_filename": TABLE_NAME, "sha256": TABLE_SHA256, "acquired_at": "2026-12-23T07:34:00Z",
			"locator": (
				f"Retained recreation ({TABLE_BYTES} bytes). Exact playfield bounds are {TABLE_BOUNDS}; normalized coordinates are "
				f"x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}. Geometry authority only for the objects the placement seed "
				"tools/seeds/sega/star-wars-trilogy-1997-spatial.json lists."
			),
			"license": "NOASSERTION", "attribution": "Table authors credited in the retained table", "rights": "NOASSERTION",
		},
		{
			"id": VPX_SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True,
			"uri": f"external:pinmame-vpx-sources/{VPX_DIRECTORY}/" + quote(f"{TABLE_STEM}/script.vbs"),
			"original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": (
				"The retained table's embedded script as vpxtool extracts it. Runtime authority for controller callbacks: cGameName = \"swtril43\", "
				"LoadVPM \"01000200\", \"SEGA.VBS\", 3.02, UseSolenoids = 1, UseLamps = 0, HandleMechanics = 0, the trough, cannon and bottom-VUK "
				"ball stacks, the drop target bank, the X-Wing cvpmMech, the SolCallback table, UpdateLamps, the G.I. callback and the switch "
				"handlers. Known table defects: callbacks 30 and 31 light each other's flashers, the handlers for the 3-bank 38-40 name objects the "
				"table does not have, the trigger sw61 has no handler, and lamp 10 has no light."
			),
			"license": "NOASSERTION", "attribution": "Table authors credited in the retained table", "rights": "NOASSERTION",
			"excerpts": [_excerpt("vpx-script-bindings", "The embedded script's controller set-up, callbacks, handlers and lamp updates, with their line numbers", credit=QUOTE_CREDIT)],
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{EXTRACTION_MANIFEST_RELATIVE_PATH.as_posix()}", "sha256": EXTRACTION_MANIFEST_SHA256,
			"locator": (
				"Canonical manifest covering every sorted relative POSIX path, byte size and SHA-256 under the vpxtool extraction "
				f"'{EXTRACTION_RELATIVE_PATH.as_posix()}'; manifest SHA-256 {EXTRACTION_MANIFEST_SHA256}; {EXTRACTION_FILE_COUNT} files, "
				f"{EXTRACTION_TOTAL_BYTES} bytes. Bounds are {TABLE_BOUNDS}. Its images/Playfield.png is a flat scan of a bare board with its holes cut out, "
				"the frame of the photo register."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": VPX_CORPUS_SOURCE, "kind": "vpx_script",
			"uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{VPX_CORPUS_REVISION}/" + quote(CORPUS_PATH, safe="/"),
			"revision": VPX_CORPUS_REVISION, "sha256": CORPUS_SCRIPT_SHA256,
			"locator": (
				"Pinned corpus script of the Siggis MOD 1.1 of a Star Wars Trilogy table on swtril43. It was not used to decide any assertion; it is "
				"listed because the catalog-wide script extraction attached its candidates to this machine."
			),
			"license": "NOASSERTION", "attribution": "Authors credited in " + CORPUS_PATH + " and repository contributors",
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-review-artifacts/vpm-script-libs/sega.vbs",
			"original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": (
				"VPinMAME Sega/Stern Whitestar script library the retained table loads, copied from the contributor's Visual Pinball Scripts "
				f"folder beside the core.vbs it executes (SHA-256 {VPM_CORE_SHA256}). It defines GameOnSolenoid = 15, swBlack 0 / swGreen -1 / "
				"swRed -2 / swMemoryProtect -3, swStartButton 54, swTilt 56, swSlamTilt 55, swCoin3 4 / swCoin1 5 / swCoin2 6, swLRFlip 82, "
				"swLLFlip 84, swURFlip 81 and swULFlip 83, and the country DIP form."
			),
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs constants (lines 20-39), DIP form (lines 52-69) and key handlers (lines 71-139); core.vbs fast-flip solenoid (lines 2121-2133 and 2479)", credit=QUOTE_CREDIT)],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/swtril43.zip", "revision": "4.03", "sha256": ROM_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive whose members match the pinned swtril43 ROM set (swcpu.403 CRC d022880e, swsedspa.400 CRC b9bcbf71); used to identify the ROM the harness booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Sega Pinball game code; ROM bytes remain external",
		},
		{
			"id": ROM_401_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/swtril41.zip", "revision": "4.01", "sha256": ROM_401_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive whose members match the pinned swtril41 ROM set (swcpu.401 CRC 707dce87); used to identify the ROM the second gameplay run booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Sega Pinball game code; ROM bytes remain external",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_403_PATH}", "revision": PINMAME_REVISION,
			"sha256": _file_sha256(ROOT / RUNTIME_403_PATH),
			"locator": (
				f"Hash-pinned LibPinMAME harness runs of swtril43 (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}..., built from "
				f"{PINMAME_REVISION[:8]}) from empty NVRAM with built-in mechanisms off: {describe(RUNTIME_403_PATH)}. The Single Coil "
				"Test names the drivers 1-32, the Single Lamp Test the lamps 1-80 and the Switch Test the matrix switches 1-64, each with its wires on the display, and the Dedicated Switch Test does so "
				"for 82, 84 and 88; the Cannon/Diverter Test and a scripted game "
				"show the X-Wing sequence and the ROM's response to the playfield switches, with the trough inputs 13-15 held closed throughout. Scenarios under tools/harness-scenarios/whitestar; "
				"tools/star_wars_trilogy_runtime_evidence.py derives the committed document from the retained runs."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		},
		{
			"id": RUNTIME_401_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_401_PATH}", "revision": PINMAME_REVISION,
			"sha256": _file_sha256(ROOT / RUNTIME_401_PATH),
			"locator": (
				"A hash-pinned LibPinMAME harness run of swtril41 on the same library from empty NVRAM with built-in mechanisms off: "
				f"{describe(RUNTIME_401_PATH)}. Its scenario repeats the swtril43 gameplay scenario step for step."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		},
	]


# --- Build ---------------------------------------------------------------------------------------------
def _check_controller_profile() -> None:
	if _file_sha256(CONTROLLER_PROFILE_PATH) != CONTROLLER_PROFILE_SHA256:
		raise RuntimeError(
			"controllers/pinmame/whitestar.json changed since this record was checked against it; review the Star Wars Trilogy "
			"controller facts against the new profile, then update CONTROLLER_PROFILE_SHA256"
		)


def build() -> dict[str, Any]:
	_check_controller_profile()
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Star Wars Trilogy", "manufacturer": "Sega", "year": 1997, "kind": "physical_pinball", "model_number": "56",
			"ipdb_id": 4054, "opdb_id": "GrybN-MLl5X",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx"},
		},
		"coverage": {
			"status": "partial",
			"missing": ["spatial_placement"],
			"dimensions": {
				"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated",
				"mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "spatial_placement": "observed",
			},
		},
		"controller": {"platform": "pinmame.whitestar", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": input_devices(),
		"outputs": solenoid_outputs() + lamp_outputs() + gi_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": [],
		"sources": source_records(),
		"knowledge": {"path": "knowledge/sega/star-wars-trilogy-1997.md", "status": "complete"},
		"conflicts": [],
	}
	drawing_callouts.apply_to_definition(definition, _callout_seed(), CALLOUT_SOURCE)
	open_placements = [placement["id"] for device in definition["inputs"] + definition["outputs"] for placement in device["spatial"].get("placements", []) if placement["provenance"]["status"] != "validated"]
	if set(open_placements) != set(aimed_lamps.places(SPOTLIGHTS)):
		raise RuntimeError(f"Star Wars Trilogy placements are not validated: {open_placements}")
	identifiers = [device["id"] for device in definition["inputs"] + definition["outputs"]]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"Star Wars Trilogy device identifiers are not unique: {duplicates}")
	known = set(identifiers)
	for mechanism in definition["mechanisms"]:
		unknown = [item for item in mechanism["actuators"] + mechanism["sensors"] if item not in known]
		if unknown:
			raise RuntimeError(f"Star Wars Trilogy mechanism {mechanism['id']} names unknown devices: {unknown}")
	return definition


# --- Extraction manifest -------------------------------------------------------------------------------
def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Star Wars Trilogy retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest", "version": 1,
		"files": [{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)} for path in paths],
	}


def configured_vpx_sources_root(*, required: bool) -> Path | None:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		if required:
			raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained Star Wars Trilogy extraction")
		return None
	return Path(value).expanduser().resolve()


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"Star Wars Trilogy retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)):
		raise RuntimeError("Star Wars Trilogy retained extraction manifest does not match the files under the extraction")
	files = actual["files"]
	identity = (len(files), sum(int(item["size"]) for item in files), hashlib.sha256(canonical_bytes(actual)).hexdigest())
	if identity != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise RuntimeError(f"Star Wars Trilogy retained extraction identity mismatch: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")
	return actual


def write_extraction_manifest(source_root: Path) -> Path:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	write_json(manifest_path, build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH))
	return manifest_path


# --- Spatial report ------------------------------------------------------------------------------------
def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	devices = definition["inputs"] + definition["outputs"]
	statuses: dict[str, list[str]] = {"validated": [], "observed": [], "candidate": []}
	without: list[str] = []
	not_applicable_count = 0
	for device in devices:
		place = device.get("spatial")
		if place is None:
			if device["availability"] in {"used", "optional"}:
				without.append(device["id"])
			continue
		if place["status"] == "not_applicable":
			not_applicable_count += 1
			continue
		statuses[place["status"]].append(device["id"])
	seed = _callout_seed()
	seed_sha256 = _file_sha256(CALLOUT_SEED_PATH)
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"])
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {
			"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": f"x/{PLAYFIELD_WIDTH:g}; 0=left, 1=right", "y": f"y/{PLAYFIELD_HEIGHT:g}; 0=rear/backglass, 1=apron/player",
		},
		"source_hashes": {
			"table_sha256": TABLE_SHA256, "embedded_script_sha256": SCRIPT_SHA256, "manual_sha256": MANUAL_SHA256,
			"spatial_seed_sha256": _file_sha256(SPATIAL_SEED_PATH), "callout_seed_sha256": seed_sha256,
		},
		"extraction": {
			"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "total_bytes": EXTRACTION_TOTAL_BYTES, "manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			"manifest_uri": f"external:pinmame-vpx-sources/{EXTRACTION_MANIFEST_RELATIVE_PATH.as_posix()}", "source_ref": VPX_EXTRACTION_SOURCE,
		},
		"drawing_callout_check": drawing_callouts.summary(seed, decisions, "tools/seeds/sega/star-wars-trilogy-1997-callouts.json", seed_sha256),
		"measurements": spatial.summary(ROOT),
		"placement_status": {name: sorted(items) for name, items in statuses.items()},
		"not_applicable_device_count": not_applicable_count,
		"without_placements": sorted(without),
		"projection_classes": {
			"switch": (
				"The part that carries the switch: trigger slot, target, trough switch, reed or roller switch. Projected: the bumper switches 49-52 onto the "
				"bumper the ball hits (the location drawing marks their brackets 0.08 to 0.13 away), and the end-of-stroke contacts 81 and 83 onto the flipper shafts."
			),
			"lamp": (
				"The insert light the script drives for each lamp, checked with the lamp location drawing. The table draws no bulb under an insert, so each "
				"point is the insert. Lamp 59 is placed in the bumper's opening, 0.03 to the right of the table's light. The four LEDs of each Han Solo board "
				"stand one above another, so 49-52 and 53-56 are placed at the foot of their board; the photographs do not settle the places of the single LEDs, and no placement rests on them. The green LEDs 63 and 64 are the ends of the gun barrels at rest."
			),
			"solenoid": (
				"The coil or magnet itself, the bumper's opening, the slingshot's kicker slot, the flipper's shaft or the flasher's insert. Projected: the trip "
				"coils 20-23 onto the slot of the target each one drops, and the reset coil 3 onto the middle of the bank it lifts. Q18 is the relay board, not the motor it switches."
			),
			"gi": "The socket holes of the board and the bulbs of the three spotlights; no socket is assigned to a circuit.",
		},
		"unresolved_geometry": aimed_lamps.unresolved(SPOTLIGHTS),
		"promotion_decision": (
			"partial: the three spotlights can be turned and stand differently on three machines, so their places are observed only. Every other placement is confirmed by a second source. The table objects agree with their callouts on the location drawings; every other position is "
			"measured on one picture and found again on another, or located on several photographs, and none rests on the manual's drawings alone."
		),
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	lines = [
		"# Star Wars Trilogy (Sega, 1997) spatial review", "",
		f"Retained VPX SHA-256 `{TABLE_SHA256}`; script `{SCRIPT_SHA256}`; {EXTRACTION_FILE_COUNT}-file extraction manifest `{EXTRACTION_MANIFEST_SHA256}`; manual `{MANUAL_SHA256}`.", "",
		f"Bounds: `{TABLE_BOUNDS}`. Coordinates from table objects are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g} rounded to at most six places. The measured points are pixels of the table's flat board scan, or go through the fit of a photograph or drawing to that scan.", "",
		"## Placement status", "",
	]
	for name, items in report["placement_status"].items():
		lines.append(f"- `{name}`: {len(items)} devices")
	lines += [f"- controlled `not_applicable` records: {report['not_applicable_device_count']}", f"- used devices with no placement record: {len(report['without_placements'])}", ""]
	lines += [f"  - `{item}`" for item in report["without_placements"]]
	lines += ["", "## Projection classes", ""]
	lines += [f"- **{name}:** {text}" for name, text in report["projection_classes"].items()]
	check = report["drawing_callout_check"]
	lines += ["", "## Drawing callout check", "", f"{check['rule']} It validates {check['validated']} of the {check['checked']} table placements it checks ([seed](../../../{check['seed']})); the rest keep their observed status:", ""]
	for placement_id, item in check["not_validated"].items():
		if "control_offset" in item:
			lines.append(f"- `{placement_id}`: callout {item['label']} on {item['page']}, {max(item['control_offset'], item['callout_offset']):.3f} normalized away.")
		else:
			lines.append(f"- `{placement_id}`: {item}")
	measured = report["measurements"]
	register, views = measured["photo_register"], measured["photo_cameras"]
	lines += ["", "## Photo register", "", f"[Seed](../../../{register['seed']}). A position is read on one page and found again on another within {register['limit']}; controls enclose it there and on at least one page that checks it.", ""]
	lines += ["| Page | Picture | Controls | Largest residual | Largest leave-one-out error |", "| --- | --- | ---: | ---: | ---: |"]
	lines += [f"| {key} | {page['locator']} | {page['controls'] or 'frame'} | {page.get('residual_max', '')} | {page.get('leave_one_out_max', '')} |" for key, page in register["pages"].items()]
	lines += ["", "| Placement | x | y | Measured on | Found again on (offset) |", "| --- | ---: | ---: | --- | --- |"]
	for name, item in register["positions"].items():
		found = ", ".join(f"{check['page']} ({check['offset']})" for check in item["checks"])
		lines.append(f"| `{name}` | {item['x']} | {item['y']} | {item['page']} | {found} |")
	lines += ["", "## Parts above the board", "", f"[Seed](../../../{views['seed']}). Each photograph is solved as a camera from {min(photo['controls'] for photo in views['photos'].values())} printed features; the largest miss of a control is {max(photo['largest_pixels'] for photo in views['photos'].values())} pixels. A checked part lies within {views['limit']} of its place on the board or a drawing.", ""]
	lines += ["| Part | x | y | Height | Photographs | Largest miss (px) | Compared with | Offset |", "| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |"]
	lines += [f"| {name} | {part['x']} | {part['y']} | {part['height']} | {part['photos']} | {part['largest_pixels']} | {part.get('object', 'at the height of ' + part['level_with'] if 'level_with' in part else '')} | {part.get('offset', '')} |" for name, part in views["parts"].items()]
	steady = views["board_stability"]
	lines += ["", (
		"The feet of the two Han Solo boards carry lamps 49-56. A second reader read them again on every photograph, without the first reads, and every lens that the controls of each photograph allow was tried. "
		+ " ".join(f"The {name.replace(' base', '')} then lies up to {item['mixed']:.3f} from its end on the drawing with every mixture of the two readers' reads, which decides, and up to {item['worst']:.3f} with all reads moved in the worst directions at once{', which is beyond the limit' if item['worst'] > views['limit'] else ''}." for name, item in steady["parts"].items())
		+ f" The limit is {views['limit']}. {photo_camera_stability.describe_ranges(steady['lenses'])}"
	)]
	lines += ["", f"The {measured['assembly_plan']['locator']}, laid over the two photographed gun barrels, predicts " + " and ".join(f"`{name}` at {item['x']}, {item['y']} ({item['offset']} away)" for name, item in measured["assembly_plan"]["predicted"].items()) + "."]
	below = measured["cameras_below"]
	lines += ["", "## Units under the board", "", f"[Seed](../../../{below['seed']}). {len(below['photos'])} undersides are solved as cameras in the same way, from holes, sockets and corners of the board ({', '.join(str(photo['controls']) for photo in below['photos'].values())} controls, largest miss {max(photo['largest_pixels'] for photo in below['photos'].values())} pixels). A height below zero is a depth under the board.", ""]
	lines += ["| Part | x | y | Height | Photographs | Largest miss (px) | Compared with |", "| --- | ---: | ---: | ---: | ---: | ---: | --- |"]
	for name, part in below["parts"].items():
		compared = ", ".join(f"`{key}`" for key, value in below["confirms"].items() if value == name) or ("at the height of " + part["level_with"] if "level_with" in part else "")
		lines.append(f"| {name} | {part['x']} | {part['y']} | {part['height']} | {part['photos']} | {part['largest_pixels']} | {compared} |")
	lines += ["", "Assembly drawings laid over the photographed parts:", ""]
	for plan in below["plans"].values():
		lines += [f"- {plan['locator']}: " + ", ".join(f"`{name}` at {item['x']}, {item['y']} ({item['offset']} away)" for name, item in plan["predicted"].items()) + "."]
	lines += ["", "## Open", ""] + [f"- `{item['id']}`: {item['reason']}" for item in report["unresolved_geometry"]]
	lines += ["", "## Promotion decision", "", report["promotion_decision"], ""]
	return "\n".join(lines)


# --- Generation ----------------------------------------------------------------------------------------
def _expected() -> tuple[tuple[Path, bytes], ...]:
	definition = build()
	report = build_spatial_report(definition)
	return (
		(DEFINITION_PATH, canonical_bytes(definition)),
		(SPATIAL_REPORT_PATH, canonical_bytes(report)),
		(SPATIAL_REPORT_MARKDOWN_PATH, render_spatial_report(report).encode("utf-8")),
		(KNOWLEDGE_PATH, KNOWLEDGE_SEED_PATH.read_bytes()),
	)


def generate() -> Path:
	for path, content in _expected():
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(content)
	AUTHOR_READY_PATH.unlink(missing_ok=True)
	return DEFINITION_PATH


def check() -> None:
	if AUTHOR_READY_PATH.exists():
		raise RuntimeError(f"Stale author-ready Star Wars Trilogy artifact: {AUTHOR_READY_PATH}")
	for path, content in _expected():
		if not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"Star Wars Trilogy deterministic artifact drift: {path}")
	print("Star Wars Trilogy definition, knowledge note and spatial report match the deterministic curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator and its generated artifacts")
	mode.add_argument("--regenerate", action="store_true", help="Write the definition, knowledge note and spatial report")
	mode.add_argument("--write-extraction-manifest", action="store_true", help="Write the retained full-file VPX extraction manifest")
	mode.add_argument("--verify-extraction", action="store_true", help="Verify the retained extraction against its pinned manifest identity")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		print(f"Star Wars Trilogy extraction manifest written: {write_extraction_manifest(source_root)}")
	elif args.verify_extraction:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		verify_extraction_manifest(source_root)
		print("Star Wars Trilogy retained extraction matches its pinned manifest identity.")
	elif args.check:
		check()
	else:
		print(f"Wrote {generate()}")


if __name__ == "__main__":
	main()
