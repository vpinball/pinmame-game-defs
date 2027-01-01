"""Curate the physical Stern High Roller Casino (2001) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and takes the placements from ``high_roller_casino_register.py``, which computes them from committed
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
import high_roller_casino_register as register  # noqa: E402
import high_roller_casino_runtime_evidence as runtime  # noqa: E402


MACHINE_ID = "stern.high-roller-casino.2001"
NAME = "High Roller Casino"
SLUG = "high-roller-casino-2001"
DEFINITION_PATH = ROOT / f"machines/author-ready/stern/{SLUG}.json"
STALE_PARTIAL_PATH = ROOT / f"machines/partial/stern/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/stern/{SLUG}.md"
KNOWLEDGE_SEED_PATH = ROOT / f"tools/seeds/stern/{SLUG}.md"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/stern/{SLUG}.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / f"reports/spatial/stern/{SLUG}.md"
RUNTIME_EVIDENCE_PATH = f"evidence/runtime/whitestar/{SLUG}-service-tests-and-gameplay.json"
RUNTIME_210_PATH = f"evidence/runtime/whitestar/{SLUG}-hirol210-flippers.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_IPDB_SOURCE = "ipdb.4502.high-roller-casino"
IDENTITY_OPDB_SOURCE = "opdb.g4jz4.high-roller-casino"
MANUAL_SOURCE = register.MANUAL_SOURCE
CARDS_SOURCE = "cards.stern.high-roller-casino.2001"
TABLE_SOURCE = register.TABLE_SOURCE
SCRIPT_SOURCE = TABLE_SOURCE.replace("vpx-table.", "vpx-script.")
EXTRACTION_SOURCE = TABLE_SOURCE.replace("vpx-table.", "vpx-extraction.")
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.high-roller-casino.service-tests-and-gameplay"
RUNTIME_210_SOURCE = "runtime.high-roller-casino.2-10"
ROM_SOURCE = "rom.stern.high-roller-casino.3-00"
ROM_210_SOURCE = "rom.stern.high-roller-casino.2-10"

RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "7ae2db107a17db25802f66d2aee7848a2e086323a347f47a65367b6e5500d795"
ROM_210_ARCHIVE_SHA256 = "bc074a2184a1d6bd3998bbcbe6b267319bbea3e7c9b1b6e8e103781be36937ab"

PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2115.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2115"
TABLE_NAME = "High Roller Casino (Stern 2001) 1.1.vpx"
TABLE_SHA256 = "872f07548d778883ff4d5938267a4f9a52e1462834cebe70f944e71b50d42c8c"
SCRIPT_SHA256 = "33a2906eed28de23e95ca9cfe5c8cdebf12f517a62888013a875121cfc07aff7"
# files, bytes and manifest SHA-256 of the extracted table
EXTRACTION = (943, 129066108, "4a8423d3d55ff8ad2d51c4927b46cec8d83465c5851b361f5796fb069f5f740b")

MANUAL_SHA256 = "c1a000690acfb075ba19b6fe1a2989d3a82f943903325c5a5fb0da1130874449"
MANUAL_ORIGINAL_NAME = "Stern_2001_High_Roller_Casino_Manual.pdf"
CARDS_SHA256 = "ace9e27ae92ffe4cfbd330374434236944a2ffff4d35f2c30b4f6132ed5fbd0d"
CARDS_ORIGINAL_NAME = "Stern_2001_High_Roller_Casino_Instruction_Cards_Multi_Language_.pdf"
IPDB_FILES = "https://www.ipdb.org/files/4502/"
IPDB_CAPTURE_SHA256 = "2b8bcf6e63ec8baf93b99261b8545f7a3597b44014e6b8327c218b52cd6ef17b"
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
	"segames.c gives every driver the same hardware record, so routing, lamp columns, both displays and the solenoid expander are identical."
)
_NO_15 = " se.c watches the ROM's flipper-enable byte only for a driver whose name begins with hirolcas, so this one never publishes the game-on state at public 15."
DRIVER_NOTES = {
	"hirolcas": f"CPU 3.00 with the English display ROM 3.00. {_SHARED} It is the version the retained table loads and the only driver that publishes the game-on state at public 15.",
	"hirolcat": f"CPU 3.00 test build. {_SHARED}{_NO_15}",
	"hirol_g3": f"CPU 3.00, the same program as hirolcas, with the German display ROM. {_SHARED}{_NO_15}",
	"hirol_fr": f"CPU 3.00, the same program as hirolcas, with the French display ROM. {_SHARED}{_NO_15}",
	"hirol_it": f"CPU 3.00, the same program as hirolcas, with the Italian display ROM. {_SHARED}{_NO_15}",
	"hirol210": f"CPU 2.10 with the English display ROM. {_SHARED}{_NO_15} A harness run shows the same flipper addresses and the same tilt as with 3.00, and 15 at 0 throughout.",
	"hirol_gr": f"CPU 2.10, the same program as hirol210, with the German display ROM. {_SHARED}{_NO_15}",
}


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, grid text, location line, part cell, switch type, availability, roles, pulse)
MICRO, LEAF, OPTO, BUTTON = "microswitch", "leaf", "opto", "button"
_LANE, _GATE, _POP, _ROLLER, _BLADE = "500-6227-02", "180-5087-00", "180-5015-03", "180-5119-02", "180-5054-00"
_BELOW, _ASSEMBLY, _RAMP, _DOOR, _CABINET = "Under Playfield", "On Assembly", "On Ramp Assy.", "On Coin Door", "Cabinet Front"
_TROUGH_OPTO, _SLOT_OPTO, _WHEEL_OPTO = "TRANS: 515-5173-00, REC: 515-5174-00", "TRANS: 515-7121-01-65, REC: 515-7121-00-65", "520-5194-01"
SWITCHES: dict[int, tuple[str, str, str, str, str, str, tuple[str, ...], bool]] = {
	1: ("Left Post Save Button", "LEFT BUTTON (UK ONLY)", "on Cabinet side", "180-5160-00", BUTTON, "optional", ("cabinet.post-save.left",), False),
	2: ("4th Coin Slot", "4TH COIN SLOT", _DOOR, "180-5024-00", "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT", _DOOR, "(Future Use)", "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", _DOOR, "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT", _DOOR, "(Future Use)", "other", "optional", ("cabinet.coin.fifth",), True),
	8: ("Right Post Save Button", "RIGHT BUTTON (UK ONLY)", "on Cabinet side", "180-5160-00", BUTTON, "optional", ("cabinet.post-save.right",), False),
	9: ("Left Chip Target", "LEFT CHIP [S.U. TRGT]", _BELOW, "500-6139-01", LEAF, "used", (), True),
	10: ("Roll Dice Target", "ROLL DICE (S.U. TRGT)", _BELOW, "500-6228-04", LEAF, "used", (), True),
	11: ("4-Ball Trough 1 (Left)", "4-BALL TROUGH #1 (LEFT)", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	12: ("4-Ball Trough 2", "4-BALL TROUGH #2", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	13: ("4-Ball Trough 3", "4-BALL TROUGH #3", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	14: ("4-Ball Trough VUK Opto", "4-BALL TROUGH VUK OPTO", _ASSEMBLY, f"BOT {_TROUGH_OPTO}", OPTO, "used", ("ball.position",), False),
	15: ("4-Ball Stacking Opto", "4-BALL STACKING OPTO", _ASSEMBLY, f"TOP {_TROUGH_OPTO}", OPTO, "used", ("ball.position",), False),
	16: ("Shooter Lane", "SHOOTER LANE", _BELOW, "180-5100-01", MICRO, "used", ("ball.position",), False),
	17: ("2 of Hearts Drop Target", "2 / HEARTS DROP [TARGET]", _ASSEMBLY, "180-5158-00", MICRO, "used", (), False),
	18: ("2 of Diamonds Drop Target", "2/DIAMONDS DROP [TARGET]", _ASSEMBLY, "180-5158-00", MICRO, "used", (), False),
	19: ("4 of Diamonds Drop Target", "4/DIAMONDS DROP [TARGET]", _ASSEMBLY, "180-5158-00", MICRO, "used", (), False),
	20: ("Ace of Spades Drop Target", "A / SPADES DROP [TARGET]", _BELOW, "180-5158-00", MICRO, "used", (), False),
	21: ("Ace of Diamonds Stand-Up", "A / DIAMONDS STANDUP [TARGET]", _ASSEMBLY, "500-6189-01R", LEAF, "used", (), True),
	22: ("Joker Stand-Up", "JOKER STANDUP [TARGET]", _BELOW, "500-6189-01R", LEAF, "used", (), True),
	23: ("3 of Diamonds Stand-Up", "3 / DIAMONDS STANDUP [TARGET]", _ASSEMBLY, "500-6189-01R", LEAF, "used", (), True),
	24: ("Spinner", "SPINNER", _ASSEMBLY, "180-5010-04", MICRO, "used", (), True),
	25: ("Ball Lock Low", "3-BALL LOCK LOW [WIRE RAMP]", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	26: ("Ball Lock Middle", "3-BALL LOCK MIDDLE [WIRE RAMP]", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	27: ("Ball Lock High", "3-BALL LOCK HIGH [WIRE RAMP]", _ASSEMBLY, _ROLLER, MICRO, "used", ("ball.position",), False),
	28: ("Left 21 Hit Stand-Up", "LEFT 21 HIT STANDUP [TARGET]", _BELOW, "500-6138-02", LEAF, "used", (), True),
	29: ("Right 21 Hit Stand-Up", "RIGHT 21 HIT STANDUP [TARGET]", _BELOW, "500-6139-02", LEAF, "used", (), True),
	30: ("Upper Right Stand-Up", "UPPER RIGHT STANDUP [TARGET]", _BELOW, "500-6075-01R", LEAF, "used", (), True),
	31: ("Right Chip Target", "RIGHT CHIP [TARGET]", _BELOW, "500-6139-01", LEAF, "used", (), True),
	32: ("Pop Bumper Entry Opto", "POP ENTRY OPTO [BALL LOCK]", _BELOW, "TRANS: 520-5082-00, REC: 520-5083-01", OPTO, "used", ("ball.position",), False),
	33: ("Slot Machine Top Entry Opto", "TOP SLOT OPTO - TOP ENTRY", _ASSEMBLY, _SLOT_OPTO, OPTO, "used", ("ball.path",), False),
	34: ("Slot Machine Bash Opto", "MIDDLE SLOT OPTO - BASH", _ASSEMBLY, _SLOT_OPTO, OPTO, "used", (), True),
	35: ("Slot Machine Bottom Opto", "BOT. SLOT OPTO - R. ENTRY", _ASSEMBLY, _SLOT_OPTO, OPTO, "used", ("ball.position",), False),
	36: ("Middle Ramp Left Entry", "MIDDLE RAMP LEFT ENTRY", _RAMP, _GATE, MICRO, "used", ("ball.path",), True),
	37: ("Middle Ramp Right Entry", "MIDDLE RAMP RIGHT ENTRY", _RAMP, "180-5093-00", MICRO, "used", ("ball.path",), True),
	38: ("Mini Ramp Down Right", "1ST UP / DOWN RAMP [SLOT MACH.]", _ASSEMBLY, _ROLLER, MICRO, "used", (), False),
	39: ("Left Orbit Gate", "LEFT ORBIT GATE", "Above Playfield", _GATE, MICRO, "used", ("ball.path",), True),
	40: ("Left Ramp Exit", "LEFT RAMP EXIT", _RAMP, _GATE, MICRO, "used", ("ball.path",), True),
	**{40 + n: (f"Roulette Wheel Opto {n}", f"ROULETTE WHEEL OPTO {n}", _ASSEMBLY, _WHEEL_OPTO, OPTO, "used", (), False) for n in range(1, 5)},
	45: ("Left Orbit", "LEFT ORBIT", _BELOW, _LANE, MICRO, "used", ("ball.path",), True),
	46: ("Right Orbit", "RIGHT ORBIT", _BELOW, _LANE, MICRO, "used", ("ball.path",), True),
	47: ("Top Left Slingshot", "TOP LEFT SLINGSHOT", _ASSEMBLY, _BLADE, LEAF, "used", (), True),
	48: ("Top Right Slingshot", "TOP RIGHT SLINGSHOT", _ASSEMBLY, _BLADE, LEAF, "used", (), True),
	49: ("Left Bumper", "LEFT BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	50: ("Right Bumper", "RIGHT BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	51: ("Bottom Bumper", "BOTTOM BUMPER", _ASSEMBLY, _POP, LEAF, "used", (), True),
	52: ("Mini Ramp Down Left", "2ND UP / DOWN RAMP [SLOT MACH.]", _ASSEMBLY, "180-5175-00", MICRO, "used", (), False),
	53: ("Roulette Spin", "ROULETTE SPIN", _CABINET, "180-5119-02", MICRO, "used", ("ball.path",), True),
	54: ("Start Button", "START BUTTON", _CABINET, "180-5174-00 Switch Only", BUTTON, "used", ("cabinet.start",), False),
	55: ("Slam Tilt", "SLAM TILT", _DOOR, "180-5022-00", "tilt", "used", ("cabinet.slam-tilt",), True),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "Inside Cabinet", "HANGER: 535-5319-00, CONTACT: 535-7563-01", "tilt", "used", ("cabinet.tilt",), True),
	57: ("Left Outlane", "LEFT OUTLANE", _BELOW, _LANE, MICRO, "used", ("ball.path",), True),
	58: ("Left Return Lane", "LEFT RETURN LANE", _BELOW, _LANE, MICRO, "used", ("ball.path",), True),
	59: ("Left Slingshot", "LEFT SLINGSHOT [BOTTOM]", _ASSEMBLY, _BLADE, LEAF, "used", (), True),
	60: ("Right Outlane", "RIGHT OUTLANE", _BELOW, _LANE, MICRO, "used", ("ball.path",), True),
	61: ("Right Return Lane", "RIGHT RETURN LANE", _BELOW, _LANE, MICRO, "used", ("ball.path",), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT [BOTTOM]", _ASSEMBLY, _BLADE, LEAF, "used", (), True),
}
UNUSED_SWITCHES = (63, 64)
DOTS_SWITCHES = (17, 18, 19, 20)
DOUBLE_SWITCHES = (47, 48, 59, 62)
# The names that the ROM's Switch Test shows in other words than the grid.
SWITCH_TEST_NAMES = {
	1: "LT BUTTON (UK ONLY)", 8: "RT BUTTON (UK ONLY)", 32: "BUMPERS ENTRY OPTO", 38: "1ST UP/DOWN RAMP", 49: "LEFT TURBO BUMPER", 50: "RIGHT TURBO BUMPER", 51: "BOTTOM TURBO BUMPER", 52: "2ND UP/DOWN RAMP",
}
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]
_WHEEL_NOTE = (
	"One of four slotted optos round the spindle under the wheel. A half-round flag on the shaft runs through them; a broken beam closes the input, so public 1 is the flag between this opto's two halves. "
	"The board carries them {place}. Together they give eight positions round the wheel: 41; 41 and 44; 44; 43 and 44; 43; 42 and 43; 42; 41 and 42. The table's wheel runs through them in the opposite order."
)
SWITCH_NOTES = {
	1: "Fitted on UK games only. By the cabinet wiring page it raises the post in the left outlane; with the right button, the post between the flippers.",
	3: "Wired for a future coin slot; no switch is fitted.", 7: "Wired for a future coin slot; no switch is fitted.",
	8: "Fitted on UK games only. By the cabinet wiring page it raises the post in the right outlane; with the left button, the post between the flippers.",
	14: "The lower of two beams on the trough's dual opto boards. Public 1 is a ball in the beam, resting on the up-kicker.",
	15: "The upper of two beams on the trough's dual opto boards. Public 1 is a second ball stacked above the up-kicker position. Held at 1 with a full trough, the ROM kept firing the trough up-kicker (1); at 0 it stayed quiet.",
	16: "The ball waits here for the plunger or the auto launch.",
	20: "The grid's location line says under the playfield; like its three neighbours it is part of the bank's assembly.",
	21: "Stands behind the drop targets; a ball reaches it once the targets in front are down.", 22: "Stands behind the drop targets; a ball reaches it once the targets in front are down.", 23: "Stands behind the drop targets; a ball reaches it once the targets in front are down.",
	24: "In the right orbit.",
	25: "The lowest of three ball places on the wire ramp, in front of the lock post.", 26: "The middle one of three ball places on the wire ramp.", 27: "The highest of three ball places on the wire ramp.",
	32: "A long-range beam across the post under the roulette wheel. A ball that leaves the wheel, or falls short of it, comes to rest here. Public 1 is a ball in the beam.",
	33: "The top one of three beams in the slot machine. Public 1 is a broken beam. A ball that climbs the raised mini ramp breaks it as it enters.",
	34: "The middle one of three beams in the slot machine. Public 1 is a broken beam. A ball that hits the spring plate at the front moves the plate into it.",
	35: "The bottom one of three beams in the slot machine. Public 1 is a broken beam. A ball that entered at the top falls here and rests behind the raised ramp; with the ramp down it rolls through.",
	36: "A wire gate at the left branch of the middle ramp, behind the centre diverter.", 37: "At the right branch of the middle ramp, which leads to the roulette wheel.",
	38: "A roller switch on the mini ramp's motor bracket, at the right. Closed while the ramp is down. The ROM's Stepper Motor test calls it RIGHT.",
	39: "A wire gate over the left orbit, near the rear.", 40: "A wire gate where the left ramp leaves the rear of the board.",
	41: _WHEEL_NOTE.format(place="at the right (41), top (42), left (43) and bottom (44)"), **{n: "See Roulette Wheel Opto 1 for the eight positions. Public 1 is the flag between this opto's two halves." for n in (42, 43, 44)},
	52: (
		"A roller switch on the mini ramp's motor bracket, at the left. Closed while the ramp is down. The ROM's Stepper Motor test calls it LEFT. The switch list prints this part against 52 and 180-5119-02 against 53; the assembly pages have it the other way round: "
		"two 180-5119-02 on the ramp's motor bracket (PDF 100) and 180-5175-00 on the bracket in the roulette ramp's ball path (PDF 69)."
	),
	53: (
		"Under the plastic ramp that leads into the roulette wheel. The grid's location line says cabinet front, which belongs to the Start button beside it: the location drawing shows 53 above the playfield, and PDF 69 puts it in the roulette ramp's ball path. "
		"The switch list swaps its part number with the one of 52."
	),
	54: "With credits, it starts a game or adds a player.",
}
_HOLDS = lambda first, last: f"its trigger holds it (lines {first}-{last})"
SWITCH_SCRIPT = {
	**{n: "cvpmBallStack bsTrough (InitSw 0, 14, 13, 12, 11, line 167)" for n in (11, 12, 13, 14)},
	15: "pulsed with every shot of the trough up-kicker (line 527)", 16: _HOLDS(684, 691),
	9: "its target pulses it (line 680)", 10: "its target pulses it (line 682)",
	**{n: f"cvpmDropTarget dtDrop (lines 162-163, {n + 676})" for n in range(17, 21)}, **{n: f"its target pulses it (line {n + 677}); SolDropReset clears it too" for n in range(21, 24)},
	24: "the spinner pulses it (line 702)", **{n: "cvpmVLock bsVLock (lines 174-175)" for n in (25, 26, 27)}, 28: "its target pulses it (line 704)", 29: "its target pulses it (line 706)", 30: "its target pulses it (line 708)", 31: "its target pulses it (line 710)",
	32: _HOLDS(712, 713), 33: "the wall SlotBack pulses it (line 715)", 34: "the wall SlotBlock pulses it (line 716)", 35: _HOLDS(719, 724), 36: "a trigger pulses it (line 726)", 37: _HOLDS(727, 728), 39: _HOLDS(729, 730), 40: "a trigger pulses it (line 731)",
	**{n: "RouletteFloor_Timer, by the wheel's angle (lines 371-395)" for n in range(41, 45)}, 45: _HOLDS(747, 748), 46: "a trigger pulses it (line 750)",
	47: "its slingshot pulses it (line 483)", 48: "its slingshot pulses it (line 502)", 49: "its bumper pulses it (line 732)", 50: "its bumper pulses it (line 733)", 51: "its bumper pulses it (line 734)",
	38: "the ramp's mechanism holds it at the down end (line 202)", 52: "the ramp's mechanism holds it at the down end (line 201)", 53: "a trigger pulses it (line 735)",
	56: "vpmNudge.TiltSwitch (line 179)", 57: _HOLDS(742, 743), 58: _HOLDS(744, 745), 59: "its slingshot pulses it (line 448)", 60: _HOLDS(738, 739), 61: _HOLDS(740, 741), 62: "its slingshot pulses it (line 465)",
}
# What the ROM did when a run closed the switch.
_USA = "with the country set to USA, it did nothing during a game"
GAMEPLAY_RESPONSE = {
	1: _USA, 8: _USA, 5: "each coin gave four pulses on the optional coin meter output (24)",
	10: "it fired the diverter flasher (30)", 21: "with all four drop targets down it fired their reset (3)", 24: "a ball coming in over the spinner made it energize the orbit magnet (13) for 1.5 s",
	25: "a ball resting here while a lock was lit brought BALL 1 LOCKED, and the trough served the next one", 26: "a ball resting here behind one on 25 brought BALL 2 LOCKED",
	32: "the ROM energized the entry post (22) within 0.4 s, or 2.4 s when roulette had been lit, for about 0.6 s and switched the wheel motor (7) off",
	35: "held after 33, it started the slot machine: the G.I. went off and 32 flashed about 1.2 s later, 5 pulled the handle and the reels ran on the small display",
	40: "it energized the left ramp diverter (25) for about 1 s", 47: "it fired the top left slingshot (19)", 48: "it fired the top right slingshot (20)", 49: "it fired the left bumper (9)", 50: "it fired the right bumper (10)", 51: "it fired the bottom bumper (11)",
	53: "it pulsed the roulette flasher (8)", 54: "it served a ball (1) and started the wheel motor (7)", 56: "the second closure tilted the game; the flipper buttons and the G.I. were dead from then on",
	59: "it fired the left slingshot (17)", 62: "it fired the right slingshot (18)",
}

# address -> (label, printed name, wire, connector, location, roles, switch type, normally closed, printed input)
DEDICATED = {
	-3: ("Coin Door Memory Protect", "Memory Protect Switch", "BLK-RED", "CN6-P12", "coin door", ("cabinet.memory-protect",), "microswitch", False, None),
	-2: ("Volume / Service Left (Red)", "#6 VOLUME (RED BUTTON) (In Test: LEFT)", "GRY-BLU", "CN6-P8", "coin door", ("service.left",), "button", False, "DS-6"),
	-1: ("Service Credit / Service Right (Green)", "#7 SERV. CRED. (GREEN BUTTON) (In Test: RIGHT)", "GRY-VIO", "CN6-P9", "coin door", ("service.right",), "button", False, "DS-7"),
	0: ("Begin Test / Service Enter (Black)", "#8 BEGIN TEST (BLACK BUTTON) (In Test: ENTER)", "GRY-BLK", "CN6-P10", "coin door", ("service.enter",), "button", False, "DS-8"),
	81: ("Right Flipper End-of-Stroke", "#4 RIGHT FLIPPER E.O.S. (End-of-Stroke)", "GRY-YEL", "CN6-P6", "playfield", ("flipper.lower.right.eos",), "leaf", True, "DS-4"),
	82: ("Right Flipper Button", "#3 RIGHT FLIPPER BUTTON", "GRY-ORG", "CN6-P4", "cabinet", ("flipper.lower.right.button",), "button", False, "DS-3"),
	83: ("Left Flipper End-of-Stroke", "#2 LEFT FLIPPER E.O.S (End-of-Stroke)", "GRY-RED", "CN6-P3", "playfield", ("flipper.lower.left.eos",), "leaf", True, "DS-2"),
	84: ("Left Flipper Button", "#1 LEFT FLIPPER BUTTON", "GRY-BRN", "CN6-P2", "cabinet", ("flipper.lower.left.button",), "button", False, "DS-1"),
}

# --- Solenoid data -----------------------------------------------------------------------------------
# Q number -> (label, printed name, kind, coil or bulb cell, power wire, power connection, voltage, control wire, control connection)
_POP_COIL, _SLING_COIL, _POST_COIL, _GATE_COIL, _DOME = "26-1200 / 090-5044-00T", "23-800 / 090-5001-00T", "27-1500 / 090-5004-00T", "23-1100 / 090-5030-00T", "#906 Bulb / 165-5004-00"
_HV, _LV, _FLASH, _STEP = ("YEL-VIO", "J10-P4/5", 50), ("BRN", "J7-P1", 20), ("ORG", "J6-P10", 20), ("GRY-RED / WHT", "J16-P3", 12)
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", _POP_COIL, *_HV, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "22-600 / 090-5023-00B", *_HV, "BRN-RED", "J8-P3"),
	3: ("Drop Target Reset", "DROP TARGET RESET", "coil", _GATE_COIL, *_HV, "BRN-ORG", "J8-P4"),
	5: ("Slot Handle", "SLOT HANDLE", "coil", "32-1800 / 090-5031-00T", *_HV, "BRN-GRN", "J8-P6"),
	7: ("Roulette Wheel Motor", "ROULETTE WHEEL MOTOR", "motor", "Motor / 041-5078-00", *_LV, "BRN-VIO", "J8-P8"),
	8: ("Roulette Flasher", "FLASH: ROULETTE", "flasher", _DOME, *_HV, "BRN-GRY", "J8-P9"),
	9: ("Left Bumper", "LEFT BUMPER", "coil", _POP_COIL, *_HV, "BLU-BRN", "J9-P1"),
	10: ("Right Bumper", "RIGHT BUMPER", "coil", _POP_COIL, *_HV, "BLU-RED", "J9-P2"),
	11: ("Bottom Bumper", "BOTTOM BUMPER", "coil", _POP_COIL, *_HV, "BLU-ORG", "J9-P4"),
	13: ("Orbit Magnet", "ORBIT MAGNET", "magnet", "24-780 / 090-5061-00", "VIO-YEL / BLK", "J10-P3", 50, "BLU-GRN", "J9-P6"),
	14: ("Center Ramp Diverter", "CENTER RAMP DIVERTER", "coil", _GATE_COIL, "RED-YEL / GRY-YEL", "J10-P1/2", 50, "BLU-BLK", "J9-P7"),
	15: ("Left Flipper", "LEFT FLIPPER (50v RED/YEL)", "coil", "22-900 / 090-5020-20T", "RED-YEL / GRY-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8"),
	16: ("Right Flipper", "RIGHT FLIPPER (50v RED/YEL)", "coil", "22-1080 / 090-5032-00T", "RED-YEL / BLU-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9"),
	17: ("Left Slingshot", "LEFT SLINGSHOT [BOTTOM]", "coil", _SLING_COIL, *_LV, "VIO-BRN", "J7-P2"),
	18: ("Right Slingshot", "RIGHT SLINGSHOT [BOTTOM]", "coil", _SLING_COIL, *_LV, "VIO-RED", "J7-P3"),
	19: ("Top Left Slingshot", "TOP LEFT SLINGSHOT", "coil", _SLING_COIL, *_LV, "VIO-ORG", "J7-P4"),
	20: ("Top Right Slingshot", "TOP RIGHT SLINGSHOT", "coil", _SLING_COIL, *_LV, "VIO-YEL", "J7-P6"),
	21: ("Lock Ball Flasher", "FLASH: LOCK BALL", "flasher", _DOME, *_FLASH, "VIO-GRN", "J7-P7"),
	22: ("Pop Bumper Entry Post", "POPS ENTRY POST", "coil", _POST_COIL, *_LV, "VIO-BLU", "J7-P8"),
	23: ("Ball Lock Post", "BALL LOCK POST", "coil", _POST_COIL, *_LV, "VIO-BLK", "J7-P9"),
	24: ("Optional Coin Meter", "OPTIONAL COIN METER", "coil", "Meter 5v / 091-5000-00", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	25: ("Left Ramp Diverter", "LEFT RAMP DIVERTER", "coil", _POST_COIL, *_LV, "BLK-BRN", "J6-P1"),
	**{26 + n: (f"Mini Ramp Stepper Motor ({color.capitalize()})", f"STEPPER MOTOR ({color})", "motor", "Step. Mtr. / 041-5062-01", *_STEP, wire, f"J6-P{2 + n}") for n, (color, wire) in enumerate((("RED", "BLK-RED / RED"), ("GREEN", "BLK-ORG / GRN"), ("BLACK", "BLK-YEL / BLK"), ("BLUE", "BLK-GRN / BLU")))},
	30: ("Diverter Flasher", "FLASH: DIVERTER", "flasher", _DOME, *_FLASH, "BLK-BLU", "J6-P6"),
	31: ("Pop Bumper Flashers", "FLASH: POPS*2", "flasher", "#89 Bulb / 165-5000-89", *_FLASH, "BLK-VIO", "J6-P7"),
	32: ("Slot Machine Flasher", "FLASH: SLOT MACHINE", "flasher", _DOME, *_FLASH, "BLK-GRY", "J6-P8"),
}
# Q number -> (control wire, control connection) that the chart prints for a transistor without a load
UNUSED_Q = {4: ("BRN-YEL", "J8-P5"), 6: ("BRN-BLU", "J8-P7"), 12: ("BLU-YEL", "J9-P5")}
OPTIONAL_Q = {24: "cabinet.coin-meter"}
DOUBLE_FLASHERS = (31,)
DOTS_Q = (13, 26, 27, 28, 29)
STEPPER_Q = (26, 27, 28, 29)
PUBLIC_BINDING = {15: 48, 16: 46}
# The names that the ROM's Single Coil Test shows in other words than the chart.
COIL_TEST_NAMES = {9: "LEFT TURBO BUMPER", 10: "RIGHT TURBO BUMPER", 11: "BOTTOM TURBO BUMPER", 22: "BUMPERS ENTRY POST", 31: "FLASH: BUMPERS X2", **{26 + n: f"STEPPER MOTOR: {color}" for n, color in enumerate(("RED", "GREEN", "BLACK", "BLUE"))}}
# address -> (label, printed name, coil cell, control wire, expander output, expander input, assembly)
AUX_OUTPUTS = {
	33: ("Left Outlane Ball Deflector (UK)", "AUX 1: LEFT UP/DOWN POST", _POP_COIL, "WHT", "CN2-P5", "J3-P9", "500-5788-02"),
	34: ("Center Up/Down Post (UK)", "AUX 2: CENTER UP/DOWN POST", _GATE_COIL, "RED", "CN2-P4", "J3-P10", "500-6293-00"),
	35: ("Right Outlane Ball Deflector (UK)", "AUX 3: RIGHT UP/DOWN POST", _POP_COIL, "ORG", "CN2-P3", "J3-P11", "500-5788-02"),
}
AUX_NOTES = {
	33: "Energized, a post in the left outlane deflects the ball. The cabinet wiring page names the left UK button (1) for it.", 34: "Energized, a post rises between the flippers. The cabinet wiring page names both UK buttons (1 and 8) together for it.",
	35: "Energized, a post in the right outlane deflects the ball. The cabinet wiring page names the right UK button (8) for it.",
}
SOLENOID_SCRIPT = {
	1: "bsTrough.SolOut (line 527)", 2: "SolRequestAutoPlunger (line 528)", 3: "SolDropReset (line 529)", 5: "lamp 105 turns the handle (line 530)", 7: "SolRouletteMotor (line 531)", 8: "lamp 108 (line 532)",
	9: "no callback; the bumper object kicks by itself", 10: "no callback; the bumper object kicks by itself", 11: "no callback; the bumper object kicks by itself", 13: "cvpmMagnet mMagnet (lines 184-188)", 14: "lamp 114 turns the diverter (line 533)",
	15: "SolLFlipper, a callback on sLLFlipper, public 48 (line 550)", 16: "SolRFlipper, a callback on sLRFlipper, public 46 (line 549)", **{n: "no callback; the slingshot wall kicks by itself" for n in (17, 18, 19, 20)},
	21: "lamp 121 (line 539)", 22: "SolPopEntry (line 540)", 23: "SolLockRelease (line 541)", 24: "SolKnocker (line 542), a defect: the game has no knocker coil, and this output is the coin meter", 25: "SolLockDiverter (line 543)",
	**{n: "the ramp's mechanism mSlotRamp steps on the four outputs from 26 on (Sol1, lines 194-204)" for n in (26, 27, 28, 29)}, 30: "lamp 130 (line 545)", 31: "lamp 131 (line 546)", 32: "lamp 132 (line 547)",
}
SOLENOID_NOTES = {
	1: "Lifts the ball at opto 14 into the shooter lane.", 2: "An arm that strikes the ball resting in the shooter lane. The chart lists the coil as 090-5023-00B, the assembly page as 090-5023-00T.",
	3: "Raises all four drop targets at once. The bank has no trip coils, so the ROM can't drop a target.",
	5: "Pulls the handle at the slot machine's right side down; a spring returns it.",
	7: "A 20v DC gear motor of 17 RPM that turns the roulette wheel, one way only.",
	8: "One bulb under a red dome in front of the roulette wheel. Chart and Single Coil Test give it the 50v line YEL-VIO; the wiring page (PDF 105) draws it to the 20v line ORG of the other flashers.",
	13: "An electromagnet below the board in the rear orbit, under the roulette wheel. It stops a ball that runs round the orbit, which can then drop to the bumpers.",
	14: "Turns the diverter in the middle ramp. At rest the left branch is open, which joins the left ramp; energized the right one, which leads to the roulette wheel.",
	21: "One bulb under a red dome on the wire ramp, beside the ball lock.",
	22: "A post under the roulette wheel that holds the ball at opto 32. Energized it drops and lets the ball go to the bumpers.",
	23: "A post in front of the lowest ball on the wire ramp. Energized it lets the balls go.",
	24: "Fitted only with the optional coin meter; the ROM gives it four pulses for each coin in the runs. The wiring page (PDF 105) draws the red wire to J16-P8.",
	25: "Moves the diverter at the end of the left ramp. Energized, it sends the ball onto the wire ramp and so to the ball lock; at rest the ball runs on to the left return lane.",
	**{n: "One of four phases of the stepper motor that raises and lowers the mini ramp in front of the slot machine; see the mechanism. The chart prints 20v for this supply, the wiring page (PDF 105) +12v DC at the same pin, and the assembly page gives the motor as a 12v one." for n in (26, 27, 28, 29)},
	30: "One bulb under a red dome at the left ramp's diverter.", 31: "Two bulbs below the board, in the bumper area.", 32: "One bulb under a red dome on top of the slot machine.",
}


def switch_id(address: int) -> str:
	return f"switch.{address}-{slug(SWITCHES[address][0])}" if address in SWITCHES else f"switch.{address}-not-used"


def dedicated_id(address: int) -> str:
	return f"switch.{f'n{-address}' if address < 0 else address}-{slug(DEDICATED[address][0])}"


def q_id(number: int) -> str:
	return f"device.q{number}-{slug(Q_OUTPUTS[number][0])}" if number in Q_OUTPUTS else f"device.q{number}-not-used"


def aux_id(address: int) -> str:
	return f"device.aux{address - 32}-{slug(AUX_OUTPUTS[address][0])}"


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
		return _device(
			switch_id(address), f"Not Used Matrix Position {address}", "switch", SWITCH_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
			"The switch matrix grid prints this cell NOT USED, the ROM's Switch Test shows it so and the location drawing has no such number.", normally_closed=False, pulse=False, spatial=not_applicable("unused", MANUAL_SOURCE), **common,
		)
	label, printed, mounting, part, switch_type, availability, roles, pulse = SWITCHES[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type}
	fitted = {52: "180-5119-02", 53: "180-5175-00"}.get(address, part)
	if re.fullmatch(r"\d{3}-\d{4}-\d{2}R?", fitted):
		physical["assembly_part_number" if fitted.startswith(("500-", "515-")) else "part_number"] = fitted
	shown = f"the name {SWITCH_TEST_NAMES[address]}" if address in SWITCH_TEST_NAMES else "this name"
	notes = f'Matrix column {column + 1}, row {row + 1}. Printed "{printed}", "{mounting}", part {part}. The ROM\'s Switch Test shows {shown} and these wires{", but GRN-GRN for the drive wire" if column == 4 else ""}.'
	if address in DOTS_SWITCHES:
		notes += " Its diode is on a terminal strip."
	if address in DOUBLE_SWITCHES:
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
	if address in (11, 12, 13, 14, 38, 52):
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
		"dedswitch_r routes the flipper column's upper-flipper bit to DS-5, GRY-GRN at CN6-P7. The matrix page prints this input NOT USED while the ROM's Dedicated Switch Test names it #5 UPPER FLIPPER BUTTON. No upper flipper is fitted, and in a game it did nothing.",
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
	if number in UNUSED_Q:
		wire, connection = UNUSED_Q[number]
		return _device(
			q_id(number), f"Not Used Driver Q{number}", "coil", SOLENOID_GROUP, address, "unused", refs,
			f"The coil chart prints this transistor NOT USED and the Single Coil Test fires nothing for it. Its control wire would be {wire} at {connection}.", aliases=aliases, spatial=not_applicable("unused", MANUAL_SOURCE),
		)
	label, printed, kind, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	physical: dict[str, Any] = {"part_number": part.split(" / ")[-1]}
	if kind == "flasher":
		physical["quantity"] = 2 if number in DOUBLE_FLASHERS else 1
	shown = f"the name {COIL_TEST_NAMES[number]}" if number in COIL_TEST_NAMES else "this name"
	notes = f'Coil chart row #{number} "{printed}", {part}. '
	if number in STEPPER_Q:
		notes += f"Step {number} of the ROM's Single Coil Test shows {shown} but fires nothing; the Stepper Motor test and every move of the ramp drive public {address}."
	else:
		notes += f"Step {number} of the ROM's Single Coil Test fires public {address} under {shown}."
	if number in DOTS_Q:
		notes += " Its diode is on a terminal strip."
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


def _aux_output(address: int) -> dict[str, Any]:
	label, printed, part, control_wire, expander_output, expander_input, assembly = AUX_OUTPUTS[address]
	return _device(
		aux_id(address), label, "coil", SOLENOID_GROUP, address, "optional", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
		f'Coil chart row "{printed}", {part}, for UK games only, with the solenoid expander board 520-5192-00. {AUX_NOTES[address]} Step {address} of the ROM\'s Single Coil Test fires public {address} under this name. '
		f"The expander's schematic (PDF 150) leads I/O board output {expander_input} to this coil, which is the output that se.c publishes here; the coil chart and the wiring page (PDF 105) number the outer two of the three pins the other way round. "
		f"{'The ball search of the runs pulses this output too, whatever the country. ' if address == 33 else ''}The table has no posts.",
		aliases=(("pinmame.solenoid", str(address)), ("manual.address", f"AUX {address - 32}")), physical={"part_number": part.split(" / ")[-1], "assembly_part_number": assembly},
		wiring={
			"board": "Solenoid Expander board 520-5192-00", "driver_transistor": f"Q{address - 32}", "control_wire": control_wire, "control_connection": expander_output,
			"power_wire": "BRN", "power_connection": "J7-P1", "nominal_voltage_v": 20, "voltage_type": "dc",
		},
	)


def _virtual(address: int, name: str, label: str, availability: str, notes: str, *refs: str) -> dict[str, Any]:
	return _device(
		f"virtual.{address}-{name}", label, "virtual", SOLENOID_GROUP, address, availability, (CORE_SOURCE, CONTROLLER_SOURCE, *refs), notes,
		aliases=(("pinmame.solenoid", str(address)),), spatial=not_applicable("virtual", CORE_SOURCE),
	)


def solenoid_outputs() -> list[dict[str, Any]]:
	items = [_q_output(number) for number in range(1, 33)] + [_aux_output(address) for address in AUX_OUTPUTS]
	items.append(_virtual(15, "game-on", "Game-On State (Fast Flip)", "used", (
		"PinMAME's own state, not transistor Q15: se.c sets it while the ROM's flipper-enable byte is non-zero. In the runs of hirolcas it rose when a game started and fell on the tilt. "
		"Only the driver hirolcas publishes it, because se.c looks for that name; the run of hirol210 never raised it."
	), VPM_LIBRARY_SOURCE, RUNTIME_SOURCE, RUNTIME_210_SOURCE))
	items.append(_virtual(16, "remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "unused", "se.c moves transistor Q16 to 45/46 and nothing else drives 16."))
	for address, side, number in ((45, "Right", 16), (47, "Left", 15)):
		items.append(_virtual(address, f"{side.lower()}-flipper-drive-state", f"{side} Flipper Drive State", "used", (
			f"The accumulated drive of transistor Q{number}. It rises and falls with public {address + 1}, where the one {side.lower()} flipper coil is bound."
		), RUNTIME_SOURCE))
	for address in (*range(36, 45), 49, 50):
		items.append(_virtual(address, "reserved", f"Reserved Address {address}", "unused", (
			"The expander board has three outputs, 33-35; nothing drives 36." if address == 36 else "PinMAME's simulated ball shooter; this machine's auto launch is public 2." if address == 49 else "Nothing in se.c drives this address for these drivers."
		)))
	return sorted(items, key=lambda item: item["binding"]["device"])


# --- Lamp data ---------------------------------------------------------------------------------------
# address -> (label, printed name)
_BACK = {47: "BACK PANEL LEFT #1", 48: "BACK PANEL #2", 55: "BACK PANEL #3", 56: "BACK PANEL #4", 59: "BACK PANEL #5", 60: "BACK PANEL #6", 77: "BACK PANEL #7", 78: "BACK PANEL LIGHT #8", 79: "BACK PANEL #9", 80: "BACK PANEL RIGHT #10"}
LAMPS: dict[int, tuple[str, str]] = {
	1: ("Won Slot Machine", "WON SLOT MACHINE"), 2: ("Won Poker", "WON POKER"), 3: ("Won Hi-Lo", "WON HI-LO"), 4: ("Won Roulette", "WON ROULETTE"), 5: ("Won Craps", "WON CRAPS"), 6: ("Won Blackjack 21", "WON BLACKJACK 21"),
	7: ("Casino Frenzy", "CASINO FRENZY"), 8: ("Cheat Game", "CHEAT GAME"), 9: ("HILO H (Left Outlane)", "( H ) ILO [LT. OUTLANE]"), 10: ("HILO I (Left Return Lane)", "H ( I ) LO [LT. RETURN]"), 11: ("HILO L (Right Return Lane)", "HI ( L ) O [RT. RETURN]"),
	12: ("HILO O (Right Outlane)", "HIL ( O ) [RT. RETURN]"), 13: ("Left Bumper", "LEFT BUMPER"), 14: ("Right Bumper", "RIGHT BUMPER"), 15: ("Bottom Bumper", "BOTTOM BUMPER"), 16: ("Break the Bank", "BREAK THE BANK"),
	**{16 + n: (f"Chip {value}", f"CHIP {value}") for n, value in enumerate((1, 2, 3, 4, 5, 10, 25, 50), start=1)},
	25: ("2 of Hearts", "2 / HEARTS"), 26: ("2 of Diamonds", "2 / DIAMONDS"), 27: ("4 of Diamonds", "4 / DIAMONDS"), 28: ("Ace of Spades", "A / SPADES"), 29: ("Ace of Diamonds", "A / DIAMONDS"), 30: ("Joker", "JOKER"), 31: ("3 of Diamonds", "3 / DIAMONDS"),
	32: ("Roll Again", "ROLL AGAIN"), 33: ("Left Orbit Arrow", "LEFT ORBIT ARROW"), 34: ("Play 21", "PLAY 21"), 35: ("Double Down", "DOUBLE DOWN"), 36: ("Slot Machine Arrow", "SLOT MACHINE ARROW"), 37: ("Spin Slot", "SPIN SLOT"), 38: ("Lock Ball", "LOCK BALL"),
	39: ("Multiball", "MULTIBALL"), 40: ("Super Jackpot", "SUPER JACKPOT"), 41: ("Ramp Arrow", "RAMP ARROW"), 42: ("Play Roulette", "PLAY ROULETTE"), 43: ("Play Roll-N-Win", "PLAY ROLL-N-WIN"), 44: ("Right Orbit Arrow", "RIGHT ORBIT ARROW"),
	45: ("Play Hi-Lo", "PLAY HI-LO"), 46: ("Play Poker", "PLAY POKER"), 49: ("Left Chip", "LEFT CHIP"), 50: ("Roll Dice", "ROLL DICE"), 51: ("Left 21 Hit", "LEFT 21 HIT"), 52: ("Right 21 Hit", "RIGHT 21 HIT"), 53: ("Light Roll-N-Win", "LIGHT ROLL_N_WIN"),
	54: ("Right Chip", "RIGHT CHIP"), 57: ("Special", "SPECIAL"), 58: ("Extra Ball", "EXTRA BALL"),
	61: ("Backglass Super Pops", "BG SUPER POPS"), 62: ("Backglass Super Loops", "BG SUPER LOOPS"), 63: ("Backglass Super Surprise", "BG SUPER SURPRISE"), 64: ("Backglass Super Spinner", "BG SUPER SPINNER"),
	**{65 + n: (f"Backglass Wheel {name}", f"BG {printed} ({hour}:00)") for n, (name, printed, hour) in enumerate((
		("Start", "START", 6), ("3 Slot Spins", "3 SLOT SPINS", 7), ("Question Mark", "?", 8), ("10 Chips", "10 CHIPS", 9), ("Roll Again", "ROLL AGAIN", 10), ("Lite Extra Ball", "LITE EXTRA BALL", 11),
		("Multiball", "MULTIBALL", 12), ("Collect Bonus", "COLLECT BONUS", 1), ("Casino Game", "CASINO GAME", 2), ("25 Million", "25 MILLION", 3), ("Bonus X", "BONUS X", 4), ("Light Special", "LIGHT SPECIAL", 5),
	))},
	**{address: (f"Back Panel {n}", printed) for n, (address, printed) in enumerate(_BACK.items(), start=1)},
}
# The names that the ROM's Single Lamp Test shows in other words than the matrix.
LAMP_TEST_NAMES = {13: "LEFT TURBO BUMPER", 14: "RIGHT TURBO BUMPER", 15: "BOTTOM TURBO BUMPER", 53: "LIGHT ROLL N WIN", 70: "BG LIGHT EXTRA BALL (11:00)", 78: "BACK PANEL #8"}
BACKGLASS_LAMPS = range(61, 77)
DOTS_LAMPS = (13, 14, 15)
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U17"), ("YEL-RED", "J13-P8", "U16"), ("YEL-ORG", "J13-P7", "U15"), ("YEL-BLK", "J13-P6", "U14"), ("YEL-GRN", "J13-P5", "U13"), ("YEL-BLU", "J13-P4", "U12"), ("YEL-VIO", "J13-P3", "U11"), ("YEL-GRY", "J13-P1", "U10")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), ("RED", "J12-P11")]
LAMP_NOTES = {
	12: "The matrix prints RT. RETURN for both 11 and 12; the location drawing puts 12 in the right outlane.",
	**{n: "In the bumper, under its clear cap." for n in DOTS_LAMPS},
	**{n: "In the backbox, behind the backglass; not on the playfield." for n in range(61, 65)},
	**{n: "In the backbox, one of twelve lamps round the wheel of the backglass, at the hour that the name gives; not on the playfield." for n in range(65, 77)},
}


def lamp_id(address: int) -> str:
	return f"lamp.{address}-{slug(LAMPS[address][0])}"


def lamp_outputs() -> list[dict[str, Any]]:
	items = []
	for address in range(1, 81):
		row, column = divmod(address - 1, 8)
		drive_wire, drive_connection, driver = LAMP_DRIVE[column]
		return_wire, return_connection = LAMP_RETURN[row]
		label, printed = LAMPS[address]
		miniature = address in _BACK
		physical: dict[str, Any] = {"part_number": "165-5000-44" if miniature else "165-5002-00"}
		shown = f"the name {LAMP_TEST_NAMES[address]}" if address in LAMP_TEST_NAMES else "this name"
		notes = f'Matrix row {row + 1}, column {column + 1}. Printed "{printed}", #{"44" if miniature else "555"} Bulb. The ROM\'s Single Lamp Test shows {shown} and lights it.'
		if address in DOTS_LAMPS:
			notes += " Its diode is on a terminal strip."
		if address in LAMP_NOTES:
			notes += f" {LAMP_NOTES[address]}"
		extra: dict[str, Any] = {}
		if address in BACKGLASS_LAMPS:
			notes += " Table script: a light of the collection BGLights, in the desktop view only (lines 1109-1114)."
			physical["location"] = "backbox"
			extra = {"roles": ["cabinet.backbox-lamp"], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)}
		else:
			notes += f" Table script: the lights L{address} of the collection TableLights (lines 1068-1082)."
		items.append(_device(
			lamp_id(address), label, "lamp", LAMP_GROUP, address, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE), notes, physical=physical,
			aliases=(("pinmame.lamp", str(address)), ("manual.address", str(address))),
			wiring={
				"board": f"{IO_BOARD} lamp matrix", "drive_wire": drive_wire, "drive_connection": drive_connection, "return_wire": return_wire, "return_connection": return_connection,
				"return_component": f"column driver {driver}; row transistor Q{33 + row}",
			}, **extra,
		))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, SCRIPT_SOURCE),
		"One relay, driven by transistor Q200, switches 5.7v AC to four fused circuits, so all of them follow public 0 together: brown (F24) at the upper right and one bulb in the backbox, yellow (F25) on the whole right side, green (F26) at the rear and in the coin door, "
		"violet (F27) at the upper left, the upper right and the middle. The circuit page draws 39 bulbs on the playfield and one in the backbox, and names two in the coin door. Its text counts only six green ones on the playfield where eight are drawn. The bulb table's 34 stand-up sockets for the G.I. agree with the drawing: they are the ones below the board, two more stand on the "
		"lane guides and three #555 spotlights on the plastic ramps. PinMAME publishes 9 for on and 0 for off. In the runs the ROM switched the light off on a tilt and for the spin of the slot machine, about 1.2 s after a ball had come to rest on 35, until 5.6 to 6.3 s after it. "
		"Table script: GIUpdate (lines 285-294).",
		aliases=(("pinmame.gi", "0"),), physical={"location": "playfield, backbox and coin door", "quantity": 42, "part_number": "165-5000-44"},
		wiring={"board": f"{IO_BOARD} G.I. relay", "driver_transistor": "Q200", "power_wire": "YEL / YEL-WHT", "power_connection": "J14-P1 to P6", "nominal_voltage_v": 5.7, "voltage_type": "ac"},
	)]


def displays() -> list[dict[str, Any]]:
	return [
		{
			"id": "display.dmd", "label": "Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32, "physical_location": "cabinet_or_service",
			"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE), "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE),
		},
		{
			"id": "display.slot-machine-reels", "label": "Slot Machine Reels (three 5x7 dot blocks side by side, 15x7)", "kind": "dmd", "controller_index": 1, "width": 15, "height": 7, "physical_location": "playfield",
			"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, SCRIPT_SOURCE),
		},
	]


# --- Mechanisms --------------------------------------------------------------------------------------
def _mechanism(suffix: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, refs: tuple[str, ...], assembly: str | None = None, positions: list[dict[str, Any]] | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": f"mechanism.{suffix}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior}
	if assembly:
		result["assembly_part_number"] = assembly
	if positions:
		result["positions"] = positions
	result["provenance"] = provenance("validated", *refs)
	return result


WHEEL_CODES = (("13", (41,)), ("0", (41, 44)), ("18", (44,)), ("26", (43, 44)), ("7", (43,)), ("00", (42, 43)), ("11", (42,)), ("21", (41, 42)))


def mechanisms() -> list[dict[str, Any]]:
	manual_run = (MANUAL_SOURCE, RUNTIME_SOURCE)
	table = (MANUAL_SOURCE, SCRIPT_SOURCE, TABLE_SOURCE)
	run = (*table, RUNTIME_SOURCE)
	s, q, d = switch_id, q_id, dedicated_id
	return [
		_mechanism("trough", "Four-ball trough", "kicker", [q(1)], [s(11), s(12), s(13), s(14), s(15)],
			"Drained balls roll into the trough. One rests on the up-kicker in the beam of opto 14, the others on roller switches 13, 12 and 11. Q1 lifts the ball at 14 into the shooter lane and the others roll down one place, so 11 opens first. Opto 15 sees a ball stacked above "
			"the up-kicker position; it stays at 0 with a full trough at rest, and held at 1 it made the ROM fire Q1 again and again.", manual_run, "500-6318-24"),
		_mechanism("shooter", "Plunger and auto launch", "kicker", [q(2)], [s(16)],
			"The served ball rests on switch 16. The player pulls the plunger, which decides how far the ball runs along the shooter ramp into the roulette wheel, or the ROM fires Q2, whose arm strikes the ball. In multiball it did so after 16 had closed.", run, "515-6527-00"),
		_mechanism("drop-target-bank", "Four-bank drop targets (poker hand)", "drop_target_bank", [q(3)], [s(17), s(18), s(19), s(20), s(21), s(22), s(23)],
			"Four drop targets, from left to right 17, 18, 19 and 20, each closed while its target is down. Q3 raises all four; no coil drops one. Three standing targets, 21 to 23, stand behind the bank and can be hit once the targets in front are down. In a run, with all four down, a hit on 21 made the "
			"ROM fire Q3. It fires Q3 at power-up and at the start of a game too.", run, "500-6345-24-65"),
		_mechanism("slot-machine-ramp", "Mini ramp in front of the slot machine", "motorized", [q(number) for number in STEPPER_Q], [s(38), s(52)],
			"A short ramp, hinged at the front, whose rear end a linear stepper motor raises and lowers through the four phases Q26-Q29. Two roller switches on the motor's bracket, 38 at the right and 52 at the left, are both closed at the bottom and nowhere else. The ROM counts steps from there: 200 to the middle and 200 more to the top. "
			"After power-up it drives the ramp down until both switches close, or for 500 steps. In the runs it raised the ramp all the way, for 3.4 s, when a game started and again after each locked ball. The Stepper Motor test moves it to the middle, to the top and back.", (*run, ROM_SOURCE), None,
			[
				{"id": "position.down", "label": "Down (home)", "sensors": [s(38), s(52)], "description": "The ramp lies flush with the board. A ball rolls under the spring plate, past opto 35 and out of the back of the slot machine, over the flap of the left ramp."},
				{"id": "position.middle", "label": "Middle, 200 steps up", "sensors": [], "description": "A ball strikes the spring plate at the front of the slot machine, which breaks beam 34."},
				{"id": "position.up", "label": "Up, 400 steps up", "sensors": [], "description": "A ball climbs over the ramp into the top entry, breaks beam 33, falls behind the ramp into beam 35 and stays there until the ramp goes down."},
			]),
		_mechanism("slot-machine", "Slot machine", "toy", [q(5), q(32)], [s(33), s(34), s(35)],
			"A housing with a handle at its right side, a small display as reels and a red dome on top. The instruction card says that a hit on the slot machine raises the mini ramp. By the ROM's code it asks for such hits on the spring plate (34) only after the first multiballs; in the runs the ramp was up already and a hit on 34 moved nothing. A ball that enters at the top passes 33 and rests on 35. In a run the ROM then switched the G.I. off and flashed Q32 about 1.2 s after 35, "
			"pulled the handle with Q5 about 1.9 s after it for 1.5 s, ran the reels and switched the light on again 5.6 to 6.3 s after 35. Right after that it lowered the ramp, which takes about 3 s, so that the ball rolled out of the back onto the left ramp. In the run each of the first two spins lit a lock.", (*run, ROM_SOURCE), "515-7103-00"),
		_mechanism("left-ramp", "Left ramp with diverter", "diverter", [q(25)], [s(40)],
			"The ramp starts behind the slot machine, where a ball comes out of the lowered slot machine or off the left branch of the middle ramp, passes gate 40 and runs forward along the left edge. At its front Q25 moves a diverter: energized, the ball crosses on a wire ramp to the ball lock at the right; at rest it drops to the left return lane (58). "
			"In the runs the ROM energized Q25 for about 1 s after each closure of 40.", run, "515-7118-00R-65"),
		_mechanism("ball-lock", "Three-ball lock on the wire ramp", "kicker", [q(23), q(21)], [s(25), s(26), s(27)],
			"The wire ramp comes down the right side to a post. The first ball rests against the post on 25, the second behind it on 26; 27 is the third place. In the run with a lock lit, a ball on 25 brought BALL 1 LOCKED and one on 26 BALL 2 LOCKED, each followed by a new ball from the trough. The third ball stays in the slot machine instead: with it on 35 "
			"the ROM started multiball, released the locked balls with pulses of Q23 and served the fourth ball with Q1. In the other game run a ball passed 27 and 26 and rested on 25 although no lock had been lit; the ROM started the same multiball and opened Q23 about 13 s later. What gave it that multiball is not known. Released balls run to the right return lane (61).", run, "500-5867-03-65"),
		_mechanism("middle-ramp", "Middle ramp with centre diverter", "diverter", [q(14)], [s(36), s(37)],
			"A plastic ramp in the middle that forks. At rest the diverter leaves the left branch open, over gate 36 and onto the left ramp. Energized, Q14 opens the right branch, over 37 and into the roulette wheel. In a run the ROM energized Q14, with the wheel's motor Q7, when the bumpers had counted 20 hits, and released both after the ball had reached 32.", run, "500-6441-04-65"),
		_mechanism("roulette-wheel", "Roulette wheel", "rotary", [q(7), q(8)], [s(53), *(s(address) for address in range(41, 45))],
			"A wheel with a spinner plate, turned by Q7 at 17 RPM in one direction. Two ways lead into it: the shooter ramp from the right and the right branch of the middle ramp; 53 is in the ramp's path to it. The ball drops through one of the wheel's pockets onto the post below (32). A flag on the shaft runs through the four optos 41-44, and the ROM takes the number from them: "
			+ ", ".join(f"{name} with {' and '.join(map(str, codes))}" for name, codes in WHEEL_CODES)
			+ ". A skill shot is a plunge that lands in the colour the display asks for. In the runs Q7 started with the served ball and stopped at 32, and each closure of 53 pulsed Q8.", run, "515-7153-00",
			[{"id": f"position.{name}", "label": f"Number {name}", "sensors": [s(code) for code in codes], "description": f"{' and '.join(map(str, codes))} at 1, the other{'s' if len(codes) < 3 else ''} at 0."} for name, codes in WHEEL_CODES]),
		_mechanism("pops-entry-post", "Bumper entry post", "gate", [q(22)], [s(32)],
			"A post below the roulette wheel holds the ball that has left the wheel in the long beam of opto 32. In the runs the ROM energized Q22 for about 0.6 s, within 0.4 s of the ball's arrival or 2.4 s after it when roulette had been lit, which drops the post, and the ball rolled on to the bumpers.", run, "500-5867-02-65"),
		_mechanism("orbit-magnet", "Orbit with magnet", "other", [q(13)], [s(45), s(39), s(24), s(46)],
			"The orbit runs from 45 at the left over gate 39, behind the slot machine and under the roulette wheel to the spinner 24 and 46 at the right, or the other way. In the one run that passed it, a ball coming in over the spinner made the ROM energize Q13 for 1.5 s, and a ball coming from the left over 45 and 39 did not. The magnet sits in the board under the wheel, so a ball it stops there can drop to the bumpers instead of finishing the orbit.", run, "515-6141-01"),
		_mechanism("uk-left-outlane-deflector", "Left outlane ball deflector (UK only)", "diverter", [aux_id(33)], [s(1)],
			f"Optional. A post that rises in the left outlane while Aux 1 is energized. By the cabinet wiring page the left Post Save button (1) operates it. The manual gives adjustment 40, UK POST SAVE ENABLED, for it. In the runs, {_USA}.", manual_run, "500-5788-02"),
		_mechanism("uk-right-outlane-deflector", "Right outlane ball deflector (UK only)", "diverter", [aux_id(35)], [s(8)], "Optional. The same post in the right outlane, on Aux 3 and the right Post Save button (8).", manual_run, "500-5788-02"),
		_mechanism("uk-center-post", "Center up/down post (UK only)", "diverter", [aux_id(34)], [s(1), s(8)], "Optional. A post between the flippers, on Aux 2. By the cabinet wiring page both Post Save buttons pressed together operate it.", manual_run, "500-6293-00"),
		_mechanism("left-flipper", "Left flipper", "other", [q(15)], [d(84), d(83)],
			"One 22-900 coil on Q15, public 48. Button 84 makes the CPU apply 50v DC for 40 ms, then 1 ms every 12 ms. The end-of-stroke contact 83 opens at the top of the stroke and closes again if a ball pushes the bat back, which repeats the 40 ms pulse.", (*manual_run, CORE_SOURCE)),
		_mechanism("right-flipper", "Right flipper", "other", [q(16)], [d(82), d(81)], "One 22-1080 coil on Q16, public 46, driven like the left one from button 82, with end-of-stroke contact 81.", (*manual_run, CORE_SOURCE)),
		*(_mechanism(f"{suffix}-slingshot", f"{suffix.replace('-', ' ').capitalize()} slingshot", "kicker", [q(coil)], [s(switch)], f"Either of two blade switches behind the rubber closes {switch} and the ROM fires Q{coil}.", manual_run, "500-5849-00")
			for suffix, coil, switch in (("left", 17, 59), ("right", 18, 62), ("top-left", 19, 47), ("top-right", 20, 48))),
		*(_mechanism(f"{suffix}-bumper", f"{suffix.capitalize()} bumper", "kicker", [q(coil)], [s(switch)],
			f"A ball on the skirt closes {switch} and the ROM fires Q{coil}, which pulls the ring down. Lamp {lamp} lights the cap.", manual_run) for suffix, coil, switch, lamp in (("left", 9, 49, 13), ("right", 10, 50, 14), ("bottom", 11, 51, 15))),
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
	"switch-locations": "Stern_2001_High_Roller_Casino_Manual.pdf page 31, crop box 0.13,0.04,0.53,0.7, scanned page rendered at its native resolution (embedded image xref 6325, 1280px across 3.30in), rendered at 206 dpi, capped to 700px wide, grayscale, 701x1496 WebP quality 24",
	"coil-flash-locations": "Stern_2001_High_Roller_Casino_Manual.pdf page 33, crop box 0.12,0.05,0.93,0.7, born-digital page rendered for legibility (smallest type in region 10.0pt, targeting 30px glyphs), rendered at 145 dpi, capped to 1000px wide, grayscale, 1001x1040 WebP quality 26",
	"lamp-locations": "Stern_2001_High_Roller_Casino_Manual.pdf page 37, crop box 0.43,0.02,0.94,0.9, scanned page rendered at its native resolution (embedded image xref 1851, 667px across 4.44in), rendered at 150 dpi, grayscale, 652x1454 WebP quality 32",
	"gi-wiring": "Stern_2001_High_Roller_Casino_Manual.pdf page 107, crop box 0.09,0.08,0.95,0.94, born-digital page rendered for legibility (smallest type in region 5.0pt, targeting 11px glyphs), rendered at 150 dpi, capped to 1100px wide, grayscale, 1101x1424 WebP quality 28",
	"playfield-parts-below": "Stern_2001_High_Roller_Casino_Manual.pdf page 109, crop box 0.1,0.03,0.62,0.93, born-digital page rendered for legibility (smallest type in region 7.0pt, targeting 30px glyphs), rendered at 192 dpi, capped to 850px wide, grayscale, 851x1905 WebP quality 28",
	"flipper-circuit": "Stern_2001_High_Roller_Casino_Manual.pdf page 110, crop box 0.04,0.02,0.96,0.95, born-digital page rendered for legibility (smallest type in region 5.0pt, targeting 11px glyphs), rendered at 128 dpi, capped to 1000px wide, grayscale, 1001x1309 WebP quality 28",
	"mechanism-assemblies": "Stern_2001_High_Roller_Casino_Manual.pdf page 98, crop box 0.02,0.02,0.98,0.72, scanned page rendered at its native resolution (embedded image xref 4851, 2272px across 8.46in), rendered at 123 dpi, capped to 1000px wide, grayscale, 1001x945 WebP quality 30",
}


def _excerpt(name: str, locator: str, *, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	path = EXCERPT_ROOT / f"{name}.md"
	record: dict[str, Any] = {"id": f"excerpt.high-roller-casino.{name}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path)}
	if name in IMAGE_DERIVATIONS:
		image = EXCERPT_ROOT / f"{name}.webp"
		record |= {"image": image.relative_to(ROOT).as_posix(), "image_sha256": _file_sha256(image), "image_derivation": IMAGE_DERIVATIONS[name]}
	return record | {"method": "manual", "transcribed_by": credit, "reviewed": True}


def _runs(path: str) -> str:
	manifests = runtime.DOCUMENTS[path][2]
	return ", ".join(f"{raw['name']} (run.json SHA-256 {raw['sha256'][:12]}..., directory manifest {manifests[raw['name']][:12]}...)" for raw in load_json(ROOT / path)["runtime"]["raw_runs"])


def _table_sources() -> list[dict[str, Any]]:
	table_uri = f"external:pinmame-vpx-sources/stern/{SLUG}/"
	folder = TABLE_NAME.removesuffix(".vpx")
	rights = {"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "DJRobX and Dids666 (table), Bord (plastics renderings)"}
	count, size, digest = EXTRACTION
	return [
		{
			"id": TABLE_SOURCE, "kind": "vpx_table", "known_working": True, "uri": table_uri + quote(TABLE_NAME), "original_filename": TABLE_NAME, "sha256": TABLE_SHA256,
			"locator": (
				f"Retained VPX recreation, version 1.1 by DJRobX and Dids666. Playfield bounds {TABLE_BOUNDS}; normalized coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}. "
				f"It holds a scan of a bare production board as its playfield picture. Object seed {register.SPATIAL_SEED}."
			), **rights,
		},
		{
			"id": SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True, "uri": table_uri + quote(f"{folder}/script.vbs"), "original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": "Embedded script of the retained table: cGameName hirolcas, sega.vbs 3.43. Known defects: it plays a knocker for the coin meter output 24 and lets go of the ball on the entry post by itself when another one leaves the wheel (lines 341-349).", **rights,
			"excerpts": [_excerpt("vpx-script-bindings", f"Controller-binding lines of {folder}/script.vbs", credit="curator, quoted from the script file")],
		},
		{
			"id": EXTRACTION_SOURCE, "kind": "vpx_table", "uri": table_uri + quote(f"{folder}.manifest.json"),
			"locator": f"Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under {folder}; manifest SHA-256 {digest}; {count} files, {size} bytes, extracted with vpxtool.",
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
	]


def source_records() -> list[dict[str, Any]]:
	manuals_uri = f"external:pinmame-manuals/by-machine/{MACHINE_ID}/"
	family = "families/opdb/g4jz4.json"
	printed = {"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Stern Pinball, Inc.; hosted by the Internet Pinball Database"}
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for hirolcas and its six clones.", "license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c lines 667-725 (GEN_WS, dispHRC with a 128x32 and a 15x7 display, boards 520-5192-00 and 520-5197-00; ROM sets and drivers hirolcas, hirolcat, hirol_g3, hirol_fr, hirol_it, hirol210 and hirol_gr); "
				"src/wpc/se.c switch_r (~core_getSwCol), dedswitch_r (81-84 and 88), dip_r, se_solenoid_w (Q15 and Q16 moved to 47 and 45), the fast-flip watch for the driver name hirolcas (line 376, public 15), the bulb model of flashers 8, 21 and 30-32 (lines 470-475), "
				"giaux_w (the G.I. relay at gi[0], the expander's outputs 33-35, lines 795-852, and the small display's latches, lines 926-995) and the memory-protect gate on -3; src/wpc/core.c core_updateSw, which rewrites end-of-stroke inputs 81 and 83."
			),
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "controllers/pinmame/whitestar.json"),
			"locator": "Whitestar public switch, DIP, solenoid, lamp and GI address rules and notes", "license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_IPDB_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=4502", "sha256": IPDB_CAPTURE_SHA256, "acquired_at": "2027-01-01T14:27:59Z",
			"locator": (
				"IPDB machine 4502: Stern Pinball, January 2001, model 65, Whitestar, 2 flippers, 3 pop bumpers, 9 standup targets, a 4-bank of drop targets, a spinner, a magnet and a three-ball lock; design by Keith P. Johnson and Jon Norris. Its two slingshots are the bottom ones; "
				f"the manual has two more at the top. Retained at {manuals_uri}ipdb-4502.html."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
		},
		{
			"id": IDENTITY_OPDB_SOURCE, "kind": "human_review", "uri": f"internal:{family}", "revision": "repository", "sha256": _file_sha256(ROOT / family),
			"locator": "Committed OPDB family G4JZ4, whose one machine is G4JZ4-ML0pL", "license": "NOASSERTION", "attribution": "Open Pinball Database contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": IPDB_FILES + MANUAL_ORIGINAL_NAME, "original_filename": MANUAL_ORIGINAL_NAME, "sha256": MANUAL_SHA256, "acquired_at": "2027-01-01T14:27:58Z",
			"locator": f"Stern High Roller Casino game manual with schematics, 170 pages with a text layer, IPDB machine 4502's file, retained as {manuals_uri}{MANUAL_ORIGINAL_NAME}. Printed page numbers are 14 lower than PDF pages.",
			**printed, "excerpts": [_excerpt(name, locator) for name, locator in MANUAL_EXCERPTS.items()],
		},
		{
			"id": CARDS_SOURCE, "kind": "manual", "uri": IPDB_FILES + quote(CARDS_ORIGINAL_NAME), "original_filename": CARDS_ORIGINAL_NAME, "sha256": CARDS_SHA256, "acquired_at": "2027-01-01T14:27:59Z",
			"locator": f"Stern instruction cards 755-5165-XX in four languages, 5 pages, retained as {manuals_uri}{CARDS_ORIGINAL_NAME}", **printed,
			"excerpts": [_excerpt("instruction-card", "PDF page 2, card 755-5165-00 USA")],
		},
		*_table_sources(),
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/libraries/vpinmame-3.61/sega.vbs", "original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": f"VPinMAME Sega/Stern Whitestar script library the table loads, retained beside core.vbs (SHA-256 {VPM_CORE_SHA256}).",
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs lines 20-39 (constants), 52-69 (DIP form) and 72-88 (key handler)", credit="curator, quoted from the library file")],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/hirolcas.zip", "revision": "3.00", "sha256": ROM_ARCHIVE_SHA256,
			"locator": (
				"User-authorized read-only archive with the pinned hirolcas 3.00 ROM set; identifies the ROM the harness booted. Its CPU program keeps the mini ramp's position in RAM 060D and its target in 060E, moves it by 200 steps from the bottom to the middle and 200 more to the top, "
				"and takes both home switches, or 500 steps down, for the bottom. RAM 07CF holds the hits on opto 34 that it still wants before it raises the ramp to the top. The three display ROMs of the library (3.00, 3.00 German and 2.10) hold the same switch, lamp and coil names (tools/high_roller_casino_runtime_evidence.py --rom-names). ROM bytes stay external."
			),
			"license": "NOASSERTION", "attribution": "Stern Pinball game code",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_EVIDENCE_PATH),
			"locator": (
				f"{len(runtime.DOCUMENTS[RUNTIME_EVIDENCE_PATH][2])} LibPinMAME harness runs of hirolcas 3.00 (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}...) from empty NVRAM with built-in mechanisms off: "
				f"{_runs(RUNTIME_EVIDENCE_PATH)}. Scenarios are under tools/harness-scenarios/whitestar; tools/high_roller_casino_runtime_evidence.py derives the evidence."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		{
			"id": ROM_210_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/hirol210.zip", "revision": "2.10", "sha256": ROM_210_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive with the pinned hirol210 2.10 ROM set; identifies the ROM the harness booted. ROM bytes stay external.", "license": "NOASSERTION", "attribution": "Stern Pinball game code",
		},
		{
			"id": RUNTIME_210_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_210_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_210_PATH),
			"locator": f"One harness run of hirol210 2.10 under the same conditions: {_runs(RUNTIME_210_PATH)}.", "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		*register.sources(ROOT),
	]


MANUAL_EXCERPTS = {
	"switch-matrix": "PDF page 30, printed page 16, switch matrix grid and dedicated switches",
	"switch-locations": "PDF page 31, printed page 17, switch descriptions with part numbers and location drawing",
	"lamp-matrix": "PDF page 36, printed page 22, lamp matrix grid",
	"lamp-locations": "PDF page 37, printed page 23, lamp location drawing",
	"coil-table": "PDF page 34, printed page 20, Coils Detailed Chart Table",
	"coil-wiring": "PDF page 105, printed page 91, I/O Power Driver Board wiring",
	"coil-flash-locations": "PDF page 33, printed page 19, coil and flash lamp locations",
	"gi-wiring": "PDF page 107, printed page 93, General Illumination circuit",
	"playfield-parts-below": "PDF page 109, printed page 95, terminal strips and the playfield from below",
	"flipper-circuit": "PDF page 110, printed page 96, 2-flipper circuit wiring diagram",
	"cabinet-wiring": "PDF page 112, printed page 98, cabinet and coin door wiring",
	"mechanism-assemblies": "PDF pages 69 and 80-102, printed pages 55 and 66-88, assembly drawings and part tables",
	"bulbs-and-sockets": "PDF pages 76-78, printed pages 62-64, bulbs and sockets",
	"opto-and-expander-boards": "PDF pages 144-152, printed pages 130-138, opto, display and expander boards",
	"casino-specific-tests": "PDF page 40, printed page 26, High Roller Casino Specific tests",
}


# --- Build ---------------------------------------------------------------------------------------------
def build(measured: dict[str, Any]) -> dict[str, Any]:
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": NAME, "manufacturer": "Stern", "year": 2001, "kind": "physical_pinball", "model_number": "65", "ipdb_id": 4502, "opdb_id": "G4JZ4-ML0pL",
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
	return source_root / "stern" / SLUG / TABLE_NAME.removesuffix(".vpx")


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
	limit = figures["limit"]
	lines = [
		f"# {NAME} (Stern, 2001) spatial audit", "",
		f"- {TABLE_NAME}: table `{TABLE_SHA256}`, script `{SCRIPT_SHA256}`, {extraction['file_count']}-file extraction manifest `{extraction['manifest_sha256']}`.", f"- Manual `{MANUAL_SHA256}`.", "",
		f"The table has the bounds `{TABLE_BOUNDS}`. Table coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}, rounded to at most six places.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record. Each device's note says how its place was found.", "",
		"## Pages", "", f"Every measured part with a check agrees with it within {limit} of the playfield. The parts without one are named below. The register is `{figures['seed']}`, the tool `tools/high_roller_casino_register.py`.", "",
	]
	for name, page in figures["pages"].items():
		fit = f" {page['controls']} controls; leaving each out in turn misses by at most {page['leave_one_out_max']:.4f}." if "leave_one_out_max" in page else ""
		lines.append(f"- **{name}:** {page['locator']}{fit}")
	lines += ["", "## Parts below the board", "", "An assembly's own view shows where a switch or a coil sits in it. These views were laid on the drawing of the whole playfield by a similarity through points that both show.", ""]
	for name, item in figures["insets"].items():
		text = f"- **{name}:** {item['locator']} The view fits within {item['view_off']:.4f}."
		if "seen" in item:
			text += f" {item['seen']['page']} shows the part {item['seen']['offset']:.3f} away."
		if "table" in item:
			text += f" `{item['table']['object']}` stands {item['table']['offset']:.3f} away."
		if "hangs" in item:
			text += f" The photograph `{item['hangs']['page']}` shows it {item['hangs']['offset']:.3f} away, because the assembly hangs deep below the board; that is not a check."
		lines.append(text)
	lines += ["", "A side view gives the share of the way between two points that the board or the drawing of the underside shows.", ""]
	for name, item in figures["along"].items():
		seen = "; ".join(f"{part} {check['offset']:.3f} from `{check['page']}`" for part, check in item.get("witnesses", {}).items())
		lines.append(f"- **{name}:** {item['locator']} It places {', '.join(f'`{place}`' for place in item['places'])}." + (f" Checks: {seen}." if seen else " Its check is the housing's two rear holes in the board, which the same line meets within 0.002."))
	alone = sorted([name for name, item in figures["insets"].items() if not {"seen", "table"} & item.keys()] + list(figures["drawn"]))
	lines += ["", f"These parts rest on one drawing alone: {', '.join(f'`{name}`' for name in alone)}. `coil-3` resets the drop targets and `coil-25` moves the left ramp's diverter. The three posts are options for the United Kingdom, and no photographed machine has them.", "", "## Parts on the ramps", ""]
	cameras = figures["cameras"]
	lines.append(f"Photographs of {len({name.split('-')[1] for name in cameras['photos']})} machines show the ramps. `{cameras['seed']['path']}` holds their controls and reads; each photograph was solved as a camera, and a part seen in several of them was placed by their rays.")
	lines.append("")
	for name, item in cameras["parts"].items():
		place = f" x {item['x']:.3f}, y {item['located_y']:.3f}, {item['height']} units up." if "located_y" in item else f" {item['x']:.3f}, {item['y']:.3f}, {item['height']} units up; {item['offset']:.3f} from `{item['object']}`."
		lines.append(f"- **{name}:** {item['photos']} photographs,{place}")
	lines += ["", "## Lamps above the board", ""]
	lines.append(f"Four red domes, two spotlights, a bulb in a riveted socket, two bulbs on the lane guides and the ten lamps of the back panel stand above the board. `{figures['aimed_lamps']['seed']['path']}` keeps what photographs of several machines show of them.")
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
