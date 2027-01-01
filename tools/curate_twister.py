"""Curate the physical Sega Twister (1996) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and takes the placements from ``twister_register.py``, which computes them from committed
seeds. Regeneration therefore reproduces the canonical artifact byte for byte without the external evidence roots.
``--check`` refuses drift, and ``--regenerate`` is the only path that writes the definition, its knowledge note and
its spatial report.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
	sys.path.insert(0, str(ROOT / "src"))
if str(ROOT / "tools") not in sys.path:
	sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes, write_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402
import twister_register as register  # noqa: E402
import twister_runtime_evidence as runtime  # noqa: E402


MACHINE_ID = "sega.twister.1996"
NAME = "Twister"
SLUG = "twister-1996"
DEFINITION_PATH = ROOT / f"machines/author-ready/sega/{SLUG}.json"
STALE_PARTIAL_PATH = ROOT / f"machines/partial/sega/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/sega/{SLUG}.md"
KNOWLEDGE_SEED_PATH = ROOT / f"tools/seeds/sega/{SLUG}.md"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/sega/{SLUG}.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / f"reports/spatial/sega/{SLUG}.md"
RUNTIME_EVIDENCE_PATH = f"evidence/runtime/whitestar/{SLUG}-service-tests-and-gameplay.json"
RUNTIME_404_PATH = f"evidence/runtime/whitestar/{SLUG}-4-04-flippers.json"
RUNTIME_300_PATH = f"evidence/runtime/whitestar/{SLUG}-3-00-flippers.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_IPDB_SOURCE = "ipdb.3976.twister"
IDENTITY_OPDB_SOURCE = "opdb.grwbv.twister"
MANUAL_SOURCE = register.MANUAL_SOURCE
CARDS_SOURCE = "cards.sega.twister.1996"
RULE_SHEET_SOURCE = "rule-sheet.twister.1996-10-26"
TABLE_SOURCE = register.TABLE_SOURCE
SCRIPT_SOURCE = TABLE_SOURCE.replace("vpx-table.", "vpx-script.")
EXTRACTION_SOURCE = TABLE_SOURCE.replace("vpx-table.", "vpx-extraction.")
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.twister.service-tests-and-gameplay"
# PinMAME set -> (version, evidence source, evidence document, ROM source, SHA-256 of the archive)
OTHER_VERSIONS = {
	"twst_404": ("4.04", "runtime.twister.4-04", RUNTIME_404_PATH, "rom.sega.twister.4-04", "efc01607029062f6d2a7ee76c99447a7c4b0103e1f5ce8beeb2d3ea50a5a99a4"),
	"twst_300": ("3.00", "runtime.twister.3-00", RUNTIME_300_PATH, "rom.sega.twister.3-00", "15c01946da69f1a8b2d5d5baf8a60c4b4bb8dda4601d29e067fa965136a6c78e"),
}
ROM_SOURCE = "rom.sega.twister.4-05"

RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "a862efc5f3d779ea91f42467a5cbd2a372f54f49734495efc3b5bf6d1b96b3af"

PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2100.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2100"
TABLE_NAME = "Twister (1996).vpx"
TABLE_SHA256 = "cb20ff753b5eedfd27890eb66c00573600d321a6cd7287d1c368aa9a79c5d55f"
SCRIPT_SHA256 = "4f1d8ba120fde6383e7714cae46271da2d215cfa0d11e531c9eada1bd21293bf"
# files, bytes and manifest SHA-256 of the extracted table
EXTRACTION = (611, 53506141, "140f36437a787867a07557734917b5d29ea43defd60d1bbedc40adf1366f5201")

MANUAL_SHA256 = "d89a6870351e55852338fbc4ce614a447185bdf92e6e18348bd0080acc015506"
MANUAL_ORIGINAL_NAME = "Sega_1996_Twister_English_Manual_with_paginated_schematics.pdf"
CARDS_SHA256 = "26d404ccbff3dced103c33c3bc87300c0619f20ec86f4ea84d2c9aa2dccb0dbf"
CARDS_ORIGINAL_NAME = "Sega_Twister_755_5079_XX.pdf"
RULE_SHEET_SHA256 = "ec2bd5b84e108a2339f43a783d5f66095cf9fd56be047236a957af9586c5ecb4"
IPDB_FILES = "https://www.ipdb.org/files/3976/"
IPDB_CAPTURE_SHA256 = "2373a1d4fd73109bb1a1ee8bdd228c6a11e59d4023fe6660b031fe9e9686b260"
VPM_SEGA_SHA256 = "d6e508aac5163fc6d93155e630a1ef5e9c57c3ef3416ada8930dca046daf4924"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
EXCERPT_ROOT = ROOT / f"evidence/excerpts/{MACHINE_ID}"
EXCERPT_CREDIT = "curator, read from the rendered page"

SWITCH_GROUP = "pinmame.input.switch"
DIP_GROUP = "pinmame.input.dip"
SOLENOID_GROUP = "pinmame.output.solenoid"
LAMP_GROUP = "pinmame.output.lamp"
GI_GROUP = "pinmame.output.gi"
CPU_BOARD = "Whitestar CPU/Sound board"
IO_BOARD = "Whitestar I/O Power Driver board"
MAGNET_BOARD = "Magnet Processor/Driver Board 520-5143-00"


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


# --- Drivers -----------------------------------------------------------------------------------------
_SHARED = "segames.c gives every driver the same hardware record with the magnet processor board 520-5143-00, so routing, lamp columns, display and boards are identical."
_RUN = " se.c watches the ROM's flipper-enable byte for twst_405 alone, so public 15 stays 0 here. A harness run shows the same serve, flipper addresses and tilt as with twst_405."
DRIVER_NOTES = {
	"twst_405": f"CPU 4.05 with the display ROM 4.00. {_SHARED} se.c watches the ROM's flipper-enable byte for this driver alone, so it publishes the game-on state at public 15. It is the version the retained table loads.",
	"twst_404": f"CPU 4.04 with the display ROM 4.00. {_SHARED}{_RUN}",
	"twst_300": f"CPU 3.00 with the display ROM 3.01. {_SHARED}{_RUN}",
}


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, grid text, location line, part cell, switch type, availability, roles, pulse)
MICRO, LEAF, OPTO, BUTTON = "microswitch", "leaf", "opto", "button"
_WIRE, _SPIN, _ROLLER, _POP, _MODULE, _WIDE, _NARROW = "500-5707-00", "180-5010-04", "180-5119-00", "180-5015-03", "500-6075-01", "515-6027-00", "515-5967-00"
_MEMBRANE = "181-5001-00"
_BELOW, _ABOVE, _ASSEMBLY, _TROUGH, _DOOR, _BOARD = "below the playfield", "above the playfield", "on its assembly", "on the floor of the trough below the board", "on the coin door", "on the magnet processor board"
_NO_PART = "no part number"
SWITCHES: dict[int, tuple[str, str, str, str, str, str, tuple[str, ...], bool]] = {
	2: ("4th Coin Slot", "4TH COIN SLOT", _DOOR, _NO_PART, "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT (FUTURE)", _DOOR, _NO_PART, "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT (FUTURE)", _DOOR, _NO_PART, "other", "optional", ("cabinet.coin.fifth",), True),
	9: ("Drop Target", "DROP TARGET", _ASSEMBLY, "180-5158-00", MICRO, "used", (), False),
	10: ("5-Ball Trough 1 (Left)", "5-BALL TROUGH #1 (LEFT)", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	11: ("5-Ball Trough 2", "5-BALL TROUGH #2", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	12: ("5-Ball Trough 3", "5-BALL TROUGH #3", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	13: ("5-Ball Trough 4", "5-BALL TROUGH #4", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	14: ("5-Ball Trough 5 (Right)", "5-BALL TROUGH #5 (RIGHT)", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	15: ("5-Ball Trough VUK Opto", "5-BALL TROUGH VUK OPTO", _ASSEMBLY, "TRANS 520-5124-00, REC 520-5125-00", OPTO, "used", ("ball.position",), False),
	16: ("Shooter Lane", "SHOOTER LANE", _BELOW, "180-5157-00", MICRO, "used", ("ball.position",), False),
	17: ("Left Top Lane", "LEFT TOP LANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	18: ("Middle Top Lane", "MIDDLE TOP LANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	19: ("Right Top Lane", "RIGHT TOP LANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	20: ("Left Spinner", "LEFT SPINNER", _ABOVE, _SPIN, MICRO, "used", ("ball.path",), True),
	21: ("Left Orbit", "LEFT ORBIT", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	22: ("Right Spinner", "RIGHT SPINNER", _ABOVE, _SPIN, MICRO, "used", ("ball.path",), True),
	23: ("Right Orbit", "RIGHT ORBIT", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	24: ("Ramp Enter", "RIGHT RAMP ENTER", "on the plastic ramp", "180-5090-00", MICRO, "used", ("ball.path",), True),
	25: ("Disc Magnet Ball Sense", "DISC MAGNET-Q2 MAG. BD.", _BOARD, "transistor Q2", "other", "used", ("ball.position",), False),
	26: ("West Stand-Up", "WEST STAND-UP", _BELOW, _WIDE, LEAF, "used", (), True),
	27: ("Northwest Stand-Up", "NW STAND-UP", _BELOW, _WIDE, LEAF, "used", (), True),
	28: ("North Stand-Up", "NORTH STAND-UP", _BELOW, _NARROW, LEAF, "used", (), True),
	29: ("Northeast Stand-Up", "NE STAND-UP", _BELOW, _NARROW, LEAF, "used", (), True),
	30: ("East Stand-Up", "EAST STAND-UP", _BELOW, _WIDE, LEAF, "used", (), True),
	31: ("Southeast Stand-Up", "SE STAND-UP", _BELOW, _WIDE, LEAF, "used", (), True),
	32: ("Diverter Magnet Ball Sense", "DIVERTER MAGNET-Q1 M. BD.", _BOARD, "transistor Q1", "other", "used", ("ball.position",), False),
	33: ("TWI 3-Bank T", "3-BANK S-U ( T ) WI", _BELOW, _MODULE, LEAF, "used", (), True),
	34: ("TWI 3-Bank W", "3-BANK S-U T ( W ) I", _BELOW, _MODULE, LEAF, "used", (), True),
	35: ("TWI 3-Bank I", "3-BANK S-U TW ( I )", _BELOW, _MODULE, LEAF, "used", (), True),
	36: ("Top S Stand-Up", "S-U TOP TWI ( S ) TER", _BELOW, _MODULE, LEAF, "used", (), True),
	37: ("TER 3-Bank T", "3-BANK S-U ( T ) ER", _BELOW, _MODULE, LEAF, "used", (), True),
	38: ("TER 3-Bank E", "3-BANK S-U T ( E ) R", _BELOW, _MODULE, LEAF, "used", (), True),
	39: ("TER 3-Bank R", "3-BANK S-U TE ( R )", _BELOW, _MODULE, LEAF, "used", (), True),
	40: ("Ramp Exit", "RIGHT RAMP EXIT", "on the plastic ramp", "180-5087-00", MICRO, "used", ("ball.path",), True),
	41: ("5-Ball Lock 1 (Bottom)", "5-BALL LOCK #1 (BOTTOM)", _TROUGH, _MEMBRANE, "other", "used", ("ball.position",), False),
	42: ("5-Ball Lock 2", "5-BALL LOCK #2", _TROUGH, _MEMBRANE, "other", "used", ("ball.position",), False),
	43: ("5-Ball Lock 3", "5-BALL LOCK #3", _TROUGH, _MEMBRANE, "other", "used", ("ball.position",), False),
	44: ("5-Ball Lock 4", "5-BALL LOCK #4", _TROUGH, _MEMBRANE, "other", "used", ("ball.position",), False),
	45: ("5-Ball Lock VUK", "5-BALL LOCK VUK", _ASSEMBLY, "180-5116-00", MICRO, "used", ("ball.position",), False),
	49: ("Left Turbo Bumper", "LEFT TURBO BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	50: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	51: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	54: ("Start Button", "START BUTTON", "on the cabinet", "500-6090-02", BUTTON, "used", ("cabinet.start",), False),
	55: ("Slam Tilt", "SLAM TILT", _DOOR, "180-5022-00", "tilt", "used", ("cabinet.slam-tilt",), True),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "inside the cabinet", "HANGER WIRE 535-5319-00, CONTACT WIRE 535-7563-01", "tilt", "used", ("cabinet.tilt",), True),
	57: ("Left Outlane", "LEFT OUTLANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	58: ("Left Return Lane", "LEFT RETURN LANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	59: ("Left Slingshot", "LEFT SLINGSHOT", _ASSEMBLY, "180-5054-00", LEAF, "used", (), True),
	60: ("Right Outlane", "RIGHT OUTLANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	61: ("Right Return Lane", "RIGHT RETURN LANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", _ASSEMBLY, "180-5054-00", LEAF, "used", (), True),
}
UNUSED_SWITCHES = (1, 8, 46, 47, 48, 52, 53, 63, 64)
# The names that the ROM's Switch Test shows in other words than the matrix.
SWITCH_TEST_NAMES = {3: "6TH COIN SLOT", 7: "5TH COIN SLOT"}
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]
_SENSE = "No contact: the board measures the magnet's own coil, and its transistor pulls the matrix cell while a ball is over the magnet. Public 1 is a ball there. The switch location drawing puts the number at the board; the ball is sensed at the magnet."
_MAP_SWAP = "The switch location drawing prints 60 at the right slingshot and 62 in the right outlane; the grid, the switch list and the Switch Test agree on this one."
_LETTER = lambda bank: f"One of three targets in a row with the letters {bank}."
SWITCH_NOTES = {
	2: "By the cabinet wiring page a European coin door has this switch; the switch list gives no part number.",
	3: "Wired for a future coin slot; no switch is fitted.", 7: "Wired for a future coin slot; no switch is fitted.",
	9: "Public 1 is a target that is down and uncovers the hole of the ball lock.",
	14: "The ball at the right end rests here against the cam of the lock-ball coil Q17.",
	15: "The beam crosses the up-kicker position behind the lock-ball cam. Public 1 is a ball in the beam.",
	16: "The ball rests here for the plunger or the auto launch.",
	20: "The switch location drawing labels the spinner 21, the number of the rollover behind it.",
	24: "The gate under the sensor ball at the mouth of the ramp. It is the game's only ramp, which manual and ROM call the right one.",
	40: "A wire gate at the end of the ramp, where its wire ramp begins.",
	25: _SENSE, 32: _SENSE,
	26: "A wide white target, one of the six compass targets.", 27: "A wide white target, one of the six compass targets.",
	28: "A narrow white target left of the ramp, one of the six compass targets.", 29: "A narrow white target right of the ramp, one of the six compass targets.",
	30: "A wide white target, one of the six compass targets.", 31: "A wide white target, one of the six compass targets.",
	**{n: _LETTER("T-W-I") for n in (33, 34, 35)}, 36: "A single target at the top with the letter S.", **{n: _LETTER("T-E-R") for n in (37, 38, 39)},
	41: "One of four contacts of a membrane pad. The first locked ball rests on the up-kicker (45), and the second one here beside it. The switch location drawing prints the numbers 41 to 44 in the reverse order; the lock runs settle it.",
	42: "One of four contacts of a membrane pad. The third locked ball rests here.", 43: "One of four contacts of a membrane pad. The fourth locked ball rests here.",
	44: "One of four contacts of a membrane pad, the one next to the entrance. The fifth locked ball rests here.",
	45: "Under the ball that rests on the super up-kicker in the canister. The first locked ball rolls down to it.",
	54: "With credits, it starts a game or adds a player.", 60: _MAP_SWAP, 62: _MAP_SWAP,
}
_LINES = lambda first: f"its trigger holds it (lines {first}-{first + 1})"
_LOCK = "cvpmBallStack bsLock (InitSw 0, 45, 41, 42, 43, 44, line 227)"
SWITCH_SCRIPT = {
	9: "cvpmDropTarget (line 232)", **{n: "cvpmBallStack bsTrough (InitSw 0, 14, 13, 12, 11, 10, line 218)" for n in (10, 11, 12, 13, 14)}, 15: "the saucer bsTrough2 (line 224)", 16: "the impulse plunger (line 283)",
	17: _LINES(301), 18: _LINES(303), 19: _LINES(305), 21: _LINES(307), 23: _LINES(309), 57: _LINES(311), 58: _LINES(313), 61: _LINES(315),
	60: "the table has the numbers of outlane and slingshot crossed: its slingshot wall pulses 60 (line 760)", 62: "the table has the numbers of outlane and slingshot crossed: the trigger of its right outlane holds 62 (lines 317-318)",
	**{n: f"its {'spinner' if n in (20, 22) else 'trigger' if n in (24, 40) else 'target'} pulses it (line {line})" for n, line in ((20, 321), (22, 322), (24, 325), (40, 326), (26, 329), (27, 330), (30, 331), (31, 332), (28, 335), (29, 336), (33, 350), (34, 352), (35, 354), (36, 357), (37, 362), (38, 364), (39, 366))},
	25: "the trigger of the disc's magnet holds it (lines 449 and 456)", 32: "the trigger of the diverter magnet holds it (lines 476 and 482)",
	**{n: _LOCK for n in (41, 42, 43, 44, 45)}, 49: "Bumper1 pulses it (line 376), which is the right bumper of the table, so 49 and 51 are crossed", 50: "Bumper2 pulses it (line 377)", 51: "Bumper3 pulses it (line 378), which is the left bumper of the table, so 49 and 51 are crossed",
	56: "vpmNudge.TiltSwitch (line 213)", 59: "its slingshot pulses it (line 778)",
}
_LETTER_HIT = "it lit its letter and flashed {}"
# What the ROM did when a run closed the switch.
GAMEPLAY_RESPONSE = {
	5: "each coin gave four pulses on the optional coin meter output (24)",
	9: "it ran the disc and the fan",
	15: "the ROM fired the trough up-kicker (1) about 0.3 s after it had closed", 16: "the ROM turned the disc and its magnet on with the ball of the first serve here and the game-on state rose; for a ball served after a lock the auto launch (2) fired by itself about 0.4 s after it had closed",
	17: "the three top lanes together advanced the bonus multiplier to 2X", 18: "as the first playfield switch of the ball it ended the skill shot and the disc magnet (34) fell", 19: "the three top lanes together advanced the bonus multiplier to 2X",
	21: "it energized the diverter magnet (33) for 2 s and the display gave the wind speed", 23: "right after the left orbit it advanced the sensor balls; as the first switch of an orbit it flashed 22, 23, 29 and 30",
	24: "the flash lamps 25 and 26 followed it", 40: "with the extra ball lit it awarded EXTRA BALL",
	25: "it filled the box of the ROM's disc magnet test and not the one of the diverter's", 32: "it filled the box of the ROM's diverter magnet test and not the one of the disc's",
	26: "the flash lamps 30 followed it", 27: "the flash lamps 30 followed it", 28: "the flash lamps 25 followed it", 29: "the flash lamps 25 followed it", 30: "the flash lamps 29 followed it", 31: "the flash lamps 29 followed it",
	**{n: _LETTER_HIT.format(32) for n in (33, 34, 35)}, 36: _LETTER_HIT.format(28), **{n: _LETTER_HIT.format(31) for n in (37, 38, 39)},
	41: "with 45 held it was taken as the second locked ball", 42: "with 45 and 41 held it started the three-ball multiball", 43: "with 45 and 44 held, which is no order a row of balls can take, it was not taken as a third ball", 44: "with 45 held and 41 open the ROM still counted it as the second ball, though no ball rests there then",
	45: "it was taken as the first locked ball: the ROM raised the drop target (3) and served the next ball",
	49: "it fired the left bumper (9) and flashed 28", 50: "it fired the bottom bumper (10) and flashed 28", 51: "it fired the right bumper (11) and flashed 28",
	54: "the lock-ball coil (17) fired within half a second", 56: "the second closure tilted the game and ended the game-on state (15); the flipper buttons were dead from then on",
	57: "it scored BLOWN AWAY", 58: "the flash lamps 30 followed it", 59: "it fired the left slingshot (12)", 61: "as the last compass point it lit the extra ball", 62: "it fired the right slingshot (13)",
}

# address -> (label, printed name, wire, connector, location, roles, switch type, normally closed, printed input)
DEDICATED = {
	-3: ("Coin Door Memory Protect", "Mem Protect Switch", "BLK-RED", "CN6-P12", "coin door", ("cabinet.memory-protect",), "microswitch", False, None),
	-2: ("Volume / Service Left (Red)", "Normal: Volume, In Test: Left, RED BUTTON", "GRY-BLU", "CN6-P8", "coin door", ("service.left",), "button", False, "DS-6"),
	-1: ("Service Credit / Service Right (Green)", "Normal: Service Credits, In Test: Right, GRN BUTTON", "GRY-VIO", "CN6-P9", "coin door", ("service.right",), "button", False, "DS-7"),
	0: ("Begin Test / Service Enter (Black)", "Normal: Begin Test, In Test: Enter, BLK BUTTON", "GRY-BLK", "CN6-P10", "coin door", ("service.enter",), "button", False, "DS-8"),
	81: ("Right Flipper End-of-Stroke", "RIGHT FLIPPER END-OF-STROKE (E.O.S)", "GRY-YEL", "CN6-P6", "playfield", ("flipper.lower.right.eos",), "leaf", True, "DS-4"),
	82: ("Right Flipper Button", "RIGHT FLIPPER BUTTON", "GRY-ORG", "CN6-P4", "cabinet", ("flipper.lower.right.button",), "button", False, "DS-3"),
	83: ("Left Flipper End-of-Stroke", "LEFT FLIPPER END-OF-STROKE (E.O.S)", "GRY-RED", "CN6-P3", "playfield", ("flipper.lower.left.eos",), "leaf", True, "DS-2"),
	84: ("Left Flipper Button", "LEFT FLIPPER BUTTON", "GRY-BRN", "CN6-P2", "cabinet", ("flipper.lower.left.button",), "button", False, "DS-1"),
}

# --- Solenoid data -----------------------------------------------------------------------------------
# Q number -> (label, printed name, kind, coil or bulb cell, power wire, power connection, voltage, control wire, control connection)
_POP_COIL, _BULB, _RELAY = "26-1200 / 090-5044-00", "#89 / 165-5000-89", "24V DC 10A DPDT"
_HV, _LV, _FLASH = ("YEL-VIO", "J10-P4/5", 50), ("BRN", "J7-P1", 20), ("ORG", "J6-P10", 20)
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", "24-940 / 090-5036-01", *_HV, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "23-800 / 090-5001-02", *_HV, "BRN-RED", "J8-P3"),
	3: ("Drop Target Reset", "DROP TARGET RESET", "coil", "23-800 / 090-5001-00", *_HV, "BRN-ORG", "J8-P4"),
	4: ("Drop Target Down", "DROP TARGET DOWN", "coil", "32-1800 / 090-5031-00", *_HV, "BRN-YEL", "J8-P5"),
	5: ("Fan Motor Relay", "FAN MOTOR RELAY", "relay", _RELAY, *_LV, "BRN-GRN", "J8-P6"),
	6: ("Disc Motor Relay", "DISC MOTOR RELAY", "relay", _RELAY, *_LV, "BRN-BLU", "J8-P7"),
	8: ("European Token Dispenser", "(EUROPEAN TOKEN DISPENSER)", "coil", "N/A", *_HV, "BRN-GRY", "J8-P9"),
	9: ("Left Turbo Bumper", "LEFT TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-BRN", "J9-P1"),
	10: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-RED", "J9-P2"),
	11: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-ORG", "J9-P4"),
	12: ("Left Slingshot", "LEFT SLINGSHOT", "coil", _POP_COIL, *_HV, "BLU-YEL", "J9-P5"),
	13: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", _POP_COIL, *_HV, "BLU-GRN", "J9-P6"),
	14: ("Super VUK", "SUPER VUK", "coil", "24-940 / 090-5036-01", *_HV, "BLU-BLK", "J9-P7"),
	15: ("Left Flipper", "LEFT FLIPPER", "coil", "22-900 / 090-5020-20", "BLU-YEL / RED-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8"),
	16: ("Right Flipper", "RIGHT FLIPPER", "coil", "22-1080 / 090-5032-00", "GRY-YEL / RED-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9"),
	17: ("Trough Lock Ball", "5-BALL TROUGH LOCK BALL", "coil", "24-940 / 090-5036-00", *_LV, "VIO-BRN", "J7-P2"),
	22: ("Top Left Flashers", "FLASH TOP-LEFT*2", "flasher", _BULB, *_FLASH, "VIO-BLU", "J7-P8"),
	23: ("Top Right Flasher", "FLASH TOP-RIGHT*1", "flasher", _BULB, *_FLASH, "VIO-BLK", "J7-P9"),
	24: ("Optional Coin Meter", "(OPTIONAL COIN METER)", "coil", "5v Meter (If Required)", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	25: ("Under Ramp Flashers", "FLASH UNDER RAMP*2", "flasher", _BULB, *_FLASH, "BLK-BRN", "J6-P1"),
	26: ("Jackpot and Ramp Flashers", "FLASH JACKPOT*1 RAMP*1", "flasher", _BULB, *_FLASH, "BLK-RED", "J6-P2"),
	27: ("Disc Flashers", "FLASH DISC*2", "flasher", _BULB, *_FLASH, "BLK-ORG", "J6-P3"),
	28: ("Pop Bumper Flashers", "FLASH POPS*3", "flasher", _BULB, *_FLASH, "BLK-YEL", "J6-P4"),
	29: ("Right Orbit and Right 2-Bank Flashers", "FLASH R ORBIT*1 R 2-BANK*1", "flasher", _BULB, *_FLASH, "BLK-GRN", "J6-P5"),
	30: ("Left Orbit and Left 2-Bank Flashers", "FLASH L ORBIT*1 L 2-BANK*1", "flasher", _BULB, *_FLASH, "BLK-BLU", "J6-P6"),
	31: ("Right 3-Bank Flasher", "FLASH R 3-BANK*1", "flasher", _BULB, *_FLASH, "BLK-VIO", "J6-P7"),
	32: ("Near VUK Flasher", "FLASH NEAR VUK*1", "flasher", _BULB, *_FLASH, "BLK-GRY", "J6-P8"),
}
# Q number -> control wire, shown by the ROM alone, of a transistor without a load
UNUSED_Q = {7: "BRN-VIO", 18: "VIO-RED", 19: "VIO-ORG", 20: "VIO-YEL", 21: "VIO-GRN"}
OPTIONAL_Q = {8: "cabinet.token-dispenser", 24: "cabinet.coin-meter"}
FLASHER_BULBS = {22: 2, 25: 2, 26: 2, 27: 2, 28: 3, 29: 2, 30: 2}
PUBLIC_BINDING = {15: 48, 16: 46}
_KICKS = "no callback; the {} kicks by itself"
SOLENOID_SCRIPT = {
	1: "bsTrough2.SolOut (line 68)", 2: "Auto_Plunger (line 69)", 3: "DropTarget.SolDropUp (line 70)", 4: "DropTarget.SolHit (line 71)", 5: "SolFan, a sound alone (line 72)", 6: "SolSpinWheelsMotor (line 73), which also turns on a strong magnet of the table's own",
	8: "a knocker sound (line 74), though this machine has no knocker there", 14: "bsLock.SolOut (line 75)", 17: "bsTrough.SolOut (line 76)",
	**{n: _KICKS.format("bumper object") for n in (9, 10, 11)}, **{n: _KICKS.format("slingshot wall") for n in (12, 13)},
	15: "SolLFlipper, a callback on sLLFlipper, public 48 (line 92)", 16: "SolRFlipper, a callback on sLRFlipper, public 46 (line 91)",
	22: "lamp 122 (line 77), two lights that stand elsewhere", 23: "lamp 123 (line 78), two lights that stand elsewhere", **{n: f"lamp {100 + n} (line {54 + n})" for n in (25, 26, 27, 28, 29, 30, 31, 32)},
}
SOLENOID_NOTES = {
	1: "Lifts the ball at opto 15 into the shooter lane.", 2: "Pulls an arm that strikes the ball in the shooter lane beside the plunger.",
	3: "Raises the target in front of the hole of the ball lock. The ROM fires it after a lock while 9 is closed.", 4: "A trip coil that lets the target fall and uncovers the lock. No gameplay run fired it.",
	5: "A relay board 520-5010-00 in the backbox that switches 24v AC to the motor of the fan on top of the backbox. In the runs the ROM turned it on for 0.8 s with each feature that ran the disc, about 0.15 s after the disc's relay.",
	6: "A relay board 520-5010-00 below the board that switches 24v AC to the motor of the Magna Disc. In the runs the ROM turned it on for 0.3 to 0.4 s with most scoring switches. The disc runs on after that. The chart prints the control wire BRN-VIO; the board's wiring page and the Single Coil Test have BRN-BLU.",
	8: "Fitted only with a token dispenser. The chart gives no coil. The service menu's FIRE KNOCKER pulsed it together with the auto launch (2).",
	14: "Throws the ball up through the canister onto its wire ramp, which leads to the middle of the Magna Disc.",
	17: "Turns a cam in the scoop above the trough's right end. Energized for a moment, it lets one ball through to the up-kicker and holds the next one back.",
	24: "Fitted only with the optional coin meter; the ROM gives it four pulses for each coin in the runs.",
	22: "One bulb at the rear, between the canister and the top lanes, and one at the left edge, each under a dome.", 23: "One bulb in the rear right corner, under a dome.",
	25: "Two bulbs below the board, each under a red insert below the ramp.", 26: "One bulb below the jackpot insert and one under the dome on the ramp, behind the sensor ball.", 27: "Two bulbs below the board at the left side of the Magna Disc, each under an insert.", 28: "Three bulbs below the board, each under an insert among the bumpers.",
	29: "One bulb below the insert in the right orbit and one under the dome over the targets 30 and 31.", 30: "One bulb below the insert in the left orbit and one under the dome over the targets 26 and 27.", 31: "One bulb under the dome over the targets T-E-R.", 32: "One bulb under a dome behind the targets T-W-I, near the lock.",
}
MAGNETS = {
	33: ("magnet.33-diverter", "Diverter Magnet", "MAGNET DIVERTER", 0, "WHT-BRN", "J2-P3", (
		"The magnet under the rear end of the orbit, right of the three top lanes. By the rule sheet it grabs a ball that runs round the orbit while WIND is lit or the super pops run, so the ball stays at the lanes and bumpers. "
		"In a run with the wind lit, the left orbit (21) made the ROM energize it for 2 s. Coil chart and magnet test place it at the top; PDF 97 alone says by the right outlane, where nothing is fitted. Table script: MagnetDiverter.MagnetOn (line 87)."
	)),
	34: ("magnet.34-magna-disc", "Magna Disc Magnet", "MAGNA DISC", 1, "BLUE", "J3-P1", (
		"The magnet fixed below the middle of the Magna Disc; the disc turns above it. The ROM energizes it with the ball in the shooter lane for the skill shot and switches it off at the first playfield switch. At the start of canister multiball it holds the balls that the super up-kicker throws onto the disc: "
		"in the run it rose 1.5 s after the last lock, 1.2 s before the first kick, and fell 1 s after the last ball had closed 25. Table script: MagnaDisc.MagnetOn (line 88)."
	)),
}


def switch_id(address: int) -> str:
	return f"switch.{address}-{slug(SWITCHES[address][0])}" if address in SWITCHES else f"switch.{address}-not-used"


def dedicated_id(address: int) -> str:
	return f"switch.{f'n{-address}' if address < 0 else address}-{slug(DEDICATED[address][0])}"


def q_id(number: int) -> str:
	return f"device.q{number}-{slug(Q_OUTPUTS[number][0])}" if number in Q_OUTPUTS else f"device.q{number}-not-used"


def provenance(status: str, *source_refs: str) -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(source_refs))}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance("validated", *source_refs)}


def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], notes: str, *, aliases: tuple[tuple[str, str], ...] = (), physical: dict[str, Any] | None = None, **extra: Any) -> dict[str, Any]:
	return {
		"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "availability": availability,
		"provenance": provenance("validated", *refs),
		"aliases": [{"namespace": namespace, "value": value} for namespace, value in aliases],
		"physical": {**(physical or {}), "notes": notes}, **extra,
	}


# --- Inputs ------------------------------------------------------------------------------------------
def _matrix_switch(address: int) -> dict[str, Any]:
	column, row = divmod(address - 1, 8)
	drive_wire, drive_connection = MATRIX_DRIVE[column]
	return_wire, return_connection, receiver = MATRIX_RETURN[row]
	common: dict[str, Any] = {
		"aliases": (("pinmame.switch", str(address)), ("manual.address", str(address))),
		"wiring": {
			"board": f"{CPU_BOARD} switch matrix", "drive_wire": drive_wire, "drive_connection": drive_connection, "return_wire": return_wire,
			"return_connection": return_connection, "return_component": f"column drive Q{column + 1}; row receiver {receiver}",
		},
	}
	if address in UNUSED_SWITCHES:
		notes = "The switch matrix grid prints this cell NOT USED, the ROM's Switch Test shows it so and the switch location page lists it as not used."
		return _device(
			switch_id(address), f"Not Used Matrix Position {address}", "switch", SWITCH_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
			notes, normally_closed=False, pulse=False, spatial=not_applicable("unused", MANUAL_SOURCE), **common,
		)
	label, printed, mounting, part, switch_type, availability, roles, pulse = SWITCHES[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type}
	if re.fullmatch(r"\d{3}-\d{4}-\d{2}", part):
		physical["assembly_part_number" if part.startswith(("500-", "515-")) else "part_number"] = part
	notes = f'Matrix column {column + 1}, row {row + 1}. Printed "{printed}", {mounting}, {part if part == _NO_PART or part.startswith("transistor") else f"part {part}"}. The ROM\'s Switch Test shows {f"the name {SWITCH_TEST_NAMES[address]}" if address in SWITCH_TEST_NAMES else "this name"} and these wires.'
	if address in (59, 62):
		physical["quantity"] = 2
		notes += " Two blade switches in parallel."
	if address in SWITCH_NOTES:
		notes += f" {SWITCH_NOTES[address]}"
	if address in SWITCH_SCRIPT:
		notes += f" Table script: {SWITCH_SCRIPT[address]}."
		refs += (SCRIPT_SOURCE,)
	if address in GAMEPLAY_RESPONSE:
		notes += f" In the harness runs {GAMEPLAY_RESPONSE[address]}."
	if address in (25, 32):
		physical["assembly_part_number"] = "520-5143-00"
	if address in (4, 5, 6, 54, 55, 56):
		refs += (VPM_LIBRARY_SOURCE,)
	extra: dict[str, Any] = {"normally_closed": False, "pulse": pulse, **common}
	if roles:
		extra["roles"] = list(roles)
	if address in (10, 11, 12, 13, 14):
		extra["initial_active"] = True
	if any(role.startswith("cabinet.") for role in roles):
		physical["location"] = "coin door" if mounting == _DOOR else "cabinet"
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	return _device(switch_id(address), label, "switch", SWITCH_GROUP, address, availability, refs, notes, physical=physical, **extra)


def _dedicated(address: int) -> dict[str, Any]:
	label, printed, wire, connector, location, roles, switch_type, normally_closed, printed_input = DEDICATED[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type, "location": location}
	extra: dict[str, Any] = {"normally_closed": normally_closed, "pulse": False, "roles": list(roles)}
	wiring = {"board": f"{CPU_BOARD} dedicated-switch input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "J16-P10 (I/O power driver board)" if address in (81, 83) else "CN7-P10", "return_component": "U206"}
	aliases = [("pinmame.switch", str(address))] + ([("manual.address", printed_input)] if printed_input else [])
	notes = f'Printed "{printed}".'
	if address == -3:
		wiring = {"board": f"{CPU_BOARD} memory-protect input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "CN7-P10"}
		physical["part_number"] = "180-5000-00"
		notes += " While public -3 is 1 se.c blocks writes to the protected memory; the closed coin door holds it at 1."
		extra["initial_active"] = True
	elif address in (81, 83):
		physical["part_number"] = "180-5149-00"
		side, output = ("right", 46) if address == 81 else ("left", 48)
		notes += (
			f" On the {side} flipper. The physical contact rests closed and opens about 1/16\" when the flipper is energized; if a ball forces the bat back, the CPU "
			f"repeats the 40 ms pulse. Hosts should not drive this address: FLIP_SOL(FLIP_L) makes PinMAME overwrite public {address} from flipper output {output}, publishing 1 while the bat is up. "
			"In a harness run, writing it moved no flipper."
		)
		refs += (RUNTIME_SOURCE,)
	elif address in (82, 84):
		physical["part_number"] = "180-5122-00"
		other = {82: "45 and 46, the right flipper", 84: "47 and 48, the left flipper"}[address]
		notes += f" Public 1 is a pressed button. In the harness runs holding it during a game drove public {other}; after a tilt nothing."
		refs += (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)
	else:
		notes += " Public 1 is a pressed button. The service-test runs navigated the Portals menu with it."
		refs += (RUNTIME_SOURCE,)
	if address != -3:
		notes += " The matrix page prints CN6-P1 as the ground of all dedicated inputs; "
		notes += "the flipper circuit page draws this switch's black wire to J16-P10." if address in (81, 83) else "the cabinet wiring page returns this button to CN7-P10."
	if address not in (81, 83):
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	return _device(dedicated_id(address), label, "switch", SWITCH_GROUP, address, "used", refs, notes, aliases=tuple(aliases), physical=physical, wiring=wiring, **extra)


def input_devices() -> list[dict[str, Any]]:
	items = [_dedicated(address) for address in (-3, -2, -1, 0)]
	items += [_matrix_switch(address) for address in range(1, 65)]
	items += [_dedicated(address) for address in (81, 82, 83, 84)]
	items += [_device(
		f"switch.{address}-flipper-column-hole", f"Unused Flipper-Column Input {address}", "switch", SWITCH_GROUP, address, "unused", (CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
		"dedswitch_r reads only public 81-84 and 88 of the flipper column, and the ROM's Dedicated Switch Test shows nothing for it.", aliases=(("pinmame.switch", str(address)),), normally_closed=False, pulse=False,
		spatial=not_applicable("unused", CORE_SOURCE),
	) for address in (85, 86, 87)]
	items.append(_device(
		"switch.88-not-used", "Not Used Dedicated Input DS-5", "switch", SWITCH_GROUP, 88, "unused", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
		"The matrix page prints dedicated input 5 NOT USED and so does the ROM's Dedicated Switch Test. The game has two flippers, each on its own button, and holding 88 in a game moved nothing.",
		aliases=(("pinmame.switch", "88"), ("manual.address", "DS-5")), normally_closed=False, pulse=False, spatial=not_applicable("unused", MANUAL_SOURCE),
	))
	items += [_device(
		f"switch.dip-{number}", f"Country Selector DIP Bit {number}" if number <= 5 else f"Unused DIP Bit {number}", "dip_switch", DIP_GROUP, number,
		"used" if number <= 5 else "unused", (CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE),
		"Part of the country code; sega.vbs lists the values, USA being 0x00." if number <= 5 else "Above the country selector's bits; nothing reads it.",
		aliases=(("pinmame.dip", str(number)),), physical={"switch_type": "dip", "location": CPU_BOARD}, spatial=not_applicable("dip_switch", CORE_SOURCE),
	) for number in range(1, 9)]
	return items


# --- Outputs -----------------------------------------------------------------------------------------
def runtime_coil_name(number: int) -> str:
	"""The name that the ROM's Single Coil Test shows where it differs from the coil chart's."""
	return {24: "NOT USED"}.get(number, Q_OUTPUTS[number][1].strip("()"))


def _q_output(number: int) -> dict[str, Any]:
	address = PUBLIC_BINDING.get(number, number)
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	aliases = (("pinmame.solenoid", str(address)), ("manual.address", f"Q{number}"))
	if number in UNUSED_Q:
		notes = f"The coil chart prints this transistor NOT USED / SPARE, without coil or wires, and the Single Coil Test calls it NOT USED. That test alone shows a control wire, {UNUSED_Q[number]}."
		return _device(q_id(number), f"Not Used Driver Q{number}", "coil", SOLENOID_GROUP, address, "unused", refs, notes, aliases=aliases, spatial=not_applicable("unused", MANUAL_SOURCE))
	label, printed, kind, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	physical: dict[str, Any] = {"part_number": part.split(" / ")[-1]} if " / " in part else {}
	if kind == "flasher":
		physical["quantity"] = FLASHER_BULBS.get(number, 1)
	if kind == "relay":
		physical["assembly_part_number"] = "520-5010-00"
	notes = f'Coil chart row #{f"F{number - 24}" if number > 24 else number} "{printed}", {part}. Step {number} of the ROM\'s Single Coil Test {"shows" if number in PUBLIC_BINDING else f"fires public {address} under"} the name {runtime_coil_name(number)}{" but moves no output" if number in PUBLIC_BINDING else ""}.'
	if number in SOLENOID_NOTES:
		notes += f" {SOLENOID_NOTES[number]}"
	if number in PUBLIC_BINDING:
		side = "left" if number == 15 else "right"
		notes += (
			f" se.c masks Q{number} off public {number} and publishes it as the {side} flipper: public {address} is the coil to bind and "
			f"{address - 1} is its drive state, not a second winding. The CPU applies 40 ms, then 1 ms every 12 ms while the button is held. "
			"The circuit page gives the wires behind the fuses as BLU/YEL for the left coil and GRY/YEL for the right one; the Single Coil Test shows them the other way round."
		)
	if kind == "relay":
		notes += " The chart supplies its coil with 20v over BRN; the Single Coil Test shows YEL-VIO."
	if number in SOLENOID_SCRIPT:
		notes += f" Table script: {SOLENOID_SCRIPT[number]}."
		refs += (SCRIPT_SOURCE,)
	extra: dict[str, Any] = {}
	if number == 5:
		extra = {"roles": ["cabinet.topper-fan"], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)}
		physical["location"] = "backbox"
	if number in OPTIONAL_Q:
		extra = {"roles": [OPTIONAL_Q[number]], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)}
		physical["location"] = "cabinet"
	return _device(
		q_id(number), label, kind, SOLENOID_GROUP, address, "optional" if number in OPTIONAL_Q else "used", refs, notes, physical=physical, aliases=aliases,
		wiring={
			"board": IO_BOARD, "driver_transistor": f"Q{number}", "control_wire": control_wire, "control_connection": control_connection, "power_wire": power_wire,
			"power_connection": power_connection, "nominal_voltage_v": voltage, "voltage_type": "dc",
		}, **extra,
	)


def _virtual(address: int, name: str, label: str, availability: str, notes: str, *refs: str) -> dict[str, Any]:
	return _device(
		f"virtual.{address}-{name}", label, "virtual", SOLENOID_GROUP, address, availability, (CORE_SOURCE, CONTROLLER_SOURCE, *refs), notes,
		aliases=(("pinmame.solenoid", str(address)),), spatial=not_applicable("virtual", CORE_SOURCE),
	)


def solenoid_outputs() -> list[dict[str, Any]]:
	items = [_q_output(number) for number in range(1, 33)]
	items.append(_virtual(15, "game-on", "Game-On State (Fast Flip)", "used", (
		"PinMAME's own state, not transistor Q15: se.c sets it while the ROM's flipper-enable byte is non-zero. It watches twst_405 alone: in its runs the state rose with the ball in the shooter lane and fell on a tilt. In the runs of twst_404 and twst_300 it stayed 0."
	), VPM_LIBRARY_SOURCE, RUNTIME_SOURCE, *(item[1] for item in OTHER_VERSIONS.values())))
	items.append(_virtual(16, "remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "unused", "se.c moves transistor Q16 to 45/46 and nothing else drives 16."))
	for address, side, number in ((45, "Right", 16), (47, "Left", 15)):
		items.append(_virtual(address, f"{side.lower()}-flipper-drive-state", f"{side} Flipper Drive State", "used", (
			f"The accumulated drive of transistor Q{number}. It rises and falls with public {address + 1}, where the one {side.lower()} flipper coil is bound."
		), RUNTIME_SOURCE))
	for address, (identifier, label, printed, bit, wire, connection, notes) in MAGNETS.items():
		items.append(_device(
			identifier, label, "magnet", SOLENOID_GROUP, address, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE, RULE_SHEET_SOURCE),
			f'Coil chart, Aux. Data Line, "{printed}", 22-600 / 090-5042-01, not part of the coil test. Bit {bit} of the auxiliary latch enables it through the {MAGNET_BOARD}, whose processor drives the coil at full power or in pulses between which it senses a ball. {notes}',
			aliases=(("pinmame.solenoid", str(address)),), physical={"part_number": "090-5042-01"},
			wiring={"board": MAGNET_BOARD, "control_wire": wire, "control_connection": connection, "power_wire": "VIO-YEL", "power_connection": "J10-P3 to J1-P1/2", "nominal_voltage_v": 50, "voltage_type": "dc"},
		))
	for address in (*range(35, 45), 49, 50):
		items.append(_virtual(address, "reserved", f"Reserved Address {address}", "unused", (
			"PinMAME hands the low bits of the auxiliary latch to 33-36, but the wiring page leads only OUTPUT 0 and OUTPUT 1 to the magnet board. No run moved this one. With physical outputs enabled PinMAME writes the strobe ASTB, a reset of that board, to 35." if address in (35, 36)
			else "PinMAME's simulated ball shooter; this machine's auto launch is public 2." if address == 49 else "Nothing in se.c drives this address for these drivers."
		), *((MANUAL_SOURCE, RUNTIME_SOURCE) if address in (35, 36) else ())))
	return sorted(items, key=lambda item: item["binding"]["device"])


# --- Lamp data ---------------------------------------------------------------------------------------
# address -> (label, printed name)
LAMPS: dict[int, tuple[str, str]] = {
	1: ("Drive Again", "DRIVE AGAIN"), 2: ("Blown Away Left", "BLOWN AWAY (LEFT)"), 3: ("Blown Away Right", "BLOWN AWAY (RIGHT)"), 4: ("Ramp Enter Green LED", "RAMP ENTER -GREEN LED"), 5: ("Ramp Enter Red LED", "RAMP ENTER -RED LED"),
	6: ("Cow", "COW"), 9: ("Jackpot", "JACKPOT"), 17: ("Lock 1", "LOCK 1"), 18: ("Lock 2", "LOCK 2"), 19: ("Multiball Ready", "MULTIBALL READY"), 20: ("Lock 3", "LOCK 3"), 21: ("Lock 4", "LOCK 4"),
	22: ("Left Top Lane", "LEFT TOP LANE"), 23: ("Middle Top Lane", "MIDDLE TOP LANE"), 24: ("Right Top Lane", "RIGHT TOP LANE"),
	25: ("Left Return Lane", "LEFT RETURN LANE"), 26: ("West Stand-Up", "WEST STAND-UP"), 27: ("Northwest Stand-Up", "NW STAND-UP"), 28: ("North Stand-Up", "NORTH STAND-UP"), 29: ("Northeast Stand-Up", "NE STAND-UP"),
	30: ("East Stand-Up", "EAST STAND-UP"), 31: ("Southeast Stand-Up", "SE STAND-UP"), 32: ("Right Return Lane", "RIGHT RETURN LANE"), **{32 + n: (f"Tornado {n}", f"TORNADO {n}") for n in range(1, 9)},
	41: ("Super Lock", "SUPER LOCK"), 42: ("Debris Left", "DEBRIS (LEFT)"), 43: ("Wind Left", "WIND (LEFT)"), **{43 + n: (f"Ramp {n}", f"RAMP {n}") for n in range(1, 6)},
	49: ("Super Pops", "SUPER POPS"), 50: ("Damage Right", "DAMAGE (RIGHT)"), 51: ("Wind Right", "WIND (RIGHT)"), 57: ("Left Turbo Bumper", "LEFT TURBO BUMPER"), 58: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER"), 59: ("Right Turbo Bumper", "RIGHT TURBO BUMPER"),
	60: ("Debris Center", "DEBRIS (CENTER)"), 61: ("Chase", "CHASE"), 62: ("Damage Center", "DAMAGE (CENTER)"), 63: ("2X Scoring", "2X SCORING"), 64: ("Skill Shot X2", "SKILL SHOT X2"),
	65: ("Twister T 1", "( T ) WISTER"), 66: ("Twister W", "T ( W ) ISTER"), 67: ("Twister I", "TW ( I ) STER"), 68: ("Twister S", "TWI ( S ) TER"), 69: ("Twister T 2", "TWIS ( T ) ER"), 70: ("Twister E", "TWIST ( E ) R"), 71: ("Twister R", "TWISTE ( R )"),
	72: ("Lock Arrow", "LOCK (ARROW)"),
}
# The cells that print a #44 bulb; 4 and 5 print none, every other lamp is a #555.
BAYONET_LAMPS = (1, 2, 3, 22, 23, 24, 25, 26, 32, 64)
LED_LAMPS = {4: ("165-5032-04", "green"), 5: ("165-5032-02", "red")}
CANISTER_LAMPS = (17, 18, 19, 20, 21)
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U10"), ("YEL-RED", "J13-P8", "U11"), ("YEL-ORG", "J13-P7", "U12"), ("YEL-BLK", "J13-P6", "U13"), ("YEL-GRN", "J13-P5", "U14"), ("YEL-BLU", "J13-P4", "U15"), ("YEL-VIO", "J13-P3", "U16"), ("YEL-GRY", "J13-P1", "U17")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), ("RED", "J12-P11")]
_COVER = "In the lid of the ball lock canister, under a {} rubber cover. From left to right the lid holds 17, 18, 19, 20 and 21."
LAMP_NOTES = {
	**{n: f"A large {color} LED on board 520-5144-00 in the sensor ball over the ramp's entrance (PDF 94)." for n, (_, color) in LED_LAMPS.items()},
	5: "A large red LED on board 520-5144-00 in the sensor ball over the ramp's entrance (PDF 94). Lit, it offers the extra ball at the ramp.",
	**{n: _COVER.format("green" if n == 19 else "yellow") for n in CANISTER_LAMPS}, **{n: "In the bumper, under its red cap." for n in (57, 58, 59)},
}


def lamp_id(address: int) -> str:
	return f"lamp.{address}-{slug(LAMPS[address][0])}" if address in LAMPS else f"lamp.{address}-not-used"


def _lamp_line(address: int) -> int:
	"""Line of the table script's lamp update that writes the lamp; a bumper lamp has the line before it too."""
	return address + (531 if address <= 6 else 529 if address == 9 else 522 if address <= 51 else {57: 518, 58: 519, 59: 520}.get(address, 520))


def lamp_outputs() -> list[dict[str, Any]]:
	items = []
	for address in range(1, 81):
		row, column = divmod(address - 1, 8)
		drive_wire, drive_connection, driver = LAMP_DRIVE[column]
		return_wire, return_connection = LAMP_RETURN[row]
		common = {
			"aliases": (("pinmame.lamp", str(address)), ("manual.address", str(address))),
			"wiring": {
				"board": f"{IO_BOARD} lamp matrix", "drive_wire": drive_wire, "drive_connection": drive_connection, "return_wire": return_wire, "return_connection": return_connection,
				"return_component": f"column driver {driver}; row transistor Q{33 + row}",
			},
		}
		if address not in LAMPS:
			items.append(_device(
				lamp_id(address), f"Not Used Lamp {address}", "lamp", LAMP_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
				"The lamp matrix grid prints this cell NOT USED, the lamp location page lists it as not used and the ROM's Single Lamp Test names it so.", spatial=not_applicable("unused", MANUAL_SOURCE), **common,
			))
			continue
		label, printed = LAMPS[address]
		bulb = "without a bulb type" if address in LED_LAMPS else f"#{'44' if address in BAYONET_LAMPS else '555'}"
		physical: dict[str, Any] = {"part_number": LED_LAMPS[address][0] if address in LED_LAMPS else "165-5000-44" if address in BAYONET_LAMPS else "165-5002-00"}
		notes = f'Matrix row {row + 1}, column {column + 1}. Printed "{printed}", {bulb}. The ROM\'s Single Lamp Test shows this name and lights it.'
		if address in LAMP_NOTES:
			notes += f" {LAMP_NOTES[address]}"
		name = f"l{address}b" if address in CANISTER_LAMPS else f"l{address} and l{address}a" if address in (57, 58, 59) else f"l{address}"
		lines = f"lines {_lamp_line(address) - 1}-{_lamp_line(address)}" if address in (57, 58, 59) else f"line {_lamp_line(address)}"
		notes += f" Table script: {name} ({lines})."
		items.append(_device(lamp_id(address), label, "lamp", LAMP_GROUP, address, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE), notes, physical=physical, **common))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE),
		"One relay, driven by transistor Q200, switches 6.3v AC to the fused circuits yellow (F25), green (F26) and violet (F27), so all of them follow public 0 together; brown (F24) is printed N/U. The playfield has 39 #44 sockets of it: the bulb table counts 49 #44 bulbs "
		"there, ten of which belong to the lamp matrix. Two #555 bulbs shine from the spot-light bracket at the right side. The cabinet wiring page draws two more lamps in the coin door on the green circuit. The fluorescent tube behind the backglass is not part of it. "
		"PinMAME publishes 9 for on and 0 for off; the ROM flashes the light at events. Table script: UpdateGI (lines 128-140).",
		aliases=(("pinmame.gi", "0"),), physical={"location": "playfield and coin door", "quantity": 43, "part_number": "165-5000-44"},
		wiring={"board": f"{IO_BOARD} G.I. relay", "driver_transistor": "Q200", "power_wire": "YEL / YEL-WHT", "power_connection": "J14-P1 to P6", "nominal_voltage_v": 6.3, "voltage_type": "ac"},
	)]


def displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd", "label": "Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32, "physical_location": "cabinet_or_service",
		"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE), "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE),
	}]


# --- Mechanisms --------------------------------------------------------------------------------------


# --- Mechanisms --------------------------------------------------------------------------------------
def _mechanism(suffix: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, refs: tuple[str, ...], assembly: str | None = None, positions: list[dict[str, Any]] | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": f"mechanism.{suffix}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior}
	if assembly:
		result["assembly_part_number"] = assembly
	if positions:
		result["positions"] = positions
	result["provenance"] = provenance("validated", *refs)
	return result


def mechanisms() -> list[dict[str, Any]]:
	manual_run = (MANUAL_SOURCE, RUNTIME_SOURCE)
	run = (MANUAL_SOURCE, SCRIPT_SOURCE, TABLE_SOURCE, RUNTIME_SOURCE)
	s, q, d = switch_id, q_id, dedicated_id
	diverter, disc = MAGNETS[33][0], MAGNETS[34][0]
	return [
		_mechanism("trough", "Five-ball trough with lock-ball cam", "kicker", [q(17), q(1)], [s(10), s(11), s(12), s(13), s(14), s(15)],
			"Drained balls roll to the right and rest on roller switches 14, 13, 12, 11 and 10; five balls close all five, and a cam in the scoop holds the first one at 14. Q17 turns the cam for a moment and lets one ball through, so 10 opens as the others roll down one place. "
			"The ball comes to rest in the beam of opto 15 and Q1 lifts it into the shooter lane about 0.3 s later. While no ball reached 15 the ROM repeated Q17 about every 0.7 s.", manual_run, "500-5989-15-XX"),
		_mechanism("shooter", "Plunger and auto launch", "kicker", [q(2)], [s(16)],
			"A spring plunger on the cabinet and an arm pulled by Q2 strike the ball that rests on switch 16. The lane ends at the right side below target 31, where the ball passes a one-way gate and rolls across the board towards the Magna Disc; the skill shot is a ball that stops on the disc's magnet before it closes a switch. "
			"Balls that the ROM serves after a lock or in multiball it launches itself, about 0.4 s after 16 has closed.", run, "500-6092-00-41"),
		_mechanism("magna-disc", "Magna Disc", "rotary", [q(6), disc], [s(25)],
			"A flat disc in the middle of the board, level with it, turns on a motor below. Relay Q6 switches the motor; in the runs the ROM pulsed it for 0.3 to 0.4 s with most scoring switches, and the disc runs on for a while and carries a ball that crosses it sideways. Fanning blades below the disc cool the magnet. "
			"The magnet stands still under the disc's middle. It holds a plunged ball for the skill shot and the balls of the canister multiball, which turn with the disc until it lets go. Its board senses a ball through the coil and closes 25. The board can also release a ball slowly, so that the disc carries it off to the right.",
			(*run, RULE_SHEET_SOURCE), "500-5993-00-41"),
		_mechanism("diverter-magnet", "Orbit diverter magnet", "diverter", [diverter], [s(32)],
			"A magnet under the rear end of the orbit, right of the three top lanes. Off, a ball runs round the orbit from one side to the other. Energized, the magnet grabs the ball, which then drops to the top lanes and bumpers. "
			"The ROM turned it on for 2 s within 0.1 s of the left orbit switch (21) while the wind was lit; the rule sheet adds the right orbit and the super pops. Its board senses a ball through the coil and closes 32.", (*run, RULE_SHEET_SOURCE)),
		_mechanism("orbits", "Orbits, spinners and top lanes", "other", [], [s(20), s(21), s(22), s(23), s(17), s(18), s(19)],
			"The orbit runs up the left side through spinner 20 and over 21, along the rear and down the right side over 23 and through spinner 22, or the other way. A ball that stops on the way, at the diverter magnet or because it is too slow, falls through the top lanes 17-19 to the three bumpers.", run),
		_mechanism("ball-lock", "Drop target and ball lock", "drop_target_bank", [q(3), q(4)], [s(9), s(45), s(41), s(42), s(43), s(44)],
			"A single white drop target stands in front of a hole. A hit drops it and closes 9; the trip coil Q4 can drop it too. The next ball falls through the hole into a metal trough below the board and rolls down to the super up-kicker. Locked balls queue there: the first one rests on 45, the next ones on 41, 42, 43 and 44 of a membrane pad on the trough's floor. "
			"After a first or second lock the ROM raised the target with Q3 about 0.3 s after the ball had come to rest, then served the next ball and launched it. After the lock that starts multiball it left the target alone. The first multiball needs three balls, the second four and later ones five.", run, "500-6097-00-41"),
		_mechanism("super-vuk", "Super up-kicker and Dorothy II canister", "kicker", [q(14)], [s(45)],
			"The up-kicker stands below the canister at the rear left. Q14 throws a ball up through the canister onto the VUK wire ramp, which drops it on the middle of the Magna Disc. At the start of multiball the disc's magnet rises 1.5 s after the last lock and the first kick follows 1.2 s later. The ROM repeats Q14 about every 1.4 s until every locked ball is out.", run, "500-5880-00-41"),
		_mechanism("ramp", "Ramp with sensor ball", "other", [], [s(24), s(40)],
			"The only ramp starts right of the middle and passes gate 24 below the sensor ball, which holds the lamps 4 and 5. It climbs the right side and spirals down over the bumpers to gate 40, and the left return wire ramp leads the ball across to the left side and down to the left slingshot and flipper. A shot counts when 24 and 40 close one after the other. A toy truck stands on the ramp's rear part and doesn't move.", run, "500-6009-00-41"),
		_mechanism("topper-fan", "Backbox fan", "motorized", [q(5)], [],
			"A fan on top of the backbox blows at the player. Relay Q5 in the backbox switches its motor. In the runs the ROM turned it on for about 0.8 s, 0.15 s after each pulse of the disc's relay.", manual_run, "500-6077-00"),
		_mechanism("left-flipper", "Left flipper", "other", [q(15)], [d(84), d(83)],
			"One 22-900 coil on Q15, public 48. Button 84 makes the CPU apply 50v DC for 40 ms, then 1 ms every 12 ms. The end-of-stroke contact 83 opens at the top of the stroke and closes again if a ball pushes the bat back, which repeats the 40 ms pulse.",
			(*manual_run, CORE_SOURCE), "500-5944-11"),
		_mechanism("right-flipper", "Right flipper", "other", [q(16)], [d(82), d(81)],
			"One 22-1080 coil on Q16, public 46, driven like the left one from button 82, with end-of-stroke contact 81. This coil is the weaker one of the two.", (*manual_run, CORE_SOURCE), "500-5944-02"),
		_mechanism("left-slingshot", "Left slingshot", "kicker", [q(12)], [s(59)], "Either of two blade switches behind the rubber closes 59 and the ROM fires Q12.", manual_run, "500-5849-01"),
		_mechanism("right-slingshot", "Right slingshot", "kicker", [q(13)], [s(62)], "Either of two blade switches behind the rubber closes 62 and the ROM fires Q13.", manual_run, "500-5849-01"),
		*(_mechanism(f"{suffix}-bumper", f"{suffix.capitalize()} turbo bumper", "kicker", [q(coil)], [s(switch)],
			f"A ball on the skirt closes {switch} and the ROM fires Q{coil}, which pulls the ring down. Lamp {lamp} lights the cap.", manual_run) for suffix, coil, switch, lamp in (("left", 9, 49, 57), ("bottom", 10, 50, 58), ("right", 11, 51, 59))),
	]


# --- Drivers -----------------------------------------------------------------------------------------
def drivers() -> list[dict[str, Any]]:
	catalog = load_json(ROOT / "catalog/pinmame.json")
	by_id = {driver["id"]: driver for driver in catalog["drivers"] if driver["id"] in DRIVER_NOTES}
	if set(by_id) != set(DRIVER_NOTES):
		raise RuntimeError(f"{NAME} driver family differs from the catalog: {sorted(set(DRIVER_NOTES) ^ set(by_id))}")
	records = []
	for driver_id in sorted(DRIVER_NOTES):
		source = by_id[driver_id]
		record = {key: source[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if source.get("clone_of"):
			record["clone_of"] = source["clone_of"]
		record["physical_compatibility"] = "identical"
		record["variant_notes"] = DRIVER_NOTES[driver_id]
		records.append(record)
	return records


# --- Sources -----------------------------------------------------------------------------------------
def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


_PDF = MANUAL_ORIGINAL_NAME
IMAGE_DERIVATIONS: dict[str, str] = {
	"switch-locations": f"{_PDF} page 35, crop box 0.05,0.05,0.53,0.83, scanned page rendered at its native resolution (embedded image xref 135, 827px across 8.27in), rendered at 100 dpi, grayscale, 398x914 WebP quality 40",
	"coil-locations": f"{_PDF} page 37, crop box 0.1,0.035,0.54,0.68, scanned page rendered at its native resolution (embedded image xref 143, 827px across 8.27in), rendered at 100 dpi, grayscale, 365x756 WebP quality 40",
	"flash-locations": f"{_PDF} page 36, crop box 0.03,0.42,0.9,0.95, scanned page rendered at its native resolution (embedded image xref 139, 827px across 8.27in), rendered at 100 dpi, grayscale, 721x621 WebP quality 40",
	"lamp-locations": f"{_PDF} page 41, crop box 0.09,0.14,0.9,0.89, scanned page rendered at its native resolution (embedded image xref 159, 827px across 8.27in), rendered at 100 dpi, grayscale, 671x879 WebP quality 35",
	"playfield-parts-below": f"{_PDF} page 78, crop box 0.05,0.06,0.95,0.94, scanned page rendered at its native resolution (embedded image xref 307, 827px across 8.27in), rendered at 100 dpi, grayscale, 745x1030 WebP quality 30",
	"ramps-and-troughs": f"{_PDF} page 93, crop box 0.09,0.36,0.97,0.93, scanned page rendered at its native resolution (embedded image xref 367, 827px across 8.27in), rendered at 100 dpi, grayscale, 729x668 WebP quality 40",
	"gi-wiring": f"{_PDF} page 102, crop box 0.08,0.8,0.42,0.95, scanned page rendered at its native resolution (embedded image xref 403, 827px across 8.27in), rendered at 100 dpi, grayscale, 282x176 WebP quality 60",
	"flipper-circuit": f"{_PDF} page 103, crop box 0.03,0.07,0.97,0.92, scanned page rendered at its native resolution (embedded image xref 407, 827px across 8.27in), rendered at 100 dpi, grayscale, 779x996 WebP quality 30",
	"magnet-board": f"{_PDF} page 104, crop box 0.01,0.1,0.95,0.58, scanned page rendered at its native resolution (embedded image xref 411, 827px across 8.27in), rendered at 100 dpi, grayscale, 778x562 WebP quality 35",
	"cabinet-wiring": f"{_PDF} page 110, crop box 0.02,0.01,0.75,0.55, scanned page rendered at its native resolution (embedded image xref 435, 827px across 8.27in), rendered at 100 dpi, grayscale, 605x633 WebP quality 30",
	"mechanism-assemblies": f"{_PDF} page 96, crop box 0.03,0.07,0.92,0.74, scanned page rendered at its native resolution (embedded image xref 379, 827px across 8.27in), rendered at 100 dpi, grayscale, 738x785 WebP quality 35",
}


def _excerpt(name: str, locator: str, *, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	path = EXCERPT_ROOT / f"{name}.md"
	record: dict[str, Any] = {"id": f"excerpt.twister.{name}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path)}
	if name in IMAGE_DERIVATIONS:
		image = EXCERPT_ROOT / f"{name}.webp"
		record |= {"image": image.relative_to(ROOT).as_posix(), "image_sha256": _file_sha256(image), "image_derivation": IMAGE_DERIVATIONS[name]}
	return record | {"method": "manual", "transcribed_by": credit, "reviewed": True}


def _runs(path: str) -> str:
	manifests = runtime.DOCUMENTS[path][2]
	return ", ".join(f"{raw['name']} (run.json SHA-256 {raw['sha256'][:12]}..., directory manifest {manifests[raw['name']][:12]}...)" for raw in load_json(ROOT / path)["runtime"]["raw_runs"])


def _table_sources() -> list[dict[str, Any]]:
	table_uri = f"external:pinmame-vpx-sources/sega/{SLUG}/"
	folder = TABLE_NAME.removesuffix(".vpx")
	rights = {"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "32assassin (table); francisco666 (redraw of the playfield picture)"}
	count, size, digest = EXTRACTION
	return [
		{
			"id": TABLE_SOURCE, "kind": "vpx_table", "known_working": True, "uri": table_uri + quote(TABLE_NAME), "original_filename": TABLE_NAME, "sha256": TABLE_SHA256,
			"locator": (
				f"Retained VPX recreation by 32assassin with a redraw of the playfield by francisco666. Playfield bounds {TABLE_BOUNDS}; normalized coordinates are x/{PLAYFIELD_WIDTH:g} and "
				f"y/{PLAYFIELD_HEIGHT:g}. Its playfield picture shows the routed holes of the board. Object seed {register.SPATIAL_SEED}."
			), **rights,
		},
		{
			"id": SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True, "uri": table_uri + quote(f"{folder}/script.vbs"), "original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": "Embedded script of the retained table: cGameName twst_405, sega.vbs 3.02. Known defects: it crosses bumpers 49 and 51, and the right slingshot with the right outlane (60 and 62); it puts some flash lights elsewhere than the machine's lamps and adds a magnet of its own to the spinning disc.", **rights,
			"excerpts": [_excerpt("vpx-script-bindings", f"Controller-binding lines of {folder}/script.vbs", credit="curator, quoted from the script file")],
		},
		{
			"id": EXTRACTION_SOURCE, "kind": "vpx_table", "uri": table_uri + quote(f"{folder}.manifest.json"),
			"locator": f"Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under {folder}; manifest SHA-256 {digest}; {count} files, {size} bytes, extracted with vpxtool.",
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
	]


def _other_sources() -> list[dict[str, Any]]:
	records = []
	for game, (version, source, document, rom, archive) in OTHER_VERSIONS.items():
		records += [
			{
				"id": rom, "kind": "rom_static_analysis", "uri": f"external:vpinmame-roms/{game}.zip", "revision": version, "sha256": archive,
				"locator": f"User-authorized read-only archive with the pinned {game} {version} ROM set; identifies the ROM the harness booted. ROM bytes stay external.",
				"license": "NOASSERTION", "attribution": "Sega Pinball game code",
			},
			{
				"id": source, "kind": "runtime_scenario", "uri": f"internal:{document}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / document),
				"locator": f"One harness run of {game} {version} under the same conditions: {_runs(document)}.",
				"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
			},
		]
	return records


def source_records() -> list[dict[str, Any]]:
	manuals_uri = f"external:pinmame-manuals/by-machine/{MACHINE_ID}/ipdb/"
	family = "families/opdb/grwbv.json"
	printed = {"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Sega Pinball, Inc.; hosted by the Internet Pinball Database"}
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for twst_405 and its two clones.", "license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c lines 90-116 (GEN_WS, display 128x32, magnet board 520-5143-00; ROM sets and drivers twst_405, twst_404 and twst_300); "
				"src/wpc/se.c switch_r (~core_getSwCol), dedswitch_r (81-84 and 88), dip_r, se_solenoid_w (Q15 and Q16 moved to 47 and 45), the fast-flip watch for twst_405 (lines 370-371, public 15), "
				"the #89 bulb model of 22-23 and 25-32 (lines 545-548), the magnet board at 33 and 34 (lines 918-923), the G.I. relay at gi[0] and the memory-protect gate on -3; src/wpc/core.c core_updateSw, which rewrites end-of-stroke inputs 81 and 83."
			),
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "controllers/pinmame/whitestar.json"),
			"locator": "Whitestar public switch, DIP, solenoid, lamp and GI address rules and notes", "license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_IPDB_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=3976", "sha256": IPDB_CAPTURE_SHA256, "acquired_at": "2027-01-01T18:14:55Z",
			"locator": (
				"IPDB machine 3976: Sega Pinball, April 1996, model 41, Whitestar, 2 flippers, 3 bumpers, 13 stand-up targets, 1 drop target, 2 spinning targets, a spinning disc with a magnet, a diverter magnet and a fan on top; design by John Borg. "
				f"Retained at {manuals_uri}ipdb-3976.html."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
		},
		{
			"id": IDENTITY_OPDB_SOURCE, "kind": "human_review", "uri": f"internal:{family}", "revision": "repository", "sha256": _file_sha256(ROOT / family),
			"locator": "Committed OPDB family GRwbv, whose one machine is GRwbv-MkPP0", "license": "NOASSERTION", "attribution": "Open Pinball Database contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": IPDB_FILES + MANUAL_ORIGINAL_NAME, "original_filename": MANUAL_ORIGINAL_NAME, "sha256": MANUAL_SHA256, "acquired_at": "2027-01-01T18:14:56Z",
			"locator": f"Sega Twister game manual with schematics, 148 scanned pages without text, IPDB machine 3976's file, retained as {manuals_uri}{MANUAL_ORIGINAL_NAME}. Printed page numbers are 14 lower than PDF pages.",
			**printed, "excerpts": [_excerpt(name, locator) for name, locator in MANUAL_EXCERPTS.items()],
		},
		{
			"id": CARDS_SOURCE, "kind": "manual", "uri": IPDB_FILES + CARDS_ORIGINAL_NAME, "original_filename": CARDS_ORIGINAL_NAME, "sha256": CARDS_SHA256, "acquired_at": "2027-01-01T18:15:00Z",
			"locator": f"Sega instruction cards 755-5079-XX in several languages, 6 pages, retained as {manuals_uri}{CARDS_ORIGINAL_NAME}", **printed,
			"excerpts": [_excerpt("instruction-card", "PDF page 1, card 755-5079-00 USA")],
		},
		{
			"id": RULE_SHEET_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/rulesheets/3976/TWISTER.HTM", "original_filename": "TWISTER.HTM", "revision": "1.0", "sha256": RULE_SHEET_SHA256, "acquired_at": "2027-01-01T21:25:27Z",
			"locator": f"Twister Rulesheet Version 1.0 (Oct/26/1996), written by a player with help from a programmer of the game; retained as {manuals_uri}ipdb-rulesheet-3976.html. Used for what the two magnets do in play.",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Lee Van Doren; hosted by the Internet Pinball Database",
			"excerpts": [_excerpt("rule-sheet", "Sections Playfield, Skill Shot, Super Pops and Canister Multiball", credit="curator, quoted from the page")],
		},
		*_table_sources(),
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/libraries/vpinmame-3.61/sega.vbs", "original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": f"VPinMAME Sega/Stern Whitestar script library the table loads, retained beside core.vbs (SHA-256 {VPM_CORE_SHA256}).",
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs lines 20-39 (constants), 52-69 (DIP form) and 72-88 (key handler)", credit="curator, quoted from the library file")],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/twst_405.zip", "revision": "4.05", "sha256": ROM_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive with the pinned twst_405 4.05 ROM set; identifies the ROM the harness booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Sega Pinball game code",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_EVIDENCE_PATH),
			"locator": (
				f"{len(runtime.DOCUMENTS[RUNTIME_EVIDENCE_PATH][2])} LibPinMAME harness runs of twst_405 4.05 (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}...) from empty NVRAM with built-in mechanisms off: "
				f"{_runs(RUNTIME_EVIDENCE_PATH)}. Scenarios are under tools/harness-scenarios/whitestar; tools/twister_runtime_evidence.py derives the evidence."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		*_other_sources(),
		*register.sources(ROOT),
	]


MANUAL_EXCERPTS = {
	"switch-matrix": "PDF page 6, switch matrix grid and dedicated switches, with the part numbers of PDF page 35",
	"switch-locations": "PDF page 35, printed page 21, switch location drawing",
	"lamp-matrix": "PDF page 6, lamp matrix grid",
	"lamp-locations": "PDF page 41, printed page 27, lamp location drawing",
	"coil-table": "PDF pages 38-39, printed pages 24-25, Coils Detailed Chart Table",
	"coil-locations": "PDF page 37, printed page 23, coil location drawing",
	"flash-locations": "PDF page 36, printed page 22, flash lamp location drawing",
	"gi-wiring": "PDF page 102, printed page 88, General Illumination circuit",
	"playfield-parts-below": "PDF page 78, printed page 64, light boards and other boards on the underside",
	"ramps-and-troughs": "PDF pages 70, 71 and 93, printed pages 56, 57 and 79, major assemblies, ramps and the under trough",
	"flipper-circuit": "PDF page 103, printed page 89, 2-flipper circuit wiring diagram",
	"magnet-board": "PDF pages 44, 104 and 105, printed pages 30, 90 and 91, magnet tests and magnet processor and driver board",
	"cabinet-wiring": "PDF pages 110 and 69, printed pages 96 and 55, cabinet and coin door wiring and cabinet parts",
	"mechanism-assemblies": "PDF pages 84-98, printed pages 70-84, assembly drawings and part tables",
	"bulbs-and-sockets": "PDF pages 79-81, printed pages 65-67, bulbs and sockets",
	"game-rules": "PDF pages 19 and 21-24, printed pages 5 and 7-10, overview and game rules",
}


# --- Build ---------------------------------------------------------------------------------------------
def build(measured: dict[str, Any]) -> dict[str, Any]:
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": NAME, "manufacturer": "Sega", "year": 1996, "kind": "physical_pinball", "model_number": "41", "ipdb_id": 3976, "opdb_id": "GRwbv-MkPP0",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx"},
		},
		"coverage": {
			"status": "author_ready", "missing": [],
			"dimensions": {name: "validated" for name in (
				"catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "spatial_placement",
			)},
		},
		"controller": {"platform": "pinmame.whitestar", "inversion_applied_by_emulator": True},
		"drivers": drivers(), "inputs": input_devices(), "outputs": solenoid_outputs() + lamp_outputs() + gi_outputs(), "displays": displays(),
		"mechanisms": mechanisms(), "relationships": [], "sources": source_records(),
		"knowledge": {"path": KNOWLEDGE_PATH.relative_to(ROOT).as_posix(), "status": "complete"}, "conflicts": [],
	}
	register.apply(definition, measured)
	devices = definition["inputs"] + definition["outputs"]
	identifiers = [device["id"] for device in devices]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"{NAME} device identifiers are not unique: {duplicates}")
	for mechanism in definition["mechanisms"]:
		unknown = [item for item in mechanism["actuators"] + mechanism["sensors"] if item not in identifiers]
		if unknown:
			raise RuntimeError(f"{NAME} mechanism {mechanism['id']} names unknown devices: {unknown}")
	unplaced = [device["id"] for device in devices + definition["displays"] if device.get("spatial", {}).get("status") not in {"validated", "not_applicable"}]
	if unplaced:
		raise RuntimeError(f"{NAME} devices without a validated place: {unplaced}")
	return definition


# --- Extraction manifests ------------------------------------------------------------------------------
def extraction_folder(source_root: Path) -> Path:
	return source_root / "sega" / SLUG / TABLE_NAME.removesuffix(".vpx")


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"{NAME} retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest", "version": 1,
		"files": [{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)} for path in paths],
	}


def configured_vpx_sources_root() -> Path:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		raise RuntimeError(f"PINMAME_VPX_SOURCES_ROOT is required to verify the retained {NAME} extraction")
	return Path(value).expanduser().resolve()


def manifest_identity(manifest: dict[str, Any]) -> tuple[int, int, str]:
	files = manifest["files"]
	return len(files), sum(int(item["size"]) for item in files), hashlib.sha256(canonical_bytes(manifest)).hexdigest()


def verify_extraction_manifest(source_root: Path) -> None:
	folder = extraction_folder(source_root)
	manifest_path = folder.with_name(folder.name + ".manifest.json")
	if not manifest_path.is_file():
		raise RuntimeError(f"{NAME} retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(folder)):
		raise RuntimeError(f"{NAME} retained extraction manifest does not match the files under {folder}")
	if manifest_identity(actual) != EXTRACTION:
		raise RuntimeError(f"{NAME} retained extraction identity mismatch: {manifest_identity(actual)}")


def write_extraction_manifest(source_root: Path) -> None:
	folder = extraction_folder(source_root)
	manifest_path = folder.with_name(folder.name + ".manifest.json")
	manifest = build_extraction_manifest(folder)
	if manifest_identity(manifest) != EXTRACTION:
		raise RuntimeError(f"{NAME} extraction differs from its pinned identity; the retained manifest stays as it is: {manifest_identity(manifest)}")
	if manifest_path.exists() and manifest_path.read_bytes() != canonical_bytes(manifest):
		raise RuntimeError(f"{NAME} retained extraction manifest was changed; it stays as it is: {manifest_path}")
	write_json(manifest_path, manifest)


# --- Spatial report ------------------------------------------------------------------------------------
def build_spatial_report(definition: dict[str, Any], measured: dict[str, Any]) -> dict[str, Any]:
	devices = definition["inputs"] + definition["outputs"] + definition["displays"]
	placed = [device for device in devices if device["spatial"]["status"] == "validated"]
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {
			"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": f"x/{PLAYFIELD_WIDTH:g}; 0=left, 1=right", "y": f"y/{PLAYFIELD_HEIGHT:g}; 0=rear/backglass, 1=apron/player",
		},
		"source_hashes": {"manual_sha256": MANUAL_SHA256, "table_sha256": TABLE_SHA256, "script_sha256": SCRIPT_SHA256},
		"extraction": {"fail_closed": True, "file_count": EXTRACTION[0], "total_bytes": EXTRACTION[1], "manifest_sha256": EXTRACTION[2], "source_ref": EXTRACTION_SOURCE},
		"placed_device_count": len(placed), "placement_count": sum(len(device["spatial"]["placements"]) for device in placed), "not_applicable_device_count": len(devices) - len(placed),
		"register": register.report(measured, ROOT),
		"unresolved_geometry": [],
		"promotion_decision": "author_ready: every used or optional playfield device has a validated placement, and every other device has a controlled not-applicable record.",
	}


_RAISED = {
	"l4": "The green LED in the sensor ball", "l5": "The red LED in the sensor ball", "gi-spot-rear": "The rear spot lamp on the bracket at the right side", "gi-spot-front": "The front spot lamp on the bracket at the right side",
	"flash-29-front": "The flash lamp on the plastic over the targets 30 and 31",
}


def render_spatial_report(report: dict[str, Any]) -> str:
	figures, extraction = report["register"], report["extraction"]
	lines = [
		f"# {NAME} (Sega, 1996) spatial audit", "",
		f"- {TABLE_NAME}: table `{TABLE_SHA256}`, script `{SCRIPT_SHA256}`, {extraction['file_count']}-file extraction manifest `{extraction['manifest_sha256']}`.", f"- Manual `{MANUAL_SHA256}`.", "",
		f"The table has the bounds `{TABLE_BOUNDS}`. Table coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}, rounded to at most six places.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record. Each device's note says how its place was found.", "",
		"## Pages", "", f"Every measured part agrees with its check within {figures['limit']} of the playfield and lies inside the controls of its page. {figures['limit_reason'].rstrip('.')}. The register is `{figures['seed']}`, the tool `tools/twister_register.py`.", "",
	]
	for name, page in figures["pages"].items():
		fit = f" {page['controls']} controls; leaving each out in turn misses by at most {page['leave_one_out_max']:.4f}." if "leave_one_out_max" in page else ""
		lines.append(f"- **{name}:** {page['locator'].rstrip('.')}.{fit}")
	lines += ["", "## Parts on an assembly", "", "An assembly's own view shows where a switch or a lamp sits in it. These views were laid on a drawing of the whole playfield by a similarity through points that both show.", ""]
	for name, item in figures["insets"].items():
		seen = item["seen"]
		shown = f"{seen['page']} shows the part" if "page" in seen else f"The table's {seen['object']} lies"
		lines.append(f"- **{name}:** {item['locator'].rstrip('.')}. The view fits within {item['view_off']:.4f}. {shown} {seen['offset']:.3f} away.")
	lines.append(f"- **trough:** {figures['along']['trough']['locator']}")
	lines.append(f"- **lock:** {figures['row']['lock']['locator']}")
	lines += ["", f"These parts rest on one drawing alone: {', '.join(f'`{name}`' for name in figures['drawn'])}. Their notes say so, and no source disagrees.", "", "## Lamps above the board", "", "Photographs settle their places: the lines of sight of each lamp meet above the board.", ""]
	for name, item in figures["raised"].items():
		machines = "one machine" if item["machines"] == 1 else f"{item['machines']} machines"
		check = item["check"]
		second = f" Photographs of a second machine put it {item['second_machine']:.3f} away." if "second_machine" in item else ""
		lines.append(
			f"- **{name}:** {_RAISED[name]}, at ({item['x']}, {item['y']}), {item['height']:.0f} table units above the board, by {len(item['photographs'])} photographs of {machines}. Every mixture of two readers' points and of the lenses that the controls allow "
			f"stays within {item['mixed']:.3f}, all errors at once in the worst directions within {item['worst']:.3f}. {check['page'] if 'page' in check else 'The object ' + check['object'] + ' of the table'} has it {check['offset']:.3f} away.{second}"
		)
	lines += ["", "## Promotion decision", "", report["promotion_decision"], ""]
	return "\n".join(lines)


# --- Generation ----------------------------------------------------------------------------------------
def artifacts() -> tuple[tuple[Path, bytes], ...]:
	if STALE_PARTIAL_PATH.exists():
		raise RuntimeError(f"Stale {NAME} partial definition: {STALE_PARTIAL_PATH}")
	measured = register.measure(ROOT)
	definition = build(measured)
	report = build_spatial_report(definition, measured)
	return (
		(DEFINITION_PATH, canonical_bytes(definition)),
		(SPATIAL_REPORT_PATH, canonical_bytes(report)),
		(SPATIAL_REPORT_MARKDOWN_PATH, render_spatial_report(report).encode("utf-8")),
		(KNOWLEDGE_PATH, KNOWLEDGE_SEED_PATH.read_bytes()),
	)


def generate() -> Path:
	outputs = artifacts()
	definition = dict(outputs)[DEFINITION_PATH]
	if DEFINITION_PATH.exists() and DEFINITION_PATH.read_bytes() != definition:
		raise RuntimeError(f"Refusing to overwrite a changed author-ready {NAME} definition; remove it first to replace it: {DEFINITION_PATH}")
	errors = validate_machine(json.loads(definition), ROOT)
	if not KNOWLEDGE_PATH.exists():
		# The note the definition cites is one of the outputs, so its absence alone does not make the candidate invalid.
		absent = f"$.knowledge.path: referenced note does not exist: {KNOWLEDGE_PATH.relative_to(ROOT).as_posix()}"
		errors = [error for error in errors if error != absent]
	if errors:
		raise RuntimeError(f"{NAME} candidate definition is not valid: {errors[:5]}")
	for path, content in outputs:
		write_bytes(path, content)
	return DEFINITION_PATH


def check() -> None:
	for path, content in artifacts():
		if not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"{NAME} deterministic artifact drift: {path}")
	print(f"{NAME} definition, knowledge note and spatial report match the deterministic curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator and its generated artifacts")
	mode.add_argument("--regenerate", action="store_true", help="Write the definition, knowledge note and spatial report")
	mode.add_argument("--write-extraction-manifest", action="store_true", help="Write the retained full-file manifest of the VPX extraction")
	mode.add_argument("--verify-external", action="store_true", help="Verify the retained extraction, pictures and table against their pinned identities")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		write_extraction_manifest(configured_vpx_sources_root())
		print(f"{NAME} extraction manifest written.")
	elif args.verify_external:
		verify_extraction_manifest(configured_vpx_sources_root())
		register.verify_external(ROOT)
		print(f"{NAME} retained extraction and pictures match their pinned identities.")
	elif args.check:
		check()
	else:
		print(f"Wrote {generate()}")


if __name__ == "__main__":
	main()
