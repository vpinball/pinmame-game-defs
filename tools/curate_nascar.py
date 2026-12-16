"""Curate the physical Stern NASCAR (2005) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and reads two committed seeds, the placements (the retained table's object coordinates, rebuilt by
tools/nascar_spatial_seed.py) and the factory drawing callout check, so regeneration reproduces the canonical
artifact byte-for-byte without reading the external evidence roots. ``--check`` refuses drift, and ``--regenerate`` is
the only path that writes the definition, its knowledge note and its spatial report.
"""

from __future__ import annotations

import argparse
import hashlib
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

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text  # noqa: E402
import drawing_callouts  # noqa: E402


MACHINE_ID = "stern.nascar.2005"
PARTIAL_PATH = ROOT / "machines/partial/stern/nascar-2005.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/stern/nascar-2005.json"
KNOWLEDGE_PATH = ROOT / "knowledge/stern/nascar-2005.md"
KNOWLEDGE_SEED_PATH = ROOT / "tools/seeds/stern/nascar-2005.md"
SPATIAL_SEED_PATH = ROOT / "tools/seeds/stern/nascar-2005-spatial.json"
CALLOUT_SEED_PATH = ROOT / "tools/seeds/stern/nascar-2005-callouts.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/stern/nascar-2005.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/stern/nascar-2005.md"
RUNTIME_EVIDENCE_PATH = "evidence/runtime/whitestar/nascar-service-tests-and-gameplay.json"
RUNTIME_NAS301_PATH = "evidence/runtime/whitestar/nascar-nas301-lower-magnets.json"
RUNTIME_NAS400_PATH = "evidence/runtime/whitestar/nascar-nas400-lower-magnets.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_IPDB_SOURCE = "ipdb.5093.nascar-2005"
IDENTITY_OPDB_SOURCE = "opdb.g5ywx.nascar-2005"
MANUAL_SOURCE = "manual.stern.nascar.2005"
BULLETINS_SOURCE = "service-bulletins.stern.nascar.158-161"
VPX_TABLE_SOURCE = "vpx-table.nascar-zedonius-1-01"
VPX_SCRIPT_SOURCE = "vpx-script.nascar-zedonius-1-01"
VPX_EXTRACTION_SOURCE = "vpx-extraction.nascar-zedonius-1-01"
VPX_ANCESTRAL_SOURCE = "vpx-table.nascar-jpsalas-1-2-0"
VPX_CORPUS_SOURCE = "vpx-script.nascar-v1-17"
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.nascar.service-tests-and-gameplay"
RUNTIME_NAS301_SOURCE = "runtime.nascar.nas301-lower-magnets"
RUNTIME_NAS400_SOURCE = "runtime.nascar.nas400-lower-magnets"
ROM_SOURCE = "rom.stern.nascar.4-50"
ROM_NAS301_SOURCE = "rom.stern.nascar.3-01"
ROM_NAS400_SOURCE = "rom.stern.nascar.4-00"
CALLOUT_SOURCE = "drawing-callouts.nascar.2026-12-16"

RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "3b54fcbeacbb01cc2ea80ed1113da709dc56b761f808c27c0214f9c84c06614f"
ROM_NAS301_SHA256 = "d2f6f6e37898315d97073e3a926ffb02fe656469c926b6d06921371cb5fd9e0b"
ROM_NAS400_SHA256 = "f30c57b522b3a2220d41d8970750ca2fca47e9e9701a97f36f0696b48abcf171"
# Retained harness run directory -> SHA-256 of its manifest.json (tools/nascar_runtime_evidence.py pins the same values).
RUN_MANIFESTS = {
	"nascar-stacking-opto": "cb57486c642446d37a491cd9ee8f025cd0b96db09c6668666d6ee1a273eb1b51",
	"nascar-stacking-opto-boot-active": "ae56aefc9c78eef29c96ae97296827a6d97cc0b35b86af409421cb80b75abd9f",
	"nascar-gameplay": "da216991dba06812c8a28ff577a1a86f7ac65241e2776fd716a0a071a6c7a483",
	"nascar-single-coil-test": "6573ca088710ee1984792025cd285c1a933abf4192fd43637f4b028d3b1b4f11",
}
RUN_MANIFESTS_NAS301 = {
	"nas301-lower-magnets-gameplay": "883e836f26998ac902cb861a08560614b809df756ecf243d88ba2c9b9ea30257",
	"nas301-lower-magnets-coil-test": "659131b6323ab9a11f129a37867bf888edcf6792b50651b41a7f4b3e1619cc55",
}
RUN_MANIFESTS_NAS400 = {
	"nas400-lower-magnets-gameplay": "42a6b781c7e343f9f26cba05ac930f0b0d561ba975bc93f7868bdd0d581715b9",
	"nas400-lower-magnets-coil-test": "fa7a5ca73ea4f58e0e85b01cab8ae4bcc183c4d7fa93df47e7eecf1a913d82bf",
}

TABLE_NAME = "Nascar (Stern 2005) 1.01_PMDsurround 1.02.vpx"
TABLE_SHA256 = "1bb18772126a5a64fc5e67eaca9d33a09c465485323271ecbde9ac802d8d41d3"
SCRIPT_SHA256 = "e78c4ee663dcfaf65bf4324193f6178097a0b396402a5d394474b5bd7f3aad59"
ANCESTRAL_TABLE_NAME = "NASCAR (Stern 2005).vpx"
ANCESTRAL_TABLE_SHA256 = "506ea3e726e6692422fcfcb1924eaa78da1b9c228cfa64b7d83afbeba58c379d"
ANCESTRAL_SCRIPT_SHA256 = "db188c2430d92802c289639e93aafe73ffe3bb06f4201db6243a42b3f00e5ccc"
CORPUS_SCRIPT_SHA256 = "d045a0af94f029a49a95c0baf3f2bfcff3a7588ac32c2003bc9d00f93c1f8775"
VPX_CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"

MANUAL_NAME = "Nascar_Manual.pdf"
MANUAL_SHA256 = "fdde9eedbd684f972413c14e724dc39a96107e205c737bc68594561988fa8c30"
SB158_SHA256 = "44e2b531a0881b9c2f9bccb6ba614b216ca81f07ba7481b6c6f20e6adbfe4c4e"
SB159_SHA256 = "ab4ec53adaddda3e75a31e7748d4b407be6c5a208b8a5b3cc4a77d25a913d547"
SB160_SHA256 = "8e3aee032fcc4bd4243419d78d3d774924948a9e0edc64701618f068714efa26"
SB161_SHA256 = "a7cea0c21a4635110c951ffa5a32544252cedefda34372dbcaa651da40e9c776"

VPM_SEGA_SHA256 = "d6e508aac5163fc6d93155e630a1ef5e9c57c3ef3416ada8930dca046daf4924"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2180.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2180"

EXTRACTION_FILE_COUNT = 925
EXTRACTION_TOTAL_BYTES = 163275602
EXTRACTION_MANIFEST_SHA256 = "7d720108756dcfa5397e14680c4c61cbdfb443e2f8157450ba68e71499412376"
EXTRACTION_RELATIVE_PATH = Path("stern/nascar-2005/extracted-zedonius-1.01")
EXTRACTION_MANIFEST_RELATIVE_PATH = Path("stern/nascar-2005/extracted-zedonius-1.01.manifest.json")
WORLD_OBJ_RELATIVE_PATH = Path("stern/nascar-2005/export-zedonius-1.01-vpu/Nascar (Stern 2005) 1.01_PMDsurround 1.02.obj")
WORLD_OBJ_SHA256 = "751b57e7b646add77d62fc182391eead4b55a622819f7c0542d418d38060ddbb"

EXCERPT_ROOT = ROOT / f"evidence/excerpts/{MACHINE_ID}"
MANUALS_DIRECTORY = f"pinmame-manuals/by-machine/{MACHINE_ID}/stern"
IPDB_WAYBACK_URL = "https://web.archive.org/web/20250108054819id_/https://www.ipdb.org/machine.cgi?id=5093"
IPDB_CAPTURE_SHA256 = "868ff7e8e8750608f0788f19275d6af989b0d2c550dd6a97b014c6440c12e15f"
MANUAL_URL = "https://www.sternpinball.com/wp-content/uploads/2018/12/Nascar_Manual.pdf"
EXCERPT_CREDIT = "curator, read from the rendered page"
TEXT_CREDIT = "curator, transcribed from the rendered page and cross-checked against manual tables"

SWITCH_GROUP = "pinmame.input.switch"
DIP_GROUP = "pinmame.input.dip"
SOLENOID_GROUP = "pinmame.output.solenoid"
LAMP_GROUP = "pinmame.output.lamp"
GI_GROUP = "pinmame.output.gi"


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


# --- Drivers -----------------------------------------------------------------------------------------
DRIVER_IDS = (
	"nascar", "nascarl",
	"nas400", "nas400l",
	"nas352", "nas352l",
	"nas350", "nas350l",
	"nas340", "nas340l",
	"nas301", "nas301l",
)


def _driver_note(driver_id: str) -> str:
	base = (
		"segames.c builds every NASCAR driver from one init_nascar (INITGAME(nascar, GEN_WS, se_dmd128x32, "
		"SE_BOARDID_520_5068_01)), so controller routing, lamp columns, display and auxiliary board are identical; "
	)
	if driver_id == "nascar":
		return base + (
			"CPU 4.50 (nascpua.450) with display 4.00 and English sound set, the pinned parent driver both retained "
			"tables load (cGameName = \"nascar\") and all four harness runs booted."
		)
	if driver_id == "nascarl":
		return base + "CPU 4.50 with the Spanish display and sound set: a language revision on identical hardware."
	match = re.fullmatch(r"nas(\d)(\d\d)(l?)", driver_id)
	assert match is not None
	version = f"{match.group(1)}.{match.group(2)}"
	language = "Spanish" if match.group(3) == "l" else "English"
	extra = ""
	if version == "3.01":
		extra = " Service Bulletin #160 documents that V3.30 and earlier drove Coil #5 (Garage Release) harder before V3.40+ reduced its pulse strength; physical wiring and addresses are unchanged. Dedicated harness runs of nas301 confirm the identical lower-magnet Q25/Q26 firing order as nas400 and nascar 4.50."
	elif version == "3.40":
		extra = " First CPU release incorporating Service Bulletin #160's reduced Coil #5 (Garage Release) pulse strength."
	elif version == "4.00":
		extra = " Dedicated harness runs of nas400 confirm the identical lower-magnet Q25/Q26 firing order as nas301 and nascar 4.50."
	return base + f"CPU {version} with the {language} display and sound set: a firmware or language revision on identical hardware.{extra}"


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, printed name, mounting, part cell, switch type, availability, roles, pulse)
SWITCHES: dict[int, tuple[str, str, str, str, str, str, tuple[str, ...], bool]] = {
	1: ("Left Cabinet Button (UK Only)", "LT BUTTON (UK ONLY)", "Cabinet Side", "180-5160-00", "button", "optional", ("cabinet.uk-button-left",), False),
	2: ("4th Coin Slot", "4TH COIN SLOT", "Coin Door", "180-5204-00", "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT", "Coin Door", "Future Use", "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", "Coin Door", "180-5204-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", "Coin Door", "180-5204-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", "Coin Door", "180-5204-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT", "Coin Door", "Future Use", "other", "optional", ("cabinet.coin.fifth",), True),
	8: ("Right Cabinet Button (UK Only)", "RT BUTTON (UK ONLY)", "Cabinet Side", "180-5160-01", "button", "optional", ("cabinet.uk-button-right",), False),
	11: ("4-Ball Trough 1 (Left)", "4-BALL TROUGH #1 (LEFT)", "Below P/F", "180-5119-02", "microswitch", "used", ("ball.position",), False),
	12: ("4-Ball Trough 2", "4-BALL TROUGH #2", "Below P/F", "180-5119-02", "microswitch", "used", ("ball.position",), False),
	13: ("4-Ball Trough 3", "4-BALL TROUGH #3", "Below P/F", "180-5119-02", "microswitch", "used", ("ball.position",), False),
	14: ("4-Ball Trough VUK Opto", "4-BALL TROUGH VUK OPTO", "Below P/F", "See Sw. 14 Note", "opto", "used", ("ball.position",), False),
	15: ("4-Ball Stacking Opto", "4-BALL STACKING OPTO", "Below P/F", "See Sw. 15 Note", "opto", "used", ("ball.path",), False),
	16: ("Shooter Lane", "SHOOTER LANE", "Above P/F", "180-5200-00", "microswitch", "used", ("ball.position",), False),
	17: ("Top Drop Target", "TOP DROP TARGET (DOTS)", "Below P/F", "180-5158-00", "microswitch", "used", (), False),
	18: ("Middle Drop Target", "MIDDLE DROP TARGET (DOTS)", "Below P/F", "180-5158-00", "microswitch", "used", (), False),
	19: ("Bottom Drop Target", "BOTTOM DROP TARGET (DOTS)", "Below P/F", "180-5158-00", "microswitch", "used", (), False),
	20: ("Windmill Motor Opto", "WINDMILL MOTOR OPTO", "Above P/F", "See Sw. 20 Note", "opto", "used", ("position.limit",), False),
	21: ("Left Ramp Make Opto", "LEFT RAMP MAKE OPTO", "Backpanel", "See Sw. 21 Note", "opto", "used", ("ball.path",), True),
	23: ("Truck Ramp Kicker", "TRUCK RAMP KICKER", "Above P/F", "180-5057-00", "microswitch", "used", ("ball.position",), False),
	24: ("Right Ramp (To) Diverter", "RIGHT RAMP (TO) DIVERTER", "Above P/F", "180-5010-04", "microswitch", "used", ("ball.path",), True),
	25: ("Right Orbit", "RIGHT ORBIT", "Below P/F", "500-6227-02", "microswitch", "used", ("ball.path",), True),
	26: ("Left Orbit", "LEFT ORBIT", "Below P/F", "500-6227-02", "microswitch", "used", ("ball.path",), True),
	27: ("Pit Lock Middle", "PIT LOCK MIDDLE", "Below P/F", "180-5179-00", "microswitch", "used", ("ball.position",), False),
	28: ("Pit Lock Top", "PIT LOCK TOP", "Below P/F", "180-5178-00", "microswitch", "used", ("ball.position",), False),
	29: ("Midway Eject", "MIDWAY EJECT (DOTS)", "Below P/F", "180-5116-01", "microswitch", "used", ("ball.position",), False),
	30: ("Track Exit Popper", "TRACK EXIT POPPER (DOTS)", "Below P/F", "180-5116-01", "microswitch", "used", ("ball.position",), False),
	32: ("Pit Lock Bottom Opto", "PIT LOCK BOTTOM (OPTO)", "Above/Below", "See Sw. 32 Note", "opto", "used", ("ball.position",), False),
	33: ("Left Spinner", "LEFT SPINNER", "Above P/F", "180-5010-04", "microswitch", "used", (), True),
	34: ("Lower Accelerator Right Opto", "LOWER ACCELERATOR RIGHT (OPTO)", "Above P/F", "See Sw. 34 Note", "opto", "used", ("ball.path",), True),
	35: ("Lower Accelerator Middle Opto", "LOWER ACCELERATOR MID. (OPTO)", "Above P/F", "See Sw. 35 Note", "opto", "used", ("ball.path",), True),
	36: ("Test Car Standup (X2)", "TEST CAR STANDUP X2", "Below P/F", "515-5162-06", "leaf", "used", (), True),
	37: ("Lower Accelerator Left Opto", "LOWER ACCELERATOR LEFT (OPTO)", "Above/Below", "See Sw. 37 Note", "opto", "used", ("ball.path",), True),
	38: ("Captive Ball Standup", "CAPTIVE BALL STANDUP", "Below P/F", "500-5232-06", "leaf", "used", (), True),
	39: ("Car Mech Down", "CAR MECH DOWN", "Below P/F", "180-5201-00", "microswitch", "used", ("position.limit",), False),
	40: ("Test Car", "TEST CAR", "Below P/F", "180-5010-04", "microswitch", "used", (), True),
	42: ("Right Spinner", "RIGHT SPINNER", "Above P/F", "180-5010-04", "microswitch", "used", (), True),
	43: ("Right Standup", "RIGHT STANDUP", "Below P/F", "500-5857-06", "leaf", "used", (), True),
	44: ("Center Standup", "CENTER STANDUP", "Below P/F", "500-5857-06", "leaf", "used", (), True),
	45: ("Left Standup", "LEFT STANDUP", "Below P/F", "500-5857-06", "leaf", "used", (), True),
	47: ("Upper Accelerator Top Opto", "UPPER ACCELERATOR TOP (OPTO)", "Above P/F", "See Sw. 47 Note", "opto", "used", ("ball.path",), True),
	48: ("Upper Accelerator Bottom Opto", "UPPER ACCELERATOR BOT. (OPTO)", "Above/Below", "See Sw. 48 Note", "opto", "used", ("ball.path",), True),
	49: ("Left Bumper", "LEFT BUMPER", "Below P/F", "180-5015-04", "leaf", "used", (), True),
	50: ("Right Bumper", "RIGHT BUMPER", "Below P/F", "180-5015-04", "leaf", "used", (), True),
	51: ("Bottom Bumper", "BOTTOM BUMPER", "Below P/F", "180-5015-04", "leaf", "used", (), True),
	52: ("Garage VUK", "GARAGE VUK (DOTS)", "Below P/F", "180-5116-01", "microswitch", "used", ("ball.position",), False),
	53: ("Slam Tilt (Optional)", "SLAM TILT (OPT) (KIT)", "In Cabinet", "180-", "leaf", "optional", ("cabinet.slam-tilt",), True),
	54: ("Start Button", "START BUTTON", "In Cabinet", "180-5174-00", "button", "used", ("cabinet.start",), False),
	55: ("Tournament Start (Optional)", "TOURNAMENT START (KIT)", "In Cabinet", "180-5174-00", "button", "optional", ("cabinet.tournament-start",), False),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "In Cabinet", "See Sw. 56 Note", "tilt", "used", ("cabinet.tilt",), True),
	57: ("Left Outlane", "LEFT OUTLANE", "Below P/F", "500-6227-01", "microswitch", "used", ("ball.path",), True),
	58: ("Left Return Lane", "LEFT RETURN LANE", "Below P/F", "500-6227-02", "microswitch", "used", ("ball.path",), True),
	59: ("Left Slingshot", "LEFT SLINGSHOT", "Below P/F", "180-5054-00 (x2)", "leaf", "used", (), True),
	60: ("Right Outlane", "RIGHT OUTLANE", "Below P/F", "500-6227-02", "microswitch", "used", ("ball.path",), True),
	61: ("Right Return Lane", "RIGHT RETURN LANE", "Below P/F", "500-6227-01", "microswitch", "used", ("ball.path",), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", "Below P/F", "180-5054-00 (x2)", "leaf", "used", (), True),
}
UNUSED_SWITCHES = (9, 10, 22, 31, 41, 46, 63, 64)
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]

SWITCH_PART_DESCRIPTIONS = {
	11: "Item L-# Switch (Roller Actuator, Lite-Force) 180-5119-02",
	12: "Item L-# Switch (Roller Actuator, Lite-Force) 180-5119-02",
	13: "Item L-# Switch (Roller Actuator, Lite-Force) 180-5119-02",
	16: "Item F-16 Switch (for Shooter Lane) 180-5200-00",
	17: "Item R-# Switch (for Drop Target) 180-5158-00",
	18: "Item R-# Switch (for Drop Target) 180-5158-00",
	19: "Item R-# Switch (for Drop Target) 180-5158-00",
	23: "Item S-23 Switch (behind Back Panel on Ramp) 180-5057-00",
	24: "Item i-# Sw. (1-1/4\" Actuator) (Car, Spinners & Ramp) 180-5010-04",
	25: "Item B-# Roll-Over Switch (Right Mount Style) 500-6227-02",
	26: "Item B-# Roll-Over Switch (Right Mount Style) 500-6227-02",
	27: "Item H-27 Switch (Medium Side Bend Actuator) 180-5179-00",
	28: "Item G-28 Switch (No Side Bend Actuator) 180-5178-00",
	29: "Item K-# Switch (Heavy Duty) Y-Actuator 180-5116-01",
	30: "Item K-# Switch (Heavy Duty) Y-Actuator 180-5116-01",
	33: "Item i-# Sw. (1-1/4\" Actuator) (Car, Spinners & Ramp) 180-5010-04",
	36: "Item D-36 Switch & Sq. Target (Yel.) Only Sub-Asm. 515-5162-06 (Qty 2; either target hit closes Switch 36)",
	38: "Item C-38 Switch & Target Asm. Square (Yellow) 500-5232-06",
	40: "Item i-# Sw. (1-1/4\" Actuator) (Car, Spinners & Ramp) 180-5010-04",
	42: "Item i-# Sw. (1-1/4\" Actuator) (Car, Spinners & Ramp) 180-5010-04",
	43: "Item E-# Switch & Target Asm. Narrow (Yellow) 500-5857-06",
	44: "Item E-# Switch & Target Asm. Narrow (Yellow) 500-5857-06",
	45: "Item E-# Switch & Target Asm. Narrow (Yellow) 500-5857-06",
	49: "Item J-# Switch Asm., Stack (Blade) (for Pops) 515-6459-09 (switch 180-5015-04)",
	50: "Item J-# Switch Asm., Stack (Blade) (for Pops) 515-6459-09 (switch 180-5015-04)",
	51: "Item J-# Switch Asm., Stack (Blade) (for Pops) 515-6459-09 (switch 180-5015-04)",
	52: "Item K-# Switch (Heavy Duty) Y-Actuator 180-5116-01",
	57: "Item A-# Roll-Over Switch (Left Mount Style) 500-6227-01",
	58: "Item B-# Roll-Over Switch (Right Mount Style) 500-6227-02",
	59: "Item Q-# Switch, Stack (Blade) (for Slings) 180-5054-00 (1 pair per switch)",
	60: "Item B-# Roll-Over Switch (Right Mount Style) 500-6227-02",
	61: "Item A-# Roll-Over Switch (Left Mount Style) 500-6227-01",
	62: "Item Q-# Switch, Stack (Blade) (for Slings) 180-5054-00 (1 pair per switch)",
}

SWITCH_SCRIPT = {
	11: "bsTrough.InitSw 0, 14, 13, 12, 11 (line 83)",
	12: "bsTrough.InitSw 0, 14, 13, 12, 11 (line 83)",
	13: "bsTrough.InitSw 0, 14, 13, 12, 11 (line 83)",
	14: "bsTrough.InitSw 0, 14, 13, 12, 11 (line 83)",
	15: "SolTrough pulses 15 via vpmTimer.PulseSw 15 on each trough kick (line 320)",
	16: "Trigger sw16 holds 16 while the ball sits on it (lines 604-605)",
	17: "dtR.InitDrop Array(sw17, sw18, sw19), Array(17, 18, 19); sw17_Hit calls dtR.Hit 1 (lines 116, 741)",
	18: "dtR.InitDrop Array(sw17, sw18, sw19), Array(17, 18, 19); sw18_Hit calls dtR.Hit 2 (lines 116, 742)",
	19: "dtR.InitDrop Array(sw17, sw18, sw19), Array(17, 18, 19); sw19_Hit calls dtR.Hit 3 (lines 116, 743)",
	20: "RotorAnimation_Timer writes Controller.Switch(20) while rotating Rotor (lines 153, 310-312, 340-344)",
	21: "Trigger sw21 holds 21 while the ball crosses it (lines 607-608)",
	23: "bsT.InitSaucer sw23, 23, 90, 20 (lines 109, 648)",
	24: "Gate sw24 pulses 24 (line 610)",
	25: "Trigger sw25 holds 25 (lines 612-613)",
	26: "Trigger sw26 holds 26 (lines 615-616)",
	27: "bsVLock.InitVLock Array(sw32, sw27, sw28), Array(k32, k27, k28), Array(32, 27, 28) (line 93)",
	28: "bsVLock.InitVLock Array(sw32, sw27, sw28), Array(k32, k27, k28), Array(32, 27, 28) (line 93)",
	29: "bsL.InitSaucer sw29, 29, 180, 25 (lines 102, 649)",
	30: "bsTE.InitSw 0, 30 fed by Drain and Drain1-Drain6 (lines 131, 641-647)",
	32: "bsVLock.InitVLock Array(sw32, sw27, sw28), Array(k32, k27, k28), Array(32, 27, 28) (line 93)",
	33: "Spinner sw33 pulses 33 on spin (line 749)",
	34: "Trigger sw34 pulses 34 (line 631)",
	35: "Trigger sw35 pulses 35 (line 632)",
	36: "Walls sw36a and sw36b both pulse 36 (lines 662, 669)",
	37: "Trigger sw37 pulses 37 (line 633)",
	38: "Wall sw38 pulses 38 (line 676)",
	39: "SolGarageDown sets Controller.Switch(39) = 1 and SolGarageUp sets 0 (lines 358, 370)",
	40: "Wall sw40 pulses 40 (line 690)",
	42: "Spinner sw42 pulses 42 on spin (line 750)",
	43: "Wall sw43 pulses 43 (line 696)",
	44: "Wall sw44 pulses 44 (line 710)",
	45: "Wall sw45 pulses 45 (line 724)",
	47: "Trigger sw47 pulses 47 (line 634)",
	48: "Trigger sw48 pulses 48 (line 635)",
	49: "Bumper sw49 pulses 49 (line 588)",
	50: "Bumper sw50 pulses 50 (line 589)",
	51: "Bumper sw51 pulses 51 (line 590)",
	52: "bsC.InitSw 0, 52 fed by sw52 and sw52a-d (lines 123, 650-654)",
	56: "vpmNudge.TiltSwitch = 56 (line 76)",
	57: "Trigger sw57 holds 57 (lines 618-619)",
	58: "Trigger sw58 holds 58 (lines 621-622)",
	59: "LeftSlingShot pulses 59 (line 549)",
	60: "Trigger sw60 holds 60 (lines 624-625)",
	61: "Trigger sw61 holds 61 (lines 627-628)",
	62: "RightSlingShot pulses 62 (line 567)",
}

GAMEPLAY_RESPONSE = {
	5: "each coin on public 5 pulsed the optional coin meter (24) and flashed Q19/Q30/Q31/Q32 with a GI blink",
	17: "dropping it flashed Q19/Q30/Q31",
	18: "dropping it flashed Q19/Q30/Q31",
	19: "dropping it completed the 3-bank and fired the 3-bank drop-target reset (12)",
	23: "holding a ball on it fired the Truck Ramp Kicker (3), Right Ramp Diverter (13) and flashers Q19/Q30/Q31/Q32",
	29: "holding a ball on it fired the Midway Eject (8) and flasher Q30",
	30: "holding a ball on it fired the Track Exit Popper (7) and Auto Launch (2)",
	32: "holding a ball on it fired Pit Lock Release Right (28) and flasher Q30",
	34: "pulsing it after L1 (35) fired public 25 (15 ms later), the second lower accelerator magnet in ROM order",
	35: "pulsing it after L0 (37) fired public 26 (15 ms later), the first lower accelerator magnet in ROM order",
	39: "closing it while the Test Car was requested up caused the ROM to re-fire Garage Release (5) and Garage Raise (14)",
	40: "hitting it while Car Mech Down (39) was closed fired Garage Release (5), Garage Raise (14) and flashers Q30/Q31/Q32",
	47: "pulsing it after H0 (48) fired the Upper Accelerator Magnet (20)",
	49: "closing it once fired Left Bumper (9)",
	50: "closing it once fired Right Bumper (10) and Truck Motor Drive (4)",
	51: "closing it once fired Bottom Bumper (11)",
	52: "entering it while the Test Car was up fired flashers Q19/Q30/Q31/Q32",
	54: "pressing Start fired Trough Up-Kicker (1), Drop Target Reset (12), raised Fast-Flip (15) and flashed Q19/Q30/Q31/Q32",
	59: "closing it once fired Left Slingshot (17)",
	62: "closing it once fired Right Slingshot (18)",
}
GAMEPLAY_STIMULATED_QUIET = (16, 36, 37, 48)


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


def located(category: str, address: int, identifier: str, role: str, *, force_index: bool = False) -> dict[str, Any] | None:
	"""Observed spatial record for one device from the committed placement seed, or None."""
	entries = _spatial_seed()[category].get(str(address))
	if not entries:
		return None
	placements = []
	for index, entry in enumerate(entries, start=1):
		suffix = f".{index}" if (len(entries) > 1 or force_index) else ""
		placements.append({
			"id": f"{identifier}.{role}{suffix}", "role": role, "space": "playfield", "x": entry["x"], "y": entry["y"],
			"provenance": provenance("observed", VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE),
		})
	return {"status": "observed", "placements": placements}


def _placement_note(category: str, address: int) -> str:
	entries = _spatial_seed()[category].get(str(address)) or []
	parts = []
	for entry in entries:
		text = f"{entry['type']} {entry['object']}"
		if entry.get("projection"):
			text += f" (projection: {entry['projection']})"
		if entry.get("note"):
			text += f" ({entry['note']})"
		parts.append(text)
	return f" Placement from the retained table's {', '.join(parts)}." if parts else ""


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
		"board": "Whitestar CPU/Sound board switch matrix", "drive_wire": drive_wire, "drive_connection": drive_connection,
		"return_wire": return_wire, "return_connection": return_connection, "return_component": f"column drive Q{column + 1}; row receiver {receiver}",
	}


def _matrix_switch(address: int) -> dict[str, Any]:
	column, row = divmod(address - 1, 8)
	identifier = switch_id(address)
	aliases = [{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.address", "value": str(address)}]
	notes = f"Printed switch-matrix drive column {column + 1}, return row {row + 1}."
	if address in UNUSED_SWITCHES:
		notes += (
			" The Switch Matrix Grid (DR. 4) prints this cell NOT USED with no part number, the location drawing marks no switch "
			"with this number, and neither retained script writes it."
		)
		return _device(
			identifier, f"Not Used Matrix Position {address}", "switch", SWITCH_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE),
			aliases=aliases, normally_closed=False, pulse=False, physical={"notes": notes}, wiring=_switch_wiring(address),
			spatial=not_applicable("unused", MANUAL_SOURCE),
		)
	label, printed, mounting, part, switch_type, availability, roles, pulse = SWITCHES[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type}
	if re.fullmatch(r"\d{3}-\d{4}-\d{2}", part):
		physical["assembly_part_number" if part.startswith("500-") else "part_number"] = part
	notes += f' The grid prints "{printed}", mounting class "{mounting}", part cell "{part}".'
	if address in SWITCH_PART_DESCRIPTIONS:
		notes += f" The playfield switch parts page (PDF 85 / Page 66) lists it as {SWITCH_PART_DESCRIPTIONS[address]}."
	if address == 36:
		physical["quantity"] = 2
		notes += " Two square yellow standup targets (515-5162-06) share this matrix address; either target hit closes switch 36."
	if address in (59, 62):
		physical["quantity"] = 2
		notes += " Two parallel blade contacts (180-5054-00) share this matrix address."
	if address in (14, 15):
		notes += (
			" Trough Dual OPTO PCBs (515-0173-00 transmitter, 515-0174-00 receiver). Whitestar's switch_r hands the CPU ~core_getSwCol and "
			"invSw is zero, so public 1 is a closed contact. Page 115 theory of operation explicitly proves clear beam = OPEN SWITCH and "
			"blocked beam = CLOSED SWITCH (normally open)."
		)
		if address == 15:
			notes += (
				" Confirmed by nascar-stacking-opto and nascar-stacking-opto-boot-active: with four balls on 11-14, raising public 15 to 1 "
				"caused repeated Trough Up-Kicker (1) and Auto Launch (2) cycles while 0 remained quiet."
			)
		refs += (RUNTIME_SOURCE,)
	if address in (20, 21, 32, 34, 35, 37, 47, 48):
		notes += (
			" Playfield OPTO Transceiver pair (500-6775-00 Qty 2) wired through Playfield OPTO Amp PCB 520-5239-01 (Pages 148-151; LM339M "
			"comparator driving receiver signal into inverting inputs pins 4/8 against non-inverting reference divider + 2N3904 NPN output "
			"transistor): clear beam drives '-' above '+' so output is LOW and transistor is OFF (open switch); blocked beam drops '-' below '+' "
			"so output releases HIGH and transistor is ON (closed switch), making this opto normally open (public 1 when blocked)."
		)
		if address in (20, 21):
			notes += " Note: DR. 4 prints mounting classes Above P/F on cell 20 and Backpanel on cell 21, while Page 66 and the location drawing place 20 on the back-panel motor and 21 on the left ramp; Page 151 Config #5 also swaps the WHT-YEL/WHT-GRN row labels between 20 and 21."
		if address == 32:
			notes += " Note: Page 150 Config #3 misprints SW. 32 as CN7-Pin 5 / CN5-Pin 6 instead of CN7-P1 / CN5-P5."
	if address == 39:
		notes += (
			" Page 98 (Car Target Up-Down Scoop) states 'This part of the bracket closes Switch 39 when the mech drops down', so 39 is "
			"normally open in construction and initial_active at rest with the car down."
		)
	if address in (3, 7):
		notes += " The cell reads Future Use: the harness position is wired but no coin switch is fitted by default."
	if address == 2:
		notes += " The cabinet wiring diagram (PDF 141 / Page 114) labels this input '4th Coin Slot European Use'."
	if address in (1, 8):
		notes += (
			" UK only: the cabinet wiring diagram notes that the two extra cabinet buttons below the flipper buttons operate the Post Save "
			"feature (left raises AUX 1 left outlane deflector, right raises AUX 3 right outlane deflector, both raise AUX 2 center post)."
		)
	if address == 53:
		notes += " Carries a KIT badge and drawing callout 'Optional Slam Tilt Kit Required'; the printed part cell truncates after '180-'."
	if address == 55:
		notes += " Carries a KIT badge and drawing callout 'Optional Tournament Kit Required'."
	if address in (53, 55):
		notes += (
			" sega.vbs (swSlamTilt = 55) and PinMAME's default Whitestar keyboard port map the slam-tilt key to 55, which on NASCAR is "
			"Tournament Start; optional Slam Tilt is wired to 53."
		)
		refs += (VPM_LIBRARY_SOURCE,)
	if address == 56:
		notes += " Sw. 56 note: Hanger Bracket 535-5319-00 and Contact Wire 535-7563-01 located in the cabinet."
	if address == 54:
		notes += " sega.vbs defines swStartButton = 54."
		refs += (VPM_LIBRARY_SOURCE,)
	if address in (4, 5, 6):
		notes += f" sega.vbs maps coin keys to {'swCoin3 = 4' if address == 4 else 'swCoin1 = 5' if address == 5 else 'swCoin2 = 6'}."
		refs += (VPM_LIBRARY_SOURCE,)
	if address in SWITCH_SCRIPT:
		notes += f" Retained table script: {SWITCH_SCRIPT[address]}."
		refs += (VPX_SCRIPT_SOURCE,)
	if address in GAMEPLAY_RESPONSE:
		notes += f" In the gameplay harness run, {GAMEPLAY_RESPONSE[address]}."
		refs += (RUNTIME_SOURCE,)
	elif address in GAMEPLAY_STIMULATED_QUIET:
		notes += " The gameplay harness run stimulated this switch in sequence (L0/H0 arm the accelerator pair; shooter lane and standup drew no direct coil)."
		refs += (RUNTIME_SOURCE,)
	extra: dict[str, Any] = {"aliases": aliases, "normally_closed": False, "pulse": pulse, "wiring": _switch_wiring(address)}
	if roles:
		extra["roles"] = list(roles)
	if address in (11, 12, 13, 14, 39):
		extra["initial_active"] = True
	if any(role.startswith("cabinet.") for role in roles):
		physical["location"] = "coin door" if mounting == "Coin Door" else "cabinet"
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	else:
		spatial = located("switch", address, identifier, "sensor")
		if spatial:
			extra["spatial"] = spatial
			notes += _placement_note("switch", address)
			refs += (VPX_TABLE_SOURCE,)
	physical["notes"] = notes
	return _device(identifier, label, "switch", SWITCH_GROUP, address, availability, refs, physical=physical, **extra)


# address -> (label, printed name, wire, connector, mounting, part, roles, availability, normally_closed)
DEDICATED = {
	-3: ("Coin Door Memory Protect", "Memory Protect Switch", "BLK-RED", "CN6-P12", "coin door", None, ("cabinet.memory-protect",), "used", False),
	-2: ("Volume / Service Left (Red)", "#6 VOLUME (RED BUTTON) (In Test: LEFT)", "GRY-BLU", "CN6-P8", "coin door", "180-5192-02", ("service.left",), "used", False),
	-1: ("Service Credit / Service Right (Green)", "#7 SERV. CRED. (GREEN BUTTON) (In Test: RIGHT)", "GRY-VIO", "CN6-P9", "coin door", "180-5192-04", ("service.right",), "used", False),
	0: ("Begin Test / Service Enter (Black)", "#8 BEGIN TEST (BLACK BUTTON) (In Test: ENTER)", "GRY-BLK", "CN6-P10", "coin door", "180-5192-00", ("service.enter",), "used", False),
	81: ("Right Flipper End-of-Stroke", "#4 RIGHT FLIPPER E.O.S. (End-of-Stroke)", "GRY-YEL", "CN6-P6", "playfield", "180-5149-00", ("flipper.lower.right.eos",), "used", True),
	82: ("Right Flipper Button", "#3 RIGHT FLIPPER BUTTON", "GRY-ORG", "CN6-P4", "cabinet", "180-5160-01", ("flipper.lower.right.button",), "used", False),
	83: ("Left Flipper End-of-Stroke", "#2 LEFT FLIPPER E.O.S (End-of-Stroke)", "GRY-RED", "CN6-P3", "playfield", "180-5149-00", ("flipper.lower.left.eos",), "used", True),
	84: ("Left Flipper Button", "#1 LEFT FLIPPER BUTTON", "GRY-BRN", "CN6-P2", "cabinet", "180-5160-00", ("flipper.lower.left.button",), "used", False),
}
DEDICATED_INPUT = {-2: "DS-6", -1: "DS-7", 0: "DS-8", 81: "DS-4", 82: "DS-3", 83: "DS-2", 84: "DS-1"}


def _dedicated(address: int) -> dict[str, Any]:
	label, printed, wire, connector, location, part, roles, availability, normally_closed = DEDICATED[address]
	name = f"n{-address}" if address < 0 else str(address)
	identifier = f"switch.{name}-{slug(label)}"
	aliases = [{"namespace": "pinmame.switch", "value": str(address)}]
	if address in DEDICATED_INPUT:
		aliases.append({"namespace": "manual.address", "value": DEDICATED_INPUT[address]})
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
	physical: dict[str, Any] = {"switch_type": "leaf" if address in (81, 83) else "button" if address != -3 else "microswitch", "location": location}
	if part:
		physical["part_number"] = part
	if address == -3:
		notes = (
			"The Cabinet / Coin Door Wiring Diagram (PDF 141 / Page 114) draws the Memory Protect Switch as an N.O. switch from CPU/Sound "
			"board CN6-P12 (BLK-RED) to ground (BLK). se.c's ram_w blocks writes to 0x1E00-0x1FFF while public -3 is 1, and memory protect is "
			"active while the coin door is closed, so a closed door holds public -3 at 1 (initial_active)."
		)
		extra: dict[str, Any] = {"initial_active": True, "wiring": {"board": "Whitestar CPU/Sound board memory-protect input", "drive_wire": wire, "drive_connection": connector}}
	elif address in (81, 83):
		notes = (
			f"Printed dedicated switch {DEDICATED_INPUT[address]} ({printed}), wired {wire} to {connector} on IC U206 and returned to ground "
			"(BLK, CN6-P1/-P11). The 2-Flipper Circuit Wiring Diagram (PDF 139 / Page 112) prints the physical E.O.S. as an N.C. leaf switch on "
			"the flipper assembly that rests closed and opens about 1/16\" at full stroke so the CPU re-pulses 40 ms if a shot forces the bat back "
			"(physical normally_closed is true). In PinMAME, dedswitch_r complements the flipper column into U206's order, and because FLIP_SOL(x) "
			"expands to (((x)<<24)|FLIP_EOS(x)) (src/wpc/core.h), init_nascar's FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L) enables lower-flipper EOS "
			"synthesis in core_updateSw: PinMAME ignores host writes and overwrites public 81/83 every VBLANK from the flipper drive timers, "
			"setting synthetic public 1 after CORE_FLIPSTROKETIME = 2 VBLANKs (simulated full stroke, where the physical N.C. contact is open) "
			"and 0 otherwise. sega.vbs names 81/83 swURFlip/swULFlip."
		)
		extra = {"wiring": {"board": "Whitestar CPU/Sound board dedicated-switch input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "CN6-P1/-P11", "return_component": "U206"}}
	else:
		notes = (
			f"Printed dedicated switch {DEDICATED_INPUT[address]} ({printed}), wired {wire} to {connector} on IC U206 and returned to ground "
			"(BLK, CN6-P1/-P11). se.c's dedswitch_r swaps PinMAME's flipper column into U206's order and complements it, so public 1 is a closed contact."
		)
		extra = {"wiring": {"board": "Whitestar CPU/Sound board dedicated-switch input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "CN6-P1/-P11", "return_component": "U206"}}
	if address in (-2, -1, 0):
		notes += " Exercised in nascar-single-coil-test to enter the Diagnostics menu and step through all 35 single-coil tests."
		refs += (RUNTIME_SOURCE,)
	if address in (81, 83):
		refs += (VPM_LIBRARY_SOURCE,)
		spatial = located("switch", address, identifier, "sensor")
		if spatial:
			extra["spatial"] = spatial
			notes += _placement_note("switch", address)
			refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
	elif address in (82, 84):
		notes += (
			f" Dedicated flipper-button input read by the CPU via dedswitch_r; because init_nascar declares FLIP_SOL(FLIP_L), core_updateSw "
			f"bypasses its wired-flipper copy branch and the ROM's writes to {'Q16' if address == 82 else 'Q15'} drive the published flipper "
			f"outputs ({'45/46' if address == 82 else '47/48'}). sega.vbs maps {'swLRFlip = 82' if address == 82 else 'swLLFlip = 84'}. "
			f"In nascar-gameplay, holding it kept public {'45 and 46' if address == 82 else '47 and 48'} active until button release."
		)
		refs += (VPM_LIBRARY_SOURCE, RUNTIME_SOURCE)
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	else:
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	physical["notes"] = notes
	return _device(identifier, label, "switch", SWITCH_GROUP, address, availability, refs, aliases=aliases, normally_closed=normally_closed,
		pulse=False, roles=list(roles), physical=physical, **extra)


def input_devices() -> list[dict[str, Any]]:
	items = [_dedicated(address) for address in (-3, -2, -1, 0)]
	items.extend(_matrix_switch(address) for address in range(1, 65))
	items.extend(_dedicated(address) for address in (81, 82, 83, 84))
	for address in (85, 86, 87):
		items.append(_device(
			f"switch.{address}-flipper-column-hole", f"Unused Flipper-Column Input {address}", "switch", SWITCH_GROUP, address, "unused",
			(CORE_SOURCE, CONTROLLER_SOURCE), aliases=[{"namespace": "pinmame.switch", "value": str(address)}], normally_closed=False, pulse=False,
			physical={"notes": "dedswitch_r reads only public 81-84 and 88 from the flipper column; this bit reaches no input of U206."},
			spatial=not_applicable("unused", CORE_SOURCE),
		))
	items.append(_device(
		"switch.88-not-used-ds-5", "Not Used Dedicated Input DS-5", "switch", SWITCH_GROUP, 88, "unused", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.switch", "value": "88"}, {"namespace": "manual.address", "value": "DS-5"}], normally_closed=False, pulse=False,
		physical={"notes": "dedswitch_r routes the flipper column's top bit to U206 input 5 (DS-5), which DR. 4 prints NOT USED (GRY-GRN, CN6-P7)."},
		wiring={"board": "Whitestar CPU/Sound board dedicated-switch input", "drive_wire": "GRY-GRN", "drive_connection": "CN6-P7", "return_component": "U206"},
		spatial=not_applicable("unused", MANUAL_SOURCE),
	))
	for number in range(1, 9):
		used = number <= 5
		items.append(_device(
			f"switch.dip-{number}", f"SW300 Country Selector Bit {number}" if used else f"Unused DIP Bit {number}", "dip_switch", DIP_GROUP, number,
			"used" if used else "unused", (CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE),
			aliases=[{"namespace": "pinmame.dip", "value": str(number)}],
			physical={"switch_type": "dip", "location": "Whitestar CPU/Sound board", "notes": (
				"se.c's dip_r returns the complement of PinMAME DIP bank 0; sega.vbs's DIP form sets the country code in mask 0x0f (USA 0x00, "
				"UK 0x05, Germany 0x07 and so on)." if used else "Above the bits the country selector uses; nothing reads it.")},
			spatial=not_applicable("dip_switch", CORE_SOURCE),
		))
	return items


# --- Solenoid data -------------------------------------------------------------------------------------
# Q number -> (label, printed name, kind, availability, part/bulb cell, power wire, power connection, voltage, control wire, control connection)
# Note on Q25 and Q26: the definition follows the nascar 4.50 ROM runtime contract (public 26 = Left lower accelerator
# magnet, public 25 = Right lower accelerator magnet), while marking both outputs conflicted under
# conflict.lower-accelerator-magnets-25-26-swap against the factory manual (DR. 6, DR. 7, Pages 95/106/107/152/153)
# and both VPX scripts.
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "used", "24-940 / 090-5036-00B", "YEL-VIO", "J10-P4/5", 50, "BRN-RED", "J8-P3"),
	3: ("Truck Ramp Kicker", "TRUCK RAMP KICKER", "coil", "used", "23-800 / 090-5001-00B", "YEL-VIO", "J10-P4/5", 50, "BRN-ORG", "J8-P4"),
	4: ("Truck Motor Drive", "TRUCK MOTOR DRIVE (20V)", "motor", "used", "Motor 20v / 041-5093-00", "BROWN", "J7-P1", 20, "BRN-YEL", "J8-P5"),
	5: ("Garage Release", "GARAGE RELEASE", "coil", "used", "23-800 / 090-5001-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-GRN", "J8-P6"),
	6: ("Garage Kicker", "GARAGE KICKER", "coil", "used", "23-800 / 090-5001-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-BLU", "J8-P7"),
	7: ("Track Exit Popper", "TRACK EXIT POPPER", "coil", "used", "23-800 / 090-5001-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-VIO", "J8-P8"),
	8: ("Midway Eject", "MIDWAY EJECT", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-GRY", "J8-P9"),
	9: ("Left Bumper", "LEFT BUMPER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BLU-BRN", "J9-P1"),
	10: ("Right Bumper", "RIGHT BUMPER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BLU-RED", "J9-P2"),
	11: ("Bottom Bumper", "BOTTOM BUMPER (DOTS)", "coil", "used", "26-1200 / 090-5044-NL", "YEL-VIO", "J10-P4/5", 50, "BLU-ORG", "J9-P4"),
	12: ("3-Bank Drop Target Reset", "3-BANK (DROP TARGET) RESET", "coil", "used", "25-1240 / 090-5034-00B", "YEL-VIO", "J10-P4/5", 50, "BLU-YEL", "J9-P5"),
	13: ("Right Ramp Diverter", "RIGHT RAMP DIVERTER", "coil", "used", "32-1800 / 090-5031-00", "YEL-VIO", "J10-P4/5", 50, "BLU-GRN", "J9-P6"),
	14: ("Garage Raise", "GARAGE RAISE", "coil", "used", "22-1080 / 090-5032-00T", "YEL-VIO", "J10-P4/5", 50, "GRY-GRN~3A Fuse~BLU-BLK", "J9-P7"),
	15: ("Left Flipper", "LEFT FLIPPER (50v RED/YEL)", "coil", "used", "23-1100 / 090-5030-00T", "GRY-YEL~3A Fuse~RED-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8"),
	16: ("Right Flipper", "RIGHT FLIPPER (50v RED/YEL)", "coil", "used", "23-1100 / 090-5030-00T", "BLU-YEL~3A Fuse~RED-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9"),
	17: ("Left Slingshot", "LEFT SLINGSHOT", "coil", "used", "23-800 / 090-5001-00T", "BROWN", "J7-P1", 20, "VIO-BRN", "J7-P2"),
	18: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", "used", "23-800 / 090-5001-00T", "BROWN", "J7-P1", 20, "VIO-RED", "J7-P3"),
	19: ("Upper Right Back Panel Flasher", "FLASH: UPR RIGHT (BACK PANEL)", "flasher", "used", "#89 Bulb / 165-5000-89", "ORANGE", "J6-P10", 20, "VIO-ORG", "J7-P4"),
	20: ("Upper Accelerator Magnet", "UPR ACCELERATOR MAG (AUX)", "magnet", "used", "22-700 / 090-5071-00", "VIO-RED~Triple Aux~VIO-YEL", "J2-P3~Triple Aux~J10-P3", 50, "ORG~Triple Aux~VIO-YEL", "J2-P7~Trp. Aux~J7-P6"),
	21: ("Right Track Exit Diverter", "RIGHT TRACK EXIT DIVERTER", "coil", "used", "26-1200 / 090-5044-00T", "BROWN", "J7-P1", 20, "VIO-GRN", "J7-P7"),
	22: ("Left Track Exit Diverter", "LEFT TRACK EXIT DIVERTER", "coil", "used", "26-1200 / 090-5044-00T", "BROWN", "J7-P1", 20, "VIO-BLU", "J7-P8"),
	23: ("Inner Orbit Post", "INNER ORBIT POST", "coil", "used", "26-1200 / 090-5044-00T", "BROWN", "J7-P1", 20, "VIO-BLK", "J7-P9"),
	24: ("Optional Coil (Coin Meter)", "OPTIONAL COIL", "coil", "optional", "Opt. 5v", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	25: ("Lower Accelerator Magnet Right", "LWR ACCLRTR MAG LT (AUX)", "magnet", "used", "22-700 / 090-5071-00", "VIO-RED~Triple Aux~VIO-YEL", "J2-P1~Triple Aux~J10-P3", 50, "ORG-BRN~Triple Aux~BLK-BRN", "J2-P5~Triple Aux~J6-P1"),
	26: ("Lower Accelerator Magnet Left", "LWR ACCLRTR MAG RT (AUX)", "magnet", "used", "22-700 / 090-5071-00", "VIO-RED~Triple Aux~VIO-YEL", "J2-P2~Triple Aux~J10-P3", 50, "ORG-RED~Triple Aux~BLK-RED", "J2-P6~Triple Aux~J6-P2"),
	27: ("Pit Lock Release Left", "PIT LOCK RELEASE LEFT", "coil", "used", "26-1200 / 090-5044-00T", "BROWN", "J7-P1", 20, "BLK-ORG", "J6-P3"),
	28: ("Pit Lock Release Right", "PIT LOCK RELEASE RIGHT", "coil", "used", "26-1200 / 090-5044-00T", "BROWN", "J7-P1", 20, "BLK-YEL", "J6-P4"),
	29: ("Midway Sign (Hot Dog)", "MIDWAY SIGN (HOT DOG)", "coil", "used", "32-1800 / 090-5031-00", "BROWN", "J7-P1", 20, "BLK-GRN", "J6-P5"),
	30: ("Left Flashers (X3)", "FLASH: LEFT X3", "flasher", "used", "#89 Bulb / 165-5000-89", "ORANGE", "J6-P10", 20, "BLK-BLU", "J6-P6"),
	31: ("Right Flashers (X3)", "FLASH: RIGHT X3", "flasher", "used", "#89 Bulb / 165-5000-89", "ORANGE", "J6-P10", 20, "BLK-VIO", "J6-P7"),
	32: ("Test Car Flashers (X2)", "FLASH: TEST CAR X2", "flasher", "used", "#89 Bulb / 165-5000-89", "ORANGE", "J6-P10", 20, "BLK-GRY", "J6-P8"),
}
PUBLIC_BINDING = {15: 48, 16: 46}

SOLENOID_SCRIPT = {
	1: "SolCallBack(1) = \"SolTrough\": bsTrough.ExitSol_On and vpmTimer.PulseSw 15 (lines 192, 318-320)",
	2: "SolCallBack(2) = \"vpmSolAutoPlunger AutoPlunger,0,\" (line 193)",
	3: "SolCallBack(3) = \"TruckExit\": bsT.ExitSol_On on sw23 (lines 194, 326-327)",
	4: "SolCallBack(4) = \"RotorRotate\": rotates Primitive Rotor and updates switch 20 (lines 195, 262-314)",
	5: "SolCallBack(5) = \"SolGarageDown\": animates TestCar down and sets switch 39 = 1 (lines 196, 358)",
	6: "SolCallBack(6) = \"bsC.SolOut\": ejects Garage VUK sw52 (line 197)",
	7: "SolCallBack(7) = \"SolTrackExit\": bsTE.ExitSol_On and bsTrough.AddBall 0 (lines 198, 401-403)",
	8: "SolCallBack(8) = \"bsL.SolOut\": ejects Midway Eject sw29 (line 199)",
	9: "Bumper sw49 fires itself in VPX; no SolCallback",
	10: "Bumper sw50 fires itself in VPX; no SolCallback",
	11: "Bumper sw51 fires itself in VPX; no SolCallback",
	12: "SolCallBack(12) = \"SolResetDroptargets\": raises dtR drop targets sw17-sw19 (line 203)",
	13: "SolCallBack(13) = \"SolRightDivert\": rotates diverterRamp on the right ramp (line 204)",
	14: "SolCallBack(14) = \"SolGarageUp\": animates TestCar up and clears switch 39 = 0 (lines 205, 370)",
	17: "LeftSlingShot wall fires itself in VPX; no SolCallback",
	18: "RightSlingShot wall fires itself in VPX; no SolCallback",
	19: "SolCallBack(19) = \"SetLamp 119,\": NFadeL 119, l119 and back-panel green dome FlasherT4 (lines 208, 1010)",
	20: "SolCallback(20) = \"TMag\": fires Upper Accelerator Magnet TopMagnet (line 209)",
	21: "SolCallBack(21) = \"vpmSolDiverter RDiverter,True,\" (line 210)",
	22: "SolCallBack(22) = \"vpmSolDiverter LDiverter,True,\" (line 211)",
	23: "SolCallBack(23) = \"vpmSolWall OrbitPost, True,\" (line 212)",
	24: "SolCallBack(24) = \"vpmSolSound SoundFX(\"\"fx_knocker\"\",DOFKnocker),\" (line 213; table maps sound to optional Q24)",
	25: "SolCallback(25) = \"LMag\" (LeftMagnet, line 214) — follows the manual's Q25=Left pairing, opposite to the 4.50 ROM which fires public 25 after sw34 for Right",
	26: "SolCallback(26) = \"BMag\" (BottomMagnet, line 215) — follows the manual's Q26=Right pairing, opposite to the 4.50 ROM which fires public 26 after sw35 for Left",
	27: "SolCallBack(27) = \"SolPitRLeft\": lowers LRL post and triggers bsVLock.SolExit (lines 216, 513-520)",
	28: "SolCallBack(28) = \"SolPitRRight\": lowers LRR post and triggers bsVLock.SolExit (lines 217, 527-534)",
	29: "SolCallBack(29) = \"FlagRotate\": oscillates Primitive Flag (lines 218, 230-254)",
	30: "SolCallBack(30) = \"SetLamp 130,\": NFadeL 130, l60b (defect: collides with lamp 60) driving f30a and left flasher sprites beside dome FlasherT1 (lines 219, 1005)",
	31: "SolCallBack(31) = \"SetLamp 131,\": NFadeL 131, l60a (defect: collides with lamp 60) driving f31a and right flasher sprites beside dome FlasherT2 (lines 220, 1006)",
	32: "SolCallBack(32) = \"SetLamp 132,\": NFadeL 132, l40 (defect: collides with lamp 40) driving Test Car flasher sprites (lines 221, 1007)",
}

SOLENOID_RUNTIME = {
	1: "Single Coil Test step 1 fired public 1; gameplay fired it on Start and the stacking-opto runs fired it repeatedly when public 15 was held at 1",
	2: "Single Coil Test step 2 fired public 2; stacking-opto runs fired it after trough kick bursts and gameplay fired it on Track Exit Popper (30)",
	3: "Single Coil Test step 3 fired public 3; gameplay fired it when a ball rested on Truck Ramp Kicker (23)",
	4: "Single Coil Test step 4 fired public 4; gameplay fired it on Right Bumper (50)",
	5: "Single Coil Test step 5 fired public 5; gameplay fired it on Test Car hit (40) and when Car Mech Down (39) reclosed",
	6: "Single Coil Test step 6 fired public 6",
	7: "Single Coil Test step 7 fired public 7; gameplay fired it when a ball drained onto Track Exit Popper (30)",
	8: "Single Coil Test step 8 fired public 8; gameplay fired it when a ball rested in Midway Eject (29)",
	9: "Single Coil Test step 9 fired public 9; gameplay fired it on Left Bumper (49)",
	10: "Single Coil Test step 10 fired public 10; gameplay fired it on Right Bumper (50)",
	11: "Single Coil Test step 11 fired public 11; gameplay fired it on Bottom Bumper (51)",
	12: "Single Coil Test step 12 fired public 12; gameplay fired it at boot, on Start, and when the 3-bank (17-19) completed",
	13: "Single Coil Test step 13 fired public 13; gameplay fired it while a ball sat on Truck Ramp Kicker (23)",
	14: "Single Coil Test step 14 fired public 14; gameplay fired it on Test Car hit (40) and when Car Mech Down (39) reclosed",
	15: "Single Coil Test step 15 fired public 47/48; gameplay fired 47/48 on Start and while holding Left Flipper Button (84)",
	16: "Single Coil Test step 16 fired public 45/46; gameplay fired 45/46 on Start and while holding Right Flipper Button (82)",
	17: "Single Coil Test step 17 fired public 17; gameplay fired it on Left Slingshot (59)",
	18: "Single Coil Test step 18 fired public 18; gameplay fired it on Right Slingshot (62)",
	19: "Single Coil Test step 19 fired public 19; gameplay flashed it on coins, Start, drop targets, Garage VUK and Truck Ramp Kicker",
	20: "Single Coil Test step 20 fired public 20; gameplay fired it when Upper Accelerator Top Opto H1 (47) closed after H0 (48)",
	21: "Single Coil Test step 21 fired public 21",
	22: "Single Coil Test step 22 fired public 22",
	23: "Single Coil Test step 23 fired public 23",
	24: "Single Coil Test step 24 fired public 24; gameplay pulsed it on each coin inserted into Center Coin Slot (5)",
	25: "Single Coil Test step 26 (DMD '#26 LOWER ACCEL MAGNET RIGHT / VIO-RED ORG-RED') fired public 25, and gameplay fired public 25 15 ms after sw34 (L2)",
	26: "Single Coil Test step 25 (DMD '#25 LOWER ACCEL MAGNET LEFT / VIO-RED ORG-BRN') fired public 26, and gameplay fired public 26 15 ms after sw35 (L1)",
	27: "Single Coil Test step 27 fired public 27",
	28: "Single Coil Test step 28 fired public 28; gameplay fired it when a ball sat on Pit Lock Bottom Opto (32)",
	29: "Single Coil Test step 29 fired public 29",
	30: "Single Coil Test step 30 fired public 30; gameplay flashed it on coins, Start, drop targets, Test Car, Midway Eject and Pit Lock",
	31: "Single Coil Test step 31 fired public 31; gameplay flashed it on coins, Start, launch, drop targets, Test Car and Truck Ramp Kicker",
	32: "Single Coil Test step 32 fired public 32; gameplay flashed it on coins, Start, Test Car, Garage VUK and Truck Ramp Kicker",
}

FLASHER_LOCATIONS = {
	19: "upper right back panel (green Mini-Mars cover 550-5031-04)",
	30: "left playfield x3 (yellow Mini-Mars dome above left slingshot, center-left playfield, upper-left above left spinner)",
	31: "right playfield x3 (yellow Mini-Mars dome above right slingshot, center-right playfield, upper-right beside Test Car)",
	32: "Test Car x2 (upper-left above left pop bumper and lower-center below Test Car scoop)",
}
FLASHER_QUANTITY = {30: 3, 31: 3, 32: 2}


def q_output_id(number: int) -> str:
	return f"device.q{number}-{slug(Q_OUTPUTS[number][0])}"


def _q_wiring(number: int) -> dict[str, Any]:
	label, printed, kind, availability, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	board = "Whitestar I/O Power Driver board 520-5137-01"
	if number in (20, 25, 26):
		board = "Whitestar I/O Power Driver board 520-5137-01 via Playfield Triple Aux Driver board 520-5235-03"
	return {
		"board": board, "driver_transistor": f"Q{number}", "control_wire": control_wire,
		"control_connection": control_connection, "power_wire": power_wire, "power_connection": power_connection,
		"nominal_voltage_v": voltage, "voltage_type": "dc",
	}


def _q_output(number: int) -> dict[str, Any]:
	label, printed, kind, availability, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	address = PUBLIC_BINDING.get(number, number)
	identifier = q_output_id(number)
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
	physical: dict[str, Any] = {}
	coil_part = part.split(" / ")[-1]
	if re.fullmatch(r"\d{3}-\d{4}-[0-9A-Z-]+", coil_part):
		physical["part_number" if not coil_part.startswith("500-") else "assembly_part_number"] = coil_part
	notes = f'Coils Detailed Chart Table (DR. 6) row #{number} "{printed}": drive transistor Q{number}, cell "{part}".'
	if number in FLASHER_LOCATIONS:
		physical["location"] = FLASHER_LOCATIONS[number]
	if number in FLASHER_QUANTITY:
		physical["quantity"] = FLASHER_QUANTITY[number]
	if number == 5:
		notes += " Stern Service Bulletin #160 (Nov. 8, 2005) documents that CPU V3.40+ reduced Coil #5 pulse strength compared with V3.30 and earlier to prevent bending the coil stop."
		refs += (BULLETINS_SOURCE,)
	if number == 13:
		notes += " Note: assembly drawings on Pages 100-101 misprint Q21 on this diverter, whereas DR. 6, DR. 7, Page 106, Page 107 and Single Coil Test step 13 all confirm Q13."
	if number == 21:
		notes += " Note: the inset on Page 93 misprints Q22 on the coil body, whereas the playfield callout on Page 93, DR. 6, DR. 7 and Single Coil Test step 21 confirm Q21."
	if number in (30, 31):
		notes += (
			f" DR. 6, Page 106, DR. 7, Page 79 (9 large bayonet sockets total: 1+3+3+2) and Single Coil Test DMD ('#{number} FLASH: "
			f"{'LEFT' if number == 30 else 'RIGHT'} X3') confirm 3 bulbs; Page 21/107 misprint (X2) with the third bulb greyed out."
		)
	if number in (15, 16):
		side = "left" if number == 15 else "right"
		drive_bit = 47 if number == 15 else 45
		notes += (
			f" Physical Q{number} is masked off public {number} by se.c's se_solenoid_w, OR-accumulated across each VBLANK (initial 40 ms pulse "
			f"and 1 ms/12 ms hold pulses alike) into lower-{side} flipper drive bit {drive_bit}, and synthesized by core.c as canonical callback "
			f"{address}. Bind this coil to public {address} (sL{'L' if number == 15 else 'R'}Flipper); public {drive_bit} is its VBLANK-accumulated "
			"drive state, not a second coil. Page 112 describes the drive: 40 ms pulse on closure, then 1 ms every 12 ms while held."
		)
		refs += (VPX_SCRIPT_SOURCE, RUNTIME_SOURCE)
	if number == 24:
		notes += (
			" DR. 7 note: 'Coil Q24 is Optional. If either a Coin Meter, Token Dispenser or Knocker (all optional equipment) is required, "
			"call Technical Support.' Cabinet wiring (Page 114) routes Q24 (J7-P10 VIO-GRY, +5v DC J16-P7 RED) to Coin Meter."
		)
	if number in (25, 26):
		board_lead = "Q25 / J6-P1 -> Triple Aux J2-P5 (ORG-BRN)" if number == 25 else "Q26 / J6-P2 -> Triple Aux J2-P6 (ORG-RED)"
		manual_side = "Left" if number == 25 else "Right"
		rom_side = "Right" if number == 25 else "Left"
		notes += (
			" OPEN CONFLICT (conflict.lower-accelerator-magnets-25-26-swap): the ROM contradicts itself and the factory manual across "
			"every tested release from launch V3.01 (nas301) through V4.00 (nas400) and final V4.50 (nascar). I/O board 520-5137-01 Sheet 1 "
			"(U4 1Q->Q25->J6-P1, 2Q->Q26->J6-P2) and PinMAME se.c (se_solenoid_w offset=3, solmaskno[3]=24 mapping bits 0..7 sequentially to "
			"public 25..32 with no per-game remapping) are strictly sequential, and DR. 6, DR. 7, Pages 95/106/107/152/153 and both VPX scripts "
			"assign Q25/ORG-BRN to Left and Q26/ORG-RED to Right. Yet nas301, nas400 and nascar 4.50 all display '#25 LOWER ACCEL MAGNET LEFT / "
			"VIO-RED ORG-BRN' on step 25 while firing public 26, display '#26 LOWER ACCEL MAGNET RIGHT / VIO-RED ORG-RED' on step 26 while firing "
			"public 25, and in gameplay fire public 26 after sw35 (L1) and public 25 after sw34 (L2). Note that the manual itself disagrees on "
			"magnet plug keying: Page 95 specifies a 2-pin Left assembly (500-6915-00) and a 3-pin Right assembly (500-6915-01), whereas Page "
			"153 lists Magnet Assembly (Qty. 3) (500-6915-00) with all three connectors drawn 2-pin, so plug-swap exclusion is conditional on "
			"whether production machines actually use the distinct 2-pin/3-pin plugs from Page 95. This "
			f"definition binds public {number} to Lower Accelerator Magnet {rom_side} to match the ROM's runtime firing order; note that its "
			f"wiring field records the board-side transistor/lead ({board_lead}), which both DR. 6 and the ROM's own DMD screen associate with "
			"the " + manual_side + " magnet. Both outputs stay conflicted and their placements stay observed."
		)
		refs += (RUNTIME_NAS301_SOURCE, RUNTIME_NAS400_SOURCE, VPX_ANCESTRAL_SOURCE)
	if number in SOLENOID_SCRIPT:
		notes += f" Retained table script: {SOLENOID_SCRIPT[number]}."
		refs += (VPX_SCRIPT_SOURCE,)
	if number in SOLENOID_RUNTIME:
		notes += f" Runtime evidence: {SOLENOID_RUNTIME[number]}."
		refs += (RUNTIME_SOURCE,)

	extra: dict[str, Any] = {"aliases": [{"namespace": "pinmame.solenoid", "value": str(address)}, {"namespace": "manual.address", "value": f"Q{number}"}], "wiring": _q_wiring(number)}
	role = "emitter" if kind == "flasher" else "effect"
	if number == 24:
		extra["roles"] = ["cabinet.coin-meter"]
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
		physical["location"] = "cabinet (coin meter, when fitted)"
	elif number in (30, 31):
		table_spatial = located("solenoid", address, identifier, role)
		assert table_spatial is not None
		extra["spatial"] = table_spatial
		notes += _placement_note("solenoid", address)
		light_name = "f30a" if number == 30 else "f31a"
		notes += (
			f" Only the modelled Mini-Mars dome above the slingshot is placed here; table light {light_name} has is_bulb_light=false and "
			"show_bulb_mesh=false (lacking physical socket geometry) and the third bulb lies outside DR. 7's 5-control bumper/flipper convex "
			"hull, so bulbs 2 and 3 remain unlocated while physical.quantity remains 3."
		)
		refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
	elif number == 32:
		notes += (
			" Zedonius 1.01 models Q32 only as visual Flasher sprites and collides NFadeL 132 with lamp l40; on DR. 7 the upper Test Car "
			"flasher callout lies outside the 5-control bumper/flipper convex hull while the lower callout lies inside it, so both bulbs are "
			"withheld together and no playfield coordinates are assigned here (physical.quantity remains 2)."
		)
	else:
		spatial = located("solenoid", address, identifier, role)
		if spatial:
			extra["spatial"] = spatial
			notes += _placement_note("solenoid", address)
			refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)

	physical["notes"] = notes
	status = "conflicted" if number in (25, 26) else "validated"
	return _device(identifier, label, kind, SOLENOID_GROUP, address, availability, refs, status=status, physical=physical, **extra)


AUX_OUTPUTS = {
	33: ("UK Left Up/Down Post (Left Outlane Ball Deflector)", "AUX 1: LEFT UP/DOWN POST", "26-1200 / 090-5044-00T", "WHITE", "J2-P3"),
	34: ("UK Center Up/Down Post", "AUX 2: CENTER UP/DOWN POST", "23-1100 / 090-5030-00T", "RED", "J2-P4"),
	35: ("UK Right Up/Down Post (Right Outlane Ball Deflector)", "AUX 3: RIGHT UP/DOWN POST", "26-1200 / 090-5044-00T", "ORANGE", "J2-P7"),
}


def solenoid_outputs() -> list[dict[str, Any]]:
	items = [_q_output(number) for number in Q_OUTPUTS]
	items.append(_device(
		"virtual.15-fast-flip-game-on", "Whitestar Fast-Flip / Game-On State", "virtual", SOLENOID_GROUP, 15, "used", (CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE, RUNTIME_SOURCE),
		aliases=[{"namespace": "pinmame.solenoid", "value": "15"}],
		physical={"notes": (
			"se.c sets public 15 while the ROM's fast-flip byte at CPU address 0x04 is non-zero (flippers enabled in a game; MACHINE_INIT(se3) "
			"used by de_mSES3). sega.vbs declares GameOnSolenoid = 15. In nascar-gameplay it rose on Start. Physical Q15 is the left flipper "
			"at public 48; never wire this state to a transistor."
		)},
		spatial=not_applicable("virtual", CORE_SOURCE),
	))
	items.append(_device(
		"virtual.16-remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "virtual", SOLENOID_GROUP, 16, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.solenoid", "value": "16"}],
		physical={"notes": "se_solenoid_w masks physical Q16 off public 16 and publishes it at 45/46; nothing else drives 16."},
		spatial=not_applicable("virtual", CORE_SOURCE),
	))
	for index, (address, (label, printed, part, control_wire, control_connection)) in enumerate(AUX_OUTPUTS.items(), start=1):
		identifier = f"device.aux{index}-{slug(label)}"
		notes = (
			f'Coils Detailed Chart Table row "{printed}" under "Auxiliary (UK ONLY)": UK 3X Trans. Driver Board (520-5068-01) transistor Q{index}, '
			f'cell "{part}". segames.c registers SE_BOARDID_520_5068_01, whose ESTB strobe se.c latches into public 33-35; nascar-single-coil-test '
			f"step {address} confirmed the ROM fires public {address}. Page 104 lists Ball Deflector Assemblies 500-5788-02 (Qty 2, AUX 1/3) and "
			"Up/Down Post Assembly 500-6293-00 (AUX 2). Standard machines omit all three, the US VPX tables model none, and DR. 7 omits AUX boxes "
			"(Page 104 contains only small uncalibrated thumbnails), so no playfield coordinates are assigned."
		)
		items.append(_device(
			identifier, label, "coil", SOLENOID_GROUP, address, "optional", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
			aliases=[{"namespace": "pinmame.solenoid", "value": str(address)}, {"namespace": "manual.address", "value": f"AUX {index}"}],
			physical={"part_number": part.split(" / ")[-1], "location": label, "notes": notes},
			wiring={"board": "UK 3X Trans. Driver Board 520-5068-01", "driver_transistor": f"Q{index}", "power_wire": "BROWN", "power_connection": "J7-P1", "control_wire": control_wire, "control_connection": control_connection, "nominal_voltage_v": 20, "voltage_type": "dc"},
		))
	items.append(_device(
		"virtual.36-aux-hole", "Unused Auxiliary Address 36", "virtual", SOLENOID_GROUP, 36, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.solenoid", "value": "36"}],
		physical={"notes": "Board 520-5068-01 latches three outputs (33-35); se.c never writes 36 for this driver."},
		spatial=not_applicable("virtual", CORE_SOURCE),
	))
	for address in range(37, 45):
		items.append(_device(
			f"virtual.{address}-reserved", f"Reserved Address {address}", "virtual", SOLENOID_GROUP, address, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
			aliases=[{"namespace": "pinmame.solenoid", "value": str(address)}],
			physical={"notes": "A Whitestar compatibility hole: nothing in se.c drives it for this driver."},
			spatial=not_applicable("virtual", CORE_SOURCE),
		))
	for address, side, canonical, number in ((45, "right", 46, 16), (47, "left", 48, 15)):
		items.append(_device(
			f"virtual.{address}-{side}-flipper-drive-state", f"{side.capitalize()} Flipper Accumulated Drive State", "virtual", SOLENOID_GROUP, address, "used",
			(CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE), aliases=[{"namespace": "pinmame.solenoid", "value": str(address)}],
			physical={"notes": (
				f"se_solenoid_w OR-accumulates every write to physical Q{number} across each VBLANK (initial 40 ms pulse and 1 ms/12 ms hold "
				f"pulses alike) into public {address}, and core.c synthesizes canonical {canonical} from it; one {side} flipper coil is bound "
				f"at {canonical}. In nascar-gameplay, holding the {side} flipper button kept {address} and {canonical} active together (~1.5 s) "
				"until button release."
			)},
			spatial=not_applicable("virtual", CORE_SOURCE),
		))
	items.append(_device(
		"virtual.49-simulated-shooter", "Unused Simulated Ball Shooter", "virtual", SOLENOID_GROUP, 49, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.solenoid", "value": "49"}],
		physical={"notes": "PinMAME's reserved simulation output; the machine's auto launch is Q2 at public 2."},
		spatial=not_applicable("virtual", CORE_SOURCE),
	))
	items.append(_device(
		"virtual.50-reserved", "Reserved Address 50", "virtual", SOLENOID_GROUP, 50, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.solenoid", "value": "50"}],
		physical={"notes": "The last address below PinMAME's custom-solenoid boundary (custSol is 0 for this driver); nothing drives it."},
		spatial=not_applicable("virtual", CORE_SOURCE),
	))
	return sorted(items, key=lambda item: item["binding"]["device"])


# --- Lamps ---------------------------------------------------------------------------------------------
# address -> (label, printed name, bulb cell)
LAMPS: dict[int, tuple[str, str, str]] = {
	1: ("Race Position 10", "RACE POSITION 10", "#44 Clear Bulb"),
	2: ("Victory Lap", "VICTORY LAP", "#555 Clear Bulb"),
	3: ("Happy Hour", "HAPPY HOUR*", "#555 Clear Bulb"),
	4: ("100K (Right Orbit)", "100K", "#555 Clear Bulb"),
	5: ("Standup Left", "STANDUP LEFT", "#555 Clear Bulb"),
	6: ("(R)ACE", "(R)ACE", "#555 Clear Bulb"),
	7: ("Left Pop", "LEFT POP (DOTS)", "#555 White LED"),
	8: ("Special & Millions", "SPECIAL & MILLIONS", "#555 Clear Bulb"),
	9: ("Race Position 9", "RACE POSITION 9", "#555 Clear Bulb"),
	10: ("Road Course", "ROAD COURSE*", "#555 Clear Bulb"),
	11: ("Infield Party", "INFIELD PARTY", "#555 Clear Bulb"),
	12: ("150K (Right Orbit)", "150K", "#555 Clear Bulb"),
	13: ("100K (Left Ramp)", "100K", "#555 Clear Bulb"),
	14: ("R(A)CE", "R(A)CE", "#555 Clear Bulb"),
	15: ("Right Pop", "RIGHT POP (DOTS)", "#555 White LED"),
	16: ("Garage", "GARAGE", "#555 Clear Bulb"),
	17: ("Race Position 8", "RACE POSITION 8", "#44 Clear Bulb"),
	18: ("2X Hauler Miles", "2X HAULER MILES", "#555 Clear Bulb"),
	19: ("Short Track", "SHORT TRACK*", "#555 Clear Bulb"),
	20: ("200K (Right Orbit)", "200K", "#555 Clear Bulb"),
	21: ("150K (Left Ramp)", "150K", "#555 Clear Bulb"),
	22: ("RA(C)E", "RA(C)E", "#555 Clear Bulb"),
	23: ("Bottom Pop", "BOTTOM POP (DOTS)", "#555 White LED"),
	24: ("Fuel", "FUEL", "#555 Clear Bulb"),
	25: ("Race Position 7", "RACE POSITION 7", "#555 Clear Bulb"),
	26: ("Collect R-A-C-E (Right Ramp)", "COLLECT R-A-C-E", "#555 Clear Bulb"),
	27: ("Test Car", "TEST CAR", "#44 Clear Bulb"),
	28: ("250K (Right Orbit)", "250K", "#555 Clear Bulb"),
	29: ("200K (Left Ramp)", "200K", "#555 Clear Bulb"),
	30: ("RAC(E)", "RAC(E)", "#555 Clear Bulb"),
	31: ("(C)HAMP #1", "(C)HAMP #1", "#44 Clear Bulb"),
	32: ("Pit Road Sign", "PIT ROAD SIGN", "#44 Yellow Bulb"),
	33: ("Race Position 6", "RACE POSITION 6", "#44 Clear Bulb"),
	34: ("Jackpot (Right Ramp)", "JACK POT", "#555 Clear Bulb"),
	35: ("Hauler Ride", "HAULER RIDE", "#555 Clear Bulb"),
	36: ("Hard Racing", "HARD RACING", "#555 Clear Bulb"),
	37: ("250K (Left Ramp)", "250K", "#555 Clear Bulb"),
	38: ("Spin", "SPIN", "#555 Clear Bulb"),
	39: ("C(H)AMP #1", "C(H)AMP #1", "#44 Clear Bulb"),
	40: ("Move Up", "MOVE UP", "#44 Clear Bulb"),
	41: ("Race Position 5", "RACE POSITION 5", "#555 Clear Bulb"),
	42: ("Bonus Jackpot", "BONUS JACKPOT", "#555 Clear Bulb"),
	43: ("Light Extra Ball", "LIGHT EXTRA BALL", "#555 Clear Bulb"),
	44: ("Collect R-A-C-E (Right Orbit)", "COLLECT R-A-C-E", "#555 Clear Bulb"),
	45: ("Speed Shots", "SPEED SHOTS", "#555 Clear Bulb"),
	46: ("Jackpot (Captive Ball)", "JACK POT", "#555 Clear Bulb"),
	47: ("CH(A)MP #1", "CH(A)MP #1", "#44 Clear Bulb"),
	48: ("Champ #1", "CHAMP #1", "#555 Clear Bulb"),
	49: ("Race Position 4", "RACE POSITION 4", "#44 Clear Bulb"),
	50: ("Multiball", "MULTI BALL", "#555 Clear Bulb"),
	51: ("Bump 'N Run", "BUMP 'N RUN*", "#555 Clear Bulb"),
	52: ("Jackpot (Right Orbit)", "JACK POT", "#555 Clear Bulb"),
	53: ("Collect R-A-C-E (Left Ramp)", "COLLECT R-A-C-E", "#555 Clear Bulb"),
	54: ("Extra Ball", "EXTRA BALL", "#555 Clear Bulb"),
	55: ("CHA(M)P #1", "CHA(M)P #1", "#44 Clear Bulb"),
	56: ("Scanner", "SCANNER", "#555 Clear Bulb"),
	57: ("Race Position 3", "RACE POSITION 3", "#555 Clear Bulb"),
	58: ("Lock", "LOCK", "#555 Clear Bulb"),
	59: ("Right Sides Only", "RIGHT SIDES ONLY*", "#555 Clear Bulb"),
	60: ("Spinners X2", "SPINNERS X2 (@ MAX)", "#44 Clear (X2)"),
	61: ("Jackpot (Left Orbit)", "JACK POT", "#555 Clear Bulb"),
	62: ("Mode Bonus", "MODE BONUS", "#555 Clear Bulb"),
	63: ("CHAM(P) #1", "CHAM(P)#1", "#44 Clear Bulb"),
	64: ("Jackpot (Left Standup)", "JACK POT", "#555 Clear Bulb"),
	65: ("Race Position 2", "RACE POSITION 2", "#44 Clear Bulb"),
	66: ("Collect R-A-C-E (Center)", "COLLECT R-A-C-E", "#555 Clear Bulb"),
	67: ("Super Fan", "SUPER FAN", "#555 Clear Bulb"),
	68: ("2 To Go", "2 TO GO", "#555 Clear Bulb"),
	69: ("Left Ramp Standup (Left)", "LEFT RAMP STANDUP (LEFT)", "#555 Clear Bulb"),
	70: ("Collect R-A-C-E (Drop Targets)", "COLLECT R-A-C-E", "#555 Clear Bulb"),
	71: ("CHAMP (#1)", "CHAMP (#1)", "#44 Clear Bulb"),
	72: ("Shoot Again", "SHOOT AGAIN", "#555 Clear Bulb"),
	73: ("Race Position 1", "RACE POSITION 1", "#555 Clear Bulb"),
	74: ("Jackpot (Center)", "JACK POT", "#555 Clear Bulb"),
	75: ("Gas 'N Go", "GAS 'N GO*", "#555 Clear Bulb"),
	76: ("1 To Go", "1 TO GO", "#555 Clear Bulb"),
	77: ("Left Ramp Standup (Right)", "LEFT RAMP STANDUP (RT)", "#555 Clear Bulb"),
	78: ("Super Jackpot", "SUPER JACK POT", "#555 Clear Bulb"),
	79: ("Tournament Button (Optional)", "TOURNAMENT BUTTON", "OPTIONAL"),
	80: ("Start Button", "START BUTTON", "#555 Clear Bulb"),
}
BULB_PART = {
	"#555 Clear Bulb": "165-5002-00",
	"#44 Clear Bulb": "165-5000-44-HF",
	"#44 Clear (X2)": "165-5000-44-HF",
	"#44 Yellow Bulb": "165-5053-06",
	"#555 White LED": "112-5024-08",
}
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U17"), ("YEL-RED", "J13-P8", "U16"), ("YEL-ORG", "J13-P7", "U15"), ("YEL-BLK", "J13-P6", "U14"), ("YEL-GRN", "J13-P5", "U13"), ("YEL-BLU", "J13-P4", "U12"), ("YEL-VIO", "J13-P3", "U11"), ("YEL-GRY", "J13-P1", "U10")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), ("RED", "J12-P11")]
LAMPS_SEEN = frozenset(list(range(1, 79)) + [80])
GP_DIFFER_LAMPS = frozenset((3, 10, 19, 51, 59, 75))


def lamp_id(address: int) -> str:
	return f"lamp.{address}-{slug(LAMPS[address][0])}"


def _lamp_wiring(address: int) -> dict[str, Any]:
	row, column = divmod(address - 1, 8)
	drive_wire, drive_connection, driver = LAMP_DRIVE[column]
	return_wire, return_connection = LAMP_RETURN[row]
	return {
		"board": "Whitestar I/O Power Driver board 520-5137-01 lamp matrix", "drive_wire": drive_wire, "drive_connection": drive_connection,
		"return_wire": return_wire, "return_connection": return_connection, "return_component": f"column driver {driver}; row transistor Q{33 + row}",
	}


def lamp_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in range(1, 81):
		row, column = divmod(address - 1, 8)
		identifier = lamp_id(address)
		aliases = [{"namespace": "pinmame.lamp", "value": str(address)}, {"namespace": "manual.address", "value": str(address)}]
		label, printed, bulb = LAMPS[address]
		refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
		physical: dict[str, Any] = {"location": label}
		if bulb in BULB_PART:
			physical["part_number"] = BULB_PART[bulb]
		if address in (8, 60):
			physical["quantity"] = 2
		notes = f'Printed lamp-matrix row {row + 1}, column {column + 1}, cell "{printed}", bulb "{bulb}".'
		if address == 8:
			notes += " DR. 5 draws two 8 inserts (left and right outlanes), both VPX tables place l8a and l8b, and Page 80 lists 63 IDC #555 sockets (62 #555 cells + this second bulb)."
		if address == 60:
			notes += " Two #44 Clear bulbs (left and right spinners, l60b and l60a). Note: Zedonius 1.01 collides flashers 30/31 with l60b/l60a."
		if address == 40:
			notes += " Note: Zedonius 1.01 collides flasher 32 with l40."
		if address == 24:
			notes += " Note: Playfield Lamp Wiring Diagram (Page 110) misprints this cell 'Fule'; DR. 5 and Inside Back Cover print 'FUEL'."
		if address in GP_DIFFER_LAMPS:
			notes += " DR. 5 marks this insert with a red box: its legend differs on the sibling Grand Prix playfield."
		if address in LAMPS_SEEN:
			notes += " Observed lit in the harness runs."
			refs += (RUNTIME_SOURCE,)
		extra: dict[str, Any] = {"aliases": aliases, "wiring": _lamp_wiring(address)}
		availability = "used"
		if address in (79, 80):
			notes += " Cabinet / Coin Door Wiring Diagram (Page 114) wires the Start button lamp (80) and optional Tournament button lamp (79) to J12/J13."
			if address == 79:
				notes += " Shaded OPTIONAL on DR. 5; exists only with the optional tournament kit and no run lit it."
				availability = "optional"
				extra["roles"] = ["cabinet.tournament-start"]
			else:
				extra["roles"] = ["cabinet.start"]
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
			physical["location"] = "cabinet (front molding button)"
		else:
			spatial = located("lamp", address, identifier, "emitter")
			if spatial:
				extra["spatial"] = spatial
				notes += _placement_note("lamp", address)
				refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
		physical["notes"] = notes
		items.append(_device(identifier, label, "lamp", LAMP_GROUP, address, availability, refs, physical=physical, **extra))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	entries = _spatial_seed()["gi"]["0"]
	placements = [{
		"id": f"gi.relay.emitter.{index}", "role": "emitter", "space": "playfield", "x": entry["x"], "y": entry["y"],
		"provenance": provenance("observed", VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE),
	} for index, entry in enumerate(entries, start=1)]
	notes = (
		"One G.I. relay on the I/O Power Driver board (U206 -> Q200) switches 5.7v AC to four fused 5A circuits (General Illumination "
		"Circuit Detailed Wiring Diagram, PDF 136 / Page 109): Circuit 1 (B, F24, BRN-WHT/WHT-BRN, Upper Playfield X9), Circuit 2 (Y, F25, "
		"YELLOW/WHT-YEL, Lower Playfield X6 including 2 #555), Circuit 3 (G, F26, GREEN/WHT-GRN, Left/Right/Upper Playfield X5 + US Coin Door X2, "
		"Euro X3), and Circuit 4 (V, F27, VIOLET/WHT-VIO, Upper Playfield X1 + Back Panel X10, 6 Clear + 4 Yellow #44). Standard US total is "
		"33 bulbs (21 playfield + 10 back panel + 2 US coin door); the backbox uses a separate 24\" F20T9CW fluorescent tube. se.c publishes "
		"the relay at GI 0 (exercised in nascar-gameplay). Zedonius 1.01's aGILights contains 19 gi2-gi20 Lights with show_bulb_mesh=true "
		"(placed here as observed emitters) plus two bulb-less render lights gi1 and gi21 (show_bulb_mesh=false, withheld for lack of physical "
		"socket evidence so 2 of the 21 playfield sockets remain unlocated while physical.quantity stays 33) and Opto1 (a Pit Lock opto LED "
		"indicator, excluded); note Zedonius 1.01 drives aGILights from a GetBalls "
		"timer rather than GICallback, whereas ancestral JPSalas 1.2.0 properly binds GICallback. Note that Page 78's overall #44 parts summary "
		"(54 Clear + 7 Yellow #44 bulbs across 57 small bayonet sockets) exceeds the 16 controlled #44 plus 29-31 G.I. #44 bulbs reconciled from "
		"DR. 5 and Page 109, consistent with Page 109's footnote that G.I. bulb quantities may change during production. Placements stay observed "
		"because Page 109 is a mirrored bottom wiring sheet without calibrated controls."
	)
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE, VPX_TABLE_SOURCE, VPX_ANCESTRAL_SOURCE, RUNTIME_SOURCE),
		aliases=[{"namespace": "pinmame.gi", "value": "0"}],
		physical={"location": "playfield, back panel and coin door", "quantity": 33, "notes": notes},
		wiring={"board": "Whitestar I/O Power Driver board 520-5137-01 G.I. relay", "power_wire": "YEL / YEL-WHT 5.7v AC through F24-F27", "power_connection": "J14/J15", "nominal_voltage_v": 5.7, "voltage_type": "ac"},
		spatial={"status": "observed", "placements": placements},
	)]


def displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd", "label": "Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32,
		"physical_location": "cabinet_or_service",
		"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE),
		"spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE),
	}]


# --- Mechanisms ----------------------------------------------------------------------------------------
def _mechanism(suffix: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, refs: tuple[str, ...], assembly: str | None = None, status: str = "validated") -> dict[str, Any]:
	result: dict[str, Any] = {"id": f"mechanism.{suffix}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior}
	if assembly:
		result["assembly_part_number"] = assembly
	result["provenance"] = provenance(status, *refs)
	return result


def mechanisms() -> list[dict[str, Any]]:
	common = (MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE)
	run = common + (RUNTIME_SOURCE,)
	s = switch_id
	q = q_output_id
	return [
		_mechanism("trough-and-under-trough", "4-ball trough with under-trough track exit popper", "kicker", [q(1), q(7)], [s(11), s(12), s(13), s(14), s(15), s(30)],
			"Drained balls drop into Plastic Under-Trough 545-6230-00 beneath the perimeter track, close Track Exit Popper switch 30, and are kicked "
			"by Q7 (500-6850-00) into the raised 4-ball trough (500-6318-24-86, updated with longer scoop screws in SB #161). Four balls rest on roller "
			"switches 11-13 and VUK opto 14; Q1 kicks past stacking opto 15 into the shooter lane. Both trough optos are normally open (Page 115); "
			"holding 15 at 1 with four balls on 11-14 draws repeated Q1 and Q2 kicks.",
			run + (BULLETINS_SOURCE,), assembly="500-6318-24-86"),
		_mechanism("shooter", "Ball shooter and auto launch", "kicker", [q(2)], [s(16)],
			"A served ball rests on shooter-lane switch 16 (500-6930-00). The player launches it with manual plunger 500-6146-00-04N or the ROM fires "
			"Auto Launch Q2 (500-6091-00 / 500-6092-02B, 24-940) directly into the perimeter race track (1-way gate bracket updated in SB #161).",
			run + (BULLETINS_SOURCE,), assembly="500-6091-00"),
		_mechanism("race-track-accelerators", "Perimeter race track upper and lower ball accelerators", "other", [q(20), q(26), q(25)], [s(48), s(47), s(37), s(35), s(34)],
			"Electromagnetic ball accelerators driven by Playfield Triple Aux Driver Board 520-5235-03 (coils 090-5071-00) and Playfield OPTO Amp "
			"boards 520-5239-01 (all optos normally open; ground harness noted in SB #158). Upper 1-coil accelerator (assembly 500-6915-00): ball "
			"crosses bottom opto H0 (48) then top opto H1 (47), triggering Q20. Lower 2-coil accelerator (Page 95 lists left 2-pin 500-6915-00 and "
			"right 3-pin 500-6915-01, while Page 153 lists Qty. 3 2-pin 500-6915-00): counterclockwise ball crosses L0 (37) -> L1 (35) -> left lower "
			"magnet (ROM public 26) -> L2 (34) -> right lower magnet (ROM public 25), verified identically across nas301 (3.01), nas400 (4.00) and "
			"nascar (4.50). Mechanism provenance stays conflicted while conflict.lower-accelerator-magnets-25-26-swap between the manual/scripts and "
			"the ROMs remains open.",
			run + (BULLETINS_SOURCE, RUNTIME_NAS301_SOURCE, RUNTIME_NAS400_SOURCE), assembly="500-6915-00", status="conflicted"),
		_mechanism("track-exit-diverters", "Left and right track exit diverters", "diverter", [q(22), q(21)], [],
			"Two 26-1200 coil-driven diverters along the perimeter race track (Pages 92-93): Left Track Exit Diverter Q22 (assembly ref. "
			"500-6842-00 Items 1-12, flat blade subassembly 515-7430-00) and Right Track Exit Diverter Q21 (assembly ref. 500-6842-01 Items 1-12, "
			"curved blade subassembly 515-7431-00; Page 93 inset misprints Q22 on the coil body). Neither diverter has a position switch.",
			run),
		_mechanism("car-target-garage", "Car target (garage) up-down scoop and VUK", "toy", [q(14), q(5), q(6)], [s(39), s(40), s(36), s(52)],
			"Center Test Car target (40) and flanking standups (36 x2) guard the Garage VUK scoop (52, Q6 kicker). Per the manual (Page 98) and "
			"retained VPX tables, at rest the car is down, closing Car Mech Down switch 39 (initial_active); Q14 (22-1080 Garage Raise) lifts "
			"and latches the car up (opening 39) to expose the scoop, and Q5 (23-800 Garage Release; pulse strength reduced in CPU 3.40+ per "
			"SB #160 and latch lubrication recommended in SB #161) releases the latch so the car drops back down and recloses 39. In "
			"nascar-gameplay, with switch 39 initialized closed and opened/reclosed by the scenario, hitting Test Car (40) and later supplying "
			"switch 39 reclosure drove Q14 and Q5 (supplying switch 39 open alone fired neither output).",
			run + (BULLETINS_SOURCE,)),
		_mechanism("truck-motor-and-ramps", "Back-panel rotating car motor, truck kicker and right ramp diverter", "motorized", [q(4), q(3), q(13)], [s(20), s(21), s(23), s(24)],
			"Back-panel 20v DC motor Q4 (041-5093-00, 10 RPM) drives the 'Windmill' impact plate (535-9527-00) inside the hauler at the top of "
			"the Left Ramp (opto 20 reports car position; a ball passing up the Left Ramp breaks opto 21's beam, asserting public switch 21 while "
			"present). Per the Functionality Test (PDF 15-16, Steps 13-16 and "
			"24), during ordinary play the car spins: hitting the spinning car awards 'move up 1 position' and rolls the ball back against the "
			"wire gate and left into Pit Lane, while missing the spinning car sends the ball into Truck Ramp Kicker (23, Q3) behind the back "
			"panel, which kicks it onto the Right Ramp, where Right Ramp gate (24) and Right Ramp Diverter Q13 (32-1800; misprinted Q21 on Pages "
			"100-101) direct it toward the left flipper. During the Multiball lock sequence (Step 24, after lighting all 4 RACE letters), the "
			"rotating assembly parks itself across the Left Ramp to block and deflect the first two lock shots into Pit Lane (where both stay "
			"locked), then moves clear so the third Left Ramp shot enters the rear kicker (23, Q3) to start Multiball.",
			run),
		_mechanism("pit-lock", "Pit lane 3-ball lock with 2-post diverter", "gate", [q(27), q(28)], [s(32), s(27), s(28)],
			"2-Post Ball Diverter 500-6837-00 in the left Pit Lane holds up to three balls on Pit Lock Bottom Opto (32), Pit Lock Middle (27) and Pit "
			"Lock Top (28) behind independent 26-1200 release posts: Q28 (Right post) releases a ball back onto the main playfield, and Q27 (Left "
			"post) releases a locked ball onto the outer race track during Multiball (PDF 15-16). In nascar-gameplay, a ball on 32 drew Q28 kicks.",
			run, assembly="500-6837-00"),
		_mechanism("midway-eject-and-sign", "Midway eject VUK and oscillating Hot Dog sign", "kicker", [q(8), q(29)], [s(29)],
			"Left playfield Eject VUK 500-6846-00 (switch 29, Q8 26-1200 kicker; fired in gameplay) paired beside the Hot Dog / Midway sign drive "
			"500-6845-00 (Q29 32-1800 mini-coil oscillating the spring arm and sign above playfield).",
			run, assembly="500-6846-00"),
		_mechanism("inner-orbit-post", "Inner orbit up/down post", "gate", [q(23)], [],
			"Top Orbit Ball Deflector 500-6841-00 at upper center: 26-1200 coil Q23 raises/lowers the orbit post to trap balls in the inner orbit. "
			"No position switch; confirmed in Single Coil Test step 23.",
			run, assembly="500-6841-00"),
		_mechanism("drop-targets", "3-bank drop targets", "drop_target_bank", [q(12)], [s(17), s(18), s(19)],
			"Assembly 500-6794-01-86 on the right side: Top (17), Middle (18) and Bottom (19) drop targets with single 25-1240 reset coil Q12. In "
			"nascar-gameplay, completing all three targets automatically fired Q12.",
			run, assembly="500-6794-01-86"),
		_mechanism("captive-newton-ball", "Captive Newton ball", "other", [], [s(38)],
			"Passive two-ball captive steel ball assembly on the right side (PDF 83 / Page 64: plate bracket 535-9523-00 and wire-form retainer "
			"535-9522-00 holding two of the six total steel balls) driving into Captive Ball Standup switch 38 (500-5232-06); no coil actuator.",
			common),
		_mechanism("lower-flippers", "Lower flippers", "other", [q(15), q(16)], ["switch.84-left-flipper-button", "switch.83-left-flipper-end-of-stroke", "switch.82-right-flipper-button", "switch.81-right-flipper-end-of-stroke"],
			"Left (500-6543-14) and right (500-6543-04) flipper assemblies with 23-1100 coils on one 50v supply. The CPU applies a 40 ms pulse on "
			"button closure then 1 ms every 12 ms while held; each N.C. EOS leaf opens ~1/16\" at full stroke and re-triggers 40 ms if forced closed. "
			"PinMAME publishes Q15 at 47/48 and Q16 at 45/46, and because FLIP_SOL(FLIP_L) includes FLIP_EOS(FLIP_L) in src/wpc/core.h, core_updateSw "
			"synthesizes and overwrites public EOS bits 81/83 every VBLANK from the flipper drive timers.",
			(MANUAL_SOURCE, CORE_SOURCE, RUNTIME_SOURCE, VPX_SCRIPT_SOURCE)),
		_mechanism("bumpers", "Three pop bumpers", "other", [q(9), q(10), q(11)], [s(49), s(50), s(51)],
			"Left (Q9/49), right (Q10/50) and bottom (Q11/51) pop bumpers with stack-blade switches (515-6459-09) and white #555 LEDs (lamps 7/15/23); "
			"each switch fired its own coil in nascar-gameplay.",
			run),
		_mechanism("slingshots", "Slingshots", "other", [q(17), q(18)], [s(59), s(62)],
			"Left (Q17/59) and right (Q18/62) slingshots (500-5849-00), 23-800 coils on 20v DC and two parallel blade contacts (180-5054-00) per side; "
			"each switch fired its own coil in nascar-gameplay.",
			run, assembly="500-5849-00"),
		_mechanism("uk-post-save", "UK Post Save ball deflectors and center post", "other",
			["device.aux1-uk-left-up-down-post-left-outlane-ball-deflector", "device.aux2-uk-center-up-down-post", "device.aux3-uk-right-up-down-post-right-outlane-ball-deflector"],
			[s(1), s(8)],
			"UK only: board 520-5068-01 drives left and right outlane ball deflectors (AUX 1/AUX 3, 500-5788-02) and center up/down post (AUX 2, "
			"500-6293-00) at public 33-35 (all three confirmed fired in nascar-single-coil-test steps 33-35). Controlled by UK cabinet buttons 1 and 8; "
			"omitted on standard machines.",
			(MANUAL_SOURCE, CORE_SOURCE, RUNTIME_SOURCE)),
	]


# --- Conflicts -----------------------------------------------------------------------------------------
def conflicts() -> list[dict[str, Any]]:
	return [{
		"id": "conflict.lower-accelerator-magnets-25-26-swap",
		"path": "outputs.device.q25-lower-accelerator-magnet-right",
		"description": (
			"The I/O Power Driver Board 520-5137-01 schematic (PDF 151-152: U4 1Q->Q25->J6-P1, U4 2Q->Q26->J6-P2) and PinMAME's shared se.c "
			"(se_solenoid_w, offset=3, solmaskno[3]=24, mapping bits 0..7 sequentially to public 25..32 with no per-game remapping) are strictly "
			"sequential, ruling out emulator latch-order translation as the cause. The official NASCAR service manual (DR. 6, DR. 7, Page 95 2-Coil "
			"Ball Accelerator, Page 106, Page 107, and Playfield Triple Aux Driver Board Pages 152-153) together with both retained VPX tables "
			"(Zedonius 1.01 and ancestral JPSalas 1.2.0) assign Q25 / ORG-BRN to Lower Accelerator Magnet Left (immediately after sw35) and Q26 / "
			"ORG-RED to Lower Accelerator Magnet Right (immediately after sw34). "
			"However, harness runs across the three tested NASCAR builds—launch V3.01 (nas301), V4.00 (nas400) and final V4.50 (nascar), three "
			"of the 12 cataloged variants—all prove "
			"the exact same contradiction between the ROM's own diagnostic captions and its output bits: Single Coil Test step 25 displays "
			"'#25 LOWER ACCEL MAGNET LEFT / VIO-RED ORG-BRN' (matching DR. 6) yet fires public 26, and step 26 displays '#26 LOWER ACCEL MAGNET "
			"RIGHT / VIO-RED ORG-RED' yet fires public 25; in gameplay on all three ROMs, a counterclockwise ball traversing L0 (sw37) -> L1 (sw35) "
			"fires public 26, and then traversing L2 (sw34) fires public 25. Note that the manual itself disagrees on magnet connector keying: Page "
			"95 specifies a 2-pin Left magnet assembly (500-6915-00) and a 3-pin Right magnet assembly (500-6915-01), whereas Page 153 lists "
			"'Magnet Assembly (Qty. 3) (500-6915-00)' and draws all three connectors 2-pin, so plug-swap exclusion is conditional on whether "
			"production machines actually fit the distinct 2-pin/3-pin connectors from Page 95; either way, consistency from launch V3.01 onward "
			"points toward either a factory-crossed harness/plug convention or a day-one firmware bit swap left unchanged across releases. This "
			"definition binds public 26 to Lower Accelerator Magnet Left (LeftMagnet) and public 25 to Lower Accelerator Magnet Right (BottomMagnet) "
			"so recreations match every tested NASCAR ROM's runtime firing order, while keeping board-side transistor/lead wiring on each output "
			"(with the wiring-vs-label tension noted on both devices), marking both outputs and mechanism.race-track-accelerators conflicted, and "
			"keeping their placements observed. "
			"Resolution path: inspect a production NASCAR machine in Single Coil Test #25 and #26, verify which physical connectors are fitted on "
			"the lower magnets (Page 95 2-pin/3-pin vs. Page 153 all 2-pin), and continuity-trace both channels (Q25 -> J6-P1 -> Triple Aux J1-3 -> "
			"J2-5 ORG-BRN; Q26 -> J6-P2 -> Triple Aux J1-2 -> J2-6 ORG-RED) to each magnet coil to establish whether production harnesses physically "
			"crossed Q25 and Q26."
		),
		"source_refs": [MANUAL_SOURCE, CORE_SOURCE, RUNTIME_SOURCE, RUNTIME_NAS301_SOURCE, RUNTIME_NAS400_SOURCE, VPX_SCRIPT_SOURCE, VPX_ANCESTRAL_SOURCE],
	}]


# --- Drivers -------------------------------------------------------------------------------------------
def drivers() -> list[dict[str, Any]]:
	catalog = load_json(ROOT / "catalog/pinmame.json")
	by_id = {driver["id"]: driver for driver in catalog["drivers"] if driver["id"] in DRIVER_IDS}
	if set(by_id) != set(DRIVER_IDS):
		raise RuntimeError(f"NASCAR driver family differs from the catalog: {sorted(set(DRIVER_IDS) ^ set(by_id))}")
	records = []
	for driver_id in sorted(DRIVER_IDS):
		source = by_id[driver_id]
		record = {key: source[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if source.get("clone_of"):
			record["clone_of"] = source["clone_of"]
		record["physical_compatibility"] = "identical"
		record["variant_notes"] = _driver_note(driver_id)
		records.append(record)
	return records


# --- Sources -------------------------------------------------------------------------------------------
def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def _excerpt_digests() -> dict[str, str]:
	return {path.name: _file_sha256(path) for path in sorted(EXCERPT_ROOT.glob("*")) if path.is_file()}


EXCERPT_FILE_HASHES = _excerpt_digests()

IMAGE_DERIVATIONS = {
	"switch-locations": f"{MANUAL_NAME} page 6, crop box 0.04,0.49,0.92,0.925, scanned page rendered at its native resolution (embedded image xref 83, 1088px across 7.25in), rendered at 150 dpi, grayscale, 1123x718 WebP quality 80",
	"lamp-locations": f"{MANUAL_NAME} page 7, crop box 0.11,0.5,0.96,0.925, scanned page rendered at its native resolution (embedded image xref 90, 1086px across 7.24in), rendered at 150 dpi, grayscale, 1084x702 WebP quality 80",
	"coil-flash-locations": f"{MANUAL_NAME} page 9, crop box 0.1,0.04,0.53,0.92, scanned page rendered at its native resolution (embedded image xref 1874, 528px across 3.52in), rendered at 150 dpi, grayscale, 549x1453 WebP quality 80",
	"gi-wiring": f"{MANUAL_NAME} page 136, crop box 0.11,0.09,0.96,0.91, born-digital page rendered for legibility (smallest type in region 1.0pt, targeting 11px glyphs), rendered at 360 dpi, capped to 2600px wide, grayscale, 2601x3247 WebP quality 80",
	"flipper-circuit": f"{MANUAL_NAME} page 139, crop box 0.05,0.04,0.96,0.92, born-digital page rendered for legibility (smallest type in region 5.0pt, targeting 11px glyphs), rendered at 158 dpi, grayscale, 1226x1535 WebP quality 50",
}


def _excerpt(name: str, locator: str, *, method: str = "manual", reviewed: bool = True, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	record: dict[str, Any] = {"id": f"excerpt.nascar.{name}", "locator": locator, "path": f"evidence/excerpts/{MACHINE_ID}/{name}.md", "sha256": EXCERPT_FILE_HASHES[f"{name}.md"]}
	if name in IMAGE_DERIVATIONS:
		record["image"] = f"evidence/excerpts/{MACHINE_ID}/{name}.webp"
		record["image_sha256"] = EXCERPT_FILE_HASHES[f"{name}.webp"]
		record["image_derivation"] = IMAGE_DERIVATIONS[name]
	record["method"] = method
	record["transcribed_by"] = credit
	record["reviewed"] = reviewed
	return record


def _manual_excerpts() -> list[dict[str, Any]]:
	return [
		_excerpt("switch-matrix", "PDF page 6, printed DR. 4, Switch Matrix Grid and dedicated-switch column (cross-checked against PDF 137 / Page 110 and PDF 229 Inside Back Cover)", method="manual", credit=TEXT_CREDIT),
		_excerpt("switch-locations", "PDF page 6, printed DR. 4, switch location drawing and Back Panel Motor Optos inset (lower half)"),
		_excerpt("lamp-matrix", "PDF page 7, printed DR. 5, Lamp Matrix Grid (cross-checked against PDF 137 / Page 110 and PDF 229 Inside Back Cover)", method="manual", credit=TEXT_CREDIT),
		_excerpt("lamp-locations", "PDF page 7, printed DR. 5, lamp location drawing and back-panel inset (lower half)"),
		_excerpt("coil-table", "PDF page 8, printed DR. 6, Coils Detailed Chart Table (cross-checked against PDF 133 / Page 106 and PDF 134 / Page 107)"),
		_excerpt("coil-flash-locations", "PDF page 9, printed DR. 7, Coil / Flasher Locations drawing and its notes"),
		_excerpt("gi-wiring", "PDF page 136, printed Section 5 page 109, General Illumination Circuit Detailed Wiring Diagram; with PDF page 3 (DR. 1) fuse chart"),
		_excerpt("flipper-circuit", "PDF page 139, printed Section 5 page 112, 2-Flipper Circuit Wiring Diagram"),
		_excerpt("cabinet-wiring", "PDF page 141, printed Section 5 page 114, Cabinet / Coin Door Wiring Diagram"),
		_excerpt("mechanism-assemblies", "PDF pages 79-85, 97-99, 101-131, 142, 151-152, 175-183 (printed pages 60-66, 78-80, 82-104, 115, 124-125, 148-156): switches, bulbs, major assemblies and PCBs"),
		_excerpt("game-operation", "PDF page 2 (inside front cover), PDF pages 15-16 (printed iii-iv, Operator Alert Functionality Test), and PDF pages 43-44 (printed 27-28, NASCAR Diagnostics TRAK/SEMI/CAR)"),
	]


def source_records() -> list[dict[str, Any]]:
	harness = load_json(ROOT / RUNTIME_EVIDENCE_PATH)
	runs = ", ".join(f"{raw['name']} (run.json SHA-256 {raw['sha256'][:12]}..., directory manifest {RUN_MANIFESTS[raw['name']][:12]}...)" for raw in harness["runtime"]["raw_runs"])
	harness_301 = load_json(ROOT / RUNTIME_NAS301_PATH)
	runs_301 = ", ".join(f"{raw['name']} (run.json SHA-256 {raw['sha256'][:12]}..., directory manifest {RUN_MANIFESTS_NAS301[raw['name']][:12]}...)" for raw in harness_301["runtime"]["raw_runs"])
	harness_400 = load_json(ROOT / RUNTIME_NAS400_PATH)
	runs_400 = ", ".join(f"{raw['name']} (run.json SHA-256 {raw['sha256'][:12]}..., directory manifest {RUN_MANIFESTS_NAS400[raw['name']][:12]}...)" for raw in harness_400["runtime"]["raw_runs"])
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for the nascar clone tree (" + ", ".join(sorted(DRIVER_IDS)) + "); source files at this revision fall under PinMAME's inherited old MAME license (see upstream LICENSE).",
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c lines 2348-2460 INITGAME(nascar, GEN_WS, se_dmd128x32, SE_BOARDID_520_5068_01) with FLIP_SW(FLIP_L) | "
				"FLIP_SOL(FLIP_L), swCol=0, lampCol=2, custSol=0, de_mSES3, input_ports_se, flags=0, and all 12 NASCAR ROM sets; src/wpc/se.c "
				"switch_r (~core_getSwCol), dedswitch_r, dip_r, se_solenoid_w (lines 668-683: sequential mapping on bits 25/26, Q15/Q16 masked off "
				"and published at 47/45), PWM bulb typing for nascar on 19 and 30-32 (lines 338-341), fast-flip byte at 0x04 -> public 15, "
				"G.I. relay at gi[0], 520-5068-01 ESTB latch at 33-35, ram_w memory-protect gate on -3; src/wpc/core.h FLIP_SOL(x) = "
				"(((x)<<24)|FLIP_EOS(x)) and src/wpc/core.c core_updateSw (synthesizing and overwriting lower-flipper EOS bits 81/83 from flipper "
				"drive timers). Cited files fall under PinMAME's inherited old MAME license (see upstream LICENSE)."
			),
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "controllers/pinmame/whitestar.json"),
			"locator": "Whitestar public switch (-3..0, 1-64, 81-88), DIP 1-8, solenoid 1-50, lamp 1-80 and GI 0 address rules and notes",
			"license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_IPDB_SOURCE, "kind": "human_review", "uri": IPDB_WAYBACK_URL, "sha256": IPDB_CAPTURE_SHA256,
			"acquired_at": "2026-12-22T17:07:00Z",
			"locator": (
				"Wayback Machine capture (2025-01-08) of IPDB machine 5093 'NASCAR' (Stern Pinball, August 2005, model I-0086, Whitestar, "
				"designed by Pat Lawlor); retained at external:pinmame-review-artifacts/nascar-2005/ipdb-5093.html."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors; archived by Internet Archive",
		},
		{
			"id": IDENTITY_OPDB_SOURCE, "kind": "human_review", "uri": "internal:families/opdb/g5ywx.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "families/opdb/g5ywx.json"),
			"locator": (
				"Committed OPDB family G5YWX (derived from latest-opdb.json snapshot 690f784a7968987e39ef20e1aff7bd15ea0d67385bafb5556a027802d2032c93) "
				"and machines/opdb_id.csv mapping all 12 nas* drivers to OPDB G5YWX-MQ4VW (IPDB 5093), separate from Grand Prix (G5YWX-MDxXX) and "
				"Dale Jr. (G5YWX-MQj9k)."
			),
			"license": "NOASSERTION", "attribution": "Open Pinball Database contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": f"external:{MANUALS_DIRECTORY}/{MANUAL_NAME}", "original_filename": MANUAL_NAME,
			"sha256": MANUAL_SHA256, "acquired_at": "2026-12-16T08:15:00Z",
			"locator": (
				"Stern NASCAR Pinball Game Service Manual (SPI PN 780-5086-00, July/August 2005, 230 pages, born-digital with embedded raster "
				f"playfield location diagrams). Official download {MANUAL_URL}. Covers DR. 1-10 front matter, diagnostics, backbox/cabinet/playfield "
				"parts, major assemblies, coil/GI/flipper/cabinet/opto/aux/I/O wiring and schematics."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Stern Pinball, Inc.",
			"excerpts": _manual_excerpts(),
		},
		{
			"id": BULLETINS_SOURCE, "kind": "manual", "uri": f"external:{MANUALS_DIRECTORY}/sb160.pdf", "original_filename": "sb160.pdf",
			"sha256": SB160_SHA256, "acquired_at": "2026-12-16T08:20:00Z",
			"locator": (
				f"Four official Stern Pinball Service Bulletins for NASCAR retained under {MANUALS_DIRECTORY}: "
				f"SB #158 (sb158.pdf, SHA-256 {SB158_SHA256}, 2-pin OPTO ground connector), "
				f"SB #159 (sb159.pdf, SHA-256 {SB159_SHA256}, T-nut cover & target foam kit 502-5042-00), "
				f"SB #160 (sb160.pdf, SHA-256 {SB160_SHA256}, CPU V3.40+ reducing Coil #5 Garage Release strength), and "
				f"SB #161 (sb161.pdf, SHA-256 {SB161_SHA256}, Enter/Exit Scoop & 1-Way Gate kit 502-5048-86 + Garage Latch Magnalube)."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Stern Pinball, Inc.",
			"excerpts": [_excerpt("service-bulletins", "Official Stern Service Bulletins #158-#161 (August 2005 - March 2006)")],
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "known_working": True,
			"uri": "external:pinmame-vpx-sources/stern/nascar-2005/" + quote(TABLE_NAME),
			"original_filename": TABLE_NAME, "sha256": TABLE_SHA256,
			"locator": (
				"Retained Zedonius 1.01 / PMDsurround 1.02 VPX 10.4 recreation (derived from JPSalas VP10 1.0). Exact playfield bounds are "
				f"{TABLE_BOUNDS}; normalized coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}. Chosen over ancestral JPSalas 1.2.0 "
				"for spatial geometry because it aligns CHAMP #1 lamps l31-l71 vertically matching DR. 5 and models Rotor, Flag, FlasherT1/T2/T4, "
				"Light l32 and 19 bulb-mesh playfield GI Lights (gi2-gi20; bulb-less render lights gi1 and gi21 are withheld). Placement seed: "
				"tools/seeds/stern/nascar-2005-spatial.json (transformed Primitive Flag world-space mesh bounds from retained vpxtool export obj "
				f"--units vpu export, SHA-256 {WORLD_OBJ_SHA256})."
			),
			"license": "NOASSERTION", "attribution": "JPSalas and Zedonius (table authors)", "rights": "NOASSERTION",
		},
		{
			"id": VPX_SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True,
			"uri": "external:pinmame-vpx-sources/stern/nascar-2005/extracted-zedonius-1.01/script.vbs",
			"original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": (
				"Embedded script extracted from the retained Zedonius 1.01 table: Const cGameName = \"nascar\", LoadVPM \"01560000\", "
				"\"SEGA.VBS\", 3.26, HandleMechanics = 0, bsTrough/bsVLock/bsL/bsT/dtR/bsC/bsTE, SolCallback table and NFadeL lamp calls. "
				"Documented table defects: replaces GICallback with a GetBalls timer, collides NFadeL 130/131/132 with l60b/l60a/l40, and "
				"binds Q25/Q26 in manual order opposite to the 4.50 ROM."
			),
			"license": "NOASSERTION", "attribution": "JPSalas and Zedonius (table authors)", "rights": "NOASSERTION",
			"excerpts": [_excerpt("vpx-script-bindings", "Every controller-binding line of extracted-zedonius-1.01/script.vbs plus comparison against ancestral JPSalas 1.2.0", credit="curator, quoted from the script file")],
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table",
			"uri": "external:pinmame-vpx-sources/stern/nascar-2005/extracted-zedonius-1.01.manifest.json",
			"locator": (
				"Canonical manifest covering every sorted relative POSIX path, byte size and SHA-256 under extracted-zedonius-1.01; manifest SHA-256 "
				f"{EXTRACTION_MANIFEST_SHA256}; {EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes, extracted with vpxtool from the "
				f"retained Zedonius 1.01 table. Bounds are {TABLE_BOUNDS}."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": VPX_ANCESTRAL_SOURCE, "kind": "vpx_table", "known_working": True,
			"uri": "external:pinmame-vpx-sources/stern/nascar-2005/" + quote(ANCESTRAL_TABLE_NAME),
			"original_filename": ANCESTRAL_TABLE_NAME, "sha256": ANCESTRAL_TABLE_SHA256,
			"locator": (
				f"Retained ancestral JPSalas 1.2.0 VPX 10.21 table (embedded script SHA-256 {ANCESTRAL_SCRIPT_SHA256}). Preserves GICallback "
				"(line 1027) and separate flasher objects f19/f30*/f31*/f32, while placing CHAMP #1 lamps l31-l71 horizontally and omitting Rotor "
				"and Flag primitives. Corroborates controller bindings and explains Zedonius 1.01's script regressions."
			),
			"license": "NOASSERTION", "attribution": "JPSalas (table author)", "rights": "NOASSERTION",
		},
		{
			"id": VPX_CORPUS_SOURCE, "kind": "vpx_script",
			"uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{VPX_CORPUS_REVISION}/" + quote("special_audiopan_and_audiofade_patched/Nascar (Stern 2005) v1.17.vbs", safe="/"),
			"revision": VPX_CORPUS_REVISION, "sha256": CORPUS_SCRIPT_SHA256,
			"locator": (
				"Pinned vpxtable_scripts corpus script for NASCAR v1.17 (alongside the corpus copy of 1.01_PMDsurround 1.02); corroborates "
				"the same JPSalas/Zedonius lineage controller bindings."
			),
			"license": "NOASSERTION", "attribution": "Table authors credited in the script; vpxtable_scripts contributors",
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/libraries/vpinmame-3.61/sega.vbs",
			"original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": (
				"VPinMAME Sega/Stern Whitestar script library loaded by both retained tables, retained beside core.vbs "
				f"(SHA-256 {VPM_CORE_SHA256}). Defines GameOnSolenoid = 15, swBlack 0 / swGreen -1 / swRed -2 / swMemoryProtect -3, "
				"swStartButton 54, swTilt 56, swSlamTilt 55, swCoin3 4 / swCoin1 5 / swCoin2 6, swLRFlip 82, swLLFlip 84, swURFlip 81, "
				"swULFlip 83, and the country DIP form."
			),
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs constants (lines 20-39), DIP form (lines 52-69) and key handlers (lines 71-139)", credit="curator, quoted from the library file")],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/nascar.zip", "revision": "4.50", "sha256": ROM_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive whose members match the pinned nascar 4.50 ROM set in segames.c (nascpua.450, nasdspa.400, sound U7/U17/U21/U36); used to identify the ROM the harness booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Stern Pinball game code; ROM bytes remain external",
		},
		{
			"id": ROM_NAS301_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/nas301.zip", "revision": "3.01", "sha256": ROM_NAS301_SHA256,
			"locator": "User-authorized read-only archive for launch firmware nas301 (CPU 3.01); booted to verify whether lower-magnet public 25/26 firing matches 4.50. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Stern Pinball game code; ROM bytes remain external",
		},
		{
			"id": ROM_NAS400_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/nas400.zip", "revision": "4.00", "sha256": ROM_NAS400_SHA256,
			"locator": "User-authorized read-only archive for nas400 (CPU 4.00); booted to verify whether lower-magnet public 25/26 firing matches 3.01 and 4.50. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Stern Pinball game code; ROM bytes remain external",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH}", "revision": PINMAME_REVISION,
			"sha256": _file_sha256(ROOT / RUNTIME_EVIDENCE_PATH),
			"locator": (
				f"Four hash-pinned LibPinMAME harness runs of nascar 4.50 (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}..., built from "
				f"{PINMAME_REVISION[:8]}) from empty NVRAM with built-in mechanisms off: {runs}. Scenarios under tools/harness-scenarios/whitestar; "
				"tools/nascar_runtime_evidence.py derives the committed per-step transitions and pins DMD frames via tools/seeds/stern/nascar-2005-frame-readings.json."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		},
		{
			"id": RUNTIME_NAS301_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_NAS301_PATH}", "revision": PINMAME_REVISION,
			"sha256": _file_sha256(ROOT / RUNTIME_NAS301_PATH),
			"locator": (
				f"Two hash-pinned LibPinMAME harness runs of launch firmware nas301 (CPU 3.01) from empty NVRAM with built-in mechanisms off: "
				f"{runs_301}. Confirms Single Coil Test #25->public 26 / #26->public 25 and gameplay sw35->26 / sw34->25 match nascar 4.50."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		},
		{
			"id": RUNTIME_NAS400_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_NAS400_PATH}", "revision": PINMAME_REVISION,
			"sha256": _file_sha256(ROOT / RUNTIME_NAS400_PATH),
			"locator": (
				f"Two hash-pinned LibPinMAME harness runs of nas400 (CPU 4.00) from empty NVRAM with built-in mechanisms off: "
				f"{runs_400}. Confirms Single Coil Test #25->public 26 / #26->public 25 and gameplay sw35->26 / sw34->25 match nas301 and nascar 4.50."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		},
		{
			"id": CALLOUT_SOURCE, "kind": "human_review", "uri": "internal:tools/seeds/stern/nascar-2005-callouts.json", "sha256": _file_sha256(CALLOUT_SEED_PATH),
			"locator": (
				"2026-12-16 factory location-drawing callout check of PDF 6, 7 and 9 (DR. 4, DR. 5 and DR. 7): every control and callout read "
				"directly from 2x gridded renders of the committed excerpt crops and visually verified against overlay PNGs; a table placement whose "
				"own callout lands within 0.07 normalized under both fits is validated (tools/drawing_callouts.py). Reads, overlays and the generator "
				"are retained under review-artifacts/nascar-2005/callout-check with a pinned manifest."
			),
			"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
		},
	]


# --- Build ---------------------------------------------------------------------------------------------
def build() -> dict[str, Any]:
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "NASCAR", "manufacturer": "Stern", "year": 2005, "kind": "physical_pinball", "model_number": "I-0086",
			"ipdb_id": 5093, "opdb_id": "G5YWX-MQ4VW",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx"},
		},
		"coverage": {
			"status": "partial",
			"missing": ["spatial_placement", "unresolved_conflicts"],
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
		"knowledge": {"path": "knowledge/stern/nascar-2005.md", "status": "complete"},
		"conflicts": conflicts(),
	}
	identifiers = [device["id"] for device in definition["inputs"] + definition["outputs"]]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"NASCAR device identifiers are not unique: {duplicates}")
	known = set(identifiers)
	for mechanism in definition["mechanisms"]:
		unknown = [item for item in mechanism["actuators"] + mechanism["sensors"] if item not in known]
		if unknown:
			raise RuntimeError(f"NASCAR mechanism {mechanism['id']} names unknown devices: {unknown}")
	drawing_callouts.apply_to_definition(definition, _callout_seed(), CALLOUT_SOURCE)
	return definition


# --- Extraction manifest -------------------------------------------------------------------------------
def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"NASCAR retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest", "version": 1,
		"files": [{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)} for path in paths],
	}


def configured_vpx_sources_root(*, required: bool) -> Path | None:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		if required:
			raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained NASCAR extraction")
		return None
	return Path(value).expanduser().resolve()


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"NASCAR retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)):
		raise RuntimeError("NASCAR retained extraction manifest does not match the files under the extraction")
	files = actual["files"]
	identity = (len(files), sum(int(item["size"]) for item in files), hashlib.sha256(canonical_bytes(actual)).hexdigest())
	if identity != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise RuntimeError(f"NASCAR retained extraction identity mismatch: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")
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
		spatial = device.get("spatial")
		if spatial is None:
			if device["availability"] in {"used", "optional"}:
				without.append(device["id"])
			continue
		if spatial["status"] == "not_applicable":
			not_applicable_count += 1
			continue
		statuses[spatial["status"]].append(device["id"])
	seed = _callout_seed()
	check = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed.get("limit", drawing_callouts.LIMIT))
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {
			"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": f"x/{PLAYFIELD_WIDTH:g}; 0=left, 1=right", "y": f"y/{PLAYFIELD_HEIGHT:g}; 0=rear/backglass, 1=apron/player",
		},
		"source_hashes": {
			"table_sha256": TABLE_SHA256, "embedded_script_sha256": SCRIPT_SHA256, "world_obj_sha256": WORLD_OBJ_SHA256,
			"manual_sha256": MANUAL_SHA256, "spatial_seed_sha256": _file_sha256(SPATIAL_SEED_PATH),
			"callout_seed_sha256": _file_sha256(CALLOUT_SEED_PATH),
		},
		"world_obj_export": _spatial_seed()["table"]["world_obj_export"],
		"extraction": {
			"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "total_bytes": EXTRACTION_TOTAL_BYTES, "manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			"manifest_uri": "external:pinmame-vpx-sources/stern/nascar-2005/extracted-zedonius-1.01.manifest.json", "source_ref": VPX_EXTRACTION_SOURCE,
		},
		"drawing_callout_check": drawing_callouts.summary(seed, check, "tools/seeds/stern/nascar-2005-callouts.json", _file_sha256(CALLOUT_SEED_PATH)),
		"placement_status": {name: sorted(items) for name, items in statuses.items()},
		"not_applicable_device_count": not_applicable_count,
		"without_placements": sorted(without),
		"projection_classes": {
			"switch": "The centre of the VPX object the embedded script binds to each switch (trigger, gate, spinner, wall target, kicker, slingshot wall, bumper). Trough switches 11-15 are projected onto BallRelease, Track Exit Popper 30 onto Drain, Windmill Motor Opto 20 onto Rotor, Car Mech Down 39 onto TestCar, and EOS contacts 81/83 onto their flippers.",
			"lamp": "The centre of the insert Light each lamp's NFadeL call drives (all 80 playfield bulb placements across lamps 1-78, including l8a/l8b and l60a/l60b).",
			"solenoid": "The kicker, plunger, bumper, slingshot wall, flipper, diverter, magnet trigger, post wall, primitive or modelled flasher dome the script binds. Garage Release (Q5) and Garage Raise (Q14) project onto TestCar, 3-Bank Reset (Q12) onto sw18, Track Exit Popper (Q7) onto Drain, and Midway Sign (Q29) onto the transformed world-space mesh bounds center of Primitive Flag (from the retained vpxtool export obj --units vpu export). For Q30/Q31 only the modelled Mini-Mars domes (FlasherT1/FlasherT2) are placed; table render lights f30a/f31a have is_bulb_light=false and show_bulb_mesh=false (withheld), the third Q30/Q31 bulbs and upper Q32 Test Car flasher lie outside DR. 7's 5-control bumper/flipper convex hull, and the lower Q32 bulb (inside the hull) is withheld together with its pair so Q32 carries no partial unmodelled placement.",
			"gi": "The 19 gi2-gi20 Light members of aGILights with show_bulb_mesh=true (excluding Opto1 and bulb-less render lights gi1 and gi21); observed only. Reconciling all 33 standard US GI bulbs (physical.quantity = 33): 19 placed playfield bulbs + 2 unlocated playfield sockets (21 playfield total) + 10 unlocated rear-panel sockets on F27 + 2 US coin-door cabinet bulbs on F26.",
		},
		"unresolved_geometry": [
			"Lower accelerator magnets Q25 and Q26 carry open conflict conflict.lower-accelerator-magnets-25-26-swap against DR. 7 and stay observed.",
			"Trough switches 11-15, Windmill Motor Opto 20, Track Exit Popper 30/Q7, Car Mech Down 39, EOS 81/83, Garage Raise/Release Q14/Q5, 3-Bank Reset Q12 and Midway Sign Q29 are projections onto mechanism objects and stay observed.",
			"Six flasher bulbs remain unlocated while preserving physical.quantity (Q30: 3, Q31: 3, Q32: 2): Q30/Q31 second bulbs (table lights f30a/f31a have is_bulb_light=false and show_bulb_mesh=false, lacking physical socket geometry), Q30/Q31 third bulbs and the upper Q32 Test Car bulb (outside DR. 7's 5-control bumper/flipper hull without distinct light objects in Zedonius 1.01), and the lower Q32 bulb (inside the hull, withheld together with its upper pair so Q32 has no spatial record).",
			"Optional UK AUX posts 33-35 are absent from DR. 7 and the US table (only uncalibrated thumbnails appear on Page 104) and carry no placement record.",
			"Flipper coils, Auto Launch, Upper Accelerator Magnet, lower accelerator optos 34/35/37 and other placements listed in the drawing callout check exceed 0.07 normalized on DR. 4/DR. 7 and stay observed.",
			"General Illumination (33 standard US bulbs total): Page 109 is a mirrored bottom wiring layout without calibrated controls, so the 19 bulb-mesh playfield GI placements (gi2-gi20) stay observed while 2 of the 21 playfield sockets remain unlocated (table lights gi1 and gi21 have show_bulb_mesh=false and lack socket evidence), 10 rear-panel GI bulbs on F27 (6 Clear + 4 Yellow #44) remain unlocated (no calibrated back-panel elevation coordinates), and 2 US coin-door bulbs on F26 are cabinet/service bulbs outside the playfield plane.",
		],
		"promotion_decision": "partial: every used device except Q32 Test Car Flashers (X2) has a placement or a controlled not-applicable record (while Q32 and the three optional UK AUX posts omit spatial records, bulbs 2-3 of Q30/Q31 remain unlocated, and GI leaves 2 playfield sockets and 10 rear-panel sockets unlocated alongside 2 coin-door bulbs); conflict.lower-accelerator-magnets-25-26-swap, mechanism projections, unlocated flasher/GI bulbs, unvalidated offsets and observed GI keep spatial_placement and unresolved_conflicts in coverage.missing.",
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	obj = report["world_obj_export"]
	obj_checks = ", ".join(f"{item['table_object']}/{item['obj_object']} offset {item['offset']:.6f}" for item in obj["control_cross_check"])
	lines = [
		"# NASCAR (Stern, 2005) spatial blockers", "",
		f"Retained VPX SHA-256 `{TABLE_SHA256}`; script `{SCRIPT_SHA256}`; {EXTRACTION_FILE_COUNT}-file extraction manifest `{EXTRACTION_MANIFEST_SHA256}`; world-space OBJ export `{obj['path']}` (`{obj['sha256']}`, verified against table bumper controls: {obj_checks}); manual `{MANUAL_SHA256}`.", "",
		f"Bounds: `{TABLE_BOUNDS}`. Every canonical coordinate is x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g} rounded to at most six places.", "",
		"## Placement status", "",
	]
	for name, items in report["placement_status"].items():
		lines.append(f"- `{name}`: {len(items)} devices")
	lines += [f"- controlled `not_applicable` records: {report['not_applicable_device_count']}", f"- used/optional devices with no placement record: {len(report['without_placements'])}", ""]
	lines += [f"  - `{item}`" for item in report["without_placements"]]
	lines += ["", "## Projection classes", ""]
	lines += [f"- **{name}:** {text}" for name, text in report["projection_classes"].items()]
	check = report["drawing_callout_check"]
	lines += ["", "## Drawing callout check", "", f"{check['rule']} It validates {check['validated']} of the {check['checked']} table placements it checks ([seed](../../../{check['seed']})); the rest keep their observed status:", ""]
	for placement_id, item in check["not_validated"].items():
		if "control_offset" in item:
			lines.append(f"- `{placement_id}`: callout {item['label']} on {item['page']}, {max(item['control_offset'], item['callout_offset']):.3f} normalized away.")
		else:
			lines.append(f"- `{placement_id}`: callout {item['label']} on {item['page']}, {item['reason']}.")
	lines += ["", "## Unresolved physical geometry", ""]
	lines += [f"- {item}" for item in report["unresolved_geometry"]]
	lines += ["", "## Promotion decision", "", report["promotion_decision"], ""]
	return "\n".join(lines)


# --- Generation ----------------------------------------------------------------------------------------
def generate(root: Path = ROOT) -> Path:
	if AUTHOR_READY_PATH.exists():
		raise RuntimeError(f"Refusing to overwrite an author-ready NASCAR artifact: {AUTHOR_READY_PATH}")
	definition = build()
	write_json(PARTIAL_PATH, definition)
	report = build_spatial_report(definition)
	write_json(SPATIAL_REPORT_PATH, report)
	write_text(SPATIAL_REPORT_MARKDOWN_PATH, render_spatial_report(report))
	KNOWLEDGE_PATH.write_bytes(KNOWLEDGE_SEED_PATH.read_bytes())
	return PARTIAL_PATH


def check(root: Path = ROOT) -> None:
	if AUTHOR_READY_PATH.exists():
		raise RuntimeError(f"Stale NASCAR author-ready artifact: {AUTHOR_READY_PATH}")
	definition = build()
	report = build_spatial_report(definition)
	expected = (
		(PARTIAL_PATH, canonical_bytes(definition)),
		(SPATIAL_REPORT_PATH, canonical_bytes(report)),
		(SPATIAL_REPORT_MARKDOWN_PATH, render_spatial_report(report).encode("utf-8")),
		(KNOWLEDGE_PATH, KNOWLEDGE_SEED_PATH.read_bytes()),
	)
	for path, content in expected:
		if not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"NASCAR deterministic artifact drift: {path}")
	print("NASCAR definition, knowledge note and spatial report match the deterministic curator.")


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
		print(f"NASCAR extraction manifest written: {write_extraction_manifest(source_root)}")
	elif args.verify_extraction:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		verify_extraction_manifest(source_root)
		print("NASCAR retained extraction matches its pinned manifest identity.")
	elif args.check:
		check(ROOT)
	else:
		print(f"Wrote {generate(ROOT)}")


if __name__ == "__main__":
	main()
