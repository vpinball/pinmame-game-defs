"""Curate the physical Stern RollerCoaster Tycoon (2002) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and takes the placements from ``rollercoaster_tycoon_register.py``, which computes them from
committed seeds. Regeneration therefore reproduces the canonical artifact byte for byte without the external evidence
roots. ``--check`` refuses drift, and ``--regenerate`` is the only path that writes the definition, its knowledge
note and its spatial report.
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
import rollercoaster_tycoon_register as register  # noqa: E402
import rollercoaster_tycoon_runtime_evidence as runtime  # noqa: E402


MACHINE_ID = "stern.rollercoaster-tycoon.2002"
NAME = "RollerCoaster Tycoon"
SLUG = "rollercoaster-tycoon-2002"
DEFINITION_PATH = ROOT / f"machines/author-ready/stern/{SLUG}.json"
STALE_PARTIAL_PATH = ROOT / f"machines/partial/stern/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/stern/{SLUG}.md"
KNOWLEDGE_SEED_PATH = ROOT / f"tools/seeds/stern/{SLUG}.md"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/stern/{SLUG}.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / f"reports/spatial/stern/{SLUG}.md"
RUNTIME_EVIDENCE_PATH = f"evidence/runtime/whitestar/{SLUG}-service-tests-and-gameplay.json"
RUNTIME_400_PATH = f"evidence/runtime/whitestar/{SLUG}-rct400-flippers.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_IPDB_SOURCE = "ipdb.4536.rollercoaster-tycoon"
IDENTITY_OPDB_SOURCE = "opdb.grybw.rollercoaster-tycoon"
MANUAL_SOURCE = register.MANUAL_SOURCE
TABLE_SOURCES = register.TABLE_SOURCES
SCRIPT_SOURCES = {key: value.replace("vpx-table.", "vpx-script.") for key, value in TABLE_SOURCES.items()}
EXTRACTION_SOURCES = {key: value.replace("vpx-table.", "vpx-extraction.") for key, value in TABLE_SOURCES.items()}
JP_SCRIPT, VPW_SCRIPT = SCRIPT_SOURCES["JP"], SCRIPT_SOURCES["VPW"]
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.rollercoaster-tycoon.service-tests-and-gameplay"
RUNTIME_400_SOURCE = "runtime.rollercoaster-tycoon.rct400"
ROM_SOURCE = "rom.stern.rollercoaster-tycoon.7-02"
ROM_400_SOURCE = "rom.stern.rollercoaster-tycoon.4-00"

RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "104575309da3646f44f2c4f2cd4144de3158ccaa5c1d52dcf82c82e36b9d5440"
ROM_400_ARCHIVE_SHA256 = "0dd23dfcc252ea5d9ad8d41c81ecd529805fd9d03cc3ce63bf5dfc70616b8767"

PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2115.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2115"
# table -> (file, SHA-256, embedded script's SHA-256, version text, author, (extraction files, bytes, manifest SHA-256))
TABLES: dict[str, tuple[str, str, str, str, str, tuple[int, int, str]]] = {
	"JP": (
		"Rollercoaster Tycoon (Stern 2002).vpx", "8926b171d431e00f5c00270039f693c26c290ccfa986ba1e9fab02c1e2b6da54", "e80d1c1b4dc1a87db73c4b7ca521ecb8bba2dd565cc49ce668eb8901d8e91962",
		"version 1.0.3 of 2018-11-14; the script's own header says 1.0.1", "JPSalas (table author), 32assassin (plastic ramps)", (1048, 39252059, "7b165d528069e504be093ec8a2b2b94209df2519eafcffa4b73a780debcf1330"),
	),
	"VPW": (
		"Rollercoaster Tycoon (Stern 2002) VPW v1.0.vpx", "db50466deabccae265b5d8eec1fd48ffbc42d44d74f7e625a0cf27ea5cb8809e", "68c08c19eb6f14f255207c28d0a60d05c8efd40d580889264ec517cc1e4a3d1d",
		"version 1.0, saved 2023-09-22", "VPW team: Gedankekojote97, Apophis, Rawd (table authors)", (3180, 1147192683, "df91693141f7801b06ced98f44777bc06e86d079968d9277ca823c061f10a5a1"),
	),
}
SCRIPT_DEFECTS = {
	"JP": "Known defects: target 44 has no hit handler, the upper flippers follow the lower ones instead of callbacks 13 and 14, nothing writes 88, and the ramp sign's display is not read.",
	"VPW": "Known defects: the upper flippers follow core.vbs's upper flipper constants instead of callbacks 13 and 14, and nothing writes 88.",
}

MANUAL_SHA256 = "2fcf62dff01fccc9eb167afa63dd8dcbd4a7c8354802c6b1e6c5084148a9291e"
MANUAL_ORIGINAL_NAME = "Stern_2002_RollerCoaster_Tycoon_English_Manual.pdf"
MANUAL_URL = f"https://www.ipdb.org/files/4536/{MANUAL_ORIGINAL_NAME}"
CARDS_SHA256 = "11346a85af228d0ca46b7ee57108212ec45c478b20d6d86f2384ed72a7c46fdf"
IPDB_CAPTURE_SHA256 = "0af3f4e77b1978bdd7e8d2a5ac50784053449e21ae2079ab377d4f36eaffa0ca"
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
_SHARED = "segames.c gives every driver the same hardware record, so routing, lamp columns, both displays and the boards are identical."
_FAST_FLIP = " se.c watches the ROM's flipper-enable byte of drivers whose name begins with rctycn, so this driver publishes the game-on state at public 15."
_NO_FAST_FLIP = (
	" se.c watches the flipper-enable byte only of drivers whose name begins with rctycn, so this driver never raises public 15; a host must not wait "
	"for that address to enable the flippers. By the same test its flashers 21-23, 27 and 29-32 get no bulb model in PinMAME's modulated output."
)
_LANGUAGES = {"": "English", "f": "French", "g": "German", "i": "Italian", "l": "Spanish"}


def _driver_note(version: str, language: str, fast_flip: bool) -> str:
	return f"CPU {version} with the {_LANGUAGES[language]} display ROM. {_SHARED}{_FAST_FLIP if fast_flip else _NO_FAST_FLIP}"


DRIVER_NOTES = {
	**{f"rctycn{language}": _driver_note("7.02", language, True) for language in _LANGUAGES},
	**{f"rct701{language}": _driver_note("7.01", language, False) for language in _LANGUAGES},
	**{f"rct600{language}": _driver_note("6.00", language, False) for language in _LANGUAGES if language != "g"},
	**{f"rct400{language}": _driver_note("4.00", language, False) for language in _LANGUAGES},
}
DRIVER_NOTES["rctycn"] += " It is the version both retained tables load."
DRIVER_NOTES["rct400"] += " A harness run confirms the same flipper addresses, the same tilt behavior and no public 15."


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, grid text, grid location line, page 31 part cell, switch type, availability, roles, pulse)
MICRO, LEAF, OPTO, BUTTON = "microswitch", "leaf", "opto", "button"
_BRACKET, _ASM, _ABOVE = "on Brckt. Below", "on Asm. Below", "on Asm. Above"
_LEFT, _RIGHT, _GATE, _POP, _TARGET = "500-6227-01", "500-6227-02", "180-5190-28", "180-5015-03", "515-5162-"
SWITCHES: dict[int, tuple[str, str, str, str, str, str, tuple[str, ...], bool]] = {
	1: ("Left Post Save Button", "LEFT BUTTON (UK ONLY)", "on Cabinet side", "180-5160-00", BUTTON, "optional", ("cabinet.post-save.left",), False),
	2: ("4th Coin Slot", "4TH COIN SLOT", "on Coin Door", "180-5024-00", "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT", "on Coin Door", "(Future Use)", "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", "on Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", "on Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", "on Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT", "on Coin Door", "(Future Use)", "other", "optional", ("cabinet.coin.fifth",), True),
	8: ("Right Post Save Button", "RIGHT BUTTON (UK ONLY)", "on Cabinet side", "180-5160-00", BUTTON, "optional", ("cabinet.post-save.right",), False),
	11: ("4-Ball Trough 1 (Left)", "4-BALL TROUGH #1 (LEFT)", _ASM, "180-5119-02", MICRO, "used", ("ball.position",), False),
	12: ("4-Ball Trough 2", "4-BALL TROUGH #2", _ASM, "180-5119-02", MICRO, "used", ("ball.position",), False),
	13: ("4-Ball Trough 3", "4-BALL TROUGH #3", _ASM, "180-5119-02", MICRO, "used", ("ball.position",), False),
	14: ("4-Ball Trough VUK Opto", "4-BALL TROUGH VUK OPTO", _ASM, "BOT TRANS: 515-5173-00, BOT REC: 515-5174-00", OPTO, "used", ("ball.position",), False),
	15: ("4-Ball Stacking Opto", "4-BALL STACKING OPTO", _ASM, "TOP TRANS: 515-5173-00, TOP REC: 515-5174-00", OPTO, "used", ("ball.path",), False),
	16: ("Shooter Lane", "SHOOTER LANE", _BRACKET, "180-5157-00", MICRO, "used", ("ball.position",), False),
	17: ("R&D Stand-Up R", "( R ) &D STANDUP", _BRACKET, _TARGET + "06", LEAF, "used", (), True),
	18: ("R&D Stand-Up &", "R ( & ) D STANDUP", _BRACKET, _TARGET + "06", LEAF, "used", (), True),
	19: ("R&D Stand-Up D", "R& ( D ) STANDUP", _BRACKET, _TARGET + "06", LEAF, "used", (), True),
	20: ("Scrambled Eggs Wheel Opto", "WHEEL OPTO", _ASM, "520-5222-00", OPTO, "used", (), True),
	21: ("Mini-Flipper Feed", "MINI FLIPPER FEED", _BRACKET, _RIGHT, MICRO, "used", ("ball.path",), True),
	22: ("Mini-Flipper Stand-Up", "MINI FLIPPER STANDUP", _BRACKET, "515-5967-06", LEAF, "used", (), True),
	23: ("Chicago Loop", "CHICAGO LOOP", _ABOVE, _GATE, MICRO, "used", ("ball.path",), True),
	24: ("Left Orbit", "LEFT ORBIT", "on Brckt. Above", "180-5087-00", MICRO, "used", ("ball.path",), True),
	25: ("Left Top Lane A", "LEFT TOP LANE ( A )", _BRACKET, _RIGHT, MICRO, "used", ("ball.path",), True),
	26: ("Middle Top Lane B", "MIDDLE TOP LANE ( B )", _BRACKET, _RIGHT, MICRO, "used", ("ball.path",), True),
	27: ("Right Top Lane C", "RIGHT TOP LANE ( C )", _BRACKET, _RIGHT, MICRO, "used", ("ball.path",), True),
	28: ("Dummy Left Stand-Up", "DUMMY LEFT", _BRACKET, _TARGET + "05", LEAF, "used", (), True),
	29: ("Dummy Right Stand-Up", "DUMMY RIGHT", _BRACKET, _TARGET + "02", LEAF, "used", (), True),
	30: ("Drop Target Bank Left", "DROP BANK LEFT", _ASM, "180-5158-00", MICRO, "used", (), False),
	31: ("Drop Target Bank Middle", "DROP BANK MIDDLE", _ASM, "180-5158-00", MICRO, "used", (), False),
	32: ("Drop Target Bank Right", "DROP BANK RIGHT", _ASM, "180-5158-00", MICRO, "used", (), False),
	33: ("Left Ramp Return", "LEFT RAMP RETURN", _ABOVE, _GATE, MICRO, "used", ("ball.path",), True),
	34: ("Center Ramp Made", "CENTER RAMP MADE", _ABOVE, _GATE, MICRO, "used", ("ball.path",), True),
	35: ("Right Ramp Made", "RIGHT RAMP MADE", _ABOVE, _GATE, MICRO, "used", ("ball.path",), True),
	36: ("Ghost Gate Down", "GHOST DOWN", _ABOVE, "180-5119-00", MICRO, "used", (), False),
	37: ("Right Orbit", "RIGHT ORBIT", _BRACKET, _RIGHT, MICRO, "used", ("ball.path",), True),
	38: ("Sweeper Opto", "SWEEPER OPTO", _BRACKET, "TRANS: 520-5082-00, REC: 520-5083-01", OPTO, "used", ("ball.path",), True),
	39: ("Sweeper Drop Target", "SWEEPER DROP", _ASM, "180-5158-00", MICRO, "used", (), False),
	40: ("Ghost Stand-Up", "GHOST STANDUP", _BRACKET, "515-5967-06", LEAF, "used", (), True),
	42: ("Lockup 1 (Top)", "LOCKUP 1 (TOP)", _BRACKET, "180-5179-00", MICRO, "used", ("ball.position",), False),
	43: ("Lockup 2 (Bottom)", "LOCKUP 2 (BOTTOM)", _BRACKET, "180-5180-00", MICRO, "used", ("ball.position",), False),
	44: ("EAT Stand-Up E", "( E ) AT STANDUP", _BRACKET, _TARGET + "08", LEAF, "used", (), True),
	45: ("EAT Stand-Up A", "E ( A ) T STANDUP", _BRACKET, _TARGET + "08", LEAF, "used", (), True),
	46: ("EAT Stand-Up T", "EA ( T ) STANDUP", _BRACKET, _TARGET + "08", LEAF, "used", (), True),
	47: ("Kiosk Scoop", "KIOSK SCOOP", _ASM, "180-5183-00", MICRO, "used", ("ball.position",), False),
	48: ("Kiosk Tunnel", "KIOSK TUNNEL", _ASM, "180-5183-00", MICRO, "used", ("ball.path",), True),
	49: ("Left Bumper", "LEFT BUMPER", _ASM, _POP, LEAF, "used", (), True),
	50: ("Right Bumper", "RIGHT BUMPER", _ASM, _POP, LEAF, "used", (), True),
	51: ("Bottom Bumper", "BOTTOM BUMPER", _ASM, _POP, LEAF, "used", (), True),
	52: ("Rocket", "ROCKET", _ASM, "180-5116-01", MICRO, "used", ("ball.position",), False),
	53: ("Tournament Button", "TOURNAMENT BUTTON", "Cabinet Front", "180-5174-00", BUTTON, "optional", ("cabinet.tournament",), False),
	54: ("Start Button", "START BUTTON", "Cabinet Front", "180-5174-00", BUTTON, "used", ("cabinet.start",), False),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "Inside Cabinet", "HANGER 535-5319-00, CONTACT 535-7563-01", "tilt", "used", ("cabinet.tilt",), True),
	57: ("Left Outlane", "LEFT OUTLANE", _BRACKET, _LEFT, MICRO, "used", ("ball.path",), True),
	58: ("Left Return Lane", "LEFT RETURN LANE", _BRACKET, _LEFT, MICRO, "used", ("ball.path",), True),
	59: ("Left Slingshot", "LEFT SLINGSHOT", _ASM, "180-5054-00", LEAF, "used", (), True),
	60: ("Right Outlane", "RIGHT OUTLANE", _BRACKET, _LEFT, MICRO, "used", ("ball.path",), True),
	61: ("Right Return Lane", "RIGHT RETURN LANE", _BRACKET, _LEFT, MICRO, "used", ("ball.path",), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", _ASM, "180-5054-00", LEAF, "used", (), True),
}
UNUSED_SWITCHES = (9, 10, 41, 55, 63, 64)
DOTS_SWITCHES = (30, 31, 32, 39, 52)
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]
SWITCH_NOTES = {
	1: "Fitted on UK games only, under the left flipper button, for the Post Save feature. In the runs, with the country set to USA, it did nothing.",
	3: "Wired for a future coin slot; no switch is fitted.",
	7: "Wired for a future coin slot; no switch is fitted.",
	8: "Fitted on UK games only, under the right flipper button, for the Post Save feature. In the runs, with the country set to USA, it did nothing.",
	20: (
		"A U-shaped photo-interrupter; a black toothed disc with 12 teeth on the wheel's shaft runs through its slot, so one turn of the wheel gives 12 pulses. A tooth that blocks the beam makes transistor Q1 conduct: public 1, a closed contact. A gap leaves it open. "
		"The ROM's Switch Test names this switch when it opens, not when it closes."
	),
	22: "A narrow target in front of the upper left mini flipper's lane.",
	23: "A gate in the entrance of the left ramp, the Chicago Loop.",
	24: "A gate across the left orbit, which a ball can open in both directions.",
	28: "The blue one of the two targets left of the troll.",
	29: "The red one of the two targets left of the troll.",
	30: "Closed while the target is down.", 31: "Closed while the target is down.", 32: "Closed while the target is down.",
	33: "A gate on the plastic ramp's run along the rear edge, which leads from the fork behind the troll to the left ramp.",
	34: "A gate at the rear bend of the centre ramp, The Flying Ghosts.",
	35: "A gate at the rear right of the right ramp, The Flying Turns.",
	36: "The roller switch on the bracket of the ghost gate. It is closed (public 1) while the released ghost hangs down in front of the centre ramp, and opens when a ball pushes the ghost up and the latch holds it. The ROM scores on the opening, and its Switch Test names the switch when it opens, not when it closes.",
	38: (
		"A beam across the lane behind the sweeper target. Public 1 is a blocked beam: with no light on the receiver its comparator lets Q1 conduct, which closes the contact. Page 163 of the scan (printed page 143) says that Q1 \"makes the switch\" without saying with or without light. The ROM settles it: with the target standing it "
		"answered 0 to 1 with the reset Q4 and a hit on the Maintenance Man, and ignored the return to 0. A table starts with 0. Both retained tables set it to 1 once at table start, a leftover without effect, since their triggers write 1 while a ball is on them and 0 after it."
	),
	39: "Closed while the target is down.",
	40: "A narrow target between the centre and the right ramp.",
	42: "The rear one of two switches on one bracket beside the lockup lane, for the second locked ball.",
	43: "The front one of two switches on one bracket beside the lockup lane, where the first locked ball rests against the kicker.",
	44: "The rear one of three targets above the kiosk scoop.", 46: "The front one of three targets above the kiosk scoop.",
	47: "A ball in the scoop closes it.",
	48: "A ball that falls into the hole at the right edge passes it in the tunnel below the board and rolls on into the scoop.",
	52: "A ball on the up-kicker behind the three-bank closes it.",
	53: "Fitted only with the optional tournament kit, on the front of the cabinet.",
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
	88: ("Upper Right Flipper Button", "#5 UPR. RT. FLIPPER BUTTON", "GRY-GRN", "CN6-P7", "cabinet", ("flipper.upper.right.button",), "button", False, "DS-5"),
}


def _hold(first: int, second: int) -> str:
	return f"its trigger holds it (JP lines {first}-{first + 1}, VPW {second}-{second + 1})"


SWITCH_SCRIPT = {
	**{n: "JP cvpmBallStack bsTrough (InitSw 0,14,13,12,11, line 91), VPW real balls on kickers (lines 367-378, 4347-4354)" for n in (11, 12, 13, 14)},
	15: "pulsed (JP, line 375) or set and cleared (VPW, lines 4376, 4384) at every release",
	16: "cvpmImpulseP (JP line 140, VPW lines 394-400)",
	**{n: f"its wall pulses it (JP line {288 + n}, VPW handler in lines 800-809)" for n in (17, 18, 19)},
	20: "JP pulses it from the wheel's timer, VPW every 30 degrees, 12 times per turn (lines 4563-4596)",
	21: _hold(264, 757), 22: "its wall pulses it (JP line 308, VPW handler in lines 800-809)", 23: _hold(294, 784), 24: _hold(279, 772),
	25: _hold(267, 760), 26: _hold(270, 763), 27: _hold(273, 766),
	28: "its wall pulses it (JP line 309, VPW handler in lines 800-809)", 29: "its wall pulses it (JP line 310, VPW handler in lines 800-809)",
	**{n: "JP cvpmDropTarget dtDrop (line 121), VPW roth drop targets (set at line 3620, cleared at 3676)" for n in (30, 31, 32)},
	33: _hold(282, 775), 34: _hold(285, 778), 35: _hold(288, 781),
	36: "set to 1 at the start (JP line 79, VPW 356) and by SolGhost (JP 388, VPW 1019), cleared when a ball hits the ghost (JP 410, VPW 1058)",
	37: _hold(276, 769), 38: _hold(291, 787),
	39: "JP cvpmDropTarget dtSweeper (line 128), VPW roth drop target (lines 3620, 3676)",
	40: "its wall pulses it (JP line 311, VPW handler in lines 800-809)",
	42: "JP cvpmBallStack bsLock (InitSw 0,43,42, line 113), VPW trigger (lines 793-794)", 43: "JP cvpmBallStack bsLock (line 113), VPW kicker (lines 4433, 4437)",
	44: "VPW pulses it (handler in lines 800-809); JP has a target but no handler for it, a table defect",
	45: "its wall pulses it (JP line 312, VPW handler in lines 800-809)", 46: "its wall pulses it (JP line 313, VPW handler in lines 800-809)",
	47: "JP cvpmBallStack bsScoop (line 99), VPW kicker (lines 4411, 4415)", 48: "JP pulses it when a ball enters the hole and then puts the ball into the scoop (lines 317-318), VPW trigger (lines 790-791)",
	49: "its bumper pulses it (JP line 245, VPW 739)", 50: "its bumper pulses it (JP line 246, VPW 740)", 51: "its bumper pulses it (JP line 244, VPW 738)",
	52: "JP cvpmBallStack bsRocket (line 106), VPW kicker (lines 4456, 4460)",
	56: "vpmNudge.TiltSwitch (JP line 84, VPW 361)", 57: _hold(252, 745), 58: _hold(255, 748), 60: _hold(261, 754), 61: _hold(258, 751),
	59: "its slingshot pulses it (JP line 212, VPW 684)", 62: "its slingshot pulses it (JP line 230, VPW 712)",
}

# What the ROM did when a run closed the switch.
GAMEPLAY_RESPONSE = {
	5: "each coin pulsed the optional coin meter output (24) four times",
	17: "it flashed the sign domes 29 and 31 and the bumper flasher 27", 18: "it flashed the sign domes 29 and 31 and the bumper flasher 27", 19: "it flashed the sign domes 29 and 31 and the bumper flasher 27",
	23: "with the lock dark, or with a ball already in the lockup, it energized the left ramp diverter (25) 0.1 to 0.2 s later; with the lock lit, which lamps 14 and 34 showed by flashing, and no ball locked it left 25 at rest",
	25: "0.1 to 1.7 s later the up post (20) went down",
	28: "it shook the troll (28) for about 0.9 s and flashed 27", 29: "it shook the troll (28) for about 0.9 s and flashed 27",
	35: "it energized the right ramp diverter (26) for 3 s",
	36: "the first opening showed the word GHOST, SPELL TO START BOO TIME, and the second one started Boo Time",
	38: "closing it with the target standing fired the sweeper's reset (4) within 0.1 s and started the lit FUN mode; closing it while the target was down changed nothing",
	39: "closing it fired the sweeper's reset (4) about 1.7 s later, whatever 38 did",
	40: "it released the ghost gate (19) within 0.1 s",
	42: "with a ball on 43 as well, the ROM started multiball and emptied the lane with two strokes of the lockup release (3), the second one about 1 s after the remaining ball had rolled onto 43",
	43: "with the lock lit, a ball resting there brought BALL 1 LOCKED and 1 served the next one about 1 s later; in the Switch Test, with no game on, 3 fired about every 0.7 s while it was closed",
	47: "a ball resting there was thrown out by 8", 49: "it fired the left bumper (9)", 50: "it fired the right bumper (10)", 51: "it fired the bottom bumper (11)",
	52: "a ball resting there was lifted out by 7",
	54: "it reset the three-bank (12) and the sweeper (4) and served a ball (1)", 56: "the second closure tilted the game: the game-on state and the general illumination went off",
	59: "it fired the left slingshot (17)", 62: "it fired the right slingshot (18)",
}

# --- Solenoid data -----------------------------------------------------------------------------------
# Q number -> (label, printed name, kind, coil or bulb cell, power wire, power connection, voltage, control wire, control connection)
_BUMPER_COIL, _STRONG, _TRIP = "26-1200 / 090-5044-00T", "24-940 / 090-5036-00", "32-1250 / 515-6916-01"
_WEDGE, _BAYONET = "#906 Bulb / 165-5004-00", "#89 Bulb / 165-5000-89"
_HV, _LV, _FLASH = ("YEL-VIO", "J10-P4/5", 50), ("BRN", "J7-P1", 20), ("ORG", "J6-P10", 20)
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", _BUMPER_COIL, *_HV, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", _STRONG + "T", *_HV, "BRN-RED", "J8-P3"),
	3: ("Lockup Release", "LOCKUP", "coil", "23-800 / 090-5001-00B", *_HV, "BRN-ORG", "J8-P4"),
	4: ("Sweeper Target Reset", "1 BANK RESET", "coil", "27-1500 / 090-5004-00B", *_HV, "BRN-YEL", "J8-P5"),
	5: ("Sweeper Target Trip", "1 BANK TRIP", "coil", _TRIP, *_HV, "BRN-GRN", "J8-P6"),
	6: ("Drop Target Bank Trip", "3 BANK TRIP", "coil", _TRIP, *_HV, "BRN-BLU", "J8-P7"),
	7: ("Rocket Up-Kicker", "ROCKET VUK", "coil", _STRONG + "T", *_HV, "BRN-VIO", "J8-P8"),
	8: ("Kiosk Scoop Kicker", "KIOSK SCOOP", "coil", "23-800 / 090-5001-00T", *_HV, "BRN-GRY", "J8-P9"),
	9: ("Left Bumper", "LEFT BUMPER", "coil", _BUMPER_COIL, *_HV, "BLU-BRN", "J9-P1"),
	10: ("Right Bumper", "RIGHT BUMPER", "coil", _BUMPER_COIL, *_HV, "BLU-RED", "J9-P2"),
	11: ("Bottom Bumper", "BOTTOM BUMPER", "coil", _BUMPER_COIL, *_HV, "BLU-ORG", "J9-P4"),
	12: ("Drop Target Bank Reset", "3 BANK RESET", "coil", _STRONG + "B", *_HV, "BLU-YEL", "J9-P5"),
	13: ("Upper Left Mini-Flipper", "TOP LEFT MINI-FLIPPER", "coil", "25-1400 / 090-5067-00T", "GRY-YEL / RED-YEL", "J10-P1/2", 50, "BLU-GRN", "J9-P6"),
	14: ("Upper Right Flipper", "TOP RIGHT FLIPPER", "coil", "25-1600 / 090-5068-00T", "BLU-YEL / RED-YEL", "J10-P1/2", 50, "BLU-BLK", "J9-P7"),
	15: ("Left Flipper", "LEFT FLIPPER (50v RED/YEL)", "coil", "22-1080 / 090-5032-00T", "GRY-YEL / RED-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8"),
	16: ("Right Flipper", "RIGHT FLIPPER (50v RED/YEL)", "coil", "22-1080 / 090-5032-00T", "BLU-YEL / RED-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9"),
	17: ("Left Slingshot", "LEFT SLINGSHOT", "coil", "23-800 / 090-5001-00T", *_LV, "VIO-BRN", "J7-P2"),
	18: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", "23-800 / 090-5001-00T", *_LV, "VIO-RED", "J7-P3"),
	19: ("Ghost Release Trip", "GHOST RELEASE TRIP", "coil", _TRIP, *_LV, "VIO-ORG", "J7-P4"),
	20: ("Up Post (Ball Deflector)", "UP POST (BALL DEFLECTOR)", "coil", _BUMPER_COIL, *_LV, "VIO-YEL", "J7-P6"),
	21: ("Lockup Flasher", "FLASH: LOCKUP", "flasher", _WEDGE, *_FLASH, "VIO-GRN", "J7-P7"),
	22: ("Shooter Flasher", "FLASH: SHOOTER", "flasher", _WEDGE, *_FLASH, "VIO-BLU", "J7-P8"),
	23: ("Kiosk Flasher", "FLASH: KIOSK", "flasher", _BAYONET, *_FLASH, "VIO-BLK", "J7-P9"),
	24: ("Optional Coin Meter", "OPTIONAL COIN METER", "coil", "Meter 5v / 091-5000-00", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	25: ("Left Ramp Diverter", "LEFT DIVERTER", "coil", "32-1800 / 090-5031-00", *_LV, "BLK-BRN", "J6-P1"),
	26: ("Right Ramp Diverter", "RIGHT DIVERTER", "coil", "32-1800 / 090-5031-00", *_LV, "BLK-RED", "J6-P2"),
	27: ("Bumpers Flasher", "FLASH: BUMPERS", "flasher", _BAYONET, *_FLASH, "BLK-ORG", "J6-P3"),
	28: ("Dummy (Troll Shake)", "DUMMY", "coil", "23-800 / 090-5001-00T", *_LV, "BLK-YEL", "J6-P4"),
	29: ("Sign Right Flasher", "FLASH: SIGN RIGHT", "flasher", "#906 Bulb / 165-5000-89", *_FLASH, "BLK-GRN", "J6-P5"),
	30: ("Sign Middle Flasher", "FLASH: SIGN MIDDLE", "flasher", "#906 Bulb / 165-5000-89", *_FLASH, "BLK-BLU", "J6-P6"),
	31: ("Sign Left Flasher", "FLASH: SIGN LEFT", "flasher", "#906 Bulb / 165-5000-89", *_FLASH, "BLK-VIO", "J6-P7"),
	32: ("Middle Left Flasher", "FLASH: MIDDLE LEFT", "flasher", _BAYONET, *_FLASH, "BLK-GRY", "J6-P8"),
}
PUBLIC_BINDING = {15: 48, 16: 46}
SIGN_FLASHERS = (29, 30, 31)
# public address -> (label, printed name, coil cell, control wire, control connection, expander input, part of the assembly)
AUX_OUTPUTS = {
	33: ("Left Outlane Ball Deflector (UK)", "AUX 1: LEFT UP/DOWN POST", _BUMPER_COIL, "WHT", "CN2-P5", "J3-P9", "500-5788-02"),
	34: ("Center Up/Down Post (UK)", "AUX 2: CENTER UP/DOWN POST", "23-1100 / 090-5030-00T", "RED", "CN2-P4", "J3-P10", "500-6293-00"),
	35: ("Right Outlane Ball Deflector (UK)", "AUX 3: RIGHT UP/DOWN POST", _BUMPER_COIL, "ORG", "CN2-P3", "J3-P11", "500-5788-02"),
}
SOLENOID_SCRIPT = {
	1: "SolRelease (JP lines 347, 373-378; VPW 992)", 2: "JP plungerIM autofire (line 348), VPW Auto_Plunger (line 993)", 3: "JP bsLock.SolOut, which lets both balls out at once (KickBalls 2, lines 116, 349), VPW BallLock (line 994)",
	4: "JP dtSweeper.SolDropUp (line 350), VPW SolDTSweeperUp (line 995)", 5: "JP dtSweeper.SolHit 1 (line 351), VPW SolDTSweeperDown (line 996)", 6: "JP dtDrop.SolHit 2 (line 352), VPW SolDTDropDown (lines 997, 1315-1319); both drop target 31 alone",
	7: "JP bsRocket.SolOut (line 353), VPW Rocket (line 998)", 8: "JP bsScoop.SolOut (line 354), VPW KioskScoop (line 999)",
	**{n: "not bound; the bumper object acts by itself" for n in (9, 10, 11)}, **{n: "not bound; the slingshot wall acts by itself" for n in (17, 18)},
	12: "JP dtDrop.SolDropUp (line 355), VPW SolDTDropUp (line 1000)",
	13: "not bound: JP moves the mini flipper with the lower left one (lines 427-452), VPW with core.vbs's upper left constant (line 1363), table defects", 14: "not bound: JP moves the upper flipper with the lower right one (lines 427-452), VPW with core.vbs's upper right constant (line 1362), table defects",
	15: "sLLFlipper (JP lines 427-452, VPW 1361)", 16: "sLRFlipper (JP lines 427-452, VPW 1360)",
	19: "SolGhost lowers the ghost and sets 36 (JP lines 356, 386-392; VPW 1001)", 20: "the post's wall rises while it is on (JP line 357, VPW SolPost, line 1002)",
	**{n: f"SetLamp {100 + n} (JP line {line}), VPW SolModCallback (lines 1128-1135)" for n, line in ((21, 362), (22, 363), (23, 364), (27, 365), (29, 367), (30, 368), (31, 369), (32, 370))},
	25: "SolLock closes gate Diverter_left (JP line 358, VPW 1003)", 26: "SolDiverterRight closes gate Diverter_right (JP line 359, VPW 1004)", 28: "DummyAnim (JP line 366, VPW 1005)",
}
SOLENOID_NOTES = {
	1: "Lifts the ball at opto 14 into the shooter lane.",
	2: "An arm that strikes the ball resting in the shooter lane. A manual plunger is fitted too.",
	3: "A laser-kick assembly above the playfield at the front end of the lockup lane.",
	4: "Raises the sweeper target, the Maintenance Man in front of the right orbit lane.",
	5: "Drops the sweeper target without a hit, which opens the lane behind it.",
	6: "A mini coil behind the middle target. It drops that target alone, without a hit, which opens a way to the Rocket. The ROM does so about 2.6 s after the reset at the start of a game.",
	7: "Lifts the ball through the lift tube onto the yellow wire ramp. By the coil chart's footnote early games without a wire gate have a 26-1200 coil here.",
	8: "Throws the ball out of the scoop.",
	12: "Raises all three targets.",
	13: "A mini flipper at the left side above the slingshot. Its own transistor, one winding, no end-of-stroke switch; the ROM drives it together with the lower left flipper from public 84. PinMAME publishes it as a plain solenoid, not in the flipper block 45-48.",
	14: "Its own transistor and its own cabinet contact (public 88), one winding, no end-of-stroke switch. PinMAME publishes it as a plain solenoid, not in the flipper block 45-48.",
	19: "A mini coil that pulls the latch and lets the ghost gate drop in front of the centre ramp. A ball pushes the gate back up into the latch; no coil does.",
	20: "A post in the top arch's left end. Energized it rises and stops a ball in the orbit; its spring pulls it below the playfield.",
	21: "One bulb under the clear dome at the left ramp's front end, over the lockup lane.",
	22: "One bulb under the clear dome at the shooter lane.",
	23: "One bulb below the insert at the kiosk scoop.",
	24: "Fitted only with the optional coin meter; the ROM pulses it on every coin. Page 35 of the scan (printed page 21) prints its supply as J16-P8, the coil chart and the cabinet wiring page as J16-P7.",
	25: "Energized, the flap turns the ball to the left return lane; at rest the ball runs straight on into the lockup lane.",
	26: "Energized, the flap turns the ball onto the red wire ramp; at rest the ball runs straight on into the shooter lane.",
	27: "One bulb below the insert 5000 WHEN FLASHING between the bumpers. Lamp 79 lights the same insert from a second socket.",
	28: "Shakes the troll in its tank up and down.",
	29: "One bulb under the red dome on the ramp enter sign.", 30: "One bulb under the yellow dome on the ramp enter sign.", 31: "One bulb under the clear dome on the ramp enter sign.",
	32: "One bulb below the insert left of the mini flipper's lane.",
}


def switch_id(address: int) -> str:
	return f"switch.{address}-{slug(SWITCHES[address][0])}" if address in SWITCHES else f"switch.{address}-not-used"


def dedicated_id(address: int) -> str:
	return f"switch.{f'n{-address}' if address < 0 else address}-{slug(DEDICATED[address][0])}"


def q_id(number: int) -> str:
	return f"device.q{number}-{slug(Q_OUTPUTS[number][0])}"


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
		shown = "the ROM's Switch Test shows no name for it" if address == 55 else "the ROM's Switch Test shows it so"
		return _device(
			switch_id(address), f"Not Used Matrix Position {address}", "switch", SWITCH_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
			f"The switch matrix grid prints this cell NOT USED, {shown} and the location drawing has no such number.",
			normally_closed=False, pulse=False, spatial=not_applicable("unused", MANUAL_SOURCE), **common,
		)
	label, printed, mounting, part, switch_type, availability, roles, pulse = SWITCHES[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type}
	if re.fullmatch(r"\d{3}-\d{4}-\d{2}", part):
		physical["assembly_part_number" if part.startswith(("500-", "515-")) else "part_number"] = part
	notes = f'Matrix column {column + 1}, row {row + 1}. Printed "{printed}", {mounting}, part {part}. The ROM\'s Switch Test shows this name and these wires.'
	if address in DOTS_SWITCHES:
		notes += " Its diode is on a terminal strip."
	if address in (59, 62):
		physical["quantity"] = 2
		notes += " Two blade switches in parallel."
	if address in (14, 15):
		notes += (
			" One of two beams on the dual opto boards; public 1 is a blocked beam, which the board reports as a closed contact, so the input is normally open. "
			"The parts page prints the boards as 520-5173-00 and 520-5174-00."
		)
	if address == 15:
		notes += " It sees a second ball stacked above the up-kicker position. Held at 1 with a full trough, the ROM kept firing the trough up-kicker (1); at 0 it stayed quiet."
	if address in SWITCH_NOTES:
		notes += f" {SWITCH_NOTES[address]}"
	if address in SWITCH_SCRIPT:
		notes += f" Table scripts: {SWITCH_SCRIPT[address]}."
		refs += (JP_SCRIPT, VPW_SCRIPT)
	if address in GAMEPLAY_RESPONSE:
		notes += f" In the harness runs {GAMEPLAY_RESPONSE[address]}."
	if address in (4, 5, 6, 54, 56):
		refs += (VPM_LIBRARY_SOURCE,)
	extra: dict[str, Any] = {"normally_closed": False, "pulse": pulse, **common}
	if roles:
		extra["roles"] = list(roles)
	if address in (11, 12, 13, 14, 36):
		extra["initial_active"] = True
	if any(role.startswith("cabinet.") for role in roles):
		physical["location"] = "coin door" if "Coin Door" in mounting else "cabinet"
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	return _device(switch_id(address), label, "switch", SWITCH_GROUP, address, availability, refs, notes, physical=physical, **extra)


def _dedicated(address: int) -> dict[str, Any]:
	label, printed, wire, connector, location, roles, switch_type, normally_closed, printed_input = DEDICATED[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type, "location": location}
	extra: dict[str, Any] = {"normally_closed": normally_closed, "pulse": False, "roles": list(roles)}
	wiring = {"board": f"{CPU_BOARD} dedicated-switch input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "J16-P11 (I/O power driver board)" if address in (81, 83) else "CN7-P10", "return_component": "U206"}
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
			f" On the lower {side} flipper; the upper flippers have none. The physical contact rests closed and opens about 1/16\" when the flipper is energized; if a ball forces the bat back, the CPU "
			f"repeats the 40 ms pulse. Hosts should not drive this address: FLIP_SOL(FLIP_L) makes PinMAME overwrite public {address} from flipper "
			f"output {output}, publishing 1 while the bat is up. The switch grid prints CN6-P1/-P11 as the common ground of the dedicated inputs; the flipper circuit page draws this switch's black wire to J16-P11."
		)
	elif address in (82, 84):
		other = "45 and 46, the lower right flipper" if address == 82 else "47 and 48, the lower left flipper, and 13, the upper left one"
		notes += f" Public 1 is a pressed button. In the harness runs holding it during a game drove public {other}."
		refs += (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)
		if address == 82:
			notes += " This is the half-way contact of the double-stacked right button; the full press also closes public 88."
	elif address == 88:
		notes += (
			" The full-press contact of the double-stacked right button. Public 88 at 1 fires only the upper right flipper (14), and 82 alone never does. "
			"sega.vbs has no constant for 88 and maps its staged right key to 81, so a table must write 88 itself."
		)
		refs += (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)
	else:
		notes += " Public 1 is a pressed button. The service-test runs navigated the Portals menu with it."
		refs += (RUNTIME_SOURCE,)
	if address not in (81, 83):
		if address in (82, 84, 88):
			notes += " The cabinet wiring page returns the button to CN7-P10; the flipper circuit page draws all flipper switches to J16-P11. Both are ground."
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
	items.append(_dedicated(88))
	items += [_device(
		f"switch.dip-{number}", f"Country Selector DIP Bit {number}" if number <= 5 else f"Unused DIP Bit {number}", "dip_switch", DIP_GROUP, number,
		"used" if number <= 5 else "unused", (CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE),
		"Part of the country code; sega.vbs lists the values, USA being 0x00." if number <= 5 else "Above the country selector's bits; nothing reads it.",
		aliases=(("pinmame.dip", str(number)),), physical={"switch_type": "dip", "location": CPU_BOARD}, spatial=not_applicable("dip_switch", CORE_SOURCE),
	) for number in range(1, 9)]
	return items


# --- Outputs -----------------------------------------------------------------------------------------
def _q_output(number: int) -> dict[str, Any]:
	label, printed, kind, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	address = PUBLIC_BINDING.get(number, number)
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {} if number in SIGN_FLASHERS else {"part_number": part.split(" / ")[-1]}
	if kind == "flasher":
		physical["quantity"] = 1
	notes = f'Coil chart row #{number} "{printed}", {part}. Step {number} of the ROM\'s Single Coil Test fires public {address}'
	notes += f" under the name {runtime_coil_name(number)}." if runtime_coil_name(number) != printed else " under this name."
	if number in SOLENOID_NOTES:
		notes += f" {SOLENOID_NOTES[number]}"
	if number in SIGN_FLASHERS:
		notes += (
			" The chart names a #906 wedge bulb but gives the part number of the #89 bayonet bulb. The backbox wiring page draws #906 bulbs, while the bulb table on PDF pages 92-94 counts two #906, which are flashers 21 and 22, "
			"and three #89, which are 23, 27 and 32. The bulb type stays open; PinMAME's modulated output treats the lamp as a #89."
		)
	if number in PUBLIC_BINDING:
		side = "left" if number == 15 else "right"
		notes += (
			f" se.c masks Q{number} off public {number} and publishes it as the lower {side} flipper: public {address} is the coil to bind and "
			f"{address - 1} is its drive state, not a second winding. The CPU applies 40 ms, then 1 ms every 12 ms while the button is held."
		)
	if number in SOLENOID_SCRIPT:
		notes += f" Table scripts: {SOLENOID_SCRIPT[number]}."
		refs += (JP_SCRIPT, VPW_SCRIPT)
	extra: dict[str, Any] = {}
	if number == 24:
		extra = {"roles": ["cabinet.coin-meter"], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)}
		physical["location"] = "cabinet"
	return _device(
		q_id(number), label, kind, SOLENOID_GROUP, address, "optional" if number == 24 else "used", refs, notes, physical=physical,
		aliases=(("pinmame.solenoid", str(address)), ("manual.address", f"Q{number}")),
		wiring={
			"board": IO_BOARD, "driver_transistor": f"Q{number}", "control_wire": control_wire, "control_connection": control_connection, "power_wire": power_wire,
			"power_connection": power_connection, "nominal_voltage_v": voltage, "voltage_type": "dc",
		}, **extra,
	)


def runtime_coil_name(number: int) -> str:
	"""The name that the ROM's Single Coil Test shows, where its wording differs from the coil chart's."""
	return {20: "UP POST", 25: "LEFT RAMP DIVERTER", 26: "RIGHT RAMP DIVERTER"}.get(number, Q_OUTPUTS[number][1])


AUX_NOTES = {
	33: "Raises a post in the left outlane while energized. By the cabinet wiring page the left Post Save button (1) operates it.",
	34: "Raises a post between the lower flippers while energized. By the cabinet wiring page both Post Save buttons together operate it.",
	35: "Raises a post in the right outlane while energized. By the cabinet wiring page the right Post Save button (8) operates it.",
}


def _aux_output(address: int) -> dict[str, Any]:
	label, printed, part, control_wire, control_connection, expander_input, assembly = AUX_OUTPUTS[address]
	return _device(
		aux_id(address), label, "coil", SOLENOID_GROUP, address, "optional", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, ROM_SOURCE),
		f'Coil chart row "{printed}", {part}, for UK games only, with the solenoid expander board 520-5192-00 at I/O board output {expander_input}. The coil chart and the backbox wiring page number the three pins of J3 10 to 12, the expander page 9 to 11. '
		f"{AUX_NOTES[address]} Public {address} does not show the coil's state. se.c latches public 33-35 from the three strobe lines that the board 520-5192-00 uses, but the coil routine of ROM 7.02 sends the post coils to the "
		f"auxiliary output latch of the older driver board 520-5068-00. In the runs 33-35 therefore idled at 1 from the start, with dips to 0 of less than 0.05 s, and step {address} of the Single Coil Test showed this coil's name without a matching change. "
		"A recreation of a UK game must raise the posts from the buttons itself and must not bind them to 33-35. Table scripts: neither has the posts.",
		aliases=(("pinmame.solenoid", str(address)), ("manual.address", f"AUX {address - 32}")), physical={"part_number": part.split(" / ")[-1], "assembly_part_number": assembly},
		wiring={
			"board": "Solenoid Expander board 520-5192-00", "driver_transistor": f"Q{address - 32}", "control_wire": control_wire, "control_connection": control_connection,
			"power_wire": "BRN", "power_connection": "J7-P1", "nominal_voltage_v": 20, "voltage_type": "dc",
		},
	)


def _virtual(address: int, name: str, label: str, availability: str, notes: str, *refs: str) -> dict[str, Any]:
	return _device(
		f"virtual.{address}-{name}", label, "virtual", SOLENOID_GROUP, address, availability, (CORE_SOURCE, CONTROLLER_SOURCE, *refs), notes,
		aliases=(("pinmame.solenoid", str(address)),), spatial=not_applicable("virtual", CORE_SOURCE),
	)


def solenoid_outputs() -> list[dict[str, Any]]:
	items = [_q_output(number) for number in Q_OUTPUTS] + [_aux_output(address) for address in AUX_OUTPUTS]
	items.append(_virtual(15, "game-on", "Game-On State (Fast Flip)", "used", (
		"PinMAME's own state, not transistor Q15: se.c sets it while the ROM's flipper-enable byte is non-zero. It rises when a game starts and falls on "
		"tilt. Only the five drivers of version 7.02, rctycn and its language sets, publish it; the run of rct400 never raised it."
	), VPM_LIBRARY_SOURCE, RUNTIME_SOURCE, RUNTIME_400_SOURCE))
	items.append(_virtual(16, "remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "unused", "se.c moves transistor Q16 to 45/46 and nothing else drives 16."))
	for address, side, number in ((45, "Right", 16), (47, "Left", 15)):
		items.append(_virtual(address, f"{side.lower()}-flipper-drive-state", f"{side} Flipper Drive State", "used", (
			f"The accumulated drive of transistor Q{number}. It rises and falls with public {address + 1}, where the one lower {side.lower()} flipper coil is bound."
		), RUNTIME_SOURCE))
	for address in (36, *range(37, 45), 49, 50):
		items.append(_virtual(address, "reserved", f"Reserved Address {address}", "unused", (
			"The expander latch has three outputs, 33-35; nothing drives 36." if address == 36 else "PinMAME's simulated ball shooter; this machine's auto launch is public 2." if address == 49
			else "Nothing in se.c drives this address for these drivers."
		)))
	return sorted(items, key=lambda item: item["binding"]["device"])


# --- Lamp data ---------------------------------------------------------------------------------------
# address -> (label, printed name)
LAMPS: dict[int, tuple[str, str]] = {
	**{n: (f"{n + 1}X Bonus", f"{n + 1}X BONUS") for n in range(1, 5)}, 5: ("5X+ Lite Extra Ball", "5X+ LITE EXTRA"), 6: ("Dunk the Dummy", "DUNK THE DUMMY"), 7: ("Spin and Bump", "SPIN AND BUMP"),
	8: ("Right Outlane", "RIGHT OUTLANE"), 9: ("Left Outlane", "LEFT OUTLANE"), 10: ("Super Dunk", "SUPER DUNK"), 11: ("Power Ride", "POWER RIDE"), 12: ("Toss Your Cookies", "TOSS YOUR COOKIES"),
	13: ("Dancing Digits", "DANCING DIGITS"), 14: ("Lock 1", "LOCK 1"), 15: ("Multiball", "MULTIBALL"), 16: ("Lock 2", "LOCK 2"), 17: ("Lite Map", "LITE MAP"), 18: ("Wheel Jackpot", "WHEEL JACKPOT"),
	19: ("2X Spin", "2X SPIN"), 20: ("Wheel Red", "WHEEL RED"), 21: ("Wheel Yellow", "WHEEL YELLOW"), 22: ("Wheel Green", "WHEEL GREEN"), 23: ("Shoot Again", "SHOOT AGAIN"), 24: ("Map", "MAP"),
	25: ("Mystery Snack Stand", 'SNACK STAND "?"'), 26: ("Fries Stand", "FRIES STAND"), 27: ("Cotton Candy", "COTTON CANDY"), 28: ("Burger Stand", "BURGER STAND"), 29: ("Drink Stand", "DRINK STAND"),
	30: ("EAT E", "( E ) AT"), 31: ("EAT A", "E ( A ) T"), 32: ("EAT T", "EA ( T )"), 33: ("Lite Spin", "LITE SPIN"), 34: ("Chicago Loop Lock", "CHICAGO LOOP LOCK"),
	35: ("Chicago Loop Jackpot", "CHICAGO LOOP JACKPOT"), 36: ("Chicago Loop Power Ride", "LOOP POWER RIDE"), 37: ("Chicago Loop Green", "CHICAGO LOOP GREEN"), 38: ("Chicago Loop Yellow", "CHICAGO LOOP YELLOW"),
	39: ("Chicago Loop Red", "CHICAGO LOOP RED"), 40: ("Park Tycoon", "PARK TYCOON"), 41: ("Extra Ball", "EXTRA BALL"), 42: ("Flying Turns Jackpot", "FLYING_TURNS JACKPOT"), 43: ("Multiball Start", "MULTIBALL START"),
	44: ("Flying Turns Green", "FLYING TURNS GREEN"), 45: ("Flying Turns Yellow", "FLYING TURNS YELLOW"), 46: ("Flying Turns Red", "FLYING TURNS RED"), 47: ("Puke", "PUKE"), 48: ("Start Fun", "START FUN"),
	49: ("Lite Fun", "LITE FUN"), 50: ("Ghost Jackpot", "GHOST JACKPOT"), 51: ("Ghost Power Ride", "GHOST POWER RIDE"), 52: ("Super Jackpot", "SUPER JACKPOT"), 53: ("Ghost Green", "GHOST GREEN"),
	54: ("Ghost Yellow", "GHOST YELLOW"), 55: ("Ghost Red", "GHOST RED"), 56: ("Ghost Stand-Up", "GHOST STANDUP"), 57: ("Left Bumper", "LEFT BUMPER"), 58: ("Right Bumper", "RIGHT BUMPER"), 59: ("Bottom Bumper", "BOTTOM BUMPER"),
	60: ("Add Ride", "ADD RIDE"), 61: ("R&D R", "( R ) & D"), 62: ("R&D &", "R ( & ) D"), 63: ("R&D D", "R & ( D )"), 64: ("Start Button", "START BUTTON"),
	**{64 + n: (f"Back Panel {n}", f"BACK PANEL {n}" + (" (LEFT)" if n == 1 else "")) for n in range(1, 6)},
	70: ("Left Top Lane A", "LEFT TOP LANE ( A )"), 71: ("Middle Top Lane B", "MIDDLE TOP LANE ( B )"), 72: ("Right Top Lane C", "RIGHT TOP LANE ( C )"),
	**{67 + n: (f"Back Panel {n}", f"BACK PANEL {n}" + (" (RIGHT)" if n == 10 else "")) for n in range(6, 11)},
	78: ("Troll", "TROLL LIT X2"), 79: ("5000 When Flashing", "5000 W/FLASHING"), 80: ("Tournament Button", "TOURNAMENT BUTTON"),
}
DOTS_LAMPS = (57, 58, 59)
PANEL_LAMPS = (*range(65, 70), *range(73, 78))
MINIATURE_LAMPS = (44, 45, 46, 48, 60, *PANEL_LAMPS, 78, 79)
CABINET_LAMPS = {64: "used", 80: "optional"}
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U17"), ("YEL-RED", "J13-P8", "U16"), ("YEL-ORG", "J13-P7", "U15"), ("YEL-BLK", "J13-P6", "U14"), ("YEL-GRN", "J13-P5", "U13"), ("YEL-BLU", "J13-P4", "U12"), ("YEL-VIO", "J13-P3", "U11"), ("YEL-GRY", "J13-P1", "U10")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), ("RED", "J12-P11")]
LAMP_NOTES = {
	**{n: "Bulb in the bumper's body under its cap." for n in DOTS_LAMPS},
	**{n: "One of the ten bulbs of the back panel's light board 500-6413-78, numbered from left to right. That board has four red, three yellow and three clear #44 bulbs; the page does not say which stands where." for n in PANEL_LAMPS},
	48: "Bulb of the START FUN field on the ramp enter sign.", 64: "In the start button on the front of the cabinet.",
	78: "Two bulbs under the troll's head.", 79: "A socket of its own beside the socket of flasher 27; both light the same insert between the bumpers.",
	80: "In the tournament button, fitted only with the optional tournament kit.",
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
		miniature = address in MINIATURE_LAMPS
		physical: dict[str, Any] = {} if address in PANEL_LAMPS else {"part_number": "165-5000-44" if miniature else "165-5002-00"}
		if address == 78:
			physical["quantity"] = 2
		notes = f'Matrix row {row + 1}, column {column + 1}. Printed "{printed}", #{"44" if miniature else "555"} Bulb. The ROM\'s Single Lamp Test shows this name and lights it.'
		if address in DOTS_LAMPS:
			notes += " Its diode is on a terminal strip."
		if address in LAMP_NOTES:
			notes += f" {LAMP_NOTES[address]}"
		line = "723-726" if address == 78 else str(address + (648 if address > 78 else 645))
		refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, JP_SCRIPT, VPW_SCRIPT)
		notes += f" Table scripts: JP UpdateLamps (line{'s' if address == 78 else ''} {line})" + (", VPW none." if address == 80 else f", VPW vpmMapLights, light L{address} (line 404).")
		extra: dict[str, Any] = {}
		if address in CABINET_LAMPS:
			physical["location"] = "cabinet"
			extra["roles"] = ["cabinet.start" if address == 64 else "cabinet.tournament"]
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
		items.append(_device(
			lamp_id(address), label, "lamp", LAMP_GROUP, address, CABINET_LAMPS.get(address, "used"), refs, notes, physical=physical, aliases=(("pinmame.lamp", str(address)), ("manual.address", str(address))),
			wiring={
				"board": f"{IO_BOARD} lamp matrix", "drive_wire": drive_wire, "drive_connection": drive_connection, "return_wire": return_wire, "return_connection": return_connection,
				"return_component": f"column driver {driver}; row transistor Q{33 + row}",
			}, **extra,
		))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, JP_SCRIPT, VPW_SCRIPT),
		"One relay, driven by transistor Q200, switches 5.7v AC to four fused circuits, so all of them follow public 0 together: B (F24) nine bulbs at the upper right and over the left ramp, Y (F25) six at the lower right and in "
		"a top lane, G (F26) three at the top lanes and two in the coin door (one in European doors), V (F27) eight at the left and over the ramp enter sign. The page's footnote allows quantities to change in production, and the cabinet "
		"wiring page prints the coin-door supply as 6.3V AC. PinMAME publishes 9 for on and 0 for off; the light went off on tilt. Table scripts: GIUpdate switches all G.I. lights together (JP lines 171-177, VPW lines 1269-1292).",
		aliases=(("pinmame.gi", "0"),), physical={"location": "playfield and coin door", "quantity": 28},
		wiring={"board": f"{IO_BOARD} G.I. relay", "driver_transistor": "Q200", "power_wire": "YEL / YEL-WHT", "power_connection": "J14-P1 to P6", "nominal_voltage_v": 5.7, "voltage_type": "ac"},
	)]


def displays() -> list[dict[str, Any]]:
	return [
		{
			"id": "display.dmd", "label": "Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32, "physical_location": "cabinet_or_service",
			"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE), "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE),
		},
		{
			"id": "display.ramp-enter-sign", "label": "Ramp Enter Sign Display (three 5x7 dot blocks on their sides, 21x5)", "kind": "dmd", "controller_index": 1, "width": 21, "height": 5, "physical_location": "playfield",
			"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, VPW_SCRIPT),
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


def mechanisms() -> list[dict[str, Any]]:
	manual_run = (MANUAL_SOURCE, RUNTIME_SOURCE)
	tables = (MANUAL_SOURCE, *SCRIPT_SOURCES.values(), *TABLE_SOURCES.values())
	run = (*tables, RUNTIME_SOURCE)
	s, q, d = switch_id, q_id, dedicated_id
	return [
		_mechanism("trough", "Four-ball trough", "kicker", [q(1)], [s(11), s(12), s(13), s(14), s(15)],
			"Drained balls roll into the trough and rest on roller switches 11, 12 and 13 and in front of opto 14, the up-kicker position. Four balls close 11-14. Q1 lifts the ball at 14 into the "
			"shooter lane and the others roll down one place, so 11 opens first. Opto 15 is above the up-kicker and sees a ball stacked on another; with 15 held at 1 and a full trough the ROM kept repeating Q1.", manual_run, "500-6318-14"),
		_mechanism("shooter", "Ball shooter and auto launch", "kicker", [q(2)], [s(16), s(37)],
			"The served ball rests on switch 16. The player pulls the plunger or the ROM fires the arm of Q2. The ball runs up the right orbit over 37 into the top arch. When 16 opened, the ROM raised the up post (20) within 0.1 s. "
			"A short plunge falls into the kiosk hole at the right edge instead.", run, "500-6146-00-04"),
		_mechanism("up-post", "Top arch, up post and top lanes", "diverter", [q(20)], [s(37), s(24), s(25), s(26), s(27)],
			"The outer loop runs up the right side over 37, along the top arch and down the left side through gate 24, or the other way. Energized by Q20, a post rises at the arch's left end and stops a ball that comes from the right, which then falls "
			"into the top lanes A, B and C (25-27) and on to the bumpers. At rest its spring keeps the post below the board and the ball runs on into the left orbit. In the runs the ROM held the post up from the launch until about 1.7 s after 25.", run, "500-6433-00"),
		_mechanism("chicago-loop", "Left ramp, The Chicago Loop, with left diverter", "diverter", [q(25)], [s(23), s(58)],
			"A metal loop ramp leads the ball through gate 23 to the left edge, where the left plastic ramp takes it to the front. At the ramp's front end diverter Q25 chooses: energized, its flap stands across the lane and turns the ball down into the left return lane (58); "
			"at rest the ball runs straight on and drops into the lockup lane. In the runs the ROM energized Q25 0.1 to 0.2 s after 23 while the lock was dark, for about 10 s unless the ball closed 58 before. With the lock lit, which lamps 14 and 34 show by flashing, and no ball locked, 23 left it at rest. With a ball in the lockup, 23 counted as BALL 2 LOCKED, but the ROM energized Q25, so that ball came back into play.", run, "515-7288-00"),
		_mechanism("lockup", "Lockup lane", "kicker", [q(3)], [s(42), s(43)],
			"The outermost lane at the left side has places for two balls in a row, the front one on 43 against the kicker, the rear one on 42. The Chicago Loop with its diverter at rest and the Rocket's yellow wire ramp both end here. Q3 throws a ball rearward up the lane. "
			"In the runs the ROM kept one ball there. A ball on 43 with the lock lit was locked and the ROM served another from the trough. When the next ball went up the Rocket (7), the ROM fired Q3 about 2 s later and so threw the locked ball out before the other one arrived. The right ramp (35) then started multiball: "
			"Q3 fired 11 s later and Q1 served a third ball. With 42 and 43 both closed the ROM started multiball too and fired Q3 once for each ball. In the Switch Test, with no game on, it fired Q3 about every 0.7 s while 42 or 43 was closed.", run, "500-5862-02"),
		_mechanism("ghost-gate", "Ghost latching gate", "gate", [q(19)], [s(40), s(36)],
			"A ghost on a gate hangs in front of the centre ramp, The Flying Ghosts. Up, a latch holds it out of the way and 36 is open. Q19 pulls the latch and the gate drops in front of the ramp's entrance, which closes 36. A ball that hits the ghost pushes it up "
			"again until the latch catches it and 36 opens. In the runs every hit on the narrow target 40 fired Q19, and the second opening of 36 started Boo Time. During Boo Time the ROM also fired Q19 about 0.4 s after the centre ramp had been made (34). Both retained tables start with the ghost down and 36 at 1.", run, "500-6590-00",
			[{"id": "position.up", "label": "Up, latched", "sensors": [], "description": "36 is open; the ramp is free."}, {"id": "position.down", "label": "Down", "sensors": [s(36)], "description": "36 is closed; the ghost hangs in front of the ramp."}]),
		_mechanism("flying-ghosts", "Centre ramp, The Flying Ghosts", "other", [], [s(34), s(33)],
			"The ramp starts behind the ghost gate, bends at the rear through gate 34 and leads to the front past the troll into the blue wire ramp, which ends at the right return lane. A second run of the same plastic leaves the bend to the left. It follows the rear edge through gate 33 "
			"and joins the left ramp. No coil and no gate separates the two; the ball's speed decides, and no retained source says which balls take the second run.", run),
		_mechanism("flying-turns", "Right ramp, The Flying Turns, with right diverter", "diverter", [q(26)], [s(35)],
			"The ramp starts beside the ghost target, bends at the rear right through gate 35 and comes to diverter Q26. Energized, the flap turns the ball onto the red wire ramp, which crosses to the left side; at rest the ball runs straight on into the shooter lane. "
			"In the runs the ROM energized Q26 about 0.1 s after 35 for 3 s. After BALL 2 LOCKED this shot started multiball, and the ROM left Q26 at rest.", run, "515-6595-01"),
		_mechanism("sweeper-target", "Sweeper target (Maintenance Man)", "drop_target_bank", [q(4), q(5)], [s(39), s(38)],
			"One drop target in front of the right orbit lane, a man with a broom. A hit drops it and closes 39; Q4 raises it again, and Q5 can drop it without a hit. Opto 38 looks across the lane behind the target and sees a ball that passes over the fallen target or comes round the orbit. "
			"In the runs the ROM fired Q4 about 1.7 s after 39 had closed, whatever 38 did. A ball that comes round the orbit and strikes the standing target from behind, the \"Maintenance Man in the back of the head\" of the instruction card, closes 38 alone. In the run that started the lit FUN mode, and the ROM then dropped the target with Q5.", run, "500-6440-01"),
		_mechanism("drop-target-bank", "Three-bank drop targets", "drop_target_bank", [q(12), q(6)], [s(30), s(31), s(32)],
			"Three targets in front of the Rocket's up-kicker, each with its own switch, closed while down. Q12 raises all three. The one mini coil Q6 sits behind the middle target and drops that one alone. At the start of a game the ROM raised the bank and dropped the middle target about 2.6 s later, so a ball can enter the "
			"Rocket through the gap.", run, "500-6577-13-78"),
		_mechanism("rocket", "Rocket up-kicker, lift tube and yellow wire ramp", "kicker", [q(7)], [s(52)],
			"A ball that gets past the three-bank rests on 52 and Q7 throws it up through the lift tube. The yellow wire ramp carries it down the right side and across the apron into the lockup lane.", run, "500-6290-11"),
		_mechanism("troll", "Troll (the dummy)", "toy", [q(28)], [s(28), s(29)],
			"A troll in a water tank stands beside the centre ramp. Coil Q28 shakes it up and down; a hit on the blue target 28 or the red target 29 in front of it made the ROM do so for about 0.9 s. Lamp 78 lights the troll with two bulbs.", run, "500-6586-00"),
		_mechanism("wheel", "Scrambled Eggs wheel", "toy", [], [s(20)],
			"A free-spinning disc in the playfield's left half, turned only by balls that roll over it. A black toothed disc with 12 teeth on its shaft runs through the U-shaped opto 20, which gives 12 pulses a turn. No motor and no brake.", (*run,), "500-6568-00"),
		_mechanism("kiosk-scoop", "Kiosk hole, tunnel and scoop", "kicker", [q(8)], [s(48), s(47)],
			"Two ways lead into the scoop at the right: its own mouth, and the hole at the right edge above it, which a short plunge reaches. A ball in that hole drops into the plastic trough under the board, passes 48 and rolls on into the scoop. In the scoop it closes 47 and Q8 throws it out.", run, "500-6585-00"),
		_mechanism("ramp-enter-sign", "Ramp enter sign", "toy", [q(29), q(30), q(31)], [],
			"The sign stands over the entrances of The Flying Ghosts and The Flying Turns. On it are three flashers under a clear, a yellow and a red dome, lamp 48 and a display of three 5x7 dot blocks lying on their sides, 21 columns by 5 rows, one color, on or off. PinMAME describes it as display 1. "
			"LibPinMAME announced that display but delivered no frame for it; the frames go to the Controller Plugin API, and as segment data to VPinMAME, where ChangedLEDs numbers 0-20 are the 21 columns from left to right, each with five dots in every second bit, the lowest bit being the bottom dot.",
			(*run, CORE_SOURCE)),
		_mechanism("left-flipper", "Lower left flipper", "other", [q(15)], [d(84), d(83)],
			"One 22-1080 coil on Q15, public 48. Button 84 makes the CPU apply 50v DC for 40 ms, then 1 ms every 12 ms. The end-of-stroke contact 83 opens at the top of the stroke and closes again if a ball pushes the bat back, which repeats the 40 ms pulse.",
			(*manual_run, CORE_SOURCE), "500-6543-12"),
		_mechanism("right-flipper", "Lower right flipper", "other", [q(16)], [d(82), d(81)],
			"One 22-1080 coil on Q16, public 46, driven like the left one from the half-way contact 82 of the double-stacked right button, with end-of-stroke contact 81.", (*manual_run, CORE_SOURCE), "500-6543-02"),
		_mechanism("upper-left-flipper", "Upper left mini flipper", "other", [q(13)], [d(84), s(21)],
			"A mini flipper above the left slingshot with a 25-1400 coil on Q13 (public 13) and without an end-of-stroke switch. The ROM drives it with the lower left flipper from the one left button 84. The ball comes to it over rollover 21.", manual_run, "500-6543-37"),
		_mechanism("upper-right-flipper", "Upper right flipper", "other", [q(14)], [d(88)],
			"A fourth flipper at the right side with a 25-1600 coil on Q14 (public 14) and without an end-of-stroke switch. Only the full press of the double-stacked right button (88) operates it, so a player can hold the lower right flipper up alone.",
			manual_run, "500-6543-28"),
		_mechanism("left-slingshot", "Left slingshot", "kicker", [q(17)], [s(59)], "Either of two blade switches behind the rubber closes 59 and the ROM fires Q17.", manual_run, "500-5849-00"),
		_mechanism("right-slingshot", "Right slingshot", "kicker", [q(18)], [s(62)], "Either of two blade switches behind the rubber closes 62 and the ROM fires Q18.", manual_run, "500-5849-00"),
		*(_mechanism(f"{suffix}-bumper", f"{suffix.capitalize()} bumper", "kicker", [q(coil)], [s(switch)],
			f"A ball on the skirt closes {switch} and the ROM fires Q{coil}, which pulls the ring down. Lamp {lamp} lights the cap.", manual_run) for suffix, coil, switch, lamp in (("left", 9, 49, 57), ("right", 10, 50, 58), ("bottom", 11, 51, 59))),
		_mechanism("uk-left-outlane-deflector", "Left outlane ball deflector (UK only)", "diverter", [aux_id(33)], [s(1)],
			"Optional. A post that rises in the left outlane while Aux 1 is energized. By the cabinet wiring page the left Post Save button (1) operates it. The game needs the UK DIP setting and adjustment 36 for it. In the runs, with the country set to USA, the button did nothing.", manual_run, "500-5788-02"),
		_mechanism("uk-right-outlane-deflector", "Right outlane ball deflector (UK only)", "diverter", [aux_id(35)], [s(8)],
			"Optional. The mirror of the left one: button 8 operates Aux 3.", manual_run, "500-5788-02"),
		_mechanism("uk-center-post", "Center up/down post (UK only)", "diverter", [aux_id(34)], [s(1), s(8)],
			"Optional. A post between the lower flippers. Both Post Save buttons pushed together operate Aux 2. The bare playfield on the photograph has no hole for it.", (MANUAL_SOURCE, register.BOARD_SOURCE), "500-6293-00"),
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


_NATIVE, _VECTOR = "scanned page rendered at its native resolution", "born-digital page rendered for legibility (smallest type in region 5.0pt, targeting 11px glyphs)"
IMAGE_DERIVATIONS = {
	"switch-locations": _derivation(31, "0.12,0.04,0.52,0.73", f"{_NATIVE} (embedded image xref 6733, 1353px across 3.34in), rendered at 235 dpi, capped to 800px wide", "800x1787", 30),
	"coil-flash-locations": _derivation(33, "0.12,0.04,0.94,0.73", (
		f"{_NATIVE} (tiled scan at consistent native resolution: embedded image xref 6758, 1353px across 3.34in; embedded image xref 6759, 1353px across 3.34in), rendered at 187 dpi, capped to 1300px wide"
	), "1301x1416", 40),
	"lamp-locations": _derivation(37, "0.42,0.01,0.94,0.91", f"{_NATIVE} (embedded image xref 1790, 662px across 4.41in), rendered at 150 dpi", "665x1488", 40),
	"gi-wiring": _derivation(123, "0.09,0.03,0.95,0.95", f"{_VECTOR}, rendered at 150 dpi, capped to 1100px wide", "1101x1524", 28),
	"playfield-parts-below": _derivation(84, "0.47,0.04,0.94,0.76", f"{_NATIVE} (embedded image xref 3516, 1353px across 3.55in), rendered at 200 dpi, capped to 800px wide", "800x1587", 30),
	"flipper-circuit": _derivation(126, "0.04,0.02,0.93,0.93", f"{_VECTOR}, rendered at 145 dpi, capped to 1100px wide", "1101x1457", 30),
	"mechanism-assemblies": _derivation(95, "0.1,0.17,0.95,0.93", (
		f"{_NATIVE} (tiled scan at consistent native resolution: embedded image xref 4432, 540px across 3.60in; embedded image xref 4433, 540px across 3.60in; embedded image xref 6653, 259px across 1.73in), rendered at 150 dpi"
	), "1084x1254", 35),
}


def _excerpt(name: str, locator: str, *, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	path = EXCERPT_ROOT / f"{name}.md"
	record: dict[str, Any] = {"id": f"excerpt.rollercoaster-tycoon.{name}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path)}
	if name in IMAGE_DERIVATIONS:
		image = EXCERPT_ROOT / f"{name}.webp"
		record |= {"image": image.relative_to(ROOT).as_posix(), "image_sha256": _file_sha256(image), "image_derivation": IMAGE_DERIVATIONS[name]}
	return record | {"method": "manual", "transcribed_by": credit, "reviewed": True}


def _runs(path: str) -> str:
	manifests = runtime.DOCUMENTS[path][2]
	return ", ".join(f"{raw['name']} (run.json SHA-256 {raw['sha256'][:12]}..., directory manifest {manifests[raw['name']][:12]}...)" for raw in load_json(ROOT / path)["runtime"]["raw_runs"])


def _table_sources(key: str) -> list[dict[str, Any]]:
	name, digest, script_digest, version, author, (count, size, manifest_digest) = TABLES[key]
	table_uri = f"external:pinmame-vpx-sources/stern/{SLUG}/"
	folder = name.removesuffix(".vpx")
	excerpt = f"vpx-script-bindings-{key.lower()}"
	return [
		{
			"id": TABLE_SOURCES[key], "kind": "vpx_table", "known_working": True, "uri": table_uri + quote(name), "original_filename": name, "sha256": digest,
			"locator": (
				f"Retained VPX recreation, {version}. Playfield bounds {TABLE_BOUNDS}; normalized coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}. "
				f"Object seed {register.SPATIAL_SEED}."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": author,
		},
		{
			"id": SCRIPT_SOURCES[key], "kind": "vpx_script", "known_working": True, "uri": table_uri + quote(f"{folder}/script.vbs"), "original_filename": "script.vbs", "sha256": script_digest,
			"locator": f"Embedded script of the retained table: cGameName rctycn, sega.vbs 3.10. {SCRIPT_DEFECTS[key]}",
			"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": author,
			"excerpts": [_excerpt(excerpt, f"Controller-binding lines of {folder}/script.vbs", credit="curator, quoted from the script file")],
		},
		{
			"id": EXTRACTION_SOURCES[key], "kind": "vpx_table", "uri": table_uri + quote(f"{folder}.manifest.json"),
			"locator": f"Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under {folder}; manifest SHA-256 {manifest_digest}; {count} files, {size} bytes, extracted with vpxtool.",
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
	]


def source_records() -> list[dict[str, Any]]:
	manuals_uri = f"external:pinmame-manuals/by-machine/{MACHINE_ID}/"
	family = "families/opdb/grybw.json"
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for rctycn and its eighteen clones.", "license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c lines 1039-1043 (GEN_WS, displays 128x32 and 21x5, the second marked CORE_NODISP, SE_BOARDID_520_5192_00_J3 | SE_BOARDID_520_5221_00) and the ROM sets and drivers that follow up to rct400i; "
				"src/wpc/se.c switch_r (~core_getSwCol), dedswitch_r (81-84 and 88), dip_r, se_solenoid_w (Q15 and Q16 moved to 47 and 45), the 520-5192-00 latch at 33-35 with its comment that the strobes idle high where nothing is connected, "
				"the fast-flip watch for driver names beginning with rctycn (line 384, public 15), the bulb models of 21-23, 27 and 29-32 (lines 492-497), the 520-5221-00 display, the G.I. relay at gi[0] and the memory-protect gate on -3; "
				"src/wpc/core.c core_updateSw, which rewrites end-of-stroke inputs 81 and 83, and the display code that skips CORE_NODISP layouts."
			),
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "controllers/pinmame/whitestar.json"),
			"locator": "Whitestar public switch, DIP, solenoid, lamp and GI address rules and notes", "license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_IPDB_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=4536", "sha256": IPDB_CAPTURE_SHA256, "acquired_at": "2027-01-01T11:41:20Z",
			"locator": (
				"IPDB machine 4536: Stern Pinball, August 2002, model 78, Whitestar, 4 flippers, 3 pop bumpers, 2 slingshots, a three-bank and a single drop target, a second red LED dot matrix; design by Pat Lawlor. "
				f"Retained at {manuals_uri}ipdb-4536.html."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
		},
		{
			"id": IDENTITY_OPDB_SOURCE, "kind": "human_review", "uri": f"internal:{family}", "revision": "repository", "sha256": _file_sha256(ROOT / family),
			"locator": "Committed OPDB family Grybw, whose one machine is Grybw-M5R0n", "license": "NOASSERTION", "attribution": "Open Pinball Database contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": MANUAL_URL, "original_filename": MANUAL_ORIGINAL_NAME, "sha256": MANUAL_SHA256, "acquired_at": "2027-01-01T11:41:22Z",
			"locator": (
				f"Stern RollerCoaster Tycoon game manual with schematics, 188 pages, IPDB machine 4536's file, retained as {manuals_uri}{MANUAL_ORIGINAL_NAME}. Printed page numbers are 14 lower than PDF pages in section 3 and "
				f"20 lower in sections 4 and 5. The separate instruction cards are retained beside it (SHA-256 {CARDS_SHA256})."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Stern Pinball, Inc.; hosted by the Internet Pinball Database",
			"excerpts": [_excerpt(name, locator) for name, locator in MANUAL_EXCERPTS.items()],
		},
		*(record for key in TABLES for record in _table_sources(key)),
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/libraries/vpinmame-3.61/sega.vbs", "original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": f"VPinMAME Sega/Stern Whitestar script library both tables load, retained beside core.vbs (SHA-256 {VPM_CORE_SHA256}).",
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs lines 20-39 (constants), 52-69 (DIP form) and 72-88 (key handler)", credit="curator, quoted from the library file")],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/rctycn.zip", "revision": "7.02", "sha256": ROM_ARCHIVE_SHA256,
			"locator": (
				"User-authorized read-only archive with the pinned rctycn 7.02 ROM set; identifies the ROM the harness booted. The coil routine at $AC07 of rctcpu.702 writes the three post coils to bits 0-2 of latch $2006 and pulses bit 6 of $200B. "
				"The display ROMs of 7.02, 7.01, 6.00 and 4.00 hold the same 64 switch, 80 lamp and 35 coil names (tools/rollercoaster_tycoon_runtime_evidence.py --rom-names). ROM bytes stay external."
			),
			"license": "NOASSERTION", "attribution": "Stern Pinball game code",
		},
		{
			"id": ROM_400_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/rct400.zip", "revision": "4.00", "sha256": ROM_400_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive with the pinned rct400 4.00 ROM set; identifies the ROM the harness booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Stern Pinball game code",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_EVIDENCE_PATH),
			"locator": (
				f"{len(runtime.DOCUMENTS[RUNTIME_EVIDENCE_PATH][2])} LibPinMAME harness runs of rctycn 7.02 (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}...) from empty NVRAM with built-in mechanisms off: "
				f"{_runs(RUNTIME_EVIDENCE_PATH)}. Scenarios are under tools/harness-scenarios/whitestar; tools/rollercoaster_tycoon_runtime_evidence.py derives the evidence."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		{
			"id": RUNTIME_400_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_400_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_400_PATH),
			"locator": f"One harness run of rct400 4.00 under the same conditions: {_runs(RUNTIME_400_PATH)}.",
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		*register.sources(ROOT),
	]


MANUAL_EXCERPTS = {
	"switch-matrix": "PDF page 6, printed page DR. 4, switch matrix grid and dedicated switches; part columns from PDF page 31, printed page 17",
	"switch-locations": "PDF page 31, printed page 17, switch location drawing",
	"lamp-matrix": "PDF pages 6 and 36, printed pages DR. 4 and 22, lamp matrix grid; PDF page 125, printed page 105, terminal strips and fuses",
	"lamp-locations": "PDF page 37, printed page 23, lamp location drawing",
	"coil-table": "PDF pages 8 and 34, printed pages DR. 6 and 20, Coils Detailed Chart Table; PDF page 164, printed page 144, solenoid expander",
	"coil-flash-locations": "PDF page 33, printed page 19, coil and flash lamp location drawings",
	"gi-wiring": "PDF page 123, printed page 103, General Illumination circuit",
	"playfield-parts-below": "PDF page 84, printed page 64, general playfield parts and switches (below)",
	"flipper-circuit": "PDF page 126, printed page 106, 4-flipper circuit wiring diagram",
	"cabinet-wiring": "PDF page 128, printed page 108, cabinet and coin door wiring",
	"mechanism-assemblies": "PDF pages 95-118, printed pages 75-98, assembly drawings and part tables",
	"bulbs-and-sockets": "PDF pages 83 and 92-94, printed pages 63 and 72-74, cabinet light board, bulbs and sockets",
	"opto-and-dot-display-boards": "PDF pages 129-131 and 160-163, printed pages 109-111 and 140-143, opto boards and dot display board; PDF pages 41-42, printed pages 27-28, LED test",
	"game-operation": "PDF page 20, printed page 6, instruction card; PDF pages 54-61, printed pages 40-47, adjustments",
}


# --- Build ---------------------------------------------------------------------------------------------
def build(measured: dict[str, Any]) -> dict[str, Any]:
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": NAME, "manufacturer": "Stern", "year": 2002, "kind": "physical_pinball", "model_number": "78", "ipdb_id": 4536, "opdb_id": "Grybw-M5R0n",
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
def extraction_folder(source_root: Path, key: str) -> Path:
	return source_root / "stern" / SLUG / TABLES[key][0].removesuffix(".vpx")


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
		raise RuntimeError(f"PINMAME_VPX_SOURCES_ROOT is required to verify the retained {NAME} extractions")
	return Path(value).expanduser().resolve()


def manifest_identity(manifest: dict[str, Any]) -> tuple[int, int, str]:
	files = manifest["files"]
	return len(files), sum(int(item["size"]) for item in files), hashlib.sha256(canonical_bytes(manifest)).hexdigest()


def verify_extraction_manifests(source_root: Path) -> None:
	for key in TABLES:
		folder = extraction_folder(source_root, key)
		manifest_path = folder.with_name(folder.name + ".manifest.json")
		if not manifest_path.is_file():
			raise RuntimeError(f"{NAME} retained extraction manifest is missing: {manifest_path}")
		actual = load_json(manifest_path)
		if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(folder)):
			raise RuntimeError(f"{NAME} retained extraction manifest does not match the files under {folder}")
		if manifest_identity(actual) != TABLES[key][5]:
			raise RuntimeError(f"{NAME} retained extraction identity mismatch: {key} {manifest_identity(actual)}")


def write_extraction_manifests(source_root: Path) -> None:
	for key in TABLES:
		folder = extraction_folder(source_root, key)
		manifest_path = folder.with_name(folder.name + ".manifest.json")
		manifest = build_extraction_manifest(folder)
		if manifest_identity(manifest) != TABLES[key][5]:
			raise RuntimeError(f"{NAME} extraction {key} differs from its pinned identity; the retained manifest stays as it is: {manifest_identity(manifest)}")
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
		"source_hashes": {"manual_sha256": MANUAL_SHA256, **{f"{key.lower()}_{kind}_sha256": value for key, item in TABLES.items() for kind, value in (("table", item[1]), ("script", item[2]))}},
		"extractions": {
			key: {"fail_closed": True, "file_count": item[5][0], "total_bytes": item[5][1], "manifest_sha256": item[5][2], "source_ref": EXTRACTION_SOURCES[key]} for key, item in TABLES.items()
		},
		"placed_device_count": len(placed), "placement_count": sum(len(device["spatial"]["placements"]) for device in placed), "not_applicable_device_count": len(devices) - len(placed),
		"register": register.report(measured, ROOT),
		"unresolved_geometry": [],
		"promotion_decision": "author_ready: every used or optional playfield device and the playfield display have a validated placement, and every other device has a controlled not-applicable record.",
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	figures = report["register"]
	lines = [f"# {NAME} (Stern, 2002) spatial audit", ""]
	lines += [f"- {TABLES[key][0]}: table `{TABLES[key][1]}`, script `{TABLES[key][2]}`, {item['file_count']}-file extraction manifest `{item['manifest_sha256']}`." for key, item in report["extractions"].items()]
	lines += [
		f"- Manual `{MANUAL_SHA256}`.", "",
		f"Both tables have the bounds `{TABLE_BOUNDS}`. Table coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}, rounded to at most six places.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record. Each device's note says how its place was found.", "",
		"## Pages", "", f"Every measured part agrees with its check within {figures['limit']} of the playfield and lies inside the controls of its page. The register is `{figures['seed']}`, the tool `tools/rollercoaster_tycoon_register.py`.", "",
	]
	for name, page in figures["pages"].items():
		fit = f" {page['controls']} controls; leaving each out in turn misses by at most {page['leave_one_out_max']:.4f}." if "leave_one_out_max" in page else ""
		lines.append(f"- **{name}:** {page['locator']}{fit}")
	alone = [name for name, item in figures["drawn"].items() if "object" not in item]
	lines += ["", f"These parts rest on one drawing alone: {', '.join(f'`{name}`' for name in alone)}." if alone else "No part rests on one drawing alone.", "", "## Photographs", ""]
	lines.append(f"The ten back-panel lamps and the small display stand above the board. Each is located on photographs of one machine and again on photographs of a second one (`{figures['cameras']['seed']['path']}`). {figures['cameras']['method']}")
	lines += ["", f"The bulbs in the three G.I. reflectors are turnable parts: `{figures['aimed_lamps']['seed']['path']}` keeps what photographs of several machines show of them.", "", "## Promotion decision", "", report["promotion_decision"], ""]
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
	mode.add_argument("--write-extraction-manifests", action="store_true", help="Write the retained full-file manifests of both VPX extractions")
	mode.add_argument("--verify-external", action="store_true", help="Verify the retained extractions, pictures and tables against their pinned identities")
	args = parser.parse_args()
	if args.write_extraction_manifests:
		write_extraction_manifests(configured_vpx_sources_root())
		print(f"{NAME} extraction manifests written.")
	elif args.verify_external:
		verify_extraction_manifests(configured_vpx_sources_root())
		register.verify_external(ROOT)
		print(f"{NAME} retained extractions and pictures match their pinned identities.")
	elif args.check:
		check()
	else:
		print(f"Wrote {generate()}")


if __name__ == "__main__":
	main()
