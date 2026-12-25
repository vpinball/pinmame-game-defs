"""Curate the physical Williams Fire! (1987) machine definition.

The builder is side-effect free and deterministic: every reviewed label, wiring detail, and table
coordinate is a literal here, so regeneration reproduces the canonical definition, its pinned seed,
and the spatial report byte for byte without reading external evidence roots. ``--check`` refuses
drift, and ``--regenerate`` is the only path that writes them.

Fire! is a System 11A machine (``GEN_S11A``) declared in pinned PinMAME with
``INITGAMEFULL(fire, GEN_S11A, s11_dispS11a, 12, FLIP_SWNO(23,24), 0,0,0,0, 0,0, 61, 62, 57, 58)``:
``sxx.muxSol = 12`` (A/C Select Relay publishes A-side loads at 1-8 and C-side loads at 25-32),
``gameSpecific1 = 0`` (switch 2 is an ordinary unfitted matrix position), cabinet flipper buttons
are copied from flipper-column addresses 84/82 into lane-change matrix switches 23/24, and
``sxx.ssSw`` maps special solenoids 19-22 to the four slingshots (switches 61, 62, 57, 58) while
special solenoids 17 and 18 are spare/unfitted.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
from pathlib import Path
from typing import Any

import fire_spatial
from fire_spatial import CALLOUT_SOURCE, CAMERA_SOURCE, PHOTO_SOURCE, REGISTER_SOURCE
from pinmame_game_defs.conflicts import unresolved_conflicts
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text
from pinmame_flipper_column import (
	VPM_CORE_SHA256,
	VPM_LIBRARY_SOURCE,
	VPM_LIBRARY_URI,
	VPM_S11_SHA256,
	flipper_column_inputs,
	flipper_column_relationships,
	vpm_staged_flipper_notes,
)


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.fire.1987"
PARTIAL_PATH = ROOT / "machines/partial/williams/fire-1987.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/williams/fire-1987.json"
STATUS = "partial"
DEFINITION_PATH = AUTHOR_READY_PATH if STATUS == "author_ready" else PARTIAL_PATH
STALE_DEFINITION_PATH = PARTIAL_PATH if STATUS == "author_ready" else AUTHOR_READY_PATH
SEED_PATH = ROOT / "tools/seeds/williams/fire-1987.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/williams/fire-1987.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/williams/fire-1987.md"
KNOWLEDGE_PATH = "knowledge/williams/fire-1987.md"
EXCERPT_DIRECTORY = ROOT / "evidence/excerpts" / MACHINE_ID
RUNTIME_EVIDENCE_PATH = ROOT / "evidence/runtime/system-11/fire-l3-service-and-mechanisms.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-system-11"
MANUAL_SOURCE = "manual.williams.fire.1987"
ROM_TABLE_SOURCE = "rom-static.fire.fire-l3-name-tables"
RUNTIME_SOURCE = "runtime.fire.l3-service-and-mechanisms"
VPX_SCRIPT_SOURCE = "vpx-script.fire-williams-1987"
VPX_TABLE_SOURCE = "vpx-table.fire-williams-1987"
VPX_EXTRACTION_SOURCE = "vpx-extraction.fire-williams-1987"
SPATIAL_SOURCES = (VPX_TABLE_SOURCE, VPX_EXTRACTION_SOURCE, VPX_SCRIPT_SOURCE, MANUAL_SOURCE)

FLIP_SWNO = (23, 24)
AC_RELAY = 12
SPECIAL_SWITCHES = {17: 0, 18: 0, 19: 61, 20: 62, 21: 57, 22: 58}

MANUAL_SHA256 = "ca74750161c39853dfcb77d477376b08ceea094fa6c322dd372fd49d589c5c60"
ROM_L3_ARCHIVE_SHA256 = "7f65358177d704a968e60fa56d9de3e8553075c6e9192bb3d4b816992933e591"
ROM_L2_ARCHIVE_SHA256 = "0bc5bb22aed094a08c06134fe8d555d1a01bffb2c012b44da3210f2c9d560761"
ROM_U27_L3_SHA256 = "43f80245a0a113e5e51c10daa648d5bb698f0f79502fccf7cce2de686d3fc28d"
TABLE_SHA256 = "2fcd228a1deceb03ef3958f818ff5da59f3228cc383ef91128f34426990660f9"
EMBEDDED_SCRIPT_SHA256 = "08c43b4f3ed42a56610334f0c704c9221076b0a348d0900c486ffbe0c8c64cc0"
CORPUS_SCRIPT_SHA256 = "f2e08d17828ab0400ad58d85843a367ea8bbe22849a14eb7474af8031d889323"
VPXTABLE_SCRIPTS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"

TABLE_RELATIVE_PATH = "williams/fire-1987/Fire! (Williams 1987).vpx"
EXTRACTION_RELATIVE_PATH = "williams/fire-1987/Fire! (Williams 1987)"
EXTRACTION_MANIFEST_RELATIVE_PATH = "williams/fire-1987/extraction-manifest.json"
EXTRACTION_FILE_COUNT = 1407
EXTRACTION_TOTAL_BYTES = 136435166
EXTRACTION_MANIFEST_SHA256 = "f089840bb94f787aae3dd2706eef0ac8d325a6446cd07324e552046c4a75bfc3"

PLAYFIELD_WIDTH = 964.0
PLAYFIELD_HEIGHT = 1974.0
TABLE_BOUNDS = f"0..{PLAYFIELD_WIDTH:g} x 0..{PLAYFIELD_HEIGHT:g} VPX units"

DRIVER_IDS = ("fire_l3", "fire_l2")
DRIVER_COMPATIBILITY = {
	"fire_l3": (
		"identical",
		"Williams L-3 production game ROMs (fire_u26.l3, fire_u27.l3) with L-2/L-1 sound ROMs (fire_u21.l2, "
		"fire_u22.l2, fire_u4.l1), root driver in pinned PinMAME (src/wpc/s11games.c lines 412-425). All archive "
		"members match the pinned CRC32 and SHA-1 digests, and the retained VPX table binds cGameName = \"fire_l3\".",
	),
	"fire_l2": (
		"identical",
		"Williams L-2 production game ROMs (fire_u26.l2, fire_u27.l2) with identical sound ROMs (fire_u21.l2, "
		"fire_u22.l2, fire_u4.l1) on the same System 11A hardware (s11_mS11AS, clone of fire_l3, src/wpc/s11games.c "
		"lines 427-434). Binary comparison against fire_l3 shows 3,130 differing bytes in U26 and 9 differing bytes "
		"in U27, none inside the lamp, switch, or solenoid name tables.",
	),
}

SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 3: "Credit Button", 4: "Right Coin Chute", 5: "Center Coin Chute", 6: "Left Coin Chute",
	7: "Slam Tilt", 8: "High Score Reset", 9: "Playfield Tilt", 10: "Outhole",
	11: "Lower Left 3-Bank (Top)", 12: "Lower Left 3-Bank (Center)", 13: "Lower Left 3-Bank (Bottom)",
	14: "Lower Right 3-Bank (Top)", 15: "Lower Right 3-Bank (Center)", 16: "Lower Right 3-Bank (Bottom)",
	17: "Upper Left 3-Bank (Top)", 18: "Upper Left 3-Bank (Center)", 19: "Upper Left 3-Bank (Bottom)",
	20: "Upper Right 3-Bank (Top)", 21: "Upper Right 3-Bank (Center)", 22: "Upper Right 3-Bank (Bottom)",
	23: "Left Flipper Lane Change", 24: "Right Flipper Lane Change", 25: "Ball Shooter Lane",
	26: "Fireplug (Down)", 27: "Horseshoe (Left Entry)", 28: "Horseshoe (Right Entry)",
	31: "SAVE Target (Left)", 32: "SAVE Target (Right)", 33: "Left Drain Lane", 34: "Right Drain Lane",
	35: "Left Flipper Return Lane", 36: "Right Flipper Return Lane", 37: "On Ramp (Left)", 38: "On Ramp (Right)",
	39: "Under Ramp (Left)", 40: "Under Ramp (Right)", 41: "Left Ramp Down", 42: "Right Ramp Down",
	43: "Right Rollover 20K", 44: "Right Rollover 10K", 45: "Right Rollover 30K", 46: "Right Rollover 100K",
	47: "Right Rollover 5K", 48: "Right 1K Button", 49: "Left Kickbig (Top)", 50: "Left Kickbig (Bottom)",
	52: "Right Lockup (Middle)", 53: "Right Lockup (Bottom)", 54: "Ball Trough #3 (Left)",
	55: "Ball Trough #2 (Mid)", 56: "Ball Trough #1 (Right)", 57: "Lower Left Slingshot",
	58: "Lower Right Slingshot", 59: "Center Ramp Down", 60: "L & R Windows",
	61: "Upper Left Slingshot", 62: "Upper Right Slingshot", 63: "Center Ramp Up",
}
UNUSED_SWITCHES = frozenset({2, 29, 30, 51, 64})

MATRIX_WORDING = {
	1: "Plumb Bob Tilt", 2: "Not Used", 3: "Credit Button", 4: "Right Coin Chute", 5: "Center Coin Chute",
	6: "Left Coin Chute", 7: "Slam Tilt", 8: "High-Score Reset", 9: "Playfield Tilt", 10: "Outhole",
	11: "Lower left 3-Bank (top)", 12: "Lower left 3-Bank (center)", 13: "Lower left 3-Bank (bottom)",
	14: "Lower right 3-Bank (top)", 15: "Lower right 3-Bank (center)", 16: "Lower right 3-Bank (bottom)",
	17: "Upper left 3-Bank (top)", 18: "Upper left 3-Bank (center)", 19: "Upper left 3-Bank (bottom)",
	20: "Upper right 3-Bank (top)", 21: "Upper right 3-Bank (center)", 22: "Upper right 3-Bank (bottom)",
	23: "LANE CHANGE (left)", 24: "LANE CHANGE (right)", 25: "Ball Shooter", 26: "FIRE PLUG (down)",
	27: "HORSESHOE (left entry)", 28: "HORSESHOE (right entry)", 29: "Not Used", 30: "Not Used",
	31: "SAVE Target (left)", 32: "SAVE Target (right)", 33: "Drain Lane (left)", 34: "Drain Lane (right)",
	35: "Return Lane (left)", 36: "Return Lane (right)", 37: "On Ramp (left)", 38: "On Ramp (right)",
	39: "Under Ramp (left)", 40: "Under Ramp (right)", 41: "Left Ramp Down", 42: "Right Ramp Down",
	43: "Right Rollover 20K", 44: "Right Rollover 10K", 45: "Right Rollover 30K", 46: "Right Rollover 100K",
	47: "Right Rollover 5K", 48: "1K Button", 49: "Left Kickbig (top)", 50: "Left Kickbig (bottom)",
	51: "Not Used", 52: "Right Lockup middle)", 53: "Right Lockup (bottom)", 54: "Ball Trough #3 (left)",
	55: "Ball Trough #2 (mid)", 56: "Ball Trough #1 (right)", 57: "Lower left Kicker", 58: "Lower right Kicker",
	59: "Center Ramp Down", 60: "WINDOW", 61: "Upper left Kicker", 62: "Upper right Kicker",
	63: "Center Ramp Up", 64: "Not Used",
}

SWITCH_PARTS = {
	1: ("A-8476", "Plumb Bob Tilt"), 2: (None, "Not Used"), 3: ("SW-1A-126", "Credit Button"),
	4: ("904845*", "Right Coin Chute"), 5: ("904845*", "Center Coin Chute"), 6: ("904845*", "Left Coin Chute"),
	7: ("904704*", "Slam Tilt"), 8: ("5641-09369-00", "High Score Reset"), 9: ("SW-1A-117", "Playfield Tilt"),
	10: ("17-1067", "Outhole"),
	11: ("SW-1A-170-4", "Top, Lwr L 3-Bank"), 12: ("SW-1A-170-4", "Mid, Lwr L 3-Bank"), 13: ("SW-1A-170-4", "Bottom, Lwr L 3-Bank"),
	14: ("SW-1A-170-4", "Top, Lwr R 3-Bank"), 15: ("SW-1A-170-4", "Mid, Lwr R 3-Bank"), 16: ("SW-1A-170-4", "Bottom, Lwr R 3-Bank"),
	17: ("SW-1A-170-4", "Top, Upr L 3-Bank"), 18: ("SW-1A-170-4", "Mid, Upr L 3-Bank"), 19: ("SW-1A-170-4", "Bottom, Upr L 3-Bank"),
	20: ("SW-1A-170-4", "Top, Upr R 3-Bank"), 21: ("SW-1A-170-4", "Mid, Upr R 3-Bank"), 22: ("SW-1A-170-4", "Bottom, Upr R 3-Bank"),
	23: ("SW-1A-150-1", "L Flipper Lane Change"), 24: ("SW-1A-150", "R Flipper Lane Change"),
	25: ("5647-12073-04", "Ball Shooter Lane"), 26: ("5647-12073-06", "Fireplug"),
	27: ("SW-1A-171**", "Horseshoe (left entry)"), 28: ("SW-1A-171**", "Horseshoe (right entry)"),
	29: (None, "Not Used"), 30: (None, "Not Used"),
	31: ("SW-1A-169", "SAVE Target (left)"), 32: ("SW-1A-169", "SAVE Target (right)"),
	33: ("SW-1A-124", "L Drain Lane"), 34: ("SW-1A-124", "R Drain Lane"),
	35: ("SW-1A-124", "Left Flipper Return"), 36: ("SW-1A-124", "Right Flipper Return"),
	37: ("5647-12133-04", "On Ramp (left)"), 38: ("5647-12133-04", "On Ramp (right)"),
	39: ("SW-1A-124", "Under Ramp (left)"), 40: ("SW-1A-124", "Under Ramp (right)"),
	41: ("5647-12001-00", "Left Ramp Down"), 42: ("5647-12001-00", "Right Ramp Down"),
	43: ("SW-1A-124", "Right Rollover 20K"), 44: ("SW-1A-124", "Right Rollover 10K"),
	45: ("SW-1A-124", "Right Rollover 30K"), 46: ("SW-1A-124", "Right Rollover 100K"),
	47: ("SW-1A-124", "Right Rollover 5K"), 48: ("SW-1A-170-4", "Right 1 K Button"),
	49: ("17-1082", "Left Kickbig (top)"), 50: ("5647-09957-00", "Left Kickbig (bottom)"),
	51: (None, "Not Used"), 52: ("5647-09957-00", "Right Lockup (middle)"), 53: ("17-1075", "Right Lockup (bottom)"),
	54: ("5647-09957-00", "Ball Trough #3 (left)"), 55: ("5647-09957-00", "Ball Trough #2 (mid)"),
	56: ("5647-09633-00", "Ball Trough #1 (right)"), 57: ("SW-1A-122", "Left Sling (scoring)***"),
	58: ("SW-1A-122", "RightSling (scoring)***"), 59: ("17-1012", "Center Ramp Down"),
	60: ("5647-12073-05", "L & R Windows"), 61: ("SW-1A-122", "Upper Left Sling (scoring)***"),
	62: ("SW-1A-122", "Upper RightSling (scoring)***"), 63: ("17-1074", "Center Ramp Up"),
	64: (None, "Not Used"),
}

ROM_SWITCH_NAMES = {
	1: "PLUMB TILT", 2: "BALL TILT", 3: "CREDIT BUTTON", 4: "RIGHT COIN SW", 5: "CENTER COIN SW", 6: "LEFT COIN SW",
	7: "SLAM TILT", 8: "HISCORE RESET", 9: "PLAYFLD TILT", 10: "OUTHOLE",
	11: "LL BANK TOP", 12: "LL BANK MIDDLE", 13: "LL BANK BOTTOM", 14: "LR BANK TOP", 15: "LR BANK MIDDLE", 16: "LR BANK BOTTOM",
	17: "UL BANK TOP", 18: "UL BANK MIDDLE", 19: "UL BANK BOTTOM", 20: "UR BANK TOP", 21: "UR BANK MIDDLE", 22: "UR BANK BOTTOM",
	23: "LEFT LN CHANGE", 24: "RITE LN CHANGE", 25: "SHOOTER LANE", 26: "FIRE PLUG", 27: "LEFT HORSE", 28: "RIGHT HORSE",
	29: "29 NOT USED", 30: "30 NOT USED", 31: "LEFT SAVE T", 32: "RIGHT SAVE T", 33: "LEFT OUTLANE", 34: "RIGHT OUTLANE",
	35: "LEFT RET LN", 36: "RIGHT RET LN", 37: "LEFT ON RAMP", 38: "RITE ON RAMP", 39: "LEFT UN RAMP", 40: "RITE UN RAMP",
	41: "LEFT RAMP DN", 42: "RIGHT RAMP DN", 43: "SHOOTER 20000", 44: "SHOOTER 10000", 45: "SHOOTER 30000",
	46: "SHOOTER 100000", 47: "SHOOTER 5000", 48: "SHOOTER 1000", 49: "LEFT TP LOCKUP", 50: "LEFT BM LOCKUP",
	51: "51 NOT USED", 52: "RIGHT T LOCKUP", 53: "RIGHT B LOCKUP", 54: "TROU LF 3 BALLS", 55: "TROU MD 2 BALLS",
	56: "TROU RT 1 BALL", 57: "L LEFT SLING", 58: "L RIGHT SLING", 59: "CENTER RAMP DN", 60: "CENTER WINDOW",
	61: "U LEFT SLING", 62: "U RIGHT SLING", 63: "CENTER RAMP UP", 64: "64 NOT USED",
}

SWITCH_TYPES = {
	1: "tilt", 3: "button", 4: "other", 5: "other", 6: "other", 7: "tilt", 8: "button", 9: "tilt",
}
MICROSWITCH_PREFIXES = ("5647-",)

SWITCH_COLUMN_WIRING = {
	1: ("GRN-BRN", "1J8-1", "Q45"), 2: ("GRN-RED", "1J8-2", "Q49"), 3: ("GRN-ORN", "1J8-3", "Q44"),
	4: ("GRN-YEL", "1J8-4", "Q48"), 5: ("GRN-BLK", "1J8-5", "Q43"), 6: ("GRN-BLU", "1J8-7", "Q47"),
	7: ("GRN-VIO", "1J8-8", "Q42"), 8: ("GRN-GRY", "1J8-9", "Q46"),
}
SWITCH_ROW_WIRING = {
	1: ("WHT-BRN", "1J10-9"), 2: ("WHT-RED", "1J10-8"), 3: ("WHT-ORN", "1J10-7"), 4: ("WHT-YEL", "1J10-6"),
	5: ("WHT-GRN", "1J10-5"), 6: ("WHT-BLU", "1J10-3"), 7: ("WHT-VIO", "1J10-2"), 8: ("WHT-GRY", "1J10-1"),
}

DEDICATED_LABELS = {
	-7: ("Advance (Diagnostic)", "service.advance"),
	-6: ("Auto-Up/Manual-Down (Diagnostic)", "service.updown"),
	-5: ("CPU Diagnostic (SW 2)", "service.cpu-diag"),
	-4: ("Sound Diagnostic (SW 1)", "service.sound-diag"),
}
CABINET_SWITCH_ROLES = {
	1: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin",
	7: "cabinet.slam-tilt", 8: "cabinet.service", 9: "cabinet.tilt", 23: "cabinet.flipper", 24: "cabinet.flipper",
}

AC_PAIRS = {
	1: (1, 25, "1P11-1", "8P3-1 (to B1 on Diode Sw. Bd.)", "Q33", "Gry-Brn"),
	2: (2, 26, "1P11-3", "8P3-2 (to B2 on Diode Sw. Bd.)", "Q25", "Gry-Red"),
	3: (3, 27, "1P11-4", "8P3-3 (to B3 on Diode Sw. Bd.)", "Q32", "Gry-Orn"),
	4: (4, 28, "1P11-5", "8P3-4 (to B4 on Diode Sw. Bd.)", "Q24", "Gry-Yel"),
	5: (5, 29, "1P11-6", "8P3-5 (to B5 on Diode Sw. Bd.)", "Q31", "Gry-Grn"),
	6: (6, 30, "1P11-7", "8P3-6 (to B6 on Diode Sw. Bd.)", "Q23", "Gry-Blu"),
	7: (7, 31, "1P11-8", "8P3-7 (to B7 on Diode Sw. Bd.)", "Q30", "Gry-Vio"),
	8: (8, 32, "1P11-9", "8P3-8 (to B8 on Diode Sw. Bd.)", "Q22", "Gry-Blk"),
}

SOLENOID_LABELS = {
	1: "Outhole Kicker", 2: "Ball Shooter Lane Feeder", 3: "Left Ramp Raise", 4: "Left Ramp Lower",
	5: "Fireplug", 6: "Right Lock-up", 7: "Right Ramp Raise", 8: "Knocker",
	9: "Center Ramp Motor Relay", 10: "Playfield G.I. Relay", 11: "Backbox G.I. Relay",
	12: "Solenoid A/C Select Relay", 13: "Flames Tube and Motor Relay", 14: "Flames Flashers (Backbox)",
	15: "Left Kickbig", 16: "Window Lites Relay",
	19: "Upper Left Slingshot", 20: "Upper Right Slingshot", 21: "Lower Left Slingshot", 22: "Lower Right Slingshot",
	25: "Left Rescue and 3-Bank Flashers", 26: "Right Rescue and 3-Bank Flashers", 27: "Center Ramp Flashers",
	28: "Window and FIRE Flashers", 29: "Right Ramp Lower", 30: "Lower Left 3-Bank and Left Backbox Flashers",
	31: "Lower Right 3-Bank and Right Backbox Flashers", 32: "Backbox Bell Striker",
}
UNUSED_SOLENOIDS = {17: "Unused Special Solenoid 17", 18: "Unused Special Solenoid 18"}
VIRTUAL_SOLENOIDS = {
	23: ("Flipper and Switched Solenoid Enable", "used", "CORE_SSFLIPENSOL / S11_GAMEONSOL virtual enable line."),
	24: ("Reserved Solenoid Slot 24", "unused", "Unassigned platform gap between S11_GAMEONSOL (23) and the C-side bank (25-32)."),
	45: ("Synthetic Lower Right Flipper Power", "used", "Fabricated by core_updateSw from flipper-column button 82 while solenoid 23 is on."),
	46: ("Synthetic Lower Right Flipper Hold", "used", "Fabricated by core_updateSw from flipper-column button 82 while solenoid 23 is on."),
	47: ("Synthetic Lower Left Flipper Power", "used", "Fabricated by core_updateSw from flipper-column button 84 while solenoid 23 is on."),
	48: ("Synthetic Lower Left Flipper Hold", "used", "Fabricated by core_updateSw from flipper-column button 84 while solenoid 23 is on."),
	49: ("Simulator Ball Shooter Slot 49", "unused", "CORE_FIRSTSIMSOL simulator-only slot; unused in LibPinMAME."),
	50: ("Reserved Solenoid Slot 50", "unused", "Unassigned platform gap before custom solenoids (51+); Fire! declares custSol=0."),
}

SOLENOID_KINDS = {
	9: "motor", 10: "gi", 11: "gi", 12: "relay", 13: "motor", 14: "flasher", 16: "lamp",
	25: "flasher", 26: "flasher", 27: "flasher", 28: "flasher", 30: "flasher", 31: "flasher",
}

SOLENOID_PARTS = {
	1: "AE-23-800-01", 2: "AE-23-800-03", 3: "AE-24-900-02", 4: "SM-26-600-DC",
	5: "AE-23-800-06", 6: "AE-23-800-02", 7: "AE-24-900-02", 8: "AE-23-800-03",
	9: "5580-12145-00 / 14-7944", 10: "5580-12145-00", 11: "5580-09555-01", 12: "5580-12145-00",
	13: "5580-12145-00 / 14-7944 / #1683", 14: "#89 flashlamps", 15: "AE-23-800-03", 16: "5580-12145-00",
	19: "AE-24-900-02", 20: "AE-24-900-02", 21: "AE-23-800-03", 22: "AE-23-800-03",
	25: "#89 flashlamps", 26: "#89 flashlamps", 27: "#89 flashlamps", 28: "#89 flashlamps",
	29: "SM-26-600-DC", 30: "#89 flashlamps", 31: "#89 flashlamps", 32: "AE-23-800-02",
}

SOLENOID_QUANTITIES = {
	14: 4, 25: 4, 26: 4, 27: 2, 28: 4, 30: 3, 31: 3,
}

SOLENOID_WIRING = {
	1: ("Vio-Brn", "1P11-1", "8P3-1", "Q33", "01A"), 25: ("Blk-Brn", "1P11-1 (Gry-Brn)", "8P3-1", "Q33", "01C"),
	2: ("Vio-Red", "1P11-3", "8P3-2", "Q25", "02A"), 26: ("Blk-Red", "1P11-3 (Gry-Red)", "8P3-2", "Q25", "02C"),
	3: ("Vio-Orn", "1P11-4", "8P3-3", "Q32", "03A"), 27: ("Blk-Orn", "1P11-4 (Gry-Orn)", "8P3-3", "Q32", "03C"),
	4: ("Vio-Yel", "1P11-5", "8P3-4", "Q24", "04A"), 28: ("Blk-Yel", "1P11-5 (Gry-Yel)", "8P3-4", "Q24", "04C"),
	5: ("Vio-Grn", "1P11-6", "8P3-5", "Q31", "05A"), 29: ("Blk-Grn", "1P11-6 (Gry-Grn)", "8P3-5", "Q31", "05C"),
	6: ("Vio-Blu", "1P11-7", "8P3-6", "Q23", "06A"), 30: ("Blk-Blu", "1P11-7 (Gry-Blu)", "8P3-6", "Q23", "06C"),
	7: ("Vio-Blk", "1P11-8", "8P3-7", "Q30", "07A"), 31: ("Blk-Vio", "1P11-8 (Gry-Vio)", "8P3-7", "Q30", "07C"),
	8: ("Vio-Gry", "1P11-9", "8P3-8", "Q22", "08A"), 32: ("Blk-Gry", "1P11-9 (Gry-Blk)", "8P3-8", "Q22", "08C"),
	9: ("Brn-Blk", "1P12-1", "8P3-9", "Q17", "09"), 10: ("Brn-Red", "1P12-2", "8P3-10", "Q9", "10"),
	11: ("Brn-Orn", "1P12-4", "6P3-5", "Q16", "11"), 12: ("Brn-Yel", "1P12-5", "8P3-12", "Q8", "12"),
	13: ("Brn-Grn", "1P12-6", "8P3-13", "Q15", "13"), 14: ("Brn-Blu", "1P12-7", "6P3-6", "Q7", "14"),
	15: ("Brn-Vio", "1P12-8", "8P3-15", "Q14", "15"), 16: ("Brn-Gry", "1P12-9", "8P3-16", "Q6", "16"),
	17: ("Blu-Brn", "1P19-7", "8P3-17", "Q75", "17"), 18: ("Blu-Red", "1P19-4", "8P3-18", "Q71", "18"),
	19: ("Blu-Orn", "1P19-3", "8P3-19", "Q73", "19"), 20: ("Blu-Yel", "1P19-6", "8P3-20", "Q69", "20"),
	21: ("Blu-Grn", "1P19-8", "8P3-21", "Q77", "21"), 22: ("Blu-Blk", "1P19-9", "8P3-22", "Q79", "22"),
}

ROM_SOLENOID_NAMES = {
	1: "OUTHOLE", 25: "LF BRK DN FLSH", 2: "BALL RELEASE", 26: "RT BRK DN FLSH", 3: "LEFT UP RAMP",
	27: "CN RAMP FLASHER", 4: "LEFT DN RAMP", 28: "FIRE FLASHER", 5: "FIRE PLUG", 29: "RIGHT DN RAMP",
	6: "RIGHT LOCKUP", 30: "LL BANK FLASHER", 7: "RIGHT UP RAMP", 31: "LR BANK FLASHER", 8: "KNOCKER",
	32: "FIRE BELL", 9: "CN RAMP MOTOR", 10: "GENERAL ILLUM", 11: "GENERAL INSERT", 12: "A/C SELECT",
	13: "FIRE MOTOR P", 14: "INSERT FLASHER", 15: "LEFT LOCKUP", 16: "16 WINDOWS", 17: "17 NOT USED",
	18: "18 NOT USED", 19: "UP LEFT SLING", 20: "UP RITE SLING", 21: "DN LEFT SLING", 22: "DN RITE SLING",
}

LAMP_LABELS = {
	4: "FIRE Multipliers 2X", 5: "FIRE Multipliers 3X", 6: "FIRE Multipliers 5X", 7: "FIRE Multipliers 7X",
	8: "FIRE Multipliers 10X", 9: "RESCUE SHOT", 10: "16 X 2 Center Windows",
	11: "Lower Left 3-Bank (Top)", 12: "Lower Left 3-Bank (Center)", 13: "Lower Left 3-Bank (Bottom)",
	14: "Lower Right 3-Bank (Top)", 15: "Lower Right 3-Bank (Center)", 16: "Lower Right 3-Bank (Bottom)",
	17: "Upper Left 3-Bank (Top)", 18: "Upper Left 3-Bank (Center)", 19: "Upper Left 3-Bank (Bottom)",
	20: "Upper Right 3-Bank (Top)", 21: "Upper Right 3-Bank (Center)", 22: "Upper Right 3-Bank (Bottom)",
	23: "16 X 2 Upper Left Windows", 24: "16 X 2 Upper Right Windows", 25: "FIGHT FIRE AGAIN",
	26: "FIRE PLUG", 27: "RAISE FIREPLUG (Left)", 28: "RAISE FIREPLUG (Right)",
	29: "RESCUE VICTIM (Left)", 30: "RESCUE VICTIM (Right)", 31: "EXTRA BALL (Left)", 32: "EXTRA BALL (Right)",
	33: "SPECIAL (Left Outlane)", 34: "SPECIAL (Right Outlane)",
	35: "3-Bank Buildings (Upper Left #1)", 36: "3-Bank Buildings (Upper Left #2)",
	37: "Flames (Left Ramp)", 38: "TRAP (Left)", 39: "Flames (Right Ramp)", 40: "TRAP (Right)",
	41: "WEST SIDE", 42: "EAST SIDE",
	44: "Left Shop Window 2X", 45: "Left Center Shop Window 3X", 46: "Center Shop Window 4X",
	47: "Right Center Shop Window 5X", 48: "Right Shop Window 10X",
	49: "3-Bank Buildings (Upper Right #1)", 50: "3-Bank Buildings (Upper Right #2)",
	51: "Corner Buildings (Upper Left #1)", 52: "Corner Buildings (Upper Left #2)",
	53: "Center Building (Upper Left)", 54: "Center Building (Upper Right)",
	55: "Corner Buildings (Upper Right #1)", 56: "Corner Buildings (Upper Right #2)",
	57: "Left Kickbig Buildings (#1)", 58: "Left Kickbig Buildings (#2)",
	59: "Right Lockup Buildings",
	61: "PUT OUT FIRE (Left Return)", 62: "PUT OUT FIRE (Right Return)",
	63: "LITES RESCUE (Left Ramp)", 64: "LITES RESCUE (Right Ramp)",
}
UNUSED_LAMPS = frozenset({1, 2, 3, 43, 60})
DOUBLE_LAMPS = frozenset({10, 29, 30})

ROM_LAMP_NAMES = {
	1: "NOT USED", 2: "NOT USED", 3: "NOT USED", 4: "FIRE X X2", 5: "FIRE X X3", 6: "FIRE X X5", 7: "FIRE X X7",
	8: "FIRE X X10", 9: "RESCUE SHOT", 10: "C 16X2 WINDOWS", 11: "LL BANK TOP", 12: "LL BANK MIDDLE",
	13: "LL BANK BOTTOM", 14: "LR BANK TOP", 15: "LR BANK MIDDLE", 16: "LR BANK BOTTOM", 17: "UL BANK TOP",
	18: "UL BANK MIDDLE", 19: "UL BANK BOTTOM", 20: "UR BANK TOP", 21: "UR BANK MIDDLE", 22: "UR BANK BOTTOM",
	23: "L 16X2 WINDOWS", 24: "R 16X2 WINDOWS", 25: "FIGHT AGAIN", 26: "FIRE PLUG", 27: "LEFT HORSE",
	28: "RIGHT HORSE", 29: "LEFT BRK DR", 30: "RIGHT BRK DR", 31: "LEFT EX BALL", 32: "RIGHT EX BALL",
	33: "LEFT SPECIAL", 34: "RIGHT SPECIAL", 35: "UL BANK BUILDIN", 36: "UL BANK BUILDIN", 37: "LEFT 7000",
	38: "LEFT TRAP", 39: "RIGHT 7000", 40: "RIGHT TRAP", 41: "WEST SIDE", 42: "EAST SIDE", 43: "NOT USED",
	44: "BONUS 2X", 45: "BONUS 3X", 46: "BONUS 4X", 47: "BONUS 5X", 48: "BONUS 10X", 49: "UR BANK BUILDIN",
	50: "UR BANK BUILDIN", 51: "UL CORN BUILDIN", 52: "UL CORN BUILDIN", 53: "UC CORN BUILDIN",
	54: "UC CORN BUILDIN", 55: "UR CORN BUILDIN", 56: "UR CORN BUILDIN", 57: "LEFT LOCKUP", 58: "LEFT LOCKUP",
	59: "RIGHT LOCKUP", 60: "NOT USED", 61: "LEFT RETURN", 62: "RIGHT RETURN", 63: "LEFT RESCUE", 64: "RIGHT RESCUE",
}

LAMP_COLUMN_WIRING = {
	1: ("YEL-BRN", "1J7-1", "Q66"), 2: ("YEL-RED", "1J7-2", "Q64"), 3: ("YEL-ORN", "1J7-3", "Q62"),
	4: ("YEL-BLK", "1J7-4", "Q60"), 5: ("YEL-GRN", "1J7-6", "Q58"), 6: ("YEL-BLU", "1J7-7", "Q56"),
	7: ("YEL-VIO", "1J7-8", "Q54"), 8: ("YEL-GRY", "1J7-9", "Q52"),
}
LAMP_ROW_WIRING = {
	1: ("RED-BRN", "1J6-1", "Q80"), 2: ("RED-BLK", "1J6-2", "Q81"), 3: ("RED-ORN", "1J6-3", "Q82"),
	4: ("RED-YEL", "1J6-5", "Q83"), 5: ("RED-GRN", "1J6-6", "Q84"), 6: ("RED-BLU", "1J6-7", "Q85"),
	7: ("RED-VIO", "1J6-8", "Q86"), 8: ("RED-GRY", "1J6-9", "Q87"),
}

# Exact retained VPX object coordinates from Fire! (Williams 1987).vpx (964 x 1974 VPX units).
SWITCH_OBJECTS: dict[int, tuple[str, tuple[float, float]]] = {
	11: ("HitTarget sw11", (133.54, 954.47)), 12: ("HitTarget sw12", (123.50, 1009.86)), 13: ("HitTarget sw13", (112.83, 1068.16)),
	14: ("HitTarget sw14", (739.81, 947.93)), 15: ("HitTarget sw15", (749.74, 1005.98)), 16: ("HitTarget sw16", (760.59, 1066.65)),
	17: ("HitTarget sw17", (319.40, 285.40)), 18: ("HitTarget sw18", (308.79, 331.60)), 19: ("HitTarget sw19", (298.61, 379.35)),
	20: ("HitTarget sw20", (551.38, 285.08)), 21: ("HitTarget sw21", (562.20, 331.28)), 22: ("HitTarget sw22", (573.23, 378.52)),
	25: ("Trigger sw25", (900.21, 1732.61)), 26: ("Wall PlugA (drag-point mean)", (434.37, 1725.00)),
	27: ("Gate sw27", (378.80, 190.67)), 28: ("Gate sw28", (495.20, 190.41)),
	31: ("Wall sw31 (drag-point mean)", (137.72, 10.96)), 32: ("Wall sw32 (drag-point mean)", (733.95, 10.65)),
	33: ("Trigger sw33", (42.00, 1390.75)), 34: ("Trigger sw34", (830.50, 1372.50)),
	35: ("Trigger sw35", (109.00, 1392.25)), 36: ("Trigger sw36", (765.00, 1387.75)),
	37: ("Trigger sw37", (290.39, 111.44)), 38: ("Trigger sw38", (576.24, 105.22)),
	39: ("Trigger sw39", (220.66, 152.38)), 40: ("Trigger sw40", (616.41, 131.77)),
	43: ("Trigger sw43", (898.00, 654.25)), 44: ("Trigger sw44", (899.50, 538.75)),
	45: ("Trigger sw45", (900.50, 395.75)), 46: ("Trigger sw46", (899.50, 278.75)),
	47: ("Trigger sw47", (900.00, 176.25)), 48: ("Wall sw48 (drag-point mean)", (901.25, 133.12)),
	49: ("Trigger sw49", (100.05, 845.03)), 50: ("Kicker sw50", (46.51, 1030.44)),
	52: ("Trigger sw52", (827.25, 1023.75)), 53: ("Kicker sw53", (829.04, 1076.75)),
	57: ("Wall LeftSlingShot (drag-point mean)", (206.29, 1397.91)),
	58: ("Wall RightSlingShot (drag-point mean)", (663.53, 1397.97)),
	60: ("Trigger sw60", (435.50, 154.36)),
	61: ("Wall LeftSlingShot1 (drag-point mean)", (307.77, 521.54)),
	62: ("Wall RightSlingShot1 (drag-point mean)", (569.14, 526.66)),
}

# Switches that the table keeps in script state: their places are measured, not taken from a table object.
MEASURED_SWITCHES = {
	10: "The lever's tip under the drain, read on two undersides; it carries the WHT-RED wire of row 2.",
	41: "At the slot of the left ramp's lifting mechanism in the bare playfield; its callout ends beside the slot.",
	42: "At the slot of the right ramp's lifting mechanism in the bare playfield; its callout ends beside the slot.",
	54: "The trough switch on the front plate, joined to the WHT-BLU wire of row 6 on two undersides.",
	55: "The trough switch on the rear plate, read on two undersides.",
	56: "The trough switch at the feeder's end, the only one of the other type (5647-09633-00), with the WHT-GRY wire of row 8.",
	59: "At the cut-out of the ladder ramp, whose motor and cam under the board work both of its limit switches.",
	63: "At the cut-out of the ladder ramp, whose motor and cam under the board work both of its limit switches.",
}

SOLENOID_PROJECTIONS: dict[int, tuple[tuple[float, float], str]] = {
	1: ((485.23, 1865.72), "Kicker Drain (outhole kicker assembly)"),
	2: ((833.94, 1685.30), "Kicker BallRelease (ball shooter lane feeder assembly)"),
	5: ((434.37, 1725.00), "Wall PlugA (fireplug center post assembly)"),
	6: ((829.04, 1076.75), "Kicker sw53 (right lockup eject assembly)"),
	13: ((437.50, 1003.00), "Flasher Flames playfield flame-window decal (flames tube motor and internal lamps assembly; not a bulb socket)"),
	15: ((46.51, 1030.44), "Kicker sw50 (left kickbig eject assembly)"),
}
MEASURED_COILS = {
	3: "the slot of the left ramp's lifting mechanism, whose raise and release coils hang below it",
	4: "the slot of the left ramp's lifting mechanism, whose raise and release coils hang below it",
	7: "the slot of the right ramp's lifting mechanism, whose raise and release coils hang below it",
	9: "the cut-out of the ladder ramp, whose motor hangs below it; the relay itself is on the relay board C-11677-3",
	29: "the slot of the right ramp's lifting mechanism, whose raise and release coils hang below it",
}

SOLENOID_OBJECTS: dict[int, list[tuple[str, tuple[float, float]]]] = {
	19: [("Wall LeftSlingShot1 (drag-point mean)", (307.77, 521.54))],
	20: [("Wall RightSlingShot1 (drag-point mean)", (569.14, 526.66))],
	21: [("Wall LeftSlingShot (drag-point mean)", (206.29, 1397.91))],
	22: [("Wall RightSlingShot (drag-point mean)", (663.53, 1397.97))],
}

WINDOW_LIGHTS: list[tuple[str, tuple[float, float]]] = [
	("Light W1", (553.00, 1110.25)), ("Light W2", (506.00, 1110.25)), ("Light W3", (506.00, 1154.25)),
	("Light W4", (553.00, 1154.25)), ("Light W5", (599.00, 1155.00)), ("Light W6", (460.50, 1112.50)),
	("Light W7", (367.00, 1113.62)), ("Light W8", (414.00, 1158.00)), ("Light W9", (320.25, 1113.38)),
	("Light W10", (367.25, 1160.38)), ("Light W11", (320.00, 1160.62)), ("Light W12", (273.00, 1160.12)),
]

# Sockets of the playfield G.I.: twenty-seven holes of the bare playfield and the two small sockets behind the FIRE! logo.
GI_SOCKETS = 29
FLASHER_SOCKETS = {
	25: (4, "Sockets 1 and 2 hang under the left RESCUE VICTIM window, 3 and 4 stand on top at the upper left 3-bank."),
	26: (4, "Sockets 1 and 2 hang under the right RESCUE VICTIM window, 3 and 4 stand on top at the upper right 3-bank."),
	27: (2, "Both sockets hang under the round RESCUE SHOT window."),
	28: (4, "Sockets 1 and 2 hang under the middle windows, 3 and 4 behind the FIRE! logo: four bulbs on each of three machines, where the Solenoid Table prints two."),
	30: (1, "One of its three bulbs stands on the board at the left kickbig; the other two are in the backbox."),
	31: (1, "One of its three bulbs stands on the board at the right lockup; the other two are in the backbox."),
}
# Lamps without a usable table light: their sockets are measured on photographs or on the location drawing.
MEASURED_LAMPS = {
	9: (1, "One small socket with the yellow wire with red stripes of column 2 hangs under the round RESCUE SHOT window, together with the two flash lamps of solenoid 27. Four undersides of three machines show no second one, although the Lamp-Matrix Table and the Lamps list print two."),
	29: (2, "Two sockets hang under the left RESCUE VICTIM window."),
	30: (2, "Two sockets hang under the right RESCUE VICTIM window."),
	**{number: (1, "The socket stands on top of the playfield at the upper left 3-bank.") for number in (35, 36)},
	**{number: (1, "The socket stands on top of the playfield at the upper right 3-bank.") for number in (49, 50)},
	**{number: (1, "The socket stands on a building board at the rear edge.") for number in range(51, 57)},
	**{number: (1, "The socket stands on the building board at the left kickbig.") for number in (57, 58)},
	59: (1, "The socket stands on the building board at the right lockup."),
}

LAMP_LIGHTS: dict[int, list[tuple[str, tuple[float, float]]]] = {
	4: [("Light l4", (436.00, 847.62))], 5: [("Light l5", (435.75, 788.88))],
	6: [("Light l6", (435.50, 730.88))], 7: [("Light l7", (435.50, 672.88))],
	8: [("Light l8", (435.50, 614.38))],
	10: [("Light l10", (413.25, 1111.50)), ("Light l10a", (460.25, 1158.00))],
	11: [("Light l11", (181.38, 1027.50))], 12: [("Light l12", (169.88, 1095.62))], 13: [("Light l13", (160.88, 1157.25))],
	14: [("Light l14", (692.50, 1022.38))], 15: [("Light l15", (702.25, 1089.25))], 16: [("Light l16", (715.25, 1150.88))],
	17: [("Light l17", (349.38, 327.06))], 18: [("Light l18", (336.00, 382.19))], 19: [("Light l19", (323.38, 440.50))],
	20: [("Light l20", (522.50, 324.12))], 21: [("Light l21", (534.50, 381.12))], 22: [("Light l22", (548.88, 438.38))],
	23: [("Light l23", (273.25, 1114.00))], 24: [("Light l24", (599.25, 1110.00))],
	25: [("Light l25", (436.00, 1572.38))], 26: [("Light l26", (435.25, 1632.38))],
	27: [("Light l27", (366.75, 189.38))], 28: [("Light l28", (505.25, 188.38))],
	31: [("Light l31", (314.75, 862.12))], 32: [("Light l32", (558.25, 861.38))],
	33: [("Light l33", (54.50, 1516.62))], 34: [("Light l34", (816.00, 1513.25))],
	37: [("Light l37", (189.75, 831.62))], 38: [("Light l38", (210.25, 887.50))],
	39: [("Light l39", (682.00, 829.25))], 40: [("Light l40", (662.50, 887.12))],
	41: [("Light l41", (388.50, 1500.62))], 42: [("Light l42", (483.25, 1501.12))],
	44: [("Light l44", (280.00, 1231.88))], 45: [("Light l45", (362.75, 1230.00))],
	46: [("Light l46", (419.25, 1227.50))], 47: [("Light l47", (513.75, 1230.50))],
	48: [("Light l48", (595.75, 1230.50))],
	61: [("Light l61", (106.50, 1289.25))], 62: [("Light l62", (764.50, 1286.75))],
	63: [("Light l63", (157.25, 743.12))], 64: [("Light l64", (713.75, 740.25))],
}

SWITCH_LEVELS_UNCONFIRMED_DISPLAY = frozenset({33, 48, 51, 58, 61, 62, 63, 64})
CABINET_SOLENOID_ROLES = {8: "cabinet.knocker", 11: "backbox.general-illumination", 14: "backbox.flasher", 32: "backbox.bell"}
INTERNAL_NONVISUAL_SOLENOID_ROLES = {12: "internal.relay"}


def norm(x: float, y: float) -> tuple[float, float]:
	return (round(x / PLAYFIELD_WIDTH, 6), round(y / PLAYFIELD_HEIGHT, 6))


def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


def provenance(*source_refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(source_refs)}


def placement(identifier: str, role: str, xy: tuple[float, float], status: str, *refs: str) -> dict[str, Any]:
	x, y = norm(*xy)
	return {"id": identifier, "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs, status=status)}


def located(identifier: str, role: str, entries: list[tuple[str, tuple[float, float], str]], *refs: str) -> dict[str, Any]:
	placements = [
		placement(f"{identifier}.{role}" + (f".{index}" if len(entries) > 1 else ""), role, xy, status, *refs)
		for index, (_, xy, status) in enumerate(entries, start=1)
	]
	order = {"candidate": 0, "observed": 1, "validated": 2}
	return {"status": min((p["provenance"]["status"] for p in placements), key=order.__getitem__), "placements": placements}


def measured(identifier: str, role: str, count: int = 1) -> dict[str, Any]:
	"""Placements at their measured points; ``fire_spatial.apply`` sets their status and sources."""
	placements = []
	for index in range(1, count + 1):
		name = f"{identifier}.{role}" + (f".{index}" if count > 1 else "")
		x, y = fire_spatial.place(name)
		placements.append({"id": name, "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(MANUAL_SOURCE, status="observed")})
	return {"status": "observed", "placements": placements}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*source_refs)}


def solenoid_platform_label(address: int) -> str:
	if 33 <= address <= 36:
		return f"Unused Upper Flipper Slot {address}"
	if 37 <= address <= 44:
		return f"Unused Sound Overlay Slot {address}"
	raise KeyError(address)


def output_id(address: int) -> str:
	if address in SOLENOID_LABELS:
		return f"device.{slug(SOLENOID_LABELS[address])}"
	if address in UNUSED_SOLENOIDS:
		return f"device.{slug(UNUSED_SOLENOIDS[address])}"
	if address in VIRTUAL_SOLENOIDS:
		return f"device.{slug(VIRTUAL_SOLENOIDS[address][0])}"
	return f"device.{slug(solenoid_platform_label(address))}"


def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], *, status: str = "validated", **extra: Any) -> dict[str, Any]:
	device: dict[str, Any] = {
		"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address},
		"availability": availability, "provenance": provenance(*refs, status=status),
	}
	device.update(extra)
	return device


def _excerpt(identifier: str, locator: str, filename: str, method: str = "manual", transcribed_by: str = "curator, read from the rendered pages") -> dict[str, Any]:
	path = EXCERPT_DIRECTORY / filename
	return {
		"id": identifier, "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path),
		"method": method, "transcribed_by": transcribed_by, "reviewed": True,
	}


def source_records() -> list[dict[str, Any]]:
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION, "locator": "Pinned PinmameGetGames catalog records for fire_l3 (root) and fire_l2 (clone)",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/s11games.c lines 38-41 INITGAMEFULL macro and lines 412-434 INITGAMEFULL(fire, GEN_S11A, s11_dispS11a, 12, "
				"FLIP_SWNO(23,24), 0,0,0,0, 0,0, 61, 62, 57, 58), CORE_GAMEDEF(fire, l3) and CORE_CLONEDEF(fire, l2, l3); "
				"src/wpc/s11.c s11_dispS11a, setSSSol, updsol, pia4a_r, SWITCH_UPDATE(s11); src/wpc/core.c core_updateSw; "
				"src/wpc/gen.h GEN_S11A = GEN_S11X (0x100)"
			),
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/system-11.json", "revision": "repository",
			"locator": "System 11 sequential switch/lamp matrices, dedicated diagnostics, Country jumper, A/C mux bank, special solenoids, and 81-88 flipper column",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual",
			"uri": "https://web.archive.org/web/20180814115311id_/https://www.ipdb.org/files/859/Williams_1987_Fire_Instruction_Manual.pdf",
			"original_filename": "Williams_1987_Fire_Instruction_Manual.pdf",
			"sha256": MANUAL_SHA256, "acquired_at": "2026-12-23T08:17:56Z", "source_id": "ipdb.859",
			"locator": (
				"IPDB machine 859 (Williams Fire!, model 556, 1987; machine page https://www.ipdb.org/machine.cgi?id=859, "
				"resource https://www.ipdb.org/files/859/Williams_1987_Fire_Instruction_Manual.pdf) retrieved via Wayback Machine: "
				"75-page Williams FIRE! Instruction Manual 16-556-101 (July 1987) with Section 3 schematics. PDF p. 2 ROM/Jumper & "
				"Solenoid Table; p. 41 displays; p. 48 backbox & bell; pp. 50-54 mechanism assemblies; pp. 55-59 Switches, Switch "
				"Matrix, Lamp Matrix, Lamps, Solenoids/Flashers; pp. 60-61 playfield parts & underside boards; pp. 63-64 cabinet "
				"wiring & solenoids/special switches control diagram; p. 74 back-cover matrix reprints."
			),
			"license": "NOASSERTION", "attribution": "Williams Electronics Games, Inc.; hosted by the Internet Pinball Machine Database",
			"rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.fire.solenoid-table", "PDF page 2 (no folio), FIRE! ROM and Jumper Table and Solenoid Table", "solenoid-table.md"),
				_excerpt("excerpt.fire.switch-matrix", "PDF page 56 (printed FIRE! 51) and back-cover reprint p. 74, FIRE! Switch-Matrix Table", "switch-matrix.md"),
				_excerpt("excerpt.fire.switch-locations", "PDF page 55 (printed FIRE! 50), Switches parts list and drawing callouts", "switch-locations.md"),
				_excerpt("excerpt.fire.lamp-matrix", "PDF page 57 (printed FIRE! 52) and back-cover reprint p. 74, FIRE! Lamp-Matrix Table", "lamp-matrix.md"),
				_excerpt("excerpt.fire.lamp-locations", "PDF page 58 (printed FIRE! 53), Lamps list and drawing callouts", "lamp-locations.md"),
				_excerpt("excerpt.fire.solenoid-flasher-locations", "PDF pages 59, 61, and 64 (printed FIRE! 54, 56, 59), Solenoids/Flashers, underside boards, and control diagram", "solenoid-flasher-locations.md"),
				_excerpt("excerpt.fire.mechanism-assemblies", "PDF pages 41, 48, 50-52, 54, 60, 63, display board, backbox/bell, trough, fireplug, ramps, flames tube, and cabinet wiring", "mechanism-assemblies.md"),
			],
		},
		{
			"id": ROM_TABLE_SOURCE, "kind": "rom_static_analysis", "uri": "internal:evidence/excerpts/williams.fire.1987/rom-name-tables.md",
			"sha256": ROM_U27_L3_SHA256,
			"locator": (
				f"Lamp, switch, and solenoid name tables decoded from fire_u27.l3 (SHA-256 {ROM_U27_L3_SHA256}; fire_l3.zip SHA-256 "
				f"{ROM_L3_ARCHIVE_SHA256}) and compared against fire_l2.zip (SHA-256 {ROM_L2_ARCHIVE_SHA256}). No ROM bytes are committed."
			),
			"license": "NOASSERTION", "attribution": "Decoded locally from the user-authorized ROM corpus; ROM bytes remain external",
			"excerpts": [_excerpt(
				"excerpt.fire.rom-name-tables", "U27 lamp, switch, and solenoid name tables and L-2/L-3 diff summary", "rom-name-tables.md",
				method="mixed", transcribed_by="curator script checked against Switch Levels, Single Lamps, and Coil Test harness displays",
			)],
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH.relative_to(ROOT).as_posix()}",
			"revision": PINMAME_REVISION, "sha256": _file_sha256(RUNTIME_EVIDENCE_PATH),
			"locator": (
				"Pinned LibPinMAME (46e1a01a) runs of fire_l3 from isolated state directories: NVRAM factory initialization, "
				"Coil Test (all 30 A/C, controlled, and special steps), Single Lamps (all 64 steps), Switch Levels (56 of 64 "
				"matrix switches displayed during the 1.0 s hold sweep plus flipper-column copies 82->24 and 84->23; remaining 8 "
				"matrix labels taken from fire_u27.l3), and a gameplay causal probe verifying trough/outhole, center-ramp homing, "
				"special solenoids 19-22, left kickbig, right lockup, and synthetic flippers 45-48."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes and NVRAM remain external",
		},
		{
			"id": VPX_SCRIPT_SOURCE, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/{EXTRACTION_RELATIVE_PATH}/script.vbs",
			"sha256": EMBEDDED_SCRIPT_SHA256,
			"locator": (
				f"Embedded script.vbs of retained Fire! (Williams 1987).vpx (2,502 lines, cGameName = \"fire_l3\", LoadVPM S11.VBS 3.26); "
				f"solenoid callbacks match pinned sverrewl/vpxtable_scripts@{VPXTABLE_SCRIPTS_REVISION[:12]} Fire! (Williams 1987) 2.0.vbs "
				f"(SHA-256 {CORPUS_SCRIPT_SHA256})."
			),
			"license": "NOASSERTION", "attribution": "Community VPX Fire! table authors (retained locally; not redistributed)",
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{TABLE_RELATIVE_PATH}",
			"sha256": TABLE_SHA256,
			"locator": f"Retained VPX table {TABLE_RELATIVE_PATH} ({TABLE_BOUNDS}); geometry source for playfield placements.",
			"license": "NOASSERTION", "attribution": "Community VPX Fire! table authors (retained locally; not redistributed)",
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{EXTRACTION_MANIFEST_RELATIVE_PATH}",
			"sha256": EXTRACTION_MANIFEST_SHA256,
			"locator": f"vpxtool extraction of {TABLE_RELATIVE_PATH} ({EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes).",
			"license": "NOASSERTION", "attribution": "Extracted locally via vpxtool; table assets remain external",
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_LIBRARY_URI,
			"sha256": VPM_S11_SHA256,
			"locator": f"VPinMAME S11.VBS (SHA-256 {VPM_S11_SHA256}) and core.vbs (SHA-256 {VPM_CORE_SHA256}) defining swLRFlip=82 and swLLFlip=84.",
			"license": "BSD-3-Clause", "attribution": "VPinMAME script library contributors",
		},
		{
			"id": PHOTO_SOURCE, "kind": "human_review", "uri": "external:pinmame-review-artifacts/williams.fire.1987/playfield-photos-2026-12-25/manifest.json",
			"sha256": fire_spatial.read_seed("photo-register")["retained_artifacts"]["manifest_sha256"], "acquired_at": "2026-12-25T00:00:00Z",
			"locator": (
				"Fourteen photographs of playfield tops and undersides; the canonical manifest lists every file with its size and "
				"SHA-256, the readers' pixels in reads.json and the three manual pages the callouts were read on included."
			),
			"license": "NOASSERTION", "attribution": "the photographers, by post and advertisement in the excerpt", "rights": "NOASSERTION",
			"excerpts": [_excerpt(
				"excerpt.fire.playfield-photographs", "the fourteen photographs and what each shows", "playfield-photographs.md",
				transcribed_by="curator, read from the photographs",
			)],
		},
		*(
			{
				"id": identifier, "kind": "human_review", "uri": f"internal:{fire_spatial.SEEDS[name]}", "revision": "2026-12-25",
				"sha256": fire_spatial.seed_sha256(name), "locator": locator, "license": "NOASSERTION", "attribution": "pinmame-game-defs curation",
			}
			for identifier, name, locator in (
				(REGISTER_SOURCE, "photo-register", "Holes, slots, inserts and sockets read on a flat scan of the playfield and on photographs, each image fitted to the scan by its own homography"),
				(CAMERA_SOURCE, "photo-cameras", "The sockets above and below the board, located by cameras fitted to photographs"),
				(CALLOUT_SOURCE, "callouts", "Callouts of the manual's three location drawings, read without table data"),
			)
		),
	]


def input_devices() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address, (label, role) in sorted(DEDICATED_LABELS.items()):
		items.append(_device(
			f"switch.{slug(label)}", label, "switch", "pinmame.input.switch", address, "used",
			(CORE_SOURCE, CONTROLLER_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE),
			aliases=[{"namespace": "pinmame.switch", "value": str(address)}],
			roles=[role],
			normally_closed=False,
			physical={"switch_type": "button", "notes": "System 11 cabinet/CPU diagnostic button."},
			spatial=not_applicable("cabinet_or_service", CORE_SOURCE, MANUAL_SOURCE),
		))
	items.append(_device(
		"dip.country-jumper", "Country Jumper (USA/Germany)", "dip_switch", "pinmame.input.dip", 0, "used",
		(CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.dip", "value": "0"}],
		roles=["configuration.country"],
		physical={"notes": "System 11 CPU board country jumper (PIA2 PA7, core_getDip(0)<<7)."},
		spatial=not_applicable("dip_switch", CORE_SOURCE, CONTROLLER_SOURCE),
	))
	for address in range(1, 65):
		col = ((address - 1) // 8) + 1
		row = ((address - 1) % 8) + 1
		col_wire, col_pin, col_trans = SWITCH_COLUMN_WIRING[col]
		row_wire, row_pin = SWITCH_ROW_WIRING[row]
		part, part_desc = SWITCH_PARTS[address]
		wiring = {
			"board": "D-11392-556", "driver_transistor": col_trans,
			"drive_wire": col_wire, "drive_connection": f"{col_pin} (col {col})",
			"return_wire": row_wire, "return_connection": f"{row_pin} (row {row})",
		}
		aliases = [{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.switch", "value": f"{address:02d}"}]
		if address in UNUSED_SWITCHES:
			notes = (
				f"Printed Not Used in the Switch-Matrix Table (PDF p. 56) and Switches list (PDF p. 55); "
				f"ROM Switch Levels names it \"{ROM_SWITCH_NAMES[address]}\"."
			)
			if address == 2:
				notes += " Generic Cabinet Wiring Diagram (PDF p. 63) draws 7SW2 Ball Roll Tilt on this position, but Fire!'s own switch tables mark it Not Used."
			items.append(_device(
				f"switch.matrix-{address}", f"Unused Switch {address}", "switch", "pinmame.input.switch", address, "unused",
				(MANUAL_SOURCE, ROM_TABLE_SOURCE, RUNTIME_SOURCE, CORE_SOURCE),
				aliases=aliases, wiring=wiring, physical={"notes": notes},
				spatial=not_applicable("unused", MANUAL_SOURCE),
			))
			continue
		label = SWITCH_LABELS[address]
		sw_type = SWITCH_TYPES.get(address)
		if sw_type is None and part and part.startswith(MICROSWITCH_PREFIXES):
			sw_type = "microswitch"
		elif sw_type is None:
			sw_type = "leaf"
		if address in SWITCH_LEVELS_UNCONFIRMED_DISPLAY:
			rom_note = f"U27 ROM table: \"{ROM_SWITCH_NAMES[address]}\" (not captured on display during the 1.0 s Switch Levels sweep; active-high polarity follows System 11 uninverted matrix pia4a_r / invSw=0)."
		else:
			rom_note = f"ROM Switch Levels: \"{ROM_SWITCH_NAMES[address]}\". Active at public 1 in Switch Levels (uninverted System 11 matrix -> normally open)."
		notes = (
			f"Manual Switch-Matrix Table: \"{MATRIX_WORDING[address]}\"; Switches list: \"{part_desc}\" (part {part}). "
			f"{rom_note}"
		)
		extra: dict[str, Any] = {}
		refs: tuple[str, ...] = (MANUAL_SOURCE, ROM_TABLE_SOURCE, RUNTIME_SOURCE, CORE_SOURCE)
		if address in CABINET_SWITCH_ROLES:
			extra["roles"] = [CABINET_SWITCH_ROLES[address]]
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE)
			if address in FLIP_SWNO:
				src_addr = 84 if address == FLIP_SWNO[0] else 82
				notes += (
					f" Copied on every update by core_updateSw from flipper-column address {src_addr} (FLIP_SWNO(23,24)); "
					"consumers must drive the flipper-column address rather than this matrix address directly. "
					"The retained VPX script also writes this matrix switch in Table1_KeyDown/KeyUp, which core_updateSw overwrites."
				)
				refs = (MANUAL_SOURCE, ROM_TABLE_SOURCE, RUNTIME_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE, VPM_LIBRARY_SOURCE)
		elif address in SWITCH_OBJECTS:
			obj_name, xy = SWITCH_OBJECTS[address]
			extra["spatial"] = located(f"switch.matrix-{address}", "sensor", [(obj_name, xy, "observed")], *SPATIAL_SOURCES)
			notes += f" Placed at retained VPX {obj_name}."
			if address == 60:
				notes += " Physical Window Assembly (B-11501) wires two 5647-12073-05 microswitches in parallel."
			elif address in (57, 58, 61, 62):
				notes += " Each slingshot has two leaf switches, this scoring one and the kicker's own; the placement is the arm's slot between them."
		else:
			extra["spatial"] = measured(f"switch.matrix-{address}", "sensor")
			notes += f" {MEASURED_SWITCHES[address]}"
			if address in (54, 55, 56):
				notes += " The leaders of callouts 54, 55 and 56 end in the empty apron in the reverse order (PDF p. 55); wires and part numbers name the switches."
		physical: dict[str, Any] = {"switch_type": sw_type, "notes": notes}
		if part:
			physical["part_number"] = part
		items.append(_device(
			f"switch.matrix-{address}", label, "switch", "pinmame.input.switch", address, "used",
			refs, aliases=aliases, normally_closed=False, wiring=wiring, physical=physical, **extra,
		))
	items.extend(flipper_column_inputs(
		flip_swno=FLIP_SWNO,
		flip_swno_text="INITGAMEFULL(fire, ..., FLIP_SWNO(23,24), ...)",
		core_refs=(CORE_SOURCE, CONTROLLER_SOURCE),
		button_refs=(RUNTIME_SOURCE, VPX_SCRIPT_SOURCE, VPM_LIBRARY_SOURCE, MANUAL_SOURCE),
		button_notes={
			"left": (
				"Drives Left Flipper Lane Change (23) via core_updateSw and synthesizes 47/48 while solenoid 23 is on; "
				"S11.VBS binds LeftFlipperKey to swLLFlip (84). Cabinet button SW-10A-48 rests open (normally_closed: false)."
			),
			"right": (
				"Drives Right Flipper Lane Change (24) via core_updateSw and synthesizes 45/46 while solenoid 23 is on; "
				"S11.VBS binds RightFlipperKey to swLRFlip (82). Cabinet button SW-10A-48 rests open (normally_closed: false)."
			),
		},
		unused_notes=vpm_staged_flipper_notes(library="S11.VBS"),
		unused_note_refs=(VPM_LIBRARY_SOURCE,),
		button_normally_closed=False,
	))
	return items


def solenoid_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in range(1, 51):
		identifier = output_id(address)
		aliases = [{"namespace": "pinmame.solenoid", "value": str(address)}]
		if address in VIRTUAL_SOLENOIDS:
			label, avail, vnote = VIRTUAL_SOLENOIDS[address]
			items.append(_device(
				identifier, label, "virtual", "pinmame.output.solenoid", address, avail,
				(CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
				aliases=aliases, physical={"notes": vnote},
				spatial=not_applicable("virtual", CORE_SOURCE, CONTROLLER_SOURCE),
			))
			continue
		if 33 <= address <= 44:
			label = solenoid_platform_label(address)
			note = "Upper-flipper slot unused on System 11." if address <= 36 else "Sound-overlay slot unused on Fire! (S11_SNDOVERLAY not set)."
			items.append(_device(
				identifier, label, "virtual", "pinmame.output.solenoid", address, "unused",
				(CORE_SOURCE, CONTROLLER_SOURCE),
				aliases=aliases, physical={"notes": note},
				spatial=not_applicable("virtual", CORE_SOURCE, CONTROLLER_SOURCE),
			))
			continue
		if address in UNUSED_SOLENOIDS:
			wire, cpu_pin, pf_pin, trans, manual_no = SOLENOID_WIRING[address]
			aliases.append({"namespace": "manual.solenoid", "value": manual_no})
			items.append(_device(
				identifier, UNUSED_SOLENOIDS[address], "coil", "pinmame.output.solenoid", address, "unused",
				(MANUAL_SOURCE, ROM_TABLE_SOURCE, RUNTIME_SOURCE, CORE_SOURCE),
				aliases=aliases,
				wiring={"board": "D-11392-556", "driver_transistor": trans, "drive_wire": wire, "drive_connection": f"{cpu_pin} -> {pf_pin}"},
				physical={"notes": f"Printed Not Used (Spare) in Solenoid Table and Control Diagram; ROM Coil Test sweeps {address} as \"{ROM_SOLENOID_NAMES[address]}\"."},
				spatial=not_applicable("unused", MANUAL_SOURCE),
			))
			continue
		label = SOLENOID_LABELS[address]
		kind = SOLENOID_KINDS.get(address, "coil")
		wire, cpu_pin, pf_pin, trans, manual_no = SOLENOID_WIRING[address]
		aliases.append({"namespace": "manual.solenoid", "value": manual_no})
		wiring = {"board": "D-11392-556", "driver_transistor": trans, "drive_wire": wire, "drive_connection": f"{cpu_pin} -> {pf_pin}"}
		part = SOLENOID_PARTS[address]
		notes = f"Manual Solenoid {manual_no} ({part}); ROM Coil Test: \"{ROM_SOLENOID_NAMES[address]}\"."
		physical: dict[str, Any] = {"part_number": part, "notes": notes}
		if address in SOLENOID_QUANTITIES:
			physical["quantity"] = SOLENOID_QUANTITIES[address]
		extra: dict[str, Any] = {}
		refs: tuple[str, ...] = (MANUAL_SOURCE, ROM_TABLE_SOURCE, RUNTIME_SOURCE, CORE_SOURCE)
		if address in INTERNAL_NONVISUAL_SOLENOID_ROLES:
			extra["roles"] = [INTERNAL_NONVISUAL_SOLENOID_ROLES[address]]
			extra["spatial"] = not_applicable("internal_nonvisual", MANUAL_SOURCE, CORE_SOURCE)
			physical["notes"] += " Mounted on under-playfield Relay Board C-11677-2; selects A-side (1-8) vs C-side (25-32) via Diode Board C-11702."
		elif address in CABINET_SOLENOID_ROLES:
			extra["roles"] = [CABINET_SOLENOID_ROLES[address]]
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE)
			if address == 14:
				physical["notes"] += (
					" Control Diagram (PDF p. 64) labels it \"FLASH LAMP 4 LAMPS CENTER B'BOX (Q07)\" on 6P3-6 "
					"(Solenoid Table prints 8P3-14; wiring-detail disagreement, both place it in the backbox). "
					"The retained VPX script ORs Sol14 with Sol13 onto the playfield Flames proxy; physical classification follows the manual."
				)
				refs = (MANUAL_SOURCE, ROM_TABLE_SOURCE, RUNTIME_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE)
			elif address == 11:
				physical["notes"] += (
					" Wiring-detail disagreement within the manual: Solenoids/Flashers list (PDF p. 59) prints 5580-09555-01 "
					"on Power Supply D-8345, whereas Solenoid Table (PDF p. 2) prints 5580-12145-00 (note 4: Relay Bd C-11677-2/-3) "
					"and Control Diagram (PDF p. 64) prints \"RELAY BOARD GEN ILLUMIN B'BOX\"; all place it on backbox G.I. "
					"Left unbound in the retained VPX script."
				)
			elif address == 32:
				physical["notes"] += " Mounted on top of the backbox (Bell Assembly C-11706)."
			elif address == 8:
				physical["notes"] += " Mounted inside upper-right backbox (B-10686 Knocker Assembly)."
		elif address == 10:
			extra["spatial"] = measured(identifier, "emitter", GI_SOCKETS)
			physical["notes"] += (
				" One relay switches all the G.I. of the playfield. The placements are holes of the bare playfield that light plastics from below; "
				"photographs show bulbs in them or sockets on plain yellow and violet wires, not on the banded wires of the lamp matrix. Two more, "
				"28 and 29, are the small sockets behind the FIRE! logo. The four small holes at the upper slingshots, at (.294, .246), (.332, .290), "
				"(.605, .243) and (.573, .288), and the hole at (.854, .134) are not placed, because no photograph shows clearly what sits in them, "
				"so the total number is not stated."
			)
		elif address == 16:
			extra["spatial"] = located(identifier, "emitter", [(n, xy, "observed") for n, xy in WINDOW_LIGHTS], *SPATIAL_SOURCES)
			physical["notes"] += " Relay on C-11677-2 switching the retained VPX table's 12 window lights (W1-W12) in the 16-window central grid (no manual page prints a separate bulb count for Sol 16, so physical quantity is omitted)."
			refs = (MANUAL_SOURCE, ROM_TABLE_SOURCE, RUNTIME_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE)
		elif address in SOLENOID_PROJECTIONS:
			xy, reason = SOLENOID_PROJECTIONS[address]
			extra["spatial"] = located(identifier, "effect", [("projection", xy, "observed")], *SPATIAL_SOURCES)
			physical["notes"] += f" Projected onto {reason}."
		elif address in MEASURED_COILS:
			extra["spatial"] = measured(identifier, "effect")
			physical["notes"] += f" Placed at {MEASURED_COILS[address]}."
		elif address in SOLENOID_OBJECTS:
			objs = SOLENOID_OBJECTS[address]
			extra["spatial"] = located(identifier, "effect", [(n, xy, "observed") for n, xy in objs], *SPATIAL_SOURCES)
			physical["notes"] += f" Placed at retained VPX {objs[0][0]}."
		else:
			count, note = FLASHER_SOCKETS[address]
			extra["spatial"] = measured(identifier, "emitter", count)
			physical["notes"] += f" {note} The table's building glow lights are not sockets."
		items.append(_device(
			identifier, label, kind, "pinmame.output.solenoid", address, "used",
			refs, aliases=aliases, wiring=wiring, physical=physical, **extra,
		))
	return items


def lamp_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in range(1, 65):
		col = ((address - 1) // 8) + 1
		row = ((address - 1) % 8) + 1
		col_wire, col_pin, col_trans = LAMP_COLUMN_WIRING[col]
		row_wire, row_pin, row_trans = LAMP_ROW_WIRING[row]
		wiring = {
			"board": "D-11392-556", "driver_transistor": col_trans,
			"drive_wire": col_wire, "drive_connection": f"{col_pin} (col {col})",
			"return_wire": row_wire, "return_connection": f"{row_pin} (row {row})",
			"return_component": row_trans,
		}
		aliases = [{"namespace": "pinmame.lamp", "value": str(address)}, {"namespace": "manual.lamp", "value": f"{address:02d}"}]
		if address in UNUSED_LAMPS:
			items.append(_device(
				f"lamp.matrix-{address}", f"Unused Lamp {address}", "lamp", "pinmame.output.lamp", address, "unused",
				(MANUAL_SOURCE, ROM_TABLE_SOURCE, RUNTIME_SOURCE, CORE_SOURCE),
				aliases=aliases, wiring=wiring,
				physical={"notes": (
					"Both copies of the Lamp-Matrix Table print it Not Used and the ROM's Single Lamps names it \"NOT USED\". The Lamps list "
					"(PDF p. 58) prints a second \"Buildings (Right Lockup)\" lamp, and its callout ends in empty space. The building board at the right "
					"lockup carries one lamp and one flash lamp on two machines, and no RED-YEL wire of row 4 reaches it."
				) if address == 60 else "Printed Not Used in both Lamp-Matrix Table and Lamps list; ROM Single Lamps names it \"NOT USED\"."},
				spatial=not_applicable("unused", MANUAL_SOURCE, *([PHOTO_SOURCE] if address == 60 else [])),
			))
			continue
		label = LAMP_LABELS[address]
		notes = f"ROM Single Lamps: \"{ROM_LAMP_NAMES[address]}\"."
		if address == 51:
			notes += " Printed Not Used in the Lamp-Matrix Table (PDF pp. 57, 74), but positively listed and drawn on PDF p. 58 (\"Buildings (Upr L corner)\") and named \"UL CORN BUILDIN\" in fire_u27.l3; recorded used."
		physical: dict[str, Any] = {"notes": notes}
		if address in DOUBLE_LAMPS:
			physical["quantity"] = 2
			physical["notes"] += " Marked [2] Double Lamps in the Lamp-Matrix Table."
		extra: dict[str, Any] = {}
		if address in LAMP_LIGHTS:
			entries = [(n, xy, "observed") for n, xy in LAMP_LIGHTS[address]]
			extra["spatial"] = located(f"lamp.matrix-{address}", "emitter", entries, *SPATIAL_SOURCES)
			physical["notes"] += " Placed at retained VPX " + ", ".join(n for n, _ in LAMP_LIGHTS[address]) + "."
		else:
			count, note = MEASURED_LAMPS[address]
			extra["spatial"] = measured(f"lamp.matrix-{address}", "emitter", count)
			physical.setdefault("quantity", count)
			physical["notes"] += f" {note}"
		items.append(_device(
			f"lamp.matrix-{address}", label, "lamp", "pinmame.output.lamp", address, "used",
			(MANUAL_SOURCE, ROM_TABLE_SOURCE, RUNTIME_SOURCE, CORE_SOURCE),
			aliases=aliases, wiring=wiring, physical=physical, **extra,
		))
	return items


def displays() -> list[dict[str, Any]]:
	def display(identifier: str, label: str, index: int, start: int) -> dict[str, Any]:
		return {
			"id": identifier, "label": label, "kind": "segment", "controller_index": index, "segment_start": start,
			"width": 7, "height": 1, "physical_location": "cabinet_or_service",
			"spatial": not_applicable("cabinet_or_service", CORE_SOURCE, MANUAL_SOURCE),
			"provenance": provenance(CORE_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE),
		}
	return [
		display("display.player-1", "Player 1 score, seven 16-segment alphanumeric characters (DSPY1, 5670-10873-00, on D-11610 display board)", 0, 1),
		display("display.player-2", "Player 2 score, seven 16-segment alphanumeric characters (DSPY2, 5670-10873-00, on D-11610 display board)", 1, 9),
		display("display.player-3", "Player 3 score, seven 7-segment digits (DSPY3, 5670-09439-00, on D-11610 display board)", 2, 21),
		display("display.player-4", "Player 4 score, seven 7-segment digits (DSPY4, 5670-09439-00, on D-11610 display board)", 3, 29),
	]


def mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str, assembly: str | None = None) -> dict[str, Any]:
		record: dict[str, Any] = {
			"id": identifier, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors,
			"behavior": behavior, "provenance": provenance(*refs),
		}
		if assembly:
			record["assembly_part_number"] = assembly
		return record

	m = (MANUAL_SOURCE, RUNTIME_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE)
	return [
		mechanism(
			"mechanism.trough", "Outhole, three-ball trough, and shooter-lane feeder", "kicker",
			[output_id(1), output_id(2)], ["switch.matrix-10", "switch.matrix-54", "switch.matrix-55", "switch.matrix-56", "switch.matrix-25"],
			"Drained balls close Outhole (10) and are kicked by Solenoid 1 (AE-23-800-01) into the three-ball trough (switches 56 right/#1, "
			"55 mid/#2, 54 left/#3, which stand on two plates one behind the other). Solenoid 2 (C-9638, AE-23-800-03) feeds the rightmost ball into the shooter lane (switch 25).",
			*m, assembly="B-8039 / B-8644 / C-9638",
		),
		mechanism(
			"mechanism.left-raising-ramp", "Left raising ramp", "diverter",
			[output_id(3), output_id(4)], ["switch.matrix-41", "switch.matrix-37", "switch.matrix-39"],
			"Raise coil Solenoid 3 (AE-24-900-02) lifts Left Ramp (B-11502) onto its mechanical L Crank Lock; release coil Solenoid 4 "
			"(SM-26-600-DC) unlatches it so gravity lowers it onto Left Ramp Down microswitch 41 (5647-12001-00).",
			*m, assembly="B-11502 / B-11304",
		),
		mechanism(
			"mechanism.right-raising-ramp", "Right raising ramp", "diverter",
			[output_id(7), output_id(29)], ["switch.matrix-42", "switch.matrix-38", "switch.matrix-40"],
			"Raise coil Solenoid 7 (AE-24-900-02) lifts Right Ramp (B-11503) onto its mechanical L Crank Lock; A/C-multiplexed release coil "
			"Solenoid 29 (05C, SM-26-600-DC) unlatches it so gravity lowers it onto Right Ramp Down microswitch 42 (5647-12001-00).",
			*m, assembly="B-11503 / B-11304",
		),
		mechanism(
			"mechanism.center-ladder-ramp", "Center motorized ladder ramp and swinging windows", "motorized",
			[output_id(9)], ["switch.matrix-59", "switch.matrix-63", "switch.matrix-60"],
			"Solenoid 9 (relay on C-11677-3) powers the 14-7944 10 rpm motor and cam (03-79030-1) raising and lowering Ladder Ramp (B-11485) "
			"between limit switches 59 (Center Ramp Down, 17-1012) and 63 (Center Ramp Up, 17-1074). The ROM drives Sol 9 at boot until 59 closes. "
			"Swinging Window Assembly (B-11501) at the top closes parallel microswitches wired to switch 60.",
			*m, assembly="B-11485 / B-11486 / B-11501",
		),
		mechanism(
			"mechanism.fireplug", "Fireplug alternating-latch center post", "other",
			[output_id(5)], ["switch.matrix-26"],
			"Single coil Solenoid 5 (AE-23-800-06) drives flat-cam alternating-latch plunger (B-11662 / 03-8090) between the lower flippers, "
			"toggling the post between raised and retracted on each pulse. Roller microswitch 26 (5647-12073-06) closes when the post is down.",
			*m, assembly="C-11661",
		),
		mechanism(
			"mechanism.flames-tube", "Rotating flames tube and internal lamps", "motorized",
			[output_id(13)], [],
			"Solenoid 13 (relay on C-11677-3) switches both the 14-7944 10 rpm drum motor (B-11492) and two internal #1683 28V lamps (B-11715).",
			*m, assembly="B-11492 / B-11715",
		),
		mechanism(
			"mechanism.lockups", "Left Kickbig and Right Lockup ball ejects", "kicker",
			[output_id(15), output_id(6)], ["switch.matrix-49", "switch.matrix-50", "switch.matrix-52", "switch.matrix-53"],
			"Left Kickbig (B-11051-R, Solenoid 15 AE-23-800-03) ejects balls from switches 49 (top) and 50 (bottom); Right Lockup (C-9638, "
			"Solenoid 6 AE-23-800-02) ejects balls from switches 52 (middle) and 53 (bottom).",
			*m, assembly="B-11051-R / C-9638",
		),
		mechanism(
			"mechanism.slingshots", "Four playfield slingshots (upper and lower pairs)", "other",
			[output_id(19), output_id(20), output_id(21), output_id(22)],
			["switch.matrix-61", "switch.matrix-62", "switch.matrix-57", "switch.matrix-58"],
			"Four B-9463 kicker assemblies wired as Special Solenoids 19-22 (sxx.ssSw = {0,0,61,62,57,58}): Upper Left (19/61, AE-24-900-02), "
			"Upper Right (20/62, AE-24-900-02), Lower Left (21/57, AE-23-800-03), and Lower Right (22/58, AE-23-800-03).",
			*m, assembly="B-9463",
		),
		mechanism(
			"mechanism.flippers", "Lower flippers (cabinet-wired)", "other",
			[], ["switch.matrix-23", "switch.matrix-24"],
			"Two lower flippers (C-11626-L-4 / -R-4, FL11630-50VDC) wired directly from cabinet buttons SW-10A-48 through flipper power supply "
			"C-9939-554 and gated by Solenoid 23. PinMAME copies flipper-column buttons 84/82 into lane-change switches 23/24 and fabricates 45-48.",
			*m, assembly="C-11626-L-4 / C-11626-R-4",
		),
		mechanism(
			"mechanism.backbox-bell-and-knocker", "Backbox fire bell and knocker", "other",
			[output_id(32), output_id(8)], [],
			"A/C pair 08 drives Knocker (8, AE-23-800-03, B-10686 inside upper-right backbox) on the A side and Bell Striker (32, AE-23-800-02, "
			"C-11706 mounted on top of the backbox) on the C side.",
			*m, assembly="C-11706 / B-10686",
		),
	]


def relationships() -> list[dict[str, Any]]:
	items = [
		{
			"id": f"relationship.switch-{sw}-fires-special-{coil}", "kind": "direct",
			"source": f"switch.matrix-{sw}", "destination": output_id(coil),
			"provenance": provenance(CORE_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE),
		}
		for coil, sw in sorted(SPECIAL_SWITCHES.items()) if sw
	]
	return items + flipper_column_relationships(
		flip_swno=FLIP_SWNO,
		matrix_ids={23: "switch.matrix-23", 24: "switch.matrix-24"},
		refs=(CORE_SOURCE, RUNTIME_SOURCE),
	)


def conflicts() -> list[dict[str, Any]]:
	return []


def drivers() -> list[dict[str, Any]]:
	catalog = load_json(ROOT / "catalog/pinmame.json")
	by_id = {record["id"]: record for record in catalog["drivers"]}
	items = []
	for driver_id in DRIVER_IDS:
		record = by_id[driver_id]
		item = {key: record[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if record.get("clone_of"):
			item["clone_of"] = record["clone_of"]
		compatibility, notes = DRIVER_COMPATIBILITY[driver_id]
		item["physical_compatibility"] = compatibility
		item["variant_notes"] = notes
		items.append(item)
	return items


SPATIAL_BLOCKERS = [
	"Building lamps 51-56 at the rear edge: their callouts end in empty space, and no two photographs with enough controls show the stripped rear. A second photograph of the building boards from another side, with twelve or more points of the playfield in it, would settle them.",
	"Building lamps 57-59 at the left kickbig and the right lockup: one photograph shows the lamps clearly. A second one of the same boards from another side, with twelve or more points of the playfield in it, would settle them.",
	"Socket 1 of flasher 27 under the RESCUE SHOT window: one photograph shows its mouth. A second underside photograph past the ladder motor would settle it.",
	"G.I. sockets 9 and 12 at the rear: one photograph shows their bulbs, beyond its controls. A top view of the bare or stripped rear edge would settle them.",
]


def _build() -> tuple[dict[str, Any], dict[str, Any]]:
	definition = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Fire!", "manufacturer": "Williams", "year": 1987, "kind": "physical_pinball",
			"model_number": "556", "ipdb_id": 859, "opdb_id": "G41Lo-MJp3y",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx", "provenance": provenance(VPX_TABLE_SOURCE)},
		},
		"coverage": {
			"status": STATUS,
			"missing": ["spatial_placement"],
			"dimensions": {
				"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated",
				"physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated",
				"recreation_knowledge": "validated", "display_inventory": "validated", "spatial_placement": "observed",
			},
		},
		"controller": {"platform": "pinmame.system-11", "hardware_generation": "0x100", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": input_devices(),
		"outputs": solenoid_outputs() + lamp_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": source_records(),
		"knowledge": {"path": KNOWLEDGE_PATH, "status": "complete"},
		"conflicts": conflicts(),
	}
	figures = fire_spatial.apply(definition)
	assert bool(unresolved_conflicts(definition)) == ("unresolved_conflicts" in definition["coverage"]["missing"])
	identifiers = [device["id"] for device in definition["inputs"] + definition["outputs"]]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"Fire! device identifiers are not unique: {duplicates}")
	return definition, figures


def build() -> dict[str, Any]:
	return _build()[0]


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Fire! retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest",
		"version": 1,
		"files": [
			{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)}
			for path in paths
		],
	}


def configured_vpx_sources_root(*, required: bool) -> Path | None:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		if required:
			raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained Fire! extraction")
		return None
	return Path(value).expanduser().resolve()


def write_extraction_manifest(source_root: Path) -> Path:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	write_json(manifest_path, build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH))
	return manifest_path


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"Fire! retained extraction manifest is missing: {manifest_path}")
	if _file_sha256(manifest_path) != EXTRACTION_MANIFEST_SHA256:
		raise RuntimeError(f"Fire! retained extraction manifest is not the pinned one: {manifest_path}")
	actual = load_json(manifest_path)
	if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)):
		raise RuntimeError("Fire! retained extraction manifest does not match the extracted files")
	if len(actual["files"]) != EXTRACTION_FILE_COUNT:
		raise RuntimeError(f"Fire! retained extraction file count mismatch: {len(actual['files'])} != {EXTRACTION_FILE_COUNT}")
	return actual


def build_spatial_report(definition: dict[str, Any], figures: dict[str, Any]) -> dict[str, Any]:
	located_inputs, located_outputs, omitted_inputs, omitted_outputs = [], [], [], []
	na_inputs: dict[str, list[int]] = {}
	na_outputs: dict[str, list[dict[str, Any]]] = {}
	statuses: dict[str, int] = {}
	placement_count = 0
	for device in definition["inputs"]:
		spatial = device.get("spatial")
		if spatial is None:
			omitted_inputs.append(device["binding"]["device"])
		elif spatial["status"] == "not_applicable":
			na_inputs.setdefault(spatial["reason"], []).append(device["binding"]["device"])
		else:
			located_inputs.append(device["binding"]["device"])
			for item in spatial["placements"]:
				placement_count += 1
				statuses[item["provenance"]["status"]] = statuses.get(item["provenance"]["status"], 0) + 1
	for device in definition["outputs"]:
		binding = {"group": device["binding"]["group"], "address": device["binding"]["device"]}
		spatial = device.get("spatial")
		if spatial is None:
			omitted_outputs.append(binding)
		elif spatial["status"] == "not_applicable":
			na_outputs.setdefault(spatial["reason"], []).append(binding)
		else:
			located_outputs.append(binding)
			for item in spatial["placements"]:
				placement_count += 1
				statuses[item["provenance"]["status"]] = statuses.get(item["provenance"]["status"], 0) + 1
	unvalidated = sorted(
		item["id"] for collection in ("inputs", "outputs") for device in definition[collection]
		for item in (device.get("spatial") or {}).get("placements", []) if item["provenance"]["status"] != "validated"
	)
	return {
		"format": "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": MACHINE_ID,
		"status": "observed",
		"blockers": SPATIAL_BLOCKERS,
		"coordinate_convention": {
			"space": "playfield",
			"source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": f"x/{PLAYFIELD_WIDTH}; 0=left, 1=right",
			"y": f"y/{PLAYFIELD_HEIGHT}; 0=rear/backglass, 1=apron/player",
		},
		"extraction": {"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "source_ref": VPX_EXTRACTION_SOURCE},
		"source_hashes": {
			"embedded_script_sha256": EMBEDDED_SCRIPT_SHA256, "known_working_script_sha256": CORPUS_SCRIPT_SHA256,
			"manual_sha256": MANUAL_SHA256, "table_sha256": TABLE_SHA256,
		},
		"placement_count": placement_count,
		"placement_status_counts": dict(sorted(statuses.items())),
		"unvalidated_placements": unvalidated,
		"resolved_input_addresses": sorted(located_inputs),
		"resolved_output_bindings": sorted(located_outputs, key=lambda item: (item["group"], item["address"])),
		"not_applicable_inputs": {reason: sorted(values) for reason, values in sorted(na_inputs.items())},
		"not_applicable_outputs": {reason: sorted(values, key=lambda item: (item["group"], item["address"])) for reason, values in sorted(na_outputs.items())},
		"omitted_inputs": sorted(omitted_inputs),
		"omitted_outputs": sorted(omitted_outputs, key=lambda item: (item["group"], item["address"])),
		"projections": (
			[{"group": "pinmame.output.solenoid", "address": address, "reason": f"Projected onto {reason}."} for address, (_, reason) in sorted(SOLENOID_PROJECTIONS.items())]
			+ [{"group": "pinmame.output.solenoid", "address": address, "reason": f"Placed at {reason}."} for address, reason in sorted(MEASURED_COILS.items())]
		),
		"excluded_object_classes": [
			"LightBuilding2/2a, LightBuilding3/3a, LightBuilding5/5a, LightBuilding8/8a, LightCenterBuilding/a/b, CenterBuildingGlow1-3, F128: shared glow helpers, not physical sockets",
			"Flasher objects (FlSol30, FlSol31, gi13-gi16, Building6Glow, etc.): render/reflection sprites, never physical sockets",
			"GI11, GI12, GILogo: GI lights with show_bulb_mesh=False",
			"StartControl, StopControl, TRBallDrop1, TRBallDrop2: VPX ball-control and sound triggers with no switch binding",
		],
		"unresolved": sorted(fire_spatial.OPEN),
		**fire_spatial.report(figures),
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	lines = [
		"# Fire! (Williams, 1987) spatial review",
		"",
		f"Status: {report['status']}. The machine record stays `partial` at `machines/partial/williams/fire-1987.json` "
		f"with `coverage.missing = [\"spatial_placement\"]`.",
		"",
		f"Geometry source: retained `{TABLE_RELATIVE_PATH}` (SHA-256 `{TABLE_SHA256}`), bounds `{TABLE_BOUNDS}`. "
		f"Normalized via x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}, rounded to at most six decimal places.",
		"",
		"## Explicit projections",
		"",
	]
	for entry in report["projections"]:
		short = "Switch" if entry["group"] == "pinmame.input.switch" else "Solenoid"
		lines.append(f"- {short} {entry['address']}: {entry['reason']}")
	lines += [
		"",
		"## Counts",
		"",
		f"- Placements: {report['placement_count']} ({', '.join(f'{k} {v}' for k, v in report['placement_status_counts'].items())})",
		f"- Located input addresses: {len(report['resolved_input_addresses'])}",
		f"- Located output bindings: {len(report['resolved_output_bindings'])}",
		f"- Inputs with omitted spatial: {len(report['omitted_inputs'])}",
		f"- Outputs with omitted spatial: {len(report['omitted_outputs'])}",
		"",
		"## Blockers",
		"",
	] + [f"- {b}" for b in report["blockers"]]
	return "\n".join(lines + fire_spatial.render(report)) + "\n"


def generate(root: Path = ROOT) -> Path:
	stale = root / STALE_DEFINITION_PATH.relative_to(ROOT)
	if stale.exists():
		if STATUS != "author_ready":
			raise RuntimeError(f"refusing to replace the author-ready Fire! definition with a {STATUS} one: {stale}")
		stale.unlink()
	definition, figures = _build()
	write_json(root / DEFINITION_PATH.relative_to(ROOT), definition)
	write_json(root / SEED_PATH.relative_to(ROOT), definition)
	report = build_spatial_report(definition, figures)
	write_json(root / SPATIAL_REPORT_PATH.relative_to(ROOT), report)
	write_text(root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT), render_spatial_report(report))
	return root / DEFINITION_PATH.relative_to(ROOT)


def check(root: Path = ROOT) -> None:
	definition_path = root / DEFINITION_PATH.relative_to(ROOT)
	seed_path = root / SEED_PATH.relative_to(ROOT)
	if (root / STALE_DEFINITION_PATH.relative_to(ROOT)).exists():
		raise RuntimeError(f"Fire! is recorded {STATUS} but a stale artifact exists at {STALE_DEFINITION_PATH}")
	definition, figures = _build()
	expected = canonical_bytes(definition)
	if not definition_path.is_file() or definition_path.read_bytes() != expected:
		raise RuntimeError(f"Fire! definition drifted from its deterministic curator: {definition_path}")
	if not seed_path.is_file() or seed_path.read_bytes() != expected:
		raise RuntimeError(f"Fire! seed is not byte-identical to the definition: {seed_path}")
	report = build_spatial_report(definition, figures)
	report_path = root / SPATIAL_REPORT_PATH.relative_to(ROOT)
	markdown_path = root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT)
	if not report_path.is_file() or report_path.read_bytes() != canonical_bytes(report):
		raise RuntimeError(f"Fire! spatial audit drifted from its deterministic curator: {report_path}")
	if not markdown_path.is_file() or markdown_path.read_text(encoding="utf-8") != render_spatial_report(report):
		raise RuntimeError(f"Fire! spatial review drifted from its deterministic curator: {markdown_path}")
	print("Fire! definition, seed, and spatial audit match the deterministic curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	mode.add_argument("--write-extraction-manifest", action="store_true")
	mode.add_argument("--verify-extraction", action="store_true")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		p = write_extraction_manifest(source_root)
		print(f"Fire! extraction manifest written: {p} (sha256={_file_sha256(p)})")
	elif args.verify_extraction:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		verify_extraction_manifest(source_root)
		print("Fire! retained extraction matches its pinned manifest.")
	elif args.check:
		check(ROOT)
	else:
		print(f"Wrote {generate(ROOT)}")


if __name__ == "__main__":
	main()
