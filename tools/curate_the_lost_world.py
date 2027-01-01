"""Curate the physical Sega The Lost World: Jurassic Park (1997) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and takes the placements from ``the_lost_world_register.py``, which computes them from committed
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
import the_lost_world_register as register  # noqa: E402
import the_lost_world_runtime_evidence as runtime  # noqa: E402


MACHINE_ID = "sega.the-lost-world-jurassic-park.1997"
NAME = "The Lost World: Jurassic Park"
SLUG = "the-lost-world-jurassic-park-1997"
DEFINITION_PATH = ROOT / f"machines/author-ready/sega/{SLUG}.json"
STALE_PARTIAL_PATH = ROOT / f"machines/partial/sega/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/sega/{SLUG}.md"
KNOWLEDGE_SEED_PATH = ROOT / f"tools/seeds/sega/{SLUG}.md"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/sega/{SLUG}.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / f"reports/spatial/sega/{SLUG}.md"
RUNTIME_EVIDENCE_PATH = f"evidence/runtime/whitestar/{SLUG}-service-tests-and-gameplay.json"
RUNTIME_200_PATH = f"evidence/runtime/whitestar/{SLUG}-2-00-flippers.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_IPDB_SOURCE = "ipdb.4136.the-lost-world-jurassic-park"
IDENTITY_OPDB_SOURCE = "opdb.g4kbl.the-lost-world-jurassic-park"
MANUAL_SOURCE = register.MANUAL_SOURCE
CARDS_SOURCE = "cards.sega.the-lost-world-jurassic-park.1997"
TABLE_SOURCE = register.TABLE_SOURCE
SCRIPT_SOURCE = TABLE_SOURCE.replace("vpx-table.", "vpx-script.")
EXTRACTION_SOURCE = TABLE_SOURCE.replace("vpx-table.", "vpx-extraction.")
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.the-lost-world.service-tests-and-gameplay"
# PinMAME set -> (version, evidence source, evidence document, ROM source, SHA-256 of the archive)
OTHER_VERSIONS = {
	"jplstw20": ("2.00", "runtime.the-lost-world.2-00", RUNTIME_200_PATH, "rom.sega.the-lost-world-jurassic-park.2-00", "082de0c6e66b82107c860efaea1dacf0a6c86f645da04b178cff6fe5c91ab4ce"),
}
ROM_SOURCE = "rom.sega.the-lost-world-jurassic-park.2-02"

RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "c9e2e2daf6595d36bc6420a710ed807d5727993e310acf7f20f998a3776dd35a"

PLAYFIELD_WIDTH = 1000.0
PLAYFIELD_HEIGHT = 2000.0
TABLE_BOUNDS = "left=0 top=0 right=1000 bottom=2000"
TABLE_NAME = "The Lost World Jurassic Park (Sega 1997) Bigus MOD 2.0.vpx"
TABLE_SHA256 = "d3e840a45f2ea18e050dbf69a06b8f82d724bd58d968859fc6506659b40d64b3"
SCRIPT_SHA256 = "a0651cd822590cb81df8050978d7434ceae520088cf1306ba194dea4f65b8fe8"
# files, bytes and manifest SHA-256 of the extracted table
EXTRACTION = (874, 76733006, "7562d7ab0dec8f4274cb631e6d76c4fd4bce4b87bf33ea8deb28458148ecc29c")

MANUAL_SHA256 = "979e225df45ac6f5cbda400ab2719b056c198b2dc1b2c1a5d74337a7a0f12dbb"
MANUAL_ORIGINAL_NAME = "Sega_Jurassic_Park_The_Lost_World_manual.pdf"
CARDS_SHA256 = "a130a68f05a5d315e6076e356d1a5afca4e25a570310b18c564ed157cdb8f3ca"
CARDS_ORIGINAL_NAME = "Sega_Jurassic_Park_The_Lost_World_755_5153_XX.pdf"
IPDB_FILES = "https://www.ipdb.org/files/4136/"
IPDB_CAPTURE_SHA256 = "c9c1e24c93f0975540ac7c158118be6f74e71ebc6c94ec8e62ccb201faf842b1"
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


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


# --- Drivers -----------------------------------------------------------------------------------------
_SHARED = "segames.c gives both drivers the same hardware record without an expansion board, so routing, lamp columns, display and boards are identical."
DRIVER_NOTES = {
	"jplstw22": f"CPU 2.02 with the display ROM A2.01. {_SHARED} se.c watches the ROM's flipper-enable byte for this driver alone, so it publishes the game-on state at public 15. It is the version the retained table loads.",
	"jplstw20": f"CPU 2.00 with the display ROM A2.01. {_SHARED} se.c watches the ROM's flipper-enable byte for jplstw22 alone, so public 15 stays 0 here. A harness run shows the same serve, launch, flipper addresses and tilt as with jplstw22.",
}


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, grid text, location line, part cell, switch type, availability, roles, pulse)
MICRO, LEAF, OPTO, BUTTON = "microswitch", "leaf", "opto", "button"
_WIRE, _WIRE_LEFT, _SPIN, _ROLLER, _POP, _GATE, _RAPTOR, _SITE = "500-5707-00", "500-5706-00", "180-5010-04", "180-5119-00", "180-5015-03", "180-5087-00", "500-6189-02", "500-6138-11"
_BELOW, _ABOVE, _ASSEMBLY, _DOOR = "below the playfield", "above the playfield", "on its assembly", "on the coin door"
_NO_PART = "no part number"
SWITCHES: dict[int, tuple[str, str, str, str, str, str, tuple[str, ...], bool]] = {
	2: ("4th Coin Slot", "4TH COIN SLOT", _DOOR, "180-5024-00", "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT", _DOOR, _NO_PART, "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT", _DOOR, _NO_PART, "other", "optional", ("cabinet.coin.fifth",), True),
	9: ("Add Time Stand-Up", "ADD TIME S-U", _BELOW, "500-6075-09", LEAF, "used", (), True),
	12: ("4-Ball Trough 1", "4-BALL TROUGH #1", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	13: ("4-Ball Trough 2", "4-BALL TROUGH #2", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	14: ("4-Ball Trough 3", "4-BALL TROUGH #3", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	15: ("4-Ball Trough VUK Opto", "4-BALL TROUGH VUK OPTO", _ASSEMBLY, "TRANS 520-5124-00, REC 520-5125-00", OPTO, "used", ("ball.position",), False),
	16: ("Shooter Lane", "SHOOTER LANE", _BELOW, "500-6096-00", MICRO, "used", ("ball.position",), False),
	17: ("Inner Loop", "INNER LOOP", _BELOW, _WIRE_LEFT, MICRO, "used", ("ball.path",), True),
	18: ("Left Orbit", "LEFT ORBIT", _BELOW, _WIRE_LEFT, MICRO, "used", ("ball.path",), True),
	19: ("Right Orbit", "RIGHT ORBIT", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	21: ("Left Ramp Enter", "LEFT RAMP ENTER", "on the plastic ramp", _GATE, MICRO, "used", ("ball.path",), True),
	22: ("Left Ramp Exit", "LEFT RAMP EXIT", "on the plastic ramp", _GATE, MICRO, "used", ("ball.path",), True),
	23: ("Right Ramp Enter", "RIGHT RAMP ENTER", "on the plastic ramp", _GATE, MICRO, "used", ("ball.path",), True),
	24: ("Right Ramp Exit", "RIGHT RAMP EXIT", "on the plastic ramp", _GATE, MICRO, "used", ("ball.path",), True),
	29: ("Drop Target", "DROP TARGET", _ASSEMBLY, "180-5158-00", MICRO, "used", (), False),
	30: ("Raptor Last R Stand-Up", "RAPTO ( R ) S-U", _BELOW, _RAPTOR, LEAF, "used", (), True),
	31: ("Raptor O Stand-Up", "RAPT ( O ) R S-U", _BELOW, _RAPTOR, LEAF, "used", (), True),
	32: ("Raptor T Stand-Up", "RAP ( T ) OR S-U", _BELOW, _RAPTOR, LEAF, "used", (), True),
	33: ("Left Spinner", "LEFT SPINNER", _ABOVE, _SPIN, MICRO, "used", ("ball.path",), True),
	34: ("Right Spinner", "RIGHT SPINNER", _ABOVE, _SPIN, MICRO, "used", ("ball.path",), True),
	35: ("Snagger Motor Home", "MOTOR: HOME", _ASSEMBLY, "520-5162-00", OPTO, "used", ("mechanism.position",), False),
	36: ("Snagger Motor Down", "MOTOR: DOWN", _ASSEMBLY, "520-5162-00", OPTO, "used", ("mechanism.position",), False),
	37: ("Inner Loop Gate", "INNER LOOP GATE", _ABOVE, _GATE, MICRO, "used", ("ball.path",), True),
	38: ("Raptor First R Stand-Up", "( R ) APTOR S-U", _BELOW, _RAPTOR, LEAF, "used", (), True),
	39: ("Raptor A Stand-Up", "R ( A ) PTOR S-U", _BELOW, _RAPTOR, LEAF, "used", (), True),
	40: ("Raptor P Stand-Up", "RA ( P ) TOR S-U", _BELOW, _RAPTOR, LEAF, "used", (), True),
	41: ("Site B B Stand-Up", "SITE ( B )", _BELOW, _SITE, LEAF, "used", (), True),
	42: ("Site B E Stand-Up", "SIT ( E ) B", _BELOW, _SITE, LEAF, "used", (), True),
	43: ("Site B T Stand-Up", "SI ( T ) E B", _BELOW, _SITE, LEAF, "used", (), True),
	44: ("Site B I Stand-Up", "S ( I ) TE B", _BELOW, _SITE, LEAF, "used", (), True),
	45: ("Site B S Stand-Up", "( S ) ITE B", _BELOW, _SITE, LEAF, "used", (), True),
	46: ("Power Scoop", "POWER SCOOP", _ASSEMBLY, "180-5057-00", MICRO, "used", ("ball.position",), False),
	47: ("Left Top Lane", "LEFT TOP LANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	48: ("Right Top Lane", "RIGHT TOP LANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	49: ("Left Turbo Bumper", "LEFT TURBO BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	50: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	51: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	53: ("Launch Button", "LAUNCH BUTTON", "on the cabinet", "500-6121-06", BUTTON, "used", ("cabinet.launch",), False),
	54: ("Start Button", "START BUTTON", "on the cabinet", "500-6090-06", BUTTON, "used", ("cabinet.start",), False),
	55: ("Slam Tilt", "SLAM TILT", _DOOR, "180-5022-00", "tilt", "used", ("cabinet.slam-tilt",), True),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "inside the cabinet", "HANGER 535-5319-00, CONTACT 535-7563-01", "tilt", "used", ("cabinet.tilt",), True),
	57: ("Left Outlane", "LEFT OUTLANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	58: ("Left Return Lane", "LEFT RETURN LANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	59: ("Left Slingshot", "LEFT SLINGSHOT", _ASSEMBLY, "180-5054-00", LEAF, "used", (), True),
	60: ("Right Outlane", "RIGHT OUTLANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	61: ("Right Return Lane", "RIGHT RETURN LANE", _BELOW, _WIRE, MICRO, "used", ("ball.path",), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", _ASSEMBLY, "180-5054-00", LEAF, "used", (), True),
}
UNUSED_SWITCHES = (1, 8, 10, 11, 20, 25, 26, 27, 28, 52, 63, 64)
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]
_RAPTOR_NOTE = "A spherical target. Three of them stand at either side of the board, R-A-P from front to rear at the left and T-O-R from rear to front at the right."
_SITE_NOTE = "One of the five narrow targets S-I-T-E-B, which stand from left to right beside the mouths of the loop and the ramps."
_SNAGGER_OPTO = "A slotted opto on the board of the Snagger's drive motor. A metal flag on the motor's cam breaks its beam in this position, and the board then closes the matrix cell, so public 1 is {}."
SWITCH_NOTES = {
	2: "By the cabinet wiring page a European coin door has this switch.",
	3: "Wired for a future coin slot; no switch is fitted.", 7: "Wired for a future coin slot; no switch is fitted.",
	9: "A round target among the bumpers. Lamps 44 and 45 in front of it say what it scores, Pops Grow and Add Time.",
	12: "The left one of the trough's three rollers, where the drained balls arrive. Only the fourth ball closes it.",
	13: "The middle one of the trough's three rollers.",
	14: "The right one of the trough's three rollers, next to the up-kicker.",
	15: "The beam crosses the up-kicker position, where the first ball rests. Public 1 is a ball in the beam.",
	16: "The ball rests here for the auto launch. Two assembly pages name the switch 500-5498-01 with the micro switch 180-5100-01.",
	17: "At the rear end of the inner loop, the lane between the left orbit and the Humvee.",
	21: "A wire gate near the top of the left ramp.", 22: "A wire gate behind the ramp's turn, where it runs down the left side.",
	23: "A wire gate near the top of the right ramp, before its turn over the bumpers.", 24: "A wire gate behind the turn. From here the ramp crosses over its own mouth and runs down the right side.",
	29: "Public 1 is a target that is down. It stands in front of the Humvee, under the folded arm of the Snagger, and has to be down before the arm can move.",
	**{n: _RAPTOR_NOTE for n in (30, 31, 32, 38, 39, 40)},
	33: "Over the mouth of the left orbit.", 34: "Over the mouth of the right orbit.",
	35: _SNAGGER_OPTO.format("the arm folded up over the Humvee, its rest position") + " The theory page's text names the two optos OP1 and OP2 the other way round than its schematic and the adjustment page do; this one is OP2.",
	36: _SNAGGER_OPTO.format("the arm lying flat on the board") + " The theory page's text names the two optos OP1 and OP2 the other way round than its schematic and the adjustment page do; this one is OP1.",
	37: "A wire gate that hangs over the inner loop beside the Humvee.",
	**{n: _SITE_NOTE for n in range(41, 46)},
	46: "In the scoop below the egg. Early machines have the magnet reed switch 180-5145-01 in a scoop without a slot instead.",
	53: "The player launches the ball with it; the machine has no plunger. In play it fires the Multiball Smart Missile.",
	54: "With credits, it starts a game or adds a player.",
}
_LINES = lambda first: f"its trigger holds it (lines {first}-{first + 1})"
_TROUGH = "cvpmBallStack bsTrough (InitSw 0, 15, 14, 13, 12, line 123)"
SWITCH_SCRIPT = {
	**{n: f"its target pulses it (line {line})" for n, line in ((9, 634), (30, 636), (31, 638), (32, 640), (38, 642), (39, 644), (40, 646), (41, 648), (42, 650), (43, 652), (44, 654))},
	45: "its target pulses it, but not while the playfield magnet is on (lines 656-662)",
	**{n: _TROUGH for n in (12, 13, 14, 15)}, 16: "the saucer bsLaunch (line 129)", 17: _LINES(669), 18: _LINES(671), 19: _LINES(673), 21: _LINES(677), 22: _LINES(679), 23: _LINES(681), 24: _LINES(683),
	29: "cvpmDropTarget DTdrop (line 138)", 33: "its spinner pulses it (line 689)", 34: "its spinner pulses it (line 690)", 35: "cvpmMech Snagger, step 0 of 150 (line 149)", 36: "cvpmMech Snagger, step 149 of 150 (line 150)",
	37: _LINES(692), 46: "cvpmBallStack bsScoop (InitSw 0, 46, line 133)", 47: _LINES(699), 48: _LINES(701), 49: "Bumper1b pulses it (line 371)", 50: "Bumper2b pulses it (line 385)", 51: "Bumper3b pulses it (line 399)",
	53: "the plunger key (lines 177 and 182)", 56: "vpmNudge.TiltSwitch (line 116)", 57: _LINES(703), 58: _LINES(705), 59: "its slingshot pulses it (line 333)", 60: _LINES(707), 61: _LINES(709), 62: "its slingshot pulses it (line 351)",
}
_LETTER_HIT = "it lit lamp {} and flashed {}"
# What the ROM did when a run closed the switch.
GAMEPLAY_RESPONSE = {
	5: "each coin gave pulses on the optional coin meter output (24)",
	9: "the display gave BUMPERS SCORE 2,000 and the flash lamps 23 followed it",
	15: "with a ball here the ROM fired the trough up-kicker (1) within half a second of the Start button",
	16: "with the first ball here the game-on state (15) rose; the ROM then waited for the launch button, and in multiball it fired the auto launch (2) by itself",
	17: "with the third lock lit it started the multiball at once; without a lit lock it scored", 18: "with the locks lit it fired the orbit magnet (5) for 0.6 s; without a lit lock it moved no coil", 19: "with a lock lit it fired the orbit magnet (5) for 0.6 s; without a lit lock it moved no coil",
	21: "the flash lamps 22 followed it", 22: "right after 21 it scored the left ramp and lit the first GPS letter of the left screen", 23: "the flash lamps 28 and 32 followed it", 24: "right after 23 it scored the right ramp and lit the first GPS letter of the right screen",
	29: "the ROM raised the target again with coil 3 about 0.45 s later; three hits lit all three locks",
	30: _LETTER_HIT.format(12, 27), 31: _LETTER_HIT.format(13, 27), 32: _LETTER_HIT.format(14, 27), 38: _LETTER_HIT.format(9, 30), 39: _LETTER_HIT.format(10, 30), 40: _LETTER_HIT.format(11, 30),
	41: _LETTER_HIT.format(33, 32), 42: _LETTER_HIT.format(34, 32), 43: _LETTER_HIT.format(35, 22), 44: _LETTER_HIT.format(36, 22), 45: _LETTER_HIT.format(37, 22),
	33: "the shaker (6) and the flash lamps 30 followed each turn", 34: "the shaker (6) and the flash lamps 27 followed each turn",
	35: "the ROM stopped the motor (18), dropped the relay (19) and the pickup magnet (7) and raised the target (3) as soon as it closed again", 36: "the ROM turned on the pickup magnet (7) and the relay (19), which reverses the motor, 0.1 to 0.2 s after it had closed, and let go of the playfield magnet (14)",
	37: "after an orbit with a lit lock it made the ROM turn on the playfield magnet (14) about 0.85 s later; without a lit lock it moved no coil",
	46: "the egg's coil (21) and flash lamp (17) pulsed three times and the scoop coil (4) then threw the ball out; the third shot hatched the egg",
	47: "both top lanes together advanced the bonus multiplier to 2X", 48: "both top lanes together advanced the bonus multiplier to 2X",
	49: "it fired the left bumper (9)", 50: "it fired the bottom bumper (10)", 51: "it fired the right bumper (11)",
	53: "it fired the auto launch (2) within 0.15 s", 54: "the trough up-kicker (1) fired within half a second", 56: "the second closure tilted the game and ended the game-on state (15); the flipper buttons were dead from then on",
	58: "it lit lamp 22", 59: "it fired the left slingshot (12)", 60: "the display gave MBALL SMART MISSILE DEACTIVATED", 61: "it lit lamp 24", 62: "it fired the right slingshot (13)",
}

# address -> (label, printed name, wire, connector, location, roles, switch type, normally closed, printed input)
DEDICATED = {
	-3: ("Coin Door Memory Protect", "Memory Protect Switch", "BLK-RED", "CN6-P12", "coin door", ("cabinet.memory-protect",), "microswitch", False, None),
	-2: ("Volume / Service Left (Red)", "#6 VOLUME (RED BUTTON) (Normal) (In Test: LEFT)", "GRY-BLU", "CN6-P8", "coin door", ("service.left",), "button", False, "DS-6"),
	-1: ("Service Credit / Service Right (Green)", "#7 SERV. CRED. (GREEN BUTTON) (Normal) (In Test: RIGHT)", "GRY-VIO", "CN6-P9", "coin door", ("service.right",), "button", False, "DS-7"),
	0: ("Begin Test / Service Enter (Black)", "#8 BEGIN TEST (BLACK BUTTON) (Normal) (In Test: ENTER)", "GRY-BLK", "CN6-P10", "coin door", ("service.enter",), "button", False, "DS-8"),
	81: ("Right Flipper End-of-Stroke", "#4 RIGHT FLIPPER E.O.S. (End-of-Stroke)", "GRY-YEL", "CN6-P6", "playfield", ("flipper.lower.right.eos",), "leaf", True, "DS-4"),
	82: ("Right Flipper Button", "#3 RIGHT FLIPPER BUTTON", "GRY-ORG", "CN6-P4", "cabinet", ("flipper.lower.right.button",), "button", False, "DS-3"),
	83: ("Left Flipper End-of-Stroke", "#2 LEFT FLIPPER E.O.S (End-of-Stroke)", "GRY-RED", "CN6-P3", "playfield", ("flipper.lower.left.eos",), "leaf", True, "DS-2"),
	84: ("Left Flipper Button", "#1 LEFT FLIPPER BUTTON", "GRY-BRN", "CN6-P2", "cabinet", ("flipper.lower.left.button",), "button", False, "DS-1"),
}

# --- Solenoid data -----------------------------------------------------------------------------------
# Q number -> (label, printed name, kind, coil or bulb cell, power wire, power connection, voltage, control wire, control connection)
_POP_COIL, _BULB, _MAGNET, _FLIPPER_COIL = "26-1200 / 090-5044-00T", "#89 / 165-5000-89", "22-650 / 090-5042-01", "22-1080 / 090-5032-00T"
_HV, _LV, _FLASH, _MAG = ("YEL-VIO", "J10-P4/5", 50), ("BRN", "J7-P1", 20), ("ORG", "J6-P10", 20), ("VIO-YEL", "J10-P3", 50)
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", "24-940 / 090-5036-00B", *_HV, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "24-940 / 090-5036-00T", *_HV, "BRN-RED", "J8-P3"),
	3: ("Drop Target Reset", "DROP TARGET RESET", "coil", "24-940 / 090-5036-00B", *_HV, "BRN-ORG", "J8-P4"),
	4: ("Power Scoop", "POWER SCOOP", "coil", "23-800 / 090-5001-00B", *_HV, "BRN-YEL", "J8-P5"),
	5: ("Orbit Magnet", "ORBIT MAGNET", "magnet", _MAGNET, *_MAG, "BRN-GRN", "J8-P6"),
	6: ("Shaker Motor", "SHAKER MOTOR", "motor", "JUST MOTOR / 041-5029-00", "RED-WHT", "J17-P7", 12, "BRN-BLU", "J8-P7"),
	7: ("Snagger Pickup Magnet", "SNAGGER PICKUP MAGNET", "magnet", "31-1500 / 090-5055-00", *_LV, "BRN-VIO", "J8-P8"),
	8: ("European Token Dispenser", "EUROPEAN TOKEN DISPENSER", "coil", "N/A", *_HV, "BRN-GRY", "J8-P9"),
	9: ("Left Turbo Bumper", "LEFT TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-BRN", "J9-P1"),
	10: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-RED", "J9-P2"),
	11: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-ORG", "J9-P4"),
	12: ("Left Slingshot", "LEFT SLINGSHOT", "coil", _POP_COIL, *_HV, "BLU-YEL", "J9-P5"),
	13: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", _POP_COIL, *_HV, "BLU-GRN", "J9-P6"),
	14: ("Snagger Playfield Magnet", "SNAGGER PF. MAGNET", "magnet", _MAGNET, *_MAG, "BLU-BLK", "J9-P7"),
	15: ("Left Flipper", "LEFT FLIPPER (50v RED/YEL)", "coil", _FLIPPER_COIL, "GRY-YEL / RED-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8"),
	16: ("Right Flipper", "RIGHT FLIPPER (50v RED/YEL)", "coil", _FLIPPER_COIL, "BLU-YEL / RED-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9"),
	17: ("Egg Flasher", "FLASH: IN EGG*1", "flasher", "#906 Bulb / 165-5004-00", *_FLASH, "VIO-BRN", "J7-P2"),
	18: ("Snagger Motor", "SNAGGER DRIVER", "motor", "JUST MOTOR / 041-5059-03", *_LV, "VIO-RED", "J7-P3"),
	19: ("Snagger Motor Relay", "SNAGGER MOTOR RELAY", "relay", "DC RELAY BD / 520-5066-00", *_LV, "VIO-ORG", "J7-P4"),
	20: ("Drop Target Down", "DROP TARGET DOWN", "coil", "32-1800 / 090-5031-00", *_LV, "VIO-YEL", "J7-P6"),
	21: ("Dino Egg", "DINO EGG", "coil", "24-940 / 090-5036-00T", *_LV, "VIO-GRN", "J7-P7"),
	22: ("Left Ramp Flashers", "FLASH: L RAMP*2", "flasher", _BULB, *_FLASH, "VIO-BLU", "J7-P8"),
	23: ("Pop Bumper Flashers", "FLASH: POPS*3", "flasher", _BULB, *_FLASH, "VIO-BLK", "J7-P9"),
	24: ("Optional Coin Meter", "OPTIONAL COIN METER", "coil", "5v Meter (If Required)", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	25: ("San Diego Flasher", "FLASH SAN DIEGO*1", "flasher", _BULB, *_FLASH, "BLK-BRN", "J6-P1"),
	26: ("Lower Right Flasher", "FLASH LWR RT*1", "flasher", _BULB, *_FLASH, "BLK-RED", "J6-P2"),
	27: ("Middle Right Flashers", "FLASH MID RT*2", "flasher", _BULB, *_FLASH, "BLK-ORG", "J6-P3"),
	28: ("Top Right Flasher", "FLASH TOP RT*1", "flasher", _BULB, *_FLASH, "BLK-YEL", "J6-P4"),
	29: ("Top Left Flasher", "FLASH TOP LT*1", "flasher", _BULB, *_FLASH, "BLK-GRN", "J6-P5"),
	30: ("Middle Left Flashers", "FLASH MID LT*2", "flasher", _BULB, *_FLASH, "BLK-BLU", "J6-P6"),
	31: ("Lower Left Flasher", "FLASH LWR LT*1", "flasher", _BULB, *_FLASH, "BLK-VIO", "J6-P7"),
	32: ("Right Ramp Flashers", "FLASH R RAMP*2", "flasher", _BULB, *_FLASH, "BLK-GRY", "J6-P8"),
}
CABINET_Q = {6: ("cabinet.shaker", "used"), 8: ("cabinet.token-dispenser", "optional"), 24: ("cabinet.coin-meter", "optional")}
FLASHER_BULBS = {22: 2, 23: 3, 27: 2, 30: 2, 32: 2}
PUBLIC_BINDING = {15: 48, 16: 46}
_KICKS = "no callback; the {} kicks by itself"
SOLENOID_SCRIPT = {
	1: "bsTrough.SolOut (line 37)", 2: "bsLaunch.SolOut (line 38)", 3: "DTdrop.SolDropUp (line 141)", 4: "bsScoop.SolOut (line 40)", 5: "the cvpmMagnet mOrbitMagnet reads it by itself (line 165)",
	7: "solSmagnet (lines 43 and 216), which lets a kicker on the arm take the ball and puts it into the scoop 4 s later", 14: "SolPFMagnet (lines 49 and 207)", 17: "EggFlash (lines 53 and 197)",
	18: "Solsnagger (lines 54 and 225) and the cvpmMech Snagger (line 144)", 19: "Solsnaggerrelay (lines 55 and 235) and the cvpmMech Snagger (line 145)", 20: "DTdrop.SolHit (line 56)", 21: "SolEggout (lines 58 and 292)",
	**{n: _KICKS.format("bumper object") for n in (9, 10, 11)}, **{n: _KICKS.format("slingshot wall") for n in (12, 13)},
	15: "SolLFlipper, a callback on sLLFlipper, public 48 (line 72)", 16: "SolRFlipper, a callback on sLRFlipper, public 46 (line 71)",
	22: "lamp 122 (line 59)", 23: "lamp 123 (line 60)", **{n: f"lamp {76 + n} (line {36 + n})" for n in range(25, 33)},
}
SOLENOID_NOTES = {
	1: "Lifts the ball at opto 15 into the shooter lane.", 2: "Strikes the ball in the shooter lane; the machine has no plunger. The assembly page prints the coil with the ending 00B.",
	3: "Raises the target in front of the Humvee. In the runs the ROM fired it about 0.45 s after a hit, and after a snag as soon as the arm was home.",
	4: "Throws the ball out of the scoop below the egg. The chart prints the control wire BRY-YEL; the board's wiring page and the Single Coil Test have BRN-YEL.",
	5: "A magnet below the middle of the rear lane, where the two orbits and the inner loop meet. The ROM pulses it for 0.6 s with an orbit switch while a lock is lit: it stops the ball, which then rolls back down the inner loop instead of round the orbit. It has a 3A fuse of its own below the playfield.",
	6: "In the cabinet, on the Shaker Motor Board 520-5065-00. The chart gives its supply as \"16v AC 12v DC\". In the runs it followed bumpers, slingshots, spinners, ramps and the drop target.",
	7: "Hangs in the head of the Snagger's arm. The ROM turns it on when the arm lies on the board, so it takes the ball from the playfield magnet, and off when the arm is home, so the ball drops into the Humvee.",
	8: "Fitted only with a token dispenser. The chart gives no coil. The service menu's FIRE KNOCKER pulsed this output; the machine has no knocker in its parts lists.",
	14: "Holds the ball in front of the lowered drop target until the arm takes it. In the runs the ROM let go as the pickup magnet came on. It has a 3A fuse of its own below the playfield.",
	17: "The only #906 bulb, in the head of the baby T-Rex inside the egg.",
	18: "Runs the motor of the arm, 20v DC and 9 RPM, through the relay board. Off the relay the arm unfolds, with the relay it folds back. Two limit switches 180-5052-00 in the motor's leads are only a fail-safe; the ROM reads the optos 35 and 36. The coil test doesn't drive it: step 18 prints USE SNAGGER TEST.",
	19: "A relay board below the playfield whose two changeover contacts reverse the motor's leads. It does nothing while 18 is off.",
	20: "A trip coil that lets the target fall. In the runs the ROM fired it 3 s after the playfield magnet had come on, with the ball held in front of the target.",
	21: "Pushes a shaft up through the board against the baby T-Rex, which lifts the hinged front half of the shell. Short pulses shake the egg; in the run the hatching held it for more than a second.",
	22: "Two bulbs below the one insert in the mouth of the left ramp.", 23: "Three bulbs below the board, each under an insert among the bumpers. The board's wiring page draws two of them.",
	24: "Fitted only with the optional coin meter; the ROM pulses it for each coin in the runs.",
	25: "One bulb below the insert San Diego, beside the lamps 6 and 7.", 27: "Two bulbs under the clear domes that the manual lists with the right ramp's exit.", 30: "Two bulbs under the clear domes that the manual lists with the left ramp.",
	31: "The board's wiring page calls it Super JP.", 32: "Two bulbs below the one insert in the mouth of the right ramp.",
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
	notes = f'Matrix column {column + 1}, row {row + 1}. Printed "{printed}", {mounting}, {part if part == _NO_PART else f"part {part}"}. The ROM\'s Switch Test shows this name{" without S-U" if part == _RAPTOR else ""} and these wires.'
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
	if address in (4, 5, 6, 54, 55, 56):
		refs += (VPM_LIBRARY_SOURCE,)
	extra: dict[str, Any] = {"normally_closed": False, "pulse": pulse, **common}
	if roles:
		extra["roles"] = list(roles)
	if address in (12, 13, 14, 15, 35):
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
		physical["part_number"] = "180-5160-00"
		other = {82: "45 and 46, the right flipper", 84: "47 and 48, the left flipper"}[address]
		notes += f" Public 1 is a pressed button. In the harness runs holding it during a game drove public {other}; after a tilt nothing."
		refs += (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)
	else:
		notes += " Public 1 is a pressed button. The service-test runs navigated the Portals menu with it."
		refs += (RUNTIME_SOURCE,)
	if address != -3:
		notes += " The matrix page prints CN6-P1 and P11 as the ground of all dedicated inputs; "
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
		"The matrix page prints dedicated input 5 NOT USED, wire GRY-GRN at CN6-P7, and so does the ROM's Dedicated Switch Test. The game has two flippers, each on its own button, and holding 88 in a game moved nothing.",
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
def _q_output(number: int) -> dict[str, Any]:
	address = PUBLIC_BINDING.get(number, number)
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	aliases = (("pinmame.solenoid", str(address)), ("manual.address", f"Q{number}"))
	label, printed, kind, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	physical: dict[str, Any] = {"part_number": part.split(" / ")[-1]} if " / " in part and kind != "relay" else {}
	if kind == "flasher":
		physical["quantity"] = FLASHER_BULBS.get(number, 1)
	if kind == "relay":
		physical["assembly_part_number"] = part.split(" / ")[-1]
	notes = f'Coil chart row #{f"F{number - 24}" if number > 24 else number} "{printed}", {part}. '
	if number == 18:
		notes += "The ROM's Single Coil Test shows these wires."
	elif number in PUBLIC_BINDING:
		notes += f"Step {number} of the ROM's Single Coil Test shows this name and fires public {address - 1} and {address}."
	else:
		notes += f"Step {number} of the ROM's Single Coil Test fires public {address} under this name."
	if number in SOLENOID_NOTES:
		notes += f" {SOLENOID_NOTES[number]}"
	if number in PUBLIC_BINDING:
		side = "left" if number == 15 else "right"
		notes += (
			f" se.c masks Q{number} off public {number} and publishes it as the {side} flipper: public {address} is the coil to bind and "
			f"{address - 1} is its drive state, not a second winding. The CPU applies 40 ms, then 1 ms every 12 ms while the button is held. "
			"RED-YEL is the supply in front of the coil's own 3A fuse, the other wire the one behind it."
		)
	if number in SOLENOID_SCRIPT:
		notes += f" Table script: {SOLENOID_SCRIPT[number]}."
		refs += (SCRIPT_SOURCE,)
	extra: dict[str, Any] = {}
	availability = "used"
	if number in CABINET_Q:
		role, availability = CABINET_Q[number]
		extra = {"roles": [role], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)}
		physical["location"] = "cabinet"
	return _device(
		q_id(number), label, kind, SOLENOID_GROUP, address, availability, refs, notes, physical=physical, aliases=aliases,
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
		"PinMAME's own state, not transistor Q15: se.c sets it while the ROM's flipper-enable byte is non-zero. It watches jplstw22 alone: in its runs the state rose 0.3 s after the first ball had reached the shooter lane and fell on a tilt. In the run of jplstw20 it stayed 0."
	), VPM_LIBRARY_SOURCE, RUNTIME_SOURCE, *(item[1] for item in OTHER_VERSIONS.values())))
	items.append(_virtual(16, "remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "unused", "se.c moves transistor Q16 to 45/46 and nothing else drives 16."))
	for address, side, number in ((45, "Right", 16), (47, "Left", 15)):
		items.append(_virtual(address, f"{side.lower()}-flipper-drive-state", f"{side} Flipper Drive State", "used", (
			f"The accumulated drive of transistor Q{number}. It rises and falls with public {address + 1}, where the one {side.lower()} flipper coil is bound."
		), RUNTIME_SOURCE))
	for address in (*range(33, 45), 49, 50):
		items.append(_virtual(address, "reserved", f"Reserved Address {address}", "unused", (
			"PinMAME's simulated ball shooter; this machine's auto launch is public 2." if address == 49 else "Nothing in se.c drives this address for these drivers, whose record has no auxiliary board." if address < 37 else "Nothing in se.c drives this address for these drivers."
		)))
	return sorted(items, key=lambda item: item["binding"]["device"])


# --- Lamp data ---------------------------------------------------------------------------------------
# address -> (label, printed name)
LAMPS: dict[int, tuple[str, str]] = {
	1: ("Tower Raptor", "TOWER: RAPTOR"), 2: ("Tower Baby T-Rex", "TOWER: BABY T-REX"), 3: ("Tower GPS", "TOWER: GPS"), 4: ("Tower Site B", "TOWER: SITE B"),
	5: ("Tower Mobile Lab", "TOWER: MOBILE LAB"), 6: ("Tower San Diego Left", "TOWER: SAN DIEGO"), 7: ("Tower San Diego Right", "TOWER: SAN DIEGO"), 8: ("Shoot Again", "SHOOT AGAIN"),
	9: ("Raptor First R", "( R ) APTOR"), 10: ("Raptor A", "R ( A ) PTOR"), 11: ("Raptor P", "RA ( P ) TOR"), 12: ("Raptor Last R", "RAPTO ( R )"), 13: ("Raptor O", "RAPT ( O ) R"),
	14: ("Raptor T", "RAP ( T ) OR"), 15: ("Lost World", "LOST WORLD"), 16: ("Dinosaur Egg", "DINOSAUR EGG"), 17: ("Truck Dino 2", "TRUCK DINO 2"), 18: ("Truck Dino 3", "TRUCK DINO 3"),
	19: ("Truck Dino 4", "TRUCK DINO 4"), 20: ("Truck Dino 5", "TRUCK DINO 5"), 21: ("Truck Dino 1", "TRUCK DINO 1"), 22: ("T-Rex R", "T ( R ) EX"), 23: ("T-Rex X", "TRE ( X )"),
	24: ("T-Rex E", "TR ( E ) X"), 25: ("Lost", "LOST"), 26: ("Left Orbit Arrow", "LEFT ORBIT ARROW"), 27: ("Left Orbit Lock", "LEFT ORBIT LOCK"), 28: ("World", "WORLD"),
	29: ("Right Orbit Arrow", "RIGHT ORBIT ARROW"), 30: ("Right Orbit Lock", "RIGHT ORBIT LOCK"), 31: ("Left Top Lane", "LEFT TOP LANE"), 32: ("Right Top Lane", "RIGHT TOP LANE"),
	33: ("Site B B", "SITE ( B )"), 34: ("Site B E", "SIT ( E ) B"), 35: ("Site B T", "SI ( T ) E B"), 36: ("Site B I", "S ( I ) TE B"), 37: ("Site B S", "( S ) ITE B"),
	38: ("Extra Ball", "EXTRA BALL"), 39: ("Left Ramp Jackpot", "LEFT RAMP JACKPOT"), 40: ("Left Ramp GPS", "LEFT RAMP GPS"), 42: ("Right Ramp Jackpot", "RIGHT RAMP JACKPOT"),
	43: ("Right Ramp GPS", "RIGHT RAMP GPS"), 44: ("Pops Grow", "POPS GROW"), 45: ("Add Time", "ADD TIME"), 46: ("Raptor Inner Loop", "RAPTOR (INNER LOOP)"),
	47: ("Inner Loop Lock", "INNER LOOP LOCK"), 49: ("Left Turbo Bumper", "LEFT TURBO BUMPER"), 50: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER"),
	51: ("Right Turbo Bumper", "RIGHT TURBO BUMPER"), 54: ("T-Rex T", "( T ) REX"), 56: ("Launch Button", "LAUNCH BUTTON"),
}
# The cells that print a #44 bulb; every other lamp is a #555.
BAYONET_LAMPS = (21, 34, 35)
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U10"), ("YEL-RED", "J13-P8", "U11"), ("YEL-ORG", "J13-P7", "U12"), ("YEL-BLK", "J13-P6", "U13"), ("YEL-GRN", "J13-P5", "U14"), ("YEL-BLU", "J13-P4", "U15"), ("YEL-VIO", "J13-P3", "U16"), ("YEL-GRY", "J13-P1", "U17")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), ("RED", "J12-P11")]
LAMP_NOTES = {
	**{n: "One of the two bulbs under the one round insert San Diego." for n in (6, 7)},
	**{n: "On the bumper's body, under its clear cap." for n in (49, 50, 51)},
	56: "In the launch button on the front of the cabinet.",
}


def lamp_id(address: int) -> str:
	return f"lamp.{address}-{slug(LAMPS[address][0])}" if address in LAMPS else f"lamp.{address}-not-used"


def _lamp_line(address: int) -> int:
	"""Line of the table script's lamp update that writes the lamp; a bumper lamp has the line before it too."""
	return {49: 801, 50: 803, 51: 805, 54: 806, 56: 807}.get(address, 751 + address)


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
		bulb = "#44" if address in BAYONET_LAMPS else "#555"
		physical: dict[str, Any] = {"part_number": "165-5000-44" if address in BAYONET_LAMPS else "165-5002-00"}
		notes = f'Matrix row {row + 1}, column {column + 1}. Printed "{printed}", {bulb}. The ROM\'s Single Lamp Test shows this name and lights it.'
		if address in LAMP_NOTES:
			notes += f" {LAMP_NOTES[address]}"
		name = f"Light{address} and Light{address}a" if address in (49, 50, 51) else f"Light{address}"
		lines = f"lines {_lamp_line(address) - 1}-{_lamp_line(address)}" if address in (49, 50, 51) else f"line {_lamp_line(address)}"
		notes += f" Table script: {name} ({lines})."
		extra = {"roles": ["cabinet.launch-button-lamp"], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)} if address == 56 else {}
		if address == 56:
			physical["location"] = "cabinet"
		items.append(_device(lamp_id(address), label, "lamp", LAMP_GROUP, address, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE), notes, physical=physical, **common, **extra))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE),
		"One relay, driven by transistor Q200, switches 6.3v AC to the four fused circuits brown (F24), yellow (F25), green (F26) and violet (F27), so all of them follow public 0 together. The playfield has 35 #44 sockets of it: the bulb table counts 38 #44 bulbs "
		"there, three of which belong to the lamp matrix. The cabinet wiring page draws two more lamps in the coin door on the green circuit. The circuit page prints 7, 9, 13 and 9 bulbs, one more than these 37; no source shows where it would be. The fluorescent tube behind the backglass is not part of it. "
		"PinMAME publishes 9 for on and 0 for off; the ROM flashes the light at events. Table script: UpdateGI (lines 714-720).",
		aliases=(("pinmame.gi", "0"),), physical={"location": "playfield and coin door", "quantity": 37, "part_number": "165-5000-44"},
		wiring={"board": f"{IO_BOARD} G.I. relay", "driver_transistor": "Q200", "power_wire": "YEL / YEL-WHT", "power_connection": "J14-P1 to P6", "nominal_voltage_v": 6.3, "voltage_type": "ac"},
	)]


def displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd", "label": "Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32, "physical_location": "cabinet_or_service",
		"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE), "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE),
	}]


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
	return [
		_mechanism("trough", "Four-ball trough", "kicker", [q(1)], [s(12), s(13), s(14), s(15)],
			"Drained balls roll to the right. The first one rests in the beam of opto 15 on the up-kicker, the next three on the roller switches 14, 13 and 12, so four balls close all four. Q1 lifts the first ball into the shooter lane; the others roll down one place and 12 opens. "
			"In the multiball run the ROM repeated Q1 about every 3 s while a ball stayed in the beam.", manual_run, "500-6119-14"),
		_mechanism("auto-launch", "Auto launch", "kicker", [q(2)], [s(16)],
			"There is no plunger. The launch button (53) makes the ROM fire Q2, which strikes the ball that rests on switch 16; while 16 stayed closed it struck again 2.3 s later. In multiball the ROM launches by itself, within a second after 16 has closed. "
			"The lane ends half-way up the right side at a one-way gate.", run, "500-5477-01"),
		_mechanism("orbits", "Orbits, inner loop and orbit magnet", "diverter", [q(5)], [s(33), s(18), s(19), s(34), s(17), s(47), s(48)],
			"The outer orbit runs up the left side through spinner 33 and over 18, along the rear and down the right side over 19 and through spinner 34, or the other way. The inner loop is a second lane between the left orbit and the Humvee; its rear end with switch 17 joins the orbit. The two top lanes 47 and 48 lead from the rear to the bumpers. "
			"The orbit magnet Q5 lies below the middle of the rear lane. While a lock is lit, 18 or 19 makes the ROM energize it for 0.6 s: it stops the ball, which then rolls down the inner loop past gate 37. Without a lit lock a ball runs round.", run, "515-6142-00"),
		_mechanism("drop-target", "Drop target", "drop_target_bank", [q(3), q(20)], [s(29)],
			"A single drop target stands in front of the Humvee. A hit drops it and closes 29. Each hit lights one more of the five dinosaurs 17 to 21 and the ROM raises it again with Q3 about 0.45 s later. Two dinosaurs were lit at the start of the game in the run, so three hits lit the three locks. "
			"For a lock the ROM drops it itself with the trip coil Q20, because the Snagger's arm unfolds over it.", run, "500-6207-00-53"),
		_mechanism("snagger", "Humvee and Snagger", "motorized", [q(14), q(18), q(19), q(7)], [s(37), s(35), s(36)],
			"A hinged arm on the hood of a toy Humvee picks the ball up from the board and drops it into the truck. The sequence in the runs: the ball rolls down the inner loop past gate 37. About 0.85 s later the playfield magnet Q14 comes on and holds the ball in front of the drop target. 3 s later Q20 drops the target, and about 0.7 s after that Q18 starts the motor. "
			"The arm leaves home (35 opens), unfolds and lies down on the board with its magnet over the ball (36 closes). 0.1 to 0.2 s later the pickup magnet Q7 and the relay Q19 come on, which reverses the motor, and Q14 lets go. The arm folds back (36 opens, 35 closes), then Q18, Q19 and Q7 go off together and Q3 raises the target. "
			"The ball falls through the hole in the truck into an under-trough and rolls to the scoop. The motor turns at 9 RPM, half a turn for either way. By the manual the motor doesn't run while the target is up, and two limit switches cut it off if an opto fails.", run, "515-6716-00-53",
			[{"id": "position.home", "label": "Home, folded up over the Humvee", "sensors": [s(35)]}, {"id": "position.down", "label": "Down, flat on the playfield", "sensors": [s(36)]}]),
		_mechanism("scoop", "Power scoop", "kicker", [q(4)], [s(46)],
			"The scoop below the egg takes the shots into its mouth and the balls that the Humvee drops into the under-trough. A ball in it closes 46. The ROM first plays its display and shakes the egg, and then throws the ball out with Q4, in the runs 1.4 s after a snagged ball and 2 to 9 s after a shot.", run, "500-5862-00"),
		_mechanism("egg", "Dinosaur egg", "toy", [q(21)], [],
			"A large white egg stands on the cap of the bottom bumper above the scoop. Q21 pushes a shaft up through the board against a baby T-Rex inside, which lifts the hinged front half of the shell; the shell's weight closes it. The ROM pulses Q21 three times together with the flash lamp Q17 in the puppet's head for every ball in the scoop. "
			"The third shot of the run hatched the egg: Q21 stayed on for more than a second while Q17 flashed.", run, "500-6201-00-53"),
		_mechanism("left-ramp", "Left ramp", "other", [], [s(21), s(22)],
			"It starts at the middle of the board, passes gate 21, turns to the left at the rear, passes gate 22 and runs down the left side to a hole over the left return lane. A shot counts when 21 and 22 close one after the other.", run, "500-6209-00-53"),
		_mechanism("right-ramp", "Right ramp", "other", [], [s(23), s(24)],
			"It starts right of the egg, passes gate 23, turns to the left over the bumpers, passes gate 24, crosses over its own mouth and runs down the right side to a hole over the right return lane. A shot counts when 23 and 24 close one after the other.", run, "515-6561-00 / 515-6562-00"),
		_mechanism("shaker", "Shaker motor", "motorized", [q(6)], [],
			"A motor with two weights shakes the cabinet. In the runs the ROM ran it with bumpers, slingshots, spinners, ramps and the drop target.", manual_run, "515-5893-00"),
		_mechanism("left-flipper", "Left flipper", "other", [q(15)], [d(84), d(83)],
			"One 22-1080 coil on Q15, public 48. Button 84 makes the CPU apply 50v DC for 40 ms, then 1 ms every 12 ms. The end-of-stroke contact 83 opens at the top of the stroke and closes again if a ball pushes the bat back, which repeats the 40 ms pulse.",
			(*manual_run, CORE_SOURCE), "500-5944-12"),
		_mechanism("right-flipper", "Right flipper", "other", [q(16)], [d(82), d(81)],
			"One 22-1080 coil on Q16, public 46, driven like the left one from button 82, with end-of-stroke contact 81.", (*manual_run, CORE_SOURCE), "500-5944-02"),
		_mechanism("left-slingshot", "Left slingshot", "kicker", [q(12)], [s(59)], "Either of two blade switches behind the rubber closes 59 and the ROM fires Q12.", manual_run, "500-5849-01"),
		_mechanism("right-slingshot", "Right slingshot", "kicker", [q(13)], [s(62)], "Either of two blade switches behind the rubber closes 62 and the ROM fires Q13.", manual_run, "500-5849-01"),
		*(_mechanism(f"{suffix}-bumper", f"{suffix.capitalize()} turbo bumper", "kicker", [q(coil)], [s(switch)],
			f"A ball on the skirt closes {switch} and the ROM fires Q{coil}, which pulls the ring down. Lamp {switch} lights the cap.", manual_run) for suffix, coil, switch in (("left", 9, 49), ("bottom", 10, 50), ("right", 11, 51))),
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
	"switch-locations": f"{_PDF} page 36, crop box 0.02,0.06,0.45,0.73, scanned page rendered at its native resolution (embedded image xref 141, 912px across 7.60in), rendered at 120 dpi, grayscale, 393x885 WebP quality 40",
	"coil-locations": f"{_PDF} page 38, crop box 0.05,0.06,0.5,0.73, scanned page rendered at its native resolution (embedded image xref 149, 912px across 7.60in), rendered at 120 dpi, grayscale, 411x885 WebP quality 40",
	"flash-locations": f"{_PDF} page 37, crop box 0.05,0.4,0.97,0.91, scanned page rendered at its native resolution (embedded image xref 145, 918px across 7.65in), rendered at 120 dpi, grayscale, 846x675 WebP quality 40",
	"lamp-locations": f"{_PDF} page 42, crop box 0.27,0.22,0.71,0.9, scanned page rendered at its native resolution (embedded image xref 165, 912px across 7.60in), rendered at 120 dpi, grayscale, 402x898 WebP quality 40",
	"playfield-sockets-below": f"{_PDF} page 83, crop box 0.07,0.1,0.57,0.79, scanned page rendered at its native resolution (embedded image xref 329, 931px across 7.76in), rendered at 120 dpi, grayscale, 466x911 WebP quality 40",
	"gi-wiring": f"{_PDF} page 104, crop box 0.02,0.1,0.95,0.93, scanned page rendered at its native resolution (embedded image xref 413, 944px across 7.87in), rendered at 120 dpi, grayscale, 879x1090 WebP quality 30",
	"flipper-circuit": f"{_PDF} page 106, crop box 0.03,0.13,0.95,0.89, scanned page rendered at its native resolution (embedded image xref 421, 944px across 7.87in), rendered at 120 dpi, grayscale, 869x998 WebP quality 30",
	"snagger": f"{_PDF} page 2, crop box 0.2,0.34,0.95,0.8, scanned page rendered at its native resolution (embedded image xref 4, 947px across 7.89in), rendered at 120 dpi, grayscale, 711x601 WebP quality 35",
	"cabinet-wiring": f"{_PDF} page 111, crop box 0.05,0.02,0.97,0.65, scanned page rendered at its native resolution (embedded image xref 441, 947px across 7.89in), rendered at 120 dpi, grayscale, 872x829 WebP quality 25",
	"mechanism-assemblies": f"{_PDF} page 95, crop box 0.06,0.04,0.97,0.39, scanned page rendered at its native resolution (embedded image xref 377, 957px across 7.98in), rendered at 120 dpi, grayscale, 872x460 WebP quality 40",
}


def _excerpt(name: str, locator: str, *, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	path = EXCERPT_ROOT / f"{name}.md"
	record: dict[str, Any] = {"id": f"excerpt.the-lost-world.{name}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path)}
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
	rights = {"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "Bigus (MOD 2.0); Edizzle (PM5 table)"}
	count, size, digest = EXTRACTION
	return [
		{
			"id": TABLE_SOURCE, "kind": "vpx_table", "known_working": True, "uri": table_uri + quote(TABLE_NAME), "original_filename": TABLE_NAME, "sha256": TABLE_SHA256,
			"locator": (
				f"Retained VPX recreation by Edizzle in the version Bigus MOD 2.0. Playfield bounds {TABLE_BOUNDS}; normalized coordinates are x/{PLAYFIELD_WIDTH:g} and "
				f"y/{PLAYFIELD_HEIGHT:g}. Its playfield picture shows the board without its parts. Object seed {register.SPATIAL_SEED}."
			), **rights,
		},
		{
			"id": SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True, "uri": table_uri + quote(f"{folder}/script.vbs"), "original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": "Embedded script of the retained table: game name jplstw22, sega.vbs 3.26. Known defects: it takes the ball from the board with a kicker on the arm and puts it into the scoop 4 s later by a timer, leaves target 45 dead while the playfield magnet is on, and has a few lights and a gate off their places.", **rights,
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
	family = "families/opdb/g4kbl.json"
	printed = {"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Sega Pinball, Inc.; hosted by the Internet Pinball Database"}
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for jplstw22 and its clone.", "license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c lines 254-268 (GEN_WS, display 128x32, no expansion board; ROM sets and drivers jplstw22 and jplstw20); "
				"src/wpc/se.c switch_r (~core_getSwCol), dedswitch_r (81-84 and 88), dip_r, se_solenoid_w (Q15 and Q16 moved to 47 and 45), the fast-flip watch for jplstw22 (lines 396-397, public 15), "
				"the #89 bulb model of 17, 22-23 and 25-32 (lines 476-479), the G.I. relay at gi[0] and the memory-protect gate on -3; src/wpc/core.c core_updateSw, which rewrites end-of-stroke inputs 81 and 83."
			),
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "controllers/pinmame/whitestar.json"),
			"locator": "Whitestar public switch, DIP, solenoid, lamp and GI address rules and notes", "license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_IPDB_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=4136", "sha256": IPDB_CAPTURE_SHA256, "acquired_at": "2027-01-01T18:16:22Z",
			"locator": (
				"IPDB machine 4136: Sega Pinball, June 1997, model 53, Whitestar, 2 flippers, 3 bumpers, 2 rollunder spinners, 1 drop target and a large egg with a baby T-Rex; design by John Borg. "
				f"Retained at {manuals_uri}ipdb-4136.html."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
		},
		{
			"id": IDENTITY_OPDB_SOURCE, "kind": "human_review", "uri": f"internal:{family}", "revision": "repository", "sha256": _file_sha256(ROOT / family),
			"locator": "Committed OPDB family G4kBL, whose one machine is G4kBL-MLndo", "license": "NOASSERTION", "attribution": "Open Pinball Database contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": IPDB_FILES + MANUAL_ORIGINAL_NAME, "original_filename": MANUAL_ORIGINAL_NAME, "sha256": MANUAL_SHA256, "acquired_at": "2027-01-01T18:16:25Z",
			"locator": f"Sega The Lost World: Jurassic Park game manual with schematics, 146 scanned pages without text, IPDB machine 4136's file, retained as {manuals_uri}{MANUAL_ORIGINAL_NAME}. Printed page numbers are 15 lower than PDF pages.",
			**printed, "excerpts": [_excerpt(name, locator) for name, locator in MANUAL_EXCERPTS.items()],
		},
		{
			"id": CARDS_SOURCE, "kind": "manual", "uri": IPDB_FILES + CARDS_ORIGINAL_NAME, "original_filename": CARDS_ORIGINAL_NAME, "sha256": CARDS_SHA256, "acquired_at": "2027-01-01T18:16:26Z",
			"locator": f"Sega instruction cards 755-5153-XX in several languages, retained as {manuals_uri}{CARDS_ORIGINAL_NAME}", **printed,
			"excerpts": [_excerpt("instruction-card", "Card 755-5153-00 USA, read from its copy on PDF page 21 of the game manual")],
		},
		*_table_sources(),
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/libraries/vpinmame-3.61/sega.vbs", "original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": f"VPinMAME Sega/Stern Whitestar script library the table loads, retained beside core.vbs (SHA-256 {VPM_CORE_SHA256}).",
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs lines 20-39 (constants), 52-69 (DIP form) and 72-88 (key handler)", credit="curator, quoted from the library file")],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/jplstw22.zip", "revision": "2.02", "sha256": ROM_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive with the pinned jplstw22 2.02 ROM set; identifies the ROM the harness booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Sega Pinball game code",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_EVIDENCE_PATH),
			"locator": (
				f"{len(runtime.DOCUMENTS[RUNTIME_EVIDENCE_PATH][2])} LibPinMAME harness runs of jplstw22 2.02 (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}...) from empty NVRAM with built-in mechanisms off: "
				f"{_runs(RUNTIME_EVIDENCE_PATH)}. Scenarios are under tools/harness-scenarios/whitestar; tools/the_lost_world_runtime_evidence.py derives the evidence."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		*_other_sources(),
		*register.sources(ROOT),
	]


MANUAL_EXCERPTS = {
	"switch-matrix": "PDF page 7, switch matrix grid and dedicated switches, with the part numbers of PDF page 36",
	"switch-locations": "PDF page 36, printed page 21, switch location drawing",
	"lamp-matrix": "PDF page 7, lamp matrix grid",
	"lamp-locations": "PDF page 42, printed page 27, lamp location drawing",
	"coil-table": "PDF pages 9, 39 and 40, Coils Detailed Chart Table",
	"coil-locations": "PDF page 38, printed page 23, coil location drawing",
	"flash-locations": "PDF page 37, printed page 22, flash lamp location drawing",
	"gi-wiring": "PDF page 104, printed page 89, General Illumination Detailed Wiring Diagram",
	"playfield-sockets-below": "PDF pages 83 and 84, printed pages 68 and 69, sockets, boards and assemblies from below",
	"bulbs-and-sockets": "PDF pages 80-82, printed pages 65-67, bulbs and sockets",
	"flipper-circuit": "PDF page 106, printed page 91, 2-Flipper Circuit Wiring Diagram",
	"snagger": "PDF pages 2, 45 and 96, Snagger adjustment, tests and problem table",
	"opto-boards": "PDF pages 107 and 109, printed pages 92 and 94, trough and Snagger opto boards",
	"cabinet-wiring": "PDF pages 111 and 71, printed pages 96 and 56, cabinet and coin door wiring and cabinet parts",
	"mechanism-assemblies": "PDF pages 85-99 and 70, printed pages 70-84 and 55, assembly drawings and part tables",
	"game-rules": "PDF pages 20 and 22-25, printed pages 5 and 7-10, overview and game rules",
}


# --- Build ---------------------------------------------------------------------------------------------
def build(measured: dict[str, Any]) -> dict[str, Any]:
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": NAME, "manufacturer": "Sega", "year": 1997, "kind": "physical_pinball", "model_number": "53", "ipdb_id": 4136, "opdb_id": "G4kBL-MLndo",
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
	"gate-37": "The hanging wire of the inner loop's gate", "spinner-33": "The left spinner", "spinner-34": "The right spinner",
}


def _page(key: str) -> str:
	name = register.PAGES[key]
	return name[0].upper() + name[1:]


def render_spatial_report(report: dict[str, Any]) -> str:
	figures, extraction = report["register"], report["extraction"]
	lines = [
		f"# {NAME} (Sega, 1997) spatial audit", "",
		f"- {TABLE_NAME}: table `{TABLE_SHA256}`, script `{SCRIPT_SHA256}`, {extraction['file_count']}-file extraction manifest `{extraction['manifest_sha256']}`.", f"- Manual `{MANUAL_SHA256}`.", "",
		f"The table has the bounds `{TABLE_BOUNDS}`. Table coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}, rounded to at most six places.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record. Each device's note says how its place was found.", "",
		"## Pages", "", f"Every measured part agrees with its check within {figures['limit']} of the playfield and lies inside the controls of its page. {figures['limit_reason'].rstrip('.')}. The register is `{figures['seed']}`, the tool `tools/the_lost_world_register.py`.", "",
	]
	for name, page in figures["pages"].items():
		fit = f" {page['controls']} controls; leaving each out in turn misses by at most {page['leave_one_out_max']:.4f}." if "leave_one_out_max" in page else ""
		lines.append(f"- **{name}:** {page['locator'].rstrip('.')}.{fit}")
	lines += ["", "## Parts on an assembly", "", "An assembly's own view shows where a switch sits in it. These views were laid on a drawing of the whole playfield by a similarity through points that both show.", ""]
	for name, item in figures["insets"].items():
		seen = item["seen"]
		shown = f"{_page(seen['page'])} shows the part" if "page" in seen else f"The table's {seen['object']} lies"
		lines.append(f"- **{name}:** {item['locator'].rstrip('.')}. The view fits within {item['view_off']:.4f}. {shown} {seen['offset']:.3f} away.")
	lines.append(f"- **trough:** {figures['along']['trough']['locator']}")
	lines += ["", f"These parts rest on one drawing alone: {', '.join(f'`{name}`' for name in figures['drawn'])}. Their notes say so, and no source disagrees.", "", "## Parts above the board", "", "Photographs settle their places: the lines of sight of each part meet above the board.", ""]
	for name, item in figures["raised"].items():
		machines = "one machine" if item["machines"] == 1 else f"{item['machines']} machines"
		check = item["check"]
		lines.append(
			f"- **{name}:** {_RAISED[name]}, at ({item['x']}, {item['y']}), {item['height']:.0f} table units above the board, by {len(item['photographs'])} photographs of {machines}. Every mixture of two readers' points and of the lenses that the controls allow "
			f"stays within {item['mixed']:.3f}, all errors at once in the worst directions within {item['worst']:.3f}. {_page(check['page']) if 'page' in check else 'The object ' + check['object'] + ' of the table'} has it {check['offset']:.3f} away."
		)
	lines += ["", "## Objects of the table that stand elsewhere", "", "These objects of the table lie farther than the limit from the measured place of their part, so they check nothing.", ""]
	for name, item in figures["table_misses"].items():
		lines.append(f"- **{name}:** {item['offset']:.3f} from `{item['position']}`.")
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
