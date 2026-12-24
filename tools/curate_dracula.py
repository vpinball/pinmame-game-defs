"""Curate the physical Williams Bram Stoker's Dracula (1993) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring
detail, and normalized coordinate as a literal, so regeneration reproduces the canonical
artifact byte-for-byte without reading the external evidence roots. ``--check`` refuses
drift, and ``--regenerate`` is the only path that writes the canonical definition and its
pinned seed.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import os
import re
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text

import drawing_callouts
import photo_fit


ROOT = Path(__file__).resolve().parents[1]
PARTIAL_PATH = ROOT / "machines/partial/williams/bram-stoker-s-dracula-1993.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/williams/bram-stoker-s-dracula-1993.json"
DEFINITION_PATH = AUTHOR_READY_PATH
STALE_PATH = PARTIAL_PATH
SEED_PATH = ROOT / "tools/seeds/williams/bram-stoker-s-dracula-1993.json"
CALLOUT_SEED_RELATIVE = "tools/seeds/williams/bram-stoker-s-dracula-1993-callouts.json"
CALLOUT_SEED_PATH = ROOT / CALLOUT_SEED_RELATIVE
CALLOUT_SOURCE = "drawing-callouts.dracula.2026-10-23"
PHYSICAL_SOURCE = "human-review.dracula-physical-corroboration-2026-10-23"
PHYSICAL_EVIDENCE_DIRECTORY = "dracula/physical-photos"
PHYSICAL_EVIDENCE_MANIFEST_SHA256 = "7a262bfa8950e235574621c58d2cd725ee52a608644a31c5cd533aab60e6ed7a"
PLAYFIELD_SOURCE = "human-review.dracula-production-playfields-2026-12-24"
PLAYFIELD_EVIDENCE_DIRECTORY = "dracula/production-playfields-2026-12-24"
PLAYFIELD_EVIDENCE_MANIFEST_SHA256 = "15a5fec16cfb9c289918b5b4071eadad0c1dcad306022ce6a7c607adac026111"
HOLES_SOURCE = "human-review.dracula-playfield-scan-holes-2026-12-24"
HOLES_SEED_RELATIVE = "tools/seeds/williams/bram-stoker-s-dracula-1993-playfield-holes.json"
HOLES_SEED_PATH = ROOT / HOLES_SEED_RELATIVE
TRACES_SOURCE = "human-review.dracula-gi-wiring-traces-2026-12-24"
TRACES_SEED_RELATIVE = "tools/seeds/williams/bram-stoker-s-dracula-1993-gi-traces.json"
TRACES_SEED_PATH = ROOT / TRACES_SEED_RELATIVE
RUNTIME_GI_SOURCE = "runtime.dracula.drac-l1.gi-test"
RUNTIME_GI_PATH = "evidence/runtime/wpc-fliptronic/dracula-drac_l1-gi-test.json"
RUNTIME_GI_REVISION = "97aa922bf8e4b6970126192ec1ac1fb0305a4f62"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/williams/bram-stoker-s-dracula-1993.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/williams/bram-stoker-s-dracula-1993.md"

EXCERPT_BASE = "evidence/excerpts/williams.bram-stoker-s-dracula.1993"
# Committed crops are binary, so unlike the transcriptions they are hashed from
# the file on disk rather than from a literal in this curator.
EXCERPT_IMAGE_HASHES = {
	path.name: hashlib.sha256(path.read_bytes()).hexdigest()
	for path in sorted((ROOT / EXCERPT_BASE).glob("*.webp"))
}
# The crops added on 2026-10-23 reproduce only on this renderer (PyMuPDF versions differ in output).
RENDERER = "rendered with tools/render_excerpt_image.py on PyMuPDF 1.26.3 and Pillow 12.3.0 (Python 3.12.9)"

PINMAME_REVISION = "4ec52ff0ac133ac251681518aed2249e19fe26eb"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-wpc-fliptronic"
MANUAL_SOURCE = "manual.williams.bram-stoker-s-dracula.1993"
MANUAL_SUPPORT_SOURCE = "manual-support.williams.bram-stoker-s-dracula.1993"
VPX_TABLE_SOURCE = "vpx-table.drac-vpw-1-0"
VPX_SCRIPT_SOURCE = "vpx-script.drac-vpw-1-0"
VPX_EXTRACTION_SOURCE = "vpx-extraction.drac-vpw-1-0"
IPDB_SOURCE = "ipdb.williams.bram-stoker-s-dracula.1993"
FLIPTRONIC_CIRCUITS_SOURCE = "human-review.fliptronic-ii-upper-circuits"

TABLE_SHA256 = "e291eb0ab61eb8940aba6f54d16efd512d4565cbb6af29fcae5530035de7575e"
SCRIPT_SHA256 = "32f4f0ed85702cc015563eb262ea6c5b7cb7c90f6d30fa6b73c36f3c37c42c5f"
MANUAL_SHA256 = "de6840bb83a98333ef96a2781e3170103e5856380e9c46aad237974fc028498a"
MANUAL_TRANSCRIPTION_SHA256 = "46fae8a9e5b625634576dd280d0cf8ce78106ecd71aafdee0f921784f5105548"

EXTRACTION_RELATIVE_PATH = Path("williams/bram-stokers-dracula-1993/extracted-vpxtool")
EXTRACTION_MANIFEST_RELATIVE_PATH = Path("williams/bram-stokers-dracula-1993/extracted-vpxtool.manifest.json")
EXTRACTION_MANIFEST_SHA256 = "ea69203a05b34f6eeb7572e17d1185e2d42be87b8ebd5593bf9efe44baa28da0"
EXTRACTION_FILE_COUNT = 2484
EXTRACTION_TOTAL_BYTES = 597253321

TABLE_BOUNDS = "left=0 top=0 right=952.941 bottom=2117.647"

DRIVER_IDS = ("drac_l1", "drac_d1", "drac_l2c", "drac_p11", "drac_p12")
DRIVER_COMPATIBILITY = {
	"drac_l1": (
		"identical",
		"Williams production L-1 game ROM shipped with the physical machine; the retained known-working "
		'VPW script binds this driver directly (Const cGameName = "drac_l1").',
	),
	"drac_d1": (
		"identical",
		"Williams D-1 LED Ghost Fix revision; a later firmware revision of the same physical machine with "
		"no controller-address or playfield change.",
	),
	"drac_l2c": (
		"identical",
		"L-2C Competition MOD, a 2016 community ruleset revision that runs on the identical physical "
		"hardware and addresses as the production L-1 ROM.",
	),
	"drac_p11": (
		"identical",
		"P-11 prototype game ROM for the same physical machine; PinMAME clones it directly from drac_l1 "
		"with no separate core_tGameData.",
	),
	"drac_p12": (
		"identical",
		"P-12 LED Ghost Fix prototype revision; a further prototype firmware revision of the same physical "
		"machine.",
	),
}

# --- Printed switch matrix (manual page 116, printed 3-4). Opto label taken verbatim from
# the printed cell text (this manual writes "Opto ___" directly rather than shading).
SWITCH_LABELS = {
	13: "Start Button", 14: "Plumb Bob Tilt", 15: "L. Drop Target", 16: "L. Drop Score",
	17: "Shooter Lane",
	21: "Slam Tilt", 22: "Coin Door Closed", 24: "Always Closed",
	25: "Top 3-lane Left", 26: "Top 3-Lane Middle", 27: "Top 3-lane Right", 28: "R. Ramp Score",
	31: "Under Shooter Ramp", 34: "Launch Ball", 35: "Left Drain", 36: "Left Return",
	37: "Right Return", 38: "Right Drain",
	41: "Trough 1 Ball", 42: "Trough 2 Balls", 43: "Trough 3 Balls", 44: "Trough 4 Balls",
	48: "Outhole",
	51: "T.R. Lane", 52: "Magnet Left Pocket", 53: "Castle Lock 1", 54: "Castle Lock 2",
	55: "Wire Ramp Popper", 56: "Crypt Popper", 57: "Castle Lock 3", 58: "Mystery Hole",
	61: "Left Jet Bumper", 62: "Right Jet Bumper", 63: "Bottom Jet Bumper",
	64: "Left Slingshot", 65: "Right Slingshot",
	66: "Left 3-bank Top", 67: "Left 3-bank Middle", 68: "Left 3-Bank Bottom",
	71: "Castle Popper", 72: "Coffin Popper", 73: "Left Ramp Entry", 77: "Right Ramp Up",
	81: "Magnet Left", 82: "Ball On Magnet", 83: "Magnet Right",
	84: "Left Ramp Made", 85: "Left Ramp Diverted",
	86: "Middle 3-bank Left", 87: "Middle 3-bank Middle", 88: "Middle 3-bank Right",
}
# Printed "Not Used" on the switch matrix, plus 23 ("Ticket Opto." on the matrix page but a
# blank Switch No. -- physical-fitment ground truth -- on the Switch Locations parts list).
UNUSED_MATRIX_ADDRESSES = {11, 12, 18, 23, 32, 33, 45, 46, 47, 74, 75, 76, 78}
# Switches labelled "Opto ___" on the printed matrix (columns 5 and 7 rows 1-3) plus switch 82,
# which the Switch Locations parts list alone proves is the only genuine opto in column 8
# (A-14315/A-14316); 81 and 83 use the plain leaf part 5647-12693-14.
OPTO_SWITCHES = {51, 52, 53, 54, 55, 56, 57, 71, 72, 73, 82}
PULSED_SWITCHES = {31}

SWITCH_TYPES = {
	13: "button", 14: "tilt", 15: "microswitch", 16: "microswitch", 17: "microswitch",
	21: "leaf", 22: "microswitch", 24: "other",
	25: "microswitch", 26: "microswitch", 27: "microswitch", 28: "microswitch",
	31: "microswitch", 34: "button", 35: "microswitch", 36: "microswitch",
	37: "microswitch", 38: "microswitch",
	41: "microswitch", 42: "microswitch", 43: "microswitch", 44: "microswitch", 48: "microswitch",
	51: "opto", 52: "opto", 53: "opto", 54: "opto", 55: "opto", 56: "opto", 57: "opto",
	58: "microswitch",
	61: "leaf", 62: "leaf", 63: "leaf", 64: "leaf", 65: "leaf",
	66: "microswitch", 67: "microswitch", 68: "microswitch",
	71: "opto", 72: "opto", 73: "opto", 77: "microswitch",
	81: "microswitch", 82: "opto", 83: "microswitch",
	84: "microswitch", 85: "microswitch",
	86: "microswitch", 87: "microswitch", 88: "microswitch",
}

# address -> (assembly_part_number, part_number), transcribed verbatim from the Switch
# Locations page (109, printed 2-46).
SWITCH_PARTS = {
	13: (None, "20-9663-1"), 14: (None, "A-6502-A"),
	15: (None, "5647-12693-31"), 16: (None, "5647-12693-19"), 17: (None, "5647-12693-04"),
	21: (None, "SW-1A-117"), 22: (None, "5643-09288-00"), 24: (None, "5643-09288-00"),
	25: (None, "5647-12693-19"), 26: (None, "5647-12693-19"), 27: (None, "5647-12693-19"),
	28: (None, "5647-12693-21"), 31: (None, "5647-12693-19"), 34: (None, "A-15896-1"),
	35: (None, "5647-12693-19"), 36: (None, "5647-12693-19"), 37: (None, "5647-12693-19"),
	38: (None, "5647-12693-19"),
	41: (None, "5647-12693-08"), 42: (None, "5647-09957-00"), 43: (None, "5647-09957-00"),
	44: (None, "5647-09957-00"), 48: (None, "5647-12133-12"),
	51: ("A-14315 (LED) with A-14316 (Trans)", None),
	52: ("A-14315 (LED) with A-14316 (Trans)", None),
	53: ("A-14315 (LED) with A-14316 (Trans)", None),
	54: ("A-14315 (LED) with A-14316 (Trans)", None),
	55: ("A-14315 (LED) with A-14316 (Trans)", None),
	56: ("A-14315 (LED) with A-14316 (Trans)", None),
	57: ("A-14315 (LED) with A-14316 (Trans)", None),
	58: (None, "5647-12693-13"),
	61: (None, "SW-11A-37"), 62: (None, "SW-11A-37"), 63: (None, "SW-11A-37"),
	64: ("SW-1A-114 (Kick) with SW-1A-120 (Score)", None),
	65: ("SW-1A-114 (Kick) with SW-1A-120 (Score)", None),
	66: (None, "A-14691-2"), 67: (None, "A-14691-4"), 68: (None, "A-14691-2"),
	71: ("A-14315 (LED) with A-14316 (Trans)", None),
	72: ("A-14315 (LED) with A-14316 (Trans)", None),
	73: ("A-14315 (LED) with A-14316 (Trans)", None),
	77: (None, "5647-12693-36"),
	81: (None, "5647-12693-14"),
	82: ("A-14315 (LED) with A-14316 (Trans)", None),
	83: (None, "5647-12693-14"),
	84: (None, "5647-12693-21"), 85: (None, "5647-12693-21"),
	86: (None, "A-14691-2"), 87: (None, "A-14691-4"), 88: (None, "A-14691-2"),
}

SWITCH_COLUMN_WIRING = {
	1: ("Green-Brown", "J207-1", "U20-18"), 2: ("Green-Red", "J207-2", "U20-17"),
	3: ("Green-Orange", "J207-3", "U20-16"), 4: ("Green-Yellow", "J207-4", "U20-15"),
	5: ("Green-Black", "J207-5", "U20-14"), 6: ("Green-Blue", "J207-6", "U20-13"),
	7: ("Green-Violet", "J207-7", "U20-12"), 8: ("Green-Gray", "J207-9", "U20-11"),
}
SWITCH_ROW_WIRING = {
	1: ("White-Brown", "J209-1", "U18-11"), 2: ("White-Red", "J209-2", "U18-9"),
	3: ("White-Orange", "J209-3", "U18-5"), 4: ("White-Yellow", "J209-4", "U18-7"),
	5: ("White-Green", "J209-5", "U19-11"), 6: ("White-Blue", "J209-7", "U19-9"),
	7: ("White-Violet", "J209-8", "U19-5"), 8: ("White-Gray", "J209-9", "U19-7"),
}
DEDICATED_SWITCH_WIRING = {
	1: ("Orange-Brown", "J205-1"), 2: ("Orange-Red", "J205-2"),
	3: ("Orange-Black", "J205-3"), 4: ("Orange-Yellow", "J205-4"),
	5: ("Orange-Green", "J205-6"), 6: ("Orange-Blue", "J205-7"),
	7: ("Orange-Violet", "J205-8"), 8: ("Orange-Gray", "J205-9"),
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
# Fliptronic II F1-F8 wiring, printed on the Switch Matrix page (116). F1-F4 are populated
# per the Switch Locations parts list; F5-F8 print this same generic board wiring but have no
# printed part number anywhere and no upper-flipper coil row on the Solenoid/Flasher Table.
FLIPPER_SWITCH_WIRING = {
	111: ("Black-Green", "J906-1"), 112: ("Blue-Violet", "J905-1"),
	113: ("Black-Blue", "J906-3"), 114: ("Blue-Gray", "J905-2"),
	115: ("Black-Violet", "J906-4"), 116: ("Black-Yellow", "J905-3"),
	117: ("Black-Gray", "J906-5"), 118: ("Black-Blue", "J905-5"),
}

# --- Printed solenoid/flasher table (manual page 120, printed 3-8).
SOLENOID_LABELS = {
	1: "Shooter", 2: "Coffin Popper", 3: "Castle Popper", 4: "Right Ramp Down",
	5: "Crypt Popper", 6: "Wire Ramp Ball Popper", 7: "Knocker", 8: "Shooter Ramp Entry",
	9: "Left Sling", 10: "Right Sling", 11: "Left Jet", 12: "Right Jet", 13: "Bottom Jet",
	14: "Right Ramp Up", 15: "Outhole", 16: "Trough",
	17: "T.R. Corner / Dracula Flasher", 18: "Jackpot / Stoker Flasher",
	19: "3-bank / House Flasher", 20: "T.L. Corner / Mina Flasher",
	21: "Castle / Helsing Flasher", 22: "L. Ramp / L. Logo Flasher",
	23: "R. Ramp / R. Logo Flasher", 24: "Asylum / Renfield Flasher",
	25: "L. Drop Target Reset", 26: "Speaker Panel Flasher",
	27: "Magnet", 28: "Magnet's Motor",
	33: "Up/Down Post Diverter", 34: "Right Gate",
	35: "Castle Release Post", 36: "Left Gate Actuator",
	45: "Lower Right Flipper Power", 46: "Lower Right Flipper Hold",
	47: "Lower Left Flipper Power", 48: "Lower Left Flipper Hold",
}
VIRTUAL_SOLENOID_LABELS = {
	29: "WPC J111 General-Purpose State Bit A",
	30: "WPC J111 General-Purpose State Bit B",
	31: "PinMAME Fast-Flip Game-On State",
	32: "Unused WPC State Channel 32",
	37: "Unused WPC-Fliptronic Output 37", 38: "Unused WPC-Fliptronic Output 38",
	39: "Unused WPC-Fliptronic Output 39", 40: "Unused WPC-Fliptronic Output 40",
	41: "Unused WPC-Fliptronic Output 41", 42: "Unused WPC-Fliptronic Output 42",
	43: "Unused WPC-Fliptronic Output 43", 44: "Unused WPC-Fliptronic Output 44",
	49: "PinMAME Simulator Ball-Shooter Channel",
	50: "Reserved WPC Output 50",
}

# address -> {control_connection, control_wire, driver_transistor, power_connection, part_number, printed_type}
# control_connection/control_wire are the printed Drive Connection and Drive Wire Color columns,
# power_connection the Voltage Connection column. 33-36 and 45-48 are Fliptronic II board circuits.
SOLENOID_WIRING = {
	1: dict(control_connection="J130-1", control_wire="Vio-Brn", driver_transistor="Q82", power_connection="J107-3", part_number="AE-23-800", printed_type="High Power"),
	2: dict(control_connection="J130-2", control_wire="Vio-Red", driver_transistor="Q80", power_connection="J107-3", part_number="AE-24-900", printed_type="High Power"),
	3: dict(control_connection="J130-4", control_wire="Vio-Org", driver_transistor="Q78", power_connection="J107-3", part_number="AE-26-1500", printed_type="High Power"),
	4: dict(control_connection="J130-5", control_wire="Vio-Yel", driver_transistor="Q76", power_connection="J107-3", part_number="AE-26-1200", printed_type="High Power"),
	5: dict(control_connection="J130-6", control_wire="Vio-Grn", driver_transistor="Q64", power_connection="J107-3", part_number="AE-26-1500", printed_type="High Power"),
	6: dict(control_connection="J130-7", control_wire="Vio-Blu", driver_transistor="Q66", power_connection="J107-3", part_number="AE-23-800", printed_type="High Power"),
	7: dict(control_connection="J130-8", control_wire="Vio-Blk", driver_transistor="Q68", power_connection="J107-3", part_number="AE-23-800", printed_type="High Power"),
	8: dict(control_connection="J130-9", control_wire="Vio-Gry", driver_transistor="Q70", power_connection="J107-3", part_number="AE-26-1500", printed_type="High Power"),
	9: dict(control_connection="J127-1", control_wire="Brn-Blk", driver_transistor="Q58", power_connection="J107-2", part_number="AE-26-1200", printed_type="Low Power"),
	10: dict(control_connection="J127-3", control_wire="Brn-Red", driver_transistor="Q56", power_connection="J107-2", part_number="AE-26-1200", printed_type="Low Power"),
	11: dict(control_connection="J127-4", control_wire="Brn-Org", driver_transistor="Q54", power_connection="J107-2", part_number="AE-26-1200", printed_type="Low Power"),
	12: dict(control_connection="J127-5", control_wire="Brn-Yel", driver_transistor="Q52", power_connection="J107-2", part_number="AE-26-1200", printed_type="Low Power"),
	13: dict(control_connection="J127-6", control_wire="Brn-Grn", driver_transistor="Q50", power_connection="J107-2", part_number="AE-26-1200", printed_type="Low Power"),
	14: dict(control_connection="J127-7", control_wire="Brn-Blu", driver_transistor="Q48", power_connection="J107-2", part_number="SM1-28-900", printed_type="Low Power"),
	15: dict(control_connection="J127-8", control_wire="Brn-Vio", driver_transistor="Q46", power_connection="J107-2", part_number="AE-27-1200", printed_type="Low Power"),
	16: dict(control_connection="J127-9", control_wire="Brn-Gry", driver_transistor="Q44", power_connection="J107-2", part_number="AE-26-1200", printed_type="Low Power"),
	17: dict(control_connection="J126-1 (pf), J125-1 (bb)", control_wire="Blk-Brn", driver_transistor="Q42", power_connection="J107-6 (pf), J106-5 (bb)", printed_type="Flasher"),
	18: dict(control_connection="J126-2 (pf), J125-2 (bb)", control_wire="Blk-Red", driver_transistor="Q40", power_connection="J107-6 (pf), J106-5 (bb)", printed_type="Flasher"),
	19: dict(control_connection="J126-3 (pf), J125-3 (bb)", control_wire="Blk-Org", driver_transistor="Q38", power_connection="J107-6 (pf), J106-5 (bb)", printed_type="Flasher"),
	20: dict(control_connection="J126-4 (pf), J125-5 (bb)", control_wire="Blk-Yel", driver_transistor="Q36", power_connection="J107-6 (pf), J106-5 (bb)", printed_type="Flasher"),
	21: dict(control_connection="J126-5 (pf), J125-6 (bb)", control_wire="Blu-Grn", driver_transistor="Q28", power_connection="J107-6 (pf), J106-5 (bb)", printed_type="Flasher"),
	22: dict(control_connection="J126-6 (pf), J125-7 (bb)", control_wire="Blu-Blk", driver_transistor="Q30", power_connection="J107-6 (pf), J106-5 (bb)", printed_type="Flasher"),
	23: dict(control_connection="J126-7 (pf), J125-8 (bb)", control_wire="Blu-Vio", driver_transistor="Q34", power_connection="J107-6 (pf), J106-5 (bb)", printed_type="Flasher"),
	24: dict(control_connection="J126-8 (pf), J125-9 (bb)", control_wire="Blu-Gry", driver_transistor="Q32", power_connection="J107-6 (pf), J106-5 (bb)", printed_type="Flasher"),
	25: dict(control_connection="*J122-1", control_wire="Blu-Brn", driver_transistor="Q26", power_connection="J107-1", part_number="AE-26-1200", printed_type="Low Power"),
	26: dict(control_connection="J128-2 (bb)", control_wire="Blu-Red", driver_transistor="Q24", power_connection="J106-5 (bb)", printed_type="Flasher (Low Power)"),
	27: dict(control_connection="*J122-3", control_wire="Blu-Org", driver_transistor="Q22", power_connection="J107-1", part_number="20-9831", printed_type="Low Power"),
	28: dict(control_connection="J122-4", control_wire="Blu-Yel", driver_transistor="Q20", power_connection="J107-6", part_number="14-7981", printed_type="Low Power"),
	# 33-36 follow the Fliptronic II board's own circuit for each public address (UPPER_FLIPPER_CIRCUITS),
	# taking this machine's connector, wire and transistor for that circuit from its printed 3-8 row and
	# the 3-18 flipper-circuit page. The printed 3-8 table pairs each of these four addresses with the
	# other side's circuit (PRINTED_UPPER_FLIPPER_ROWS); see conflict.upper-flipper-circuit-side-naming.
	33: dict(control_connection="J902-6", control_wire="Blk-Yel", driver_transistor="Q2", power_connection="J907-5", part_number="AE-26-1500", printed_type="Up Lt. F. Power"),
	34: dict(control_connection="J902-4", control_wire="Org-Vio", driver_transistor="Q7", power_connection="J907-4", part_number="AE-26-1500", printed_type="Up Lt. F. Hold"),
	35: dict(control_connection="J902-3", control_wire="Blk-Blu", driver_transistor="Q1", power_connection="J907-2", part_number="AE-26-1500", printed_type="Up Rt. F. Power"),
	36: dict(control_connection="J902-1", control_wire="Org-Gry", driver_transistor="Q5", power_connection="J907-1", part_number="A-14406", printed_type="Up Rt. F. Hold"),
	# The 3-8 Flipper Circuits rows print one merged drive cell per flipper (J902-11,13 and J902-7,9)
	# with separate power and hold wire colours; the 3-18 Fliptronic II Flipper Circuits page splits
	# them: J902-13 Blue-Violet and J902-9 Blue-Gray are the power windings, J902-11 Orange-Green and
	# J902-7 Orange-Blue the holding windings.
	45: dict(control_connection="J902-13", control_wire="Blu-Vio", driver_transistor="Q4", power_connection="J907-8,9", part_number="FL-15411", printed_type="Fliptronic power"),
	46: dict(control_connection="J902-11", control_wire="Org-Grn", driver_transistor="Q11", power_connection="J907-8,9", part_number="FL-15411", printed_type="Fliptronic hold"),
	47: dict(control_connection="J902-9", control_wire="Blu-Gry", driver_transistor="Q3", power_connection="J907-6,7", part_number="FL-15411", printed_type="Fliptronic power"),
	48: dict(control_connection="J902-7", control_wire="Org-Blu", driver_transistor="Q9", power_connection="J907-6,7", part_number="FL-15411", printed_type="Fliptronic hold"),
}
FLIPTRONIC_ADDRESSES = {33, 34, 35, 36, 45, 46, 47, 48}
# The Fliptronic II circuit each public address drives: the pinned controller profile and PinMAME's
# core.h names (sURFlipPow/sURFlip 33/34, sULFlipPow/sULFlip 35/36), Twilight Zone's known-working
# script driving its upper-right flipper from 33/34 with that flipper wired on Q2/Q7 (J902-6/J902-4) in
# its own manual, and the twelve other Fliptronic II and WPC-95 solenoid tables in this repository that
# number these rows (on the pins; on the transistors all but The Shadow's main table, which prints Q2/Q7 on 35/36).
UPPER_FLIPPER_CIRCUITS = {33: "upper-right power", 34: "upper-right hold", 35: "upper-left power", 36: "upper-left hold"}
# What this manual's 3-8 table prints on the row of each address, kept verbatim.
PRINTED_UPPER_FLIPPER_ROWS = {
	33: "Up Lt. F. Power, J907-2, Q1, J902-3, Blk-Blu",
	34: "Up Lt. F. Hold, J907-1, Q5, J902-1, Org-Gry",
	35: "Up Rt. F. Power, J907-5, Q2, J902-6, Blk-Yel",
	36: "Up Rt. F. Hold, J907-4, Q7, J902-4, Org-Vio",
}
SOLENOID_ASSEMBLIES = {
	1: "A-14525", 2: "A-16261", 3: "A-16263", 4: "A-16264", 5: "A-16262", 6: "A-16256",
	7: "B-10686-1", 8: "A-16245", 9: "B-9362-L-2", 10: "B-9362-R-3", 11: "A-9415-2",
	12: "A-9415-2", 13: "A-9415-2", 14: "A-16264", 15: "A-8039-3", 16: "B-9362-R-3",
	17: "A-12336-1", 18: "A-12336-1", 19: "A-8798", 20: "A-12336-1, A-8798", 21: "A-8798",
	22: "A-12336-1", 23: "A-12336-1", 24: "A-8798", 25: "A-16267", 27: "A-16266",
	28: "A-16050", 33: "A-16265", 34: "B-13935", 35: "A-16268", 36: "A-16246",
	45: "A-15205-R-4", 46: "A-15205-R-4", 47: "A-15205-L-4", 48: "A-15205-L-4",
}
# Retained VPW script callbacks and driven light objects, per solenoid address.
SOLENOID_CALLBACKS = {
	1: "AutoPlunger (Plunger.Fire)", 2: "CoffinPopper (VUK)", 3: "CastlePopper (VUK)",
	4: "SolRRampDown (RightRamp.Collidable=True, Controller.Switch(77)=False)",
	5: "CryptPopper (VUK)", 6: "WirerampPopper (VUK)", 7: "SolKnocker",
	8: "SolShooterRamp (sramp2.Collidable, FLRamp.rotate)",
	14: "SolRRampUp (RightRamp.Collidable=False, Controller.Switch(77)=True)",
	16: "SolRelease (trough)", 25: "SolDTUp (drop-target reset)",
	27: "SolMistMagnet (MagnetOn flag consumed by MistTimer)",
	28: "MotorTimer_Timer reads Controller.Solenoid(28) directly -- no SolCallback",
	33: "SolTopDiverter (wDivert.isdropped, FDivert.rotate)",
	34: "SolRGate (RGate.open, RGateWall.IsDropped)",
	35: "CastleLockPost (clpost.isdropped)",
	36: "SolLGate (LGate.open, Wall_LO.isdropped)",
	46: "SolRFlipper (core.vbs sLRFlipper)", 48: "SolLFlipper (core.vbs sLLFlipper)",
}
# address -> (bulb quantity, playfield and backbox; bulb note). The 3-8 table prints each flasher's
# playfield and backbox bulbs, and the 3-9 Flashlamp Wiring page names the function each one serves.
FLASHER_OBJECTS = {
	17: (4, "(3) #906 on the playfield and (1) #906 in the backbox; the 3-9 Flashlamp Wiring page names the playfield flashlamps 'T.R. Corner' and the backbox one 'Dracula'. The retained script's Flasher17 sub drives one light object, F17_Dome in the top right corner. The 2-45 solenoid drawing prints three callouts 17 on the playfield: one in the top right corner, at F17_Dome, and two arrows ending on the two sockets on either side of the coffin, which IPDB picture 12459 shows as two blue domes flanking a cross on the coffin's head piece. No table object marks those two, so they are measured on the drawing."),
	18: (2, "(1) #906 on the playfield ('Jackpot' on the 3-9 page) and (1) #906 in the backbox ('Stoker'); the retained script drives one playfield light object (F18), where the 2-45 drawing prints the one callout 18."),
	19: (3, "One #89 at each 3-bank on the playfield ('3-Bank's' on the 3-9 page, apostrophe as printed) and (1) #906 in the backbox ('House'). The 2-45 drawing prints two callouts 19 on the playfield, one beside the middle 3-bank and one at the playfield's left edge behind the left 3-bank, and the retained known-working script drives a playfield light at each (F19a and F19). Photographs of a production machine's playfield swap settle the count: the bare playfield has a flasher-sized opening at each place, both stay empty while only the lamp and general-illumination harness is fitted, on the old playfield the left one carries a flasher socket like the Asylum flasher's with a Blk-Org lead running towards it (the joint itself is behind a clip), and the middle one holds a large replacement LED behind the 3-bank, whose base is hidden. The #89 bulb type is the 3-8 table's. The '(1) #89' of the 3-8 table, which the Williams tech chart repeats, counts one playfield bulb too few."),
	20: (3, "(1) #89 and (1) #906 on the playfield ('T.L. Corner' on the 3-9 page) plus (1) #906 in the backbox ('Mina'); the retained script drives two playfield light objects (F20, F20_Dome), at the two callouts 20 of the 2-45 drawing."),
	21: (3, "(2) #89 on the playfield ('Castle' on the 3-9 page) and (1) #906 in the backbox ('Helsing'); the retained script drives two playfield light objects (F21, F21a) near the castle lock lane, at the two callouts 21 of the 2-45 drawing."),
	22: (2, "(1) #906 on the playfield ('L. Ramp' on the 3-9 page) and (1) #906 in the backbox ('L. Logo'); the retained script drives one playfield light object (F22)."),
	23: (2, "(1) #906 on the playfield ('R. Ramp' on the 3-9 page) and (1) #906 in the backbox ('R. Logo'); the retained script drives one playfield light object (F23)."),
	24: (2, "(1) #89 on the playfield ('Asylum' on the 3-9 page) and (1) #906 in the backbox ('Renfield'); the retained script drives one playfield light object (F24)."),
	26: (3, "(3) #906, all in the backbox ('Speaker Panel' among the 3-9 page's backbox flashlamps); the retained table's F26 light object normalizes to a negative y (outside playfield bounds), independently corroborating the manual's backbox-only wiring."),
}

# --- Printed lamp matrix (manual page 114, printed 3-2; Lamp Locations page 107, printed 2-44).
LAMP_LABELS = {
	16: "R. Ramp Lock", 17: "Dracula Face", 18: "R. Ramp 2 Million",
	21: "Coffin Lock 1", 22: "Coffin Lock 2", 23: "Dracula A",
	24: "R. Ramp 0.5 Million", 25: "R. Ramp 1 Million", 26: "R. Ramp 2.5 Million",
	27: "R. Ramp Double", 28: "R. Ramp 1.5 Million",
	31: "R. Lane Video V", 32: "R. Lane Video I", 33: "R. Lane Video D",
	34: "R. Lane Video E", 35: "R. Lane Video O",
	36: "Dracula R", 37: "Left Drain", 38: "Left Return",
	41: "Right Return", 42: "Right Drain", 43: "Coffin Multiball",
	44: "Playfield 2X", 45: "Castle Multiball", 46: "Playfield 3X",
	47: "Mist Multiball", 48: "Dracula D",
	51: "Coffin Lamp 1", 52: "Coffin Lamp 2", 53: "Magnet",
	54: "Shoot Again", 55: "Love Never Dies", 56: "Coffin Lamp 3", 57: "L. Ramp Lock",
	58: "L. Ramp Diverted",
	61: "L. Skill 100K", 62: "M. Skill 1 Million", 63: "R. Skill 100K",
	64: "T. 3-lane Left", 65: "T. 3-lane Middle", 66: "T. 3-lane Right",
	67: "Dracula U", 68: "Jet Insert",
	71: "Dracula C", 72: "Dracula L", 73: "Left 3-bank Top", 74: "Left 3-bank Middle",
	75: "Left 3-bank Bottom", 76: "Middle 3-bank Left", 77: "Middle 3-bank Middle",
	78: "Middle 3-bank Right",
	81: "Rats Mode", 82: "Dracula A", 83: "T.L. Hole Mystery", 84: "T.L. Hole Carriage",
	85: "T.L. Hole Ex-ball", 86: "T.L. Hole Jackpot", 87: "Launch Ball", 88: "Game Start",
}
LAMP_UNUSED = {11, 12, 13, 14, 15}
LAMP_ASSEMBLIES = {
	16: ("A-11754", "#44"), 17: ("A-11754", "#44"), 18: ("A-16108", "#555"),
	21: ("A-16366-1", "#44"), 22: ("A-16366-1", "#44"), 23: ("A-16110", "#555"),
	24: ("A-16108", "#555"), 25: ("A-16108", "#555"), 26: ("A-16108", "#555"),
	27: ("A-16108", "#555"), 28: ("A-16108", "#555"),
	31: ("A-16109", "#555"), 32: ("A-16109", "#555"), 33: ("A-16109", "#555"),
	34: ("A-16109", "#555"), 35: ("A-16109", "#555"),
	36: ("A-16110", "#555"), 37: ("B-12224", "#555"), 38: ("B-12224", "#555"),
	41: ("B-12224", "#555"), 42: ("B-12224", "#555"), 43: ("A-16111", "#555"),
	44: ("A-16111", "#555"), 45: ("A-16111", "#555"), 46: ("A-16111", "#555"),
	47: ("A-16111", "#555"), 48: ("A-16110", "#555"),
	51: ("A-16523", "#555"), 52: ("A-16523", "#555"), 53: ("A-11905", "#44"),
	54: ("A-11754", "#44"), 55: ("A-11754", "#44"), 56: ("A-16523", "#555"),
	57: ("A-16511", "#555"), 58: ("B-12224", "#555"),
	61: ("A-16337", "#555"), 62: ("A-16337", "#555"), 63: ("A-16337", "#555"),
	64: ("A-16106", "#555"), 65: ("A-16106", "#555"), 66: ("A-16106", "#555"),
	67: ("A-16110", "#555"), 68: ("A-11754", "#44"),
	71: ("A-16110", "#555"), 72: ("A-16110", "#555"), 73: ("A-16511", "#555"),
	74: ("A-16511", "#555"), 75: ("A-16511", "#555"), 76: ("A-16337", "#555"),
	77: ("A-16337", "#555"), 78: ("A-16337", "#555"),
	81: ("A-11754", "#44"), 82: ("A-16110", "#555"), 83: ("A-16107", "#555"),
	84: ("A-16107", "#555"), 85: ("A-16107", "#555"), 86: ("A-16107", "#555"),
	87: ("A-15896-1", None), 88: ("20-9663-1", None),
}
# Lamps on the playfield's upright back panel: the A-16399 Back Panel & Decal Assembly (printed 2-39)
# carries the 3-lamp PCB A-16337-1 (61-63) and the B-12224 single lamp assembly (58), and the lamp
# drawing draws them in an inset box above the playfield. Each takes the retained table's script-bound
# Light on the playfield's rear edge, the panel's plane (address -> light and its normalized centre).
BACK_PANEL_LAMPS = {
	58: ("l58", (0.647155, 0.010767)),
	61: ("L61", (0.46273, 0.010158)),
	62: ("L62", (0.523968, 0.010017)),
	63: ("L63", (0.582613, 0.010599)),
}
# Dracula name-chase inserts (letters D-R-A-C-U-L-A) and the R. Lane VIDEO chase inserts.
LAMP_DRACULA_CHASE = {48: "D", 36: "R", 23: "A", 71: "C", 67: "U", 72: "L", 82: "A"}
LAMP_VIDEO_CHASE = {31: "V", 32: "I", 33: "D", 34: "E", 35: "O"}
LAMP_COLUMN_WIRING = {
	1: ("Yellow-Brown", "J137-1", "Q98"), 2: ("Yellow-Red", "J137-2", "Q97"),
	3: ("Yellow-Orange", "J137-3", "Q96"), 4: ("Yellow-Black", "J137-4", "Q95"),
	5: ("Yellow-Green", "J137-5", "Q94"), 6: ("Yellow-Blue", "J137-6", "Q93"),
	7: ("Yellow-Violet", "J137-7", "Q92"), 8: ("Yellow-Gray", "J137-9", "Q91"),
}
LAMP_ROW_WIRING = {
	1: ("Red-Brown", "J133-1", "Q90"), 2: ("Red-Black", "J133-2", "Q89"),
	3: ("Red-Orange", "J133-4", "Q88"), 4: ("Red-Yellow", "J133-5", "Q87"),
	5: ("Red-Green", "J133-6", "Q86"), 6: ("Red-Blue", "J133-7", "Q85"),
	7: ("Red-Violet", "J133-8", "Q84"), 8: ("Red-Gray", "J133-9", "Q83"),
}

# public address -> (label after the ROM's G.I. test, the manual's printed name, and the 3-8 table's columns as printed:
# playfield and backbox "voltage" pins, triac, playfield and backbox "drive" pins, bulb). The power driver board's
# connector list (3-36) shows the "voltage" pins are the solid-coloured returns the triac switches and the "drive" pins the
# white-striped 6.8 VAC supply, so the structured wiring takes them that way round.
GI_STRINGS = {
	0: ("Playfield A / Insert A", "Lower Playfield / Insert", "J121-1", "J120-1", "Q18", "J121-7", "J120-7", "#555"),
	1: ("Playfield B / Insert B", "Upper Playfield / Insert", "J121-2", "J120-2", "Q10", "J121-8", "J120-8", "#555"),
	2: ("Playfield C / Insert C", "Center Playfield / Insert", "J121-3", "J120-3", "Q14", "J121-9", "J120-9", "#555"),
	3: ("Insert", "Insert", None, "J120-5", "Q16", None, "J120-10", "#555"),
	4: ("Insert", "Insert", None, "J120-6", "Q12", None, "J120-11", "#555"),
}
# public address -> the coin-door branch, printed the same way round: return, 6.8 VAC supply
GI_CABINET_CONNECTIONS = {4: ("J119-3", "J119-1")}

# --- Normalized playfield coordinates derived from the retained VPWmod v1.0 extraction
# (x/952.941, y/2117.647; see review-artifacts/dracula/vpx-geometry.txt).
SWITCH_POSITIONS = {
	15: [(0.279762, 0.040054)], 16: [(0.183657, 0.062736)], 17: [(0.943364, 0.888014)],
	25: [(0.378121, 0.141314)], 26: [(0.473133, 0.141826)], 27: [(0.569755, 0.141183)],
	28: [(0.248180, 0.226698)], 31: [(0.942700, 0.616447)],
	35: [(0.053912, 0.733048)], 36: [(0.129065, 0.735966)], 37: [(0.776394, 0.735917)],
	38: [(0.851310, 0.733792)],
	41: [(0.871152, 0.865797)], 42: [(0.789770, 0.887669)], 43: [(0.703057, 0.910312)],
	44: [(0.609170, 0.934625)], 48: [(0.495477, 0.964765)],
	51: [(0.832097, 0.078876)], 52: [(0.109398, 0.567897)], 53: [(0.850897, 0.549701)],
	54: [(0.812986, 0.535093)], 55: [(0.070880, 0.506130)], 56: [(0.098516, 0.412027)],
	57: [(0.773145, 0.521054)], 58: [(0.269449, 0.148727)],
	61: [(0.419036, 0.232456)], 62: [(0.628895, 0.233128)], 63: [(0.522324, 0.314927)],
	64: [(0.234533, 0.732635)], 65: [(0.681483, 0.725867)],
	66: [(0.147015, 0.454212)], 67: [(0.144622, 0.482631)], 68: [(0.142623, 0.510655)],
	71: [(0.792129, 0.532952)], 72: [(0.678707, 0.166887)], 73: [(0.130348, 0.233751)],
	77: [(0.776315, 0.192236)],
	81: [(0.116482, 0.561548)], 82: [(0.132222, 0.576111)], 83: [(0.891975, 0.408000)],
	84: [(0.895362, 0.117461)], 85: [(0.522557, 0.123063)],
	86: [(0.468406, 0.380144)], 87: [(0.530592, 0.375149)], 88: [(0.590912, 0.370173)],
}
SWITCH_PROJECTIONS = {
	61: "Projected onto the retained Bumper2 object, which the retained script's Bumper2_Hit handler pulses as switch 61 (Left Jet).",
	62: "Projected onto the retained Bumper3 object, which the retained script's Bumper3_Hit handler pulses as switch 62 (Right Jet).",
	63: "Projected onto the retained Bumper1 object, which the retained script's Bumper1_Hit handler pulses as switch 63 (Bottom Jet).",
	64: "Projected onto the retained LeftSlingShot wall, which the retained script's LeftSlingShot_Slingshot handler pulses as switch 64.",
	65: "Projected onto the retained RightSlingShot wall, which the retained script's RightSlingShot_Slingshot handler pulses as switch 65.",
	77: "Projected onto the Right Ramp mechanism (Ramp.RightRamp): the retained script sets public switch 77 directly from the SolRRampUp/SolRRampDown solenoid commands (Controller.Switch(77) = True/False) rather than from a discrete sensor object, even though the Switch Locations parts list prints a real part number (5647-12693-36) for it.",
}
# The Mist Magnet switches have no table object of their own; the retained script computes them from
# the carriage track, so each placement is the point of that track where the switch acts, which the
# 2-46 switch drawing marks at the same end of the mist path.
MAGNET_SWITCH_GEOMETRY = {
	81: "Placed at the left end of the Mist Magnet carriage's travel, raw (111, 1189.16): the retained script's SetMagnetPosition puts the carriage at x = 850 - 739 * MagnetPos / 500 on y = -0.44 x + 1238 and asserts switch 81 for MagnetPos > 490, the last 2 percent of travel towards that end. The 2-46 switch drawing prints balloon 81, tagged (Under Playfield), with no leader at the playfield's left edge beside that end of the path, so it marks the end without marking a part; the placement is the end of travel the leaf switch detects, not a drawn part.",
	82: "Placed at the left end of the ball-on-magnet beam, raw (126, 1220): the retained script's MistTimer_Timer reads switch 82 from a line test along the whole mist path, the line its comment gives as running from (126, 1220) to (870, 885), and the 2-46 switch drawing runs callout 82's leader the length of the path to a dot at its left end, within 0.005 normalized of that point. The opto watches the whole path; the placement is the end the drawing marks.",
	83: "Placed at the right end of the Mist Magnet carriage's travel, raw (850, 864): the retained script asserts switch 83 for MagnetPos < 10, the first 2 percent of travel from that end (see switch 81), and the 2-46 switch drawing ends callout 83's leader in a dot at the right end of the mist path.",
}
# Devices that ride on or drive the Mist Magnet carrier have no fixed position. They are projected onto
# the area centroid of the retained table's Trigger.Magnet zone, raw (464.13, 1035.17): the thin
# four-point band the zone draws along the carriage track (drag points (62.33, 1171.91), (81.31, 1249.90),
# (868.21, 893.44), (873.15, 813.50)). The trigger's stored centre, raw (390.29, 999.72), lies outside
# that band and is not used.
MAGNET_CARRIER_PROJECTION = (0.48705, 0.488832)
# The bulb on the carrier lights the row of thirteen small inserts from below, so it travels under that
# row, beside the coil. The retained table models the row as thirteen fixed lights ml1-ml13, and ml7,
# raw (464.91, 1119.45), is the middle one.
MAGNET_LAMP_PROJECTION = (0.487873, 0.528631)
# A socket no table object marks, measured on a factory drawing: the callout seed's measurements pin the
# drawing pixel, normalized through that page's control fit.
DRAWING = "drawing"

SOLENOID_POSITIONS = {
	1: [(0.943714, 0.961670)],
	2: [(0.678707, 0.166887)], 3: [(0.792129, 0.532952)],
	4: [(0.776315, 0.192236)], 5: [(0.098516, 0.412027)], 6: [(0.070880, 0.506130)],
	8: [(0.940694, 0.740838)],
	9: [(0.234533, 0.732635)], 10: [(0.681483, 0.725867)],
	11: [(0.419036, 0.232456)], 12: [(0.628895, 0.233128)], 13: [(0.522324, 0.314927)],
	14: [(0.776315, 0.192236)],
	15: [(0.495477, 0.964765)],
	16: [(0.871152, 0.865797)],
	17: [(0.928339, 0.006092), DRAWING, DRAWING],
	18: [(0.357234, 0.370633)],
	19: [(0.060191, 0.446545), (0.522646, 0.355495)],
	20: [(0.178430, 0.119540), (0.080379, 0.005735)],
	21: [(0.881604, 0.518690), (0.845181, 0.606649)],
	22: [(0.213148, 0.403852)],
	23: [(0.759221, 0.309357)],
	24: [(0.083059, 0.369293)],
	25: [(0.279762, 0.040054)],
	27: [MAGNET_CARRIER_PROJECTION], 28: [MAGNET_CARRIER_PROJECTION],
	33: [(0.740491, 0.051904)], 34: [(0.840463, 0.415911)],
	35: [(0.878573, 0.559420)], 36: [(0.163790, 0.560275)],
	45: [(0.620992, 0.841783)], 46: [(0.620992, 0.841783)],
	47: [(0.287666, 0.841783)], 48: [(0.287666, 0.841783)],
}


def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Bram Stoker's Dracula retained extraction is missing: {extraction_root}")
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
			raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained Dracula extraction")
		return None
	return Path(value).expanduser().resolve()


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	extraction_root = source_root / EXTRACTION_RELATIVE_PATH
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"Dracula retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	expected = build_extraction_manifest(extraction_root)
	if canonical_bytes(actual) != canonical_bytes(expected):
		raise RuntimeError(f"Dracula retained extraction manifest does not match all files under {extraction_root}")
	files = actual["files"]
	file_count = len(files)
	total_bytes = sum(int(item["size"]) for item in files)
	manifest_sha256 = hashlib.sha256(canonical_bytes(actual)).hexdigest()
	if (file_count, total_bytes, manifest_sha256) != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise RuntimeError(
			"Dracula retained extraction identity mismatch: "
			f"files={file_count}, bytes={total_bytes}, manifest_sha256={manifest_sha256}"
		)
	return actual


def write_extraction_manifest(source_root: Path) -> Path:
	extraction_root = source_root / EXTRACTION_RELATIVE_PATH
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	write_json(manifest_path, build_extraction_manifest(extraction_root))
	return manifest_path


def provenance(*source_refs: str) -> dict[str, Any]:
	return {"status": "validated", "source_refs": list(source_refs)}


def _callout_seed() -> dict[str, Any]:
	return load_json(CALLOUT_SEED_PATH)


def _cross(o: tuple[float, float], a: tuple[float, float], b: tuple[float, float]) -> float:
	return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _within_control_hull(seed: dict[str, Any], placement_id: str, x: float, y: float) -> bool:
	"""Whether a drawing measurement lies strictly inside the convex hull of its page's controls.

	Only then is it interpolated rather than extrapolated. A bounding box is not enough: the frame
	corners alone span the whole table.
	"""
	points = sorted({tuple(control["xy"]) for control in seed["pages"][seed["measurements"][placement_id]["page"]]["controls"]})
	lower: list[tuple[float, float]] = []
	upper: list[tuple[float, float]] = []
	for point in points:
		while len(lower) >= 2 and _cross(lower[-2], lower[-1], point) <= 0:
			lower.pop()
		lower.append(point)
	for point in reversed(points):
		while len(upper) >= 2 and _cross(upper[-2], upper[-1], point) <= 0:
			upper.pop()
		upper.append(point)
	hull = lower[:-1] + upper[:-1]
	return all(_cross(a, b, (x, y)) > 0 for a, b in zip(hull, hull[1:] + hull[:1]))


def located(identifier: str, role: str, positions: list[Any], *source_refs: str) -> dict[str, Any]:
	"""Placements for one device, each with the status its evidence gives it before the callout check.

	A placement the callout seed checks starts ``observed`` and only ``drawing_callouts.apply_to_definition``
	can validate it. A placement the seed excludes (a projection, a part the drawing does not number, or
	one marked "Not Shown") keeps the validated table status its own reasoning gives it, and a ``DRAWING``
	socket takes the seed's reproducible measurement, corroborated by physical photographs. Any
	other placement the seed does not account for is refused.
	"""
	seed = _callout_seed()
	placements = []
	for index, position in enumerate(positions, start=1):
		suffix = f".{index}" if len(positions) > 1 else ""
		placement_id = f"{identifier}.{role}{suffix}"
		if position == DRAWING:
			x, y = drawing_callouts.measured(seed, placement_id)
			if not _within_control_hull(seed, placement_id, x, y):
				raise RuntimeError(f"Dracula drawing measurement {placement_id} lies outside its page's control hull")
			placement_provenance = provenance(MANUAL_SOURCE, CALLOUT_SOURCE, PHYSICAL_SOURCE)
		else:
			x, y = position
			placement_provenance = provenance(*source_refs)
			if placement_id in seed["excluded_checks"]:
				pass
			elif placement_id in seed["checks"]:
				placement_provenance["status"] = "observed"
			else:
				raise RuntimeError(f"Dracula callout seed neither checks nor excludes {placement_id}")
		placements.append(
			{
				"id": placement_id,
				"role": role,
				"space": "playfield",
				"x": x,
				"y": y,
				"provenance": placement_provenance,
			}
		)
	status = "observed" if any(p["provenance"]["status"] == "observed" for p in placements) else "validated"
	return {"status": status, "placements": placements}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*source_refs)}


def source_records() -> list[dict[str, Any]]:
	return [
		{
			"id": CATALOG_SOURCE,
			"kind": "pinmame_catalog",
			"uri": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for the drac_* clone tree",
			"license": "BSD-3-Clause",
			"attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE,
			"kind": "pinmame_core",
			"uri": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/sims/wpc/full/drac.c dracGameData GEN_WPCFLIPTRON with wpc_dispDMD, the inverted-switch mask "
				"{0x00,0x00,0x00,0x00,0x00,0x7f,0x00,0x07,0x02,0x00,0x00,0x00}, FLIP_SW(FLIP_L|FLIP_U)|FLIP_SOL(FLIP_L), "
				"swStart/swTilt/swSlamTilt/swCoinDoor/swLaunch defines, the full switch/solenoid #define block, "
				"drac_handleMech (coffin ramp, drop target, mist magnet position counter, top diverter timing), and "
				"init_drac; src/wpc/core.h CORE_FIRSTUFLIPSOL=33 (sURFlipPow/sURFlip=33/34, sULFlipPow/sULFlip=35/36) "
				"and CORE_FIRSTLFLIPSOL=45 (sLRFlipPow/sLRFlip=45/46, sLLFlipPow/sLLFlip=47/48); "
				"src/libpinmame/libpinmame.h PINMAME_HARDWARE_GEN_WPCFLIPTRON=0x8"
			),
			"license": "BSD-3-Clause",
			"attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE,
			"kind": "human_review",
			"uri": "internal:controllers/pinmame/wpc-fliptronic.json",
			"revision": "repository",
			"locator": "WPC-Fliptronic public switch, DIP, solenoid, lamp, and five-GI address rules, including the 111-118 Fliptronic ordering and the 33-36/45-48 solenoid ranges",
			"license": "BSD-3-Clause",
			"attribution": "PinMAME contributors",
		},
		{
			"id": MANUAL_SOURCE,
			"kind": "manual",
			"uri": "external:pinmame-manuals/by-machine/williams.bram-stoker-s-dracula.1993/archive-arcademanual_Dracula_Bram_Stoker_OPS/Dracula_Bram_Stoker_OPS.pdf",
			"original_filename": "Dracula_Bram_Stoker_OPS.pdf",
			"sha256": MANUAL_SHA256,
			"locator": (
				"152-page scan of the Williams Bram Stoker's Dracula operations manual. Printed page 2-27 draws the "
				"Mist Magnet carrier and 2-39 the playfield back panel; printed pages 2-44 through 2-46 carry the "
				"lamp/solenoid/switch location drawings and parts lists; printed pages 3-2 through 3-21 carry the "
				"lamp matrix, switch matrix, dedicated switches, solenoid/flasher table, flashlamp wiring, general "
				"illumination circuit, and Fliptronic II flipper circuit diagrams."
			),
			"license": "NOASSERTION",
			"attribution": "Williams Electronics Games, Inc.; scan hosted by the Internet Archive",
			"rights": "NOASSERTION",
			"excerpts": [
				{
					"id": "excerpt.dracula.switch-matrix",
					"locator": "PDF page 116, printed page 3-4, SWITCH MATRIX table",
					"path": "evidence/excerpts/williams.bram-stoker-s-dracula.1993/switch-matrix.md",
					"sha256": "79bbed0a5505932a768bad9953ec6f0073a7952e4576bffdf22f6420f97fa2ac",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/switch-matrix.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["switch-matrix.webp"],
					"image_derivation": "Dracula_Bram_Stoker_OPS.pdf page 116, crop box 0.1,0.14,0.9,0.9, scanned page rendered at its native resolution (embedded image xref 500, 1650px across 11.00in), rendered at 114 dpi, capped to 1000px wide, 1000x735 WebP quality 80",
				},
				{
					"id": "excerpt.dracula.switch-locations",
					"locator": "PDF page 109, printed page 2-46, SWITCH LOCATIONS parts list",
					"path": "evidence/excerpts/williams.bram-stoker-s-dracula.1993/switch-locations.md",
					"sha256": "77beb5087c6ef86f1a2be178fce9a8ebf9bb7452df01b8839a4f9f35aeb2364d",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/switch-locations.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["switch-locations.webp"],
					"image_derivation": "Dracula_Bram_Stoker_OPS.pdf page 109, crop box 0.04,0.03,0.94,0.98, scanned page rendered at its native resolution (embedded image xref 467, 1275px across 8.50in), rendered at 150 dpi, 1148x1568 WebP quality 80",
				},
				{
					"id": "excerpt.dracula.lamp-matrix-and-locations",
					"locator": "PDF page 114 (printed 3-2, Lamp Matrix) and PDF page 107 (printed 2-44, Lamp Locations)",
					"path": "evidence/excerpts/williams.bram-stoker-s-dracula.1993/lamp-matrix-and-locations.md",
					"sha256": "b7e9d8c71b0e7f88025c49cc1695a6e5ed4f58b8b690f17cdeda12d966799d9c",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/lamp-matrix-and-locations.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["lamp-matrix-and-locations.webp"],
					"image_derivation": "Dracula_Bram_Stoker_OPS.pdf page 114, crop box 0.1,0.12,0.9,0.9, scanned page rendered at its native resolution (embedded image xref 490, 1650px across 11.00in), rendered at 150 dpi, 1320x995 WebP quality 80",
				},
				{
					"id": "excerpt.dracula.solenoid-flasher-locations",
					"locator": "PDF page 108, printed page 2-45, SOLENOID/FLASHER LOCATION parts list",
					"path": "evidence/excerpts/williams.bram-stoker-s-dracula.1993/solenoid-flasher-locations.md",
					"sha256": "922af198d7e0d07ceec89fa162fcdb6bf4eebe211f4f1afed862d583c74a3c33",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/solenoid-flasher-locations.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["solenoid-flasher-locations.webp"],
					"image_derivation": "Dracula_Bram_Stoker_OPS.pdf page 108, crop box 0.05,0.03,0.97,0.985, scanned page rendered at its native resolution (embedded image xref 463, 1294px across 8.63in), rendered at 150 dpi, 1174x1577 WebP quality 80",
				},
				{
					"id": "excerpt.dracula.solenoid-flasher-wiring",
					"locator": "PDF page 120, printed page 3-8, SOLENOID/FLASHER TABLE",
					"path": "evidence/excerpts/williams.bram-stoker-s-dracula.1993/solenoid-flasher-wiring.md",
					"sha256": "6276e82c2cf58fd19fc12af618b1475f936db331b704890baa16d35f86e4dc4e",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/solenoid-flasher-wiring.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["solenoid-flasher-wiring.webp"],
					"image_derivation": "Dracula_Bram_Stoker_OPS.pdf page 120, crop box 0.06,0.06,0.94,0.89, scanned page rendered at its native resolution (embedded image xref 520, 1650px across 11.00in), rendered at 150 dpi, 1452x1059 WebP quality 80",
				},
				{
					"id": "excerpt.dracula.general-illumination",
					"locator": "PDF page 120 (printed 3-8, GI rows) and PDF page 128 (printed 3-16, GI circuit theory)",
					"path": "evidence/excerpts/williams.bram-stoker-s-dracula.1993/general-illumination.md",
					"sha256": "10331c1f0797db7eda3c3c60dde630d410fe5efaaa1af1fff0c46f5eabcf0131",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/general-illumination.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["general-illumination.webp"],
					"image_derivation": "Dracula_Bram_Stoker_OPS.pdf page 128, crop box 0.07,0.1,0.93,0.92, scanned page rendered at its native resolution (embedded image xref 560, 1650px across 11.00in), rendered at 150 dpi, 1420x1046 WebP quality 80",
				},
				{
					"id": "excerpt.dracula.lamp-locations-drawing",
					"locator": "PDF page 107, printed page 2-44, LAMPS LOCATIONS playfield drawing",
					"path": f"{EXCERPT_BASE}/lamp-locations-drawing.md",
					"sha256": "808eed8fb94576572605a3e9a7f7c95750c9e084b12a7bbc59e29b2bde412934",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/lamp-locations-drawing.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["lamp-locations-drawing.webp"],
					"image_derivation": f"Dracula_Bram_Stoker_OPS.pdf page 107, crop box 0.49,0.105,0.905,0.93, scanned page rendered at its native resolution (embedded image xref 458, 1275px across 8.50in), rendered at 150 dpi, grayscale, 530x1362 WebP quality 80; {RENDERER}",
				},
				{
					"id": "excerpt.dracula.magnet-carrier-assembly",
					"locator": "PDF page 90, printed page 2-27, A-16266 Coil Magnet & Screw Assembly drawing and parts list; PDF page 4, Dracula Game Story",
					"path": f"{EXCERPT_BASE}/magnet-carrier-assembly.md",
					"sha256": "6e2db784e622fad0e67909c97a9c4791ea86678a5a755b0ca9ce0ba9f641f047",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/magnet-carrier-assembly.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["magnet-carrier-assembly.webp"],
					"image_derivation": f"Dracula_Bram_Stoker_OPS.pdf page 90, crop box 0.06,0.05,0.96,0.86, scanned page rendered at its native resolution (embedded image xref 382, 1275px across 8.50in), rendered at 150 dpi, grayscale, 1148x1337 WebP quality 80; {RENDERER}",
				},
				{
					"id": "excerpt.dracula.fliptronic-flipper-circuits",
					"locator": "PDF page 130, printed page 3-18, Fliptronic II Flipper Circuits",
					"path": f"{EXCERPT_BASE}/fliptronic-flipper-circuits.md",
					"sha256": "ec919e11ba1442bb6606042e396343ef5a68bf17bc29f036f2fd41f7b1da2ba3",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/fliptronic-flipper-circuits.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["fliptronic-flipper-circuits.webp"],
					"image_derivation": f"Dracula_Bram_Stoker_OPS.pdf page 130, crop box 0.07,0.12,0.92,0.8, scanned page rendered at its native resolution (embedded image xref 570, 1650px across 11.00in), rendered at 150 dpi, grayscale, 1403x867 WebP quality 80; {RENDERER}",
				},
				{
					"id": "excerpt.dracula.flipper-cabinet-switches",
					"locator": "PDF page 132, printed page 3-20, Fliptronic II Flipper Cabinet Switches",
					"path": f"{EXCERPT_BASE}/flipper-cabinet-switches.md",
					"sha256": "80b93fa7b4b16f0956b9f2c8f7b1f12f94c2d8a43ffdf476429dae104141f8a8",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/flipper-cabinet-switches.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["flipper-cabinet-switches.webp"],
					"image_derivation": f"Dracula_Bram_Stoker_OPS.pdf page 132, crop box 0.05,0.06,0.9,0.89, scanned page rendered at its native resolution (embedded image xref 580, 1650px across 11.00in), rendered at 118 dpi, capped to 1100px wide, grayscale, 1101x830 WebP quality 80; {RENDERER}",
				},
				{
					"id": "excerpt.dracula.back-panel-assembly",
					"locator": "PDF page 102, printed page 2-39, A-16399 Back Panel & Decal Assembly drawing and parts list",
					"path": f"{EXCERPT_BASE}/back-panel-assembly.md",
					"sha256": "5ddd3c4be754dac8edb0cf49b66f5fd9e51cce76e3e5b21d01329dd5f6dc5f90",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/back-panel-assembly.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["back-panel-assembly.webp"],
					"image_derivation": f"Dracula_Bram_Stoker_OPS.pdf page 102, crop box 0.08,0.08,0.96,0.85, scanned page rendered at its native resolution (embedded image xref 435, 1650px across 11.00in), rendered at 150 dpi, grayscale, 1452x982 WebP quality 80; {RENDERER}",
				},
				{
					"id": "excerpt.dracula.flashlamp-wiring",
					"locator": "PDF page 121, printed page 3-9, Flashlamp Wiring",
					"path": f"{EXCERPT_BASE}/flashlamp-wiring.md",
					"sha256": "bc3c72e04309b03ce69a95a7fda01a051416d1a3a757a0f610ad98e91363a287",
					"method": "manual",
					"transcribed_by": "curator, read from the rendered page",
					"reviewed": True,
					"image": f"{EXCERPT_BASE}/flashlamp-wiring.webp",
					"image_sha256": EXCERPT_IMAGE_HASHES["flashlamp-wiring.webp"],
					"image_derivation": f"Dracula_Bram_Stoker_OPS.pdf page 121, crop box 0.04,0.08,0.84,0.84, scanned page rendered at its native resolution (embedded image xref 525, 1650px across 11.00in), rendered at 150 dpi, grayscale, 1320x969 WebP quality 80; {RENDERER}",
				},
			],
		},
		{
			"id": MANUAL_SUPPORT_SOURCE,
			"kind": "human_review",
			"uri": "external:pinmame-review-artifacts/dracula/manual-transcription.md",
			"revision": "2026-08-07",
			"sha256": MANUAL_TRANSCRIPTION_SHA256,
			"locator": (
				"Retained human transcription of every rendered manual table used by this definition, together with "
				"the rendered PNG page cache under external:pinmame-manuals/rendered/williams.bram-stoker-s-dracula.1993/ "
				"and the raw VPX geometry dump external:pinmame-review-artifacts/dracula/vpx-geometry.txt."
			),
			"license": "NOASSERTION",
			"attribution": "pinmame-game-defs curation",
		},
		{
			"id": VPX_TABLE_SOURCE,
			"kind": "vpx_table",
			"uri": "external:pinmame-vpx-sources/williams/bram-stokers-dracula-1993/source/Bram%20Stokers%20Dracula%20%28Williams%201993%29%20VPW%201.0.vpx",
			"original_filename": "Bram Stokers Dracula (Williams 1993) VPW 1.0.vpx",
			"sha256": TABLE_SHA256,
			"locator": (
				f"Retained known-working VPW recreation of the physical machine, VPX version 10.6. Exact playfield "
				f"bounds are {TABLE_BOUNDS}; normalized coordinates are x/952.941 and y/2117.647. Geometry authority "
				"only for named table objects."
			),
			"license": "NOASSERTION",
			"attribution": "VPW",
			"rights": "NOASSERTION",
		},
		{
			"id": VPX_SCRIPT_SOURCE,
			"kind": "vpx_script",
			"uri": "external:pinmame-vpx-sources/williams/bram-stokers-dracula-1993/extracted-vpxtool/script.vbs",
			"original_filename": "script.vbs",
			"sha256": SCRIPT_SHA256,
			"known_working": True,
			"locator": (
				'Retained embedded VPW script (236,233 bytes). Runtime and mechanism-causality authority: '
				'cGameName = "drac_l1", the SolCallback/SolModCallback table for solenoids 1-8, 14, 16, 25, 27, '
				"33-36, and core.vbs sLRFlipper/sLLFlipper, the Controller.Switch semantics for the trough/castle-"
				"lock/mist-magnet state machines, GIUpdate2 mapping GI 0/1/2 to the GIBOT/GITOP/GIMID playfield "
				"emitter collections (after the manual's string names, which the harness contradicts) and GI 3/4 to single backbox bulbs gibg4/gibg5, and the Flasher17-Flasher26 "
				"callbacks naming their driven Light objects directly."
			),
			"license": "NOASSERTION",
			"attribution": "VPW table authors",
			"rights": "NOASSERTION",
		},
		{
			"id": VPX_EXTRACTION_SOURCE,
			"kind": "vpx_table",
			"uri": "external:pinmame-vpx-sources/williams/bram-stokers-dracula-1993/extracted-vpxtool.manifest.json",
			"locator": (
				"Canonical manifest covering every sorted relative POSIX path, byte size, and SHA-256 under "
				f"extracted-vpxtool; manifest SHA-256 {EXTRACTION_MANIFEST_SHA256}; {EXTRACTION_FILE_COUNT} files, "
				f"{EXTRACTION_TOTAL_BYTES} bytes, produced with vpxtool git:v0.33.3 from the retained table. Bounds "
				f"are {TABLE_BOUNDS}."
			),
			"license": "NOASSERTION",
			"attribution": "vpxtool extraction",
		},
		{
			"id": IPDB_SOURCE,
			"kind": "human_review",
			"uri": "https://www.ipdb.org/machine.cgi?gid=3072",
			"revision": "2026-08-07",
			"locator": (
				"IPDB machine number 3072 for Williams' Bram Stoker's Dracula (1993), model number 50001. The IPDB "
				"page itself returns HTTP 403 to unauthenticated fetches (Cloudflare-gated); this identity is "
				"corroborated by the search engine's own crawled page title (\"Internet Pinball Machine Database: "
				"Williams 'Bram Stoker's Dracula'\" at this exact gid) together with independently consistent "
				"Wikipedia and Pinside entries for the same title/manufacturer/year, rather than a rendered fetch of "
				"the gated page."
			),
			"license": "NOASSERTION",
			"attribution": "Internet Pinball Database",
		},
		{
			"id": CALLOUT_SOURCE,
			"kind": "human_review",
			"uri": f"internal:{CALLOUT_SEED_RELATIVE}",
			"sha256": _file_sha256(CALLOUT_SEED_PATH),
			"locator": (
				"2026-10-23 factory location-drawing callout check of the manual's lamp drawing 2-44, solenoid/"
				"flasher drawing 2-45 and switch drawing 2-46 (the committed excerpt crops): every callout "
				"transcribed by an independent reader working only from the page, per-page control fits from the "
				"drawn playfield frame's top-left and top-right corners, which match the table bounds, and the jet "
				"bumper caps and flipper pivots (the lamp drawing, which draws neither flippers nor the bottom jet, "
				"from its two jet-bumper rings and the four drain and return lane rollover slots), and the callout "
				"fit; a table placement whose own callout lands within 0.07 normalized under both fits is "
				"validated (tools/drawing_callouts.py). Its measurements section pins the drawing pixels, and the "
				"coordinates the page's control fit gives them, for the two coffin flasher sockets the table does "
				"not model; both lie inside the convex hull of their page's controls. Reads, controls, corrections, "
				"overlays and generators are retained under the working root's review-artifacts/dracula/"
				"callout-check with a pinned manifest."
			),
			"license": "NOASSERTION",
			"attribution": "Williams Electronics Games drawings; pinmame-game-defs curation",
		},
		{
			"id": PHYSICAL_SOURCE,
			"kind": "human_review",
			"uri": f"external:pinmame-review-artifacts/{PHYSICAL_EVIDENCE_DIRECTORY}/manifest.json",
			"revision": "2026-10-23",
			"sha256": PHYSICAL_EVIDENCE_MANIFEST_SHA256,
			"locator": (
				"Retained physical photographs of production Bram Stoker's Dracula machines from the IPDB "
				"machine-3072 gallery, an owner's description of the Mist Magnet and a reproduction of the Williams "
				"tech chart, pinned by the folder's canonical manifest. They corroborate the identity and count of "
				"the two coffin flasher domes this definition measures on the solenoid drawing, the skill-shot back "
				"panel standing at the rear edge of the playfield, the light riding on the magnet carrier, and that "
				"the playfield has no arrow insert at the left end of the Mist Magnet path; the chart repeats the "
				"3-8 table's one-bulb count for flasher 19. They supply no coordinate."
			),
			"license": "NOASSERTION",
			"attribution": "IPDB contributors (photographs); WMS Industries (machine artwork); pinmame-game-defs curation",
			"rights": "NOASSERTION",
			"excerpts": [
				{
					"id": "excerpt.dracula.physical-photo-corroboration",
					"locator": "What each retained photograph shows of the coffin flasher domes and the mist art",
					"path": f"{EXCERPT_BASE}/physical-photo-corroboration.md",
					"sha256": "a6fa10872002c9bcb992e28da03290da55d8127ca2335d0ea29dfef4269a898b",
					"method": "manual",
					"transcribed_by": "curator, from the retained photographs",
					"reviewed": True,
				},
			],
		},
		{
			"id": PLAYFIELD_SOURCE,
			"kind": "human_review",
			"uri": f"external:pinmame-review-artifacts/{PLAYFIELD_EVIDENCE_DIRECTORY}/manifest.json",
			"revision": "2026-12-24",
			"sha256": PLAYFIELD_EVIDENCE_MANIFEST_SHA256,
			"locator": (
				"Photographs of production machines from Pinside topics (a complete playfield swap in stages, two "
				"other wired undersides, two owners' jet-bumper lamp wiring) and owners' posts naming the bulbs that "
				"went dark together, pinned by the folder's canonical manifest; its README lists every post and "
				"image URL. They settle flasher 19's two playfield bulbs and which playfield bulbs each "
				"general-illumination string feeds, and measure lamp 17's two bulbs (measure_lamp17.py there). They supply no "
				"other coordinate."
			),
			"license": "NOASSERTION",
			"attribution": "Pinside users dmacy, marksf123, Bryan_Kelly and others (photographs and posts); pinmame-game-defs curation",
			"rights": "NOASSERTION",
			"excerpts": [
				{
					"id": "excerpt.dracula.production-playfield-photographs",
					"locator": "What the photographs, the bare-playfield scan and the owners' reports show of flasher 19, lamp 17 and the G.I. strings",
					"path": f"{EXCERPT_BASE}/production-playfield-photographs.md",
					"sha256": "1a63e9b997b77721da2aa35ef7365af9c10ca8280920f47b0cdf889b4bb862a8",
					"method": "manual",
					"transcribed_by": "curator, from the retained photographs and posts",
					"reviewed": True,
				},
			],
		},
		{
			"id": HOLES_SOURCE,
			"kind": "human_review",
			"uri": f"internal:{HOLES_SEED_RELATIVE}",
			"revision": "2026-12-24",
			"sha256": _file_sha256(HOLES_SEED_PATH),
			"locator": (
				"Openings of a stripped production playfield, listed by a script from a flat 2700x6000 px scan "
				"(external:pinmame-review-artifacts/dracula/playfield-scan) without any table or machine data; a pixel "
				"divided by the scan's size is a playfield coordinate. The seed ties a G.I. bulb or flasher to its "
				"opening and accounts for every other opening of a G.I. socket's size; the curator refuses a G.I. bulb "
				"further than the seed's limit from its own opening."
			),
			"license": "NOASSERTION",
			"attribution": "Scan owner not recorded; Williams Electronics Games (playfield artwork); pinmame-game-defs curation",
			"rights": "NOASSERTION",
		},
		{
			"id": TRACES_SOURCE,
			"kind": "human_review",
			"uri": f"internal:{TRACES_SEED_RELATIVE}",
			"revision": "2026-12-24",
			"sha256": _file_sha256(TRACES_SEED_PATH),
			"locator": (
				"One row per playfield G.I. bulb: the heavy feed pair seen on its socket, or the jumper followed to the next "
				"one, the photographs that show it, every joint that is hidden and what stands beside it, with the "
				"photographs' socket readings and controls. The curator refuses a bulb whose jumpers do not lead to a "
				"feed of its own string or whose socket is not where the photograph shows it."
			),
			"license": "NOASSERTION",
			"attribution": "pinmame-game-defs curation",
		},
		{
			"id": RUNTIME_GI_SOURCE,
			"kind": "runtime_scenario",
			"uri": f"internal:{RUNTIME_GI_PATH}",
			"revision": RUNTIME_GI_REVISION,
			"locator": (
				"One hash-pinned LibPinMAME harness run of drac_l1 from empty NVRAM (scenario "
				"tools/harness-scenarios/wpc-fliptronic/drac-gi-test.json) that steps T.6 through all illumination and then "
				"each circuit; while a circuit is selected its brightness steps change that one public G.I. output alone, and "
				"the ROM prints its name and wires: "
				"public 0 '1,Plyfld.A/Insert.A' (WHT-BRN BRN), 1 '2,Plyfld.B/Insert.B' (WHT-ORN ORN), 2 "
				"'3,Plyfld.C/Insert.C' (WHT-YEL YEL), 3 '4,Insert' (WHT-GRN GRN), 4 '5,Insert' (WHT-VIO VIO)."
			),
			"license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		},
		{
			"id": FLIPTRONIC_CIRCUITS_SOURCE,
			"kind": "human_review",
			"uri": f"internal:{EXCERPT_BASE}/fliptronic-ii-upper-circuits.md",
			"revision": "2026-10-23",
			"sha256": _file_sha256(ROOT / EXCERPT_BASE / "fliptronic-ii-upper-circuits.md"),
			"locator": (
				"Cross-machine reading of which Fliptronic II upper-flipper circuit each public solenoid 33-36 drives. "
				"Twilight Zone (same board generation): its manual's Flipper Circuits rows print the Upper Right "
				"Flipper on Up Rt. Power Q2 J902-6 Blk-Yel and Up Rt. Hold Q7 J902-4 Org-Vio, both fed from J907-4 "
				"(Blu-Yel), and the Upper Left Flipper on Up Lt. Power Q1 J902-3 Blk-Blu and Up Lt. Hold Q5 J902-1 "
				"Org-Gry from J907-1 (Gry-Yel); its retained known-working script binds SolCallback(sURFlipper), "
				"core.vbs constant 34, to RightFlipper1 and SolCallback(sULFlipper), 36, to LeftFlipper1 "
				"(machines/author-ready/bally/twilight-zone-1993.json, solenoids 33-36). The solenoid tables of Star Trek: "
				"The Next Generation, Demolition Man, The Shadow, Theatre of Magic, World Cup Soccer, Corvette, "
				"Indianapolis 500, Johnny Mnemonic, Jack*Bot, Dirty Harry, Doctor Who (its Handy Technician Chart) and "
				"WHO dunnit print each of rows 33-36 they carry on the same pin: 33 on J902-6, 34 on J902-4, 35 on "
				"J902-3 and 36 on J902-1, with transistors Q2, Q7, Q1 and Q5, except The Shadow's main table, which "
				"prints Q2 beside J902-3 on its 35 row and Q7 beside J902-1 on its 36 row while its flipper rows print "
				"Q1 and Q5 there (Corvette prints only 33/34, World Cup Soccer no 36 row). Pinned PinMAME's core.h "
				"names (sURFlipPow/sURFlip 33/34, sULFlipPow/sULFlip 35/36) and the WPC-Fliptronic controller profile "
				"give the same mapping. The excerpt quotes every row with the SHA-256 of the excerpt it comes from."
			),
			"license": "NOASSERTION",
			"attribution": "pinmame-game-defs curation",
			"excerpts": [
				{
					"id": "excerpt.dracula.fliptronic-ii-upper-circuits",
					"locator": "Rows 33-36 and the upper-flipper circuits as thirteen other machines' committed excerpts print them",
					"path": f"{EXCERPT_BASE}/fliptronic-ii-upper-circuits.md",
					"sha256": "0a8cf76e40c01e95f6cebeb7f3c6bcb4565de52926a03051c594988435f298af",
					"method": "mixed",
					"transcribed_by": "curator; rows quoted verbatim by script from the repository's own excerpts",
					"reviewed": True,
				},
			],
		},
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
		"board": "WPC CPU board",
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
		wire, connection = DEDICATED_SWITCH_WIRING[address]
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
				physical={"location": "coin door", "switch_type": "button", "notes": f"Printed dedicated grounded switch D{address}. {note}"},
				wiring={"board": "WPC CPU board", "drive_wire": wire, "drive_connection": connection},
				spatial=not_applicable("cabinet_or_service", MANUAL_SOURCE),
			)
		)

	for column in range(1, 9):
		for row in range(1, 9):
			address = column * 10 + row
			label = SWITCH_LABELS.get(address)
			unused = label is None
			identifier = f"switch.matrix-{address}"
			kind = "constant" if address == 24 else "switch"
			assembly, part_number = SWITCH_PARTS.get(address, (None, None))
			physical: dict[str, Any] = {}
			if assembly:
				physical["assembly_part_number"] = assembly
			if part_number:
				physical["part_number"] = part_number
			if address in SWITCH_TYPES:
				physical["switch_type"] = SWITCH_TYPES[address]
			notes = f"Printed switch-matrix drive column {column}, return row {row}."
			if unused:
				notes += " The printed switch matrix marks this position Not Used."
				if address == 23:
					notes += (
						' The matrix page itself prints "Ticket Opto." at this address, but the Switch Locations '
						"parts list (page 109, printed 2-46) prints a blank Switch No. with \"Not Used\" -- the blank "
						"parts-list entry is physical-fitment ground truth (same resolution as Williams Indiana "
						"Jones's switch 23)."
					)
			elif address in OPTO_SWITCHES:
				notes += (
					' Printed "Opto ___" on the switch matrix (columns 5 and 7 rows 1-3) or, for switch 82 alone, '
					"proven opto by the Switch Locations parts list (A-14315 LED with A-14316 phototransistor) "
					"while its column-8 neighbors 81 and 83 use the plain leaf part 5647-12693-14. Pinned PinMAME's "
					"dracGameData inverted-switch mask "
					"({0x00,0x00,0x00,0x00,0x00,0x7f,0x00,0x07,0x02,0x00,0x00,0x00}, column 5 = 0x7f rows 1-7, "
					"column 7 = 0x07 rows 1-3, column 8 = 0x02 row 2) normalizes every one of these addresses "
					"exactly, with zero disagreement anywhere in the matrix."
				)
			if address == 24:
				notes += " Physical part 5643-09288-00 is a permanently closed link used to prove the matrix is connected."
			if address == 22:
				notes += " Closed while the coin door is closed."
			if address == 84:
				notes += ' Printed "L. Ramp Score" on the Lamp/Switch pages and driver symbol swLRampMade ("L Ramp Made"); both describe the same rollover.'
			if address == 85:
				notes += ' Printed "L. Ramp Diverted" and driver symbol swLRampDivMade; both describe the ramp diverter rollover.'
			if address in SWITCH_PROJECTIONS:
				notes += " " + SWITCH_PROJECTIONS[address]
			if address in MAGNET_SWITCH_GEOMETRY:
				notes += " " + MAGNET_SWITCH_GEOMETRY[address]
			physical["notes"] = notes

			extra: dict[str, Any] = {
				"aliases": [{"namespace": "pinmame.switch", "value": str(address)}],
				"physical": physical,
				"wiring": _switch_wiring(address),
			}
			if unused:
				availability = "unused"
				extra["spatial"] = not_applicable("unused", MANUAL_SOURCE)
				refs = (MANUAL_SOURCE, CONTROLLER_SOURCE)
				label = f"Not Used Matrix Position {address}"
			elif kind == "constant":
				availability = "used"
				extra["constant_active"] = True
				extra["initial_active"] = True
				extra["spatial"] = not_applicable("constant", MANUAL_SOURCE)
				refs = (MANUAL_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE)
			else:
				availability = "used"
				extra["normally_closed"] = address in OPTO_SWITCHES
				if address in PULSED_SWITCHES:
					extra["pulse"] = True
				refs = (MANUAL_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE)
				if address in {13, 14, 21, 22, 34}:
					role = {
						13: "cabinet.start",
						14: "cabinet.tilt",
						21: "cabinet.slam-tilt",
						22: "cabinet.coin-door",
						34: "cabinet.launch",
					}[address]
					extra["roles"] = [role]
					extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
					physical["location"] = "cabinet" if address in {13, 34} else "cabinet interior"
					if address == 22:
						extra["initial_active"] = True
					if address == 34:
						physical["notes"] += (
							" The cabinet Launch Ball button: its part A-15896-1 is the Launch Ball button assembly the "
							"Lamp Locations list gives lamp 87, the 2-46 switch drawing prints balloon 34 below the "
							"playfield outline at the cabinet's right front corner, where the 2-44 lamp drawing prints "
							"87, and pinned PinMAME's drac.c lists swLaunch (34) with swStart, swTilt, swSlamTilt and "
							"swCoinDoor among its cabinet switches. The retained script asserts it from the plunger key. "
							"It has no playfield position."
						)
				else:
					if address in MAGNET_SWITCH_GEOMETRY:
						coordinate_refs = (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE, MANUAL_SOURCE)
					elif address in SWITCH_PROJECTIONS:
						coordinate_refs = (VPX_TABLE_SOURCE, MANUAL_SOURCE)
					else:
						coordinate_refs = (VPX_TABLE_SOURCE,)
					extra["spatial"] = located(identifier, "sensor", SWITCH_POSITIONS[address], *coordinate_refs)
			items.append(_device(identifier, label, kind, "pinmame.input.switch", address, availability, refs, **extra))

	flipper_inputs = {
		111: ("Lower Right Flipper EOS", "internal.flipper.lower.right.eos", "used", False, "leaf", "SW-1A-193", None),
		112: ("Lower Right Flipper Button", "flipper.lower.right.button", "used", False, "opto", None, "5490-12451-00"),
		113: ("Lower Left Flipper EOS", "internal.flipper.lower.left.eos", "used", False, "leaf", "SW-1A-193", None),
		114: ("Lower Left Flipper Button", "flipper.lower.left.button", "used", False, "opto", None, "5490-12451-00"),
		115: ("Not Fitted Upper Right Flipper EOS", "internal.unused.flipper", "unused", None, None, None, None),
		116: ("Not Fitted Upper Right Flipper Button", "internal.unused.flipper", "unused", None, None, None, None),
		117: ("Not Fitted Upper Left Flipper EOS", "internal.unused.flipper", "unused", None, None, None, None),
		118: ("Not Fitted Upper Left Flipper Button", "internal.unused.flipper", "unused", None, None, None, None),
	}
	for address, (label, role, availability, normally_closed, switch_type, assembly, part_number) in flipper_inputs.items():
		wire, connection = FLIPPER_SWITCH_WIRING[address]
		physical: dict[str, Any] = {"location": "cabinet flipper button" if role.endswith(".button") else "flipper assembly"}
		if switch_type:
			physical["switch_type"] = switch_type
		if assembly:
			physical["assembly_part_number"] = assembly
		if part_number:
			physical["part_number"] = part_number
		notes = f"Printed Fliptronic II grounded switch F{address - 110}."
		if availability == "unused":
			notes += (
				" This machine has no physical upper flippers: the Switch Locations parts list (page 109, printed "
				"2-46) has no row at all for F5-F8 (unlike the fitted F1-F4, each of which carries a real part "
				"number), the Solenoid/Flasher Table has only two flipper-coil rows (Lower Left, Lower Right, no "
				"Upper row), and the retained known-working script never references public switches 115-118 "
				"anywhere. The Switch Matrix page and the generic Fliptronic II Flipper Cabinet Switch / "
				"End-of-Stroke circuit-diagram pages (3-17 through 3-21) still print all eight F1-F8 positions "
				"descriptively, matching pinned PinMAME's own dracGameData FLIP_SW(FLIP_L|FLIP_U) bit, which reads "
				"the upper positions' button state regardless of physical fitment; this is a known WPC-Fliptronic "
				"driver characteristic, not evidence of real hardware."
			)
			physical["location"] = "not installed"
		elif role.endswith(".button"):
			notes += (
				" An opto on the cabinet's Flipper Opto Switch Board (printed 3-19 and 3-20). Page 3-20 states the "
				"input's sense: the circuit is active low, tied to ground through the switch, and an open switch "
				"reads Off, a closed one On. Pinned PinMAME agrees: WPC_FLIPPERS returns the complement of the "
				"flipper column and dracGameData's inverted-switch mask is 0x00 there, so public 1 is the pressed "
				"button and the contact rests open: normally_closed is false."
			)
		physical["notes"] = notes
		extra = {
			"aliases": [
				{"namespace": "pinmame.switch", "value": str(address)},
				{"namespace": "manual.address", "value": f"F{address - 110}"},
			],
			"roles": [role],
			"physical": physical,
			"wiring": {"board": "WPC CPU board", "drive_wire": wire, "drive_connection": connection},
		}
		if availability == "unused":
			extra["spatial"] = not_applicable("unused", MANUAL_SOURCE, VPX_SCRIPT_SOURCE)
		else:
			extra["normally_closed"] = bool(normally_closed)
			extra["spatial"] = not_applicable(
				"cabinet_or_service" if role.endswith(".button") else "internal_nonvisual",
				MANUAL_SOURCE,
			)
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

	for address in range(1, 9):
		items.append(
			_device(
				f"switch.dip-{address}",
				f"CPU DIP {address} (country/option configuration bit)",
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
					"location": "WPC CPU board",
					"switch_type": "dip",
					"notes": (
						"WPC CPU-board country/option configuration DIP bank. The retained transcription of this "
						"manual does not include a per-country switch-combination chart, so no specific ON/OFF "
						"combination is asserted here."
					),
				},
				spatial=not_applicable("dip_switch", MANUAL_SOURCE),
			)
		)
	return items


def output_id(label: str) -> str:
	import re

	return f"device.{re.sub(r'[^a-z0-9]+', '-', label.casefold()).strip('-')}"


def solenoid_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in range(1, 51):
		if address in SOLENOID_LABELS:
			label = SOLENOID_LABELS[address]
			identifier = output_id(label)
			wiring_data = SOLENOID_WIRING[address]
			kind = "flasher" if (17 <= address <= 24 or address == 26) else "motor" if address == 28 else "coil"
			physical: dict[str, Any] = {}
			part_number = wiring_data.get("part_number")
			if part_number and kind != "flasher":
				physical["part_number"] = part_number
			if address in SOLENOID_ASSEMBLIES:
				physical["assembly_part_number"] = SOLENOID_ASSEMBLIES[address]
			printed_type = wiring_data.get("printed_type", "")
			notes = f"Printed solenoid/flasher table entry {address:02d} ({printed_type})."
			if kind == "flasher":
				quantity, bulb_note = FLASHER_OBJECTS[address]
				physical["quantity"] = quantity
				notes += f" {bulb_note} The quantity counts the playfield and backbox bulbs; only playfield bulbs are placed."
			if address in SOLENOID_CALLBACKS:
				notes += f" Retained script callback/driver: {SOLENOID_CALLBACKS[address]}."
			if address in UPPER_FLIPPER_CIRCUITS:
				circuit = UPPER_FLIPPER_CIRCUITS[address]
				notes += (
					f" Driven through the Fliptronic II board's {circuit} circuit, one of the upper-flipper driver "
					"pairs this machine, which has no upper flippers, uses for other devices. This manual's 3-8 row "
					f"for address {address} prints '{PRINTED_UPPER_FLIPPER_ROWS[address]}', the other side's circuit: "
					"the controller profile, pinned PinMAME's core.h names, Twilight Zone's known-working script and "
					"manual, and the twelve other Fliptronic II and WPC-95 solenoid tables in this repository that number "
					"these rows put public 33/34 on the upper-right pins (J902-6/J902-4) and 35/36 on the upper-left pins "
					"(J902-3/J902-1), with transistors Q2/Q7 and Q1/Q5, except that The Shadow's main table prints Q2 and "
					"Q7 beside J902-3 and J902-1 on its 35/36 rows while its own flipper rows print Q1 and Q5 for those "
					"pins. The structured wiring follows that board mapping, with this machine's own pin, "
					"wire colour and voltage pin for the circuit from its 3-8 table and 3-18 flipper-circuit page. The "
					"function column, PinMAME's drac.c and the retained script agree on this device and its public "
					"address, so the printed pairing is a wiring detail, not a conflict "
					"(conflict.upper-flipper-circuit-side-naming is ignored)."
				)
			if address in {27, 28}:
				notes += (
					" The coil magnet rides on the Mist Magnet carrier, which the motor drives along a reversing screw "
					"below the playfield (A-16266 Coil Magnet & Screw Assembly, printed 2-27); the 2-45 drawing prints "
					"balloons 27 and 28 mid-path, each on a double-headed arrow along the track, and draws neither "
					"part at a fixed place. The placement is a projection onto the carrier's track: the area centroid "
					"of the retained table's Trigger.Magnet zone along it. Lamp 53, the bulb on the same carrier, is "
					"projected onto the row of inserts it lights instead."
				)
			if address in {45, 46, 47, 48}:
				notes += (
					" PinMAME's public lower-flipper addresses 45-48 are identically numbered on the printed table (no "
					"alias needed). The 3-8 Flipper Circuits row prints one merged drive cell for both windings of the "
					"flipper; the drive pin of this winding is the one the 3-18 Fliptronic II Flipper Circuits page "
					"draws with the same wire colour."
				)
			physical["notes"] = notes

			board = "WPC Fliptronic II board" if address in FLIPTRONIC_ADDRESSES else "WPC power driver board"
			wiring: dict[str, Any] = {"board": board, "driver_transistor": wiring_data["driver_transistor"]}
			for key in ("control_connection", "control_wire", "power_connection"):
				if key in wiring_data:
					wiring[key] = wiring_data[key]
			extra: dict[str, Any] = {
				"aliases": [
					{"namespace": "pinmame.solenoid", "value": str(address)},
					{"namespace": "manual.address", "value": f"{address:02d}"},
				],
				"physical": physical,
				"wiring": wiring,
			}
			availability = "used"
			role = "emitter" if kind == "flasher" else "effect"
			if address == 26:
				extra["roles"] = ["cabinet.insert-panel"]
				extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
			elif address == 7:
				extra["roles"] = ["cabinet.knocker"]
				physical["notes"] += " The Knocker is a cabinet-mounted device (behind the coin door / under the playfield front), not a playfield-visible effect."
				extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
			elif address in {27, 28}:
				extra["spatial"] = located(identifier, role, SOLENOID_POSITIONS[address], VPX_TABLE_SOURCE, MANUAL_SOURCE)
			else:
				extra["spatial"] = located(identifier, role, SOLENOID_POSITIONS[address], VPX_TABLE_SOURCE)
			refs = (MANUAL_SOURCE, CORE_SOURCE)
			if address in SOLENOID_CALLBACKS:
				refs = (MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE)
			if address in UPPER_FLIPPER_CIRCUITS:
				refs = (*refs, CONTROLLER_SOURCE, FLIPTRONIC_CIRCUITS_SOURCE)
			if address == 19:
				refs = (*refs, PLAYFIELD_SOURCE, HOLES_SOURCE)
			items.append(_device(identifier, label, kind, "pinmame.output.solenoid", address, availability, refs, **extra))
			continue

		label = VIRTUAL_SOLENOID_LABELS[address]
		identifier = output_id(label)
		availability = "used" if address in {29, 30, 31} else "unused"
		notes = {
			29: "PinMAME mirrors one of the WPC J111 general-purpose register bits here; it is not a Dracula playfield device.",
			30: "PinMAME mirrors the second WPC J111 general-purpose register bit here; it is not a Dracula playfield device.",
			31: "drac.c does not configure wpc_set_fastflip_addr, so PinMAME publishes WPC_GILAMPS bit 7 here. It is meaningful WPC state but not a physical Game-On relay on this Fliptronic generation.",
			32: "PinMAME reports this WPC state channel as always zero.",
			37: "Unused WPC-Fliptronic output; this generation has no LPDC board, so 37-44 are simply unused address space (pinned core_getSol only serves that range for GEN_WPC95/GEN_WPC95DCS/GEN_ALLS11).",
			38: "Unused WPC-Fliptronic output; see 37.",
			39: "Unused WPC-Fliptronic output; see 37.",
			40: "Unused WPC-Fliptronic output; see 37.",
			41: "Unused WPC-Fliptronic output; see 37.",
			42: "Unused WPC-Fliptronic output; see 37.",
			43: "Unused WPC-Fliptronic output; see 37.",
			44: "Unused WPC-Fliptronic output; see 37.",
			49: "PinMAME's simulator-only ball-shooter channel; it has no WPC-Fliptronic hardware output.",
			50: "Reserved PinMAME output position before the first custom-output boundary. dracGameData declares no custSol.",
		}[address]
		roles = ["internal.wpc-state"] if address in {29, 30, 31} else ["internal.unused.wpc-output"]
		items.append(
			_device(
				identifier,
				label,
				"virtual",
				"pinmame.output.solenoid",
				address,
				availability,
				(CONTROLLER_SOURCE, CORE_SOURCE),
				aliases=[{"namespace": "pinmame.solenoid", "value": str(address)}],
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
			unused = address in LAMP_UNUSED
			identifier = f"lamp.matrix-{address}"
			assembly, bulb = LAMP_ASSEMBLIES.get(address, (None, None))
			physical: dict[str, Any] = {}
			if assembly:
				physical["assembly_part_number"] = assembly
			notes = f"Printed lamp-matrix drive column {column}, return row {row}."
			if bulb:
				notes += f" Printed bulb type {bulb}."
			if address in LAMP_DRACULA_CHASE:
				notes += (
					f' Dracula name-chase insert, letter "{LAMP_DRACULA_CHASE[address]}"; the seven name-chase '
					"lamps (23, 36, 48, 67, 71, 72, 82) spell D-R-A-C-U-L-A in address order "
					"48-36-23-71-67-72-82."
				)
			if address in LAMP_VIDEO_CHASE:
				notes += (
					f' R. Lane VIDEO-chase insert, letter "{LAMP_VIDEO_CHASE[address]}"; addresses 31-35 spell '
					"VIDEO in already-ascending order."
				)
			if address == 63:
				notes += (
					' Internal manual disagreement: the Lamp Matrix wiring page (114, printed 3-2) prints this '
					'address "R. Skill 100K", while the Lamp Locations parts list (page 107, printed 2-44) prints '
					'the same address "R Skill 500K". Both are transcribed; neither is preferred, since this is a '
					"back-panel scoring-legend value with no bearing on wiring, polarity, or placement."
				)
			if address == 17:
				notes += (
					" Two bulbs light this one large starburst insert: photographs of three production undersides "
					"show two bracketed sockets over it, joined in parallel on the lamp's own wires. Each placement is "
					"one bulb's centre, the mean of its position on the three machines; the brackets are bent by hand, "
					"so the bulbs differ by up to 0.026 in x and 0.007 in y between machines. The lamp drawing's one callout "
					"17 checks where the shared insert is, not either bulb."
				)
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
					"board": "WPC power driver board",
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
				physical["notes"] = f"Printed lamp-matrix drive column {column}, return row {row}. The lamp-locations parts list marks this position Not Used."
			elif address in {87, 88}:
				availability = "used"
				extra["roles"] = ["cabinet.launch" if address == 87 else "cabinet.start"]
				extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
			elif address in BACK_PANEL_LAMPS:
				availability = "used"
				light, position = BACK_PANEL_LAMPS[address]
				physical["location"] = "playfield back panel"
				part = "the 3-lamp PCB A-16337-1" if address != 58 else "the B-12224 single lamp assembly"
				physical["notes"] += (
					" On the playfield's back panel, the upright panel at the rear of the playfield behind the top "
					"lanes: the A-16399 Back Panel & Decal Assembly (printed 2-39) carries "
					f"{part} for this lamp, and the Lamp Locations drawing (printed 2-44) draws it only in that "
					"assembly's inset box above the playfield. The placement is the retained table's script-bound "
					f"Light {light} on the playfield's rear edge, the panel's plane; through the 2-44 page's control "
					"fit the centres of the inset's four insert symbols fall within 0.023 normalized of their table lights along the panel, "
					"in the same order, the inset box spanning the drawn playfield's width."
				)
				extra["spatial"] = located(identifier, "emitter", [position], VPX_TABLE_SOURCE, MANUAL_SOURCE)
			elif address == 53:
				availability = "used"
				physical["location"] = "Mist Magnet carrier, below the playfield"
				physical["notes"] += (
					" The bulb rides on the Mist Magnet carrier: the A-16266 Coil Magnet & Screw Assembly page "
					"(printed 2-27) fits item 7, an A-16205 Light Socket & Bulb Assembly, on the carrier's bracket "
					"beside the 20-9831 coil magnet (solenoid 27), and the manual's game story says a light moves in "
					"unison with the magnet under the playfield's mist art. The Lamp Locations parts list prints lamp "
					"assembly A-11905 for this lamp, the assembly page A-16205 for the socket; both are socket-and-bulb "
					"assemblies for the one bulb. The Lamp Locations drawing (printed 2-44) prints balloon 53 with no "
					"leader at the left end of the row of thirteen small round inserts the carrier runs under, beside "
					"a free-standing arrow pointing along the row. The bulb lights those inserts from below as the "
					"carrier moves, so it travels under the row, beside the coil. The retained table has no Light for "
					"this lamp and script.vbs never reads it; instead MotorTimer_Timer steps thirteen fixed lights "
					"ml1-ml13, one under each insert, from the carriage position whenever solenoid 28 runs, a "
					"simplification of that table that ignores this lamp's state. With no fixed position, the lamp is "
					"projected onto ml7, the middle of those thirteen, at the midpoint of its travel; solenoids 27 and "
					"28 take the carriage track itself, the ball's line, which runs about 0.04 normalized above the row."
				)
				extra["spatial"] = located(identifier, "emitter", [MAGNET_LAMP_PROJECTION], VPX_TABLE_SOURCE, MANUAL_SOURCE)
			else:
				availability = "used"
				if address == 17:
					# Two bulbs; the first keeps the lamp's published placement id.
					first, second = LAMP_POSITIONS[address]
					extra["spatial"] = located(identifier, "emitter", [first], PLAYFIELD_SOURCE)
					other = located(f"{identifier}.emitter", "2", [second], PLAYFIELD_SOURCE)
					extra["spatial"]["placements"] += [{**placement, "role": "emitter"} for placement in other["placements"]]
					physical["quantity"] = 2
				else:
					extra["spatial"] = located(identifier, "emitter", LAMP_POSITIONS[address], VPX_TABLE_SOURCE)
			items.append(
				_device(
					identifier,
					label if label else f"Not Used Lamp Position {address}",
					"lamp",
					"pinmame.output.lamp",
					address,
					availability,
					(MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE, *((PLAYFIELD_SOURCE,) if address == 17 else ())),
					**extra,
				)
			)
	return items


# Lamp 17's two bulbs, measured on three finished machines (measure_lamp17.py in the retained photographs' folder).
LAMP_17_BULBS = [(0.634, 0.545), (0.681, 0.542)]
LAMP_POSITIONS = {
	16: [(0.806771, 0.182557)], 17: LAMP_17_BULBS, 18: [(0.783927, 0.384343)],
	21: [(0.644187, 0.179645)], 22: [(0.708200, 0.179645)], 23: [(0.597604, 0.658152)],
	24: [(0.718173, 0.403631)], 25: [(0.674973, 0.373897)], 26: [(0.728976, 0.378636)],
	27: [(0.773223, 0.316364)], 28: [(0.740043, 0.353911)],
	31: [(0.916319, 0.236954)], 32: [(0.897539, 0.267921)], 33: [(0.878011, 0.295898)],
	34: [(0.859247, 0.324080)], 35: [(0.840900, 0.352221)],
	36: [(0.354714, 0.647211)], 37: [(0.054949, 0.681319)], 38: [(0.130941, 0.665085)],
	41: [(0.776015, 0.664585)], 42: [(0.853306, 0.680600)], 43: [(0.375085, 0.794122)],
	44: [(0.419649, 0.821083)], 45: [(0.455193, 0.789716)], 46: [(0.488526, 0.821365)],
	47: [(0.533150, 0.793726)], 48: [(0.309165, 0.658715)],
	51: [(0.678239, 0.187378)], 52: [(0.678239, 0.222383)],
	54: [(0.455013, 0.856410)], 55: [(0.456247, 0.897615)], 56: [(0.678063, 0.258980)],
	57: [(0.212604, 0.402881)],
	64: [(0.364312, 0.080868)], 65: [(0.474418, 0.081069)], 66: [(0.582991, 0.081697)],
	67: [(0.504051, 0.640521)], 68: [(0.518253, 0.252618)],
	71: [(0.453926, 0.637547)], 72: [(0.552275, 0.647014)], 73: [(0.222481, 0.452599)],
	74: [(0.221242, 0.482700)], 75: [(0.217277, 0.514325)], 76: [(0.472313, 0.412116)],
	77: [(0.539079, 0.406169)], 78: [(0.607354, 0.400899)],
	81: [(0.765908, 0.558615)], 82: [(0.402371, 0.640375)], 83: [(0.297337, 0.214954)],
	84: [(0.318386, 0.268034)], 85: [(0.337834, 0.318435)], 86: [(0.356830, 0.370687)],
}


# public address -> (area, ROM name in T.6, what the manual calls it, how the photographs show its feed)
GI_AREAS = {
	0: (
		"rear of the playfield and right wall down to the middle", "1,Plyfld.A/Insert.A", "Lower Playfield",
		"Photographs show the brown and white-brown feed at two sockets, a double pair at the rear left (the brown wires "
		"end on the lugs, the striped ones are hidden there) and a single one on the right wall beside lamp 16's insert, "
		"with thin yellow jumpers to the neighbours; owners' posts "
		"describe the same two feeds, and the top lane guides and the coffin's bulbs going dark with the brown string "
		"while the lower playfield stayed lit. The retained table draws one more light at the rear right, over an opening "
		"that stands empty beside its fitted neighbours in the photographs, so it is no bulb here.",
	),
	1: (
		"left wall down to the left 3-bank, middle 3-bank and jet bumpers", "2,Plyfld.B/Insert.B", "Upper Playfield",
		"Photographs show the orange and white-orange feed soldered beside the right jet bumper, on the left wall and "
		"behind the middle 3-bank, with thin yellow jumpers to the neighbours; owners report the jet bumpers on the same "
		"wires, and the left 3-bank, jet bumpers and middle 3-bank going dark together. The retained table has no light "
		"for the three jet-bumper bulbs, so each takes its bumper's centre.",
	),
	2: (
		"slingshots, lower lanes, lower side walls and the moon insert at the 'Dracula' logo", "3,Plyfld.C/Insert.C", "Center Playfield",
		"Photographs show the yellow and white-yellow feed soldered at the right inlane, at the lowest right-wall socket and at "
		"the left-wall socket below the left 3-bank, running into the left inlane's group of three (which of them takes it "
		"is hidden) and running to the moon insert's socket (which wire takes which lug is unclear), with thin yellow "
		"jumpers to the neighbours.",
	),
}
# Placement number on the string -> normalized centre. Numbers are published identifiers: a bulb that moved to
# another string was given a new number there, and its old one is retired (string 1's 1-8, string 2's 3-17, 19
# and 20, string 3's 2-5). String 1 has no 20: the retained table draws a light there, over an opening that holds no bulb.
GI_POSITIONS = {
	0: {
		9: (0.180203, 0.170039), 10: (0.199053, 0.134944), 11: (0.156562, 0.042262), 12: (0.231922, 0.083680),
		13: (0.277033, 0.104577), 14: (0.329195, 0.144606), 15: (0.423693, 0.144060), 16: (0.520742, 0.145104),
		17: (0.615678, 0.144714), 18: (0.661355, 0.116748), 19: (0.682169, 0.097181),
		21: (0.925264, 0.058214), 22: (0.932671, 0.093777), 23: (0.858865, 0.180843), 24: (0.929464, 0.319585),
		25: (0.915525, 0.337482),
	},
	1: {
		1: (0.091266, 0.345141), 2: (0.071111, 0.284643), 18: (0.713580, 0.221754),
		21: (0.112906, 0.465945), 22: (0.113991, 0.446151), 23: (0.491500, 0.367420), 24: (0.567701, 0.348021),
		25: SOLENOID_POSITIONS[11][0], 26: SOLENOID_POSITIONS[12][0], 27: SOLENOID_POSITIONS[13][0],
	},
	2: {
		1: (0.039222, 0.556640), 6: (0.838075, 0.481935), 7: (0.863311, 0.534023), 8: (0.824171, 0.586837),
		9: (0.861532, 0.625491), 10: (0.528729, 0.561740), 11: (0.181349, 0.697785), 12: (0.209961, 0.758311),
		13: (0.152710, 0.799887), 14: (0.218758, 0.820662), 15: (0.727456, 0.697270), 16: (0.698084, 0.757507),
		17: (0.751802, 0.799142), 18: (0.689026, 0.819948),
	},
}
# The jet bumpers' bulbs, inside the bumpers rather than over a socket opening: placement -> bumper solenoid.
GI_BUMPER_BULBS = {"gi.string-2.emitter.25": 11, "gi.string-2.emitter.26": 12, "gi.string-2.emitter.27": 13}


def _holes_seed() -> dict[str, Any]:
	return load_json(HOLES_SEED_PATH)


def gi_hole_offsets(positions: dict[int, dict[int, tuple[float, float]]] | None = None, seed: dict[str, Any] | None = None) -> dict[str, float]:
	"""Distance of each G.I. bulb and checked flasher from its opening in the bare-playfield scan.

	Refuses a bulb without its own opening or a stated reason for having none, a flasher missing from the seed or
	one too many, an opening that is not of its part's size, two parts on one opening, and any offset beyond the
	seed's limit. That the seed names every round opening of a socket's size in the detector's list is tested
	against the retained scan.
	"""
	positions = GI_POSITIONS if positions is None else positions
	seed = _holes_seed() if seed is None else seed
	width, height = seed["image"]["width"], seed["image"]["height"]
	placed = {f"gi.string-{address + 1}.emitter.{number}": xy for address, bulbs in positions.items() for number, xy in bulbs.items()}
	drilled = [hole["placement"] for hole in seed["gi_holes"]]
	if sorted([*drilled, *seed["not_drilled"], *GI_BUMPER_BULBS]) != sorted(placed):
		raise RuntimeError("Dracula G.I. bulbs and the playfield's openings do not match one to one")
	placed.update(FLASHER_HOLE_PLACEMENTS)
	if sorted(hole["placement"] for hole in seed["flasher_holes"]) != sorted(FLASHER_HOLE_PLACEMENTS):
		raise RuntimeError("Dracula flashers and their openings do not match one to one")
	for kind, bounds in (("gi_holes", "socket_size"), ("other_socket_size_holes", "socket_size"), ("flasher_holes", "flasher_size")):
		low, high = seed[bounds]
		wrong = [hole["pixel"] for hole in seed[kind] if len(hole["size"]) != 2 or not all(low <= side <= high for side in hole["size"])]
		if wrong:
			raise RuntimeError(f"Dracula openings outside the {bounds} bounds: {wrong}")
	holes = seed["gi_holes"] + seed["flasher_holes"]
	pixels = [tuple(hole["pixel"]) for hole in holes + seed["other_socket_size_holes"]]
	if len(set(pixels)) != len(pixels):
		raise RuntimeError("Dracula playfield openings are tied to two parts")
	offsets = {}
	for hole in holes:
		x, y = placed[hole["placement"]]
		offsets[hole["placement"]] = round(math.hypot(hole["pixel"][0] / width - x, hole["pixel"][1] / height - y), 4)
	beyond = {key: value for key, value in offsets.items() if value > seed["limit"]}
	if beyond:
		raise RuntimeError(f"Dracula bulbs away from their openings: {beyond}")
	return offsets


def _traces_seed() -> dict[str, Any]:
	return load_json(TRACES_SEED_PATH)


def rom_gi_wires() -> dict[str, list[str]]:
	"""Each string's heavy pair, solid then striped, as the ROM's own G.I. test names it while it steps that string."""
	names = {"BRN": "brown", "ORN": "orange", "YEL": "yellow", "GRN": "green", "VIO": "violet"}
	wires = {}
	for item in load_json(ROOT / RUNTIME_GI_PATH)["runtime"]["observations"]["named_action_observations"]:
		match = re.search(r"\(WHT-(\w+) (\w+)\): Up steps the brightness of public GI (\d) alone$", item["label"])
		if match:
			striped, solid, address = match.groups()
			wires[f"gi.string-{int(address) + 1}"] = [names[solid], f"white-{names[striped]}"]
	return wires


def _check_crossing(crossing: dict[str, Any], trace: dict[str, Any] | None, hidden: dict[str, tuple[float, float]], ends: list[float]) -> None:
	"""A bulb's two jumpers passing behind a narrow part: both come out again and one ends on the next socket's lug.

	``hidden`` holds the pixel of every other bulb in that picture; none may stand behind the part, or a jumper could
	end there instead. ``ends`` holds the pixel heights of the two sockets, which bound the jumpers' path.
	"""
	left, right = crossing["edges"]
	entering, leaving = crossing["in"], crossing["out"]
	if trace is None or trace.get("from") != crossing["reaches"]:
		raise RuntimeError("Dracula G.I. crossing is not on its bulb's trace")
	if not 0 < right - left <= crossing["widest"]:
		raise RuntimeError("Dracula G.I. crossing hides too much of the jumpers")
	if len(entering) != 2 or len(leaving) != 2 or len({wire["from_lug"] for wire in entering}) != 2:
		raise RuntimeError("Dracula G.I. crossing does not carry one jumper from each lug across")
	if not any(wire["ends"] == f"lug of {crossing['reaches']}" for wire in leaving):
		raise RuntimeError("Dracula G.I. crossing does not reach the next socket")
	if any(abs(wire["edge"][0] - edge) > 3 for wires, edge in ((entering, left), (leaving, right)) for wire in wires):
		raise RuntimeError("Dracula G.I. crossing has a jumper read away from the part's edge")
	heights = [sorted(wire["edge"][1] for wire in wires) for wires in (entering, leaving)]
	if max(abs(before - after) for before, after in zip(*heights)) > crossing["height_change"]:
		raise RuntimeError("Dracula G.I. crossing has jumpers that do not leave where they entered")
	if min(map(min, heights)) < min(ends) - crossing["bow"] or max(map(max, heights)) > max(ends) + crossing["bow"]:
		raise RuntimeError("Dracula G.I. crossing is not on the way between its two sockets")
	low, high = min(map(min, heights)) - crossing["height_change"], max(map(max, heights)) + crossing["height_change"]
	behind = [placement for placement, (x, y) in hidden.items() if left <= x <= right and low <= y <= high]
	if behind:
		raise RuntimeError(f"Dracula G.I. crossing hides a socket: {behind}")


def gi_traces(positions: dict[int, dict[int, tuple[float, float]]] | None = None, seed: dict[str, Any] | None = None) -> dict[str, Any]:
	"""How each G.I. bulb reaches its string's heavy feed, checked against the photographs' socket readings.

	Every bulb needs one trace: a ``feed`` (its string's own two wires, the ones the ROM's G.I. test names, end on
	it), a ``jumper`` followed to another bulb, a ``hidden join``, a jumper whose joint cannot be seen, or a ``circuit``,
	where owners name the string's wires on the bulb but not the socket they come from. Following the jumpers from any
	bulb must reach a feed of the same string. A trace with a hidden part needs circuit evidence of its own beside it:
	an owner's post, a stated observation or a measured crossing. An opening read as empty before the string's wires
	went in may stand beside that, never in its place, and has to be a reading the named view holds.

	A reading ties a bulb to a socket (or an empty opening) in a photograph: the picture is fitted by a homography
	through its other readings and controls, and the reading must land within the seed's limit of that bulb and nearer
	to it than to any other. Every bulb needs a socket seen at its place, or a statement of what else identifies it; an
	empty opening shows no fitment. An opening read as vacant beside fitted neighbours must be no bulb's place.
	"""
	positions = GI_POSITIONS if positions is None else positions
	seed = _traces_seed() if seed is None else seed
	placed = {f"gi.string-{address + 1}.emitter.{number}": xy for address, bulbs in positions.items() for number, xy in bulbs.items()}
	string_of = lambda placement: placement.split(".emitter.")[0]
	rom_wires = rom_gi_wires()
	if set(seed["strings"]) != {string_of(key) for key in placed} or any(rom_wires.get(name) != wires for name, wires in seed["strings"].items()):
		raise RuntimeError("Dracula G.I. feed colours are not the ones the ROM's G.I. test names")
	traces = {trace["placement"]: trace for trace in seed["traces"]}
	if len(traces) != len(seed["traces"]) or set(traces) != set(placed):
		raise RuntimeError("Dracula G.I. bulbs and their wiring traces do not match one to one")
	shown = {(name, item["placement"]): item["shows"] for name, view in seed["views"].items() for item in view["reads"]}
	crossings = {crossing["placement"]: crossing["view"] for crossing in seed["crossings"]}
	for placement, trace in traces.items():
		if trace["basis"] in ("feed", "circuit"):
			if trace["wires"] != seed["strings"][string_of(placement)]:
				raise RuntimeError(f"Dracula G.I. bulb {placement} is fed by another string's wires")
		elif trace["basis"] not in ("jumper", "hidden join"):
			raise RuntimeError(f"Dracula G.I. trace {placement} has no known basis")
		beside = trace.get("corroborated_by", [])
		if any(not item.get(key, True) for item in beside for key in ("posts", "says", "observation")) or any("posts" in item and "says" not in item for item in beside):
			raise RuntimeError(f"Dracula G.I. trace {placement} has empty corroboration")
		for item in beside:
			if "view" in item and shown.get((item["view"], placement)) != item["shows"]:
				raise RuntimeError(f"Dracula G.I. trace {placement} leans on a reading its view does not hold")
			if "crossing" in item and crossings.get(placement) != item["crossing"]:
				raise RuntimeError(f"Dracula G.I. trace {placement} leans on a crossing that is not its own")
		circuit = [item for item in beside if {"posts", "observation", "crossing"} & set(item)]
		if (trace["basis"] == "hidden join" or trace.get("joint_hidden")) and not circuit:
			raise RuntimeError(f"Dracula G.I. trace {placement} has a hidden join and no circuit evidence beside it")
		if trace["basis"] == "circuit" and not any("posts" in item for item in beside):
			raise RuntimeError(f"Dracula G.I. trace {placement} names no post for its circuit")
		seen, at = {placement}, placement
		while traces[at]["basis"] not in ("feed", "circuit"):
			at = traces[at]["from"]
			if at in seen or at not in traces or string_of(at) != string_of(placement):
				raise RuntimeError(f"Dracula G.I. trace {placement} does not reach a feed of its own string")
			seen.add(at)
	fitted: set[str] = set()
	offsets: dict[str, float] = {}
	vacant: dict[str, float] = {}
	width, height = seed["scan"]["width"], seed["scan"]["height"]
	for name, view in seed["views"].items():
		pairs = [(item["pixel"], placed[item["placement"]]) for item in view["reads"]]
		pairs += [(item["pixel"], (item["scan"][0] / width, item["scan"][1] / height)) for item in view["controls"]]
		for index, item in enumerate(view["reads"]):
			placement = item["placement"]
			point = photo_fit.apply(photo_fit.fit(pairs[:index] + pairs[index + 1:]), item["pixel"])
			offset = photo_fit.distance(point, placed[placement])
			if offset > seed["limit"] or min(placed, key=lambda other: photo_fit.distance(point, placed[other])) != placement:
				raise RuntimeError(f"Dracula G.I. reading of {placement} in {name} is not at that bulb")
			if item["shows"] == "empty":
				if seed["strings"][string_of(placement)][0] != view.get("lacks"):
					raise RuntimeError(f"Dracula G.I. opening of {placement} is empty in {name} though its string is fitted")
			elif item["shows"] == "socket":
				fitted.add(placement)
			else:
				raise RuntimeError(f"Dracula G.I. reading of {placement} in {name} shows nothing known")
			offsets[f"{name}: {placement}"] = round(offset, 4)
		for item in view.get("vacant", []):
			opening = (item["scan"][0] / width, item["scan"][1] / height)
			point = photo_fit.apply(photo_fit.fit(pairs), item["pixel"])
			offset = photo_fit.distance(point, opening)
			if offset > seed["limit"] or min(photo_fit.distance(point, xy) for xy in placed.values()) <= offset:
				raise RuntimeError(f"Dracula G.I. opening read as vacant in {name} is not at its place")
			if min(photo_fit.distance(opening, xy) for xy in placed.values()) < 0.01:
				raise RuntimeError(f"Dracula G.I. bulb placed over an opening read as vacant in {name}")
			vacant[name] = round(offset, 4)
	for crossing in seed["crossings"]:
		view = seed["views"][crossing["view"]]
		pairs = [(placed[item["placement"]], item["pixel"]) for item in view["reads"]]
		pairs += [((item["scan"][0] / width, item["scan"][1] / height), item["pixel"]) for item in view["controls"]]
		to_pixel = photo_fit.fit(pairs)
		pixels = {placement: photo_fit.apply(to_pixel, xy) for placement, xy in placed.items()}
		ends = [pixels[key][1] for key in (crossing["placement"], crossing["reaches"]) if key in pixels]
		_check_crossing(crossing, traces.get(crossing["placement"]), pixels, ends)
	unread = sorted(placement for placement, trace in traces.items() if placement not in fitted and not trace.get("identified_by"))
	if unread:
		raise RuntimeError(f"Dracula G.I. traces tied to no socket in a photograph: {unread}")
	return {
		"seed": TRACES_SEED_RELATIVE,
		"bases": {placement: trace["basis"] + (", joint hidden" if trace.get("joint_hidden") else "") for placement, trace in traces.items()},
		"largest_offset": max(offsets.values()),
		"readings": len(offsets),
		"identified_otherwise": {placement: trace["identified_by"] for placement, trace in traces.items() if trace.get("identified_by")},
		"vacant_opening_offsets": vacant,
	}


# The flashers whose playfield bulb shines through a round opening of its own.
FLASHER_HOLE_PLACEMENTS = {
	"device.3-bank-house-flasher.emitter.1": SOLENOID_POSITIONS[19][0],
	"device.3-bank-house-flasher.emitter.2": SOLENOID_POSITIONS[19][1],
	"device.t-l-corner-mina-flasher.emitter.1": SOLENOID_POSITIONS[20][0],
	"device.castle-helsing-flasher.emitter.1": SOLENOID_POSITIONS[21][0],
	"device.castle-helsing-flasher.emitter.2": SOLENOID_POSITIONS[21][1],
	"device.asylum-renfield-flasher.emitter": SOLENOID_POSITIONS[24][0],
}


def _gi_placements(address: int) -> dict[str, Any]:
	"""One placement per bulb: the retained table's light, checked against the bare playfield's openings."""
	drilled = {hole["placement"] for hole in _holes_seed()["gi_holes"]}
	placements = []
	for number, (x, y) in GI_POSITIONS[address].items():
		placement_id = f"gi.string-{address + 1}.emitter.{number}"
		refs = (VPX_TABLE_SOURCE, *((HOLES_SOURCE,) if placement_id in drilled else ()), PLAYFIELD_SOURCE, TRACES_SOURCE)
		placements.append({"id": placement_id, "role": "emitter", "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs)})
	return {"status": "validated", "placements": placements}


def gi_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address, (label, printed, pf_conn, bb_conn, transistor, pf_drive, bb_drive, bulb) in GI_STRINGS.items():
		identifier = f"gi.string-{address + 1}"
		notes = (
			f"Printed general-illumination string {address + 1:02d} ({printed}); printed bulb type {bulb}. The 3-8 table prints the "
			"return pins under Voltage Connections and the 6.8 VAC pins under Drive Connections; the power driver board's "
			"connector list (3-36) names them, and the triac switches the return."
		)
		control_connection = f"{pf_conn} (pf), {bb_conn} (bb)" if pf_conn else f"{bb_conn} (bb)"
		power_connection = f"{pf_drive} (pf), {bb_drive} (bb)" if pf_drive else f"{bb_drive} (bb)"
		if address in GI_CABINET_CONNECTIONS:
			cabinet_control, cabinet_power = GI_CABINET_CONNECTIONS[address]
			power_connection += f", {cabinet_power} (cab)"
			control_connection += f", {cabinet_control} (cab)"
		wiring: dict[str, Any] = {
			"board": "WPC power driver board",
			"driver_transistor": transistor,
			"power_connection": power_connection,
			"control_connection": control_connection,
		}
		extra: dict[str, Any] = {
			"aliases": [
				{"namespace": "pinmame.gi", "value": str(address)},
				{"namespace": "manual.address", "value": f"{address + 1:02d}"},
			],
			"wiring": wiring,
		}
		physical: dict[str, Any] = {}
		refs: tuple[str, ...] = (MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE, RUNTIME_GI_SOURCE)
		if address in GI_AREAS:
			area, rom_name, manual_name, feed = GI_AREAS[address]
			physical["quantity"] = len(GI_POSITIONS[address])
			physical["location"] = area
			notes += (
				f" Playfield bulbs: {len(GI_POSITIONS[address])}, at the {area}. The ROM's own G.I. test (T.6) names the "
				f"circuit '{rom_name}'. {feed} The manual's name '{manual_name}' "
				+ ("fits this area" if address == 1 else "does not fit this area")
				+ ", and the retained script assigns its light collections to strings by those names (GI 0 to GIBOT, 1 to "
				"GITOP, 2 to GIMID), so that table dims some of the wrong bulbs; the wire colours the "
				"ROM's test names, found on the photographed harness, decide which bulbs this string has. The quantity "
				"counts the playfield bulbs; the string also feeds backbox bulbs whose number no source prints."
			)
			extra["spatial"] = _gi_placements(address)
			refs += (PLAYFIELD_SOURCE, TRACES_SOURCE)
		else:
			notes += (
				" No playfield voltage or drive connection is printed for this circuit; the ROM's own G.I. test (T.6) "
				f"names it '{address + 1},Insert', and the retained script's "
				"GIUpdate2 drives a single non-playfield bulb (gibg4 for address 3, gibg5 for address 4) rather than "
				"a playfield collection."
			)
			if address == 4:
				notes += (
					" It also lights the coin door through J119 (J119-1 white-violet 6.8 VAC, J119-3 violet return), the only "
					"cabinet connection on the printed general-illumination wiring. The coin door assembly (2-40, item 36) has two "
					"or three lamps, with the two- or three-chute door; the table's one light for this string only agrees that "
					"it is not on the playfield."
				)
			extra["roles"] = ["cabinet.insert-panel"]
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
		physical["notes"] = notes
		extra["physical"] = physical
		items.append(_device(identifier, label, "gi", "pinmame.output.gi", address, "used", refs, **extra))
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
	def mechanism(
		identifier: str,
		label: str,
		kind: str,
		actuators: list[str],
		sensors: list[str],
		behavior: str,
		*refs: str,
	) -> dict[str, Any]:
		return {
			"id": identifier,
			"label": label,
			"kind": kind,
			"actuators": actuators,
			"sensors": sensors,
			"behavior": behavior,
			"provenance": provenance(*refs),
		}

	return [
		mechanism(
			"mechanism.trough",
			"Four-ball trough",
			"kicker",
			[output_id("Trough"), output_id("Outhole")],
			["switch.matrix-41", "switch.matrix-42", "switch.matrix-43", "switch.matrix-44", "switch.matrix-48"],
			"Four balls rest on trough switches 41-44 (Trough 1-4 Ball), Trough 1 (41) nearest the eject end. "
			"Solenoid 16 (Trough) ejects the ball resting on 41 to the shooter lane; the outhole (switch 48) feeds "
			"drained balls into the trough via solenoid 15 (Outhole). The retained script's SolRelease callback "
			"drives this directly; none of these five switches is a printed opto (column 4's inverted-switch mask "
			"row is 0x00).",
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE,
		),
		mechanism(
			"mechanism.castle-lock",
			"Castle Lock lane and release post",
			"gate",
			[output_id("Castle Release Post")],
			["switch.matrix-53", "switch.matrix-54", "switch.matrix-57"],
			"A three-position lock lane behind the Left Ramp diverter queues balls on opto switches 57 (Castle "
			"Lock 3, entry), 54 (Castle Lock 2), and 53 (Castle Lock 1, exit, nearest the release post). Solenoid "
			"35 (Castle Release Post, printed 'Dis. Castle Release Pst', driven through the Fliptronic II board's "
			"upper-left flipper power circuit, which this machine uses for it) retracts the post (clpost.isdropped=0) to release the queued "
			"ball at position 53 toward the shooter lane; the retained script's clpost_Timer sub restores the post "
			"280 ms later. All three lock switches are genuine opto interrupters (A-14315/A-14316) that pinned "
			"PinMAME's inverted-switch mask normalizes (column 5 = 0x7f, rows 3/4/7).",
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE,
		),
		mechanism(
			"mechanism.mist-magnet",
			"Mist Magnet ball-levitation carriage",
			"other",
			[output_id("Magnet"), output_id("Magnet's Motor")],
			["switch.matrix-81", "switch.matrix-82", "switch.matrix-83"],
			"A single magnet is mounted on a motor-driven carriage (solenoid 28, 'Magnet's Motor') that travels "
			"diagonally beneath the playfield between a right-side entry near the Right Gate and a left-side exit "
			"near the Left Gate. The retained script tracks the carriage's position purely in software as a 0-500 "
			"counter (MagnetPos), incremented or decremented while solenoid 28 is energized and reversing direction "
			"at each endpoint; it has no single resting coordinate. Two plain leaf limit switches confirm the "
			"carriage has reached an end of travel: switch 81 (Magnet Left, part 5647-12693-14) asserts near "
			"MagnetPos=500 (the left/exit end, feeding the Left Gate) and switch 83 (Magnet Right, same part) "
			"asserts near MagnetPos=0 (the right/entry end, feeding the Right Gate) -- neither is a printed opto. "
			"Switch 82 (Ball On Magnet) is the only genuine opto of the three (A-14315/A-14316): the retained "
			"script's MistTimer_Timer tests every ball's position against a fixed diagonal line equation "
			"representing the physical beam, independent of carriage position, and PinMAME's inverted-switch mask "
			"normalizes only this one address in column 8 (0x02). Solenoid 27 (Magnet) is the electromagnet coil "
			"itself, energized by SolMistMagnet to hold a captive ball on the carriage while it travels; the "
			"driver's own stMagnet ball-state case requires the magnet to be both energized and at the correct "
			"switch/position combination before releasing the ball toward the matching gate. The carriage rides "
			"a reversing screw below the playfield and carries, beside the coil, a light socket and bulb on a "
			"coiled cable (A-16266 Coil Magnet & Screw Assembly, printed 2-27): lamp 53 (Magnet), which lights the "
			"row of thirteen small round inserts in the playfield's mist art from below as it travels, so the "
			"light moves with the captive ball. In the retained script the carriage runs from raw (850, 864) at "
			"MagnetPos 0 to (111, 1189.16) at 500 (SetMagnetPosition), and the beam line switch 82 tests runs "
			"from (126, 1220) to (870, 885); the 2-46 switch drawing puts 83 at the right end of the path, 81 "
			"beside its left end, and ends 82's leader at the beam's left end.",
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE,
		),
		mechanism(
			"mechanism.mist-gates",
			"Left and Right Mist Magnet entry gates",
			"gate",
			[output_id("Left Gate Actuator"), output_id("Right Gate")],
			["switch.matrix-52"],
			"One-way gates admit a ball onto the Mist Magnet carriage from either side. Solenoid 34 (Right Gate, "
			"printed 'Right Gate', driven through the Fliptronic II board's upper-right flipper hold circuit) opens "
			"a gate near the top-right loop (RGate.open, plus dropping RGateWall) so a ball can fall onto the "
			"carriage from the right; solenoid 36 (Left Gate Actuator, printed 'Left Ball Gate Actuator') opens a "
			"gate near the Magnet Left Pocket opto (switch 52, LGate.open, plus dropping Wall_LO) admitting a ball "
			"from the left. The driver's own ball-state chain confirms both paths lead to stMagnet.",
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE,
		),
		mechanism(
			"mechanism.right-ramp",
			"Moving Right Ramp / Coffin Ramp section",
			"diverter",
			[output_id("Right Ramp Down"), output_id("Right Ramp Up")],
			["switch.matrix-77"],
			"A section of the Right Ramp raises and lowers to route the ball either up the ramp or over a hump "
			"toward the Coffin Popper. Solenoid 14 (Right Ramp Up) raises it and sets the retained script's "
			"Controller.Switch(77) True; solenoid 4 (Right Ramp Down) lowers it and clears the same public switch. "
			"The Switch Locations parts list prints a real part number for switch 77 (5647-12693-36), but the "
			"retained script sets its public state directly from the solenoid commands rather than reading a "
			"discrete sensor -- an implementation simplification, not a source disagreement.",
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE,
		),
		mechanism(
			"mechanism.shooter-ramp",
			"Shooter Ramp entry diverter",
			"diverter",
			[output_id("Shooter Ramp Entry")],
			[],
			"A small flap near the auto-plunger lane diverts the auto-launched ball either up a habitrail loop "
			"(solenoid 8 energized) or lets it fall through toward the Left Loop (solenoid 8 off), per the driver's "
			"stBallLane ball-state case. No discrete switch reports this flap's position.",
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE,
		),
		mechanism(
			"mechanism.top-diverter",
			"Up/Down Post Diverter",
			"diverter",
			[output_id("Up/Down Post Diverter")],
			["switch.matrix-73"],
			"A spring-loaded post near the top of the playfield (printed 'Up/Dn Post Diverter', solenoid 33, driven "
			"through the Fliptronic II board's upper-right flipper power circuit) toggles the ball between two "
			"orbit/ramp paths. Left Ramp Entry (opto switch 73) senses a ball entering the diverted path.",
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE,
		),
		mechanism(
			"mechanism.drop-target",
			"Single Left Drop Target",
			"drop_target_bank",
			[output_id("L. Drop Target Reset")],
			["switch.matrix-15", "switch.matrix-16"],
			"A single drop target (not a bank) near the top-left lanes. Hitting it drops the target (switch 15, "
			"L. Drop Target) and reveals a rollover behind it (switch 16, L. Drop Score) that scores the ball's "
			"passage. Solenoid 25 (L. Drop Target Reset) raises it again after a delay via the retained script's "
			"SolDTUp callback. This corrects an earlier candidate note that described a '3-bank drop target' at "
			"this address; the retained script instantiates exactly one DropTarget object (`DT15`) for switch 15, "
			"and the genuine 3-bank standup-target arrays are the unrelated Left 3-bank (66/67/68) and Middle "
			"3-bank (86/87/88) banks.",
			MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE,
		),
	]


def relationships() -> list[dict[str, Any]]:
	return [
		{
			"id": "relationship.trough-eject",
			"kind": "pulse",
			"source": output_id("Trough"),
			"destination": "switch.matrix-41",
			"provenance": provenance(VPX_SCRIPT_SOURCE, MANUAL_SOURCE),
		},
	]


def conflicts() -> list[dict[str, Any]]:
	return [
		{
			"id": "conflict.upper-flipper-circuit-side-naming",
			"path": "outputs[binding.device=33,34,35,36]",
			"description": (
				"Solenoids 33-36 are wired through the Fliptronic II board's upper-flipper power/hold "
				"driver-transistor pairs, which this machine, having no physical upper flippers, uses for other "
				"devices. Pinned PinMAME's own src/wpc/core.h macros name CORE_FIRSTUFLIPSOL(33)/34 as "
				"sURFlipPow/sURFlip -- the upper-RIGHT circuit -- and 35/36 as sULFlipPow/sULFlip -- the "
				"upper-LEFT circuit. This manual's own printed Solenoid/Flasher Table (page 120, printed 3-8) "
				"pairs the addresses with the circuits the opposite way round: 'Up Lt. F. Power/Hold' (J907-2/"
				"J907-1, Q1/Q5, J902-3/J902-1) at 33/34 and 'Up Rt. F. Power/Hold' (J907-5/J907-4, Q2/Q7, "
				"J902-6/J902-4) at 35/36. Its own Fliptronic II Flipper Circuits page (page 130, printed 3-18) "
				"agrees with the table's side labels for those pins, J902-3/J902-1 driving the upper-left flipper "
				"position and J902-6/J902-4 the upper-right, but names no solenoid number. Neither the device "
				"functions (Up/Down Post Diverter, Right Gate, Castle Release Post, Left Gate Actuator) nor their "
				"public addresses are in doubt on any source: the manual's function column, PinMAME's drac.c "
				"(sTopDiverter 33, sRGate 34, sCastleRelease 35, sLGate 36) and the retained script's "
				"SolCallback(33..36) bindings agree. Only which driver pair, pin and wire underlies each address "
				"disagrees, and the board settles that: Twilight Zone's known-working script drives its "
				"upper-right flipper from public 33/34 and its manual wires that flipper on Q2/Q7 (J902-6/"
				"J902-4), and the solenoid tables of twelve other Fliptronic II and WPC-95 machines in this repository "
				"put 33/34 on J902-6/J902-4 and 35/36 on J902-3/J902-1, as PinMAME's names do, with transistors "
				"Q2/Q7 and Q1/Q5 except The Shadow's main table, which prints Q2 and Q7 beside J902-3 and J902-1 on "
				"its 35/36 rows while its own flipper rows print Q1 and Q5 for those pins. This manual's 3-8 table is the "
				"outlier. Resolution path: already settled by that cross-machine evidence; a photograph or "
				"continuity check of a production Dracula harness at J902 would confirm the pin each device's "
				"wire lands on."
			),
			"status": "ignored",
			"rationale": (
				"A naming and board-designator disagreement, not a conflict (runbook, What is not a conflict): "
				"PinMAME's macro names and the manual's printed table differ only on which upper-flipper side, "
				"driver transistor pair, pin and wire each address uses, while the manual's function column, "
				"PinMAME's drac.c and the retained script agree on every device and its public address, so nothing "
				"a recreation consumes is in doubt. Structured wiring follows the circuit agreeing independent "
				"sources give each address, with this machine's own pin and wire colour for that circuit; the "
				"excerpt keeps the printed rows literally and each device note states both readings."
			),
			"source_refs": [MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, FLIPTRONIC_CIRCUITS_SOURCE],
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
			"id": "williams.bram-stoker-s-dracula.1993",
			"name": "Bram Stoker's Dracula",
			"manufacturer": "Williams",
			"year": 1993,
			"kind": "physical_pinball",
			"ipdb_id": 3072,
			"opdb_id": "G41do-MP3Py",
		},
		"coverage": {
			"status": "author_ready",
			"missing": [],
			"dimensions": {
				"catalog_identity": "validated",
				"address_enumeration": "validated",
				"semantic_naming": "validated",
				"physical_wiring": "validated",
				"mechanisms": "validated",
				"variant_coverage": "validated",
				"recreation_knowledge": "validated",
				"spatial_placement": "validated",
			},
		},
		"controller": {
			"platform": "pinmame.wpc-fliptronic",
			"hardware_generation": "0x8",
			"inversion_applied_by_emulator": True,
		},
		"drivers": drivers(),
		"inputs": input_devices(),
		"outputs": solenoid_outputs() + lamp_outputs() + gi_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": source_records(),
		"knowledge": {"path": "knowledge/williams/dracula.md", "status": "complete"},
		"conflicts": conflicts(),
	}
	identifiers = [device["id"] for device in definition["inputs"] + definition["outputs"]]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"Dracula device identifiers are not unique: {duplicates}")
	drawing_callouts.apply_to_definition(definition, _callout_seed(), CALLOUT_SOURCE)
	unvalidated = sorted(
		placement["id"]
		for collection in ("inputs", "outputs", "displays")
		for device in definition[collection]
		for placement in (device.get("spatial") or {}).get("placements") or []
		if placement["provenance"]["status"] != "validated"
	)
	if unvalidated:
		raise RuntimeError(f"Dracula placements the factory drawings do not confirm: {unvalidated}")
	gi_hole_offsets()
	gi_traces()
	return definition


def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	"""Summarize every spatial disposition so the promotion decision is auditable."""
	located_inputs: list[int] = []
	not_applicable_inputs: dict[str, list[int]] = {}
	for device in definition["inputs"]:
		address = int(device["binding"]["device"])
		spatial = device["spatial"]
		if spatial["status"] == "not_applicable":
			not_applicable_inputs.setdefault(spatial["reason"], []).append(address)
		else:
			located_inputs.append(address)
	located_outputs: list[dict[str, Any]] = []
	not_applicable_outputs: dict[str, list[dict[str, Any]]] = {}
	no_spatial_outputs: list[dict[str, Any]] = []
	placement_count = 0
	for device in definition["outputs"]:
		binding = {"group": device["binding"]["group"], "address": int(device["binding"]["device"])}
		spatial = device.get("spatial")
		if spatial is None:
			no_spatial_outputs.append(binding)
		elif spatial["status"] == "not_applicable":
			not_applicable_outputs.setdefault(spatial["reason"], []).append(binding)
		else:
			placement_count += len(spatial["placements"])
			located_outputs.append(binding)
	for device in definition["inputs"]:
		if device["spatial"]["status"] != "not_applicable":
			placement_count += len(device["spatial"]["placements"])
	seed = _callout_seed()
	holes = _holes_seed()
	placements = drawing_callouts.placements_of(definition)
	decisions = drawing_callouts.evaluate(seed, placements, seed.get("limit", drawing_callouts.LIMIT))
	return {
		"format": "pinmame-spatial-audit",
		"version": 1,
		"machine_id": definition["machine"]["id"],
		"status": "validated",
		"blockers": [],
		"coordinate_convention": {
			"space": "playfield",
			"source_bounds": {"left": 0.0, "top": 0.0, "right": 952.941, "bottom": 2117.647},
			"x": "x/952.941; 0=left, 1=right",
			"y": "y/2117.647; 0=rear/backglass, 1=apron/player",
		},
		"extraction": {
			"fail_closed": True,
			"file_count": EXTRACTION_FILE_COUNT,
			"manifest_algorithm": "Canonical JSON containing format/version and every extracted file as sorted relative POSIX path, byte size, and SHA-256.",
			"manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			"manifest_uri": "external:pinmame-vpx-sources/williams/bram-stokers-dracula-1993/extracted-vpxtool.manifest.json",
			"source_ref": VPX_EXTRACTION_SOURCE,
			"total_bytes": EXTRACTION_TOTAL_BYTES,
			"vpxtool_version": "vpxtool git:v0.33.3",
		},
		"source_hashes": {
			"callout_seed_sha256": _file_sha256(CALLOUT_SEED_PATH),
			"embedded_script_sha256": SCRIPT_SHA256,
			"manual_sha256": MANUAL_SHA256,
			"physical_photo_manifest_sha256": PHYSICAL_EVIDENCE_MANIFEST_SHA256,
			"gi_traces_seed_sha256": _file_sha256(TRACES_SEED_PATH),
			"playfield_holes_seed_sha256": _file_sha256(HOLES_SEED_PATH),
			"playfield_photo_manifest_sha256": PLAYFIELD_EVIDENCE_MANIFEST_SHA256,
			"runtime_gi_test_sha256": _file_sha256(ROOT / RUNTIME_GI_PATH),
			"table_sha256": TABLE_SHA256,
		},
		"placement_count": placement_count,
		"resolved_input_addresses": sorted(located_inputs),
		"resolved_output_bindings": sorted(located_outputs, key=lambda item: (item["group"], item["address"])),
		"not_applicable_inputs": {reason: sorted(addresses) for reason, addresses in sorted(not_applicable_inputs.items())},
		"not_applicable_outputs": {
			reason: sorted(bindings, key=lambda item: (item["group"], item["address"]))
			for reason, bindings in sorted(not_applicable_outputs.items())
		},
		"no_spatial_key_outputs": sorted(no_spatial_outputs, key=lambda item: (item["group"], item["address"])),
		"projections": [
			{"group": "pinmame.input.switch", "address": address, "reason": reason}
			for address, reason in sorted(SWITCH_PROJECTIONS.items())
		]
		+ [
			{"group": "pinmame.output.solenoid", "address": 27, "reason": "Projected onto the Mist Magnet carriage track: the area centroid of the retained table's Trigger.Magnet zone along it (the coil rides on the carrier)."},
			{"group": "pinmame.output.solenoid", "address": 28, "reason": "Projected onto the Mist Magnet carriage track: the area centroid of the retained table's Trigger.Magnet zone along it (the motor drives the carrier along its screw)."},
			{"group": "pinmame.output.lamp", "address": 53, "reason": "Projected onto ml7, the middle of the thirteen fixed lights the retained table places under the row of inserts the carrier's bulb lights."},
		],
		"mist_magnet_switches": [
			{"group": "pinmame.input.switch", "address": address, "reason": reason}
			for address, reason in sorted(MAGNET_SWITCH_GEOMETRY.items())
		],
		"drawing_callout_check": drawing_callouts.summary(seed, decisions, CALLOUT_SEED_RELATIVE, _file_sha256(CALLOUT_SEED_PATH)),
		"excluded_checks": seed["excluded_checks"],
		"general_illumination": {
			"strings": {str(address): [f"gi.string-{address + 1}.emitter.{number}" for number in bulbs] for address, bulbs in GI_POSITIONS.items()},
			"wiring_traces": gi_traces(),
			"playfield_openings": {
				"seed": HOLES_SEED_RELATIVE,
				"limit": holes["limit"],
				"offsets": gi_hole_offsets(),
				"other_socket_size_holes": holes["other_socket_size_holes"],
				"not_drilled": holes["not_drilled"],
				"jet_bumper_bulbs": GI_BUMPER_BULBS,
			},
		},
		"drawing_measurements": [
			{
				"placement": placement_id,
				"page": item["page"],
				"label": item["label"],
				"pixel": item["pixel"],
				"point": item["point"],
				"normalized": list(placements[placement_id]),
				"corroboration": "photos",
			}
			for placement_id, item in sorted(seed["measurements"].items())
		],
		"visual_review_cache": {
			"root": "external:pinmame-manuals/rendered/williams.bram-stoker-s-dracula.1993/",
			"transcription": {
				"path": "external:pinmame-review-artifacts/dracula/manual-transcription.md",
				"sha256": MANUAL_TRANSCRIPTION_SHA256,
			},
		},
		"excluded_object_classes": [
			"Trigger.Magnet's stored centre, raw (390.29, 999.72), which lies outside the zone's own four-point band; "
			"the carriage projections use the band's area centroid instead",
			"Lights ml1-ml13, the table's stand-ins for the carrier's bulb, which the script steps from the carriage "
			"position and never binds to lamp 53; ml7 gives lamp 53's projection only",
		],
		"unresolved": [],
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	check = report["drawing_callout_check"]
	gi_offsets = [value for key, value in report["general_illumination"]["playfield_openings"]["offsets"].items() if key.startswith("gi.")]
	drilled, largest = len(gi_offsets), max(gi_offsets)
	traces = report["general_illumination"]["wiring_traces"]
	bases = list(traces["bases"].values())
	lines = [
		"# Bram Stoker's Dracula (Williams, 1993) spatial review",
		"",
		f"Status: {report['status']}. Every playfield switch, coil, flasher, lamp and GI address is placed, and "
		"every placement is validated; every other address carries a controlled `not_applicable` record. The "
		"machine record is `author_ready` at `machines/author-ready/williams/bram-stoker-s-dracula-1993.json`.",
		"",
		"The matching source is the retained known-working `Bram Stokers Dracula (Williams 1993) VPW 1.0.vpx` at "
		f"SHA-256 `{TABLE_SHA256}`. The retained `vpxtool git:v0.33.3` extraction produced the embedded script at "
		f"SHA-256 `{SCRIPT_SHA256}`; that embedded stream is the runtime and causality authority. Exact playfield "
		f"bounds are `{TABLE_BOUNDS}`, and every canonical coordinate is x/952.941 and y/2117.647 rounded to at "
		"most six fractional places.",
		"",
		"## Evidence decisions",
		"",
		"- The embedded VPW script is the runtime address and causality authority; the Williams operations manual "
		"is the physical inventory, quantity, polarity, wiring and location authority; pinned PinMAME owns controller "
		"topology; the retained table supplies geometry where the factory drawings confirm it.",
		"- Every table placement the factory location drawings can check was checked against them: the lamp "
		"drawing (printed 2-44), the solenoid/flasher drawing (printed 2-45) and the switch drawing (printed 2-46), "
		"with every callout transcribed by an independent reader working only from the page. A placement is "
		"validated only when its own callout lands within 0.07 normalized of it under both the page's control fit "
		"and its callout fit (tools/drawing_callouts.py). The curator refuses to build while any checked placement "
		"disagrees.",
		"- Each page's controls are the drawn playfield frame's top-left and top-right corners, which match the "
		"table bounds, and crisp mechanism features: the three jet bumper caps and both flipper pivots on 2-45 and "
		"2-46, and on 2-44, which draws only two jet-bumper rings and no flippers, those two rings and the four "
		"drain and return lane rollover slots (switches the lamp page does not check).",
		"- Lamp 53 (Magnet) is the bulb on the Mist Magnet carrier: the A-16266 Coil Magnet & Screw Assembly page "
		"(printed 2-27) fits a light socket and bulb beside the coil on the carrier, and the manual's game story says "
		"the light moves in unison with the magnet. It lights the row of thirteen small round inserts the carrier "
		"runs under, so it is projected onto ml7, the middle of the thirteen fixed lights the retained table places "
		"under those inserts. The retained table never reads lamp 53; it steps ml1-ml13 from the carriage position "
		"instead.",
		"- Solenoids 27 (Magnet) and 28 (Magnet's Motor) are projected onto the carriage track: the area centroid of "
		"the retained table's Trigger.Magnet zone, a thin band along the track. That zone's stored centre lies "
		"outside the band and is not used.",
		"- Switches 81, 82 and 83 are placed where they act on the Mist Magnet path, from the retained script's "
		"carriage track: 81 and 83 at the left and right ends of the carriage's travel, the ends the leaf switches "
		"detect, and 82 at the left end of the ball-on-magnet beam line, where the switch drawing ends its leader "
		"(0.002 normalized away). Earlier they shared one projected point between the two ends.",
		"- Switch 34 (Launch Ball) is the cabinet launch button, part A-15896-1 like lamp 87, printed below the "
		"playfield outline on the switch drawing and listed by PinMAME's drac.c among the cabinet switches; it takes "
		"a controlled `cabinet_or_service` record instead of the plunger projection it had.",
		"- Flasher 17 has three playfield bulbs on the 3-8 table and three callouts on the solenoid drawing: the "
		"top-right corner dome, which the retained table models as F17_Dome, and two domes on the coffin's head "
		"piece, which it does not model. Those two are drawing measurements: the drawing pixel is pinned in the "
		"callout seed and normalized through that page's control fit, rounded to three places; each lies inside the "
		"convex hull of the page's controls, and IPDB picture 12459 shows the two blue domes flanking a cross on "
		"the coffin. Each flasher's quantity counts its playfield and backbox bulbs, and only the playfield "
		"bulbs are placed.",
		"- Flasher 19 has a playfield bulb at each 3-bank. The solenoid drawing prints two callouts 19 there and the "
		"retained script drives a light at each, while the 3-8 table and the Williams tech chart count one #89. "
		"Photographs of a production playfield swap settle it: the bare playfield has a flasher-sized opening at both "
		"places, both are empty while only the lamp and G.I. harness is fitted, on the old playfield the left one carries "
		"a flasher socket with a Blk-Org lead running towards it (its joint is behind a clip), and the middle one holds a "
		"large replacement LED whose base is hidden. The bulb type is the factory table's. The quantity counts those two "
		"and House in the backbox.",
		"- Lamp 17 (Dracula Face) has two bulbs under one starburst insert. Three finished machines' undersides show both "
		"sockets; each picture is registered to the insert's outline, the moon insert's and the row of small inserts "
		"above, whose places come from the stripped underside through 25 G.I. openings, and each placement is the "
		"mean of the three. The bulbs lie inside the outline on every machine. The lamp drawing prints one callout 17, "
		"which checks where the shared insert is; both bulbs' centres are measured from the photographs.",
		"- Switches 61-65 (jets and slingshots) and 77 (Right Ramp Up) have no dedicated playfield trigger object; "
		"the retained script pulses their public state directly from the Bumper/Wall objects' Hit events or from "
		"solenoid commands, so they are documented projections onto the real mechanism object, and the switch "
		"drawing confirms each.",
		"- GI strings 0-2: which bulbs a string has comes from the machine's harness, not from a name. The ROM's G.I. "
		"test (T.6) pairs public 0, 1 and 2 with the brown, orange and yellow wires and their white-striped returns; the "
		"manual's 3-8 table prints the striped colour of each. The trace seed follows every playfield bulb back to a socket "
		f"where its string's heavy pair ends: {bases.count('feed') + bases.count('feed, joint hidden')} bulbs carry a "
		f"feed, {bases.count('jumper')} hang on a jumper that can be followed, {bases.count('hidden join')} on one "
		f"whose joint is hidden, each with what else puts it on that string, and {bases.count('circuit')}, the jet bumpers', "
		"on wires their owners name without the socket they come from. "
		f"{traces['readings']} socket and opening readings tie the traces to the bulbs' places (largest offset "
		f"{traces['largest_offset']}), and the curator refuses a bulb whose trace ends on another string. Brown feeds the "
		"rear and the right wall down to the middle, orange the left wall, both 3-banks and the jet bumpers, yellow the "
		"slingshots, lower lanes, lower side walls and the moon insert. Owners' reports of strings going dark agree. "
		"The manual's names (Lower, Upper, Center Playfield) do not fit that, and the retained table's GIUpdate2 "
		"follows the names, so its GIBOT, GITOP and GIMID collections are regrouped here. A bulb that changed string has "
		"a new placement number there; the old numbers are retired.",
		f"- GI bulb positions are the retained table's lights. {drilled} of its 38 are bulbs that stand within "
		f"{report['general_illumination']['playfield_openings']['limit']} normalized (largest offset {largest}) of a "
		"drilled opening that a script found on a flat scan of a bare factory playfield, each on its own opening. "
		"Two more shine through the middle 3-bank's slot and the moon insert, where the photographs show their "
		"sockets. The last one, at the rear right (0.726476, 0.074712), stands over an opening that is empty in "
		"photographs from below and above while the two sockets beside it are fitted and wired, so it is no bulb and has no "
		"placement. Every other round opening of that size the script found on the scan, which is cut off below the "
		"flippers, is a flipper shaft or one of four slingshot holes, empty with the harness fitted. The three jet-bumper bulbs, which the table does not "
		"light, take their bumpers' centres, checked on the solenoid and switch drawings. GI string 3 feeds "
		"the backbox alone and string 4 the backbox and the coin door's two or three lamps through J119, so both take a controlled "
		"`cabinet_or_service` record.",
		"- Lamps 58 and 61-63 are on the playfield's back panel, the upright panel at the playfield's rear edge: "
		"the A-16399 Back Panel & Decal Assembly (printed 2-39) carries the 3-lamp PCB A-16337-1 (61-63) and the "
		"B-12224 single lamp assembly (58), and the lamp drawing draws all four only in that assembly's inset box "
		"above the playfield, which spans the drawn playfield's width. Each takes the retained table's script-bound "
		"light on the playfield's rear edge, the panel's plane; through the page's control fit the centre of each "
		"lamp's insert symbol in the inset lies within 0.023 in x of its light, in the same order. IPDB picture 12459 shows the panel's `SKILL S` "
		"lettering behind the ramps.",
		"- The 128x32 DMD is backbox hardware, so its spatial record is a controlled `not_applicable` with both "
		"PinMAME core and manual provenance.",
		"",
		"## Drawing callout check",
		"",
		f"Seed `{check['seed']}` (SHA-256 `{check['seed_sha256']}`); {check['checked']} placements checked, "
		f"{check['validated']} validated.",
		"",
	]
	for key, page in sorted(check["pages"].items()):
		lines.append(
			f"- {key}: {page['controls']} controls (RMS {page['control_rms']}, leave-one-out max "
			f"{page['control_loo_max']}), {page['callout_pairs']} callout pairs, {page['callout_fit_pairs']} in the "
			f"callout fit (leave-one-out max {page['callout_loo_max']})."
		)
	for placement_id, item in sorted(check["not_validated"].items()):
		lines.append(f"- Not validated: `{placement_id}` ({item})")
	lines += [
		"",
		"Excluded from the check, with the seed's reasons:",
		"",
	]
	for placement_id, reason in sorted(report["excluded_checks"].items()):
		lines.append(f"- `{placement_id}`: {reason}.")
	lines += [
		"",
		"## Drawing measurements",
		"",
	]
	for item in report["drawing_measurements"]:
		x, y = item["normalized"]
		lines.append(
			f"- `{item['placement']}`: callout {item['label']} on {item['page']}, pixel {item['pixel']} "
			f"({item['point']}), normalized ({x}, {y}); corroborated by the {item['corroboration']}."
		)
	lines += [
		"",
		"## Explicit projections",
		"",
	]
	for entry in report["projections"]:
		kind = {"pinmame.input.switch": "Switch", "pinmame.output.solenoid": "Solenoid", "pinmame.output.lamp": "Lamp"}[entry["group"]]
		lines.append(f"- {kind} {entry['address']}: {entry['reason']}")
	lines += [
		"",
		"## Mist Magnet switches",
		"",
	]
	for entry in report["mist_magnet_switches"]:
		lines.append(f"- Switch {entry['address']}: {entry['reason']}")
	lines += [
		"",
		"## Counts",
		"",
		f"- Placements: {report['placement_count']}",
		f"- Located input addresses: {len(report['resolved_input_addresses'])}",
		f"- Located output bindings: {len(report['resolved_output_bindings'])}",
		f"- Outputs with no spatial key at all: {len(report['no_spatial_key_outputs'])}",
	]
	for reason, addresses in report["not_applicable_inputs"].items():
		lines.append(f"- Inputs with a controlled `{reason}` record: {len(addresses)}")
	for reason, bindings in report["not_applicable_outputs"].items():
		lines.append(f"- Outputs with a controlled `{reason}` record: {len(bindings)}")
	lines += [
		"",
		"## Promotion decision",
		"",
		"Every placement is validated and the deterministic curator reproduces the canonical artifact and its "
		"pinned seed byte-for-byte. The former blocker, lamp 53, is settled by the manual's magnet assembly page and "
		"game story, which put the bulb on the moving Mist Magnet carrier, and it takes a documented projection onto "
		"the row of inserts it lights. The last one, flasher 19's playfield bulb count, is settled at two by the "
		"photographs of a production playfield swap. `conflict.upper-flipper-circuit-side-naming` stays recorded as "
		"ignored: it is a wiring detail that cannot change a recreation. Nothing authoring-relevant is open, so the "
		"record is `author_ready`.",
		"",
		"## Retained evidence",
		"",
		f"- Extraction manifest `{report['extraction']['manifest_uri']}`, SHA-256 `{EXTRACTION_MANIFEST_SHA256}`, "
		f"{EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes.",
		f"- Human transcription of every printed table read from the rendered manual pages, SHA-256 "
		f"`{MANUAL_TRANSCRIPTION_SHA256}`.",
		f"- Callout-check reads, controls, corrections, overlays and generators: "
		f"`external:pinmame-review-artifacts/{check['retained_artifacts']['directory']}`, manifest SHA-256 "
		f"`{check['retained_artifacts']['manifest_sha256']}`.",
		f"- Physical photographs and an owner's page: `external:pinmame-review-artifacts/{PHYSICAL_EVIDENCE_DIRECTORY}`, manifest SHA-256 "
		f"`{PHYSICAL_EVIDENCE_MANIFEST_SHA256}`.",
		f"- Production playfield photographs and owners' posts: `external:pinmame-review-artifacts/{PLAYFIELD_EVIDENCE_DIRECTORY}`, "
		f"manifest SHA-256 `{PLAYFIELD_EVIDENCE_MANIFEST_SHA256}`.",
		f"- Bare-playfield scan and its opening list: `external:pinmame-review-artifacts/dracula/playfield-scan`, manifest SHA-256 "
		f"`{_holes_seed()['manifest_sha256']}`.",
		"",
	]
	return "\n".join(lines)


def generate(root: Path = ROOT) -> Path:
	definition = build()
	write_json(root / DEFINITION_PATH.relative_to(ROOT), definition)
	write_json(root / SEED_PATH.relative_to(ROOT), definition)
	report = build_spatial_report(definition)
	write_json(root / SPATIAL_REPORT_PATH.relative_to(ROOT), report)
	write_text(root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT), render_spatial_report(report))
	stale = root / STALE_PATH.relative_to(ROOT)
	if stale.exists():
		stale.unlink()
	return root / DEFINITION_PATH.relative_to(ROOT)


def check(root: Path = ROOT) -> None:
	definition_path = root / DEFINITION_PATH.relative_to(ROOT)
	seed_path = root / SEED_PATH.relative_to(ROOT)
	stale_path = root / STALE_PATH.relative_to(ROOT)
	if stale_path.exists():
		raise RuntimeError(f"Stale Dracula partial definition is still present: {stale_path}")
	if not definition_path.is_file():
		raise RuntimeError(f"Dracula definition is missing: {definition_path}")
	if not seed_path.is_file():
		raise RuntimeError(f"Dracula seed is missing: {seed_path}")
	definition = build()
	expected = canonical_bytes(definition)
	if definition_path.read_bytes() != expected:
		raise RuntimeError(f"Dracula definition drifted from its deterministic curator: {definition_path}")
	if seed_path.read_bytes() != expected:
		raise RuntimeError(f"Dracula seed is not byte-identical to the canonical definition: {seed_path}")
	report = build_spatial_report(definition)
	report_path = root / SPATIAL_REPORT_PATH.relative_to(ROOT)
	markdown_path = root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT)
	if not report_path.is_file() or report_path.read_bytes() != canonical_bytes(report):
		raise RuntimeError(f"Dracula spatial audit drifted from its deterministic curator: {report_path}")
	if not markdown_path.is_file() or markdown_path.read_text(encoding="utf-8") != render_spatial_report(report):
		raise RuntimeError(f"Dracula spatial review drifted from its deterministic curator: {markdown_path}")
	print("Dracula definition, seed, and spatial audit match the deterministic curator.")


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
		print(f"Dracula extraction manifest written: {write_extraction_manifest(source_root)}")
	elif args.verify_extraction:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		verify_extraction_manifest(source_root)
		print("Dracula retained extraction matches its pinned manifest identity.")
	elif args.check:
		check(ROOT)
	elif args.regenerate:
		print(f"Wrote {generate(ROOT)}")
	else:
		raise RuntimeError("No curator mode was selected")


if __name__ == "__main__":
	main()
