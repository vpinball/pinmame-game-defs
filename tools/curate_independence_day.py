"""Curate the physical Sega Independence Day (1996) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and takes the placements from ``independence_day_register.py``, which computes them from committed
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
import independence_day_register as register  # noqa: E402
import independence_day_runtime_evidence as runtime  # noqa: E402


MACHINE_ID = "sega.independence-day.1996"
NAME = "Independence Day"
SLUG = "independence-day-1996"
DEFINITION_PATH = ROOT / f"machines/author-ready/sega/{SLUG}.json"
STALE_PARTIAL_PATH = ROOT / f"machines/partial/sega/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/sega/{SLUG}.md"
KNOWLEDGE_SEED_PATH = ROOT / f"tools/seeds/sega/{SLUG}.md"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/sega/{SLUG}.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / f"reports/spatial/sega/{SLUG}.md"
RUNTIME_EVIDENCE_PATH = f"evidence/runtime/whitestar/{SLUG}-service-tests-and-gameplay.json"
RUNTIME_202F_PATH = f"evidence/runtime/whitestar/{SLUG}-2-02-french-flippers.json"
RUNTIME_201_PATH = f"evidence/runtime/whitestar/{SLUG}-2-01-flippers.json"
RUNTIME_201F_PATH = f"evidence/runtime/whitestar/{SLUG}-2-01-french-flippers.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_IPDB_SOURCE = "ipdb.3878.independence-day"
IDENTITY_OPDB_SOURCE = "opdb.g4doq.independence-day"
MANUAL_SOURCE = register.MANUAL_SOURCE
CARDS_SOURCE = "cards.sega.independence-day.1996"
TABLE_SOURCE = register.TABLE_SOURCE
SCRIPT_SOURCE = TABLE_SOURCE.replace("vpx-table.", "vpx-script.")
EXTRACTION_SOURCE = TABLE_SOURCE.replace("vpx-table.", "vpx-extraction.")
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.independence-day.service-tests-and-gameplay"
# PinMAME set -> (version, evidence source, evidence document, ROM source, SHA-256 of the archive)
OTHER_VERSIONS = {
	"id4f": ("2.02 French", "runtime.independence-day.2-02-french", RUNTIME_202F_PATH, "rom.sega.independence-day.2-02-french", "44871c5aec837e5a2f542a77e3a1d941cf3345d4368d50999d9cd5c4253f3fde"),
	"id4_201": ("2.01", "runtime.independence-day.2-01", RUNTIME_201_PATH, "rom.sega.independence-day.2-01", "fe905e29fad0a0716c3b8027f9ff93bc71cb9f4ec56ca3952fd1af16bf521796"),
	"id4_201f": ("2.01 French", "runtime.independence-day.2-01-french", RUNTIME_201F_PATH, "rom.sega.independence-day.2-01-french", "b4ea4d249ca967ae95223d7c43c9835a7f1e0278d0f65423460f11c497da1c9b"),
}
ROM_SOURCE = "rom.sega.independence-day.2-02"

RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "d7eb473ca9cb2262763da50f3480f99a1f1b311f48e2801e4cd88e82ecad0b77"

PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2162.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2162"
TABLE_NAME = "Independence Day (Sega 1996) 2.0.vpx"
TABLE_SHA256 = "e8d49d0756467dbec0f6a44bbe7b8614765d6ccbd763cf7d77c5d48b330052a4"
SCRIPT_SHA256 = "6ddf6eee0033e7362f11cf6aeeabba393ca5d7883a452e7ff17e29b12713fc36"
# files, bytes and manifest SHA-256 of the extracted table
EXTRACTION = (711, 50976135, "f81974c8309a418570d91a926d697b16fb54ecd772d97554f6d47ec5e451215b")

MANUAL_SHA256 = "5ea12c12dac70ab082ea628a69f97ff989e84aa778e3a64e680a8f13a01741bf"
MANUAL_ORIGINAL_NAME = "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf"
CARDS_SHA256 = "107eaf9d3bf7bd8c401067def1658a74f24fb8b58d9403ec91362443a25d3927"
CARDS_ORIGINAL_NAME = "Sega_Independence_Day_755_5081_XX.pdf"
IPDB_FILES = "https://www.ipdb.org/files/3878/"
IPDB_CAPTURE_SHA256 = "4c619e962d1ed65ac396455958b4f4afa861b22640eabd28c8b7ccbcad6542ae"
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
	"segames.c gives every driver the same hardware record with servo board 520-5152-00, so routing, lamp columns, display and boards are identical. "
	"se.c watches the ROM's flipper-enable byte of drivers whose name begins with id4, so this driver publishes the game-on state at public 15."
)
_RUN = " A harness run shows the same flipper addresses, the same tilt and public 15 as with id4."
DRIVER_NOTES = {
	"id4": f"CPU 2.02 with the English display ROM 2.00. {_SHARED} It is the version the retained table loads.",
	"id4f": f"CPU 2.02, the same program as id4, with the French display ROM 2.00. {_SHARED}{_RUN}",
	"id4_201": f"CPU 2.01 with the English display ROM 2.00. {_SHARED}{_RUN}",
	"id4_201f": f"CPU 2.01 with the French display ROM 2.00. {_SHARED}{_RUN}",
}


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, grid text, location line, part cell, switch type, availability, roles, pulse)
MICRO, LEAF, OPTO, BUTTON = "microswitch", "leaf", "opto", "button"
_LEFT, _RIGHT, _GATE, _ROLLER, _POP, _BLADE = "500-5706-00", "500-5707-00", "180-5087-00", "180-5119-00", "180-5015-03", "180-5057-00"
_BELOW, _ASSEMBLY, _RAMP, _TROUGH, _DOOR = "below the playfield", "on its assembly", "on the plastic ramp", "on the trough below the board", "on the coin door"
_NO_PART = "no part number"
SWITCHES: dict[int, tuple[str, str, str, str, str, str, tuple[str, ...], bool]] = {
	2: ("4th Coin Slot", "4TH COIN SLOT", _DOOR, _NO_PART, "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT", _DOOR, _NO_PART, "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT /DBA", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT", _DOOR, _NO_PART, "other", "optional", ("cabinet.coin.fifth",), True),
	9: ("Mini-Loop", "MINI-LOOP", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	11: ("4-Ball Trough 1 (Left)", "4-BALL TROUGH #1 (LEFT)", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	12: ("4-Ball Trough 2", "4-BALL TROUGH #2", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	13: ("4-Ball Trough 3", "4-BALL TROUGH #3", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	14: ("4-Ball Trough 4 (Right)", "4-BALL TROUGH #4 (RIGHT)", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	15: ("4-Ball Trough VUK Opto", "4-BALL TROUGH VUK OPTO", _ASSEMBLY, "TRANS 520-5124-00, REC 520-5125-00", OPTO, "used", ("ball.position",), False),
	16: ("Shooter Lane", "SHOOTER LANE", _BELOW, "180-5100-01", MICRO, "used", ("ball.position",), False),
	**{first + n: (f"{side} Ramp {place}", f"{side.upper()} RAMP {place.upper()}", _RAMP, _GATE, MICRO, "used", ("ball.path",), True) for side, first in (("Left", 18), ("Center", 20), ("Right", 22)) for n, place in enumerate(("Enter", "Exit"))},
	24: ("Super Jackpot Stand-Up", "SUPER JACKPOT S-U", _BELOW, "500-5232-02", LEAF, "used", (), True),
	25: ("Mini-Loop Stand-Up", "MINI-LOOP S-U", _BELOW, "500-5857-06", LEAF, "used", (), True),
	27: ("Center Ramp Stand-Up", "CENTER RAMP S-U", _BELOW, "500-5857-04", LEAF, "used", (), True),
	28: ("Right Ramp Stand-Up Left", "RIGHT RAMP S-U LEFT", _BELOW, "500-5857-04", LEAF, "used", (), True),
	29: ("Right Ramp Stand-Up Right", "RIGHT RAMP S-U RIGHT", _BELOW, "500-5857-04", LEAF, "used", (), True),
	30: ("Left Top Lane", "LEFT TOP LANE", _BELOW, _LEFT, MICRO, "used", ("ball.path",), True),
	31: ("Middle Top Lane", "MIDDLE TOP LANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	32: ("Right Top Lane", "RIGHT TOP LANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	**{address: (f"Area 51 3-Bank {place}", f"AREA 51 3-BANK {printed}", _BELOW, "500-5857-06", LEAF, "used", (), True) for address, place, printed in ((33, "Top", "TOP"), (34, "Middle", "MID"), (47, "Bottom", "BOT"))},
	**{address: (f"Hurry-Up 3-Bank {place}", f"HURRY-UP 3-BANK {printed}", _BELOW, "500-5857-05", LEAF, "used", (), True) for address, place, printed in ((35, "Top", "TOP"), (36, "Middle", "MID"), (48, "Bottom", "BOT"))},
	37: ("Left Orbit Bottom", "LEFT ORBIT BOTTOM", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	38: ("Left Orbit Top", "LEFT ORBIT TOP", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	39: ("Right Orbit Top", "RIGHT ORBIT TOP", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	40: ("Right Orbit Bottom", "RIGHT ORBIT BOTTOM", _BELOW, _LEFT, MICRO, "used", ("ball.path",), True),
	41: ("Super VUK Enter Side", "SUPER VUK ENTER SIDE", _TROUGH, _BLADE, MICRO, "used", ("ball.path",), True),
	42: ("Alien Head Opto", "ALIEN HEAD OPTO", "above the playfield", "TRANS 520-5082-00, REC 520-5083-00", OPTO, "used", ("ball.path",), True),
	43: ("Head Under-Trough Rear", "HEAD UNDER-TROUGH REAR", _TROUGH, _BLADE, MICRO, "used", ("ball.path",), True),
	44: ("Super VUK", "SUPER VUK", _ASSEMBLY, "180-5116-00", MICRO, "used", ("ball.position",), False),
	45: ("Super VUK Enter Front", "SUPER VUK ENTER FRONT", _TROUGH, _BLADE, MICRO, "used", ("ball.path",), True),
	46: ("Head Under-Trough Front", "HEAD UNDER-TROUGH FRONT", _TROUGH, _BLADE, MICRO, "used", ("ball.path",), True),
	49: ("Left Turbo Bumper", "LEFT TURBO BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	50: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	51: ("Right Turbo Bumper", "TOP TURBO BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	52: ("Servo Open / Close", "SERVO OPEN / CLOSE", "on the alien motor base below the board", _ROLLER, MICRO, "used", (), False),
	53: ("Launch Button", "LAUNCH BUTTON", "on the cabinet", "500-6121-06", BUTTON, "used", ("cabinet.launch",), False),
	54: ("Start Button", "START BUTTON", "on the cabinet", "500-6090-02", BUTTON, "used", ("cabinet.start",), False),
	55: ("Slam Tilt", "SLAM TILT", _DOOR, "180-5022-00", "tilt", "used", ("cabinet.slam-tilt",), True),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "inside the cabinet", "HANGER 535-5319-00, CONTACT 535-7563-01", "tilt", "used", ("cabinet.tilt",), True),
	57: ("Left Outlane", "LEFT OUTLANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	58: ("Left Return Lane", "LEFT RETURN LANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	59: ("Left Slingshot", "LEFT SLINGSHOT", _ASSEMBLY, "180-5054-00", LEAF, "used", (), True),
	60: ("Right Outlane", "RIGHT OUTLANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	61: ("Right Return Lane", "RIGHT RETURN LANE", _BELOW, _RIGHT, MICRO, "used", ("ball.path",), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", _ASSEMBLY, "180-5054-00", LEAF, "used", (), True),
}
UNUSED_SWITCHES = (1, 8, 10, 17, 26, 63, 64)
# The names that the ROM's Switch Test shows in other words than the matrix.
SWITCH_TEST_NAMES = {14: "4-BALL TROUGH #4", 43: "HEAD UNDERTROUGH REAR", 46: "HEAD UNDERTROUGH FRONT"}
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]
_TRIPLE = lambda bank: f"One of three narrow targets in a row, the {bank} bank."
SWITCH_NOTES = {
	2: "By the cabinet wiring page a European coin door has this switch; the switch list gives no part number.",
	3: "Wired for a future coin slot; no switch is fitted.", 7: "Wired for a future coin slot; no switch is fitted.",
	9: "In the lane of the mini-loop, left of the alien head.",
	14: "The ball at the right end rests here against the cam of the lock-ball coil Q17.",
	15: "The beam crosses the up-kicker position behind the lock-ball cam. Public 1 is a ball in the beam.",
	16: "The ball waits here for the auto launch; there is no plunger.",
	18: "A wire gate behind the flap of the left ramp.", 19: "A wire gate where the left ramp leaves the board's rear, at the right side.",
	20: "A wire gate behind the flap of the center ramp.", 21: "A wire gate near the end of the center ramp, before the hole in its floor.",
	22: "A wire gate behind the flap of the right ramp.", 23: "A wire gate where the right ramp leaves the board's rear, at the left side.",
	24: "A square red target at the end of the lane just left of the alien head.", 25: "A narrow yellow target under the left ramp, to the right of the mini-loop's entrance.",
	**{n: "One of the three narrow green targets beside the ramp entrances." for n in (27, 28, 29)},
	**{n: _TRIPLE("left") for n in (33, 34, 47)}, **{n: _TRIPLE("center") for n in (35, 36, 48)},
	41: "A ball that comes from the alien head through the large plastic trough rolls over its blade into the super up-kicker.",
	42: "A beam across the front of the alien head. Public 1 is a ball in the beam.",
	43: "In the metal trough under the alien head, at its rear hole.", 46: "In the metal trough under the alien head, at its front hole.",
	44: "A ball that rests on the up-kicker closes it. All troughs below the board end here.",
	45: "A ball that fell into the hole at the right side rolls over its blade into the super up-kicker.",
	51: "Matrix grid and Switch Test call it TOP TURBO BUMPER; the switch list, the coil chart and the lamp matrix call this bumper the right one, and it stands at the right.",
	52: "A roller switch that the bracket on the left shaft of the alien head presses. Public 1 is an open head; PDF 44 says so and the Head Servo Test shows it.",
	54: "With credits, it starts a game or adds a player.",
}
_LINES = lambda first: f"its trigger holds it (lines {first}-{first + 1})"
SWITCH_SCRIPT = {
	**{n: "cvpmBallStack bsTrough (InitSw 0, 14, 13, 12, 11, line 163)" for n in (11, 12, 13, 14)}, 15: "the saucer bsTroughKick (line 167)",
	16: _LINES(298), 18: _LINES(300), 19: _LINES(302), 20: _LINES(304), 21: _LINES(306), 22: _LINES(308), 23: _LINES(310), 57: _LINES(312), 58: _LINES(314), 60: _LINES(316), 61: _LINES(318),
	37: _LINES(320), 38: _LINES(322), 39: _LINES(324), 40: _LINES(326), 30: _LINES(328), 31: _LINES(330), 32: _LINES(332), 9: _LINES(334),
	**{n: f"its target pulses it (line {line})" for n, line in ((25, 271), (27, 272), (28, 273), (29, 274), (24, 275), (47, 276), (34, 277), (33, 278), (48, 279), (36, 280), (35, 281))},
	41: "pulsed right after 46 or 43 (lines 209 and 221)", 42: "its trigger pulses it (line 246)", 43: "the kicker behind the head pulses it (line 220)", 46: "the kicker at the side of the head pulses it (line 208)",
	44: "cvpmBallStack bsvuk (InitSw 0, 44, line 171)", 45: "the hole's kicker pulses it (line 197)",
	**{n: f"its bumper pulses it (line {238 + n})" for n in (49, 50, 51)}, 52: "OpenAlien sets it with output 34 (lines 250 and 258)", 53: "the plunger key (lines 119 and 124)",
	56: "vpmNudge.TiltSwitch names the unused switch 1 instead (line 158), so the table never tilts", 59: "its slingshot pulses it (line 626)", 62: "its slingshot pulses it (line 606)",
}
# What the ROM did when a run closed the switch.
GAMEPLAY_RESPONSE = {
	5: "each coin gave four pulses on the optional coin meter output (24) and a flash on 23",
	9: "it energized the right control gate (20) within 0.1 s", 11: "it opened at every serve; closed again at the end of a ball it stopped the game-on state about 3 s later",
	15: "the ROM fired the trough up-kicker (1) about 0.3 s after it had closed", 16: "in multiball the auto launch (2) fired about 0.5 s after it had closed",
	19: "the display said 5 MILLION, COMPLETE RAMPS FOR RED ALERT", 21: "the display counted an alien towards the extra ball", 23: "the display said 5 MILLION, COMPLETE RAMPS FOR RED ALERT",
	24: "the flash lamps 25, 27 and 28 followed it", 32: "as the last of the three top lanes it advanced the bonus multiplier to 2X",
	37: "in the seconds after the right return lane (61) it energized the right control gate (20) within 0.1 s; unlit it left both gates alone and raised the value of the bumpers",
	40: "in the seconds after the left return lane (58) it energized the left control gate (19) within 0.1 s; unlit it left both gates alone and raised the value of the bumpers",
	42: "with a lock lit it raised the servo output 34 within 0.1 s", 44: "the super up-kicker (3) fired once the display was done, 1.1 to 11.8 s later; during a lock the servo output 34 fell 0.1 s after it had closed",
	47: "as the last of the three Area 51 targets it made the display say ALIEN SCAN IS READY", 48: "as the last of the three center targets it started the F-18 hurry-up",
	49: "it fired the left bumper (9) and raised the hurry-up value", 50: "it fired the bottom bumper (10) and raised the hurry-up value", 51: "it fired the right bumper (11) and raised the hurry-up value",
	53: "it fired the auto launch (2) within 0.1 s", 54: "the lock-ball coil (17) fired about 0.6 s later", 56: "the second closure tilted the game and ended the game-on state (15); the flipper buttons were dead from then on",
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
	88: ("Upper Flipper Button", "#5 UPPER FLIPPER BUTTON", "GRY-GRN", "CN6-P7", "cabinet", ("flipper.upper.right.button",), "button", False, "DS-5"),
}

# --- Solenoid data -----------------------------------------------------------------------------------
# Q number -> (label, printed name, kind, coil or bulb cell, power wire, power connection, voltage, control wire, control connection)
_POP_COIL, _BULB = "26-1200 / 090-5044-00", "#89 / 165-5000-89"
_HV, _LV, _FLASH = ("YEL-VIO", "J10-P4/5", 50), ("BRN", "J7-P1", 20), ("ORG", "J6-P10", 20)
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", "24-940 / 090-5036-01", *_HV, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "23-700 / 090-5022-01", *_HV, "BRN-RED", "J8-P3"),
	3: ("Super VUK", "SUPER VUK", "coil", "23-800 / 090-5001-01", *_HV, "BRN-ORG", "J8-P4"),
	6: ("Bottom Left Flashers", "FLASH BOTTOM-LT*2", "flasher", _BULB, *_FLASH, "BRN-BLU", "J8-P7"),
	7: ("Left and Right Ramp Flashers", "FLASH LT*1 RT-RAMP*1", "flasher", _BULB, *_FLASH, "BRN-VIO", "J8-P8"),
	8: ("European Token Dispenser", "EUROPEAN TOKEN DISPENSER", "coil", "N/A", *_HV, "BRN-GRY", "J8-P9"),
	9: ("Left Turbo Bumper", "LEFT TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-BRN", "J9-P1"),
	10: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-RED", "J9-P2"),
	11: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", "coil", _POP_COIL, *_HV, "BLU-ORG", "J9-P4"),
	12: ("Left Slingshot", "LEFT SLINGSHOT", "coil", _POP_COIL, *_HV, "BLU-YEL", "J9-P5"),
	13: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", _POP_COIL, *_HV, "BLU-GRN", "J9-P6"),
	14: ("Upper Flipper", "UPPER FLIPPER (50v RED/YEL)", "coil", "23-900 / 090-5020-30", "BLU-YEL / RED-YEL", "J10-P1/2", 50, "BLK-YEL", "J9-P7"),
	15: ("Left Flipper", "LEFT FLIPPER (50v RED/YEL)", "coil", "22-1080 / 090-5032-00", "GRY-YEL / RED-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8"),
	16: ("Right Flipper", "RIGHT FLIPPER (50v RED/YEL)", "coil", "22-1080 / 090-5032-00", "BLU-YEL / RED-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9"),
	17: ("Trough Lock Ball", "4-BALL TROUGH LOCK BALL", "coil", "24-940 / 090-5036-00", *_LV, "VIO-BRN", "J7-P2"),
	19: ("Left Control Gate", "LEFT CONTROL GATE", "coil", "32-1800 / 090-5031-00", *_LV, "VIO-ORG", "J7-P4"),
	20: ("Right Control Gate", "RIGHT CONTROL GATE", "coil", "32-1800 / 090-5031-00", *_LV, "VIO-YEL", "J7-P6"),
	23: ("Bottom Right Flasher", "FLASH BOTTOM-RT*1", "flasher", _BULB, *_FLASH, "VIO-BLK", "J7-P9"),
	24: ("Optional Coin Meter", "OPTIONAL COIN METER", "coil", "5v Meter", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	25: ("Mid Playfield Flasher", "FLASH MID PLAYFIELD*1", "flasher", _BULB, *_FLASH, "BLK-BRN", "J6-P1"),
	26: ("Center Ramp Dome Flasher", "FLASHCENTER RAMP*1", "flasher", _BULB, *_FLASH, "BLK-RED", "J6-P2"),
	27: ("Top Left Playfield Flasher", "FLASH TOP-LT PLAYFIELD*1", "flasher", _BULB, *_FLASH, "BLK-ORG", "J6-P3"),
	28: ("Ship and Pop Bumper Flashers 1", "FLASH SHIP*1 POPS*1", "flasher", "#906 / #89 / 165-5004-00", *_FLASH, "BLK-YEL", "J6-P4"),
	29: ("Ship and Pop Bumper Flashers 2", "FLASH SHIP*1 POPS*2", "flasher", "#906 / #89 / 165-5004-00", *_FLASH, "BLK-GRN", "J6-P5"),
	30: ("Pop Bumper Flasher", "FLASH POPS*1", "flasher", _BULB, *_FLASH, "BLK-BLU", "J6-P6"),
	31: ("Left Ramp Dome Flasher", "FLASH LEFT RAMP*1", "flasher", _BULB, *_FLASH, "BLK-VIO", "J6-P7"),
	32: ("Upper Right Flipper Flasher", "FLASH UPPER RT FLIPPER *1", "flasher", _BULB, *_FLASH, "BLK-GRY", "J6-P8"),
}
# Q number -> (control wire, control connection) of a transistor without a load
UNUSED_Q = {4: ("BRN-YEL", "J8-P5"), 5: ("BRN-GRN", "J8-P6"), 18: ("VIO-RED", "J7-P3"), 21: ("VIO-GRN", "J7-P7"), 22: ("VIO-BLU", "J7-P8")}
OPTIONAL_Q = {8: "cabinet.token-dispenser", 24: "cabinet.coin-meter"}
FLASHER_BULBS = {6: 2, 7: 2, 28: 2, 29: 3}
PUBLIC_BINDING = {15: 48, 16: 46}
_KICKS = "no callback; the {} kicks by itself"
SOLENOID_SCRIPT = {
	1: "bsTroughKick.SolOut (line 22)", 2: "AutoPlunger (line 23)", 3: "bsVUK.SolOut (line 24)", 8: "a knocker sound (line 28), though this machine has no knocker there",
	**{n: _KICKS.format("bumper object") for n in (9, 10, 11)}, **{n: _KICKS.format("slingshot wall") for n in (12, 13)},
	14: "no callback; the table moves its upper flipper with the lower right one (lines 66 and 68)", 15: "SolLFlipper, a callback on sLLFlipper, public 48 (line 54)", 16: "SolRFlipper, a callback on sLRFlipper, public 46 (line 53)",
	17: "SolLockout (line 35)", 19: "LGate (line 37)", 20: "RGate (line 38)",
	6: "lamp 106 (line 26), one light that stands elsewhere", 7: "lamp 107 (line 27), one light that stands elsewhere", 23: "lamp 123 (line 40)",
	**{n: f"lamp {100 + n} (line {17 + n}), {'two lights' if n == 30 else 'one light'} that stand{'' if n == 30 else 's'} elsewhere" for n in (26, 27, 28, 29, 30, 31, 32)}, 25: "lamp 125 (line 42)",
}
SOLENOID_NOTES = {
	1: "Lifts the ball at opto 15 into the shooter lane.", 2: "An arm that strikes the ball resting in the shooter lane. The game has no plunger.",
	3: "Throws the ball up onto the up-kicker's wire ramp, which joins the right wire ramp.",
	6: "Two bulbs below the board at the lower left, each under a hole.", 7: "One bulb below the board at the left side, one under the red dome on the right ramp, whose exit end lies at the left side.",
	8: "Fitted only with a token dispenser. The chart gives no coil. Nothing drove it in the gameplay runs.",
	14: "Its transistor fires from the upper flipper's own button, public 88; 82 alone does not fire it. The CPU applies 40 ms, then 1 ms every 12 ms while the button is held. PinMAME leaves this flipper on public 14.",
	17: "Turns a cam in the scoop above the trough's right end. Energized for a moment, it lets one ball through to the up-kicker and holds the next one back. The coil location drawing counts no coil above the playfield, but the drawing of the major assemblies (PDF 86) gives this one as mounted above it, and photographs show it there.",
	19: "Lifts the gate at the left end of the top arch. At rest it lets balls pass to the right only; energized, it lets a ball run from the right orbit over to the left one.",
	20: "Lifts the gate at the right end of the top arch. At rest it lets balls pass to the left only; energized, it lets a ball run from the left orbit or the mini-loop over to the right orbit.",
	23: "One bulb below the board at the lower right, under a hole. The ROM flashes it for each coin.",
	24: "Fitted only with the optional coin meter; the ROM gives it four pulses for each coin in the runs.",
	25: "One bulb below the board in the middle, under a hole.", 26: "One bulb under the red dome at the rear right corner of the center ramp.", 27: "One bulb below the board at the upper left, under a hole.",
	28: "A #906 bulb under the alien ship on the back panel and a #89 bulb below the board behind the bumpers.", 29: "A #906 bulb under the alien ship on the back panel and two #89 bulbs below the board among the bumpers.",
	30: "One bulb below the board among the bumpers, under an insert.", 31: "One bulb under the red dome on the left ramp, whose exit end lies at the right side.", 32: "One bulb below the board at the upper flipper, under a clear window.",
}
SERVO_ID = "servo.34-alien-head"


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
		if address == 1:
			notes += " The table names it as its tilt switch (line 158), without effect."
		return _device(
			switch_id(address), f"Not Used Matrix Position {address}", "switch", SWITCH_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, *((SCRIPT_SOURCE,) if address == 1 else ())),
			notes, normally_closed=False, pulse=False, spatial=not_applicable("unused", MANUAL_SOURCE), **common,
		)
	label, printed, mounting, part, switch_type, availability, roles, pulse = SWITCHES[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type}
	if re.fullmatch(r"\d{3}-\d{4}-\d{2}", part):
		physical["assembly_part_number" if part.startswith(("500-", "515-")) else "part_number"] = part
	notes = f'Matrix column {column + 1}, row {row + 1}. Printed "{printed}", {mounting}, {part if part == _NO_PART else f"part {part}"}. The ROM\'s Switch Test shows {f"the name {SWITCH_TEST_NAMES[address]}" if address in SWITCH_TEST_NAMES else "this name"} and these wires.'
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
	if address in (11, 12, 13, 14):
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
	wiring = {"board": f"{CPU_BOARD} dedicated-switch input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "J16-P10 (I/O power driver board)" if address in (81, 83, 88) else "CN7-P10", "return_component": "U206"}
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
	elif address in (82, 84, 88):
		physical["part_number"] = "180-5048-01" if address == 84 else "180-5151-00"
		other = {82: "45 and 46, the lower right flipper", 84: "47 and 48, the left flipper", 88: "14, the upper flipper"}[address]
		notes += f" Public 1 is a pressed button. In the harness runs holding it during a game drove public {other}{'' if address == 84 else '; after a tilt nothing'}."
		if address == 88:
			notes += (
				" The matrix page heads the row 5 NOT USED but names the button, the flipper circuit page draws its switch as normally open, and the ROM's Dedicated Switch Test shows its name and wires. The cabinet has two flipper buttons, one at each side, and its parts list names one switch for each, two different parts (PDF 85); "
				"so the right button closes 88 as well as 82, and a host sets both from it. The cabinet wiring page leaves 88 out. sega.vbs writes 81 for a staged upper button, which this ROM ignores."
			)
		refs += (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)
	else:
		notes += " Public 1 is a pressed button. The service-test runs navigated the Portals menu with it."
		refs += (RUNTIME_SOURCE,)
	if address != -3:
		notes += " The matrix page prints CN6-P1/-P11 as the ground of all dedicated inputs; "
		notes += "the flipper circuit page draws this switch's black wire to J16-P10." if address in (81, 83, 88) else "the cabinet wiring page returns this button to CN7-P10."
	if address not in (81, 83):
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	return _device(dedicated_id(address), label, "switch", SWITCH_GROUP, address, "used", refs, notes, aliases=tuple(aliases), physical=physical, wiring=wiring, **extra)


def input_devices() -> list[dict[str, Any]]:
	items = [_dedicated(address) for address in (-3, -2, -1, 0)]
	items += [_matrix_switch(address) for address in range(1, 65)]
	items += [_dedicated(address) for address in (81, 82, 83, 84, 88)]
	items += [_device(
		f"switch.{address}-flipper-column-hole", f"Unused Flipper-Column Input {address}", "switch", SWITCH_GROUP, address, "unused", (CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
		"dedswitch_r reads only public 81-84 and 88 of the flipper column, and the ROM's Dedicated Switch Test shows nothing for it.", aliases=(("pinmame.switch", str(address)),), normally_closed=False, pulse=False,
		spatial=not_applicable("unused", CORE_SOURCE),
	) for address in (85, 86, 87)]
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
	return {23: "FLASH BOTTTOM-RT*1", 26: "FLASH CENTER RAMP*1"}.get(number, Q_OUTPUTS[number][1].replace(" *", "*").replace("50v", "50V"))


def _q_output(number: int) -> dict[str, Any]:
	address = PUBLIC_BINDING.get(number, number)
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	aliases = (("pinmame.solenoid", str(address)), ("manual.address", f"Q{number}"))
	if number in UNUSED_Q:
		wire, connection = UNUSED_Q[number]
		notes = f"The coil chart prints this transistor NOT USED, without coil or wires, and the Single Coil Test shows it so. The board's wiring page gives its control wire as {wire} at {connection}."
		if number in (5, 21):
			notes += " Step 5 of that test pulses public 21 instead of 5, a slip of the ROM between two outputs without a load."
		return _device(q_id(number), f"Not Used Driver Q{number}", "coil", SOLENOID_GROUP, address, "unused", refs, notes, aliases=aliases, spatial=not_applicable("unused", MANUAL_SOURCE))
	label, printed, kind, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	physical: dict[str, Any] = {"part_number": part.split(" / ")[-1]} if " / " in part else {}
	if kind == "flasher":
		physical["quantity"] = FLASHER_BULBS.get(number, 1)
	notes = f'Coil chart row #{f"F{number - 24}" if number > 24 else number} "{printed}", {part}. Step {number} of the ROM\'s Single Coil Test {"shows" if number == 24 else f"fires public {address} under"} the name {runtime_coil_name(number)}{" but fires nothing" if number == 24 else ""}.'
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
		"PinMAME's own state, not transistor Q15: se.c sets it while the ROM's flipper-enable byte is non-zero. In the runs of all four drivers it rose when the ball was launched, or before that with the ball in the shooter lane, fell at the end of the ball and fell on a tilt."
	), VPM_LIBRARY_SOURCE, RUNTIME_SOURCE, *(item[1] for item in OTHER_VERSIONS.values())))
	items.append(_virtual(16, "remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "unused", "se.c moves transistor Q16 to 45/46 and nothing else drives 16."))
	for address, side, number in ((45, "Right", 16), (47, "Left", 15)):
		items.append(_virtual(address, f"{side.lower()}-flipper-drive-state", f"{side} Flipper Drive State", "used", (
			f"The accumulated drive of transistor Q{number}. It rises and falls with public {address + 1}, where the one {side.lower()} flipper coil is bound."
		), RUNTIME_SOURCE))
	items.append(_virtual(33, "spare-servo-board-line", "Spare Servo Board Line (Not Used)", "unused", (
		"Bit 0 of the auxiliary latch, ORG-BRN from J2-P1 to CN1-P3 of the servo board. The manual says that this wire is connected but not used: it only lets the older Tommy servo board 520-5078-00 stand in. "
		"The ROM pulses it for about 0.5 s at each start, launch and head movement."
	), MANUAL_SOURCE, RUNTIME_SOURCE))
	items.append(_device(
		SERVO_ID, "Alien Head Servo", "servo", SOLENOID_GROUP, 34, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE),
		"Bit 1 of the auxiliary latch, the DATA line of servo controller board 520-5152-00. It is a level, not a pulse: 1 turns the servo to the open head, 0 to the closed one, and it stays at 1 for as long as the head is open. "
		"Two trimmers on the board set the two positions. The ROM's Head Servo Test shows HEAD OPEN with 1 and HEAD CLOSED with 0. Table script: OpenAlien (line 51).",
		aliases=(("pinmame.solenoid", "34"), ("manual.address", "J2-P2")), physical={"part_number": "041-5045-00"},
		wiring={"board": "Servo controller board 520-5152-00", "control_wire": "ORG-RED", "control_connection": "J2-P2 to CN1-P4", "power_wire": "RED", "power_connection": "CN1-P6", "nominal_voltage_v": 5, "voltage_type": "dc"},
	))
	for address in (*range(35, 45), 49, 50):
		items.append(_virtual(address, "reserved", f"Reserved Address {address}", "unused", (
			"se.c passes the servo board's two bits to 33 and 34 and leaves this one at 0; no run moved it." if address < 37
			else "PinMAME's simulated ball shooter; this machine's auto launch is public 2." if address == 49 else "Nothing in se.c drives this address for these drivers."
		), *((RUNTIME_SOURCE,) if address < 37 else ())))
	return sorted(items, key=lambda item: item["binding"]["device"])


# --- Lamp data ---------------------------------------------------------------------------------------
# address -> (label, printed name)
LAMPS: dict[int, tuple[str, str]] = {
	1: ("Bonus 2X", "2X"), 2: ("Bonus 4X", "4X"), 3: ("Bonus 10X", "10X"), 4: ("Bonus 6X", "6X"), 5: ("Bonus 8X", "8X"),
	6: ("Release City Destroyers 1", "RELEASE CITY DESTROYERS"), 7: ("Release City Destroyers 2", "RELEASE CITY DESTROYERS"), 8: ("Hold Bonus", "HOLD BONUS"),
	9: ("Release Attackers 1", "RELEASE ATTACKERS"), 10: ("Release Attackers 2", "RELEASE ATTACKERS"), 11: ("Special Left", "SPECIAL (LEFT)"), 12: ("Light Combo Left", "LIGHT COMBO (LEFT)"), 13: ("Light Combo Right", "LIGHT COMBO (RIGHT)"),
	14: ("Special Right", "SPECIAL (RIGHT)"), 15: ("Alien Scan", "ALIEN SCAN"), 16: ("Initiate Computer Virus", "INITIATE COMPUTER VIRUS"),
	17: ("Area 51 3-Bank Bottom", "AREA 51 3-BANK BOT"), 18: ("Area 51 3-Bank Middle", "AREA 51 3-BANK MID"), 19: ("Area 51 3-Bank Top", "AREA 51 3-BANK TOP"),
	20: ("Left Ramp 10 Million", "LEFT RAMP 10 MIL"), 21: ("Left Ramp 20 Million", "LEFT RAMP 20 MIL"), 22: ("Left Ramp Arrow", "LEFT RAMP ARROW"), 23: ("F-18 Hurry-Up", "F-18 HURRY-UP"), 24: ("Left Orbit Arrow", "LEFT ORBIT ARROW"),
	25: ("Lock 1", "LOCK 1"), 26: ("Lock 2", "LOCK 2"), 27: ("Lock 3", "LOCK 3"), 28: ("Increase Jackpot", "INCREASE JACKPOT"),
	29: ("Hurry-Up 3-Bank Bottom", "HURRY-UP 3-BANK BOT"), 30: ("Hurry-Up 3-Bank Middle", "HURRY-UP 3-BANK MID"), 31: ("Hurry-Up 3-Bank Top", "HURRY-UP 3-BANK TOP"), 32: ("Russell", "RUSSELL"),
	33: ("Right Ramp 10 Million", "RIGHT RAMP 10 MIL"), 34: ("Right Ramp 20 Million", "RIGHT RAMP 20 MIL"), 35: ("Right Ramp Arrow", "RIGHT RAMP ARROW"), 36: ("Mini-Loop Arrow", "MINI-LOOP ARROW"), 37: ("Area 51 Arrow", "AREA 51 ARROW"),
	38: ("Super Jackpot", "SUPER JACKPOT"), 39: ("Mini-Loop Stand-Up", "MINI-LOOP STAND-UP"), 41: ("Combo", "COMBO"), 42: ("Alien Head Circle", "ALIEN HEAD CIRCLE"), 43: ("Center Ramp Stand-Up", "CENTER RAMP S-U"),
	44: ("Right Ramp Stand-Up Left", "RIGHT RAMP S-U LEFT"), 45: ("Right Ramp Stand-Up Right", "RIGHT RAMP S-U RIGHT"), 46: ("Extra Ball", "EXTRA BALL"), 47: ("Center Ramp Arrow", "CENTER RAMP ARROW"), 48: ("Right Orbit", "RIGHT ORBIT"),
	49: ("Left Turbo Bumper", "LEFT TURBO BUMPER"), 50: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER"), 51: ("Right Turbo Bumper", "RIGHT TURBO BUMPER"),
	52: ("Left Top Lane", "LEFT TOP LANE"), 53: ("Middle Top Lane", "MIDDLE TOP LANE"), 54: ("Right Top Lane", "RIGHT TOP LANE"),
	55: ("Left Flipper Eye 1", "LEFT FLIPPER"), 59: ("Left Flipper Eye 2", "LEFT FLIPPER"), 60: ("Left Flipper Eye 3", "LEFT FLIPPER"),
	56: ("Right Flipper Eye 1", "RIGHT FLIPPER"), 61: ("Right Flipper Eye 2", "RIGHT FLIPPER"), 63: ("Right Flipper Eye 3", "RIGHT FLIPPER"),
	57: ("Alien Eyes", "ALIEN EYES"), 58: ("Shoot Again", "SHOOT AGAIN"), 62: ("Release City Destroyers 3", "RELEASE CITY DESTROYERS"), 64: ("Launch Button", "LAUNCH BUTTON"), 65: ("Release Attackers 3", "RELEASE ATTACKERS"),
}
LAMP_TEST_NAMES = {23: "F-18 HURRYUP"}
# The cells that print a #44 bulb; 57 is one of them, though its assembly fits a #555.
BAYONET_LAMPS = (8, 11, 12, 13, 14, 16, 23, 24, 35, 38, 45, 48, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 63, 64)
DARK_IN_TABLE = (57, 64)
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U17"), ("YEL-RED", "J13-P8", "U16"), ("YEL-ORG", "J13-P7", "U15"), ("YEL-BLK", "J13-P6", "U14"), ("YEL-GRN", "J13-P5", "U13"), ("YEL-BLU", "J13-P4", "U12"), ("YEL-VIO", "J13-P3", "U11"), ("YEL-GRY", "J13-P1", "U10")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), ("RED", "J12-P11")]
_EYES = "One of three small bulbs in a row under one alien eye of the artwork in front of the flippers; counted from the left the three are {}."
LAMP_NOTES = {
	**{n: "In the bumper, under its cap." for n in (49, 50, 51)},
	**{n: _EYES.format("55, 59 and 60") for n in (55, 59, 60)}, **{n: _EYES.format("56, 61 and 63") for n in (56, 61, 63)},
	57: (
		"Between the two halves of the alien head, on the snubber plate, where it lights the eyes. The parts list of that plate (PDF 77) fits a #555 wedge bulb with a green rubber cover in a wedge base socket, against the #44 of the matrix; the assembly decides. "
		"The table has no such lamp."
	),
	64: "In the launch button on the cabinet.",
}


def lamp_id(address: int) -> str:
	return f"lamp.{address}-{slug(LAMPS[address][0])}" if address in LAMPS else f"lamp.{address}-not-used"


def _lamp_line(address: int) -> int:
	"""Line of the table script's lamp update that writes the lamp."""
	return 404 + address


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
		bayonet = address in BAYONET_LAMPS
		physical: dict[str, Any] = {"part_number": "165-5000-44" if bayonet and address != 57 else "165-5002-00"}
		shown = f"the name {LAMP_TEST_NAMES[address]}" if address in LAMP_TEST_NAMES else "this name"
		notes = f'Matrix row {row + 1}, column {column + 1}. Printed "{printed}", #{"44" if bayonet else "555"} Bulb. The ROM\'s Single Lamp Test shows {shown} and lights it.'
		if address in LAMP_NOTES:
			notes += f" {LAMP_NOTES[address]}"
		notes += f" Table script: {f'its line for the lamp is commented out (line {_lamp_line(address)})' if address in DARK_IN_TABLE else f'UpdateLamps writes Light{address} (line {_lamp_line(address)})'}."
		extra: dict[str, Any] = {}
		if address == 64:
			physical["location"] = "cabinet"
			extra = {"roles": ["cabinet.launch"], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)}
		items.append(_device(lamp_id(address), label, "lamp", LAMP_GROUP, address, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE), notes, physical=physical, **common, **extra))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE),
		"One relay, driven by transistor Q200, switches 6.3v AC to the fused circuits yellow (F25), green (F26) and violet (F27), so all of them follow public 0 together; brown (F24) is printed N/U. The playfield has 38 of these sockets: the bulb table counts 60 #44 bulbs "
		"there, 22 of which belong to the lamp matrix. The cabinet wiring page draws two more lamps in the coin door on the green circuit. PinMAME publishes 9 for on and 0 for off; the ROM switched the light off on a tilt. Table script: UpdateGI (lines 101-111).",
		aliases=(("pinmame.gi", "0"),), physical={"location": "playfield and coin door", "quantity": 40, "part_number": "165-5000-44"},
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
		_mechanism("trough", "Four-ball trough with lock-ball cam", "kicker", [q(17), q(1)], [s(11), s(12), s(13), s(14), s(15)],
			"Drained balls roll to the right and rest on roller switches 14, 13, 12 and 11; four balls close all four, and a cam in the scoop holds the first one at 14. Q17 turns the cam for a moment and lets one ball through, so 11 opens as the others roll down one place. "
			"The ball comes to rest in the beam of opto 15 and Q1 lifts it into the shooter lane about 0.3 s later. In a run in which no ball moved the ROM repeated Q17 about every 0.7 s, five times, then fired Q2, Q1 and Q2 and began again.", manual_run, "500-5989-14-45"),
		_mechanism("shooter", "Auto launch", "kicker", [q(2)], [s(16), s(53)],
			"The served ball rests on switch 16 and the display shows a shooting game with a skill shot. The launch button 53 makes the ROM fire Q2, whose arm strikes the ball. During multiball the ROM fires Q2 by itself about 0.5 s after 16 has closed. There is no plunger.", run, "500-5477-05-45"),
		_mechanism("orbits", "Orbits, control gates and top lanes", "gate", [q(19), q(20)], [s(37), s(38), s(39), s(40), s(30), s(31), s(32)],
			"The orbit runs up the left side over 37 and 38, along the top arch and down the right side over 39 and 40, or the other way. A one-way ball gate hangs at each end of the arch. A ball pushes the first gate open and is stopped by the second one, falls into the lanes 30-32 and on to the bumpers. "
			"The coil of the second gate lifts it, and the ball runs on down the other side: Q20 for a ball from the left or from the mini-loop, Q19 for a ball from the right. In the runs the ROM did so only for a lit loop: after the left return lane 58 the right orbit switch 40 energized Q19, "
			"after the right return lane 61 the left orbit switch 37 energized Q20, each within 0.1 s and until about 0.3 s after the ball had reached the last switch of the other side. In the hurry-up the left orbit energized Q20 about 2 s after 38.", run),
		_mechanism("mini-loop", "Mini-loop", "other", [], [s(9), s(25)],
			"A short lane left of the alien head that passes 9 and a one-way gate without a switch and joins the top arch. In the runs 9 energized the right control gate Q20 within 0.1 s, so the ball runs down the right orbit over 39 and 40; with the gate closed it falls into the top lanes. Target 25 stands to the right of its entrance, under the left ramp.", run),
		_mechanism("left-ramp", "Left ramp", "other", [], [s(18), s(19)],
			"The ramp starts at the left at gate 18 and crosses along the rear to the right side, where it passes gate 19 and a one-way wire gate without a switch. The left wire ramp leads from there back across the board to the left return lane (58).", run, "500-6083-00-45"),
		_mechanism("center-ramp", "Center ramp", "other", [], [s(20), s(21)],
			"The ramp starts in the middle at gate 20, curls round to the right side and leads down it. Behind gate 21 the ball falls through a hole in the ramp's floor onto the board near the upper flipper.", run, "500-6082-00-45"),
		_mechanism("right-ramp", "Right ramp", "other", [], [s(22), s(23)],
			"The ramp starts at the right at gate 22 and crosses along the rear to the left side, where it passes gate 23 and a one-way wire gate without a switch. The right wire ramp leads from there back across the board to the right return lane (61).", run, "500-6081-00-45"),
		_mechanism("alien-head", "Splitting alien head", "motorized", [SERVO_ID], [s(52), s(42), s(43), s(46)],
			"The head stands in an opening in the middle of the upper board. A servo motor below it turns two upright shafts that mesh through two spur gears, so both halves swing outwards together. A bracket on the left shaft presses roller switch 52 while the head is open. Closed, the head is a target: a hit breaks beam 42 across its front. "
			"With a lock lit, that hit makes the ROM raise output 34 within 0.1 s. The next ball runs between the halves and falls through one of two holes, past 46 (front) or 43 (rear), into a metal trough and through the large plastic one past 41 into the super up-kicker; 34 falls about 0.1 s after 44 has closed. "
			"After the third lock 34 stays at 1, the up-kicker returns the ball, the trough serves the other three and the open head scores the jackpots. The manual asks for halves that touch gently when closed and stop 1/32 to 1/16 inch before the posts when open.", run, "500-6145-00-45",
			[
				{"id": "position.closed", "label": "Closed (home)", "sensors": [], "description": "Output 34 is at 0 and 52 at 0; balls bounce off the head."},
				{"id": "position.open", "label": "Open", "sensors": [s(52)], "description": "Output 34 is at 1 and 52 at 1; a ball can run in."},
			]),
		_mechanism("super-vuk", "Super up-kicker and the troughs below the board", "kicker", [q(3)], [s(44), s(41), s(45)],
			"Two ways lead here below the board: the plastic trough from the alien head over 41 and a short metal one from the hole at the right side over 45. The ball comes to rest on 44 and Q3 throws it up onto a wire ramp that joins the right wire ramp, so it comes to the right return lane (61). "
			"The ROM waits for the display: 1.1 s after a jackpot, about 4.3 s after a lock, 11.8 s at the start of multiball.", run, "500-5996-01-45"),
		_mechanism("alien-ship", "Alien ship", "toy", [], [],
			"A plastic ship on a fixed bracket of the back panel, in front of a mirror. Two #906 bulbs under it flash with outputs 28 and 29. It doesn't move.", (MANUAL_SOURCE, register.BOARD_SOURCE), "500-6034-00-45"),
		_mechanism("left-flipper", "Left flipper", "other", [q(15)], [d(84), d(83)],
			"One 22-1080 coil on Q15, public 48. Button 84 makes the CPU apply 50v DC for 40 ms, then 1 ms every 12 ms. The end-of-stroke contact 83 opens at the top of the stroke and closes again if a ball pushes the bat back, which repeats the 40 ms pulse.",
			(*manual_run, CORE_SOURCE), "500-5944-12"),
		_mechanism("right-flipper", "Right flipper", "other", [q(16)], [d(82), d(81)],
			"One 22-1080 coil on Q16, public 46, driven like the left one from button 82, with end-of-stroke contact 81.", (*manual_run, CORE_SOURCE), "500-5944-02"),
		_mechanism("upper-flipper", "Upper right flipper", "other", [q(14)], [d(88)],
			"One 23-900 coil on Q14, public 14, at the right side in front of the right ramp's entrance. Input 88 alone makes the CPU drive it, with the same pulses as the lower flippers. Its parts list has an end-of-stroke switch, but the circuit page connects none to the CPU.", (*manual_run, CORE_SOURCE), "500-5944-03"),
		_mechanism("left-slingshot", "Left slingshot", "kicker", [q(12)], [s(59)], "Either of two blade switches behind the rubber closes 59 and the ROM fires Q12.", manual_run),
		_mechanism("right-slingshot", "Right slingshot", "kicker", [q(13)], [s(62)], "Either of two blade switches behind the rubber closes 62 and the ROM fires Q13.", manual_run),
		*(_mechanism(f"{suffix}-bumper", f"{suffix.capitalize()} turbo bumper", "kicker", [q(coil)], [s(switch)],
			f"A ball on the skirt closes {switch} and the ROM fires Q{coil}, which pulls the ring down. Lamp {lamp} lights the cap.", manual_run) for suffix, coil, switch, lamp in (("left", 9, 49, 49), ("bottom", 10, 50, 50), ("right", 11, 51, 51))),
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


IMAGE_DERIVATIONS: dict[str, str] = {
	"switch-locations": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 35, crop box 0.1,0.07,0.505,0.73, scanned page rendered at its native resolution (embedded image xref 102, 1275px across 8.50in), rendered at 150 dpi, grayscale, 517x1090 WebP quality 45",
	"coil-locations": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 37, crop box 0.1,0.06,0.48,0.74, scanned page rendered at its native resolution (embedded image xref 108, 1275px across 8.50in), rendered at 150 dpi, grayscale, 485x1122 WebP quality 45",
	"flash-locations": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 36, crop box 0.03,0.37,0.97,0.94, scanned page rendered at its native resolution (embedded image xref 105, 1275px across 8.50in), rendered at 150 dpi, grayscale, 1199x941 WebP quality 40",
	"lamp-locations": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 41, crop box 0.05,0.15,0.9,0.95, scanned page rendered at its native resolution (embedded image xref 120, 1275px across 8.50in), rendered at 150 dpi, grayscale, 1085x1321 WebP quality 40",
	"playfield-parts-below": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 98, crop box 0.48,0.04,0.95,0.82, scanned page rendered at its native resolution (embedded image xref 291, 1275px across 8.50in), rendered at 150 dpi, grayscale, 600x1287 WebP quality 40",
	"ramps-and-troughs": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 87, crop box 0.02,0.02,0.97,0.8, scanned page rendered at its native resolution (embedded image xref 258, 1275px across 8.50in), rendered at 150 dpi, grayscale, 1212x1287 WebP quality 35",
	"gi-wiring": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 102, crop box 0.04,0.77,0.44,0.95, scanned page rendered at its native resolution (embedded image xref 303, 1275px across 8.50in), rendered at 150 dpi, grayscale, 510x298 WebP quality 60",
	"flipper-circuit": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 103, crop box 0.08,0.09,0.72,0.95, scanned page rendered at its native resolution (embedded image xref 306, 1275px across 8.50in), rendered at 150 dpi, grayscale, 816x1420 WebP quality 30",
	"servo-controller": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 104, crop box 0.02,0.17,0.95,0.51, scanned page rendered at its native resolution (embedded image xref 309, 1275px across 8.50in), rendered at 150 dpi, grayscale, 1187x562 WebP quality 40",
	"cabinet-wiring": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 110, crop box 0.02,0.01,0.75,0.55, scanned page rendered at its native resolution (embedded image xref 327, 1275px across 8.50in), rendered at 150 dpi, grayscale, 932x892 WebP quality 30",
	"mechanism-assemblies": "Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf page 77, crop box 0.05,0.003,0.95,0.475, scanned page rendered at its native resolution (embedded image xref 228, 1275px across 8.50in), rendered at 150 dpi, grayscale, 1149x780 WebP quality 35",
}


def _excerpt(name: str, locator: str, *, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	path = EXCERPT_ROOT / f"{name}.md"
	record: dict[str, Any] = {"id": f"excerpt.independence-day.{name}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path)}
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
	rights = {"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "Uncredited author of the table; Francisco666 (redraw of the playfield picture)"}
	count, size, digest = EXTRACTION
	return [
		{
			"id": TABLE_SOURCE, "kind": "vpx_table", "known_working": True, "uri": table_uri + quote(TABLE_NAME), "original_filename": TABLE_NAME, "sha256": TABLE_SHA256,
			"locator": (
				f"Retained VPX recreation without an author in its data; its playfield picture is signed \"REDRAW FRANCISCO666 MADE IN 2019\". Playfield bounds {TABLE_BOUNDS}; normalized coordinates are x/{PLAYFIELD_WIDTH:g} and "
				f"y/{PLAYFIELD_HEIGHT:g}. The picture shows the routed holes of the board. Object seed {register.SPATIAL_SEED}."
			), **rights,
		},
		{
			"id": SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True, "uri": table_uri + quote(f"{folder}/script.vbs"), "original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": "Embedded script of the retained table: cGameName id4, sega.vbs 3.1. Known defects: it names the unused switch 1 for the tilt, moves the upper flipper with Q16 instead of Q14, leaves lamps 57 and 64 out and puts most flash lights elsewhere than the machine's lamps.", **rights,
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
	family = "families/opdb/g4doq.json"
	printed = {"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Sega Pinball, Inc.; hosted by the Internet Pinball Database"}
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for id4 and its three clones.", "license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c lines 121-161 (GEN_WS, display 128x32, servo board 520-5152-00; ROM sets and drivers id4, id4f, id4_201 and id4_201f); "
				"src/wpc/se.c switch_r (~core_getSwCol), dedswitch_r (81-84 and 88), dip_r, se_solenoid_w (Q15 and Q16 moved to 47 and 45), the fast-flip watch for driver names beginning with id4 (lines 392-393, public 15), "
				"the #89 bulb model of 6-7, 23 and 25-32 (lines 461-464), the servo board at 33 and 34 (lines 853-862), the G.I. relay at gi[0] and the memory-protect gate on -3; src/wpc/core.c core_updateSw, which rewrites end-of-stroke inputs 81 and 83."
			),
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "controllers/pinmame/whitestar.json"),
			"locator": "Whitestar public switch, DIP, solenoid, lamp and GI address rules and notes", "license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_IPDB_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=3878", "sha256": IPDB_CAPTURE_SHA256, "acquired_at": "2027-01-01T18:14:08Z",
			"locator": (
				"IPDB machine 3878: Sega Pinball, July 1996, model 45, Whitestar, about 1,500 units, 3 flippers, a splitting alien head, a spaceship and two multiball modes; design by Rob Hurtado. "
				f"Retained at {manuals_uri}ipdb-3878.html."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
		},
		{
			"id": IDENTITY_OPDB_SOURCE, "kind": "human_review", "uri": f"internal:{family}", "revision": "repository", "sha256": _file_sha256(ROOT / family),
			"locator": "Committed OPDB family G4doQ, whose one machine is G4doQ-MKNN9", "license": "NOASSERTION", "attribution": "Open Pinball Database contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": IPDB_FILES + MANUAL_ORIGINAL_NAME, "original_filename": MANUAL_ORIGINAL_NAME, "sha256": MANUAL_SHA256, "acquired_at": "2027-01-01T18:14:12Z",
			"locator": f"Sega Independence Day game manual with schematics, 151 scanned pages without text, IPDB machine 3878's file, retained as {manuals_uri}{MANUAL_ORIGINAL_NAME}. Printed page numbers are 14 lower than PDF pages, but PDF 68 to 82 are printed 70 to 84 and PDF 83 to 98 are printed 53 to 68.",
			**printed, "excerpts": [_excerpt(name, locator) for name, locator in MANUAL_EXCERPTS.items()],
		},
		{
			"id": CARDS_SOURCE, "kind": "manual", "uri": IPDB_FILES + CARDS_ORIGINAL_NAME, "original_filename": CARDS_ORIGINAL_NAME, "sha256": CARDS_SHA256, "acquired_at": "2027-01-01T18:14:15Z",
			"locator": f"Sega instruction cards 755-5081-XX in several languages, 6 pages, retained as {manuals_uri}{CARDS_ORIGINAL_NAME}", **printed,
			"excerpts": [_excerpt("instruction-card", "PDF page 1, card 755-5081-00 USA")],
		},
		*_table_sources(),
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/libraries/vpinmame-3.61/sega.vbs", "original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": f"VPinMAME Sega/Stern Whitestar script library the table loads, retained beside core.vbs (SHA-256 {VPM_CORE_SHA256}).",
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs lines 20-39 (constants), 52-69 (DIP form) and 72-88 (key handler)", credit="curator, quoted from the library file")],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/id4.zip", "revision": "2.02", "sha256": ROM_ARCHIVE_SHA256,
			"locator": (
				"User-authorized read-only archive with the id4 2.02 ROM set; identifies the ROM the harness booted. Its CPU and display ROMs are the pinned ones; its second sound sample ROM id4sdu17.400 has the SHA-1 0068901f0f... instead of the pinned b94c60e3..., "
				"which the archives of the other three drivers hold. Sound samples don't touch switches, outputs or the display, and the run of each of those three agrees with id4. ROM bytes stay external."
			),
			"license": "NOASSERTION", "attribution": "Sega Pinball game code",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_EVIDENCE_PATH),
			"locator": (
				f"{len(runtime.DOCUMENTS[RUNTIME_EVIDENCE_PATH][2])} LibPinMAME harness runs of id4 2.02 (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}...) from empty NVRAM with built-in mechanisms off: "
				f"{_runs(RUNTIME_EVIDENCE_PATH)}. Scenarios are under tools/harness-scenarios/whitestar; tools/independence_day_runtime_evidence.py derives the evidence."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		*_other_sources(),
		*register.sources(ROOT),
	]


MANUAL_EXCERPTS = {
	"switch-matrix": "PDF page 6, printed page iv, switch matrix grid and dedicated switches, with the part numbers of PDF page 35",
	"switch-locations": "PDF page 35, printed page 21, switch location drawing",
	"lamp-matrix": "PDF page 6, printed page iv, lamp matrix grid",
	"lamp-locations": "PDF page 41, printed page 27, lamp location drawing",
	"coil-table": "PDF pages 38-39, printed pages 24-25, Coils Detailed Chart Table",
	"coil-locations": "PDF page 37, printed page 23, coil location drawing",
	"flash-locations": "PDF page 36, printed page 22, flash lamp location drawing",
	"gi-wiring": "PDF page 102, printed page 88, General Illumination circuit",
	"playfield-parts-below": "PDF page 98, printed page 68, light boards, servo motor board and optos on the underside",
	"ramps-and-troughs": "PDF pages 86-87, printed pages 56-57, major assemblies, ramps and troughs",
	"flipper-circuit": "PDF page 103, printed page 89, 3-flipper circuit wiring diagram",
	"servo-controller": "PDF pages 44 and 104, printed pages 30 and 90, Head Servo Test and servo controller board",
	"cabinet-wiring": "PDF pages 110 and 85, printed pages 96 and 55, cabinet and coin door wiring and cabinet parts",
	"mechanism-assemblies": "PDF pages 68-82, printed pages 70-84, assembly drawings and part tables",
	"bulbs-and-sockets": "PDF pages 95-97, printed pages 65-67, bulbs and sockets",
	"game-rules": "PDF pages 21-23, printed pages 7-9, game rules",
}


# --- Build ---------------------------------------------------------------------------------------------
def build(measured: dict[str, Any]) -> dict[str, Any]:
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": NAME, "manufacturer": "Sega", "year": 1996, "kind": "physical_pinball", "model_number": "45", "ipdb_id": 3878, "opdb_id": "G4doQ-MKNN9",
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
		f"# {NAME} (Sega, 1996) spatial audit", "",
		f"- {TABLE_NAME}: table `{TABLE_SHA256}`, script `{SCRIPT_SHA256}`, {extraction['file_count']}-file extraction manifest `{extraction['manifest_sha256']}`.", f"- Manual `{MANUAL_SHA256}`.", "",
		f"The table has the bounds `{TABLE_BOUNDS}`. Table coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}, rounded to at most six places.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record. Each device's note says how its place was found.", "",
		"## Pages", "", f"Every measured part agrees with its check within {figures['limit']} of the playfield and lies inside the controls of its page. The register is `{figures['seed']}`, the tool `tools/independence_day_register.py`.", "",
	]
	for name, page in figures["pages"].items():
		fit = f" {page['controls']} controls; leaving each out in turn misses by at most {page['leave_one_out_max']:.4f}." if "leave_one_out_max" in page else ""
		lines.append(f"- **{name}:** {page['locator'].rstrip('.')}.{fit}")
	lines += ["", "## Parts below the board", "", "An assembly's own view shows where a switch or a lamp sits in it. These views were laid on a drawing of the whole playfield by a similarity through points that both show.", ""]
	for name, item in figures["insets"].items():
		lines.append(f"- **{name}:** {item['locator'].rstrip('.')}. The view fits within {item['view_off']:.4f}." + (f" {item['seen']['page']} shows the part {item['seen']['offset']:.3f} away." if "seen" in item else ""))
	lines.append(f"- **trough:** {figures['along']['trough']['locator']}")
	alone = [*figures["drawn"], *(name for name, item in figures["insets"].items() if "seen" not in item)]
	lines += ["", f"Each of these parts rests on one drawing alone: {', '.join(f'`{name}`' for name in alone)}. Their notes say so, and no source disagrees.", "", "## Lamp above the board", ""]
	for name, item in figures["raised"].items():
		lines.append(
			f"The lamp `{name}` stands between the halves of the alien head. Four photographs of one machine put it at ({item['x']}, {item['y']}), {item['height']:.0f} table units above the board. Every mixture of two readers' points and of the lenses that the controls allow "
			f"stays within {item['mixed']:.3f}, all errors at once in the worst directions within {item['worst']:.3f}. The middle between the table's two head halves lies {item['head_offset']:.3f} away."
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
