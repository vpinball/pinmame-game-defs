"""Curate the physical Sega The X Files (1997) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and takes the placements from ``the_x_files_register.py``, which computes them from committed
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
import the_x_files_register as register  # noqa: E402
import the_x_files_runtime_evidence as runtime  # noqa: E402


MACHINE_ID = "sega.the-x-files.1997"
NAME = "The X Files"
SLUG = "the-x-files-1997"
DEFINITION_PATH = ROOT / f"machines/author-ready/sega/{SLUG}.json"
STALE_PARTIAL_PATH = ROOT / f"machines/partial/sega/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/sega/{SLUG}.md"
KNOWLEDGE_SEED_PATH = ROOT / f"tools/seeds/sega/{SLUG}.md"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/sega/{SLUG}.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / f"reports/spatial/sega/{SLUG}.md"
RUNTIME_EVIDENCE_PATH = f"evidence/runtime/whitestar/{SLUG}-service-tests-and-gameplay.json"
RUNTIME_204_PATH = f"evidence/runtime/whitestar/{SLUG}-2-04-flippers.json"
RUNTIME_200_PATH = f"evidence/runtime/whitestar/{SLUG}-2-00-flippers.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_IPDB_SOURCE = "ipdb.4137.the-x-files"
IDENTITY_OPDB_SOURCE = "opdb.g4jpq.the-x-files"
MANUAL_SOURCE = register.MANUAL_SOURCE
CARDS_SOURCE = "cards.sega.the-x-files.1997"
TABLE_SOURCE = register.TABLE_SOURCE
SCRIPT_SOURCE = TABLE_SOURCE.replace("vpx-table.", "vpx-script.")
EXTRACTION_SOURCE = TABLE_SOURCE.replace("vpx-table.", "vpx-extraction.")
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.the-x-files.service-tests-and-gameplay"
# PinMAME set -> (version, evidence source, evidence document, ROM source, SHA-256 of the archive)
OLDER_VERSIONS = {
	"xfiles2": ("2.04", "runtime.the-x-files.2-04", RUNTIME_204_PATH, "rom.sega.the-x-files.2-04", "8e59bc6cb780696e6e2c2f966147f2a9f52839a8bfa7cfccc4a2749d970a94e9"),
	"xfiles20": ("2.00", "runtime.the-x-files.2-00", RUNTIME_200_PATH, "rom.sega.the-x-files.2-00", "7ff477866d85f0a441d3186953bae5f972fa1b1b336a08065bb716d8ce95bc2d"),
}
ROM_SOURCE = "rom.sega.the-x-files.3-03"

RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "0d34f4e9eb0f1f3fa97032aac0608c46c0a911d8234edd3ad94b85d0fcbcde18"

PLAYFIELD_WIDTH = 1024.0
PLAYFIELD_HEIGHT = 2325.0
TABLE_BOUNDS = "left=0 top=0 right=1024 bottom=2325"
TABLE_NAME = "The X Files (Sega 1997).vpx"
TABLE_SHA256 = "62b85c78ba0e02c1ab474e440559cb06026713d7129ae19769ad924750f1e990"
SCRIPT_SHA256 = "73be59842588e40cae9c3ab77e979d9ae385e39bd6761df00aabf75c209188de"
# files, bytes and manifest SHA-256 of the extracted table
EXTRACTION = (1242, 83142366, "1549950b71055e818963a6c978ca8237860ff6d4fb824b3a08fdcd473ac79513")

MANUAL_SHA256 = "f9815ae8f5e5ee4e2a7410d40183468af464a49eed78bbb898044d33d8575df7"
MANUAL_ORIGINAL_NAME = "Sega_1997_The_X_Files_Manual.pdf"
CARDS_SHA256 = "743c8e22f999c4e004a907ced5fac83b37b88bb9725338e10962f3b80bc68356"
CARDS_ORIGINAL_NAME = "Sega_X_Files_755_5146_XX.pdf"
IPDB_FILES = "https://www.ipdb.org/files/4137/"
IPDB_CAPTURE_SHA256 = "bdae063b06bb9fdad90d2e799b971b421fdd0d1fc0570779995819c92fe34624"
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
_SHARED = (
	"segames.c gives every driver the same hardware record, so routing, lamp columns, display and boards are identical. "
	"se.c watches the ROM's flipper-enable byte of drivers whose name begins with xfiles, so this driver publishes the game-on state at public 15."
)
_RUN = " A harness run shows the same flipper addresses, the same tilt and public 15 as with 3.03."
DRIVER_NOTES = {
	"xfiles": f"CPU 3.03 with the English display ROM 3.00. {_SHARED} It is the version the retained table loads.",
	"xfilesf": f"CPU 3.03, the same program as xfiles, with the French display ROM 3.00. {_SHARED}",
	"xfiles2": f"CPU 2.04 with the English display ROM 2.01. {_SHARED}{_RUN}",
	"xfiles20": f"CPU 2.00 with the English display ROM 2.00. {_SHARED}{_RUN}",
	"xfiles304": f"CPU 3.04, an unofficial change of 2023 to the program, with the display ROM of 3.03. It runs on the same boards. {_SHARED}",
}


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, grid text, location line, part cell, switch type, availability, roles, pulse)
MICRO, LEAF, OPTO, BUTTON = "microswitch", "leaf", "opto", "button"
_LEFT, _RIGHT, _GATE, _POP, _TARGET, _BLADE = "500-5706-00", "500-5707-00", "180-5087-00", "180-5015-03", "500-6138-02", "180-5057-00"
_BELOW, _ASSEMBLY, _RAMP, _DOOR = "on a bracket below the board", "on its assembly", "on the plastic ramp", "on the coin door"
_BEAM = "TRANS: 520-5082-00, REC: 520-5083-00"
SWITCHES: dict[int, tuple[str, str, str, str, str, str, tuple[str, ...], bool]] = {
	2: ("4th Coin Slot", "4TH COIN SLOT", _DOOR, "180-5024-00", "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT", _DOOR, "(Future Use)", "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT", _DOOR, "(Future Use)", "other", "optional", ("cabinet.coin.fifth",), True),
	12: ("4-Ball Trough 1 (Left)", "4-BALL TROUGH #1 (LEFT)", _ASSEMBLY, "180-5119-00", MICRO, "used", ("ball.position",), False),
	13: ("4-Ball Trough 2", "4-BALL TROUGH #2", _ASSEMBLY, "180-5119-00", MICRO, "used", ("ball.position",), False),
	14: ("4-Ball Trough 3", "4-BALL TROUGH #3", _ASSEMBLY, "180-5119-00", MICRO, "used", ("ball.position",), False),
	15: ("4-Ball Trough VUK Opto", "4-BALL TROUGH VUK OPTO", _ASSEMBLY, "TRANS: 520-5124-00, REC: 520-5125-00", OPTO, "used", ("ball.position",), False),
	16: ("Shooter Lane", "SHOOTER LANE", _BELOW, "500-5498-01", MICRO, "used", ("ball.position",), False),
	**{first + n: (f"{side} 3-Bank {place}", f"{side.upper()} 3-BANK {place.upper()}", _BELOW, _TARGET, LEAF, "used", (), True) for side, first in (("Left", 17), ("Right", 20)) for n, place in enumerate(("Bottom", "Mid", "Top"))},
	25: ("Left Ramp Enter", "LEFT RAMP ENTER", _RAMP, _GATE, MICRO, "used", ("ball.path",), True),
	26: ("Left Ramp Exit", "LEFT RAMP EXIT", _RAMP, _GATE, MICRO, "used", ("ball.path",), True),
	27: ("Right Ramp Enter", "RIGHT RAMP ENTER", _RAMP, _GATE, MICRO, "used", ("ball.path",), True),
	28: ("Right Ramp Exit", "RIGHT RAMP EXIT", _RAMP, _GATE, MICRO, "used", ("ball.path",), True),
	29: ("Left Top Lane", "LEFT TOP LANE", _BELOW, _LEFT, MICRO, "used", ("ball.path",), True),
	30: ("Middle Top Lane", "MIDDLE TOP LANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	31: ("Right Top Lane", "RIGHT TOP LANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	33: ("Left Orbit", "LEFT ORBIT", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	35: ("Right Orbit", "RIGHT ORBIT", _BELOW, _LEFT, MICRO, "used", ("ball.path",), True),
	37: ("Mini Loop Left", "MINI LOOP LEFT", _BELOW, _LEFT, MICRO, "used", ("ball.path",), True),
	38: ("Mini Loop Right", "MINI LOOP RIGHT", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	39: ("Shooter Under-Trough", "SHOOTER UNDERTROUGH", _ASSEMBLY, _BLADE, MICRO, "used", ("ball.path",), True),
	40: ("Trap Door Up", "TRAP DOOR UP", _ASSEMBLY, "180-5119-00", MICRO, "used", (), False),
	41: ("Under-Trough Top 1", "UNDERTROUGH TOP #1", _ASSEMBLY, _BLADE, MICRO, "used", ("ball.path",), True),
	42: ("Under-Trough Bottom 2", "UNDERTROUGH BOT #2", _ASSEMBLY, _BLADE, MICRO, "used", ("ball.path",), True),
	**{43 + n: (f"File Cabinet {place}", f"FILE CABINET {place.upper()}", _ASSEMBLY, "520-5155-00", OPTO, "used", (), False) for n, place in enumerate(("Top", "Middle", "Bottom"))},
	46: ("Magnet Opto", "MAGNET OPTO", _ASSEMBLY, _BEAM, OPTO, "used", ("ball.path",), True),
	47: ("File Cabinet Opto", "FILE CABINET OPTO", _ASSEMBLY, _BEAM, OPTO, "used", ("ball.path",), True),
	48: ("Super VUK", "SUPER VUK", _ASSEMBLY, "180-5052-00", MICRO, "used", ("ball.position",), False),
	**{49 + n: (f"{place} Turbo Bumper", f"{place.upper()} TURBO BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True) for n, place in enumerate(("Top", "Bottom", "Right"))},
	53: ("Launch Button", "LAUNCH BUTTON", "on the cabinet", "500-6121-46", BUTTON, "used", ("cabinet.launch",), False),
	54: ("Start Button", "START BUTTON", "on the cabinet", "500-6090-06", BUTTON, "used", ("cabinet.start",), False),
	55: ("Slam Tilt", "SLAM TILT (On Coin Door)", _DOOR, "180-5022-00", "tilt", "used", ("cabinet.slam-tilt",), True),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "inside the cabinet", "HANGER: 535-5319-00, CONTACT: 535-7563-01", "tilt", "used", ("cabinet.tilt",), True),
	57: ("Left Outlane", "LEFT OUTLANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	58: ("Left Return Lane", "LEFT RETURN LANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	59: ("Left Slingshot", "LEFT SLINGSHOT", _ASSEMBLY, "180-5054-00", LEAF, "used", (), True),
	60: ("Right Outlane", "RIGHT OUTLANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	61: ("Right Return Lane", "RIGHT RETURN LANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", _ASSEMBLY, "180-5054-00", LEAF, "used", (), True),
}
UNUSED_SWITCHES = (1, 8, 9, 10, 11, 23, 24, 32, 34, 36, 52, 63, 64)
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]
SWITCH_NOTES = {
	2: "By the cabinet wiring page a European coin door has this switch.",
	3: "Wired for a future coin slot; no switch is fitted.", 7: "Wired for a future coin slot; no switch is fitted.",
	15: "The beam crosses the up-kicker position at the right end of the trough. The manual's assembly page says that this ball's position is determined by the opto, so a 4-ball trough needs only three roller switches. Public 1 is a ball in the beam.",
	16: "The ball waits here for the auto launch; there is no plunger.",
	25: "A wire gate behind the flap of the left ramp.", 26: "A wire gate where the left ramp leaves its curl.",
	27: "A wire gate behind the flap of the right ramp.", 28: "A wire gate behind the rear bend of the right ramp.",
	37: "At the left mouth of the horseshoe lane behind the file cabinet.", 38: "At the right mouth of the horseshoe lane behind the file cabinet.",
	39: "A ball that falls through the opening in the lane at the right edge rolls over its blade to the super up-kicker.",
	40: "A roller switch on the trap door's bracket: public 1 while the door is up.",
	41: (
		"A ball that fell behind the file cabinet rolls over its blade. Matrix and location map put 41 into the plastic trough from the cabinet and 42 into the metal one under the trap door, and the ROM agrees: with a ball in the cabinet it answered 41 at once. "
		"The assembly pages name the two wiring harnesses the other way round, \"Switch 42 Cable\" on the plastic trough (PDF 96) and \"Switch 41 Cable\" on the metal one (PDF 97)."
	),
	42: "A ball that fell through the open trap door rolls over its blade. The assembly pages swap the names of this harness and the one of switch 41.",
	43: "Closed while the cabinet stands at the top, its rest position.", 44: "Closed while the cabinet stands halfway down.", 45: "Closed while the cabinet is down and a ball can run into its top drawer.",
	46: "A beam across the magnet in front of the cabinet. Public 1 is a ball in the beam.", 47: "A beam across the front of the cabinet. Public 1 is a ball in the beam.",
	48: "A ball that rests on the up-kicker closes it. All three troughs below the board end here.",
	54: "With credits, it starts a game or adds a player.",
}
_LINES = lambda first: f"its trigger holds it (lines {first}-{first + 1})"
SWITCH_SCRIPT = {
	**{n: "cvpmBallStack bsTrough (InitSw 0, 15, 14, 13, 12, line 84)" for n in (12, 13, 14, 15)},
	16: _LINES(167), **{n: f"its target pulses it (line {192 + n})" for n in range(17, 23)},
	25: _LINES(169), 26: _LINES(171), 27: _LINES(173), 28: _LINES(175), 46: _LINES(177), 47: _LINES(179), 29: _LINES(181), 30: _LINES(183), 31: _LINES(185),
	33: _LINES(187), 35: _LINES(191), 37: _LINES(195), 38: _LINES(197), 57: _LINES(199), 58: _LINES(201), 61: _LINES(203), 60: _LINES(205),
	39: "the hole's kicker pulses it (line 158)", 40: "SolTrapdoor sets it with coil 17", 41: "a trigger pulses it (line 161)", 42: "a trigger pulses it (line 160)",
	43: "cvpmMech mechFC, steps 131-135 of 135 (line 107)", 44: "cvpmMech mechFC, steps 67-69 (line 106)", 45: "cvpmMech mechFC, steps 0-4 (line 105)",
	48: _LINES(163), 49: "its bumper pulses it (line 152)", 50: "Bumper2 pulses it (line 153), but that object stands at the right bumper's place, so the table swaps 50 and 51", 51: "Bumper3 pulses it (line 154), but that object stands at the bottom bumper's place, so the table swaps 50 and 51",
	53: "the plunger key (lines 133, 141)", 56: "vpmNudge.TiltSwitch (line 79)", 59: "its slingshot pulses it (line 148)", 62: "its slingshot pulses it (line 149)",
}
# What the ROM did when a run closed the switch.
GAMEPLAY_RESPONSE = {
	5: "each coin gave four pulses on the optional coin meter output (24)",
	12: "opening it accompanied every serve; closed again at the end of a ball it stopped the game-on state about 3 s later",
	15: "the ROM kept firing the trough up-kicker (1) while this input was 0 and three balls lay on 12-14, and never before a game started while it was 1",
	16: "a ball on it raised the game-on state about 0.3 s later; in multiball the auto launch (2) fired about 0.8 s after it had closed",
	**{n: "the display asked to complete the targets for a larger Truth jackpot" for n in (17, 18, 19)}, **{n: "the display asked to complete the targets for a larger multiball jackpot" for n in (20, 21, 22)},
	26: "the ramp diverter (18) was energized within 0.1 s for 1.15 s", 28: "with the letters F-B-I complete it raised the trap door (17) at once and the display said SHOOT TRAP DOOR!!!",
	33: "as the first switch of a pass it energized the orbit diverter (19) for 0.6 s; after 35 it didn't", 35: "as the first switch of a pass it energized the orbit diverter (19) for 0.6 s; after 33 it didn't",
	37: "as the first switch of a pass it lit an arm of the X and counted down to The Truth multiball", 38: "as the first switch of a pass it lit an arm of the X and counted down to The Truth multiball",
	41: "the ROM raised the cabinet again within 0.2 s, without waiting for 48", 42: "the ROM dropped the trap door (17) within 0.2 s",
	43: "after a power-up without any cabinet switch the motor (21) ran on until this one closed", 44: "the motor stopped 0.1 s after the first hit had lowered the cabinet to it, but ran past it on the way up",
	45: "the motor stopped 0.1 s after it and the display said MULTIBALL READY",
	47: "outside multiball the ROM started the cabinet motor (21) within 0.2 s on each of the first two hits; in multiball it raised the jackpot and, on two of three hits, energized the magnet (14) for about 0.3 s within 0.1 s",
	48: "the super up-kicker (3) fired after the award, 0.8 to 8.7 s later",
	49: "it fired the top bumper (9)", 50: "it fired the bottom bumper (10)", 51: "it fired the right bumper (11)",
	53: "it fired the auto launch (2) within 0.2 s", 54: "it served a ball (1) about 0.5 s later", 56: "the second closure tilted the game and ended the game-on state (15); the flipper buttons were dead from then on",
	59: "it fired the left slingshot (12)", 62: "it fired the right slingshot (13)",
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
_POP_COIL, _BULB = "26-1200 / 090-5044-00T", "#89 Bulb / 165-5000-89"
_HV, _LV, _FLASH = ("YEL-VIO", "J10-P4/5", 50), ("BRN", "J7-P1", 20), ("ORG", "J6-P10", 20)
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", "24-940 / 090-5036-00B", *_HV, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "24-940 / 090-5036-00T", *_HV, "BRN-RED", "J8-P3"),
	3: ("Super VUK", "SUPER VUK", "coil", "23-800 / 090-5001-00B", *_HV, "BRN-ORG", "J8-P4"),
	8: ("European Token Dispenser", "EUROPEAN TOKEN DISPENSER", "coil", "N/A", *_HV, "BRN-GRY", "J8-P9"),
	9: ("Top Turbo Bumper", "TOP TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-BRN", "J9-P1"),
	10: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-RED", "J9-P2"),
	11: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-ORG", "J9-P4"),
	12: ("Left Slingshot", "LEFT SLINGSHOT", "coil", _POP_COIL, *_HV, "BLU-YEL", "J9-P5"),
	13: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", _POP_COIL, *_HV, "BLU-GRN", "J9-P6"),
	14: ("Magnet", "MAGNET", "magnet", "22-650 / 090-5042-01", "VIO-YEL", "J10-P3", 50, "BLU-BLK", "J9-P7"),
	15: ("Left Flipper", "LEFT FLIPPER (50v RED/YEL)", "coil", "22-1080 / 090-5032-00T", "GRY-YEL / RED-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8"),
	16: ("Right Flipper", "RIGHT FLIPPER (50v RED/YEL)", "coil", "22-1080 / 090-5032-00T", "BLU-YEL / RED-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9"),
	17: ("Trap Door", "TRAP DOOR", "coil", "22-1080 / 090-5032-00T", *_LV, "VIO-BRN", "J7-P2"),
	18: ("Ramp Diverter", "RAMP DIVERTER", "coil", "32-1800 / 090-5031-02", *_LV, "VIO-RED", "J7-P3"),
	19: ("Orbit Diverter", "ORBIT DIVERTER", "coil", "27-1500 / 090-5004-00B", *_LV, "VIO-ORG", "J7-P4"),
	21: ("File Cabinet Motor", "FILE CABINET MOTOR", "motor", "Motor / 041-5057-00", *_LV, "VIO-GRN", "J7-P7"),
	22: ("Top Middle Flashers", "FLASH TOP-MID *2", "flasher", _BULB, *_FLASH, "VIO-BLU", "J7-P8"),
	23: ("Trap Door Flasher", "FLASH TRAPDOOR *1", "flasher", "#906 Bulb / 165-5004-00", *_FLASH, "VIO-BLK", "J7-P9"),
	24: ("Optional Coin Meter", "OPTIONAL COIN METER", "coil", "5v Meter", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	25: ("Right Top Flasher", "FLASH RT RAMP TOP *1", "flasher", _BULB, *_FLASH, "BLK-BRN", "J6-P1"),
	26: ("Pop Bumper Flashers", "FLASH POPS *2", "flasher", _BULB, *_FLASH, "BLK-RED", "J6-P2"),
	27: ("Left-Side Ramp Dome Flashers", "FLASH LT RAMP *2", "flasher", _BULB, *_FLASH, "BLK-ORG", "J6-P3"),
	28: ("Bottom Left Flashers", "FLASH BOT LT *2", "flasher", _BULB, *_FLASH, "BLK-YEL", "J6-P4"),
	29: ("Bottom Right Flasher", "FLASH BOT RT *1", "flasher", _BULB, *_FLASH, "BLK-GRN", "J6-P5"),
	30: ("Right-Side Ramp Top Dome Flasher", "FLASH RT RAMP TOP *1", "flasher", _BULB, *_FLASH, "BLK-BLU", "J6-P6"),
	31: ("Right-Side Ramp Bottom Dome Flasher", "FLASH RT RAMP BOT *1", "flasher", _BULB, *_FLASH, "BLK-VIO", "J6-P7"),
	32: ("Mini Loop Flasher", "FLASH MINI LOOP *1", "flasher", _BULB, *_FLASH, "BLK-GRY", "J6-P8"),
}
# Q number -> (control wire, control connection) that the chart prints for a transistor without a load
UNUSED_Q = {4: ("BRN-YEL", "J8-P5"), 5: ("BRN-GRN", "J8-P6"), 6: ("BRN-BLU", "J8-P7"), 7: ("BRN-VIO", "J8-P8"), 20: ("VIO-YEL", "J7-P6")}
OPTIONAL_Q = {8: "cabinet.token-dispenser", 24: "cabinet.coin-meter"}
DOUBLE_FLASHERS = (22, 26, 27, 28)
PUBLIC_BINDING = {15: 48, 16: 46}
SOLENOID_SCRIPT = {
	1: "bsTrough.SolOut (line 229)", 2: "vpmSolAutoPlunger (line 230)", 3: "VUK (line 231)", 9: "no callback; the bumper object kicks by itself", 10: "no callback; the bumper object kicks by itself", 11: "no callback; the bumper object kicks by itself",
	12: "no callback; the slingshot wall kicks by itself", 13: "no callback; the slingshot wall kicks by itself", 14: "cvpmMagnet mFCMag (line 94)", 15: "SolLFlipper, a callback on sLLFlipper, public 48 (line 312)", 16: "SolRFlipper, a callback on sLRFlipper, public 46 (line 311)",
	17: "SolTrapdoor (line 232)", 18: "SolRampdiv (line 233)", 19: "SolLoopdiv (line 234)", 21: "cvpmMech mechFC.Sol1 (line 102)", 22: "Flasher22 (line 237)", 23: "commented out (line 238), so the table's trap door stays dark",
	**{25 + n: f"Flasher{25 + n} (line {239 + n})" for n in range(8)},
}
SOLENOID_NOTES = {
	1: "Lifts the ball at opto 15 into the shooter lane.", 2: "An arm that strikes the ball resting in the shooter lane. The game has no plunger.",
	3: "Throws the ball up through a metal chute back onto the board.",
	8: "Fitted only with a token dispenser. The chart gives no coil. Nothing drove it in the gameplay runs.",
	14: "An electromagnet below the board in front of the cabinet. Energized, it holds the ball for a moment.",
	17: "Raises the trap door, a round lid hinged at the rear, and holds it up; a spring closes it. Energized through 20v, so it can stay on while the door is up.",
	18: "Swings the flap on the left ramp. Energized, the flap sends the ball onto the cross-over wire ramp, which leads to the right ramp and so to the left return lane. At rest the ball runs on to the right return lane. The assembly page lists the coil as 090-5031-00.",
	19: "Raises a post in the top arch, above the top lanes. Energized, the post stops a ball that runs round the orbit; its spring pulls it back.",
	21: "A 20v DC gear motor of 9 RPM that turns one way only. Its crank moves the cabinet down and up again, and optos 43-45 tell the ROM where it is.",
	22: "Two bulbs below the board, left and right in front of the file cabinet.",
	23: "One wedge bulb on the trough under the trap door.",
	24: "Fitted only with the optional coin meter; the ROM gives it four pulses for each coin in the runs.",
	25: "One bulb below the board at the rear right, under the curl of the left ramp.", 26: "Two bulbs below the board, one under the red insert between the bumpers and one under the lane to the right of them.",
	27: "Two bulbs under green domes at the left side. The chart calls them LT RAMP by the side they stand at: the domes sit on the right plastic ramp, whose long run comes down the left side.",
	28: "The chart counts two bulbs, the location map draws one box. The bulb table's 13 #89 bulbs need both, the bare boards have two sockets there and the photographs of two undersides show two bulbs.",
	30: "One bulb under the rear green dome at the right side. The dome sits on the left plastic ramp, whose exit run comes down the right side. Chart, location map, Single Coil Test and table agree on the rear dome; only the ramp's assembly page (PDF 93) names its two wiring harnesses the other way round.",
	31: "One bulb under the front green dome at the right side, on the left plastic ramp.",
	32: "One bulb below the board at the mini loop.",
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
		notes = "The switch matrix grid prints this cell NOT USED, the ROM's Switch Test shows it so and the location drawing has no such number."
		if address in (34, 36):
			notes += f" The table's trigger sw{address} writes it all the same, without effect."
		elif address == 10:
			notes += " The table's drain pulses it, without effect."
		return _device(
			switch_id(address), f"Not Used Matrix Position {address}", "switch", SWITCH_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, *((SCRIPT_SOURCE,) if address in (10, 34, 36) else ())),
			notes, normally_closed=False, pulse=False, spatial=not_applicable("unused", MANUAL_SOURCE), **common,
		)
	label, printed, mounting, part, switch_type, availability, roles, pulse = SWITCHES[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type}
	if re.fullmatch(r"\d{3}-\d{4}-\d{2}", part):
		physical["assembly_part_number" if part.startswith(("500-", "515-")) else "part_number"] = part
	notes = f'Matrix column {column + 1}, row {row + 1}. Printed "{printed}", {mounting}, part {part}. The ROM\'s Switch Test shows {"the name SLAM TILT" if address == 55 else "this name"} and these wires.'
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
	if address in (12, 13, 14, 15, 43):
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
		other = "45 and 46, the right flipper" if address == 82 else "47 and 48, the left flipper"
		notes += f" Public 1 is a pressed button. In the harness runs holding it during a game drove public {other}; after a tilt nothing."
		refs += (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)
	else:
		notes += " Public 1 is a pressed button. The service-test runs navigated the Portals menu with it."
		refs += (RUNTIME_SOURCE,)
	if address != -3:
		notes += " The matrix page prints CN6-P1/-P11 as the ground of all dedicated inputs; "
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
		"switch.88-not-used-ds-5", "Not Used Dedicated Input DS-5", "switch", SWITCH_GROUP, 88, "unused", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
		"dedswitch_r routes the flipper column's upper-flipper bit to DS-5, GRY-GRN at CN6-P7. The matrix page prints this input NOT USED and the ROM's Dedicated Switch Test shows the same name; in a game it did nothing.",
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
	return {23: "FLASH TRAP DOOR*1", 32: "FLASH MINI-LOOP*1"}.get(number, Q_OUTPUTS[number][1].replace(" *", "*").replace("50v", "50V"))


def _q_output(number: int) -> dict[str, Any]:
	address = PUBLIC_BINDING.get(number, number)
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	aliases = (("pinmame.solenoid", str(address)), ("manual.address", f"Q{number}"))
	if number in UNUSED_Q:
		wire, connection = UNUSED_Q[number]
		notes = f"The coil chart prints this transistor NOT USED, without coil or power wire, and the Single Coil Test shows it so. Its control wire would be {wire} at {connection}."
		if number == 4:
			notes += ' The chart misprints the wire as "BRY-YEL".'
		return _device(q_id(number), f"Not Used Driver Q{number}", "coil", SOLENOID_GROUP, address, "unused", refs, notes, aliases=aliases, spatial=not_applicable("unused", MANUAL_SOURCE))
	label, printed, kind, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	physical: dict[str, Any] = {"part_number": part.split(" / ")[-1]} if " / " in part else {}
	if kind == "flasher":
		physical["quantity"] = 2 if number in DOUBLE_FLASHERS else 1
	notes = f'Coil chart row #{f"F{number - 24}" if number > 24 else number} "{printed}", {part}. Step {number} of the ROM\'s Single Coil Test fires public {address} under the name {runtime_coil_name(number)}.'
	if number in SOLENOID_NOTES:
		notes += f" {SOLENOID_NOTES[number]}"
	if number in PUBLIC_BINDING:
		side = "left" if number == 15 else "right"
		notes += (
			f" se.c masks Q{number} off public {number} and publishes it as the lower {side} flipper: public {address} is the coil to bind and "
			f"{address - 1} is its drive state, not a second winding. The CPU applies 40 ms, then 1 ms every 12 ms while the button is held."
		)
	if number in SOLENOID_SCRIPT:
		notes += f" Table script: {SOLENOID_SCRIPT[number]}."
		refs += (SCRIPT_SOURCE,)
	extra: dict[str, Any] = {}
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
		"PinMAME's own state, not transistor Q15: se.c sets it while the ROM's flipper-enable byte is non-zero. In the runs of 3.03, 2.04 and 2.00 it rose about 0.3 s after the served ball had closed 16, fell at the end of the ball and fell on a tilt."
	), VPM_LIBRARY_SOURCE, RUNTIME_SOURCE, *(item[1] for item in OLDER_VERSIONS.values())))
	items.append(_virtual(16, "remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "unused", "se.c moves transistor Q16 to 45/46 and nothing else drives 16."))
	for address, side, number in ((45, "Right", 16), (47, "Left", 15)):
		items.append(_virtual(address, f"{side.lower()}-flipper-drive-state", f"{side} Flipper Drive State", "used", (
			f"The accumulated drive of transistor Q{number}. It rises and falls with public {address + 1}, where the one {side.lower()} flipper coil is bound."
		), RUNTIME_SOURCE))
	for address in (*range(33, 45), 49, 50):
		items.append(_virtual(address, "reserved", f"Reserved Address {address}", "unused", (
			"se.c publishes an expansion board's outputs here; the record of these drivers names no such board, and no run moved it." if address < 37
			else "PinMAME's simulated ball shooter; this machine's auto launch is public 2." if address == 49 else "Nothing in se.c drives this address for these drivers."
		), *((RUNTIME_SOURCE,) if address < 37 else ())))
	return sorted(items, key=lambda item: item["binding"]["device"])


# --- Lamp data ---------------------------------------------------------------------------------------
# address -> (label, printed name)
LAMPS: dict[int, tuple[str, str]] = {
	**{n: (f"X {name}", f"X: {name.upper()}") for n, name in enumerate(("Bottom Left", "Bottom Right", "Lower Mid-Left", "Lower Mid-Right", "Top Left", "Top Right", "Upper Mid-Left", "Upper Mid-Right"), start=1)},
	9: ("Left Outlane", "LEFT OUTLANE"), 10: ("Left Return Lane", "LEFT RETURN LANE"), 11: ("Right Return Lane", "RIGHT RETURN LANE"), 12: ("Right Outlane", "RIGHT OUTLANE"),
	**{12 + n: (f"Bonus Times {2 * n}", f"BONUS TIMES {2 * n}") for n in range(1, 5)},
	17: ("Left 3-Bank Bottom", "LEFT 3-BANK BOTTOM"), 18: ("Left 3-Bank Mid", "LEFT 3-BANK MID"), 19: ("Left 3-Bank Top", "LEFT 3-BANK TOP"), 20: ("Left FBI Badge", "LEFT FBI BADGE"),
	21: ("Right 3-Bank Bottom", "RIGHT 3-BANK BOTTOM"), 22: ("Right 3-Bank Mid", "RIGHT 3-BANK MID"), 23: ("Right 3-Bank Top", "RIGHT 3-BANK TOP"), 24: ("Right FBI Badge", "RIGHT FBI BADGE"),
	25: ("Jackpot Left", "JACKPOT (LEFT)"), 26: ("Jackpot Right", "JACKPOT (RIGHT)"), 27: ("Left Ramp X", "LEFT RAMP X"), 28: ("Left Ramp Arrow", "LEFT RAMP ARROW"), 29: ("Double Jackpot", "DOUBLE JACKPOT"), 30: ("Extra Ball", "EXTRA BALL"),
	31: ("Right Ramp X", "RIGHT RAMP X"), 32: ("Right Ramp Arrow", "RIGHT RAMP ARROW"), 33: ("Deny Everything", "DENY EVERYTHING"), 34: ("The Truth Is Out There", "THE TRUTH IS OUT THERE"), 35: ("Trust No One", "TRUST NO ONE"),
	36: ("File Cabinet Circle", "FILE CABINET CIRCLE"), 37: ("Mini Loop X Left", "MINI LOOP X LEFT"), 38: ("Mini Loop Arrow Left", "MINI LOOP ARROW LEFT"), 39: ("Mini Loop X Right", "MINI LOOP X RIGHT"), 40: ("Mini Loop Arrow Right", "MINI LOOP ARROW RIGHT"),
	41: ("FBI F", "( F ) BI"), 42: ("FBI B", "F ( B ) I"), 43: ("FBI I", "FB ( I )"), 44: ("Left Orbit X", "LEFT ORBIT X"), 45: ("Left Orbit Arrow", "LEFT ORBIT ARROW"), 46: ("Right Orbit X", "RIGHT ORBIT X"), 47: ("Right Orbit Arrow", "RIGHT ORBIT ARROW"),
	48: ("X Center", "X: CENTER"), 49: ("EBE First E", "( E ) BE"), 50: ("EBE B", "E ( B ) E"), 51: ("EBE Second E", "EB ( E )"), 52: ("Top Turbo Bumper", "TOP TURBO BUMPER"), 53: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER"), 54: ("Right Turbo Bumper", "RIGHT TURBO BUMPER"),
	55: ("Left File Cabinet Spotlight", "CAB. SPOT-LIGHT (LT.)"), 56: ("Right File Cabinet Spotlight", "CAB. SPOT-LIGHT (RT.)"),
	**{56 + n: (f"Flipper {n}", f"FLIPPER {n}" + {1: " (LEFT)", 4: " (CENTER)", 7: " (RIGHT)"}.get(n, "")) for n in range(1, 8)},
	64: ("Shoot Again", "SHOOT AGAIN"), 65: ("Launch Button", "LAUNCH BUTTON"), 66: ("Alien Left", "ALIEN LEFT"), 68: ("Alien Right", "ALIEN RIGHT"), 71: ("Cigarette", "CIGARETTE"), 73: ("File Cabinet Left", "FILE CABINET LEFT"), 74: ("File Cabinet Right", "FILE CABINET RIGHT"),
}
# The names that the ROM's Single Lamp Test shows in other words than the matrix.
LAMP_TEST_NAMES = {29: "2X JACKPOT", 55: "CABINET SPOTLIGHT (LEFT)", 56: "CABINET SPOTLIGHT (RIGHT)"}
MINIATURE_LAMPS = (39, 40, 47)
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U17"), ("YEL-RED", "J13-P8", "U16"), ("YEL-ORG", "J13-P7", "U15"), ("YEL-BLK", "J13-P6", "U14"), ("YEL-GRN", "J13-P5", "U13"), ("YEL-BLU", "J13-P4", "U12"), ("YEL-VIO", "J13-P3", "U11"), ("YEL-GRY", "J13-P1", "U10")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), ("RED", "J12-P11")]
LAMP_NOTES = {
	**{n: "One of the nine lamps under the big X in the middle of the board." for n in (*range(1, 9), 48)},
	**{n: "In the bumper, under its cap." for n in (52, 53, 54)},
	55: "Above the playfield, aimed at the file cabinet from the left.", 56: "Above the playfield, aimed at the file cabinet from the right.",
	65: "In the launch button on the cabinet. The cabinet wiring page draws its red/white wire to pin 2 of J12, the lamp matrix gives pin 10 for that wire.",
	66: "Inside the alien tube, under a red cover. The manual's location map draws 66 and 68 about twice as far apart as the assembly's side view and the photographs show them.",
	68: "Inside the alien tube, under a red cover. The manual's location map draws 66 and 68 about twice as far apart as the assembly's side view and the photographs show them.",
	73: "On top of the file cabinet, under the left one of its two covers, which the assembly's front view gives as the green one. The table colours it green too.",
	74: "On top of the file cabinet, under the right one of its two covers, which the assembly's front view gives as the red one. The table colours it red too.",
}


def lamp_id(address: int) -> str:
	return f"lamp.{address}-{slug(LAMPS[address][0])}" if address in LAMPS else f"lamp.{address}-not-used"


def _lamp_line(address: int) -> int:
	"""Line of the table script's lamp callback that writes the lamp."""
	if address <= 9:
		return 678 + address
	if address <= 47:
		return 669 + 2 * address
	return {48: 765, 49: 766, 50: 768, 51: 770, 52: 772, 53: 773, 54: 774, 55: 775, 56: 779, **{n: 782 + 2 * (n - 57) for n in range(57, 65)}, 65: 798, 66: 799, 68: 801, 71: 803, 73: 805, 74: 806}[address]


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
				"The lamp matrix grid prints this cell NOT USED, the location drawing has no such number and the ROM's Single Lamp Test names it so.", spatial=not_applicable("unused", MANUAL_SOURCE), **common,
			))
			continue
		label, printed = LAMPS[address]
		miniature = address in MINIATURE_LAMPS
		physical: dict[str, Any] = {"part_number": "165-5000-44" if miniature else "165-5002-00"}
		shown = f"the name {LAMP_TEST_NAMES[address]}" if address in LAMP_TEST_NAMES else "this name"
		notes = f'Matrix row {row + 1}, column {column + 1}. Printed "{printed}", #{"44" if miniature else "555"} Bulb. The ROM\'s Single Lamp Test shows {shown} and lights it.'
		if address in LAMP_NOTES:
			notes += f" {LAMP_NOTES[address]}"
		notes += f" Table script: the lamp callback writes L{address} (line {_lamp_line(address)})."
		extra: dict[str, Any] = {}
		if address == 65:
			physical["location"] = "cabinet"
			extra = {"roles": ["cabinet.launch"], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)}
		items.append(_device(lamp_id(address), label, "lamp", LAMP_GROUP, address, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE), notes, physical=physical, **common, **extra))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE),
		"One relay, driven by transistor Q200, switches 6.3v AC to four fused circuits, so all of them follow public 0 together: brown (F24) 13 bulbs at the upper right, yellow (F25) 16 at the left, green (F26) 11 at the right and the coin door, "
		"violet (F27) 9 at the upper left. These 49 are the 49 #44 bulbs on the playfield: the bulb table counts 52 there, three of which are lamps 39, 40 and 47. The cabinet wiring page draws two more in the coin door on the green circuit. "
		"PinMAME publishes 9 for on and 0 for off; the ROM blinks the light at many shots and switched it off on a tilt. Table script: GIUpdate (lines 825-840).",
		aliases=(("pinmame.gi", "0"),), physical={"location": "playfield and coin door", "quantity": 51, "part_number": "165-5000-44"},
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
	table = (MANUAL_SOURCE, SCRIPT_SOURCE, TABLE_SOURCE)
	run = (*table, RUNTIME_SOURCE)
	s, q, d = switch_id, q_id, dedicated_id
	return [
		_mechanism("trough", "Four-ball trough", "kicker", [q(1)], [s(12), s(13), s(14), s(15)],
			"Drained balls roll into the trough and rest in the beam of opto 15, the up-kicker position, and on roller switches 14, 13 and 12. Four balls close all four. Q1 lifts the ball at 15 into the shooter lane and the others roll "
			"down one place, so 12 opens first. With three balls on 12-14 and 15 at 0 the ROM repeated Q1 and searched for the ball with its other coils.", manual_run, "500-6119-14"),
		_mechanism("shooter", "Auto launch", "kicker", [q(2)], [s(16), s(53)],
			"The served ball rests on switch 16. The launch button 53 makes the ROM fire Q2, whose arm strikes the ball. During multiball the ROM fires Q2 by itself about 0.8 s after 16 has closed. There is no plunger.", run),
		_mechanism("orbit-diverter", "Orbit, top arch and top lanes", "diverter", [q(19)], [s(33), s(35), s(29), s(30), s(31)],
			"The orbit runs up the left side over 33, along the top arch and down the right side over 35, or the other way. Energized, Q19 raises a post in the arch above the top lanes, which stops the ball so that it falls into the lanes 29-31 and on to the bumpers; at rest "
			"a spring holds the post below the board. In the runs the first orbit switch of a pass, 33 or 35, made the ROM energize Q19 for 0.6 s.", run, "500-5788-01-46"),
		_mechanism("mini-loop", "Mini loop", "other", [], [s(37), s(38)],
			"A horseshoe lane round the back of the file cabinet, open at both ends: 37 at the left mouth, 38 at the right one. The first of the two switches scores the pass.", run),
		_mechanism("left-ramp", "Left ramp with diverter and cross-over wire ramp", "diverter", [q(18)], [s(25), s(26)],
			"The ramp starts at the left, passes gate 25, runs round the rear and curls down to gate 26, and its second part leads down the right side to the right return lane (61). On that second part Q18 swings a flap. Energized, it sends the ball onto the cross-over "
			"wire ramp, which crosses the board to the right plastic ramp, so the ball comes to the left return lane (58). In a run the ROM energized Q18 for 1.15 s right after 26.", run, "515-6725-00-46"),
		_mechanism("right-ramp", "Right ramp", "other", [], [s(27), s(28)],
			"The ramp starts right of the file cabinet at gate 27, runs to the left along the rear, passes gate 28 and leads down the left side to the left return lane (58). The manual marks a \"Sneak-Out Hole\" beside each ramp, next to a wire gate without a switch near its first bend.", run, "500-6158-00-46"),
		_mechanism("file-cabinet", "File cabinet lift", "motorized", [q(21)], [s(43), s(44), s(45), s(47), s(41)],
			"A file cabinet stands in an opening of the board. Motor Q21 turns a crank that moves it down and up again, always turning the same way; a flag passes the slotted optos 43 (top), 44 (middle) and 45 (bottom). At the top it is a closed block that balls hit, and its rest position. "
			"A hit breaks beam 47. The first hit makes the ROM lower it to 44, the second one to 45, where its top drawer, a hinged door with a spring, faces the player and the display says MULTIBALL READY. A third shot runs into the cabinet, falls into the plastic trough below the board and passes 41 on its way to the super "
			"up-kicker; the ROM then runs the motor until 43 closes and starts multiball. After a power-up without any of the three switches the motor ran, past 44, until 43 closed.", run, "500-6159-00-46",
			[
				{"id": "position.top", "label": "Top, closed (home)", "sensors": [s(43)], "description": "43 is at 1; the cabinet is a target."},
				{"id": "position.middle", "label": "Middle", "sensors": [s(44)], "description": "44 is at 1 after the first hit."},
				{"id": "position.bottom", "label": "Bottom, top drawer at the board", "sensors": [s(45)], "description": "45 is at 1 after the second hit; a ball can run in."},
			]),
		_mechanism("magnet", "File cabinet magnet", "other", [q(14)], [s(46)],
			"An electromagnet below the board in front of the cabinet, between the transmitter and the receiver of beam 46. In multiball the ROM energized it for about 0.3 s within 0.1 s after the beam 47 had been broken, on two of three hits, so that it catches a ball that bounces off the cabinet. Outside multiball it stayed off.", run, "500-6193-00-46"),
		_mechanism("trap-door", "Trap door", "gate", [q(17)], [s(40), s(42)],
			"A round lid in the board, hinged at the rear. Energized, Q17 raises it, which closes 40 and opens the way into a short metal trough; a ball that falls in passes 42 and rolls to the super up-kicker. The right ramp made with the letters F-B-I complete raised it in a run, and the ROM dropped it 0.2 s after 42. "
			"That shot starts an episode.", run, "500-6200-00-46",
			[{"id": "position.closed", "label": "Closed", "sensors": [], "description": "40 is at 0; balls roll over the lid."}, {"id": "position.up", "label": "Up", "sensors": [s(40)], "description": "40 is at 1; the way down is open."}]),
		_mechanism("super-vuk", "Super up-kicker and the troughs below the board", "kicker", [q(3)], [s(48), s(39)],
			"Three ways lead here below the board: the plastic trough from the file cabinet over 41, the metal one from the trap door over 42, and a short metal one under the lane at the right edge over 39. The ball comes to rest on 48 and Q3 throws it up through a chute at the right edge. "
			"The ROM waits for the award to end, from 0.8 s after 39 up to 8.7 s before a multiball. It also fires Q3 once about 2.5 s after every launch.", run, "500-6184-00-46"),
		_mechanism("alien-tube", "Alien baby", "toy", [], [],
			"A figure in a clear cylinder on the right ramp at the rear left. Two lamps, 66 and 68, hang under its lid. It doesn't move.", (MANUAL_SOURCE, register.BOARD_SOURCE), "515-6751-00-46"),
		_mechanism("left-flipper", "Left flipper", "other", [q(15)], [d(84), d(83)],
			"One 22-1080 coil on Q15, public 48. Button 84 makes the CPU apply 50v DC for 40 ms, then 1 ms every 12 ms. The end-of-stroke contact 83 opens at the top of the stroke and closes again if a ball pushes the bat back, which repeats the 40 ms pulse.",
			(*manual_run, CORE_SOURCE)),
		_mechanism("right-flipper", "Right flipper", "other", [q(16)], [d(82), d(81)],
			"One 22-1080 coil on Q16, public 46, driven like the left one from button 82, with end-of-stroke contact 81.", (*manual_run, CORE_SOURCE)),
		_mechanism("left-slingshot", "Left slingshot", "kicker", [q(12)], [s(59)], "Either of two blade switches behind the rubber closes 59 and the ROM fires Q12.", manual_run),
		_mechanism("right-slingshot", "Right slingshot", "kicker", [q(13)], [s(62)], "Either of two blade switches behind the rubber closes 62 and the ROM fires Q13.", manual_run),
		*(_mechanism(f"{suffix}-bumper", f"{suffix.capitalize()} turbo bumper", "kicker", [q(coil)], [s(switch)],
			f"A ball on the skirt closes {switch} and the ROM fires Q{coil}, which pulls the ring down. Lamp {lamp} lights the cap.", manual_run) for suffix, coil, switch, lamp in (("top", 9, 49, 52), ("bottom", 10, 50, 53), ("right", 11, 51, 54))),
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


def _derivation(page: int, crop: str, rendered: str, size: str, quality: int) -> str:
	return f"{MANUAL_ORIGINAL_NAME} page {page}, crop box {crop}, {rendered}, grayscale, {size} WebP quality {quality}"


IMAGE_DERIVATIONS: dict[str, str] = {
	"switch-locations": "Sega_1997_The_X_Files_Manual.pdf page 35, crop box 0.12,0.08,0.52,0.67, scanned page rendered at its native resolution (embedded image xref 170, 2550px across 35.42in), rendered at 60 dpi, capped to 850px wide, grayscale, 850x1726 WebP quality 30",
	"coil-locations": "Sega_1997_The_X_Files_Manual.pdf page 37, crop box 0.13,0.05,0.48,0.66, scanned page rendered at its native resolution (embedded image xref 180, 2550px across 35.42in), rendered at 65 dpi, capped to 800px wide, grayscale, 801x1918 WebP quality 30",
	"flash-locations": "Sega_1997_The_X_Files_Manual.pdf page 36, crop box 0.13,0.38,0.97,0.87, scanned page rendered at its native resolution (embedded image xref 175, 2550px across 35.42in), rendered at 44 dpi, capped to 1300px wide, grayscale, 1301x1044 WebP quality 30",
	"lamp-locations": "Sega_1997_The_X_Files_Manual.pdf page 41, crop box 0.05,0.02,0.97,0.9, scanned page rendered at its native resolution (embedded image xref 200, 2550px across 35.42in), rendered at 34 dpi, capped to 1100px wide, grayscale, 1101x1448 WebP quality 35",
	"gi-wiring": "Sega_1997_The_X_Files_Manual.pdf page 103, crop box 0.1,0.1,0.96,0.88, scanned page rendered at its native resolution (embedded image xref 510, 2550px across 35.42in), rendered at 33 dpi, capped to 1000px wide, grayscale, 1001x1249 WebP quality 30",
	"playfield-parts-below": "Sega_1997_The_X_Files_Manual.pdf page 82, crop box 0.05,0.18,0.47,0.87, scanned page rendered at its native resolution (embedded image xref 405, 2550px across 35.42in), rendered at 57 dpi, capped to 850px wide, grayscale, 851x1921 WebP quality 30",
	"flipper-circuit": "Sega_1997_The_X_Files_Manual.pdf page 105, crop box 0.11,0.01,0.96,0.83, scanned page rendered at its native resolution (embedded image xref 520, 2550px across 35.42in), rendered at 33 dpi, capped to 1000px wide, grayscale, 1001x1327 WebP quality 30",
	"cabinet-wiring": "Sega_1997_The_X_Files_Manual.pdf page 110, crop box 0.04,0.01,0.9,0.47, scanned page rendered at its native resolution (embedded image xref 545, 2550px across 35.42in), rendered at 36 dpi, capped to 1100px wide, grayscale, 1101x810 WebP quality 30",
	"mechanism-assemblies": "Sega_1997_The_X_Files_Manual.pdf page 91, crop box 0.02,0.01,0.97,0.55, scanned page rendered at its native resolution (embedded image xref 450, 2550px across 35.42in), rendered at 33 dpi, capped to 1100px wide, grayscale, 1101x861 WebP quality 35",
}


def _excerpt(name: str, locator: str, *, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	path = EXCERPT_ROOT / f"{name}.md"
	record: dict[str, Any] = {"id": f"excerpt.the-x-files.{name}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path)}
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
	rights = {"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "JPSalas (original table), Sliderpoint (VP10 table), Hanibal (this version)"}
	count, size, digest = EXTRACTION
	return [
		{
			"id": TABLE_SOURCE, "kind": "vpx_table", "known_working": True, "uri": table_uri + quote(TABLE_NAME), "original_filename": TABLE_NAME, "sha256": TABLE_SHA256,
			"locator": (
				f"Retained VPX recreation, VP10.2 4k version by Hanibal after Sliderpoint's version 1.0 of 2016 and JPSalas's VP9 table. Playfield bounds {TABLE_BOUNDS}; normalized coordinates are x/{PLAYFIELD_WIDTH:g} and "
				f"y/{PLAYFIELD_HEIGHT:g}. It holds a scan of a bare production board as its playfield picture. Object seed {register.SPATIAL_SEED}."
			), **rights,
		},
		{
			"id": SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True, "uri": table_uri + quote(f"{folder}/script.vbs"), "original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": "Embedded script of the retained table: cGameName xfiles, sega.vbs 3.26. Known defects: it swaps the bumper switches 50 and 51, writes the unused switches 10, 34 and 36 and leaves the trap door's flasher 23 dark.", **rights,
			"excerpts": [_excerpt("vpx-script-bindings", f"Controller-binding lines of {folder}/script.vbs", credit="curator, quoted from the script file")],
		},
		{
			"id": EXTRACTION_SOURCE, "kind": "vpx_table", "uri": table_uri + quote(f"{folder}.manifest.json"),
			"locator": f"Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under {folder}; manifest SHA-256 {digest}; {count} files, {size} bytes, extracted with vpxtool.",
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
	]


def _older_sources() -> list[dict[str, Any]]:
	records = []
	for game, (version, source, document, rom, archive) in OLDER_VERSIONS.items():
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
	manuals_uri = f"external:pinmame-manuals/by-machine/{MACHINE_ID}/"
	family = "families/opdb/g4jpq.json"
	printed = {"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Sega Pinball, Inc.; hosted by the Internet Pinball Database"}
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for xfiles and its four clones.", "license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c lines 278-318 (GEN_WS, display 128x32, no expansion board; ROM sets and drivers xfiles, xfilesf, xfiles2, xfiles20 and xfiles304, and the comment on twelve Neiman Marcus machines); "
				"src/wpc/se.c switch_r (~core_getSwCol), dedswitch_r (81-84 and 88), dip_r, se_solenoid_w (Q15 and Q16 moved to 47 and 45), the fast-flip watch for driver names beginning with xfiles (line 404, public 15), "
				"the #89 bulb model of 22-23 and 25-32 (lines 553-556), the G.I. relay at gi[0] and the memory-protect gate on -3; src/wpc/core.c core_updateSw, which rewrites end-of-stroke inputs 81 and 83."
			),
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "controllers/pinmame/whitestar.json"),
			"locator": "Whitestar public switch, DIP, solenoid, lamp and GI address rules and notes", "license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_IPDB_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=4137", "sha256": IPDB_CAPTURE_SHA256, "acquired_at": "2027-01-01T14:26:31Z",
			"locator": (
				"IPDB machine 4137: Sega Pinball, 9 September 1997, model 46, Whitestar, 2 flippers, 3 pop bumpers, 2 slingshots, 6 standup targets, a rising file cabinet with a stop magnet, a trap door and an autoplunger; design by Rob Hurtado. "
				f"Retained at {manuals_uri}ipdb-4137.html."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
		},
		{
			"id": IDENTITY_OPDB_SOURCE, "kind": "human_review", "uri": f"internal:{family}", "revision": "repository", "sha256": _file_sha256(ROOT / family),
			"locator": "Committed OPDB family G4jPq, whose one machine is G4jPq-MQdlK", "license": "NOASSERTION", "attribution": "Open Pinball Database contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": IPDB_FILES + MANUAL_ORIGINAL_NAME, "original_filename": MANUAL_ORIGINAL_NAME, "sha256": MANUAL_SHA256, "acquired_at": "2027-01-01T14:26:30Z",
			"locator": f"Sega The X-Files game manual with schematics, 148 scanned pages without text, IPDB machine 4137's file, retained as {manuals_uri}{MANUAL_ORIGINAL_NAME}. Printed page numbers are 14 lower than PDF pages.",
			**printed, "excerpts": [_excerpt(name, locator) for name, locator in MANUAL_EXCERPTS.items()],
		},
		{
			"id": CARDS_SOURCE, "kind": "manual", "uri": IPDB_FILES + CARDS_ORIGINAL_NAME, "original_filename": CARDS_ORIGINAL_NAME, "sha256": CARDS_SHA256, "acquired_at": "2027-01-01T14:26:30Z",
			"locator": f"Sega instruction cards 755-5146-XX in several languages, 7 pages, retained as {manuals_uri}{CARDS_ORIGINAL_NAME}", **printed,
			"excerpts": [_excerpt("instruction-card", "PDF page 1, card 755-5146-00 USA")],
		},
		*_table_sources(),
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/libraries/vpinmame-3.61/sega.vbs", "original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": f"VPinMAME Sega/Stern Whitestar script library the table loads, retained beside core.vbs (SHA-256 {VPM_CORE_SHA256}).",
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs lines 20-39 (constants), 52-69 (DIP form) and 72-88 (key handler)", credit="curator, quoted from the library file")],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/xfiles.zip", "revision": "3.03", "sha256": ROM_ARCHIVE_SHA256,
			"locator": (
				"User-authorized read-only archive with the pinned xfiles 3.03 ROM set; identifies the ROM the harness booted. The display ROMs of 3.03, 2.04 and 2.00 hold the same switch, lamp and coil names "
				"(tools/the_x_files_runtime_evidence.py --rom-names). ROM bytes stay external."
			),
			"license": "NOASSERTION", "attribution": "Sega Pinball game code",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_EVIDENCE_PATH),
			"locator": (
				f"{len(runtime.DOCUMENTS[RUNTIME_EVIDENCE_PATH][2])} LibPinMAME harness runs of xfiles 3.03 (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}...) from empty NVRAM with built-in mechanisms off: "
				f"{_runs(RUNTIME_EVIDENCE_PATH)}. Scenarios are under tools/harness-scenarios/whitestar; tools/the_x_files_runtime_evidence.py derives the evidence."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		*_older_sources(),
		*register.sources(ROOT),
	]


MANUAL_EXCERPTS = {
	"switch-matrix": "PDF page 34, printed page 20, switch matrix grid and dedicated switches",
	"switch-locations": "PDF page 35, printed page 21, switch descriptions with part numbers and location drawing",
	"lamp-matrix": "PDF page 40, printed page 26, lamp matrix grid",
	"lamp-locations": "PDF page 41, printed page 27, lamp location drawing",
	"coil-table": "PDF pages 38-39, printed pages 24-25, Coils Detailed Chart Table",
	"coil-locations": "PDF page 37, printed page 23, coil location drawing",
	"flash-locations": "PDF page 36, printed page 22, flash lamp location drawing",
	"gi-wiring": "PDF page 103, printed page 89, General Illumination circuit",
	"playfield-parts-below": "PDF page 82, printed page 68, general playfield parts (below)",
	"flipper-circuit": "PDF page 105, printed page 91, 2-flipper circuit wiring diagram",
	"cabinet-wiring": "PDF page 110, printed page 96, cabinet and coin door wiring",
	"mechanism-assemblies": "PDF pages 85 and 89-98, printed pages 71 and 75-84, assembly drawings and part tables",
	"bulbs-and-sockets": "PDF pages 80-81, printed pages 66-67, bulbs and sockets",
}


# --- Build ---------------------------------------------------------------------------------------------
def build(measured: dict[str, Any]) -> dict[str, Any]:
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": NAME, "manufacturer": "Sega", "year": 1997, "kind": "physical_pinball", "model_number": "46", "ipdb_id": 4137, "opdb_id": "G4jPq-MQdlK",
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


def render_spatial_report(report: dict[str, Any]) -> str:
	figures, extraction = report["register"], report["extraction"]
	lines = [
		f"# {NAME} (Sega, 1997) spatial audit", "",
		f"- {TABLE_NAME}: table `{TABLE_SHA256}`, script `{SCRIPT_SHA256}`, {extraction['file_count']}-file extraction manifest `{extraction['manifest_sha256']}`.", f"- Manual `{MANUAL_SHA256}`.", "",
		f"The table has the bounds `{TABLE_BOUNDS}`. Table coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}, rounded to at most six places.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record. Each device's note says how its place was found.", "",
		"## Pages", "", f"Every measured part agrees with its check within {figures['limit']} of the playfield and lies inside the controls of its page. The register is `{figures['seed']}`, the tool `tools/the_x_files_register.py`.", "",
	]
	for name, page in figures["pages"].items():
		fit = f" {page['controls']} controls; leaving each out in turn misses by at most {page['leave_one_out_max']:.4f}." if "leave_one_out_max" in page else ""
		lines.append(f"- **{name}:** {page['locator']}{fit}")
	lines += ["", "## Parts below the board", "", "An assembly's own view shows where a switch or a coil sits in it. These views were laid on the drawing of the whole playfield by a similarity through points that both show.", ""]
	for name, item in figures["insets"].items():
		lines.append(f"- **{name}:** {item['locator']} The view fits within {item['view_off']:.4f}." + (f" {item['seen']['page']} shows the part {item['seen']['offset']:.3f} away." if "seen" in item else ""))
	trough = figures["along"]["trough"]
	lines.append(f"- **trough:** {trough['locator']}")
	alone = [name for name, item in figures["insets"].items() if "seen" not in item]
	lines += ["", f"These parts rest on one drawing alone: {', '.join(f'`{name}`' for name in alone)}." if alone else "No part rests on one drawing alone.", "", "## Lamps above the board", ""]
	lines.append(f"The two spotlights, the two lamps of the alien's cylinder and the two domes on the file cabinet stand above the board. `{figures['aimed_lamps']['seed']['path']}` keeps what photographs of several machines show of them.")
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
