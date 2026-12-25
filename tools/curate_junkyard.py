"""Curate the physical Williams Junk Yard (1996) machine definition.

The builder is side-effect free and deterministic: labels and wiring are
literals here, and every position comes from the evidence seeds, so regeneration
reproduces the canonical artifact byte-for-byte without reading the external
evidence roots. ``--check`` refuses drift, ``--regenerate`` is the only path that
writes the canonical definition and its pinned seed, and ``--verify-extraction``
compares the seeds with the retained table, drawings and photographs.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
from pathlib import Path
from typing import Any

import drawing_callouts
import junkyard_gi
import photo_fit
import playfield_register
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text


ROOT = Path(__file__).resolve().parents[1]
PARTIAL_PATH = ROOT / "machines/partial/williams/junkyard-1996.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/williams/junkyard-1996.json"
DEFINITION_PATH = PARTIAL_PATH
SEED_PATH = ROOT / "tools/seeds/williams/junkyard-1996.json"
POSITIONS_PATH = ROOT / "tools/seeds/williams/junkyard-1996-positions.json"
CALLOUTS_PATH = ROOT / "tools/seeds/williams/junkyard-1996-callouts.json"
PHOTOGRAPH_FITS_PATH = ROOT / "tools/seeds/williams/junkyard-1996-photograph-fits.json"
REGISTER_PATH = ROOT / "tools/seeds/williams/junkyard-1996-photo-register.json"
GI_PATH = ROOT / "tools/seeds/williams/junkyard-1996-gi-strings.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/williams/junkyard-1996.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/williams/junkyard-1996.md"

PINMAME_REVISION = "8371478a7640f1896dcdf565aed340dc5df989ba"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-wpc-95"
MANUAL_SOURCE = "manual.williams.junkyard.1996"
VPX_TABLE_SOURCE = "vpx-table.junkyard-mfuegemann"
VPX_SCRIPT_SOURCE = "vpx-script.junkyard-mfuegemann"
VPX_EXTRACTION_SOURCE = "vpx-extraction.junkyard-mfuegemann"
CALLOUT_SOURCE = "drawing-callouts.junkyard.2026-12-24"
UNDERSIDE_SOURCE = "photograph.junkyard-underside-3651580"
PHOTOS_SOURCE = "photographs.junkyard-owner"
REGISTER_SOURCE = "photographs.junkyard-bare-boards"
WIRES_SOURCE = "photographs.junkyard-wired-undersides"
EVIDENCE_FOLDERS = {
	"photos": "4fea3a24964ac2a191210c27144e50c6f45d14f24bb87ec2f6a859e41ce59a48",
	"underside-check": "3654704e2babdc89f97e6dae5e4985ed3848b6834770e8dc6212560b42a68692",
	"strings-and-holes": "51ae95cc9c4711f6806e907716e0b34c6fd42b74ad77652cf18137998e814d9f",
}
PHOTOS_EXCERPT_PATH = "evidence/excerpts/williams.junkyard.1996/owner-photographs.md"
WIRES_EXCERPT_PATH = "evidence/excerpts/williams.junkyard.1996/general-illumination-wires.md"
RUNTIME_SOURCES = {
	"jy_12": "runtime.junkyard.jy-12.switch-edges",
	"jy_11": "runtime.junkyard.jy-11.switch-edges",
	"jy_03": "runtime.junkyard.jy-03.switch-edges",
}

TABLE_SHA256 = "8ff2c1c8ae3457a4b88ff2207bc506d07435b049343301ded4dbf8e855bef07f"
SCRIPT_SHA256 = "b583aed396fea3cf6e2f862fdb51989aa01a99e624bbae8b30e8aeba7eeb4033"
MANUAL_SHA256 = "08819a08990c61070c4a3a99a4d5f00d9d082b6d00477ffaf9b0a58fddce3fe1"

EXTRACTION_RELATIVE_PATH = Path("williams/junkyard-1996/extracted-vpxtool")
EXTRACTION_MANIFEST_RELATIVE_PATH = Path("williams/junkyard-1996/extracted-vpxtool.manifest.json")
EXTRACTION_MANIFEST_SHA256 = "bb9b127b90d2e892f18707933288e15a080819e7d27cefaf787ee04379adbdbc"
EXTRACTION_FILE_COUNT = 1008
EXTRACTION_TOTAL_BYTES = 299118752

TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2162"
TABLE_WIDTH = 952.0
TABLE_HEIGHT = 2162.0


DRIVER_IDS = ("jy_12", "jy_12c", "jy_11", "jy_03")
DRIVER_COMPATIBILITY = {
	"jy_12": (
		"identical",
		"Williams production 1.2 game ROM (DCS sound) shipped with the physical machine; the retained "
		"known-working script binds this exact driver (cGameName = \"jy_12\"). Pinned PinMAME's own "
		"libpinmame.h comment names GEN_WPC95 \"Integrated boards, Congo 3/96 - Cactus Canyon 2/99\", i.e. "
		"Junk Yard is part of the same integrated-board WPC-95 hardware generation as the other machines in "
		"that era.",
	),
	"jy_12c": (
		"compatible",
		"Williams 1.2C Competition MOD (2019), a community ruleset built on the 1.2 game ROM that runs on "
		"the identical physical hardware and addresses; a later firmware revision of the same physical "
		"machine with no controller-address or playfield change.",
	),
	"jy_11": (
		"identical",
		"Williams 1.1 game ROM; an earlier firmware revision of the same physical machine with no "
		"controller-address or playfield change.",
	),
	"jy_03": (
		"identical",
		"Williams 0.3 Prototype game ROM; a prototype firmware revision of the same physical machine with "
		"no controller-address or playfield change.",
	),
}

# --- Printed switch matrix (manual page 2-34 wiring, 2-35 parts list).
SWITCH_LABELS = {
	11: "Toaster Gun", 12: "Rebound Switch", 13: "Start Button", 14: "Plumb Bob Tilt",
	15: "Top Left Crane", 16: "Left Outlane", 17: "Left Return Lane", 18: "Shooter Lane",
	21: "Slam Tilt", 22: "Coin Door Closed", 23: "Not Used", 24: "Always Closed",
	25: "Not Used", 26: "Right Return Lane", 27: "Right Outlane", 28: "Crane Down",
	31: "Trough Eject", 32: "Trough Ball 1", 33: "Trough Ball 2", 34: "Trough Ball 3",
	35: "Trough Ball 4", 36: "Lock Up 2", 37: "Lock Up 1", 38: "Top Right Crane",
	41: "Past Spinner", 42: "In The Sewer", 43: "Lock Jam", 44: "Past Crane",
	45: "Ramp Exit", 46: "Car Target 1 (Left)", 47: "Car Target 2", 48: "Car Target 3",
	51: "Left Slingshot", 52: "Right Slingshot", 53: "Car Target 4", 54: "Car Target 5 (Right)",
	55: "Not Used", 56: "Lower Left 3-Bank Bottom", 57: "Lower Left 3-Bank Middle", 58: "Lower Left 3-Bank Top",
	61: "Upper Right 3-Bank Bottom", 62: "Upper Right 3-Bank Middle", 63: "Upper Right 3-Bank Top",
	64: "Upper Left 3-Bank Bottom", 65: "Upper Left 3-Bank Middle", 66: "Upper Left 3-Bank Top",
	67: "Bowl Entry", 68: "Bowl Exit",
	71: "Ramp Entry", 72: "Scoop Down", 73: "Scoop Made", 74: "Dog Entry", 75: "Not Used",
	76: "Right 3-Bank Bottom", 77: "Right 3-Bank Middle", 78: "Right 3-Bank Top",
	81: "Not Used", 82: "Not Used", 83: "Not Used", 84: "Not Used",
	85: "Not Used", 86: "Not Used", 87: "Not Used", 88: "Not Used",
}

UNUSED_MATRIX_ADDRESSES = {23, 25, 55, 75, 81, 82, 83, 84, 85, 86, 87, 88}

# Opto construction per the Switch Locations parts list (2-35). Column 3 rows 1-7 (31-37) carry the
# trough and lock-up optos (A-18617-1/A-18618-1 for 31-35, A-16908/A-16909 for 36-37); column 4 rows 1-4
# (41-44) carry the A-16908/A-16909 opto pair for Past Spinner, In The Sewer, Lock Jam, and Past Crane.
OPTO_SWITCHES = {31, 32, 33, 34, 35, 36, 37, 41, 42, 43, 44}
# The subset of opto addresses that PinMAME's jyGameData inverted-switch mask actually normalizes
# (column 3 = 0x7f covers rows 1-7 = 31-37; column 4 = 0x07 covers rows 1-3 = 41-43). Switch 44
# (Past Crane) is opto-constructed but NOT in this set; the ROM's own T.1 SWITCH EDGES test reads
# public 44 = 1 as active, so the unnormalized address is correct and its matrix contact rests open.
NORMALIZED_OPTO_SWITCHES = {31, 32, 33, 34, 35, 36, 37, 41, 42, 43}

# What each switch around the crane is, from the manual's crane parts lists (2-20, 2-29), the Upper
# Playfield Parts list and drawing (2-30, 2-31) and the Switch Locations drawing (2-35). Only 28 and the
# five wrecking-ball targets belong to the crane mechanism.
WRECKING_BALL_TARGETS = (46, 47, 48, 53, 54)
CRANE_AREA_NOTES = {
	28: (
		"The Micro Mini Switch (5647-12693-31, sub-item 1 m) of the Moving Crane Assembly A-21523 on the "
		"Wrecking Ball & Back Panel Assembly parts list, 2-20); the Switch Locations drawing runs its leader "
		"to the crane mount on the top rail. It reports the crane arm lowered: the retained script sets it "
		"when the arm finishes dropping and clears it when the arm reaches the top."
	),
	15: (
		"A red standup target: part A-18530-4 is item 24 (Red Standup Target) of the Upper Playfield Parts "
		"list (2-30), whose drawing calls it out twice on the target arc around the top of the centre "
		"channel, and the Switch Locations drawing puts 15 at the top of that arc, left of the channel. "
		"Neither crane parts list (2-20, 2-29) includes it, so it is a playfield target, not a crane "
		"position switch; the retained table models it as a hit target (switch15_Hit pulses it)."
	),
	38: (
		"A red standup target: part A-18530-4 is item 24 (Red Standup Target) of the Upper Playfield Parts "
		"list (2-30), whose drawing calls it out twice on the target arc around the top of the centre "
		"channel, and the Switch Locations drawing puts 38 at the top of that arc, right of the channel. "
		"Neither crane parts list (2-20, 2-29) includes it, so it is a playfield target, not a crane "
		"position switch; the retained table models it as a hit target (switch38_Hit pulses it)."
	),
	44: (
		"The Switch Locations drawing runs its leader to a switch body on the lane at the top left, between "
		"the large round assembly and the target arc, and the retained table models it as a lane trigger "
		"(Switch44, on the CentreLane surface) before the CraneHole kickout. No retained source ties it to "
		"the crane arm, so it is not a crane position switch."
	),
}
for _address in WRECKING_BALL_TARGETS:
	CRANE_AREA_NOTES[_address] = (
		"One of the five target switches of the Wreck Ball Target Assembly A-21247 (2-29), an arc of "
		"targets around the hanging wrecking ball that registers its swing; that drawing's wire labels "
		"give exactly 46-48 and 53-54, the five switches the Switch Locations page footnotes ABOVE CRANE. "
		"The retained table models the same arc: a hidden pendulum below the apron strikes walls "
		"SWCar1-SWCar5, which pulse 46, 47, 48, 53 and 54, and the script copies its swing onto the "
		"visible wrecking ball. Its placement is the car toy on that target (P_Car primitive)."
	)

# Pulsed switches from the retained known-working script (vpmTimer.PulseSw / Controller.Switch setters).
PULSED_SWITCHES = {12, 16, 17, 18, 26, 27, 28, 41, 42, 44, 45, 46, 47, 48, 51, 52, 61, 62, 63, 64, 65, 66, 72, 73, 76, 77, 78}

SWITCH_TYPES = {
	11: "microswitch", 12: "microswitch", 13: "button", 14: "tilt", 15: "microswitch",
	16: "microswitch", 17: "microswitch", 18: "microswitch",
	21: "leaf", 22: "microswitch", 24: "other", 26: "microswitch", 27: "microswitch", 28: "microswitch",
	31: "opto", 32: "opto", 33: "opto", 34: "opto", 35: "opto", 36: "opto", 37: "opto", 38: "microswitch",
	41: "opto", 42: "opto", 43: "opto", 44: "opto",
	45: "microswitch", 46: "microswitch", 47: "microswitch", 48: "microswitch",
	51: "leaf", 52: "leaf", 53: "microswitch", 54: "microswitch",
	56: "microswitch", 57: "microswitch", 58: "microswitch",
	61: "microswitch", 62: "microswitch", 63: "microswitch", 64: "microswitch", 65: "microswitch", 66: "microswitch",
	67: "microswitch", 68: "microswitch",
	71: "microswitch", 72: "microswitch", 73: "microswitch", 74: "microswitch",
	76: "microswitch", 77: "microswitch", 78: "microswitch",
}
SWITCH_PARTS = {
	11: "A-18530-6", 12: "A-17794", 13: "20-9663-16", 14: "04-10346", 15: "A-18530-4",
	16: "5647-12693-19", 17: "5647-12693-19", 18: "5647-12693-65",
	21: "A-17238", 22: "5643-09268-00", 24: "5643-15190-00", 26: "5647-12693-19",
	27: "5647-12693-19", 28: "5647-12693-31",
	31: "A-18617-1 (LED) / A-18618-1 (PHOTO TRANS)", 32: "A-18617-1 (LED) / A-18618-1 (PHOTO TRANS)",
	33: "A-18617-1 (LED) / A-18618-1 (PHOTO TRANS)", 34: "A-18617-1 (LED) / A-18618-1 (PHOTO TRANS)",
	35: "A-18617-1 (LED) / A-18618-1 (PHOTO TRANS)",
	36: "A-16908 (LED) / A-16909 (PHOTO TRANS)", 37: "A-16908 (LED) / A-16909 (PHOTO TRANS)",
	38: "A-18530-4",
	41: "A-16908 (LED) / A-16909 (PHOTO TRANS)", 42: "A-16908 (LED) / A-16909 (PHOTO TRANS)",
	43: "A-16908 (LED) / A-16909 (PHOTO TRANS)", 44: "A-16908 (LED) / A-16909 (PHOTO TRANS)",
	45: "A-12556", 46: "SW-1A-210-1", 47: "SW-1A-210-2", 48: "SW-1A-210-3",
	51: "A-17800 (KICK) / A-17794 (SCORE)", 52: "A-17800 (KICK) / A-17794 (SCORE)",
	53: "SW-1A-210-4", 54: "SW-1A-210-5",
	56: "A-21349-1", 57: "A-21349-1", 58: "A-21349-1",
	61: "A-21351-1", 62: "A-21351-2", 63: "A-21351-3", 64: "A-21351-4", 65: "A-21351-5", 66: "A-21351-6",
	67: "5647-12693-36", 68: "5647-12693-21",
	71: "5647-12693-21", 72: "5647-12693-36", 73: "5647-12693-21", 74: "5647-12693-19",
	76: "A-21349-1", 77: "A-21349-1", 78: "A-21349-1",
}

SWITCH_COLUMN_WIRING = {
	1: ("Green-Brown", "J206-1", "U20-18"), 2: ("Green-Red", "J206-2", "U20-17"),
	3: ("Green-Orange", "J206-3", "U20-16"), 4: ("Green-Yellow", "J206-4", "U20-15"),
	5: ("Green-Black", "J206-5", "U20-14"), 6: ("Green-Blue", "J206-6", "U20-13"),
	7: ("Green-Violet", "J206-7", "U20-12"), 8: ("Green-Gray", "J206-9", "U20-11"),
}
SWITCH_ROW_WIRING = {
	1: ("White-Brown", "J208-1", "U18-11"), 2: ("White-Red", "J208-2", "U18-9"),
	3: ("White-Orange", "J208-3", "U18-5"), 4: ("White-Yellow", "J208-4", "U18-7"),
	5: ("White-Green", "J208-5", "U19-11"), 6: ("White-Blue", "J208-7", "U19-9"),
	7: ("White-Violet", "J208-8", "U19-5"), 8: ("White-Gray", "J208-9", "U19-7"),
}
DEDICATED_SWITCH_WIRING = {
	1: ("Orange-Brown", "J205-1", "U17-5"), 2: ("Orange-Red", "J205-2", "U17-7"),
	3: ("Orange-Black", "J205-3", "U17-11"), 4: ("Orange-Yellow", "J205-4", "U17-9"),
	5: ("Orange-Green", "J205-6", "U16-9"), 6: ("Orange-Blue", "J205-7", "U16-11"),
	7: ("Orange-Violet", "J205-8", "U16-7"), 8: ("Orange-Gray", "J205-9", "U16-5"),
}
DEDICATED_SWITCH_LABELS = {
	1: ("Left Coin Chute", "cabinet.coin.1", "Left coin chute."),
	2: ("Center Coin Chute", "cabinet.coin.2", "Center coin chute."),
	3: ("Right Coin Chute", "cabinet.coin.3", "Right coin chute."),
	4: ("4th Coin Chute", "cabinet.coin.4", "Fourth coin chute."),
	5: ("Service Credits / Escape", "service.escape", "Adds a service credit in normal play and acts as Escape inside the menu system."),
	6: ("Volume Down / Down", "service.down", "Lowers the volume in normal play and acts as Down inside the menu system."),
	7: ("Volume Up / Up", "service.up", "Raises the volume in normal play and acts as Up inside the menu system."),
	8: ("Begin Test / Enter", "service.enter", "Enters the menu system in normal play and acts as Enter inside the menu system."),
}
# Fliptronic F1-F8 wiring, printed 2-34. F6/F7/F8 are Not Used (Junk Yard fits no upper flippers).
FLIPPER_SWITCH_WIRING = {
	111: ("Black-Green", "J208-13"), 112: ("Blue-Violet", "J212-12"),
	113: ("Black-Blue", "J208-12"), 114: ("Blue-Gray", "J212-11"),
	115: ("Black-Violet", "J208-11"), 116: ("Black-Yellow", "J212-10"),
	117: ("Black-Gray", "J208-10"), 118: ("Black-Blue", "J212-9"),
}

# --- Printed Solenoid/Flasher Table (manual page 2-38) and Solenoid/Flashlamp Locations (2-39).
SOLENOID_LABELS = {
	1: "Auto Plunger", 2: "Refrigerator Popper", 3: "Power Crane",
	4: "Not Used Solenoid 4", 5: "Scoop Down", 6: "Bus Diverter", 7: "Knocker",
	8: "Not Used Solenoid 8", 9: "Trough", 10: "Left Slingshot", 11: "Right Slingshot",
	12: "Not Used Solenoid 12", 13: "Not Used Solenoid 13", 14: "Not Used Solenoid 14",
	15: "Hold Crane", 16: "Move Dog",
	17: "Dog Face Flasher", 18: "Window Shop Flasher", 19: "Autofire Flashers",
	20: "Left Side Flashers", 21: "Scoop Up", 22: "Under Crane Flasher",
	23: "Back Left Flashers", 24: "Back Right Flashers", 25: "Shooter Flasher",
	26: "Scoop Flashers", 27: "Dog House Flasher", 28: "Cars Flashers",
	33: "Unused Upper Right Power", 34: "Unused Upper Right Hold",
	35: "Unused Upper Left Power", 36: "Unused Upper Left Hold",
	45: "Lower Right Flipper Power", 46: "Lower Right Flipper Hold",
	47: "Lower Left Flipper Power", 48: "Lower Left Flipper Hold",
}

MANUAL_SOLENOID_ALIASES = {45: "29", 46: "30", 47: "31", 48: "32"}

# address -> driver_transistor, control_connection(s), power_connection(s), part_number, printed_type
SOLENOID_WIRING = {
	1: dict(power_connection="J133-2", driver_transistor="Q72", control_connection="J116-1", part_number="AE-23-800", printed_type="High Power"),
	2: dict(power_connection="J133-2", driver_transistor="Q68", control_connection="J116-2", part_number="AE-23-800", printed_type="High Power"),
	3: dict(power_connection="J133-2", driver_transistor="Q71", control_connection="J116-4", part_number="A-20099", printed_type="High Power"),
	4: dict(power_connection="J133-2", driver_transistor="Q67", part_number="AE-23-800", printed_type="High Power"),
	5: dict(power_connection="J133-2", driver_transistor="Q70", control_connection="J116-6", part_number="SM1-28-900", printed_type="High Power"),
	6: dict(power_connection="J133-2", driver_transistor="Q66", control_connection="J116-7", part_number="AE-27-1200", printed_type="High Power"),
	7: dict(power_connection="J133-2", driver_transistor="Q69", control_connection="J116-8", part_number="AE-23-800", printed_type="High Power"),
	8: dict(power_connection="J133-2", driver_transistor="Q65", part_number="AE-23-800", printed_type="High Power"),
	9: dict(power_connection="J133-3", driver_transistor="Q44", control_connection="J113-1", part_number="AE-26-1500", printed_type="Low Power"),
	10: dict(power_connection="J133-3", driver_transistor="Q48", control_connection="J113-3", part_number="AE-26-1200", printed_type="Low Power"),
	11: dict(power_connection="J133-3", driver_transistor="Q43", control_connection="J113-4", part_number="AE-26-1200", printed_type="Low Power"),
	12: dict(power_connection="J133-3", driver_transistor="Q47", part_number="AE-26-1200", printed_type="Low Power"),
	13: dict(power_connection="J133-3", driver_transistor="Q42", part_number="AE-26-1200", printed_type="Low Power"),
	14: dict(power_connection="J133-3", driver_transistor="Q46", part_number="AE-26-1200", printed_type="Low Power"),
	15: dict(power_connection="J133-2", driver_transistor="Q41", control_connection="J113-8", part_number="A-20099", printed_type="Low Power"),
	16: dict(power_connection="J133-3", driver_transistor="Q45", control_connection="J113-9", part_number="AE-26-1200", printed_type="Low Power"),
	17: dict(power_connection="J133-6", driver_transistor="Q28", control_connection="J111-1", part_number="#906 (1)", printed_type="Flasher"),
	18: dict(power_connection="J133-6", driver_transistor="Q32", control_connection="J112-2", part_number="#906 (1)", printed_type="Flasher"),
	19: dict(power_connection="J133-6", driver_transistor="Q27", control_connection="J111-3", part_number="#89 (2)", printed_type="Flasher"),
	20: dict(power_connection="J133-6", driver_transistor="Q31", control_connection="J111-4 / J112-5", part_number="#906 (1) playfield / #906 (1) insert", printed_type="Flasher"),
	21: dict(power_connection="J133-3", driver_transistor="Q26", control_connection="J111-5", part_number="AE-26-1200", printed_type="Low Power"),
	22: dict(power_connection="J133-6", driver_transistor="Q30", control_connection="J111-6", part_number="#906 (1)", printed_type="Flasher"),
	23: dict(power_connection="J133-6", driver_transistor="Q25", control_connection="J111-7 / J112-8", part_number="#906 (1) playfield / #906 (1) insert", printed_type="Flasher"),
	24: dict(power_connection="J133-6", driver_transistor="Q29", control_connection="J111-8 / J112-9", part_number="#906 (1) playfield / #906 (1) insert", printed_type="Flasher"),
	25: dict(power_connection="J133-6", driver_transistor="Q16", control_connection="J109-1", part_number="#906 (1)", printed_type="Gen. Purpose"),
	26: dict(power_connection="J133-6", driver_transistor="Q15", control_connection="J109-2 / J108-3", part_number="#906 (1) playfield / #906 (1) insert", printed_type="Gen. Purpose"),
	27: dict(power_connection="J133-6", driver_transistor="Q14", control_connection="J109-3", part_number="#89 (1)", printed_type="Gen. Purpose"),
	28: dict(power_connection="J133-6", driver_transistor="Q13", control_connection="J109-4", part_number="#89 (2)", printed_type="Gen. Purpose"),
	33: dict(power_connection="J119-6 (RED-VIO)", driver_transistor="Q84", control_connection="J120-6", printed_type="Fliptronic power"),
	34: dict(power_connection="J119-6 (RED-VIO)", driver_transistor="Q86", control_connection="J120-4", printed_type="Fliptronic hold"),
	35: dict(power_connection="J119-8 (RED-GRY)", driver_transistor="Q81", control_connection="J120-3", printed_type="Fliptronic power"),
	36: dict(power_connection="J119-8 (RED-GRY)", driver_transistor="Q83", control_connection="J120-1", printed_type="Fliptronic hold"),
	45: dict(power_connection="J119-1 (RED-GRN)", driver_transistor="Q90", control_connection="J120-13", part_number="FL-11629", printed_type="Fliptronic power"),
	46: dict(power_connection="J119-1 (RED-GRN)", driver_transistor="Q92", control_connection="J120-11", part_number="FL-11629", printed_type="Fliptronic hold"),
	47: dict(power_connection="J119-4 (RED-BLU)", driver_transistor="Q87", control_connection="J120-9", part_number="FL-11629", printed_type="Fliptronic power"),
	48: dict(power_connection="J119-4 (RED-BLU)", driver_transistor="Q89", control_connection="J120-7", part_number="FL-11629", printed_type="Fliptronic hold"),
}

SOLENOID_ASSEMBLIES = {
	1: "A-21022", 2: "A-21216", 3: "A-21523", 5: "A-21220", 6: "A-21409-1", 7: "B-10686-1",
	9: "A-19963-1", 10: "B-9362-R-3", 11: "B-9362-R-3", 15: "A-21523", 16: "A-21383",
	17: "A-21395", 19: "A-17984", 21: "A-21220", 22: "A-21525", 23: "A-20158", 24: "A-20158",
	25: "A-17802", 26: "A-21355", 27: "A-17983", 28: "04-10509",
	45: "A-15849-R-2", 46: "A-15849-R-2", 47: "A-15849-L-2", 48: "A-15849-L-2",
}

SOLENOID_CALLBACKS = {
	1: "Autoplunger (Auto_Plunger.Pullback/.Fire when switch 18)", 2: "bsFridgePopper.SolOut",
	3: "SolPowerCrane (Wrecker ball chain/crane drive)",
	5: "ScoopDown (Controller.Switch(72)=True, fork arms down)", 6: "BusDiverter (Sol6.IsDropped)",
	7: 'vpmSolSound SoundFX("Knocker",DOFKnocker)', 9: "SolTrough (bsTrough.ExitSol_On, PulseSw 31)",
	10: "vpmSolSound SoundFX(\"Slingshot\") left, PulseSwitch 51", 11: "vpmSolSound SoundFX(\"Slingshot\") right, PulseSwitch 52",
	15: "SolHoldCrane (Wrecker ball hold)", 16: "SpikeBark (SpikeTimer, dog spike)",
	17: "SolFlash17 (dog face flasher)", 19: "vpmFlasher Sol19 (autofire flasher)", 20: "SolFlash20 (fridge flasher)",
	21: "ScoopUp (Controller.Switch(72)=False, forks up)", 22: "SolFlash22 (under-crane flasher)",
	23: "SolFlash23 (back-left flasher)", 24: "SolFlash24 (back-right flasher)",
	25: "SolFlash25 (shooter flasher)", 26: "SolFlash26 (scoop flasher)",
	27: "SolFlash27 (dog-house flasher)", 28: "SolFlash28 (car flashers, two)",
	46: "SolRFlipper (RightFlipper)", 48: "SolLFlipper (LeftFlipper)",
}

FLASHER_QTY = {
	17: ("#906 (1) on the playfield", 1, 1), 18: ("#906 (1) on the backbox", 1, 0),
	19: ("#89 (2) on the playfield", 2, 2), 20: ("#906 (1) on the playfield and #906 (1) on the insert panel", 2, 1),
	22: ("#906 (1) on the playfield", 1, 1), 23: ("#906 (1) on the playfield and #906 (1) on the insert panel", 2, 1),
	24: ("#906 (1) on the playfield and #906 (1) on the insert panel", 2, 1),
	25: ("#906 (1) on the playfield", 1, 1), 26: ("#906 (1) on the playfield and #906 (1) on the insert panel", 2, 1),
	27: ("#89 (1) on the playfield", 1, 1), 28: ("#89 (2) on the playfield", 2, 2),
}

# --- Printed lamp matrix (manual page 2-36 wiring, 2-37 locations).
LAMP_LABELS = {
	11: "Top Left Bank Bottom", 12: "Top Left Bank Middle", 13: "Top Left Bank Top",
	14: "Top Right Bank Top", 15: "Top Right Bank Middle", 16: "Top Right Bank Bottom",
	17: "Right Recycle", 18: "Right Crane H.U.",
	21: "Right 3-Bank Top", 22: "Right 3-Bank Middle", 23: "Right 3-Bank Bottom",
	24: "Left Bank Bottom", 25: "Left Bank Middle", 26: "Left Bank Top",
	27: "Fan", 28: "Bath Tub",
	31: "Jackpot", 32: "Super Jackpot", 33: "Multiball", 34: "Wrecking Ball",
	35: "Radar Adventure", 36: "Jalopy Race", 37: "Toilet Adventure", 38: "A.T.C. Adventure",
	41: "Gen. Bus", 42: "Toast", 43: "Magic Bus", 44: "Collect Junk",
	45: "Coo Coo Clock", 46: "Television", 47: "Weather Vane", 48: "Fish Bowl",
	51: "Gen. Toilet", 52: "Window Shopping", 53: "Left Recycle", 54: "Left Crane H.U.",
	55: "Shoot Again", 56: "Not Used", 57: "Toaster", 58: "Hair Dryer",
	61: "Propeller", 62: "Outer Space", 63: "DO(G)", 64: "(D)OG", 65: "D(O)G",
	66: "Choose Junk", 67: "Angel Slingshot", 68: "Bicycles",
	71: "Time Machine", 72: "Start Adventure", 73: "Extra Ball", 74: "Toast",
	75: "Gen. Sewer", 76: "Toaster Gun", 77: "Gen. Alley", 78: "Devil Slingshot",
	81: "Fireworks", 82: "Toxic Waste", 83: "Light Extra Ball", 84: "Free Game",
	85: "Light Jackpot", 86: "Gen. Crane", 87: "Not Used", 88: "Start Button",
}

LAMP_BULB = {
	11: "#555", 12: "#555", 13: "#555", 14: "#555", 15: "#555", 16: "#555",
	17: "#44", 18: "#44",
	21: "#555", 22: "#555", 23: "#555", 24: "#555", 25: "#555", 26: "#555",
	27: "#44", 28: "#44",
	31: "#555", 32: "#555", 33: "#555", 34: "#555", 35: "#555", 36: "#555", 37: "#555", 38: "#555",
	41: "#555", 42: "#555", 43: "#555", 44: "#44",
	45: "#555", 46: "#555", 47: "#555", 48: "#555",
	51: "#555", 52: "#555", 53: "#44", 54: "#44", 55: "#44",
	57: "#44", 58: "#44",
	61: "#555", 62: "#555", 63: "#555", 64: "#555", 65: "#555", 66: "#555",
	67: "#44 (2 bulbs)", 68: "#44",
	71: "#555", 72: "#555", 73: "#555", 74: "#555", 75: "#555",
	76: "#44", 77: "#44", 78: "#44 (2 bulbs)",
	81: "#555", 82: "#555", 83: "#555", 84: "#555", 85: "#555", 86: "#44",
}

LAMP_COLUMN_WIRING = {
	1: ("Yellow-Brown", "J121-1", "Q96"), 2: ("Yellow-Red", "J121-2", "Q100"),
	3: ("Yellow-Orange", "J121-3", "Q95"), 4: ("Yellow-Black", "J121-4", "Q99"),
	5: ("Yellow-Green", "J121-5", "Q94"), 6: ("Yellow-Blue", "J121-6", "Q98"),
	7: ("Yellow-Violet", "J121-7", "Q93"), 8: ("Yellow-Gray", "J121-9", "Q97"),
}
LAMP_ROW_WIRING = {
	1: ("Red-Brown", "J125-1", "Q104"), 2: ("Red-Black", "J125-2", "Q108"),
	3: ("Red-Orange", "J125-4", "Q103"), 4: ("Red-Yellow", "J125-5", "Q107"),
	5: ("Red-Green", "J125-6", "Q102"), 6: ("Red-Blue", "J125-7", "Q106"),
	7: ("Red-Violet", "J125-8", "Q101"), 8: ("Red-Gray", "J125-9", "Q105"),
}
# Items 81-86 are annotated "located on the insert panel" on the Lamp Locations page.
# Items 81-85 are annotated "located on the insert panel" on the Lamp Locations page and have no
# playfield drawing icon. Lamp 86 (Gen. Crane) is disputed (see conflict.junkyard.lamp-86-plane).
INSERT_PANEL_LAMPS = {81, 82, 83, 84, 85}

GI_STRINGS = {
	0: ("Playfield String 1", "J105-1 / J105-7", "Q5", "#44"),
	1: ("Playfield String 2", "J105-2 / J105-8", "Q4", "#44"),
	2: ("Logo String 3", "J106-3 / J106-9", "Q3", "#555"),
	3: ("Illumination String 4 (always on)", "J106-5 / J106-10", "Q2", "#555"),
	4: ("Illumination String 5 (always on)", "J106-6 / J104-3 / J106-11 / J104-1", "Q1", "#555"),
}

# What a position in the seed stands for where it is not the part itself.
PROJECTIONS = {
	"switch.matrix-42.sensor": "Projected onto the sewer kicker (Kicker Sewer) at the sewer opening. The opto pair sits below the playfield.",
	"switch.matrix-43.sensor": "Projected onto the refrigerator popper (Kicker Sol2), which the opto pair watches.",
	"device.auto-plunger.effect": "Projected onto the auto plunger object of the table.",
	"device.refrigerator-popper.effect": "Projected onto the popper opening (Kicker Sol2). The coil hangs on a bracket below it.",
	"device.power-crane.effect": "Projected onto the crane arm's mount (Primitive PCraneArm). The coil is the A-20099 Coil Assembly of the Moving Crane Assembly A-21523, which also carries the mount, arm and plunger (2-20).",
	"device.scoop-down.effect": "Projected onto the left fork of the scoop (Primitive P_Fork1), which the script's ScoopDown handler moves.",
	"device.scoop-up.effect": "Projected onto the left fork of the scoop (Primitive P_Fork1), which solenoid 21 raises again.",
	"device.bus-diverter.effect": "Projected onto the diverter flap (Wall Sol6) that the coil turns.",
	"device.trough.effect": "Projected onto the release kicker (Kicker BallRelease) at the front of the shooter lane, where the ejected ball arrives.",
	"device.left-slingshot.effect": "Projected onto the slingshot rubber (Wall LeftSlingShot), beside the slot of the kicker arm.",
	"device.right-slingshot.effect": "Projected onto the slingshot rubber (Wall RightSlingShot), beside the slot of the kicker arm.",
	"device.move-dog.effect": "Projected onto the dog (Primitive Spike) that the coil moves.",
	"device.dog-face-flasher.emitter": "Projected onto the dog-house kicker (Kicker DogHole). The table has no object for this bulb.",
}
# Printed solenoid numbers of the outputs measured on the location drawing. Switches carry theirs in the identifier.
MEASURED_NUMBERS = {"device.shooter-flasher.emitter": "25", "device.cars-flashers.emitter": "28"}
GI_STRING_BLOCKER = (
	"The string of 18 of the 31 general-illumination sockets is not settled: their wires are hidden, blurred, or seen on the re-used "
	"harness of one machine only. They are listed with the string of the settled sockets on their half of the board. "
	"Resolution path: photograph the playfield in the ROM's T.6 G.I. test with one string lit at a time, or follow the brown and the "
	"orange wire pairs from J105 on a machine."
)


def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Junk Yard retained extraction is missing: {extraction_root}")
	paths = sorted(
		(path for path in extraction_root.rglob("*") if path.is_file()),
		key=lambda path: path.relative_to(extraction_root).as_posix(),
	)
	return {
		"format": "pinmame-vpx-extraction-manifest",
		"version": 1,
		"files": [
			{
				"path": path.relative_to(extraction_root).as_posix(),
				"size": path.stat().st_size,
				"sha256": _file_sha256(path),
			}
			for path in paths
		],
	}


def configured_vpx_sources_root(*, required: bool) -> Path | None:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		if required:
			raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained Junk Yard extraction")
		return None
	return Path(value).expanduser().resolve()


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	extraction_root = source_root / EXTRACTION_RELATIVE_PATH
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"Junk Yard retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	expected = build_extraction_manifest(extraction_root)
	if canonical_bytes(actual) != canonical_bytes(expected):
		raise RuntimeError(f"Junk Yard retained extraction manifest does not match all files under {extraction_root}")
	files = actual["files"]
	file_count = len(files)
	total_bytes = sum(int(item["size"]) for item in files)
	manifest_sha256 = hashlib.sha256(canonical_bytes(actual)).hexdigest()
	if (file_count, total_bytes, manifest_sha256) != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise RuntimeError(
			"Junk Yard retained extraction identity mismatch: "
			f"files={file_count}, bytes={total_bytes}, manifest_sha256={manifest_sha256}"
		)
	return actual


def write_extraction_manifest(source_root: Path) -> Path:
	extraction_root = source_root / EXTRACTION_RELATIVE_PATH
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	write_json(manifest_path, build_extraction_manifest(extraction_root))
	return manifest_path


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


def provenance(*source_refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(source_refs)}


class Geometry:
	"""Every playfield position with the evidence behind it.

	A position is validated only when a check that could have failed supports it: its own callout on a factory
	location drawing, a read of the underside photograph that the control points enclose, or a hole that a bare board
	confirms. A general-illumination socket also needs its string settled by its wires. Everything else is observed, also a point measured on a drawing and a part known only from its place in a bank. A callout that disagrees must be explained in the seed.
	"""

	def __init__(self, seed: dict[str, Any] | None = None, callouts: dict[str, Any] | None = None, fits: dict[str, Any] | None = None, register: dict[str, Any] | None = None, strings: dict[str, Any] | None = None) -> None:
		self.seed = seed or load_json(POSITIONS_PATH)
		self.callouts = callouts or load_json(CALLOUTS_PATH)
		self.fits = fits or load_json(PHOTOGRAPH_FITS_PATH)
		self.register = register or load_json(REGISTER_PATH)
		self.strings = strings or load_json(GI_PATH)
		self.entries = self.seed["placements"]
		self.holes = playfield_register.evaluate(self.register, {})
		self.wires = junkyard_gi.decide(self.strings)
		if {name for name in self.entries if name.startswith("gi.")} != set(self.wires):
			raise RuntimeError("Junk Yard general-illumination positions differ from the sockets with wire readings")
		controls = [(tuple(item["pixel"]), self._table_point(item)) for item in self.fits["controls"]]
		self.homography = photo_fit.fit(controls)
		offsets = photo_fit.leave_one_out(controls)
		if max(offsets) > self.fits["check_limit"]:
			raise RuntimeError(f"Junk Yard photograph controls do not fit: {max(offsets)}")
		self.control_offsets = {item["object"]: offset for item, offset in zip(self.fits["controls"], offsets)}
		self.outline = photo_fit.convex_hull(pixel for pixel, _ in controls)
		self.lamp_boards = self._lamp_boards()
		self.points = {identifier: self._point(identifier) for identifier in self.entries}
		self.decisions = drawing_callouts.evaluate(self.callouts, self.points, self.callouts["limit"])
		self.basis = {identifier: self._basis(identifier) for identifier in self.entries}

	@staticmethod
	def _table_point(entry: dict[str, Any]) -> tuple[float, float]:
		return round(entry["raw"][0] / TABLE_WIDTH, 6), round(entry["raw"][1] / TABLE_HEIGHT, 6)

	def photographed(self, pixel: list[int]) -> tuple[float, float]:
		x, y = photo_fit.apply(self.homography, pixel)
		return round(x, 3), round(y, 3)

	def _lamp_boards(self) -> dict[str, tuple[float, float]]:
		"""The bulb sockets of the two lamp boards behind the car targets, seen on the close photograph of the rear underside."""
		item = self.register["lamp_board_sockets"]
		page = self.register["pages"][item["page"]]
		scan = self.register["pages"]["board-picture"]
		width, height = scan["image"]["width"], scan["image"]["height"]
		pairs = []
		for control in page["controls"]:
			x, y = scan["reads"][control["read"]]["pixel"]
			pairs.append((tuple(control["pixel"]), (x / width, y / height)))
		transform, outline = playfield_register.homography(pairs), playfield_register.hull([pixel for pixel, _ in pairs])
		result = {}
		for identifier, read in item["reads"].items():
			if not playfield_register.inside(tuple(read["pixel"]), outline):
				raise RuntimeError(f"Junk Yard lamp-board socket lies outside its control points: {identifier}")
			result[identifier] = playfield_register.project(transform, tuple(read["pixel"]))
		return result

	def _point(self, identifier: str) -> tuple[float, float]:
		entry = self.entries[identifier]
		if "shares" in entry:
			return self._point(entry["shares"])
		if "hole" in entry:
			hole = self.holes["positions"][entry["hole"]]
			if identifier not in self.register["positions"][entry["hole"]]["placements"]:
				raise RuntimeError(f"Junk Yard hole belongs to another part: {identifier} {entry['hole']}")
			return hole["x"], hole["y"]
		if "photo_measurement" in entry:
			return self.photographed(self.fits["reads"][entry["photo_measurement"]]["pixel"])
		if "drawing_measurement" in entry:
			return drawing_callouts.measured(self.callouts, identifier)
		return self._table_point(entry)

	def _basis(self, identifier: str) -> list[dict[str, Any]]:
		entry = self.entries[identifier]
		if "shares" in entry:
			return self._basis(entry["shares"])
		here, basis = self.points[identifier], []
		decision = self.decisions["placements"].get(identifier)
		if decision and decision["agrees"]:
			basis.append({"kind": "drawing_callout", "page": decision["page"], "label": decision["label"], "offset": max(decision["control_offset"], decision["callout_offset"]), "checks": True})
		elif decision and decision["read"] is not None and "drawing_disagrees" not in entry:
			raise RuntimeError(f"Junk Yard drawing callout disagrees without an explanation: {identifier}")
		if "hole" in entry:
			hole = self.holes["positions"][entry["hole"]]
			basis.append({
				"kind": "bare_board_hole", "offset": max(check["offset"] for check in hole["checks"]), "enclosed": hole["enclosed"],
				"pages": [check["page"] for check in hole["checks"]], "checks": hole["enclosed"],
			})
		if identifier in self.lamp_boards:
			offsets = {name: photo_fit.distance(self.points[name], self.lamp_boards[identifier]) for name in self.lamp_boards}
			if min(offsets, key=lambda name: offsets[name]) != identifier or offsets[identifier] > self.register["lamp_board_sockets"]["limit"]:
				raise RuntimeError(f"Junk Yard lamp-board socket does not confirm its lamp: {identifier} {offsets[identifier]}")
			basis.append({"kind": "lamp_board_socket", "offset": round(offsets[identifier], 4), "enclosed": True, "checks": True})
		if entry.get("object") in self.control_offsets:
			basis.append({"kind": "photographed_control", "offset": round(self.control_offsets[entry["object"]], 4), "checks": True})
		for key in ("photo_check", "photo_measurement"):
			if key not in entry:
				continue
			read = self.fits["reads"][entry[key]]
			if identifier not in read["parts"]:
				raise RuntimeError(f"Junk Yard photograph read belongs to another part: {identifier} {entry[key]}")
			enclosed = photo_fit.inside(read["pixel"], self.outline)
			if enclosed == bool(read.get("beyond_controls")):
				raise RuntimeError(f"Junk Yard photograph read is on the other side of its control outline: {entry[key]}")
			offset = photo_fit.distance(self.photographed(read["pixel"]), here)
			if offset > self.fits["check_limit"]:
				raise RuntimeError(f"Junk Yard photograph check failed: {identifier} {offset}")
			basis.append({"kind": key, "read": entry[key], "offset": round(offset, 4), "enclosed": enclosed, "checks": enclosed})
		if "drawing_measurement" in entry:
			measurement = self.callouts["measurements"][identifier]
			if not measurement["page"] == entry["drawing_measurement"] == ("2-35" if identifier.startswith("switch.") else "2-39"):
				raise RuntimeError(f"Junk Yard drawing measurement is on another page: {identifier}")
			family, printed = re.sub(r"\.\d+$", "", identifier), drawing_callouts.measured(self.callouts, identifier)
			for other, point in self.points.items():
				if other != identifier and re.sub(r"\.\d+$", "", other) == family and photo_fit.distance(point, printed) <= self.callouts["limit"]:
					raise RuntimeError(f"Junk Yard drawing measurement takes the callout of another part of the device: {identifier} {other}")
			outline = photo_fit.convex_hull(tuple(control["pixel"]) for control in self.callouts["pages"][measurement["page"]]["controls"])
			basis.append({"kind": "drawing_measurement", "page": measurement["page"], "extrapolated": not photo_fit.inside(measurement["pixel"], outline), "checks": False})
			if "hole" in entry:
				offset = photo_fit.distance(printed, here)
				if offset > self.callouts["limit"]:
					raise RuntimeError(f"Junk Yard drawing measurement is not at the hole of its part: {identifier} {offset}")
				basis[-1]["offset"] = round(offset, 4)
		if "evidence" in entry:
			basis.append({**entry["evidence"], "checks": False})
		return basis

	def status(self, identifier: str) -> str:
		if not self.wires.get(identifier, {"settled": True})["settled"]:
			return "observed"
		return "validated" if any(item["checks"] for item in self.basis[identifier]) else "observed"

	def refs(self, identifier: str) -> list[str]:
		entry = self.entries[identifier]
		entry = self.entries[entry["shares"]] if "shares" in entry else entry
		refs = [VPX_TABLE_SOURCE] if "raw" in entry else []
		for item in self.basis[identifier]:
			refs += {
				"drawing_callout": [MANUAL_SOURCE, CALLOUT_SOURCE], "drawing_measurement": [MANUAL_SOURCE, CALLOUT_SOURCE],
				"photographed_control": [UNDERSIDE_SOURCE], "photo_check": [UNDERSIDE_SOURCE], "photo_measurement": [UNDERSIDE_SOURCE],
				"target_bank": [MANUAL_SOURCE, UNDERSIDE_SOURCE], "bare_board_hole": [VPX_TABLE_SOURCE, REGISTER_SOURCE], "lamp_board_socket": [REGISTER_SOURCE],
			}[item["kind"]]
		if identifier in self.wires:
			refs.append(WIRES_SOURCE)
		return list(dict.fromkeys(refs))

	def located(self, identifier: str, role: str) -> dict[str, Any]:
		base = f"{identifier}.{role}"
		names = sorted((name for name in self.entries if name == base or name.startswith(f"{base}.")), key=lambda name: int(name[len(base) + 1:] or 0))
		if not names:
			raise RuntimeError(f"Junk Yard device has no position: {base}")
		placements = [
			{"id": name, "role": role, "space": "playfield", "x": self.points[name][0], "y": self.points[name][1], "provenance": provenance(*self.refs(name), status=self.status(name))}
			for name in names
		]
		return {"status": "validated" if all(self.status(name) == "validated" for name in names) else "observed", "placements": placements}

	def notes(self, identifier: str, role: str) -> str:
		texts = []
		for name, entry in self.entries.items():
			if name == f"{identifier}.{role}" or name.startswith(f"{identifier}.{role}."):
				texts += [PROJECTIONS[name]] if name in PROJECTIONS else []
				texts += [entry["evidence"]["text"]] if "evidence" in entry else []
				texts += [entry["drawing_disagrees"]] if "drawing_disagrees" in entry else []
		return " ".join(dict.fromkeys(texts))


GEOMETRY = Geometry()


def place(extra: dict[str, Any], identifier: str, role: str) -> None:
	extra["spatial"] = GEOMETRY.located(identifier, role)
	notes = GEOMETRY.notes(identifier, role)
	if notes:
		physical = extra["physical"]
		physical["notes"] = f"{physical.get('notes', '')} {notes}".strip()


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*source_refs)}

def source_records() -> list[dict[str, Any]]:
	return [
		{
			"id": CATALOG_SOURCE,
			"kind": "pinmame_catalog",
			"uri": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for the jy_* clone tree",
			"license": "BSD-3-Clause",
			"attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE,
			"kind": "pinmame_core",
			"uri": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/sims/wpc/prelim/jy.c jyGameData GEN_WPC95 with wpc_dispDMD, "
				"FLIP_SW(FLIP_L|FLIP_U)|FLIP_SOL(FLIP_L), the inverted-switch mask "
				"{0x00,0x00,0x00,0x7f,0x07,0x00,...} (column 3 bits 0-6 = rows 1-7 = switches 31-37, column 4 "
				"bits 0-2 = rows 1-3 = 41-43), swStart/swTilt/swSlamTilt/swCoinDoor/swTicket defines, and "
				"init_jy's wpc_set_fastflip_addr(0x80); src/wpc/wpc.c wpc_dispDMD 128x32 DMD layout; "
				"src/wpc/core.h CORE_FIRSTUFLIPSOL=33, CORE_FIRSTLFLIPSOL=45, and the sLRFlip/sLRFlipPow/"
				"sLLFlip/sLLFlipPow/sURFlip/sURFlipPow/sULFlip/sULFlipPow offsets; src/wpc/gen.h GEN_WPC95; "
				"src/libpinmame/libpinmame.h PINMAME_HARDWARE_GEN_WPC95"
			),
			"license": "BSD-3-Clause",
			"attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE,
			"kind": "human_review",
			"uri": "internal:controllers/pinmame/wpc-95.json",
			"revision": "repository",
			"locator": "WPC-95 public switch, DIP, solenoid, lamp, and five-GI address rules with the Fliptronic and LPDC mirror notes",
			"license": "BSD-3-Clause",
			"attribution": "PinMAME contributors",
		},
		{
			"id": MANUAL_SOURCE,
			"kind": "manual",
			"uri": "external:pinmame-manuals/by-machine/williams.junkyard.1996/Junk_Yard_Operations_Manual.pdf",
			"original_filename": "Williams_Junk_Yard.PDF",
			"sha256": MANUAL_SHA256,
			"locator": (
				"146-page Williams Junk Yard Operations Manual (16-50052-101, JANUARY 1997 FINAL), a scanned "
				"document with a usable OCR text layer. Printed pages 2-34 through 2-39 carry the switch matrix, "
				"switch locations, lamp matrix, lamp locations, solenoid/flasher table, and solenoid/flashlamp "
				"locations pages; the loose front-matter page (PDF page 2) duplicates the Solenoid/Flasher Table "
				"with the DIP switch chart and EPROM jumper settings; Section 3 repeats the tables at 3-2 through "
				"3-5. Section 2-40 through 2-43 carry the general illumination and flipper circuit tables. Printed "
				"pages 2-20 (Wrecking Ball & Back Panel Assembly), 2-29 (Wreck Ball Target Assembly) and 2-30/2-31 "
				"(Upper Playfield Parts list and drawing) carry the crane and target assemblies."
			),
			"license": "NOASSERTION",
			"attribution": "Williams Electronics Games, Inc.",
			"rights": "NOASSERTION",
			"excerpts": [
				{
					"id": "excerpt-junkyard.switch-matrix",
					"locator": "PDF page 110, printed 2-34, SWITCH MATRIX table",
					"path": "evidence/excerpts/williams.junkyard.1996/switch-matrix.md",
					"sha256": "ec89129e4b28e82ddcee93024b53d7d0969956ff616f5ae1c96f31039ec5d0f0",
					"method": "model",
					"transcribed_by": "transcribed from the rendered page; cross-checked against two repeated copies",
					"reviewed": False,
				},
				{
					"id": "excerpt-junkyard.switch-locations",
					"locator": "PDF page 111, printed 2-35, Switch Locations parts list",
					"path": "evidence/excerpts/williams.junkyard.1996/switch-locations.md",
					"sha256": "14669b28fa11a9f840a3e932de914fb4fb7f6aae6c1e4400402a18c1eebcbf59",
					"method": "model",
					"transcribed_by": "transcribed from the rendered page",
					"reviewed": False,
				},
				{
					"id": "excerpt-junkyard.lamp-matrix",
					"locator": "PDF page 112, printed 2-36, LAMP MATRIX table",
					"path": "evidence/excerpts/williams.junkyard.1996/lamp-matrix.md",
					"sha256": "3ffc96bfbbbdaa6eef8ed918678010fb3259fcca68700dd32d8837c293b469bf",
					"method": "model",
					"transcribed_by": "transcribed from the rendered page; cross-checked against repeated copies",
					"reviewed": False,
				},
				{
					"id": "excerpt-junkyard.lamp-locations",
					"locator": "PDF page 113, printed 2-37, Lamp Locations LOCATION",
					"path": "evidence/excerpts/williams.junkyard.1996/lamp-locations.md",
					"sha256": "70815d934c020da7f47a47d47096ee673ca2fdec6b97d326eaee05311fbbefc6",
					"method": "model",
					"transcribed_by": "transcribed from the rendered page",
					"reviewed": False,
				},
				{
					"id": "excerpt-junkyard.solenoid-flasher-table",
					"locator": "PDF page 114, printed 2-38, SOLENOID/FLASHER TABLE, GENERAL ILLUMINATION, and FLIPPER CIRCUITS",
					"path": "evidence/excerpts/williams.junkyard.1996/solenoid-flasher-table.md",
					"sha256": "ce85a949fb9f252721966d672bbf12caf90c51b7711ae024dc705564196939ec",
					"method": "model",
					"transcribed_by": "transcribed from the rendered page; cross-checked against the front-matter and Section-3 copies",
					"reviewed": False,
				},
				{
					"id": "excerpt-junkyard.solenoid-locations",
					"locator": "PDF page 115, printed 2-39, Solenoid/Flashlamp LOCATION",
					"path": "evidence/excerpts/williams.junkyard.1996/solenoid-locations.md",
					"sha256": "8216b87751a54358b91014bba29dc70b2404c4700aaa359a74ec5379ebf36f1e",
					"method": "model",
					"transcribed_by": "transcribed from the rendered page",
					"reviewed": False,
				},
				{
					"id": "excerpt-junkyard.wrecking-ball-back-panel-parts",
					"locator": "PDF page 96, printed 2-20, A-21385 Wrecking Ball & Back Panel Assembly parts list",
					"path": "evidence/excerpts/williams.junkyard.1996/wrecking-ball-back-panel-parts.md",
					"sha256": "5021574af638a6f4b55b0c29377036371cd885549a8b901f002af8ec166850d5",
					"method": "manual",
					"transcribed_by": "curator read the native 200 dpi render",
					"reviewed": True,
				},
				{
					"id": "excerpt-junkyard.wreck-ball-target-assembly",
					"locator": "PDF page 105, printed 2-29, A-21247 Wreck Ball Target Assembly drawing and parts list",
					"path": "evidence/excerpts/williams.junkyard.1996/wreck-ball-target-assembly.md",
					"sha256": "91a6031b588d569a7bfbaf0746c4f948769e6caeb04d01adfeab4d747d8bbae3",
					"image": "evidence/excerpts/williams.junkyard.1996/wreck-ball-target-assembly.webp",
					"image_sha256": "929f4a24b7b719d7d98f218a2afe8fa7bed805ac40ff0ffaa59d59352cef3436",
					"image_derivation": (
						"Junk_Yard_Operations_Manual.pdf page 105, crop box 0.08,0.13,0.89,0.57, scanned page rendered "
						"at its native resolution (embedded image xref 952, 1696px across 8.48in), rendered at 200 dpi, "
						"grayscale, 1375x968 WebP quality 80"
					),
					"method": "manual",
					"transcribed_by": "curator read the native 200 dpi render",
					"reviewed": True,
				},
				{
					"id": "excerpt-junkyard.upper-playfield-parts",
					"locator": "PDF page 106, printed 2-30, Upper Playfield Parts list",
					"path": "evidence/excerpts/williams.junkyard.1996/upper-playfield-parts.md",
					"sha256": "e1d3d56792778fd8282767275b91f8a77c8e8e70d3ba096cc8391e6274f44046",
					"method": "manual",
					"transcribed_by": "curator read the native 200 dpi render",
					"reviewed": True,
				},
				{
					"id": "excerpt-junkyard.upper-playfield-parts-drawing",
					"locator": "PDF page 107, printed 2-31, Upper Playfield Parts drawing, top of playfield",
					"path": "evidence/excerpts/williams.junkyard.1996/upper-playfield-parts-drawing.md",
					"sha256": "189b7f72b93ae3cab3f29bac58ea2f969ed101d3d4b6684417b7984c3fc7717e",
					"image": "evidence/excerpts/williams.junkyard.1996/upper-playfield-parts-drawing.webp",
					"image_sha256": "6c96f42926077508d03f255878bdf627e194d43abe3613b31d0857327d3ad0ec",
					"image_derivation": (
						"Junk_Yard_Operations_Manual.pdf page 107, crop box 0.22,0.1,0.79,0.355, scanned page rendered "
						"at its native resolution (embedded image xref 970, 1696px across 8.48in), rendered at 200 dpi, "
						"grayscale, 967x561 WebP quality 80"
					),
					"method": "manual",
					"transcribed_by": "curator read the native 200 dpi render",
					"reviewed": True,
				},
				{
					"id": "excerpt-junkyard.switch-locations-crane-area",
					"locator": "PDF page 111, printed 2-35, Switch Locations drawing, top of playfield",
					"path": "evidence/excerpts/williams.junkyard.1996/switch-locations-crane-area.md",
					"sha256": "a9b817530727d83e6ca3750e715bccff253214ce566451d78c2d2bcbd437365f",
					"image": "evidence/excerpts/williams.junkyard.1996/switch-locations-crane-area.webp",
					"image_sha256": "d56e1f1e668dc5e442971a527255ba345f8b7bb160114d0ad9db37803112c2b5",
					"image_derivation": (
						"Junk_Yard_Operations_Manual.pdf page 111, crop box 0.47,0.105,0.92,0.3, scanned page rendered "
						"at its native resolution (embedded image xref 1006, 1696px across 8.48in), rendered at 200 dpi, "
						"grayscale, 764x429 WebP quality 80"
					),
					"method": "manual",
					"transcribed_by": "curator read the native 200 dpi render",
					"reviewed": True,
				},
			],
		},
		{
			"id": VPX_TABLE_SOURCE,
			"kind": "vpx_table",
			"uri": "external:pinmame-vpx-sources/williams/junkyard-1996/source/Junk%20Yard%20(Williams%201996).vpx",
			"original_filename": "Junk Yard (Williams 1996).vpx",
			"sha256": TABLE_SHA256,
			"locator": (
				"Retained known-working recreation of the physical machine (VPX v1.3, author mfuegemann; "
				"primitives/textures by Fuzzel and Dark, lighting by Hauntfreaks), binding driver \"jy_12\". "
				f"Exact playfield bounds are {TABLE_BOUNDS}; normalized coordinates are x/952 and y/2162. "
				"Geometry authority only for named table objects."
			),
			"license": "NOASSERTION",
			"attribution": "mfuegemann, Fuzzel, Dark, Hauntfreaks",
			"rights": "NOASSERTION",
		},
		{
			"id": VPX_SCRIPT_SOURCE,
			"kind": "vpx_script",
			"uri": "external:pinmame-vpx-sources/williams/junkyard-1996/extracted-vpxtool/script.vbs",
			"original_filename": "script.vbs",
			"sha256": SCRIPT_SHA256,
			"known_working": True,
			"locator": (
				'Retained embedded script (74,162 bytes). Runtime and mechanism-causality authority: cGameName = '
				'"jy_12", Const UseSolenoids = 1 / UseLamps = 1 / UseGI = True, the SolCallBack table for '
				"solenoids 1-28 plus sLLFlipper/sLRFlipper, the cvpmBallStack trough and refrigerator-popper "
				"helpers (bsTrough with switches 32-35, bsFridgePopper with 37/36/43), the WreckerBall/Crane "
				"power-and-hold chain driven by solenoids 3 and 15, the Spike dog-bark mechanism on solenoid 16, "
				"the UpdateGI string collections GIString1/GIString2, and the Switch115 spinner plus the "
				"switch11/12/15/16/17/18/26/27/28/41/42/44/45/51/52/56/61/62/63/64/65/66/67/68/71/72/73/74/"
				"76/77/78 callbacks."
			),
			"license": "NOASSERTION",
			"attribution": "mfuegemann",
			"rights": "NOASSERTION",
		},
		{
			"id": VPX_EXTRACTION_SOURCE,
			"kind": "vpx_table",
			"uri": "external:pinmame-vpx-sources/williams/junkyard-1996/extracted-vpxtool.manifest.json",
			"locator": (
				"Canonical manifest covering every sorted relative POSIX path, byte size, and SHA-256 under "
				f"extracted-vpxtool; manifest SHA-256 {EXTRACTION_MANIFEST_SHA256}; {EXTRACTION_FILE_COUNT} "
				f"files, {EXTRACTION_TOTAL_BYTES} bytes, produced with vpxtool from the retained table."
			),
			"license": "NOASSERTION",
			"attribution": "vpxtool extraction",
		},
		{
			"id": CALLOUT_SOURCE,
			"kind": "human_review",
			"uri": "internal:tools/seeds/williams/junkyard-1996-callouts.json",
			"sha256": _file_sha256(CALLOUTS_PATH),
			"locator": (
				"Every callout of the switch, lamp and solenoid location drawings (printed pages 2-35, 2-37 and 2-39), read by an "
				"independent reader, with the control points of each page. Page renders and reads are retained in "
				"external:pinmame-review-artifacts/junkyard-1996/callout-check, manifest SHA-256 "
				f"{GEOMETRY.callouts['retained_artifacts']['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "PinMAME game definitions contributors",
		},
		{
			"id": UNDERSIDE_SOURCE,
			"kind": "human_review",
			"uri": GEOMETRY.fits["photograph"]["page"],
			"original_filename": GEOMETRY.fits["photograph"]["file"],
			"sha256": GEOMETRY.fits["photograph"]["sha256"],
			"acquired_at": GEOMETRY.fits["photograph"]["acquired_at"],
			"locator": (
				"Underside of a bare production playfield with its lamp boards and sockets, Pinside post 3651580. Retained in "
				"external:pinmame-review-artifacts/junkyard-1996/photos. An independent reader listed its sockets, slots and holes "
				f"(folder underside-check, manifest SHA-256 {EVIDENCE_FOLDERS['underside-check']}); the reads and the control points are "
				"in tools/seeds/williams/junkyard-1996-photograph-fits.json."
			),
			"license": "NOASSERTION",
			"attribution": "Pinside member, post 3651580",
			"rights": "NOASSERTION",
		},
		{
			"id": PHOTOS_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/junkyard-early-proto-playfield-swap-and-full-restoration",
			"sha256": EVIDENCE_FOLDERS["photos"],
			"acquired_at": GEOMETRY.fits["photograph"]["acquired_at"],
			"locator": (
				"Photographs of a Junk Yard playfield swap, retained in external:pinmame-review-artifacts/junkyard-1996/photos. The "
				"digest is that folder's manifest; sources.json there names the post of each file."
			),
			"license": "NOASSERTION",
			"attribution": "Pinside members",
			"rights": "NOASSERTION",
			"excerpts": [
				{
					"id": "excerpt-junkyard.owner-photographs",
					"locator": "What the cited photographs show",
					"path": PHOTOS_EXCERPT_PATH,
					"sha256": _file_sha256(ROOT / PHOTOS_EXCERPT_PATH),
					"method": "manual",
					"transcribed_by": "curator, from the independent readers' lists and the photographs",
					"reviewed": True,
				},
			],
		},
		{
			"id": REGISTER_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/junkyard-early-proto-playfield-swap-and-full-restoration/page/3#post-3607103",
			"sha256": EVIDENCE_FOLDERS["strings-and-holes"],
			"acquired_at": "2026-12-25T00:00:00Z",
			"locator": (
				"Post 3607103: seven photographs of the stripped playfield of an early game, seen from above, and picture 1 of post 3651580, the rear "
				"half of a new playfield from below. They show the holes that the board picture inside the retained table shows. The post's pictures are in "
				"external:pinmame-review-artifacts/junkyard-1996/strings-and-holes, whose manifest has this SHA-256, the other one in the folder "
				"photos. The reads are in tools/seeds/williams/junkyard-1996-photo-register.json."
			),
			"license": "NOASSERTION",
			"attribution": "Photographs posted on Pinside by their owner",
			"rights": "NOASSERTION",
		},
		{
			"id": WIRES_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/machine/junk-yard/gallery",
			"sha256": EVIDENCE_FOLDERS["strings-and-holes"],
			"acquired_at": "2026-12-25T00:00:00Z",
			"locator": (
				"Wired undersides of five machines: two in the machine gallery, posts 3765603 and 7027292 of the topic junk-yard-club-all-welcome, and "
				"posts 3780069, 3797064 and 3803860 of the playfield-swap topic. Two separate readings of the wires at the lamp sockets, the "
				"second from enlargements without names or expected colours, are retained in external:pinmame-review-artifacts/junkyard-1996/strings-and-holes; "
				"the SHA-256 is that of the folder's manifest, and sources.json there names the page of each picture."
			),
			"license": "NOASSERTION",
			"attribution": "Photographs posted on Pinside by the machines' owners",
			"rights": "NOASSERTION",
			"excerpts": [
				{
					"id": "excerpt-junkyard.general-illumination-wires",
					"locator": "The wires at each general-illumination socket",
					"path": WIRES_EXCERPT_PATH,
					"sha256": _file_sha256(ROOT / WIRES_EXCERPT_PATH),
					"method": "manual",
					"transcribed_by": "curator, with a separate second reading",
					"reviewed": True,
				},
			],
		},
	] + [
		{
			"id": source_id,
			"kind": "runtime_scenario",
			"uri": f"internal:evidence/runtime/wpc-95/junkyard-{game}-switch-edges.json",
			"revision": PINMAME_REVISION,
			"locator": (
				f"One hash-pinned LibPinMAME harness run of {game} from empty NVRAM (scenario "
				"tools/harness-scenarios/wpc-95/jy-switch-edges-44.json) that opens the ROM's T.1 SWITCH EDGES "
				"test and sets public 45, 41, 44, 44 again and 45 again to 1 and then 0, two seconds each. The "
				"ROM's top line names RAMP EXIT, PAST SPINNER or PAST CRANE after the switch is set to 1 and "
				"returns to SWITCH EDGES after it is set to 0, for the unnormalized opto 44 exactly as for the "
				"normalized opto 41 and the ordinary switch 45."
			),
			"license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		}
		for game, source_id in RUNTIME_SOURCES.items()
	]

def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], **extra: Any) -> dict[str, Any]:
	device: dict[str, Any] = {
		"id": identifier,
		"label": label,
		"kind": kind,
		"binding": {"group": group, "device": address},
		"availability": availability,
		"provenance": provenance(*refs),
	}
	device.update(extra)
	return device


def _switch_wiring(address: int) -> dict[str, Any]:
	column, row = divmod(address, 10)
	drive_wire, drive_connection, drive_component = SWITCH_COLUMN_WIRING[column]
	return_wire, return_connection, return_component = SWITCH_ROW_WIRING[row]
	return {
		"board": "WPC-95 CPU board",
		"drive_wire": drive_wire,
		"drive_connection": drive_connection,
		"return_wire": return_wire,
		"return_connection": return_connection,
		"return_component": f"column driver {drive_component}; row receiver {return_component}",
	}


def input_devices() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in range(1, 9):
		label, role, note = DEDICATED_SWITCH_LABELS[address]
		wire, connection, component = DEDICATED_SWITCH_WIRING[address]
		items.append(
			_device(
				f"switch.cabinet-{address}",
				label,
				"switch",
				"pinmame.input.switch",
				address,
				"used",
				(MANUAL_SOURCE, CONTROLLER_SOURCE, CORE_SOURCE),
				aliases=[
					{"namespace": "pinmame.switch", "value": str(address)},
					{"namespace": "manual.address", "value": f"D{address}"},
				],
				normally_closed=False,
				roles=[role],
				physical={"location": "coin door" if address <= 4 else "cabinet", "switch_type": "button", "notes": f"Printed dedicated grounded switch D{address}. {note}"},
				wiring={"board": "WPC-95 CPU board", "drive_wire": wire, "drive_connection": connection, "return_component": component},
				spatial=not_applicable("cabinet_or_service", MANUAL_SOURCE),
			)
		)

	for column in range(1, 9):
		for row in range(1, 9):
			address = column * 10 + row
			label = SWITCH_LABELS.get(address)
			unused = address in UNUSED_MATRIX_ADDRESSES
			identifier = f"switch.matrix-{address}"
			kind = "constant" if address == 24 else "switch"
			part_number = SWITCH_PARTS.get(address)
			physical: dict[str, Any] = {}
			if part_number:
				physical["part_number"] = part_number
			if address in SWITCH_TYPES:
				physical["switch_type"] = SWITCH_TYPES[address]
			notes = f"Printed switch-matrix drive column {column}, return row {row}."
			if unused:
				notes += " The printed matrix and the Switch Locations parts list both mark this position Not Used."
			elif address in OPTO_SWITCHES:
				shaded = "shaded \"OPTO, TYPICALLY CLOSED\" on the printed switch matrix (column 3 rows 1-7)" if column == 3 else (
					f"printed in column {column}, which the switch matrix does not shade (only column 3 is shaded)"
				)
				normalized = (
					"PinMAME's jyGameData inverted-switch mask normalizes this address, so the public "
					"switch state is already normalized and must not be inverted again."
				) if address in NORMALIZED_OPTO_SWITCHES else (
					"PinMAME's jyGameData inverted-switch mask does NOT normalize this address, and no "
					"inversion is needed. In the ROM's own T.1 SWITCH EDGES test (hash-pinned runs "
					f"{', '.join(RUNTIME_SOURCES.values())}) the top display line names PAST CRANE "
					"after public 44 is set to 1 and is back to SWITCH EDGES after it is set to 0, exactly "
					"as it behaves for RAMP EXIT (45, an ordinary switch) and PAST SPINNER (41, the same "
					"A-16908/A-16909 opto pair, normalized by the mask). The ROM therefore treats public "
					"44 = 1 as active, and a recreation drives it as the known-working table does "
					"(switch44_Hit calls vpmTimer.PulseSw 44) and never inverts it. normally_closed is "
					"false: on WPC-95 the CPU reads the matrix through the security PIC (wpc.c wpc_pic_r "
					"returns coreGlobals.swMatrix), which holds the public level unchanged outside the "
					"inversion mask, so the matrix contact is closed exactly when the ROM reads the switch "
					"active and open when it is not actuated. The part identity fixes the opto "
					"construction, not the matrix contact's normal state; no retained source shows why "
					"this pair's contact rests open while 41-43's rest closed."
				)
				notes += (
					" Printed on the switch-locations parts list with an LED/photo-transistor opto pair and "
					"no separate switch part number, " + shaded + ". " + normalized
				)
			if address == 24:
				notes += " Physical part 5643-15190-00 is a permanently closed link used to prove the matrix is connected."
			if address == 22:
				notes += " Closed while the coin door is closed."
			if address in CRANE_AREA_NOTES:
				notes += " " + CRANE_AREA_NOTES[address]
			physical["notes"] = notes

			extra: dict[str, Any] = {
				"aliases": [{"namespace": "pinmame.switch", "value": str(address)}],
				"physical": physical,
				"wiring": _switch_wiring(address),
			}
			if unused:
				availability = "unused"
				extra["spatial"] = not_applicable("unused", MANUAL_SOURCE)
				label = f"Not Used Matrix Position {address}"
				refs = (MANUAL_SOURCE, CONTROLLER_SOURCE)
			elif kind == "constant":
				availability = "used"
				extra["constant_active"] = True
				extra["initial_active"] = True
				extra["spatial"] = not_applicable("constant", MANUAL_SOURCE)
				refs = (MANUAL_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE)
			else:
				availability = "used"
				extra["normally_closed"] = address in NORMALIZED_OPTO_SWITCHES
				if address in PULSED_SWITCHES:
					extra["pulse"] = True
				refs = (MANUAL_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE)
				if address in OPTO_SWITCHES - NORMALIZED_OPTO_SWITCHES:
					refs += tuple(RUNTIME_SOURCES.values())
				if address in {13, 14, 21, 22}:
					role = {13: "cabinet.start", 14: "cabinet.tilt", 21: "cabinet.slam-tilt", 22: "cabinet.coin-door"}[address]
					extra["roles"] = [role]
					extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
					physical["location"] = "cabinet interior" if address != 13 else "cabinet"
					if address == 22:
						extra["initial_active"] = True
				else:
					if address == 12:
						physical["quantity"] = 2
						physical["notes"] += (
							" The Switch Locations drawing shows two rebound switches, one in the inner lane wall and one at the left "
							"post triangle, and the script pulses 12 from the rubber at each of them (Switch12 and Switch12a)."
						)
					if address in {51, 52}:
						physical["quantity"] = 2
						physical["notes"] += (
							" The two placements are the holes on either side of the arm slot; the parts list prints a kick switch "
							"(A-17800) and a score switch (A-17794) for the slingshot and does not say which sits in front."
						)
					place(extra, identifier, "sensor")
			items.append(_device(identifier, label, kind, "pinmame.input.switch", address, availability, refs, **extra))

	flipper_inputs = {
		111: ("Lower Right Flipper EOS", "internal.flipper.lower.right.eos", "used", False, "leaf", "SW-1A-194", True),
		112: ("Lower Right Flipper Button", "flipper.lower.right.button", "used", False, "opto", "A-17316", True),
		113: ("Lower Left Flipper EOS", "internal.flipper.lower.left.eos", "used", False, "leaf", "SW-1A-194", True),
		114: ("Lower Left Flipper Button", "flipper.lower.left.button", "used", False, "opto", "A-17316", True),
		115: ("Spinner", "playfield.spinner", "used", False, "leaf", "5647-12693-24", True),
		116: ("Not Fitted Upper Right Flipper Button", "internal.unfitted.flipper-button", "unused", False, "opto", None, True),
		117: ("Not Used Upper Left Flipper EOS", "internal.unused.flipper", "unused", None, "leaf", None, True),
		118: ("Not Fitted Upper Left Flipper Button", "internal.unfitted.flipper-button", "unused", False, "opto", None, True),
	}
	for address, (label, role, availability, normally_closed, switch_type, part_number, keep_wiring) in flipper_inputs.items():
		wire, connection = FLIPPER_SWITCH_WIRING[address]
		location = (
			"cabinet flipper button" if role.endswith(".button") or role == "internal.unfitted.flipper-button"
			else "playfield spinner" if address == 115
			else "not installed" if address in {116, 117, 118}
			else "flipper assembly"
		)
		physical: dict[str, Any] = {"location": location}
		if switch_type:
			physical["switch_type"] = switch_type
		if part_number:
			physical["part_number"] = part_number
		notes = f"Printed Fliptronic grounded switch F{address - 110}."
		if address in {111, 113}:
			notes += (
				" PinMAME forces this end-of-stroke address every VBLANK: jyGameData's FLIP_SOL(FLIP_L) "
				"sets the lower-flipper FLIP_EOS bit, so core_updateSw recomputes it from core_getSol "
				"(the flipper hold coil state) plus CORE_FLIPSTROKETIME and writes it back into the "
				"matrix. A recreation must not drive it. Its normalized coordinate is the retained "
				"table's own flipper pivot center: the retained extraction contains no separate EOS "
				"contact object, so this is a documented projection onto the flipper assembly rather "
				"than a surveyed sensor position."
			)
		elif address in {116, 118}:
			notes += (
				" Junk Yard fits no upper flippers, so no physical upper-flipper button is installed (the "
				"Switch Locations page prints this position Not Used). jyGameData's FLIP_SW(FLIP_L | "
				"FLIP_U) includes the FLIP_U bit, so PinMAME's flipMask carries the upper-flipper button "
				"bit, but under LibPinMAME (g_fHandleKeyboard=0) the button bits are read straight from "
				"and written back to the matrix unchanged, so PinMAME publishes no meaningful runtime "
				"state at this address. (In keyboard mode core.c copies the lower-flipper key state into "
				"these bits because FLIP_BUT(FLIP_UR/UL) is unset, mirroring the FunHouse pattern.) "
				"Recorded unused."
			)
		elif availability == "unused":
			notes += (
				" Junk Yard fits no upper flippers: the Switch Locations page marks this position Not Used "
				"(both the assembly and switch part columns print NOT USED). jyGameData's FLIP_SOL(FLIP_L) "
				"sets no FLIP_EOS bit for the upper flippers, so this EOS address is dead and PinMAME never "
				"publishes state at it."
			)
		elif switch_type == "opto":
			notes += (
				" The switch matrix's Fliptronic block shades this position as an opto that is typically "
				"closed. That is the resting opto beam. WPC-95 reads the flipper column inverted and outside "
				"the matrix mask, so the contact the CPU sees is open until the button is pressed, and the "
				"public switch state is already normalized."
			)
		physical["notes"] = notes
		extra: dict[str, Any] = {
			"aliases": [
				{"namespace": "pinmame.switch", "value": str(address)},
				{"namespace": "manual.address", "value": f"F{address - 110}"},
			],
			"roles": [role],
			"physical": physical,
		}
		if keep_wiring:
			extra["wiring"] = {"board": "WPC-95 CPU board", "drive_wire": wire, "drive_connection": connection}
		if availability == "unused":
			extra["spatial"] = not_applicable("unused", MANUAL_SOURCE)
			if normally_closed is not None:
				extra["normally_closed"] = bool(normally_closed)
		else:
			extra["normally_closed"] = bool(normally_closed)
			if role.endswith(".button"):
				extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
			else:
				place(extra, f"switch.generic-{address}", "sensor")
		items.append(
			_device(
				f"switch.generic-{address}",
				label,
				"switch",
				"pinmame.input.switch",
				address,
				availability,
				(MANUAL_SOURCE, CONTROLLER_SOURCE, CORE_SOURCE),
				**extra,
			)
		)

	dip_labels = {n: f"CPU DIP {n} (country/option configuration bit)" for n in range(1, 9)}
	for address in range(1, 9):
		items.append(
			_device(
				f"switch.dip-{address}",
				dip_labels[address],
				"dip_switch",
				"pinmame.input.dip",
				address,
				"used",
				(MANUAL_SOURCE, CONTROLLER_SOURCE, CORE_SOURCE),
				aliases=[
					{"namespace": "pinmame.dip", "value": str(address)},
					{"namespace": "manual.address", "value": f"SW{address}"},
				],
				physical={
					"location": "WPC-95 CPU board U27",
					"switch_type": "dip",
					"notes": (
						"WPC-95 CPU-board country/option configuration DIP bank. The retained manual's own "
						"front-matter DIP Switch Chart documents five country combinations (America, European, "
						"French, German, Spain) across SW1-SW8."
					),
				},
				spatial=not_applicable("dip_switch", MANUAL_SOURCE),
			)
		)
	return items


def output_id(label: str) -> str:
	return f"device.{slug(label)}"

def solenoid_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in range(1, 51):
		if address in SOLENOID_LABELS:
			label = SOLENOID_LABELS[address]
			identifier = output_id(label)
			wiring_data = SOLENOID_WIRING[address]
			if 17 <= address <= 20 or 22 <= address <= 28:
				kind = "flasher"
			else:
				kind = "coil"
			physical: dict[str, Any] = {}
			part_number = wiring_data.get("part_number")
			if part_number and kind != "flasher":
				physical["part_number"] = part_number
			if address in SOLENOID_ASSEMBLIES:
				physical["assembly_part_number"] = SOLENOID_ASSEMBLIES[address]
			printed_type = wiring_data.get("printed_type", "")
			if address in {45, 46, 47, 48}:
				# The printed Solenoid/Flasher Table numbers these lower-flipper circuits 29-32 (Lwr Rt
				# Power/Hold, Lwr Lt Power/Hold), not 45-48; the manual alias is recorded below.
				notes = f"Printed lower-flipper circuit for public address {address:02d}."
			else:
				notes = f"Printed solenoid/flasher table entry {address:02d} ({printed_type})."
			if address in {4, 8, 12, 13, 14}:
				notes = (
					f"Printed solenoid {address:02d} is NOT USED: the Solenoid/Flasher Table lists the row "
					"with a driver transistor and a drive wire color but a blank Voltage Connections, Drive "
					"Connections, and Part Number column, and the Solenoid/Flashlamp Locations page prints "
					f"item {address:02d} Not Used with a blank assembly number. Enumerated-but-unfitted; "
					"no physical device is created."
				)
			if kind == "flasher" and address in FLASHER_QTY:
				bulbs, quantity, _playfield_emitters = FLASHER_QTY[address]
				physical["quantity"] = quantity
				notes += f" Printed flashlamp complement: {bulbs}."
			if address in SOLENOID_CALLBACKS:
				notes += f" Retained script callback/driver: {SOLENOID_CALLBACKS[address]}."
			if address in {45, 46, 47, 48}:
				notes += (
					" PinMAME's public lower-flipper addresses are 45-48 while the printed table numbers the "
					"same circuits 29-32; the manual address is preserved as an alias. The two windings of "
					"each flipper (power and hold) share one coordinate at the flipper assembly pivot, and "
					"the same pivot anchor is used for the corresponding EOS switch (public 111/113), so "
					"these are co-located placements rather than independent sockets."
				)
			if address in {33, 34, 35, 36}:
				notes += (
					" Printed upper-flipper circuit that is not fitted: the switch locations and flipper "
					"circuit rows both print NOT USED for the upper flipper positions, and jyGameData's "
					"FLIP_SOL(FLIP_L) never routes these four addresses through any flipper-coil path."
				)
			physical["notes"] = notes

			wiring: dict[str, Any] = {"board": "WPC-95 power driver board", "driver_transistor": wiring_data["driver_transistor"]}
			if "control_connection" in wiring_data:
				wiring["control_connection"] = wiring_data["control_connection"]
			if "power_connection" in wiring_data:
				wiring["power_connection"] = wiring_data["power_connection"]
			aliases = [{"namespace": "pinmame.solenoid", "value": str(address)}]
			if address in MANUAL_SOLENOID_ALIASES:
				aliases.append({"namespace": "manual.address", "value": MANUAL_SOLENOID_ALIASES[address]})
			else:
				aliases.append({"namespace": "manual.address", "value": f"{address:02d}"})
			extra: dict[str, Any] = {"aliases": aliases, "physical": physical, "wiring": wiring}
			if address in {4, 8, 12, 13, 14} or address in {33, 34, 35, 36}:
				availability = "unused"
				extra["roles"] = ["internal.unused.wpc-output" if address >= 33 else "internal.unfitted"]
				extra["spatial"] = not_applicable("unused", MANUAL_SOURCE)
			else:
				availability = "used"
			role = "emitter" if kind == "flasher" else "effect"
			if address in {4, 8, 12, 13, 14} or address in {33, 34, 35, 36}:
				pass  # spatial already set to not_applicable("unused") above
			elif address == 7:
				extra["roles"] = ["cabinet.knocker"]
				extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
			elif address == 18:
				extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
			else:
				if address in {27, 28}:
					physical["notes"] += (
						" Three large flash-lamp sockets sit in the rear area where the location drawing prints 27 once and 28 twice, each beside its own "
						"number, which is what the printed #89 bulbs ask for; the small sockets around them carry general illumination. The positions "
						"are the holes of these sockets, confirmed on photographs of a bare board."
					)
					if address == 28:
						physical["notes"] += " A fourth large hole between its two sockets, at (0.357, 0.089), has no socket on any photograph that shows it."
				if address == 25:
					physical["notes"] += " The position is read from the location drawing, which prints the bulb beside the shooter lane; the table has no object for it."
				place(extra, identifier, role)
			refs = (MANUAL_SOURCE, CORE_SOURCE)
			if address in SOLENOID_CALLBACKS:
				refs = (MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE)
			items.append(_device(identifier, label, kind, "pinmame.output.solenoid", address, availability, refs, **extra))
			continue

		record = {
			29: ("WPC State Channel 29", "used"),
			30: ("WPC State Channel 30", "used"),
			31: ("PinMAME Fast-Flip Game-On State", "used"),
			32: ("Unused WPC State Channel 32", "unused"),
			37: ("Unused WPC-95 LPDC Output 37", "unused"),
			38: ("Unused WPC-95 LPDC Output 38", "unused"),
			39: ("Unused WPC-95 LPDC Output 39", "unused"),
			40: ("Unused WPC-95 LPDC Output 40", "unused"),
			41: ("Unused WPC-95 LPDC Mirror 41", "unused"),
			42: ("Unused WPC-95 LPDC Mirror 42", "unused"),
			43: ("Unused WPC-95 LPDC Mirror 43", "unused"),
			44: ("Unused WPC-95 LPDC Mirror 44", "unused"),
			49: ("PinMAME Simulator Ball-Shooter Channel", "used"),
			50: ("Reserved WPC Output 50", "unused"),
		}[address]
		label, availability = record
		identifier = output_id(label)
		notes = {
			29: "PinMAME mirrors one of the WPC J111 general-purpose register bits here; it is a meaningful runtime state channel, not a Junk Yard playfield device.",
			30: "PinMAME mirrors the second WPC J111 general-purpose register bit here; it is a meaningful runtime state channel, not a Junk Yard playfield device.",
			31: "PinMAME's synthetic game-on state. Junk Yard sets wpc_set_fastflip_addr(0x80), so this channel reflects the ROM's fast-flip flag rather than a physical game-on relay.",
			32: "PinMAME's WPC remap has no fourth state bit; public address 32 is constant zero.",
			37: "Unused WPC-95 LPDC general-purpose output; Junk Yard has no DC-motor LPDC output.",
			38: "Unused WPC-95 LPDC general-purpose output; Junk Yard has no DC-motor LPDC output.",
			39: "Unused WPC-95 LPDC general-purpose output; Junk Yard has no DC-motor LPDC output.",
			40: "Unused WPC-95 LPDC general-purpose output; Junk Yard has no DC-motor LPDC output.",
			41: "Unused WPC-95 LPDC mirror of output 37; both the real output and its mirror are unpopulated.",
			42: "Unused WPC-95 LPDC mirror of output 38; both the real output and its mirror are unpopulated.",
			43: "Unused WPC-95 LPDC mirror of output 39; both the real output and its mirror are unpopulated.",
			44: "Unused WPC-95 LPDC mirror of output 40; both the real output and its mirror are unpopulated.",
			49: "PinMAME's simulator-only ball-shooter channel (sShooterRel), consumed by the built-in ball simulator; it has no WPC-95 hardware output.",
			50: "Reserved PinMAME output position before the first custom-output boundary; jyGameData declares no custSol.",
		}[address]
		roles = ["internal.duplicate.lpdc-mirror"] if address in {41, 42, 43, 44} else ["internal.unused.wpc-output"]
		if address in {29, 30, 31}:
			roles = ["internal.wpc-state"]
		virtual_aliases = [{"namespace": "pinmame.solenoid", "value": str(address)}]
		items.append(
			_device(
				identifier,
				label,
				"virtual",
				"pinmame.output.solenoid",
				address,
				availability,
				(CONTROLLER_SOURCE, CORE_SOURCE),
				aliases=virtual_aliases,
				roles=roles,
				physical={"notes": notes},
				spatial=not_applicable("virtual", CORE_SOURCE),
			)
		)
	return items


def lamp_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for column in range(1, 9):
		for row in range(1, 9):
			address = column * 10 + row
			label = LAMP_LABELS.get(address)
			unused = address in {56, 87}
			identifier = f"lamp.matrix-{address}"
			physical: dict[str, Any] = {"quantity": 2 if address in {67, 78} else 1}
			bulb = LAMP_BULB.get(address)
			notes = f"Printed lamp-matrix drive column {column}, return row {row}."
			if bulb:
				notes += f" Printed bulb type {bulb}."
			if address == 88:
				notes += " Cabinet button lamp inside the illuminated start button assembly, sharing its assembly part number with switch 13."
			if address in INSERT_PANEL_LAMPS:
				notes += " The Lamp Locations page footnotes this lamp as located on the insert panel and it has no playfield drawing icon."
			if address == 86:
				notes += (
					" The Lamp Locations page marks this row with the asterisk for insert-panel lamps. That is a misprint: the "
					"row prints the #44 bulb and holder A-17835 of a playfield lamp where the real insert-panel rows print "
					"dashes, the page's drawing points at the crane arrow insert, and owner photographs show that insert in the "
					"playfield and its socket below it."
				)
			if address in {67, 78}:
				notes += " The two bulbs shine up through the two holes behind the slingshot."
			physical["notes"] = notes

			drive_wire, drive_connection, column_driver = LAMP_COLUMN_WIRING[column]
			return_wire, return_connection, row_driver = LAMP_ROW_WIRING[row]
			extra: dict[str, Any] = {
				"aliases": [
					{"namespace": "pinmame.lamp", "value": str(address)},
					{"namespace": "manual.address", "value": f"{address:02d}"},
				],
				"physical": physical,
				"wiring": {
					"board": "WPC-95 power driver board",
					"drive_wire": drive_wire,
					"drive_connection": drive_connection,
					"return_wire": return_wire,
					"return_connection": return_connection,
					"driver_transistor": f"{column_driver} column driver with {row_driver} row driver",
				},
			}
			if unused:
				availability = "unused"
				extra["spatial"] = not_applicable("unused", MANUAL_SOURCE)
				label = f"Not Used Lamp Position {address}"
			elif address == 88:
				availability = "used"
				extra["roles"] = ["cabinet.start"]
				extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
			elif address in INSERT_PANEL_LAMPS:
				availability = "used"
				extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
			else:
				availability = "used"
				place(extra, identifier, "emitter")
			items.append(
				_device(
					identifier,
					label,
					"lamp",
					"pinmame.output.lamp",
					address,
					availability,
					(MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE, *((PHOTOS_SOURCE, UNDERSIDE_SOURCE) if address == 86 else ())),
					**extra,
				)
			)
	return items

def gi_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address, (label, connections, transistor, bulb) in GI_STRINGS.items():
		identifier = f"gi.string-{address + 1}"
		notes = f"Printed general-illumination string {address + 1:02d} ({label})."
		extra: dict[str, Any] = {}
		if address in {0, 1}:
			notes += (
				" The manual prints no per-string bulb count. The points are the holes of the sockets, read on the board picture inside the "
				"retained table and confirmed on photographs of a bare board. "
				+ (
					"This string feeds sockets of the right half: brown and white wires end at the rear right corner, at the right edge and beside "
					"the lower right lanes. "
					if address == 0
					else "This string feeds sockets of the left half: orange wires end beside the lower left lanes and at the left slingshot. "
				)
				+ "The retained script's UpdateGI splits the lights differently, 28 against four at the rear left, and several of its lights stand where the board has no socket; the wires "
				"disprove that split. " + GI_STRING_BLOCKER
			)
			extra["physical"] = {"notes": notes}
			place(extra, identifier, "emitter")
		else:
			if address == 2:
				notes += (
					" Backbox insert-panel illumination behind the translite. The retained script's UpdateGI "
					"has a case 2 for this string, but its whole body is two commented-out VBScript lines "
					"('BackGlass Junk Yard logo On/Off'), so no address 0-4 outside 0/1 produces any visual "
					"effect; this string has no playfield coordinate."
				)
			elif address == 4:
				notes += (
					" Backbox insert-panel illumination that additionally feeds a cabinet bulb through J104. "
					"The retained script's UpdateGI handles only GI addresses 0-2, so this string has no "
					"playfield coordinate."
				)
			else:
				notes += (
					" Backbox insert-panel illumination behind the translite. The retained script's UpdateGI "
					"handles only GI addresses 0-2, so this string has no playfield coordinate."
				)
			extra["roles"] = ["cabinet.insert-panel"]
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
			extra["physical"] = {"notes": notes}
		extra["wiring"] = {
			"board": "WPC-95 power driver board",
			"control_connection": connections,
			"driver_transistor": transistor,
		}
		items.append(
			_device(
				identifier,
				label,
				"gi",
				"pinmame.output.gi",
				address,
				"used",
				(MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE, *((PHOTOS_SOURCE, REGISTER_SOURCE, WIRES_SOURCE) if address in {0, 1} else ())),
				aliases=[
					{"namespace": "pinmame.gi", "value": str(address)},
					{"namespace": "manual.address", "value": f"{address + 1:02d}"},
				],
				**extra,
			)
		)
	return items


def displays() -> list[dict[str, Any]]:
	return [
		{
			"id": "display.dmd",
			"label": "128x32 dot-matrix display",
			"kind": "dmd",
			"controller_index": 0,
			"width": 128,
			"height": 32,
			"spatial": not_applicable("cabinet_or_service", CORE_SOURCE, MANUAL_SOURCE),
			"provenance": provenance(CORE_SOURCE, MANUAL_SOURCE),
		}
	]


def mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier, label, kind, actuators, sensors, behavior, positions, *refs, assembly_part_number=None):
		record = {
			"id": identifier,
			"label": label,
			"kind": kind,
			"actuators": actuators,
			"sensors": sensors,
			"behavior": behavior,
			"provenance": provenance(*refs),
		}
		if assembly_part_number:
			record["assembly_part_number"] = assembly_part_number
		if positions:
			record["positions"] = [
				{"id": position_id, "label": position_label, "sensors": position_sensors, "description": description}
				for position_id, position_label, position_sensors, description in positions
			]
		return record

	sw = lambda n: f"switch.matrix-{n}"
	return [
		mechanism(
			"mechanism.trough",
			"Four-ball trough and ball release",
			"kicker",
			[output_id("Trough")],
			[sw(31), sw(32), sw(33), sw(34), sw(35)],
			"Four balls rest on trough optos 32-35; the retained script's cvpmTrough helper (bsTrough) reads "
			"them as a plain switch array [32,33,34,35] and ejects the ball nearest the shooter lane through "
			"solenoid 9 (Trough), pulsing trough-eject opto 31 in the same SolTrough event. All five positions "
			"are printed optos that rest closed, normalized by PinMAME's column-3 inverted-switch mask bits.",
			[
				("ball-1", "Trough Ball 1 (eject position)", [sw(32)], "Ball nearest the eject coil."),
				("ball-2", "Trough Ball 2", [sw(33)], "Second trough position."),
				("ball-3", "Trough Ball 3", [sw(34)], "Third trough position."),
				("ball-4", "Trough Ball 4 (drain entrance)", [sw(35)], "Drain entrance."),
				("eject", "Trough eject", [sw(31)], "Opto pulsed as the ejected ball leaves."),
			],
			VPX_SCRIPT_SOURCE, MANUAL_SOURCE, CORE_SOURCE,
			assembly_part_number="A-19963-1",
		),
		mechanism(
			"mechanism.shooter-lane",
			"Shooter lane and auto plunger",
			"kicker",
			[output_id("Auto Plunger")],
			[sw(18)],
			"The ball ejected from the trough rests on shooter-lane switch 18 and auto-plunger coil 1 launches "
			"it; the retained script's Autoplunger handler pulls back and fires the Auto_Plunger only when "
			"switch 18 is active.",
			[("shooter", "Ball in shooter lane", [sw(18)], "Shooter-lane switch.")],
			MANUAL_SOURCE, CORE_SOURCE,
			assembly_part_number="A-21022",
		),
		mechanism(
			"mechanism.crane",
			"Crane arm and wrecking ball",
			"toy",
			[output_id("Power Crane"), output_id("Hold Crane")],
			[sw(28)] + [sw(address) for address in WRECKING_BALL_TARGETS],
			"The Moving Crane Assembly A-21523 (Wrecking Ball & Back Panel Assembly parts list, 2-20) is a crane "
			"arm on an axle at the crane mount, lifted through a plunger by one A-20099 coil assembly, with the "
			"wrecking ball hanging from the arm on a cable assembly (A-21326). The solenoid table prints that "
			"coil part for both solenoid 3 (Power Crane, high power) and solenoid 15 (Hold Crane, low power). "
			"The retained script lifts the arm, and the wrecking ball with it, while solenoid 3 is on, keeps it "
			"up while solenoid 15 is on and lets it drop when both are off. Switch 28 (Crane Down), the "
			"assembly's micro mini switch, is closed while the arm is down and open while it is up. The "
			"wrecking ball swings freely when the game ball strikes it, and its swing is registered by the "
			"Wreck Ball Target Assembly A-21247 (2-29), an arc of five target switches around it wired as 46, "
			"47, 48, 53 and 54; the retained table models the swing with a hidden pendulum that strikes walls "
			"SWCar1-SWCar5. The arm only lifts and drops: no switch reports a left or right position. Switches "
			"15 and 38 (Top Left/Right Crane) are red standup targets beside the centre channel and 44 (Past "
			"Crane) is a lane switch at the top left; none of them is part of this mechanism.",
			[
				("down", "Arm down", [sw(28)], "Arm lowered and wrecking ball low; switch 28 closed."),
				("up", "Arm up", [sw(28)], "Arm lifted by solenoid 3 and held by solenoid 15; switch 28 open."),
				("swing-46", "Wrecking ball against Car Target 1 (Left)", [sw(46)], "Target switch on the wrecking-ball arc."),
				("swing-47", "Wrecking ball against Car Target 2", [sw(47)], "Target switch on the wrecking-ball arc."),
				("swing-48", "Wrecking ball against Car Target 3", [sw(48)], "Target switch on the wrecking-ball arc."),
				("swing-53", "Wrecking ball against Car Target 4", [sw(53)], "Target switch on the wrecking-ball arc."),
				("swing-54", "Wrecking ball against Car Target 5 (Right)", [sw(54)], "Target switch on the wrecking-ball arc."),
			],
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, VPX_TABLE_SOURCE, CORE_SOURCE,
			assembly_part_number="A-21523 / A-21247",
		),
		mechanism(
			"mechanism.refrigerator-popper",
			"Refrigerator popper",
			"kicker",
			[output_id("Refrigerator Popper")],
			[sw(37), sw(36), sw(43)],
			"The retained script's second cvpmBallStack helper (bsFridgePopper) uses switch 37 as its entry "
			"ball-position switch and switches 36/43 as the Fridge ball-stack array; solenoid 2 fires the "
			"popper to eject a captured ball back to the playfield.",
			[
				("entry", "Ball in refrigerator popper", [sw(37)], "Popper entry position."),
				("stack-1", "Lock Up 2", [sw(36)], "Second ball held in the refrigerator lock."),
				("stack-2", "Lock Jam", [sw(43)], "Popper internal position."),
			],
			VPX_SCRIPT_SOURCE, MANUAL_SOURCE, CORE_SOURCE,
			assembly_part_number="A-21216",
		),
		mechanism(
			"mechanism.bus-diverter",
			"Bus ramp diverter",
			"diverter",
			[output_id("Bus Diverter")],
			[],
			"Solenoid 6 rotates a diverter flap (Sol6, a stopping wall/diverter object) that selects whether a "
			"ball entering the bus ramp lane continues to the top of the playfield or drops back; the retained "
			"script's BusDiverter handler sets Sol6.IsDropped accordingly. The manual documents no dedicated "
			"switch for this device.",
			[],
			VPX_SCRIPT_SOURCE, MANUAL_SOURCE,
			assembly_part_number="A-21409-1",
		),
		mechanism(
			"mechanism.dog",
			"Spike the dog mechanism",
			"motorized",
			[output_id("Move Dog")],
			[sw(74)],
			"Solenoid 16 (Move Dog) drives the dog-house spike arm; the retained script's SpikeBark/SpikeTimer "
			"handlers pulse the spike spike.transy up and down while switch 74 (Dog Entry) reports a ball in the "
			"dog-house entry scoop.",
			[("entry", "Ball in dog-house entry", [sw(74)], "Dog Entry switch.")],
			VPX_SCRIPT_SOURCE, MANUAL_SOURCE, CORE_SOURCE,
			assembly_part_number="A-21383",
		),
		mechanism(
			"mechanism.scoop",
			"Fork-lift scoop (up/down)",
			"kicker",
			[output_id("Scoop Down"), output_id("Scoop Up")],
			[sw(72), sw(73)],
			"The two-way fork-lift scoop at the center-right of the playfield lowers (solenoid 5, Scoop Down) "
			"and raises (solenoid 21, Scoop Up) to fling a ball from switch 73 (Scoop Made); the retained "
			"script's ScoopDown/ScoopUp handlers drive the fork-arm primitives and toggle switch 72 to report "
			"the scoop's own state.",
			[
				("made", "Ball in the scoop", [sw(73)], "Scoop Made switch."),
				("down", "Scoop lowered", [sw(72)], "State switch toggled by the ScoopDown handler."),
			],
			VPX_SCRIPT_SOURCE, MANUAL_SOURCE, CORE_SOURCE,
			assembly_part_number="A-21220",
		),
		mechanism(
			"mechanism.toaster-gun",
			"Toaster gun and rebound",
			"other",
			[],
			[sw(11), sw(12)],
			"The Toaster Gun (switch 11) is a target beside the scoop. Two rebound switches at the left lane share "
			"switch 12 (part A-17794); the retained script pulses it from the rubber at each of them.",
			[
				("gun", "Toaster Gun switch", [sw(11)], "Toaster-gun target."),
				("rebound", "Rebound Switch", [sw(12)], "Rebound switch (two positions, A-17794)."),
			],
			VPX_SCRIPT_SOURCE, MANUAL_SOURCE,
			assembly_part_number="A-18530-6",
		),
		mechanism(
			"mechanism.three-banks",
			"Upper and lower three-bank target clusters",
			"other",
			[],
			[sw(56), sw(57), sw(58), sw(61), sw(62), sw(63), sw(64), sw(65), sw(66), sw(76), sw(77), sw(78)],
			"Four clusters of three standup targets each: Upper Right 3-Bank (61-63), Upper Left 3-Bank "
			"(64-66), Lower Left 3-Bank (56-58) and Right 3-Bank (76-78). All use part A-21349-1 (lower/right "
			"clusters) or A-21351-1..-6 (upper clusters).",
			[
				("ur-top", "Upper Right 3-Bank Top", [sw(63)], "Upper-right cluster top."),
				("ur-mid", "Upper Right 3-Bank Middle", [sw(62)], "Upper-right cluster middle."),
				("ur-bot", "Upper Right 3-Bank Bottom", [sw(61)], "Upper-right cluster bottom."),
				("ul-top", "Upper Left 3-Bank Top", [sw(66)], "Upper-left cluster top."),
				("ul-mid", "Upper Left 3-Bank Middle", [sw(65)], "Upper-left cluster middle."),
				("ul-bot", "Upper Left 3-Bank Bottom", [sw(64)], "Upper-left cluster bottom."),
				("ll-top", "Lower Left 3-Bank Top", [sw(58)], "Lower-left cluster top."),
				("ll-mid", "Lower Left 3-Bank Middle", [sw(57)], "Lower-left cluster middle."),
				("ll-bot", "Lower Left 3-Bank Bottom", [sw(56)], "Lower-left cluster bottom."),
				("r-top", "Right 3-Bank Top", [sw(78)], "Right cluster top."),
				("r-mid", "Right 3-Bank Middle", [sw(77)], "Right cluster middle."),
				("r-bot", "Right 3-Bank Bottom", [sw(76)], "Right cluster bottom."),
			],
			VPX_SCRIPT_SOURCE, MANUAL_SOURCE,
			assembly_part_number="A-21349-1 / A-21351",
		),
		mechanism(
			"mechanism.slingshots",
			"Left and right slingshots",
			"other",
			[output_id("Left Slingshot"), output_id("Right Slingshot")],
			[sw(51), sw(52)],
			"Each slingshot assembly has a kick switch (A-17800) and a score switch (A-17794); "
			"the retained script's LeftSlingShot_Slingshot/RightSlingShot_Slingshot handlers pulse switches 51 "
			"and 52 while coils 10/11 articulate the arms.",
			[
				("left", "Left slingshot", [sw(51)], "Left slingshot score switch."),
				("right", "Right slingshot", [sw(52)], "Right slingshot score switch."),
			],
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE,
			assembly_part_number="B-9362-R-3",
		),
		mechanism(
			"mechanism.spinner",
			"Spinner",
			"other",
			[],
			["switch.generic-115"],
			"The Fliptronic F5 position is a playfield spinner (part 5647-12693-24), not a flipper contact; the "
			"retained script's Switch115_Spin handler pulses switch 115 on each revolution.",
			[("spinner", "Spinner", ["switch.generic-115"], "Spinner switch.")],
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE,
			assembly_part_number="5647-12693-24",
		),
		mechanism(
			"mechanism.lower-flippers",
			"Lower flipper pair",
			"other",
			[output_id("Lower Right Flipper Power"), output_id("Lower Right Flipper Hold"), output_id("Lower Left Flipper Power"), output_id("Lower Left Flipper Hold")],
			["switch.generic-111", "switch.generic-112", "switch.generic-113", "switch.generic-114"],
			"Two FL-11629 flippers on Fliptronic circuits. Each flipper has a separate power and hold winding: "
			"the ROM energizes the power winding on the cabinet button opto (112 right, 114 left), then drops "
			"to the hold winding once the end-of-stroke leaf switch (111 right, 113 left) closes. Printed "
			"circuits 29/30 (Lwr Rt Power/Hold) and 31/32 (Lwr Lt Power/Hold) map to public addresses 45-48.",
			[
				("right", "Lower right flipper", ["switch.generic-111", "switch.generic-112"], "Button opto 112 and end-of-stroke switch 111."),
				("left", "Lower left flipper", ["switch.generic-113", "switch.generic-114"], "Button opto 114 and end-of-stroke switch 113."),
			],
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE,
			assembly_part_number="A-15849-R-2 right with A-15849-L-2 left",
		),
	]


def relationships() -> list[dict[str, Any]]:
	return [
		{
			"id": "relationship.trough-eject-opto",
			"kind": "pulse",
			"source": output_id("Trough"),
			"destination": "switch.matrix-31",
			"provenance": provenance(VPX_SCRIPT_SOURCE, MANUAL_SOURCE),
		},
		{
			"id": "relationship.scoop-down-sets-scoop-down-switch",
			"kind": "direct",
			"source": output_id("Scoop Down"),
			"destination": "switch.matrix-72",
			"provenance": provenance(VPX_SCRIPT_SOURCE),
		},
		{
			"id": "relationship.scoop-up-clears-scoop-down-switch",
			"kind": "direct",
			"source": output_id("Scoop Up"),
			"destination": "switch.matrix-72",
			"provenance": provenance(VPX_SCRIPT_SOURCE),
		},
	]


def drivers() -> list[dict[str, Any]]:
	catalog = load_json(ROOT / "catalog/pinmame.json")
	by_id = {record["id"]: record for record in catalog["drivers"]}
	items: list[dict[str, Any]] = []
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

def build() -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": "williams.junkyard.1996",
			"name": "Junk Yard",
			"manufacturer": "Williams",
			"year": 1996,
			"kind": "physical_pinball",
			"ipdb_id": 4014,
			"model_number": "16-50052-101",
			"playfield": {
				"width": TABLE_WIDTH,
				"height": TABLE_HEIGHT,
				"units": "vpx",
				"provenance": provenance(VPX_TABLE_SOURCE),
			},
			"opdb_id": "GRLlj-MQZN8",
		},
		"coverage": {
			"status": "partial",
			"missing": ["spatial_placement"],
			"dimensions": {
				"catalog_identity": "validated",
				"address_enumeration": "validated",
				"semantic_naming": "validated",
				"physical_wiring": "validated",
				"mechanisms": "validated",
				"variant_coverage": "validated",
				"recreation_knowledge": "validated",
				"spatial_placement": "candidate",
			},
		},
		"controller": {
			"platform": "pinmame.wpc-95",
			"hardware_generation": "0x80",
			"inversion_applied_by_emulator": True,
		},
		"drivers": drivers(),
		"inputs": input_devices(),
		"outputs": solenoid_outputs() + lamp_outputs() + gi_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": source_records(),
		"knowledge": {"path": "knowledge/williams/junkyard-1996.md", "status": "complete"},
		"conflicts": [],
	}
	identifiers = [device["id"] for device in definition["inputs"] + definition["outputs"]]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"Junk Yard device identifiers are not unique: {duplicates}")
	return definition


def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	placements = [
		(device, placement)
		for device in definition["inputs"] + definition["outputs"]
		for placement in (device.get("spatial") or {}).get("placements", [])
	]
	by_status = {status: sorted(placement["id"] for _, placement in placements if placement["provenance"]["status"] == status) for status in ("validated", "observed")}
	not_applicable_devices: dict[str, list[str]] = {}
	for device in definition["inputs"] + definition["outputs"]:
		if device["spatial"]["status"] == "not_applicable":
			not_applicable_devices.setdefault(device["spatial"]["reason"], []).append(device["id"])
	return {
		"format": "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": definition["machine"]["id"],
		"status": "partial",
		"blockers": [
			"G.I. strings 1 and 2: " + GI_STRING_BLOCKER,
			"The other observed positions have no check that could have failed: their drawing callout ends beside the part, the drawing gives the position itself, or the photograph's control points do not enclose them. Resolution path: a photograph of the wired underside of the front and rear ends of the playfield, square to the board.",
		],
		"coordinate_convention": {
			"space": "playfield",
			"source_bounds": {"left": 0.0, "top": 0.0, "right": TABLE_WIDTH, "bottom": TABLE_HEIGHT},
			"x": f"x/{TABLE_WIDTH:g}; 0=left, 1=right",
			"y": f"y/{TABLE_HEIGHT:g}; 0=rear/backglass, 1=apron/player",
		},
		"extraction": {
			"fail_closed": True,
			"file_count": EXTRACTION_FILE_COUNT,
			"manifest_algorithm": "Canonical JSON containing format/version and every extracted file as sorted relative POSIX path, byte size, and SHA-256.",
			"manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			"manifest_uri": "external:pinmame-vpx-sources/williams/junkyard-1996/extracted-vpxtool.manifest.json",
			"source_ref": VPX_EXTRACTION_SOURCE,
			"total_bytes": EXTRACTION_TOTAL_BYTES,
			"vpxtool_version": "vpxtool git:v0.33.3",
		},
		"source_hashes": {
			"embedded_script_sha256": SCRIPT_SHA256,
			"manual_sha256": MANUAL_SHA256,
			"table_sha256": TABLE_SHA256,
			"positions_seed_sha256": _file_sha256(POSITIONS_PATH),
			"photograph_fits_seed_sha256": _file_sha256(PHOTOGRAPH_FITS_PATH),
			"photo_register_seed_sha256": _file_sha256(REGISTER_PATH),
			"gi_strings_seed_sha256": _file_sha256(GI_PATH),
		},
		"placement_count": len(placements),
		"placements_by_status": by_status,
		"basis": {identifier: GEOMETRY.basis[identifier] for _, placement in placements for identifier in [placement["id"]]},
		"drawing_callouts": drawing_callouts.summary(GEOMETRY.callouts, GEOMETRY.decisions, "tools/seeds/williams/junkyard-1996-callouts.json", _file_sha256(CALLOUTS_PATH)),
		"photograph": {
			"source_ref": UNDERSIDE_SOURCE,
			"controls": len(GEOMETRY.fits["controls"]),
			"control_leave_one_out_max": round(max(GEOMETRY.control_offsets.values()), 4),
			"check_limit": GEOMETRY.fits["check_limit"],
		},
		"bare_boards": {"source_ref": REGISTER_SOURCE, "limit": GEOMETRY.register["limit"], "pages": GEOMETRY.holes["pages"]},
		"general_illumination": GEOMETRY.wires,
		"retired_placements": GEOMETRY.strings["retired_placements"],
		"not_applicable_devices": {reason: sorted(devices) for reason, devices in sorted(not_applicable_devices.items())},
		"projections": [{"placement": identifier, "reason": reason} for identifier, reason in sorted(PROJECTIONS.items())] + [
			{"placement": identifier, "reason": f"Shares the point of {entry['shares']}: the same assembly."}
			for identifier, entry in sorted(GEOMETRY.entries.items()) if "shares" in entry
		],
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	summary, photograph = report["drawing_callouts"], report["photograph"]
	lines = [
		"# Junk Yard (Williams, 1996) spatial review",
		"",
		f"{len(report['placements_by_status']['validated'])} of {report['placement_count']} positions are validated and "
		f"{len(report['placements_by_status']['observed'])} are observed. The definition stays partial.",
		"",
		"## Blockers",
		"",
		*[f"- {blocker}" for blocker in report["blockers"]],
		"",
		"## Evidence",
		"",
		f"- Table: `Junk Yard (Williams 1996).vpx` v1.3 by mfuegemann, SHA-256 `{TABLE_SHA256}`, bounds `{TABLE_BOUNDS}`. "
		f"Its extraction has {EXTRACTION_FILE_COUNT} files, manifest SHA-256 `{EXTRACTION_MANIFEST_SHA256}`. It is the only "
		"retained table; a newer script is a rework of the same one.",
		"- Location drawings, manual pages 2-35, 2-37 and 2-39: an independent reader read every callout. The three pages print "
		"the same drawing, so 46 lamp inserts of page 2-37 are the controls of all three. "
		f"{summary['validated']} of {summary['checked']} checked positions agree within {summary['limit']}.",
		f"- Underside photograph, Pinside post 3651580: {photograph['controls']} control points, largest leave-one-out offset "
		f"{photograph['control_leave_one_out_max']}. A read validates a position only inside the outline of the control points.",
		f"- Bare boards: {len(report['bare_boards']['pages']) - 1} photographs show the holes that the board picture inside the table shows. Each hole used here agrees within "
		f"{report['bare_boards']['limit']} on at least one photograph whose control points enclose it. The close photograph of the rear underside also "
		"shows the sockets of lamps 11-16 on their boards; they stand above the wood, so they confirm the lamps only within 0.05 and in the right order.",
		"",
		"## Observed positions",
		"",
		*[f"- `{identifier}`" for identifier in report["placements_by_status"]["observed"] if not identifier.startswith("gi.")],
		"- the G.I. sockets marked open below",
		"",
		"## Positions read off a drawing",
		"",
		"The table has no usable object for these parts, so the end of the printed callout line is the position. Those marked "
		"extrapolated lie outside the outline of the page's control points, where the fit is only an estimate. A second drawing or "
		"photograph with control points around them would confirm them.",
		"",
		*[f"- `{identifier}`: page {item['page']}{', extrapolated' if item['extrapolated'] else ''}" for identifier, basis in sorted(report["basis"].items()) for item in basis if item["kind"] == "drawing_measurement" and "offset" not in item],
		"",
		"## General illumination",
		"",
		"The holes are certain; only the string of a socket can be open. A string is settled where two separate readings agree on the feed, or on a jumper to such a socket, and a machine "
		"with its factory wiring shows every step. What each photograph shows is in the excerpt `general-illumination-wires.md`.",
		"",
		"| Socket | Position | String |",
		"| --- | --- | --- |",
		*[
			f"| `{name}` | {GEOMETRY.points[name][0]:.3f}, {GEOMETRY.points[name][1]:.3f} | {'settled' if item['settled'] else 'open, wires seen on one re-used harness' if item['wire'] else 'open'} |"
			for name, item in report["general_illumination"].items()
		],
		"",
		"Retired numbers, never to be used again: " + ", ".join(f"`{name}`" for name in report["retired_placements"]) + ". They stood at lights of the table.",
		"",
		"## Projections",
		"",
		*[f"- `{item['placement']}`: {item['reason']}" for item in report["projections"]],
		"",
	]
	return "\n".join(lines)


def _centres(item: dict[str, Any]) -> list[tuple[float, float]]:
	centres = [(item[key]["x"], item[key]["y"]) for key in ("center", "position") if isinstance(item.get(key), dict) and "x" in item[key]]
	points = item.get("drag_points")
	if points:
		centres.append((sum(point["x"] for point in points) / len(points), sum(point["y"] for point in points) / len(points)))
	return centres


def verify_positions(source_root: Path, seed: dict[str, Any] | None = None) -> int:
	"""Compare every table position and control of the seeds with the object it names in the retained extraction."""
	folder = source_root / EXTRACTION_RELATIVE_PATH / "gameitems"

	def centres(name: str) -> list[tuple[float, float]]:
		return _centres(next(value for value in load_json(folder / f"{name}.json").values() if isinstance(value, dict)))

	checked = 0
	for entry in list((seed or GEOMETRY.seed)["placements"].values()) + GEOMETRY.fits["controls"]:
		if "raw" not in entry:
			continue
		if not any(abs(x - entry["raw"][0]) < 0.001 and abs(y - entry["raw"][1]) < 0.001 for x, y in centres(entry["object"])):
			raise RuntimeError(f"Junk Yard position differs from its table object: {entry['object']}")
		checked += 1
	picture = GEOMETRY.register["pages"]["board-picture"]["image"]
	if _file_sha256(source_root / EXTRACTION_RELATIVE_PATH / "images" / picture["file"]) != picture["sha256"]:
		raise RuntimeError("Junk Yard board picture differs from the retained extraction")
	for page in GEOMETRY.callouts["pages"].values():
		for control in page["controls"]:
			if not any(abs(x / TABLE_WIDTH - control["xy"][0]) < 0.000001 and abs(y / TABLE_HEIGHT - control["xy"][1]) < 0.000001 for x, y in centres(control["object"])):
				raise RuntimeError(f"Junk Yard drawing control differs from its table object: {control['object']}")
			checked += 1
	return checked


def verify_reads(review_artifacts: Path, callouts: dict[str, Any] | None = None, fits: dict[str, Any] | None = None) -> int:
	"""Compare every callout and photograph read with the retained lists of the readers who made them."""
	callouts, fits = callouts or GEOMETRY.callouts, fits or GEOMETRY.fits
	folder = review_artifacts / "junkyard-1996"
	drawing_callouts.verify_retained(callouts, ROOT, None, review_artifacts)
	for name, digest in EVIDENCE_FOLDERS.items():
		if _file_sha256(folder / name / "manifest.json") != digest:
			raise RuntimeError(f"Junk Yard evidence manifest changed: {name}")
		for item in load_json(folder / name / "manifest.json")["files"]:
			if _file_sha256(folder / name / item["path"]) != item["sha256"]:
				raise RuntimeError(f"Junk Yard evidence file changed: {name}/{item['path']}")
	photographs = {item["file"]: item for item in load_json(folder / "photos" / "sources.json")}
	source = photographs[fits["photograph"]["file"]]
	if (source["page"], source["sha256"], source["acquired_at"]) != tuple(fits["photograph"][key] for key in ("page", "sha256", "acquired_at")):
		raise RuntimeError("Junk Yard underside photograph differs from its retained record")
	for page in GEOMETRY.register["pages"].values():
		if page.get("frame") != "table" and _file_sha256(folder / ("photos" if page["image"]["file"].startswith("3651580") else "strings-and-holes") / page["image"]["file"]) != page["image"]["sha256"]:
			raise RuntimeError(f"Junk Yard bare-board photograph changed: {page['image']['file']}")
	boards = GEOMETRY.register["lamp_board_sockets"]
	listed_sockets = load_json(folder / "underside-check" / boards["list"])["board_sockets"]
	for identifier, item in boards["reads"].items():
		if listed_sockets[item["index"]]["pixel"] != item["pixel"]:
			raise RuntimeError(f"Junk Yard lamp-board socket differs from its retained entry: {identifier}")
	crops = load_json(folder / "strings-and-holes" / "crop-key.json")
	second = {}
	for number in (1, 2, 3):
		second.update(load_json(folder / "strings-and-holes" / f"second-reading-{number}.json"))
	sure = {
		(item["placement"], crop): second[crop][letter]["sure"]
		for crop, picture in crops.items() for letter, item in picture["sockets"].items() if item["placement"] in GEOMETRY.wires
	}
	cited = {
		(name, crop): value
		for name, socket in GEOMETRY.strings["sockets"].items() for reading in socket["readings"]
		for crop, value in zip(reading["crops"], reading["second_reading"], strict=True)
	}
	if cited != sure:
		raise RuntimeError(f"Junk Yard wire readings differ from the crops of their sockets: {sorted(set(cited.items()) ^ set(sure.items()))}")
	for identifier, item in callouts["measurements"].items():
		if item["page"] != ("2-35" if identifier.startswith("switch.") else "2-39"):
			raise RuntimeError(f"Junk Yard drawing measurement is on another page: {identifier}")
	checked = 0
	first = {page: load_json(folder / "callout-check" / f"reads-{page}.json") for page in callouts["pages"]}
	second = load_json(folder / "callout-check" / "reads-close.json")
	lamps = first["2-37"]
	for name, page in callouts["pages"].items():
		listed = {(item["label"], tuple(item["pixel"]), item["confidence"], "first") for item in first[name]["reads"]}
		listed |= {(item["label"], tuple(item["pixel"]), item["confidence"], "second") for item in second if item["page"] == name}
		listed |= {(item["feature"], tuple(item["pixel"]), "high", "first") for item in first[name]["controls"]}
		for read in page["reads"]:
			if (read["label"], tuple(read["pixel"]), read["confidence"], read["source"]) not in listed:
				raise RuntimeError(f"Junk Yard callout read differs from its retained entry: {name} {read['label']}")
			checked += 1
		shift = None
		if "carry_over" in page:
			features = page["carry_over"]["features"]
			for item in features:
				if {"feature": item["feature"], "pixel": item["pixel"]} not in first[name]["controls"] or {"feature": item["feature"], "pixel": item["pixel_2_37"]} not in lamps["controls"]:
					raise RuntimeError(f"Junk Yard carried feature differs from its retained entry: {name} {item['feature']}")
			shift = drawing_callouts.fit([(tuple(item["pixel_2_37"]), tuple(item["pixel"])) for item in features])
		for control in page["controls"]:
			number = control["object"].removeprefix("Light.Lamp")
			pixel = control["pixel_2_37"] if shift else control["pixel"]
			if not any(item["label"].startswith(number) and item["pixel"] == pixel for item in lamps["reads"]):
				raise RuntimeError(f"Junk Yard drawing control differs from its retained entry: {name} {control['object']}")
			if shift and drawing_callouts.distance(drawing_callouts.apply(shift, pixel), control["pixel"]) > 0.1:
				raise RuntimeError(f"Junk Yard drawing control was not carried over by the shared features: {name} {control['object']}")
			checked += 1
		for identifier, item in callouts["measurements"].items():
			if item["page"] != name:
				continue
			number = MEASURED_NUMBERS.get(identifier) or identifier.removeprefix("switch.matrix-").removesuffix(".sensor")
			if item["label"] != number or not any((label, pixel) == (number, tuple(item["pixel"])) for label, pixel, _, _ in listed):
				raise RuntimeError(f"Junk Yard drawing measurement differs from its retained entry: {identifier}")
			checked += 1
	lists = load_json(folder / "underside-check" / "reads-3651580-02.json")
	taken: dict[tuple[str, int], str] = {}
	for label, item in [*fits["reads"].items(), *((control["object"], control) for control in fits["controls"])]:
		key = (item["read"]["list"], item["read"]["index"])
		found = lists[key[0]][key[1]]
		if item["read"]["file"] != "reads-3651580-02.json" or found.get("foot", found.get("pixel")) != item["pixel"]:
			raise RuntimeError(f"Junk Yard photograph read differs from its retained entry: {label}")
		if "marks" in item and item["marks"] != {field: found[field] for field in ("kind", "target", "shape", "note") if found.get(field)}:
			raise RuntimeError(f"Junk Yard photograph read belongs to a part with other marks: {label}")
		if key in taken:
			raise RuntimeError(f"Junk Yard photograph reads share a retained entry: {label} {taken[key]}")
		taken[key] = label
		checked += 1
	return checked


def generate(root: Path = ROOT) -> Path:
	definition = build()
	write_json(root / DEFINITION_PATH.relative_to(ROOT), definition)
	write_json(root / SEED_PATH.relative_to(ROOT), definition)
	report = build_spatial_report(definition)
	write_json(root / SPATIAL_REPORT_PATH.relative_to(ROOT), report)
	write_text(root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT), render_spatial_report(report))
	stale_author_ready = root / AUTHOR_READY_PATH.relative_to(ROOT)
	if stale_author_ready.exists():
		stale_author_ready.unlink()
	return root / DEFINITION_PATH.relative_to(ROOT)


def check(root: Path = ROOT) -> None:
	definition_path = root / DEFINITION_PATH.relative_to(ROOT)
	seed_path = root / SEED_PATH.relative_to(ROOT)
	stale_author_ready_path = root / AUTHOR_READY_PATH.relative_to(ROOT)
	if stale_author_ready_path.exists():
		raise RuntimeError(f"Stale Junk Yard author-ready definition is still present: {stale_author_ready_path}")
	if not definition_path.is_file():
		raise RuntimeError(f"Junk Yard definition is missing: {definition_path}")
	if not seed_path.is_file():
		raise RuntimeError(f"Junk Yard seed is missing: {seed_path}")
	definition = build()
	expected = canonical_bytes(definition)
	if definition_path.read_bytes() != expected:
		raise RuntimeError(f"Junk Yard definition drifted from its deterministic curator: {definition_path}")
	if seed_path.read_bytes() != expected:
		raise RuntimeError(f"Junk Yard seed is not byte-identical to the promoted definition: {seed_path}")
	report = build_spatial_report(definition)
	report_path = root / SPATIAL_REPORT_PATH.relative_to(ROOT)
	markdown_path = root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT)
	if not report_path.is_file() or report_path.read_bytes() != canonical_bytes(report):
		raise RuntimeError(f"Junk Yard spatial audit drifted from its deterministic curator: {report_path}")
	if not markdown_path.is_file() or markdown_path.read_text(encoding="utf-8") != render_spatial_report(report):
		raise RuntimeError(f"Junk Yard spatial review drifted from its deterministic curator: {markdown_path}")
	print("Junk Yard definition, seed, and spatial audit match the deterministic curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator, the canonical definition, and the pinned seed")
	mode.add_argument("--regenerate", action="store_true", help="Write the canonical definition and pinned seed")
	mode.add_argument("--write-extraction-manifest", action="store_true", help="Write the retained full-file VPX extraction manifest")
	mode.add_argument("--verify-extraction", action="store_true", help="Verify the retained extraction against its pinned manifest identity")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		print(f"Junk Yard extraction manifest written: {write_extraction_manifest(source_root)}")
	elif args.verify_extraction:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		verify_extraction_manifest(source_root)
		artifacts = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not artifacts:
			raise RuntimeError("PINMAME_REVIEW_ARTIFACTS_ROOT is required to verify the Junk Yard drawing and photograph reads")
		print(f"{verify_positions(source_root)} table positions match their objects.")
		print(f"{verify_reads(Path(artifacts))} drawing and photograph reads match the retained reads.")
		print("Junk Yard retained extraction matches its pinned manifest identity.")
	elif args.check:
		check(ROOT)
	elif args.regenerate:
		print(f"Wrote {generate(ROOT)}")
	else:
		raise RuntimeError("No curator mode was selected")


if __name__ == "__main__":
	main()
