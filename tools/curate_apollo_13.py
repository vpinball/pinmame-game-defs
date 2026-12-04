"""Curate the physical Sega Apollo 13 (1995) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and reads one committed seed, the placements (the retained table's object coordinates, rebuilt by
tools/apollo_13_spatial_seed.py), so regeneration reproduces the canonical artifact byte-for-byte without reading the
external evidence roots. ``--check`` refuses drift, and ``--regenerate`` is the only path that writes the definition,
its knowledge note and its spatial report.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
from pathlib import Path
from typing import Any
from urllib.parse import quote

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text


ROOT = Path(__file__).resolve().parents[1]

MACHINE_ID = "sega.apollo-13.1995"
PARTIAL_PATH = ROOT / "machines/partial/sega/apollo-13-1995.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/sega/apollo-13-1995.json"
KNOWLEDGE_PATH = ROOT / "knowledge/sega/apollo-13-1995.md"
KNOWLEDGE_SEED_PATH = ROOT / "tools/seeds/sega/apollo-13-1995.md"
SPATIAL_SEED_PATH = ROOT / "tools/seeds/sega/apollo-13-1995-spatial.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/sega/apollo-13-1995.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/sega/apollo-13-1995.md"
RUNTIME_PATHS = {
	"apollo13": "evidence/runtime/whitestar/apollo-13-apollo13-gameplay.json",
	"apollo2": "evidence/runtime/whitestar/apollo-13-apollo2-gameplay.json",
	"apollo1": "evidence/runtime/whitestar/apollo-13-apollo1-gameplay.json",
}

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_SOURCE = "identity.sega.apollo-13.1995"
MANUAL_SOURCE = "manual.sega.apollo-13.1995"
MANUAL_ASSEMBLY_SOURCE = "manual.sega.apollo-13.1995.coil-assembly-pages"
VPX_TABLE_SOURCE = "vpx-table.apollo-13-vr-room-2-1-4"
VPX_SCRIPT_SOURCE = "vpx-script.apollo-13-vr-room-2-1-4"
VPX_EXTRACTION_SOURCE = "vpx-extraction.apollo-13-vr-room-2-1-4"
VPX_OBJ_SOURCE = "vpx-obj.apollo-13-vr-room-2-1-4"
VPX_CORPUS_SOURCE = "vpx-script.cfcf20d26bb30c91"
VPM_LIBRARY_SOURCE = "vpm-script-library.sega2-vbs"
RUNTIME_SOURCES = {"apollo13": "runtime.apollo-13.apollo13", "apollo2": "runtime.apollo-13.apollo2", "apollo1": "runtime.apollo-13.apollo1"}
ROM_SOURCES = {"apollo13": "rom.sega.apollo-13.5-01", "apollo2": "rom.sega.apollo-13.2-03", "apollo1": "rom.sega.apollo-13.1-00"}
RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
# Driver -> (ROM archive SHA-256, ROM set described, CPU version); tools/apollo_13_runtime_evidence.py pins the same archives.
ROM_ARCHIVES = {
	"apollo13": ("14d1d74b1694cab574699f3f11edcb9e672944b2018b836984689a20de39eff7", "apolcpu.501 CRC 5afb8801, a13dspa.500 CRC bf8e3249", "5.01"),
	"apollo2": ("960605d915a69257be8fe24ffa6e6b204ce9cb9d09c000fe1512a5d45feda1db", "a13cpu.203 CRC 4af048fc, a13dps.201 CRC ab97a71c", "2.03"),
	"apollo1": ("338d0f0ac3e01fee713e05d370a0c60be9cfd537a93dc4b73fc7e3c0c44a404c", "a13cpu.100 CRC 5971e956, a13dps.100 CRC 224f6149", "1.00"),
}
# Retained harness run directory -> SHA-256 of its manifest.json (tools/apollo_13_runtime_evidence.py pins the same values).
RUN_MANIFESTS = {
	"apollo13-gameplay": "dc17bd94d43a2b21685689afb9365ce1d67c7a17ccda075cab6d889f46df0d3a",
	"apollo2-gameplay": "e69dd62237162dad384fcaef8ef465bc9019a8d39cb0d0c378946d21b3864bd8",
	"apollo1-gameplay": "c3d0117e6478c039fe8616c53e4b3d69afd53b5c5a79364d2ae941fd804f00a1",
	"apollo13-dedicated-probe": "7fe8f1705336104930db37b3a731ad93df9d467ab416013509cadfee14eb85fa",
	"apollo2-dedicated-probe": "17b992764387f4704fd31dc5ddb114f6e467b0dedf7770a774c35a48305e6d6d",
	"apollo1-dedicated-probe": "d576f28417f9ae970b0541e15e246774a2fa86d52148e42d5b9cb1359a4d9011",
	"apollo13-trap-door-probe": "16bfc6d084d80c34811b78f89180ad1c7c5dcb1432fb9f75a729c6abca5d257a",
	"apollo2-trap-door-probe": "36ea6ae39aba039a7c619d48eeab483ce353853670f5883534c97ec1ee5cab69",
	"apollo1-trap-door-probe": "a7e1e0e5fc4a034b421264fc1e312dcaf911df7a2f296c4cfe182627eb544310",
	"apollo13-dedicated-in-play-probe": "5a1610e453dee1d5793ca2cd5b18d6af6b23ec819e5f22e0a5fecaf85315c1a4",
	"apollo2-dedicated-in-play-probe": "c26249d3edde70c3663940d0f005556db0ab5012e9366660893d37de12e779f4",
	"apollo1-dedicated-in-play-probe": "639ab696e10f077b694065de268ad81c824abdb17e97fd65845f293f6feab026",
}
# Driver -> when its gameplay run, its fault-state dedicated-input probe, its trap-door probe and its in-play dedicated-input
# probe wrote run.json (UTC).
RUN_TIMES = {
	"apollo13": ("2026-12-04T10:37:32Z", "2026-12-04T12:28:18Z", "2026-12-04T15:01:20Z", "2026-12-04T16:03:53Z"),
	"apollo2": ("2026-12-04T10:40:59Z", "2026-12-04T12:29:21Z", "2026-12-04T15:02:19Z", "2026-12-04T16:04:54Z"),
	"apollo1": ("2026-12-04T10:44:27Z", "2026-12-04T12:30:24Z", "2026-12-04T15:03:21Z", "2026-12-04T16:05:45Z"),
}
# When vpxtool git:v0.33.3 wrote the retained extraction's script.vbs and when the extraction manifest was written (UTC).
SCRIPT_EXTRACTED_AT = "2026-12-04T10:37:40Z"
EXTRACTION_MANIFEST_WRITTEN_AT = "2026-12-04T10:46:35Z"
# File modification times of the retained OBJ export and of the copied sega2.vbs and core.vbs.
OBJ_EXPORT_WRITTEN_AT = "2026-12-04T10:42:23Z"
VPM_LIBRARY_COPIED_AT = "2026-12-04T10:41:13Z"
ALL_RUNS = tuple(RUNTIME_SOURCES.values())
LATE_RUNS = (RUNTIME_SOURCES["apollo13"], RUNTIME_SOURCES["apollo2"])

TABLE_NAME = "Apollo 13 (Sega 1995) w VR Room v2.1.4.vpx"
TABLE_SHA256 = "c1b4a2343a4b1c0c92980c5b75b86bc25ef8191358d67de0ae4e6f2ff0814138"
TABLE_BYTES = 140562432
SCRIPT_SHA256 = "2d3c32b7a960e98d2532c18c577fb6bbdc2f65163b49c55a9858aad05f0c53e2"
CORPUS_SCRIPT_SHA256 = "cfcf20d26bb30c917cd5b765835df9e0026f49f9c182c4b8548484bf3d433177"
CORPUS_PATH = "Apollo 13 (Sega 1995) w VR Room v2.1.4.vbs"
VPX_CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
MANUAL_NAME = "Apollo_13_Manual.pdf"
MANUAL_SHA256 = "af6e169aab08c87d1b76f4136b0308842c1fce8f69c50c6efdaa7df509267e8c"
IPDB_PAGE_SHA256 = "f8381773e548c5aa6e4e4bb8d54fdd563823bc627a202e10362a076ddc21476e"
VPM_SEGA2_SHA256 = "5ed0bdcc659242a433c1003471417bdb3a73f22b3405b60eaee2f44ace31ba30"
VPM_CORE_SHA256 = "d18e10580b5aa94e42ab5fd10ed9b219b29bc44b89c04cf1f7f1a1140f572ec8"
PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2115.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2115"

EXTRACTION_FILE_COUNT = 2057
EXTRACTION_TOTAL_BYTES = 161358707
EXTRACTION_MANIFEST_SHA256 = "bf5074495482317586c01adb5a3afee154461da772cd12f0183cac55ac1f0004"
VPX_DIRECTORY = "sega/apollo-13-1995/vr-room-v2-1-4"
EXTRACTION_RELATIVE_PATH = Path(f"{VPX_DIRECTORY}/Apollo 13 (Sega 1995) w VR Room v2.1.4")
EXTRACTION_MANIFEST_RELATIVE_PATH = Path(f"{VPX_DIRECTORY}/extracted-vpxtool.manifest.json")
OBJ_EXPORT_RELATIVE_PATH = Path(f"{VPX_DIRECTORY}/world-obj-vpu/Apollo 13 (Sega 1995) w VR Room v2.1.4.obj")
OBJ_EXPORT_SHA256 = "bdccf2174327227c8d9af747110e91263c7bdb9d15250185f366f5495285e0b0"
# The Whitestar platform profile this record's controller facts were checked against. A change to the profile stops
# the curator until the record has been reviewed against it and this pin updated.
CONTROLLER_PROFILE_PATH = ROOT / "controllers/pinmame/whitestar.json"
CONTROLLER_PROFILE_SHA256 = "5b1684e64f6259cdfb5969b5543a2052b794524eba3ae0254e261257d06a6b12"

EXCERPT_ROOT = ROOT / f"evidence/excerpts/{MACHINE_ID}"
MANUALS_DIRECTORY = f"pinmame-manuals/by-machine/{MACHINE_ID}/ipdb"
IPDB_URL = "https://www.ipdb.org/machine.cgi?id=3592"
IPDB_WAYBACK_URL = "https://web.archive.org/web/20261016075317id_/https://www.ipdb.org/machine.cgi?id=3592"
MANUAL_URL = "https://www.ipdb.org/files/3592/" + MANUAL_NAME
EXCERPT_CREDIT = "curator, read from the rendered page"
QUOTE_CREDIT = "curator, quoted from the source file"

SWITCH_GROUP = "pinmame.input.switch"
DIP_GROUP = "pinmame.input.dip"
SOLENOID_GROUP = "pinmame.output.solenoid"
LAMP_GROUP = "pinmame.output.lamp"
GI_GROUP = "pinmame.output.gi"


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


# --- Drivers -----------------------------------------------------------------------------------------
DRIVER_IDS = ("apollo1", "apollo13", "apollo14", "apollo2")
BASE_DRIVER_NOTE = (
	"segames.c builds every Apollo 13 driver from the same INITGAME(GEN_WS, se_apollo, SE_BOARDID_520_5130_06) record (lower "
	"flippers, swCol 0, lampCol 2 for 80 lamps, the dot matrix display plus one hidden 7-segment digit, and the 520-5130-06 "
	"magnet and 7-segment board), the same four sound ROMs (apollo13.u7, u17, u21, u36) and the same de_mSES1 machine driver, "
	"and se.c types the outputs by the root name apollo13 (solenoids 25-32 as #89 flash lamps), so the controller routing and "
	"the playfield are identical; "
)
DRIVER_NOTES = {
	"apollo13": (
		"CPU 5.01 (apolcpu.501) with display 5.00 (a13dspa.500), the root set and the code the retained table loads (cGameName = "
		"\"apollo13\"). It is the only Apollo driver whose name matches MACHINE_INIT(se)'s 8-character 'apollo13' test, so it alone "
		"publishes the fast-flip / game-on state 15 (CPU RAM 0x122); its gameplay harness run saw 15 rise and fall with the "
		"flipper enables."
	),
	"apollo14": (
		"CPU 5.01 (the same apolcpu.501 image as apollo13) with the older display 4.01 (a13dspa.401). Its name fails the 'apollo13' "
		"fast-flip test, so it publishes no state at 15. No harness run booted it: the CPU code and the hardware record are "
		"apollo13's, and only the display ROM differs."
	),
	"apollo2": (
		"CPU 2.03 (a13cpu.203) with display 2.01 (a13dps.201). Its gameplay harness run repeated the apollo13 scenario step for step and "
		"fired the same coils for the same switches; 15 never changed, because the driver name fails the 'apollo13' fast-flip test. Its "
		"rules flashed the flash lamps differently in some steps: the launch (switch 9) drew five F4 (28) and four F5 (29) flashes "
		"against apollo13's seven each; each orbit (45, 46) flashed F4-F7 (28-31) twice each against once; the rocket eject hold (43) "
		"flashed F4-F7 eight times each and F8 (32) once against twice each; the super VUK hold (48) flashed F4 and F7 five times each "
		"against four, its emptying F4 and F7 once each against twice, and the left flipper button step F5 (29) once against twice. At "
		"the drain it pulsed the lock ball coil 17 twice against apollo13's four times."
	),
	"apollo1": (
		"CPU 1.00 (a13cpu.100) with display 1.00 (a13dps.100), the earliest code. Its gameplay harness run fired the same coils "
		"for the same switches, but its rules drew fewer flash-lamp responses (no F4 with the coins, none from the orbits or the "
		"super VUK, and only F8 from the rocket eject), and 15 never changed."
	),
}


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, grid name, page-21 part cell, switch type, availability, roles, pulse)
SWITCHES: dict[int, tuple[str, str, str, str, str, tuple[str, ...], bool]] = {
	1: ("Plumb Bob Tilt", "PLUMB BOB TILT", "(blank)", "tilt", "used", ("cabinet.tilt",), False),
	2: ("4th Coin Slot", "4TH COIN SLOT", "(shaded)", "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("Start Button", "START BUTTON", "500-5026-07", "button", "used", ("cabinet.start",), False),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", "180-5024-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("Slam Tilt", "SLAM TILT", "180-5022-00", "tilt", "used", ("cabinet.slam-tilt",), False),
	9: ("Abort Handle Ball Launch", "ABORT HAN-DLE BALL LAUNCH", "180-5061-00", "button", "used", ("cabinet.launch",), False),
	10: ("5-Ball Trough 1 (Left)", "5-BALL TROUGH #1 (LEFT)", "180-5119-00", "microswitch", "used", ("ball.position",), False),
	11: ("5-Ball Trough 2", "5-BALL TROUGH #2", "180-5119-00", "microswitch", "used", ("ball.position",), False),
	12: ("5-Ball Trough 3", "5-BALL TROUGH #3", "180-5119-00", "microswitch", "used", ("ball.position",), False),
	13: ("5-Ball Trough 4", "5-BALL TROUGH #4", "180-5119-00", "microswitch", "used", ("ball.position",), False),
	14: ("5-Ball Trough 5 (Right)", "5-BALL TROUGH #5 (RIGHT)", "180-5119-00", "microswitch", "used", ("ball.position",), False),
	15: ("5-Ball Trough VUK Opto", "5-BALL TROUGH VUK OPTO", "(TRANS) 520-5124-00; (REC) 520-5125-00", "opto", "used", ("ball.position",), False),
	16: ("Shooter Lane", "SHOOTER LANE", "515-6514-00", "microswitch", "used", ("ball.position",), False),
	17: ("8-Ball Lock 1 (Top)", "8-BALL LOCK #1 (TOP)", "181-5000-00", "other", "used", ("ball.position",), False),
	18: ("8-Ball Lock 2", "8-BALL LOCK #2", "181-5000-00", "other", "used", ("ball.position",), False),
	19: ("8-Ball Lock 3", "8-BALL LOCK #3", "181-5000-00", "other", "used", ("ball.position",), False),
	20: ("8-Ball Lock 4", "8-BALL LOCK #4", "181-5000-00", "other", "used", ("ball.position",), False),
	21: ("8-Ball Lock 5", "8-BALL LOCK #5", "181-5000-00", "other", "used", ("ball.position",), False),
	22: ("8-Ball Lock 6", "8-BALL LOCK #6", "181-5000-00", "other", "used", ("ball.position",), False),
	23: ("8-Ball Lock 7", "8-BALL LOCK #7", "181-5000-00", "other", "used", ("ball.position",), False),
	24: ("8-Ball Lock 8 (Bottom)", "8-BALL LOCK #8 (BOT-TOM)", "181-5000-00", "other", "used", ("ball.position",), False),
	25: ("D-O-C-(K) Stand-Up (Top)", "D-O-C-( K ) 4-BANK S-U", "515-5966-02", "leaf", "used", (), True),
	26: ("D-O-(C)-K Stand-Up (Mid-Top)", "D-O-( C )-K 4-BANK S-U", "515-5966-02", "leaf", "used", (), True),
	27: ("D-(O)-C-K Stand-Up (Mid-Bottom)", "D-( O )-C-K 4-BANK S-U", "515-5966-02", "leaf", "used", (), True),
	28: ("(D)-O-C-K Stand-Up (Bottom)", "( D )-O-C-K 4-BANK S-U", "515-5966-02", "leaf", "used", (), True),
	29: ("Moon Stand-Up (Left)", "MOON 4-BANK S-U (LEFT)", "515-5967-08", "leaf", "used", (), True),
	30: ("Moon Stand-Up (Middle-Left)", "MOON 4-BANK S-U (MID-LT)", "515-5967-08", "leaf", "used", (), True),
	31: ("Moon Stand-Up (Middle-Right)", "MOON 4-BANK S-U (MID-RT)", "515-5967-08", "leaf", "used", (), True),
	32: ("Moon Stand-Up (Right)", "MOON 4-BANK S-U (RIGHT)", "515-5967-08", "leaf", "used", (), True),
	33: ("Left Turbo Bumper", "LEFT TURBO BUMPER", "180-5015-03", "leaf", "used", (), True),
	34: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", "180-5015-03", "leaf", "used", (), True),
	35: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", "180-5015-03", "leaf", "used", (), True),
	36: ("Moon Home Position", "MOON HOME POSITION", "180-5019-00", "microswitch", "used", ("position.home",), False),
	37: ("Moon Forward Position", "MOON FORWARD POSITION", "180-5019-00", "microswitch", "used", ("position.forward",), False),
	38: ("Food Stand-Up (Left)", "FOOD SINGLE STAND-UP", "515-5967-04", "leaf", "used", (), True),
	40: ("Water Stand-Up (Right)", "WATER SINGLE STAND-UP", "515-5967-05", "leaf", "used", (), True),
	41: ("Spinner", "SPINNER", "180-5010-04", "other", "used", (), True),
	43: ("Rocket Ball Eject", "ROCKET BALL EJECT", "180-5116-00", "microswitch", "used", ("ball.position",), False),
	44: ("Right Ramp Exit Left", "RIGHT RAMP EXIT LEFT", "515-6469-00", "microswitch", "used", ("ball.path",), True),
	45: ("Left Orbit", "LEFT ORBIT", "500-5707-00", "unknown", "used", ("ball.path",), False),
	46: ("Right Orbit", "RIGHT ORBIT", "500-5707-00", "unknown", "used", ("ball.path",), False),
	47: ("Right Ball Eject", "RIGHT BALL EJECT", "180-5116-00", "microswitch", "used", ("ball.position",), False),
	48: ("Super VUK (Under Arch)", "SUPER VUK (UNDER ARCH)", "180-5116-00", "microswitch", "used", ("ball.position",), False),
	49: ("Battery 3-Bank Stand-Up (All 3)", "BATTERY 3-BANK S-U (ALL 3)", "515-5967-06", "leaf", "used", (), True),
	50: ("Rocket Home Position", "ROCKET HOME POSITION", "180-5052-00", "microswitch", "used", ("position.home",), False),
	51: ("Rocket Up Position", "ROCKET UP POSITION", "180-5052-00", "microswitch", "used", ("position.up",), False),
	52: ("Left Top Lane", "LEFT TOP LANE", "500-5707-00", "unknown", "used", (), False),
	53: ("Right Top Lane", "RIGHT TOP LANE", "500-5707-00", "unknown", "used", (), False),
	54: ("Center Ball Eject", "CENTER BALL EJECT", "180-5116-00", "microswitch", "used", ("ball.position",), False),
	55: ("Right Ramp Enter", "RIGHT RAMP ENTER", "180-5090-00", "microswitch", "used", ("ball.path",), True),
	56: ("Right Ramp Exit Right", "RIGHT RAMP EXIT RIGHT", "515-6469-00", "microswitch", "used", ("ball.path",), True),
	57: ("Left Outlane", "LEFT OUTLANE", "500-5707-00", "unknown", "used", (), False),
	58: ("Right Outlane", "RIGHT OUTLANE", "500-5707-00", "unknown", "used", (), False),
	59: ("Left Return Lane", "LEFT RETURN LANE", "500-5707-00", "unknown", "used", (), False),
	60: ("Right Return Lane", "RIGHT RETURN LANE", "500-5707-00", "unknown", "used", (), False),
	61: ("Left Slingshot", "LEFT SLINGSHOT", "180-5054-00", "leaf", "used", (), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", "180-5054-00", "leaf", "used", (), True),
	63: ("Left Flipper Button", "LT FLIPPER BUTTON VIA Q7 (ON SSFB)", "180-5122-00", "button", "used", ("flipper.lower.left.button",), False),
	64: ("Right Flipper Button", "RT FLIPPER BUTTON VIA Q5 (ON SSFB)", "180-5122-00", "button", "used", ("flipper.lower.right.button",), False),
}
UNUSED_SWITCHES = (8, 39, 42)
# The page-21 list of switches "located in the cabinet and ... not noted in the diagram": 1 2 4 5 6 7 63 64; 3 and 9 are
# drawn outside the playfield's bottom edge.
CABINET_SWITCHES = (1, 2, 3, 4, 5, 6, 7, 9, 63, 64)
# Location drawing boxes drawn white (mounted above the playfield); every other playfield switch is drawn in a black box.
ABOVE_PLAYFIELD = (17, 18, 19, 20, 21, 22, 23, 24, 41, 44, 55, 56)
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]
# The page-21 table's description where it differs from the grid.
PAGE21_NAMES = {
	1: "* PLUMB BOB TILT (See Section 4, Chapter 1)", 2: "* 4TH COIN SLOT (On Coin Door)", 3: "START BUTTON (Left of Coin Door) RED",
	4: "* RIGHT COIN SLOT (On Coin Door)", 5: "* CENTER COIN SLOT / DBA", 6: "* LEFT COIN SLOT (On Coin Door)", 7: "* SLAM TILT",
	9: "ABORT HANDLE BALL LAUNCH", 15: "#5-BALL TROUGH VUK OPTO", 16: "SHOOTER LANE (AUTO BALL LAUNCH)",
	**{address: f"8-BALL LOCK TROUGH #{address - 16}{' (TOP)' if address == 17 else ''}" for address in range(17, 24)},
	24: "8-BALL TROUGH #8 (BOTTOM)", 25: "D-O-C-( K ) 4-BANK STAND-UP (TOP)", 26: "D-O-( C )-K 4-BANK STAND-UP (MID-TOP)",
	27: "D-( O )-C-K 4-BANK STAND-UP (MID-BOT)", 28: "( D )-O-C-K 4-BANK STAND-UP (BOTTOM)", 29: "MOON 4-BANK STAND-UP (LEFT)",
	30: "MOON 4-BANK STAND-UP (MIDDLE-LEFT)", 31: "MOON 4-BANK STAND-UP (MIDDLE-RIGHT)", 32: "MOON 4-BANK STAND-UP (RIGHT)",
	38: "FOOD SINGLE STAND-UP (LEFT)", 40: "WATER SINGLE STAND-UP (RIGHT)", 49: "BATTERY 3-BANK STAND-UP (ALL 3)",
	63: "* LT FLIPPER PWR SW (BUTTON VIA Q7)", 64: "* RT FLIPPER PWR SW (BUTTON VIA Q5)",
}
# What the retained table's embedded script does with each address (line numbers of that script).
SWITCH_SCRIPT = {
	1: "vpmNudge.TiltSwitch = 1 (line 279)",
	9: "the key handlers write 9 from PlungerKey or LockBarKey, 1 on key down and 0 on key up (lines 392 and 433)",
	10: "the kicker Drain holds 10 while a ball rests in it (Drain_Hit/Drain_UnHit, lines 596-597); the table starts it at 1 (line 312)",
	**{address: f"the kicker sw{address} holds {address} while a ball rests in it (lines {598 + 2 * (address - 11)}-{599 + 2 * (address - 11)}); the table starts it at 1 (line {312 + address - 10})" for address in range(11, 15)},
	15: "the kicker sw15 holds 15 while a ball rests in it (lines 606-607); SolBallRelease kicks it (lines 622-625)",
	16: "the trigger sw16 holds 16 while the ball sits on it (lines 842-848)",
	**{address: f"the kicker sw{address}b holds {address} while a ball rests on it (lines {hit}-{unhit + 1}); the table starts it at 1 (line {321 + address - 17}) and Sol8BLockPlunger clears it when it releases the lock (line {811 + address - 17})" for address, hit, unhit in ((17, 852, 855), (18, 858, 862), (19, 866, 870), (20, 874, 878), (21, 882, 886), (22, 890, 894), (23, 898, 902), (24, 906, 910))},
	**{address: f"the StandupTarget ST{address} carries switch {address} (line {2669 + address - 25}); its Hit handler calls STHit, and STAnimate pulses the switch (line 2789)" for address in range(25, 33)},
	33: "Bumper2's Hit handler pulses 33 (lines 1039-1040)",
	34: "Bumper3's Hit handler pulses 34 (lines 1044-1045)",
	35: "Bumper1's Hit handler pulses 35 (lines 1034-1035)",
	36: "the moon routine sets 36 at 1 while the moon primitive is at its home rotation and clears it once the moon moves (lines 1300, 1369 and 1374)",
	37: "the moon routine sets 37 at 1 once the moon primitive reaches its forward rotation (Moon.RotX <= -180, lines 1358-1359) and clears it on the way back (line 1383)",
	38: "the StandupTarget ST38 carries switch 38 (line 2677); STAnimate pulses it (line 2789)",
	40: "the StandupTarget ST40 carries switch 40 (line 2678); STAnimate pulses it (line 2789)",
	41: "sw41_Spin pulses 41 on every spin (lines 1089-1090)",
	43: "the kicker sw43k holds 43 while a ball rests in the rocket (lines 1155-1160)",
	44: "the trigger sw44 holds 44 while the ball passes (lines 1525-1529)",
	45: "the trigger sw45 holds 45 while the ball passes (lines 1483-1487)",
	46: "the trigger sw46 holds 46 while the ball passes (lines 1489-1493)",
	47: "the kicker sw47k holds 47 while a ball rests in it (lines 660-665)",
	48: "the kicker SubwayBallReleaseSuperVUK holds 48 while a ball rests in it (lines 699-706)",
	49: "the three StandupTargets ST491, ST492 and ST493 on the targets sw49a, sw49b and sw49c all carry switch 49 (lines 2679-2681); STAnimate pulses it (line 2789)",
	50: "the rocket routine holds 50 at 1 while the rocket primitive is at rest and clears it once the rocket tilts (lines 1173, 1207, 1214 and 1226)",
	51: "the rocket routine sets 51 at 1 once the rocket primitive reaches its up rotation (lines 1201-1206) and clears it on the way down",
	52: "the trigger sw52 holds 52 while the ball sits on it (lines 1469-1473)",
	53: "the trigger sw53 holds 53 while the ball sits on it (lines 1475-1479)",
	54: "the kicker sw54k holds 54 while a ball rests in it (lines 643-648)",
	55: "the gate sw55's Hit handler pulses 55 (lines 1101-1102)",
	56: "the trigger sw56 holds 56 while the ball passes (lines 1532-1536)",
	57: "the trigger sw57 holds 57 while the ball sits on it (lines 1511-1515)",
	58: "the trigger sw58 holds 58 while the ball sits on it (lines 1517-1521)",
	59: "the trigger sw59 holds 59 while the ball sits on it (lines 1497-1501)",
	60: "the trigger sw60 holds 60 while the ball sits on it (lines 1503-1507)",
	61: "LeftSlingShot_Slingshot pulses 61 (lines 1582-1584)",
	62: "RightSlingShot_Slingshot pulses 62 (lines 1563-1565)",
}
# Matrix switches the gameplay harness runs closed, with the outputs the ROM drove in response (step labels in the evidence).
GAMEPLAY_RESPONSE = {
	1: "closing it once in a game, a tilt warning, changed no solenoid and no G.I., but 58 lamp addresses changed during the step on apollo13 and 59 on apollo2 and apollo1",
	3: "a press after four coins started a game: the ROM energized the trough lock ball coil 17 to serve a ball and held it, apart from one brief drop, until the ball reached the up-kicker opto 15",
	5: "each of four coins pulsed the optional coin-meter output 24 four times and blinked the G.I.; apollo13 and apollo2 also flashed F4 (28) each time",
	9: (
		"a press with the served ball on the shooter lane switch 16 drew nine auto launch pulses (2) and a shaker pulse (7), raised the "
		"flipper enables 45-48 (and 15 on apollo13) and blinked the G.I.; apollo13 and apollo2 also flashed F4-F7 (28-31)"
	),
	14: (
		"opening it with the game started, as a ball leaves for the up-kicker, drew no output change; closing it again at the drain ended the "
		"ball: the ROM dropped the flipper enables 45-48 (and 15 on apollo13), pulsed the lock ball coil 17 and blinked the G.I. (string 0 "
		"to 0, then 9), and apollo13 and apollo2 also flashed F4-F8 (28-32)"
	),
	15: "closing it as the served ball reached the up-kicker made the ROM drop the lock ball coil 17 and fire the up-kicker 1, which fell when the opto cleared",
	25: "closing it once flashed F6 (30)", 26: "closing it once flashed F6 (30)", 27: "closing it once flashed F6 (30)", 28: "closing it once flashed F6 (30)",
	29: "closing it once flashed F4 (28)", 30: "closing it once flashed F4 (28)", 31: "closing it once flashed F4 (28)",
	32: "closing it once flashed F1-F3 (25-27) and blinked the G.I.",
	33: "each of two closures fired the left turbo bumper 9 and the shaker 7 and flashed F4 and F7 (28, 31)",
	34: "each of two closures fired the bottom turbo bumper 10 and the shaker 7 and flashed F4 and F7 (28, 31)",
	35: "each of two closures fired the right turbo bumper 11 and the shaker 7 and flashed F4 and F7 (28, 31)",
	43: (
		"a ball held on it drew nine rocket ball eject pulses (5), a shaker pulse (7), one up/down post pulse (23) and G.I. blinks, and "
		"releasing it drew one more pulse of 5; during the hold apollo13 flashed each of F4-F8 (28-32) twice, apollo2 each of F4-F7 "
		"(28-31) eight times and F8 (32) once, and apollo1 F8 (32) once"
	),
	44: "closing it once drew no coil or flasher but blinked the G.I.",
	45: "closing it once flashed F4-F7 (28-31) on apollo13 and apollo2; on apollo1 it fired no coil or flasher, though six lamp addresses changed during the step",
	46: "closing it once flashed F4-F7 (28-31) on apollo13 and apollo2; on apollo1 it fired no coil or flasher, though eight lamp addresses changed during the step",
	47: (
		"a ball held on it fired no coil: the ROM dropped the flipper enables 45-48 (and 15 on apollo13) and switched the G.I. off, and the "
		"scenario's release of the switch drew no kick either; the right ball eject coil 3 fired once later, during the left flipper "
		"button step"
	),
	48: "a ball held on it drew ten super VUK pulses (14) and raised the flipper enables 45-48 again (and 15 on apollo13); apollo13 and apollo2 also flashed F4-F7 (28-31) during and after it",
	52: "closing it once flashed F4 and F7 (28, 31)",
	53: "closing it once flashed F4 and F7 (28, 31), twice on apollo13 and apollo2, and blinked the G.I.",
	54: "a ball held on it drew two center ball eject pulses (4), two shaker pulses (7), one F4 flash (28) and G.I. blinks, and releasing it drew one more pulse of 4",
	55: "closing it once flashed F1-F3 (25-27)",
	56: "closing it once raised the up/down ramp coil 18 and held it, flashed F1-F3 (25-27) and blinked the G.I.",
	57: "closing it once dropped the up/down ramp coil 18 that 56 had raised and blinked the G.I.; apollo13 and apollo2 also flashed F6 (30)",
	58: "closing it once blinked the G.I.; apollo13 and apollo2 also flashed F5 (29)",
	59: "closing it once flashed F6 (30)",
	60: "closing it once flashed F5 (29)",
	61: "closing it once fired the left slingshot 12 and flashed F6 (30)",
	62: "closing it once fired the right slingshot 13 and flashed F5 (29)",
	63: (
		"holding it 1.5 s (step 54), the right ball eject 3 and the shaker 7 fired once, the up/down post 23 rose and F5 (29) flashed "
		"(twice on apollo13, once on apollo2 and apollo1), and the flipper enables, already on, did not change. The step came after the "
		"right-eject hold that started the Lander Video Mode, whose rules use the flipper buttons, and after the super VUK steps and "
		"their malfunction alert; what caused those outputs is not established. In the in-play probe of all three ROMs, with no alert "
		"displayed and the ball through the left top lane 52 (which set lamp 51, (1)-3 Top Lane Left, blinking), holding it 1.2 s turned "
		"lamp 50 (1-(3) Top Lane Right) on and lamp 51 off and changed no solenoid or G.I. (step 16), and the right button 64 later "
		"turned them back: the ROM answers the flipper buttons by changing the lit top lane. The fault-state probe's hold, made with the "
		"auto launch alert displayed, drew no solenoid or G.I. change and no lamp beyond those already blinking"
	),
	64: (
		"holding it 1.5 s (step 55), the up/down post 23 dropped, cause not established. In the in-play probe of all three ROMs, after "
		"the left button 63 had moved the lit top lane to lamp 50 and the dedicated inputs had changed nothing, holding it 1.2 s turned "
		"lamp 50 (1-(3) Top Lane Right) off and lamp 51 ((1)-3 Top Lane Left) on again and changed no solenoid or G.I. (step 20): the ROM"
		" answers the flipper buttons by changing the lit top lane. In the fault-state probe the same hold, with the auto launch alert "
		"displayed, drew only the ROM's ball search (1-4, 9-12, 14, 18 and 23 in turn) after about 17 s without a playfield switch"
	),
}
GAMEPLAY_QUIET = (16, 38, 40, 41, 49)
HARNESS_COVERAGE = (
	"The gameplay scenario closes each playfield switch once (the bumpers twice) after a served ball. Of the placed matrix switches "
	"it holds 10-13, the lock positions 17-24, the moon home switch 36 and the rocket home switch 50 closed from boot and never "
	"writes the moon forward switch 37 or the rocket up switch 51; it leaves the end-of-stroke inputs 81 and 83 to PinMAME and drives"
	" no mechanism. A switch the scenario holds stays closed until its own next step, whatever coil the ROM fires at it, so the ROM's"
	" coil checks fail: the DMD frames of the launch steps (13 and 14) show 'OPERATOR ALERT! #2 AUTO LAUNCH COIL MALFUNCTION' in "
	"every gameplay run, and the frames after the super VUK hold (steps 52 and 53) show '#14 SUPER VUK (UNDER ARCH) COIL MALFUNCTION' on "
	"apollo2 and apollo1 and '#20 ROCKET MOTOR RELAY COIL MALFUNCTION' on apollo13, whose run published no Q20 change. These alerts "
	"come from the scenario, not from a fault of the machine. The ball held on the right ball eject 47 (steps 48 and 49) started the "
	"Lander Video Mode in every gameplay run (its frames show 'VIDEO MODE' and the lander game through step 51), which the rules (printed page"
	" 7) light at the right eject and play with the flipper buttons and the launch button."
)
TRAP_DOOR_PROBE_COVERAGE = (
	"The trap-door probe boots with the five-ball trough full (10-14) but the 8-ball lock trough empty (17-24 open), the moon home 36"
	" and the rocket home 50 closed, inserts four coins, presses Start, serves and launches a ball as the gameplay scenario does, "
	"then closes the top lock position 17 and waits. Every ROM displayed 'PLEASE STAND BY RELOADING 8 BALL LOCK MECHANISM!': apollo13"
	" after its Start, which began a game, and apollo2 and apollo1 from boot, whose Start began no game (their frames return to the "
	"credits and PUSH START). The scenario holds the trough switches, so no ball moves except as its steps write."
)
PROBE_COVERAGE = (
	"The fault-state dedicated-input probe (runs named <game>-dedicated-probe) repeats the coins, the start and the launch, then "
	"holds the printed NOT USED dedicated inputs 82, 84 and 88 and, as controls, the matrix flipper buttons 63 and 64 closed for 1.5 "
	"s each with a ball in play. Its DMD frames show 'OPERATOR ALERT! #2 AUTO LAUNCH COIL MALFUNCTION' from the launch (step 13) "
	"through the last held input (step 19), so every input was held with that alert displayed, and in that state the flipper-button "
	"controls drew no response either; the alert comes from the scenario holding the shooter lane switch through the launch pulses, "
	"not from a fault of the machine. That run alone establishes nothing about the dedicated inputs; the in-play probe repeats the "
	"holds without the alert."
)
IN_PLAY_PROBE_COVERAGE = (
	"The in-play dedicated-input probe (runs named <game>-dedicated-in-play-probe) repeats the coins, the start and the serve, "
	"launches the ball and opens the shooter lane switch 16 at once, rolls the ball through the left top lane 52, then holds the left"
	" flipper button 63, the printed NOT USED dedicated inputs 82, 84 and 88 and the right flipper button 64 closed for 1.2 s each. "
	"The DMD frame recorded at the end of each step from the lane (step 15) to the last hold (step 20) shows the game's score, "
	"13,000,000 after the lane and then 13,500,000 above PLAYER 1, BALL 1 and CREDITS 11, and no malfunction alert."
)


def switch_id(address: int) -> str:
	if address in SWITCHES:
		return f"switch.{address}-{slug(SWITCHES[address][0])}"
	return f"switch.{address}-not-used"


def provenance(status: str, *source_refs: str) -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(source_refs))}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance("validated", *source_refs)}


# Seed category -> the addresses the committed placement seed must carry, so a seed that lost or gained an entry is refused
# rather than silently dropping or adding a placement.
SEED_ADDRESSES = {
	"switch": {*range(10, 39), *range(40, 42), *range(43, 63)},
	"solenoid": {1, 2, 3, 4, 5, 9, 10, 11, 12, 13, 14, 17, 18, 21, 22, 23, *range(25, 35)},
	"lamp": {*range(1, 14), *range(15, 57), 60, 61, 62, 64},
	"gi": {0},
	"display": {0},
	"unplaced_solenoid_objects": {28, 29, 31, 32},
	"off_playfield_lamps": {63, *range(65, 73)},
}


def check_seed_addresses(seed: dict[str, Any]) -> dict[str, Any]:
	for category, expected in SEED_ADDRESSES.items():
		actual = {int(address) for address in seed.get(category, {})}
		if actual != expected:
			raise SystemExit(
				f"the placement seed's {category} addresses differ from the pinned set: missing {sorted(expected - actual)}, "
				f"unexpected {sorted(actual - expected)}"
			)
	for category in ("switch", "solenoid", "lamp", "gi", "display"):
		for address, entries in seed[category].items():
			if not entries:
				raise SystemExit(f"the placement seed's {category} {address} has an empty placement list")
			for entry in entries:
				if not all(isinstance(entry.get(axis), (int, float)) and 0 <= entry[axis] <= 1 for axis in ("x", "y")):
					raise SystemExit(f"the placement seed's {category} {address} has an entry without normalized x and y")
	return seed


def _spatial_seed() -> dict[str, Any]:
	return check_seed_addresses(load_json(SPATIAL_SEED_PATH))


def located(category: str, address: int, identifier: str, role: str) -> dict[str, Any] | None:
	"""Observed spatial record for one device from the committed placement seed, or None."""
	entries = _spatial_seed()[category].get(str(address))
	if not entries:
		return None
	placements = []
	for index, entry in enumerate(entries, start=1):
		suffix = f".{index}" if len(entries) > 1 else ""
		# A projection, or a table-derived point checked against a drawing, rests on the manual; a point taken from a
		# modelled part's world-space bounds rests on the mesh export. A slingshot wall stands for the two contacts the manual's
		# slingshot page lists, so it rests on the manual too.
		refs = [VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE]
		if entry.get("mesh"):
			refs.append(VPX_OBJ_SOURCE)
		if entry.get("projection") or entry.get("drawing") or (category == "switch" and address in (61, 62)):
			refs.append(MANUAL_SOURCE)
		placements.append({
			"id": f"{identifier}.{role}{suffix}", "role": role, "space": "playfield", "x": entry["x"], "y": entry["y"],
			"provenance": provenance("observed", *refs),
		})
	return {"status": "observed", "placements": placements}


def _mesh_note(entry: dict[str, Any]) -> str:
	mesh = entry["mesh"]
	text = (
		f"the centre of its world-space bounds in the mesh export is ({mesh['centre'][0]:g}, {mesh['centre'][1]:g}) VPU, "
		f"{mesh['height'][0]:g}-{mesh['height'][1]:g} VPU above the playfield"
	)
	if "pieces" in mesh:
		text += f", over {mesh['pieces']} connected piece{'s' if mesh['pieces'] != 1 else ''}"
	return text


def _placement_note(category: str, address: int) -> str:
	entries = _spatial_seed()[category].get(str(address)) or []
	parts = []
	for entry in entries:
		text = f"{entry['type']} {entry['object']}"
		if entry.get("doubles"):
			text += f" (render doubles at the same socket: {', '.join(entry['doubles'])})"
		if entry.get("projection"):
			text += f" (projection: {entry['projection']})"
		if entry.get("note"):
			text += f" ({entry['note']})"
		if entry.get("drawing"):
			text += f" ({entry['drawing']})"
		if entry.get("mesh"):
			text += f" ({_mesh_note(entry)})"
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


MATRIX_WIRING_NOTE = (
	" Wiring follows the Playfield Switch Wiring Diagram (printed page 91) and the Cabinet/Coin Door Wiring Diagram (printed page "
	"98), which agree: return 1 is WHT/BRN on CN7-9 through return 8, WHT/GRY on CN7-1. The Switch Matrix Grid (printed page 20) "
	"prints the same wire-and-pin pairs against the reverse row numbers (row 1 WHT-GRY CN7-1), while its row numbers agree with "
	"the cabinet page's switch-to-return pairs; only the colour and pin that go with each row differ."
)


def _matrix_switch(address: int) -> dict[str, Any]:
	column, row = divmod(address - 1, 8)
	identifier = switch_id(address)
	aliases = [{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.address", "value": str(address)}]
	notes = f"Printed switch-matrix drive column {column + 1}, return row {row + 1}."
	if address in UNUSED_SWITCHES:
		notes += (
			" The Switch Matrix Grid (printed page 20) prints this cell NOT USED, shaded; the page-21 table prints 'Not Used' with a "
			"shaded part cell and lists it under 'The following switches are not used: 8, 39, 42'; the location drawing marks no switch "
			"with this number, and the retained script never writes it."
		)
		return _device(
			identifier, f"Not Used Matrix Position {address}", "switch", SWITCH_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE),
			aliases=aliases, pulse=False, physical={"notes": notes + MATRIX_WIRING_NOTE}, wiring=_switch_wiring(address),
			spatial=not_applicable("unused", MANUAL_SOURCE),
		)
	label, printed, part, switch_type, availability, roles, pulse = SWITCHES[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type}
	if address not in (36, 37) and re.fullmatch(r"\d{3}-\d{4}-\d{2}", part):
		physical["assembly_part_number" if part.startswith(("500-", "515-")) else "part_number"] = part
	notes += f' The grid prints "{printed}"; the page-21 table gives part "{part}"'
	notes += f' and describes it as "{PAGE21_NAMES[address]}".' if address in PAGE21_NAMES else "."
	if address in (1, 2, 4, 5, 6, 7, 63, 64):
		notes += " The page-21 note lists 1, 2, 4, 5, 6, 7, 63 and 64 as switches located in the cabinet, not drawn on the playfield diagram, and the table marks each with an asterisk."
	elif address in (3, 9):
		notes += " The location drawing draws it outside the bottom edge of the playfield, on the cabinet front."
	elif address in ABOVE_PLAYFIELD:
		notes += " The location drawing draws it in a white box: mounted above the playfield."
	else:
		notes += " The location drawing draws it in a black box: mounted below the playfield."
	if address == 1:
		notes += " Its part cell is blank, the description text running into it."
	if address == 2:
		notes += (
			" Its part cell is shaded: the position is wired on the coin door, which the Cabinet/Coin Door Wiring Diagram (printed page 98) "
			"labels '(EUROPEAN USE) 4TH COIN', but no switch is fitted on a standard machine."
		)
	if address == 3:
		notes += " The cabinet wiring diagram draws it on the coin door's drive 1 bus as the CREDIT SWITCH."
	if address == 5:
		notes += " The cabinet wiring diagram labels it '(U.S. BILL ACCEPTOR) CENTER COIN'."
	if address == 7:
		notes += (
			" sega2.vbs declares swSlamTilt = 8, which on this machine is a NOT USED matrix cell; the cabinet wiring diagram draws the "
			"SLAM TILT on drive 1, return 7 (WHT/VIO CN7-2), which is public 7. The library constant is a defect of the VPinMAME library "
			"that touches no physical device; a recreation writes the slam tilt to 7."
		)
		refs += (VPM_LIBRARY_SOURCE,)
	if address == 9:
		notes += (
			" The Abort Handle (Ball Launch) Assembly 500-6046-00-44 (printed page 70), a 'T' style handle on the cabinet front, carries "
			"this '\"D4\" Switch' 180-5061-00 (item 7); the cabinet wiring diagram draws the LAUNCH SWITCH between drive 2 (GRN/RED CN5-3) "
			"and return 1 (WHT/BRN). It is the player's ball launch button: the auto launch Q2 fires the ball."
		)
	if address in range(10, 15):
		notes += (
			" One of the five Submini-Switch Roller Actuators (180-5119-00, Qty. 5) of the 5-Ball Trough (OPTO) Assembly (printed page 71; "
			"the drawing prints 500-5965-05-44, the Major Assemblies table 500-5965-15-44), each with its 1N4001 diode. The trough runs "
			"along the lower right of the playfield, position 1 at its left and 5 at its right next to the up-kicker."
		)
	if address == 15:
		notes += (
			" The trough's up-kicker position, on the Trough Up-Kicker OPTO boards (transmitter 520-5124-00, receiver 520-5125-00) mounted "
			"either side of the assembly. Whitestar's switch_r hands the CPU ~core_getSwCol with no inversion for this driver, so public 1 "
			"is the CPU's closed-contact reading. The opto page's theory of operation (printed page 94) states the construction: with light "
			"on the receiver its output transistor is off, 'acting as an OPEN SWITCH'; when the light is blocked it 'acts as a CLOSED "
			"SWITCH', and the troubleshooting text pairs 'OPEN OPTO (Light Falling on LED) = SWITCH OPEN' with 'CLOSED OPTO (Light "
			"Blocked) = SWITCH CLOSED'. The contact rests open and a ball at the up-kicker reads 1, so normally_closed is false."
		)
	if address == 16:
		notes += (
			" The Auto Ball Launch (Shooter Lane) Assembly 500-5969-01-44 (printed page 70) carries this Micro Switch Assembly 515-6514-00 "
			"(item 5) beside its 24-940 coil; the switch's diode sits on a terminal strip under the playfield."
		)
	if address in range(17, 25):
		notes += (
			" The 8-Ball Lock Trough Assembly 500-6025-00-44 (printed page 78) at the top left carries one Membrane Switch 181-5000-00 for "
			"all eight positions; the page-21 part cell spans 17-24 once, beside the note 'All 8 positions are included in this special "
			"membrane switch.' The Switch Membrane Interface Board 520-5130-03 (Playfield - Boards, printed page 64) sits under the rear left of the "
			"playfield, beside the lock trough (the page draws the underside, so it shows the board at its top right). "
			"Each position is one contact of the membrane, so the record gives each address the shared part number and switch type other."
		)
	if address == 17:
		notes += (
			" The trap-door probe boots with 17-24 open and closes 17 to stand for the first launched ball arriving in the lock. While every "
			"ROM reloaded the empty lock ('PLEASE STAND BY RELOADING 8 BALL LOCK MECHANISM!'), its launch steps paired the auto launch pulses"
			" with trap door holds: two Q2 pulses and two Q21 holds while the scenario's ball sat on 16 (step 12) and one of each as it left "
			"the lane (step 14). After 17 closed, apollo13 kept pulsing the trough lock ball coil Q17, the up-kicker Q1 and the auto launch "
			"Q2, without Q21."
		)
		refs += ALL_RUNS
	if address in range(25, 29):
		notes += " One of the four red 1\" round Switch & Target Assemblies 515-5966-02 (Stand-Up Target Assemblies, printed page 86, item D 'X4 -02, RED')."
	if address in range(29, 33):
		notes += " One of the four white narrow rectangular Switch & Target Assemblies 515-5967-08 of the moon bank (Stand-Up Target Assemblies, printed page 86, item C '-08, WHT')."
	if address in (38, 40, 49):
		colour = {38: "green -04", 40: "blue -05", 49: "yellow -06"}[address]
		notes += f" A narrow rectangular Switch & Target Assembly 515-5967 in {colour} (Stand-Up Target Assemblies, printed page 86, item C)."
	if address == 49:
		notes += (
			" The grid and the table print '(ALL 3)': the three yellow battery targets are wired to this one matrix position, so any of them "
			"closes 49."
		)
	if address in (33, 34, 35):
		notes += " The turbo bumper parts (printed page 75) list the Stack Switch 180-5015-03 with its Spoon Switch Actuator 545-5610-01 and a 1N4001 diode."
		notes += {
			33: " The retained table binds the bumper Bumper2 to 33.",
			34: " The retained table binds the bumper Bumper3 to 34.",
			35: " The retained table binds the bumper Bumper1 to 35.",
		}[address]
	if address in (36, 37):
		notes += (
			" The Moon Unit's Motor, Bracket & Cam Sub-Assembly 515-6407-00 (printed page 83) carries two Micro Switches (Roller Actuator) "
			f"180-5119-00, labelled 'Switch Home' and 'Switch Forward' either side of the cam; this is the {'home' if address == 36 else 'forward'} "
			"switch. The page-21 table prints 180-5019-00 for both; the two part numbers differ in one digit and no other page settles "
			"which is right, so the record gives no part number. The Apollo Specific Moon Test (printed page 30) shows the status of "
			"'the two limit switches (Moon Home & Moon Forward)'."
		)
	if address in (50, 51):
		notes += (
			" The Rocket Ramp's Motor, Bracket & Cam Sub-Assembly 515-6414-00 (printed page 81) carries two Micro Switches 180-5052-00, one "
			f"either side of the cam; this is the {'home (down)' if address == 50 else 'up'} switch. The Apollo Specific Rocket Test (printed "
			"page 30) shows the status of 'the two limit switches (Rocket Home (Down) & Rocket Up)'."
		)
	if address in (43, 47, 48, 54):
		notes += {
			43: " The Rocket Ramp Assembly 500-6020-00-44 (printed page 80) carries this Micro Switch (Loop Type) 180-5116-00 (item 11) at the rocket's ball eject.",
			47: " One of the two Regular VUK Assemblies 500-5839-02-44 (Right & Center Ball Ejects, printed page 74), with its Micro Switch (Loop Type) 180-5116-00.",
			48: (
				" The Super VUK Assembly (Under Arch) 500-5880-00-44 (printed page 74) carries this Micro Switch (Loop Type) 180-5116-00. Balls "
				"the rocket or the moon magnet drop below the playfield roll down to it, and Q14 kicks them up into the 5-Ball Trough (Playfield "
				"Overview, printed page 5)."
			),
			54: " One of the two Regular VUK Assemblies 500-5839-02-44 (Right & Center Ball Ejects, printed page 74), with its Micro Switch (Loop Type) 180-5116-00.",
		}[address]
	if address in (44, 56):
		notes += (
			" The Plastic Ramp Assembly 500-6027-00-44 (printed pages 84-85) lists two Exit Switch Sub-Assemblies 515-6469-00, each with a "
			"Micro Switch (the part number reads 180-5093-00 on the scan, not certain)."
		)
	if address == 55:
		notes += " The Plastic Ramp Assembly's Entrance Gate Assembly 515-6444-00 (printed pages 84-85) carries this Micro Switch 180-5090-00 behind the dual right entry gate."
	if address in (45, 46, 52, 53, 57, 58, 59, 60):
		notes += " The page-21 part cell names the switch assembly 500-5707-00, and no assembly page in the manual lists its contact, so the switch type is not recorded."
	if address == 41:
		notes += " The page-21 part 180-5010-04 is a spinner switch."
	if address in (61, 62):
		notes += (
			" The Slingshot Assemblies 500-5849-01 (printed page 73) carry two Slingshot Switches 180-5054-00 each, wired in parallel to this "
			"one position. The placement is the slingshot wall's centre, a shared projection that stands for both contacts; the two "
			"contacts' own positions are not placed."
		)
		physical["quantity"] = 2
	if address in (63, 64):
		side, q, wire, pin = ("left", "Q7", "WHT-VIO", "CN10-2") if address == 63 else ("right", "Q5", "WHT-GRY", "CN10-1")
		notes += (
			f" The cabinet {side} flipper button is wired to the 2-Flipper Solid State Flipper Board 520-5080-00, which fires the flipper "
			f"coil from the button itself and reports the button to the CPU through this matrix position via its {q}: the Flipper Coils "
			f"table (printed page 24) prints the switch drive 'GRN-GRY / CPU CN8-9 TO SSFB CN1-4' and the switch return '{wire} / CPU "
			f"{pin} TO SSFB CN1-{5 if address == 63 else 3}'. The CPU connector names there disagree with the matrix pages, which put drive "
			f"8 on CN5-9 and this return on {'CN7-2' if address == 63 else 'CN7-1'} (the cabinet page's 'SW DRIVE 9' GRN/GRY CN5-9 carries "
			"the note 'TO SSFB CN1-4'); the wire colours agree, and the record follows the matrix pages. sega2.vbs writes it from the "
			f"{side} flipper key (swLLFlip = 63, swLRFlip = 64): Apollo 13's flipper buttons are not on the dedicated inputs 82 and 84."
		)
		refs += (VPM_LIBRARY_SOURCE,)
	if address in (4, 5, 6):
		notes += f" sega2.vbs maps its coin keys to {'swCoin3 = 4' if address == 4 else 'swCoin1 = 5' if address == 5 else 'swCoin2 = 6'}."
		refs += (VPM_LIBRARY_SOURCE,)
	if address == 3:
		notes += " sega2.vbs's swStartButton = 3 is what the VPinMAME Start key writes."
		refs += (VPM_LIBRARY_SOURCE,)
	if address == 1:
		notes += " sega2.vbs's swTilt = 1."
		refs += (VPM_LIBRARY_SOURCE,)
	if address in SWITCH_SCRIPT:
		notes += f" Retained table script: {SWITCH_SCRIPT[address]}."
		refs += (VPX_SCRIPT_SOURCE,)
	if address == 22:
		notes += (
			" The script names the release handler sw22_Unhit where its kicker is sw22b, so the table never clears 22 when a ball leaves "
			"that position by itself (line 894) and only Sol8BLockPlunger's reset clears it: a defect of the retained table that touches "
			"no physical device."
		)
	if address in GAMEPLAY_RESPONSE:
		notes += f" In the gameplay harness runs, {GAMEPLAY_RESPONSE[address]}."
		refs += ALL_RUNS
	elif address in GAMEPLAY_QUIET:
		notes += " The gameplay harness runs closed it once in a game and the ROM fired no coil or flasher in response, which says nothing against its fitment."
		refs += ALL_RUNS
	extra: dict[str, Any] = {"aliases": aliases, "normally_closed": False, "pulse": pulse, "wiring": _switch_wiring(address)}
	if roles:
		extra["roles"] = list(roles)
	if address in (10, 11, 12, 13, 14, 17, 18, 19, 20, 21, 22, 23, 24, 36, 50):
		extra["initial_active"] = True
		notes += " A recreation starts with it closed: the machine rests with balls in the trough and the lock, the moon home and the rocket down."
	if address in CABINET_SWITCHES:
		physical["location"] = {1: "cabinet", 3: "cabinet (left of the coin door)", 9: "cabinet (abort handle)", 63: "cabinet", 64: "cabinet"}.get(address, "coin door")
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	else:
		spatial = located("switch", address, identifier, "sensor")
		if spatial:
			extra["spatial"] = spatial
			notes += _placement_note("switch", address)
			refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
	physical["notes"] = notes + MATRIX_WIRING_NOTE
	return _device(identifier, label, "switch", SWITCH_GROUP, address, availability, refs, physical=physical, **extra)


# address -> (label, printed, wire, connector)
DEDICATED = {
	-3: ("Coin Door Memory Protect", "MEM PROTECT SWITCH", "BLK-RED", "CN6-P12"),
	-2: ("Volume / Service Left (Red)", "Normal: Volume / In Test: Left RED BUTTON", "GRY-BLU", "CN6-P8"),
	-1: ("Service Credits / Service Right (Green)", "Normal: Service Credits / In Test: Right GRN BUTTON", "GRY-VIO", "CN6-P9"),
	0: ("Begin Test / Service Enter (Black)", "Normal: Begin Test / In Test: Enter BLK BUTTON", "GRY-BLK", "CN6-P10"),
}
DEDICATED_INPUT = {-2: "DS-6", -1: "DS-7", 0: "DS-8", 81: "DS-4", 82: "DS-3", 83: "DS-2", 84: "DS-1", 88: "DS-5"}
# Not-used dedicated inputs: public address -> (wire, connector).
DEDICATED_UNUSED = {82: ("GRY-ORG", "CN6-P4"), 84: ("GRY-BRN", "CN6-P2"), 88: ("GRY-GRN", "CN6-P7")}
DEDICATED_ROLES = {-3: "cabinet.memory-protect", -2: "service.left", -1: "service.right", 0: "service.enter"}


def _service(address: int) -> dict[str, Any]:
	label, printed, wire, connector = DEDICATED[address]
	identifier = f"switch.n{-address}-{slug(label)}" if address < 0 else f"switch.{address}-{slug(label)}"
	aliases = [{"namespace": "pinmame.switch", "value": str(address)}]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE)
	if address == -3:
		notes = (
			"The Cabinet/Coin Door Wiring Diagram (printed page 98) draws the MEM PROTECT SWITCH from CPU board CN6 pin 12 (BLK/RED) to the "
			"coin-door ground (BLK, CPU CN7-10). se.c's ram_w refuses writes to the protected RAM while public -3 is 1, and sega2.vbs names "
			"the address swMemoryProtect; a closed coin door is public -3 at 1 and an open door 0."
		)
		extra: dict[str, Any] = {"initial_active": True, "wiring": {"board": "Whitestar CPU/Sound board memory-protect input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "CN7-P10"}}
		physical: dict[str, Any] = {"switch_type": "microswitch", "location": "coin door"}
	else:
		aliases.append({"namespace": "manual.address", "value": DEDICATED_INPUT[address]})
		notes = (
			f"Printed dedicated switch {DEDICATED_INPUT[address]} ('{printed}'), wired {wire} to {connector} on IC U206's inputs; the "
			"Dedicated Switches table prints the ground column 'Ground BLK CN6-1', while the cabinet wiring diagram draws the three PORTAL "
			"SERVICE BUTTONS returning to the coin-door ground BLK at CPU CN7-10. se.c's dedswitch_r returns the complement of PinMAME's "
			"flipper column in U206's order, so public 1 is a closed contact. sega2.vbs names it "
			f"{'swRed' if address == -2 else 'swGreen' if address == -1 else 'swBlack'}."
		)
		extra = {"wiring": {"board": "Whitestar CPU/Sound board dedicated-switch input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "CN6-P1", "return_component": "U206"}}
		physical = {"switch_type": "button", "location": "coin door"}
	physical["notes"] = notes
	return _device(identifier, label, "switch", SWITCH_GROUP, address, "used", refs, aliases=aliases, normally_closed=False, pulse=False,
		roles=[DEDICATED_ROLES[address]], physical=physical, spatial=not_applicable("cabinet_or_service", MANUAL_SOURCE), **extra)


def _synthetic_eos(address: int) -> dict[str, Any]:
	side, canonical, enable, eos_wire, eos_pin = ("right", 46, 45, "BRN-VIO", "CN1-1") if address == 81 else ("left", 48, 47, "BRN-GRY", "CN1-9")
	wire, connector = ("GRY-YEL", "CN6-P6") if address == 81 else ("GRY-RED", "CN6-P3")
	notes = (
		f"Written by PinMAME, not by a host. The Apollo 13 drivers declare FLIP_SOL(FLIP_L), and core.h's FLIP_SOL includes FLIP_EOS, so "
		f"core.c's core_updateSw rewrites this {side} flipper end-of-stroke bit on every update: it reads 1 once public {canonical} has "
		"been on for CORE_FLIPSTROKETIME updates and 0 otherwise. On Apollo 13 45-48 are flipper enables the ROM holds through play, so "
		f"this input reads 1 whenever the flippers are enabled. se.c's dedswitch_r passes it to the ROM as dedicated input "
		f"{DEDICATED_INPUT[address]} ({wire}, {connector}), which the Dedicated Switches table (printed page 20) prints NOT USED: the "
		f"physical end-of-stroke switch (180-5149-00 on the flipper assembly) is wired to the Solid State Flipper Board ({eos_wire} to "
		f"{eos_pin}), in series with the cabinet button, and never reaches the CPU. The SSFB page calls it 'strictly an added feature, not "
		"a functional part of the circuit'. Any value a host writes here is overwritten on the next update, so a recreation must not "
		"drive it."
	)
	return _device(
		f"switch.{address}-synthetic-{side}-flipper-end-of-stroke", f"Synthetic {side.capitalize()} Flipper End-of-Stroke", "virtual", SWITCH_GROUP, address, "used",
		(MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.address", "value": DEDICATED_INPUT[address]}],
		roles=["internal.synthetic-flipper"], physical={"notes": notes},
		wiring={"board": "Whitestar CPU/Sound board dedicated-switch input", "drive_wire": wire, "drive_connection": connector, "return_component": "U206"},
		spatial=not_applicable("virtual", CORE_SOURCE, MANUAL_SOURCE),
	)


def _unused_dedicated(address: int) -> dict[str, Any]:
	wire, connector = DEDICATED_UNUSED[address]
	tag = DEDICATED_INPUT[address]
	notes = (
		f"Printed dedicated switch {tag}, wired {wire} to {connector} on IC U206's inputs; the Dedicated Switches table (printed page 20) "
		"prints the cell NOT USED on a shaded field, and the cabinet wiring diagram draws nothing on it."
	)
	if address in (82, 84):
		notes += (
			f" On most Whitestar games this is the {'right' if address == 82 else 'left'} flipper button. Apollo 13's buttons go to the Solid "
			"State Flipper Board and reach the CPU on matrix switches 63 and 64, which is where sega2.vbs writes the flipper keys "
			"(swLLFlip = 63, swLRFlip = 64). PinMAME still reads this flipper-column bit through dedswitch_r, but nothing is wired to it."
		)
	else:
		notes += " se.c's dedswitch_r carries the flipper column's top bit to U206 input 5 (D4); the driver declares lower flippers only."
	notes += (
		" In the in-play probe of apollo13, apollo2 and apollo1, with a ball in play, no alert displayed and"
		" the ball through the left top lane 52, holding it closed for 1.2 s changed no solenoid, no G.I. and no lamp beyond those "
		"already blinking (1, or 6 on apollo2, and 9, 24, 33 and 57), while in the same state each matrix flipper button changed the lit "
		"top lane (lamps 50 and 51). Together with the Dedicated Switches table's NOT USED and nothing wired to it, the record keeps it "
		"unused. The earlier fault-state probe held it for 1.5 s with 'OPERATOR ALERT! #2 AUTO LAUNCH COIL MALFUNCTION' displayed, a "
		"state in which the flipper-button controls drew nothing either, so that run alone established nothing about it. Failure to "
		"observe a response is not proof that the ROM ignores the bit."
	)
	return _device(
		f"switch.{address}-not-used-dedicated-input-{slug(tag)}", f"Not Used Dedicated Input {tag}", "switch", SWITCH_GROUP, address, "unused",
		(MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE) + ((VPM_LIBRARY_SOURCE,) if address in (82, 84) else ()) + ALL_RUNS,
		aliases=[{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.address", "value": tag}],
		pulse=False, physical={"notes": notes},
		wiring={"board": "Whitestar CPU/Sound board dedicated-switch input", "drive_wire": wire, "drive_connection": connector, "return_component": "U206"},
		spatial=not_applicable("unused", MANUAL_SOURCE),
	)


def input_devices() -> list[dict[str, Any]]:
	items = [_service(address) for address in (-3, -2, -1, 0)]
	items.extend(_matrix_switch(address) for address in range(1, 65))
	items.extend([_synthetic_eos(81), _unused_dedicated(82), _synthetic_eos(83), _unused_dedicated(84)])
	for address in (85, 86, 87):
		items.append(_device(
			f"switch.{address}-flipper-column-hole", f"Unused Flipper-Column Input {address}", "switch", SWITCH_GROUP, address, "unused",
			(CORE_SOURCE, CONTROLLER_SOURCE), aliases=[{"namespace": "pinmame.switch", "value": str(address)}], pulse=False,
			physical={"notes": "dedswitch_r reads only the flipper column's four low bits and its top bit (public 81-84 and 88); this bit reaches no input of U206."},
			spatial=not_applicable("unused", CORE_SOURCE),
		))
	items.append(_unused_dedicated(88))
	for number in range(1, 9):
		used = number <= 5
		items.append(_device(
			f"switch.dip-{number}", f"SW300 Country Selector Bit {number}" if used else f"Unused DIP Bit {number}", "dip_switch", DIP_GROUP, number,
			"used" if used else "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
			aliases=[{"namespace": "pinmame.dip", "value": str(number)}],
			physical={"switch_type": "dip", "location": "Whitestar CPU/Sound board", "notes": (
				"se.c's dip_r ('Dip Switch SW300 - Country Settings') returns the complement of PinMAME DIP bank 0, and se.h's SE_COMPORTS "
				"declares 'Dip SW300' as a five-bit country selector (COREPORT_DIPNAME 0x001f, USA 0x0000, Austria 0x0001 and so on). The "
				"backbox layout (manual PDF page 3) marks SW300 on the CPU/Sound board." if used else
				"se.h's SE_COMPORTS declares the country selector in bits 1-5 only (mask 0x001f); this bit is padding in the eight-address public "
				"DIP bank that nothing in PinMAME sets."
			)},
			spatial=not_applicable("dip_switch", CORE_SOURCE),
		))
	return items


# --- Solenoid data -------------------------------------------------------------------------------------
# Q number -> (label, printed name, kind, availability, coil cell, power wire, power connection, voltage, control wire, control connection)
YV = ("YEL-VIO", "J10-P4/5", 50)
BR = ("BRN", "J7-P1", 20)
OR = ("ORG", "J6-P10", 20)
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", "used", "25-1240 / 090-5036-01", *YV, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "used", "24-940 / 090-5036-01", *YV, "BRN-RED", "J8-P3"),
	3: ("Right Ball Eject", "RIGHT BALL EJECT", "coil", "used", "27-1500 / 090-5004-01", *YV, "BRN-ORG", "J8-P4"),
	4: ("Center Ball Eject", "CENTER BALL EJECT", "coil", "used", "27-1500 / 090-5004-01", *YV, "BRN-YEL", "J8-P5"),
	5: ("Rocket Ball Eject", "ROCKET BALL EJECT", "coil", "used", "28-1050 / 090-5046-00", *YV, "BRN-GRN", "J8-P6"),
	7: ("Shaker Motor", "SHAKER MOTOR", "motor", "used", "N/A", "RED-WHT", "Shaker Motor Board J1-P1/2", 0, "BRN-VIO", "J8-P8"),
	8: ("Knocker", "KNOCKER", "coil", "used", "23-800 / 090-5001-01", *YV, "BRN-GRY", "J8-P9"),
	9: ("Left Turbo Bumper", "LEFT TURBO BUMPER", "coil", "used", "26-1200 / 090-5044-00", *YV, "BLU-BRN", "J9-P1"),
	10: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", "coil", "used", "26-1200 / 090-5044-00", *YV, "BLU-RED", "J9-P2"),
	11: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", "coil", "used", "26-1200 / 090-5044-00", *YV, "BLU-ORG", "J9-P4"),
	12: ("Left Slingshot", "LEFT SLINGSHOT", "coil", "used", "26-1200 / 090-5044-00", *YV, "BLU-YEL", "J9-P5"),
	13: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", "used", "26-1200 / 090-5044-00", *YV, "BLU-GRN", "J9-P6"),
	14: ("Super VUK (Under Arch)", "SUPER VUK (UNDER ARCH)", "coil", "used", "24-940 / 090-5036-01", *YV, "BLU-BLK", "J9-P7"),
	17: ("5-Ball Trough Lock Ball", "5-BALL TROUGH LOCK BALL", "coil", "used", "25-1240 / 090-5036-01", *BR, "VIO-BRN", "J7-P2"),
	18: ("Up/Down Ramp", "UP/DOWN RAMP", "coil", "used", "27-1500 / 090-5004-01", *BR, "VIO-RED", "J7-P3"),
	19: ("Moon Motor Relay", "MOON MOTOR RELAY", "relay", "used", "24V DC / 10A DPDT", *BR, "VIO-ORG", "J7-P4"),
	20: ("Rocket Motor Relay", "ROCKET MOTOR RELAY", "relay", "used", "24V DC / 10A DPDT", *BR, "VIO-YEL", "J7-P6"),
	21: ("Trap Door", "TRAP DOOR", "coil", "used", "28-1050 / 090-5046-00", *BR, "VIO-GRN", "J7-P7"),
	22: ("8 Ball Lock Plunger", "8 BALL LOCK PLUNGER", "coil", "used", "27-1500 / 090-5004-01", *BR, "VIO-BLU", "J7-P8"),
	23: ("Up/Down Post", "UP/DOWN POST", "coil", "used", "27-1500 / 090-5004-01", *BR, "VIO-BLK", "J7-P9"),
	24: ("Optional Coin Meter", "NOT USED", "coil", "optional", "(shaded)", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	25: ("Flash Lamp 1 (Under Right Ramp)", "Under Right Ramp X3; Backbox Insert X1", "flasher", "used", "3X #906 (165-5004-00); 1X #89 (165-5000-89)", *OR, "BLK-BRN", "J6-P1"),
	26: ("Flash Lamp 2 (Under Right Ramp)", "Under Right Ramp X3; Backbox Insert X1", "flasher", "used", "3X #906 (165-5004-00); 1X #89 (165-5000-89)", *OR, "BLK-RED", "J6-P2"),
	27: ("Flash Lamp 3 (Under Right Ramp)", "Under Right Ramp X3; Backbox Insert X1", "flasher", "used", "3X #906 (165-5004-00); 1X #89 (165-5000-89)", *OR, "BLK-ORG", "J6-P3"),
	28: ("Flash Lamp 4 (Pop Bumpers)", "Pop Bumper Area X2; Backpanel X1; Backbox Insert X1", "flasher", "used", "4X #89 (165-5000-89)", *OR, "BLK-YEL", "J6-P4"),
	29: ("Flash Lamp 5 (Right Side)", "Upper Right Playfield X1; Lower Right Playfield X2; Backpanel X1", "flasher", "used", "4X #89 (165-5000-89)", *OR, "BLK-GRN", "J6-P5"),
	30: ("Flash Lamp 6 (Left Side)", "Upper Left Playfield X1; Lower Left Playfield X1; Backpanel X1", "flasher", "used", "3X #89 (165-5000-89)", *OR, "BLK-BLU", "J6-P6"),
	31: ("Flash Lamp 7 (Pop Bumpers)", "Pop Bumper Area X1; Backpanel X1; Backbox Insert X1", "flasher", "used", "3X #89 (165-5000-89)", *OR, "BLK-VIO", "J6-P7"),
	32: ("Flash Lamp 8 (Rocket)", "Rocket Area X2; Backbox Insert X2", "flasher", "used", "4X #89 (165-5000-89)", *OR, "BLK-GRY", "J6-P8"),
}
FLASHER_QUANTITY = {25: 4, 26: 4, 27: 4, 28: 4, 29: 4, 30: 3, 31: 3, 32: 4}
# The flash lamp's bulbs on the backbox insert or the back panel, which have no playfield position.
FLASHER_OFF_PLAYFIELD = {25: "backbox insert x1", 26: "backbox insert x1", 27: "backbox insert x1", 28: "backpanel x1 and backbox insert x1", 29: "backpanel x1", 31: "backpanel x1 and backbox insert x1", 32: "backbox insert x2"}
FLASHER_UNPLACED_NOTE = {
	29: "the upper right bulb not modelled and the backpanel x1 bulb off the playfield",
	30: "the upper left corner bulb not modelled",
}
FLASHER_LOCATIONS = {
	25: "three #906 under the right ramp and one #89 in the backbox insert",
	26: "three #906 under the right ramp and one #89 in the backbox insert",
	27: "three #906 under the right ramp and one #89 in the backbox insert",
	28: "two #89 at the pop bumpers, one on the backpanel and one in the backbox insert",
	29: "one #89 at the upper right of the playfield, two at the lower right and one on the backpanel",
	30: "three #89 on the playfield: one at the top left corner, one in the rocket area and one at the lower left",
	31: "one #89 at the pop bumpers, one on the backpanel and one in the backbox insert",
	32: "two #89 in the rocket area and two in the backbox insert",
}
# Coils whose winding the manual's pages disagree on with no majority: conflict.coil-windings records the disagreement and the record gives them no part number.
WINDING_CONFLICT = (1,)
# Coils whose winding or part number disagrees between the manual's pages: the record keeps no part number for them.
COIL_PART_DISAGREEMENTS = {
	1: (
		"The pages disagree on the coil: the Coils Detailed Chart prints 25-1240 / 090-5036-01, the Playfield Coil Locations table "
		"(printed page 23) and the I/O Power Driver Board Wiring Diagram (printed page 90) print 24-940, and the 5-Ball Trough (OPTO) "
		"Assembly page (printed page 71) lists the up-kicker coil as 23-800 090-5001-00. The record gives no part number; "
		"conflict.coil-windings carries the disagreement."
	),
	17: (
		"The Coils Detailed Chart prints 25-1240 / 090-5036-01 and the Playfield Coil Locations table and the I/O board wiring diagram "
		"agree on 25-1240, but the trough page's Lock Ball Assembly 500-5684-01 lists the 25-1240 coil as 090-5034-00, and the chart uses"
		" 090-5036-01 for its 24-940 coils too. Each 090- number is a complete coil part number including its sleeve (the same page gives"
		" a separate sleeve its own number, 545-5411-00), so the pages give differing coil part numbers for the same 25-1240 winding: a "
		"part-number detail, not a conflict. The record gives no part number."
	),
	18: (
		"The Coils Detailed Chart prints 27-1500 / 090-5004-01 and the Up-Down Ramp Plunger Assembly (printed page 77) lists the 27-1500 "
		"coil as 090-5004-00: differing coil part numbers, each including its sleeve, for the same 27-1500 "
		"winding, so the record gives no part number."
	),
	22: (
		"The Coils Detailed Chart prints 27-1500 / 090-5004-01 and the 8-Ball Lock Plunger Assembly (printed page 78) lists the 27-1500 "
		"coil as 090-5004-00: differing coil part numbers, each including its sleeve, for the same 27-1500 "
		"winding, so the record gives no part number."
	),
	23: (
		"The Coils Detailed Chart prints 27-1500 / 090-5004-01 and the Up-Down Post Assembly (printed page 73) lists the 27-1500 coil as "
		"090-5004-00: differing coil part numbers, each including its sleeve, for the same 27-1500 "
		"winding, so the record gives no part number."
	),
}
# What the retained table does with each callback (embedded script line numbers).
SOLENOID_SCRIPT = {
	1: "SolCallBack(1) = \"SolBallRelease\" kicks the ball from the kicker sw15 into the shooter lane (lines 175, 622-625)",
	2: "SolCallback(2) = \"SolAPlunger\" kicks the kicker AutoPlunger at the foot of the shooter lane (lines 176, 1543-1545)",
	3: "SolCallback(3) = \"SolRightEject\" kicks the kicker sw47k (lines 177, 668-670)",
	4: "SolCallback(4) = \"SolTopEject\" kicks the kicker sw54k (lines 178, 651-653)",
	5: "SolCallback(5) = \"SolRocketEject\" kicks the ball out of the rocket kicker sw43k (lines 179, 1181-1183)",
	7: "SolCallback(7) = \"ShakeRocket\" starts a timer that nudges the Rocket primitive back and forth (line 180; lines 1262-1278)",
	8: "SolCallback(8) = \"SolKnocker\" plays the knocker sound (lines 181, 1550)",
	9: "the VPX bumper Bumper2 fires itself; no callback", 10: "the VPX bumper Bumper3 fires itself; no callback", 11: "the VPX bumper Bumper1 fires itself; no callback",
	12: "the slingshot wall fires itself; no callback", 13: "the slingshot wall fires itself; no callback",
	14: "SolCallback(14) = \"SolTroughSuperVUKOut\" kicks the ball out of the kicker SubwayBallReleaseSuperVUK (lines 182, 710-712)",
	17: "SolCallback(17) = \"SolTroughLock\" kicks the ball on sw14 onward to sw15 (lines 187, 629-631)",
	18: "SolCallback(18) = \"SolRampLift\" raises the ramp RampLiftVisual while energized and lowers it when it drops, swapping the colliders RampLiftUp and RampLiftDown (lines 188, 1117-1146)",
	19: (
		"SolCallback(19) = \"SolmoonLift\" starts MoonTimer, which turns the moon primitive forward while Q19 is on and sets 37 at the "
		"forward end; once Q19 drops, the timer keeps running and turns the moon back to home, clearing 37 on the way and setting 36 "
		"there, so the return stroke needs no Q19 (lines 189, 1344-1384)"
	),
	20: (
		"SolCallback(20) = \"SolRocketLift\": a rising edge starts RocketTimer and the motor sound, and the falling edge only stops the "
		"sound; RocketTimer runs on, tilting the rocket primitive to its next limit, where at the top it kicks a held ball out of sw43k, "
		"sets 51 and clears 50, and back home it sets 50 (lines 190, 1189-1247)"
	),
	21: "SolCallback(21) = \"SolTrapDoor\" swings the trapDoorPrim primitive (lines 191, 757-785)",
	22: "SolCallback(22) = \"Sol8BLockPlunger\" drops the post MultiBallPost, kicks the balls out of sw17b-sw24b and clears 17-24 (lines 192, 791-818)",
	23: "SolCallback(23) = \"SolDrainPost\" raises the primitive DrainPost while energized (lines 193, 680-690)",
	25: "SolCallback(25) = \"SolFLamp1\" sets the lamp channel 101 and the backglass flasher BGFlamp1 (lines 197, 3962-3969)",
	26: "SolCallback(26) = \"SolFLamp2\" sets the lamp channel 102 and BGFlamp2 (lines 198, 3974-3981)",
	27: "SolCallback(27) = \"SolFLamp3\" sets the lamp channel 103 and BGFlamp3 (lines 199, 3986-3993)",
	28: "SolCallback(28) = \"SolFLamp4\" sets the lamp channel 104, fires the dome FlasherFlash6 and BGFlamp4 (lines 200, 3998-4006)",
	29: "SolCallback(29) = \"SolFLamp5\" fires the domes FlasherFlash1, FlasherFlash2 and FlasherFlash5 (lines 201, 4010-4014)",
	30: "SolCallback(30) = \"SolFLamp6\" fires the domes FlasherFlash3 and FlasherFlash4 (lines 202, 4018-4021)",
	31: "SolCallback(31) = \"SolFLamp7\" sets the lamp channel 107, fires the dome FlasherFlash7 and BGFlamp7 (lines 203, 4025-4033)",
	32: "SolCallback(32) = \"SolFLamp8\" switches the lights lf8a, lf8b and lf8c and the backglass flashers BGFlamp8a and BGFlamp8b (lines 204, 4037-4048)",
}
# What the harness runs showed for each output (evidence step labels).
SOLENOID_RUNTIME = {
	1: "the ROM fired it as the served ball reached the trough VUK opto 15 and dropped it when the opto cleared",
	21: "it never fired: the scenario holds the lock positions 17-24 closed from boot, so the ROM found the 8-ball lock full",
	2: (
		"pressing the abort handle launch button 9 with the ball on the shooter lane drew nine pulses; the scenario kept the shooter lane"
		" switch 16 closed through them, and the ROM displayed 'OPERATOR ALERT! #2 AUTO LAUNCH COIL MALFUNCTION', an artifact of the "
		"scenario"
	),
	3: (
		"holding a ball on the right ball eject 47 drew no kick within that step: the hold started the Lander Video Mode (the DMD frames "
		"of steps 48 and 49), and the ROM switched the G.I. off and dropped the flipper enables. Q3 fired once later, during the left "
		"flipper button step 54, after the video mode's frames; what triggered it is not established"
	),
	4: "a ball held on the center ball eject 54 drew two pulses and its release one more",
	5: "it pulsed once at boot, a ball held on the rocket ball eject 43 drew nine pulses and its release one more",
	7: (
		"it pulsed with each turbo bumper, the launch and the rocket and center ejects, and once during the left flipper button step 54, "
		"cause not established"
	),
	9: "it answered the left turbo bumper switch 33 twice",
	10: "it answered the bottom turbo bumper switch 34 twice",
	11: "it answered the right turbo bumper switch 35 twice",
	12: "it answered the left slingshot switch 61",
	13: "it answered the right slingshot switch 62",
	14: (
		"a ball held on the super VUK switch 48 drew ten pulses; the scenario kept 48 closed through them, and on apollo2 and apollo1 the"
		" DMD frames that follow show 'OPERATOR ALERT! #14 SUPER VUK (UNDER ARCH) COIL MALFUNCTION', an artifact of the scenario"
	),
	17: "the ROM energized it on Start to serve a ball, released it when the ball reached the up-kicker opto 15, and pulsed it again at the drain",
	18: "the right ramp exit right switch 56 raised it and held it, and the left outlane 57 dropped it",
	23: (
		"a ball held on the rocket ball eject drew one pulse; it rose during the left flipper button step 54 and fell during the right "
		"one, after the right-eject video mode and the super VUK steps, cause not established"
	),
	24: "each coin on the center slot 5 pulsed it four times",
	25: "it flashed from the moon bank's right target 32 and from the ramp switches 55 and 56", 26: "it flashed from the moon bank's right target 32 and from the ramp switches 55 and 56",
	27: "it flashed from the moon bank's right target 32 and from the ramp switches 55 and 56",
	28: (
		"it flashed in all three with the turbo bumpers, the moon bank targets 29-31, the top lanes 52 and 53 and the center eject 54; on "
		"apollo13 and apollo2 also with each coin, the launch, the orbits 45 and 46, the rocket eject, the super VUK and the drain"
	),
	29: (
		"it flashed in all three with the right slingshot 62 and the right return lane 60, and during the left flipper button step (twice on "
		"apollo13, once on apollo2 and apollo1); on apollo13 and "
		"apollo2 also with the launch, the right outlane 58, the orbits, the rocket eject, the super VUK and the drain"
	),
	30: (
		"it flashed in all three with the D-O-C-K targets 25-28, the left slingshot 61 and the left return lane 59; on apollo13 and apollo2 "
		"also with the launch, the left outlane 57, the orbits, the rocket eject, the super VUK and the drain"
	),
	31: (
		"it flashed in all three with the turbo bumpers and the top lanes; on apollo13 and apollo2 also with the launch, the orbits, the "
		"rocket eject, the super VUK and the drain"
	),
	32: "it flashed from the rocket ball eject 43 in all three and at the drain on apollo13 and apollo2",
}
SOLENOID_NOT_SEEN = {
	8: "No harness run fired it.",
	19: "No harness run ran the moon motor, so the moon home and forward switches were never exercised.",
	20: (
		"No harness run ran the rocket motor, so the rocket home and up switches were never exercised. On apollo13 the DMD frames after "
		"the super VUK steps show 'OPERATOR ALERT! #20 ROCKET MOTOR RELAY COIL MALFUNCTION', although PinMAME published no Q20 change in "
		"that run; the scenario holds the rocket home switch 50 closed and runs no mechanism, so the alert comes from the scenario, and "
		"what triggered it is not established."
	),
	22: "No harness run released the 8-ball lock.",
}


def q_output_id(number: int) -> str:
	return f"device.q{number}-{slug(Q_OUTPUTS[number][0])}"


def _q_wiring(number: int) -> dict[str, Any]:
	label, printed, kind, availability, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	wiring: dict[str, Any] = {
		"board": "Whitestar I/O Power Driver board", "driver_transistor": f"Q{number}", "control_wire": control_wire,
		"control_connection": control_connection, "power_wire": power_wire, "power_connection": power_connection,
		"nominal_voltage_v": voltage, "voltage_type": "dc",
	}
	if number == 7:
		# The Shaker Motor Board takes its own AC feed from the transformer; the two wiring pages read it as 15 and 16 VAC.
		del wiring["nominal_voltage_v"]
		wiring["voltage_type"] = "ac"
	return wiring


def _q_output(number: int) -> dict[str, Any]:
	label, printed, kind, availability, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	address = number
	identifier = q_output_id(number)
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
	physical: dict[str, Any] = {}
	coil_part = part.split(" / ")[-1]
	if number not in COIL_PART_DISAGREEMENTS and number not in WINDING_CONFLICT and re.fullmatch(r"\d{3}-\d{4}-\d{2}", coil_part):
		physical["part_number"] = coil_part
	if kind == "flasher":
		notes = (
			f'Coils Detailed Chart Table Continued (printed page 25) flash lamp #{number - 24}: drive transistor Q{number}, control '
			f'{control_wire} {control_connection}, power ORG J6-P10 20v, locations "{printed}", bulbs "{part}".'
		)
	else:
		notes = f'Coils Detailed Chart Table (printed page 24) row #{number} "{printed}": drive transistor Q{number}, cell "{part}".'
	if number in FLASHER_LOCATIONS:
		physical["location"] = FLASHER_LOCATIONS[number]
		physical["quantity"] = FLASHER_QUANTITY[number]
		if number >= 28:
			physical["part_number"] = "165-5000-89"
		else:
			notes += " The four bulbs are three #906 (165-5004-00) and one #89 (165-5000-89), so the record gives the quantity and no single part number."
		notes += (
			" se.c types solenoids 25-32 as #89 flash lamps (CORE_MODOUT_BULB_89_20V_DC_WPC) for every driver whose root is apollo13."
		)
		if number != 30:
			notes += f" The bulbs that are not on the playfield ({FLASHER_OFF_PLAYFIELD[number]}) have no playfield position."
		if number in (28, 29, 31):
			notes += (
				" The Back Panel Assembly 500-6028-00-44 (item 16 of the Upper Trough/Trap Door Assy., printed page 79) carries three Mini Mars "
				"(Red) domes (550-5055-02 on the scan, not certain) with #89 bulbs, and the I/O board wiring diagram gives one BACK PANEL X 1 "
				"bulb each to F4, F5 and F7, so this group's back-panel bulb is one of those three domes."
			)
		if number in (25, 26, 27):
			notes += (
				" The Playfield Flash Lamp Locations drawing (printed page 23) draws 1, 2 and 3 as three groups of '3 2 1' down the long "
				"right-hand ramp, in black boxes, and the Backbox Insert Flash Lamp Locations page (printed page 22) draws one of each in "
				"the insert."
			)
			notes += (
				" The Playfield - Wedge Base Type Bulbs and Sockets page (printed page 65) lists 15 #906 Wedge Base Bulbs 165-5004-00, where the "
				"flash lamps account for nine (three under the right ramp on each of Q25-Q27); the page notes 'Size and/or quantities may change "
				"during production', and its socket notes allow #906 bulbs on the lamp boards too. No page places the other six, so the record "
				"assigns them no socket."
			)
		if number == 28:
			notes += (
				" The I/O board wiring diagram (printed page 90) labels this group 'INSERT X 1 / POPS X 1 BACK PANEL X 1', one pop bulb "
				"fewer than the chart's 'Pop Bumper Area X2' and the location drawing's two boxes at the pops; the record follows the chart "
				"and the drawing."
			)
		if number == 30:
			notes += (
				" Every page gives this group three #89 bulbs. The Coils Detailed Chart prints 'Upper Left Playfield X1; Lower Left Playfield X1;"
				" Backpanel X1' and the flash lamp table on printed page 23 'UPR-LT X1, LWR-LT X1, BP (Backpanel) X1'. The I/O board wiring "
				"diagram (printed page 90) labels it 'UPPER LEFT X 1 / ROCKET X 1 LOWER LEFT X 1', and the Playfield Flash Lamp Locations drawing"
				" (printed page 23) draws three black (below-playfield) boxes marked 6 on the playfield: at the top left corner, left of the "
				"rocket beside a white 8 box, and at the lower left edge. The Back Panel Assembly 500-6028-00-44 (item 16 of the Upper "
				"Trough/Trap Door Assy., printed page 79) carries three Mini Mars (Red) domes (550-5055-02 on the scan, not certain), which the "
				"I/O board diagram gives to F4, F5 and F7 (BACK PANEL X 1 each); the chart's backpanel bulb for F6 would be a fourth. The "
				"diagram, the drawing and the back-panel assembly agree, so all three of this group's bulbs are on the playfield and the chart's "
				"and the flash lamp table's backpanel bulb is the outlier; this is a disagreement between summary tables and the drawings, not a "
				"conflict. The table's domes stand at the drawing's rocket-area box (Flasherbase4) and its lower left box (Flasherbase3); it "
				"models no bulb at the top left corner, so that bulb has no placement. The drawing draws both placed bulbs below the playfield "
				"and the table models above-playfield domes there, so both placements are projections, not the bulbs' own sockets."
			)
		if number == 31:
			notes += (
				" The I/O board wiring diagram labels this group 'INSERT X 1 / BACK PANEL X 1 POPS 2', one pop bulb more than the chart's "
				"'Pop Bumper Area X1' and the location drawing's one box; the record follows the chart and the drawing."
			)
		if number == 29:
			notes += (
				" The location drawing draws its upper right bulb in a white box at the top right corner and its two lower right bulbs in black "
				"boxes down the right side. The retained table's dome Flasherbase5, which SolFLamp5 fires, stands upright on the back edge of the"
				" playfield in the same mounting as Flasherbase6 (F4) and Flasherbase7 (F7): the three back-panel domes, so it is this group's "
				"back-panel bulb and has no playfield placement. The table models no object for the upper right bulb, so that bulb has no "
				"placement either. The two lower right placements are the domes Flasherbase1 and Flasherbase2, which the table models above the "
				"playfield where the drawing draws below-playfield bulbs: projections, not the bulbs' own sockets."
			)
		if number == 32:
			notes += " The location drawing draws its two rocket-area bulbs in white boxes; the Rocket Ramp Assembly (printed page 80) carries two #89 bulbs on laydown sockets."
	if number in COIL_PART_DISAGREEMENTS:
		notes += f" {COIL_PART_DISAGREEMENTS[number]}"
	if number in (9, 10, 11):
		notes += (
			" The Playfield Coil Locations table (printed page 23) prints 23-700 for the turbo bumpers; the chart, the turbo bumper parts "
			"page (printed page 75, Coil 26-1200 incl. Coil Sleeve 090-5044-00) and the I/O board wiring diagram print 26-1200."
			" Only the Playfield Coil Locations table, a summary, disagrees: the chart, the I/O board wiring diagram and the coil's own assembly page agree, so the record follows them and this is not a conflict."
		)
	if number in (12, 13):
		notes += (
			" The Playfield Coil Locations table prints 23-800 for the slingshots; the chart, the Slingshot Assemblies 500-5849-01 page "
			"(printed page 73, Coil 26-1200 incl. Coil Sleeve 090-5044-00) and the I/O board wiring diagram print 26-1200."
			" Only the Playfield Coil Locations table, a summary, disagrees: the chart, the I/O board wiring diagram and the coil's own assembly page agree, so the record follows them and this is not a conflict."
		)
	if number == 2:
		notes += " The Auto Ball Launch (Shooter Lane) Assembly 500-5969-01-44 (printed page 70) carries the 24-940 coil 090-5036-01 and the shooter-lane switch 16."
	if number in (3, 4):
		notes += " One of the two Regular VUK Assemblies 500-5839-02-44 (Right & Center Ball Ejects, printed page 74), Coil 27-1500 incl. Coil Sleeve 090-5004-01."
		notes += " The I/O board wiring diagram labels it " + ("'RIGHT EJECT'." if number == 3 else "'CENTER EJECT'.")
	if number == 5:
		notes += (
			" The Rocket Ramp Assembly's Mini-VUK Assembly 515-6441-00 (printed page 80) carries the 28-1050 coil 090-5046-00 that kicks the "
			"ball out of the rocket. The I/O board wiring diagram labels Q5 'LEFT EJECT'; the Playfield Coil Locations drawing draws coil 5 "
			"in a white box at the top of the rocket assembly."
		)
	if number == 14:
		notes += " The Super VUK Assembly (Under Arch) 500-5880-00-44 (printed page 74) carries the 24-940 coil 090-5036-01."
		notes += (
			" The Playfield Overview (printed page 5) says a ball fed into the trough by the rocket (up position) or the moon magnet 'rolls "
			"down to this VUK and is kicked out and fed into the 5-Ball Trough', from which the trough serves it to the shooter lane and the "
			"auto launch; the retained script's comment on SolCallback(14) reads 'VUK under apron controlling rocket ball from subway to "
			"TroughVUKOut' (line 182)."
		)
	if number == 7:
		notes += (
			" The chart's coil cell reads N/A, and its power cells repeat the 50 V coil supply (YEL-VIO J10-4/5 50v). The wiring diagrams "
			"draw no coil on Q7: the I/O board wiring diagram (printed page 90) runs J8-8 BRN/VIO to J1 pins 8 and 7 of the 'SHAKER MOTOR BD "
			"530-5065-00' [?], and the cabinet wiring diagram (printed page 98) draws the same board as '520-5065-00' [?]; the board number "
			"is uncertain on both scans. Both draw the transformer lead (RED/WHT, '+15 VAC' on page 90 and '+16 VAC' on page 98) into J1 pin "
			"2, joined to pin 1, feeding one 2.5A fuse and one 1N5404 diode. A separate line on J1 pins 3 and 4 (joined; page 98 prints 3 and"
			" 4, and page 90's second digit is unclear) feeds the other two 2.5A fuses, each with a 1N5404 diode: the upper diode ends at a "
			"contact marked N.C., and the middle one joins the transformer branch's output, which runs through a '1 RESISTOR' to J2 and the "
			"'CABINET SHAKER MOTOR 12VDC' (RED and BLU). The backbox fuse chart lists the Shaker Motor Bd. fuses as F2 and F3, 2-1/2A 250v "
			"Slo-Blo, 9v DC. The record gives the board's AC feed as the power and no nominal voltage, because the two pages read 15 and 16 "
			"VAC. "
			"The Shaker Motor Assembly 515-5893-00 (printed page 76) carries the Shaker (Vibrator) Motor 041-5029-00 with two weights; "
			"Appendix F lists it as 'Motor Vibrator'. The Playfield Coil Locations drawing puts 7 'Located in the Cabinet'."
		)
		physical["location"] = "cabinet (shaker motor)"
		physical["part_number"] = "041-5029-00"
	if number == 8:
		notes += (
			" The Knocker Assembly 500-5081-00 (printed page 76) carries the 23-800 coil 090-5001-01; the Playfield Coil Locations drawing "
			"puts 8 'Located in the Cabinet', and the cabinet wiring diagram draws the KNOCKER from J10-4 YEL/VIO 50VDC to J8-9 BRN/GRY "
			"'COIL DRV 8 Q8'."
		)
		physical["location"] = "cabinet (knocker)"
	if number in (17,):
		notes += (
			" The Lock Ball Assembly 500-5684-01 on the 5-Ball Trough (printed page 71) holds the trough's balls back from the up-kicker; "
			"the I/O board wiring diagram labels Q17 '5 BALL LOCKOUT'."
		)
	if number == 18:
		notes += " The Up-Down Ramp Plunger Assembly 500-6044-00-44 (printed page 77) carries the 27-1500 coil and lifts the Up-Down Metal Ramp Assembly 500-6042-00-44 through its post link."
	if number in (19, 20):
		toy = "moon" if number == 19 else "rocket"
		motor = ("Multi Motor 24v A.C. 50/60Hz 3W 6 RPM CCW 515-6487-00, on the Moon Unit's Motor, Bracket & Cam Sub-Assembly 515-6407-00" if number == 19
			else "Bowman Motor 24v A.C. 60Hz 3W 6 RPM CCW 515-6383-00, on the Rocket Ramp's Motor, Bracket & Cam Sub-Assembly 515-6414-00")
		notes += (
			f" The chart prints '24V DC / 10A DPDT' in place of a coil: Q{number} drives the coil of one of the two Aux. Relay Boards "
			"(Playfield - Boards, printed page 64, A1 520-5010-00, Qty. 2) from the 20 VDC J7-1 rail, and the relay switches the 24 VAC "
			f"{toy} motor (the I/O board wiring diagram's {'MOON' if number == 19 else 'ROCKET'} RELAY board, its contacts feeding the motor "
			f"from J10-10 YEL/BLK and J11-{2 if number == 19 else 3}; the backbox fuse chart's F28 3A 24v AC 'Special Relay/Motors'). Appendix F "
			f"lists the {motor}. The Apollo Specific {'Moon' if number == 19 else 'Rocket'} Test (printed page 30): 'The motor on this "
			f"mechanism is controlled by a Relay driven by Q{number} on the I/O Power Driver Board.'"
		)
		notes += (
			" The Playfield - Boards page (printed page 64) draws the playfield's underside and shows the two Aux. Relay Boards A1 side by "
			"side at its rear edge near the centre; it does not say which board carries which relay. The retained table models no relay, so "
			"the relay has no placement."
		)
	if number == 21:
		notes += (
			" The Upper Trough/Trap Door Assy. 500-6031-00-44 (printed page 79), attached to the Back Panel Assembly 500-6028-00-44, "
			"carries the 28-1050 coil 090-5046-00, a crank arm and the trap door plate; the Playfield Coil Locations drawing draws coil 21 in "
			"a white box at the top centre edge of the playfield. No switch senses the door."
		)
		notes += (
			" The trap-door probe boots with the 8-ball lock trough empty. Every ROM then displayed 'PLEASE STAND BY RELOADING 8 BALL LOCK "
			"MECHANISM!' and, while it reloaded, held Q21 on for about 1.5 s at a time, each hold beginning within 0.3"
			" s of an auto launch pulse (2), though not every pulse drew one: in the launch steps two holds while the scenario's ball sat on the shooter lane switch 16 (step 12: 2 = 1, 0, 1, "
			"0 and 21 = 1, 0, 1, the second hold ending in the launch button step 13) and one as the ball left the lane (step 14: 2 = 1, 0 "
			"and 21 = 1, 0). apollo13 began a game on Start; apollo2 and apollo1 began none and ran the same reload cycle in attract mode "
			"from boot, so their pulses are the ROM's own cycle rather than responses to the scenario's ball. In the gameplay runs, which "
			"hold 17-24 closed, Q21 never fired. So the ROM energizes Q21 to send launched balls into the lock: Q21 on opens the trap door to"
			" the 8-ball lock trough, and with Q21 off the door stays closed and launched balls pass over it to the top lanes (printed page "
			"5). After the probe closed 17, apollo13 pulsed Q17, Q1 and Q2 again without Q21; with the trough switches held no ball moved, "
			"and what those launches were for is not established."
		)
		refs += ALL_RUNS
	if number == 22:
		notes += (
			" The 8-Ball Lock Plunger Assembly 500-5867-01-44 (printed page 78, '(Locks balls in the 8-Ball Lock Trough Assy.)') carries the "
			"27-1500 coil 090-5004-00; the I/O board wiring diagram labels Q22 '8 BALL RELEASE'."
		)
	if number == 23:
		notes += (
			" The Up-Down Post Assembly 500-6023-00-44 (printed page 73) carries the 27-1500 coil 090-5004-00; the Playfield Coil Locations "
			"drawing draws coil 23 at the bottom centre, between the flippers. IPDB: 'Up-post between flippers prevents ball drains for the "
			"first 30 seconds of the multiball'. "
			"The rules (printed page 8, 13 Ball Multiball Rocket Jackpots) say instead that 'The Up/Down Bumper Post remains up for about the"
			" first 10 seconds of 13 Ball Play'. IPDB gives its figure right after describing the 13-ball multiball and names no other "
			"mode, so the two are disagreeing readings of the same multiball; no harness run started it, and the record keeps both."
		)
		refs += (IDENTITY_SOURCE,)
	if number == 24:
		notes += (
			" The chart prints the row NOT USED, shaded, and the Playfield Coil Locations page lists 24 among the coils not used; the I/O "
			"board wiring diagram labels Q24 'COIN METER' with a coil 'IF REQUIRED' on J7-10 VIO/GRY CABINET, and the cabinet wiring "
			"diagram's TO COIN METER box routes Q24 (J7-10, VIO/GRY) and +5VDC (J16-7, RED) to the meter. The I/O board diagram draws its "
			"optional coil on the J7 branch, whose pin 1 is the 20 VDC BRN rail of the other J7 drivers; the record follows the cabinet "
			"page, because it draws the cabinet harness and the connector the meter plugs into, where the I/O board diagram draws only the "
			"board side. No stock device is fitted; the "
			"ROM drives it, so a recreation that fits a meter binds it here."
		)
		physical["location"] = "cabinet (coin meter, when fitted)"
	if number in SOLENOID_SCRIPT:
		notes += f" Retained table script: {SOLENOID_SCRIPT[number]}."
		refs += (VPX_SCRIPT_SOURCE,)
	if number in SOLENOID_RUNTIME:
		notes += f" In the gameplay harness runs {SOLENOID_RUNTIME[number]}."
		refs += ALL_RUNS
	if number in SOLENOID_NOT_SEEN:
		notes += f" {SOLENOID_NOT_SEEN[number]}"
		refs += ALL_RUNS
	extra: dict[str, Any] = {"aliases": [{"namespace": "pinmame.solenoid", "value": str(address)}, {"namespace": "manual.address", "value": f"Q{number}"}], "wiring": _q_wiring(number)}
	role = "emitter" if kind == "flasher" else "effect"
	if number in (7, 8, 24):
		extra["roles"] = {7: ["cabinet.shaker"], 8: ["cabinet.knocker"], 24: ["cabinet.coin-meter"]}[number]
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	else:
		spatial = located("solenoid", address, identifier, role)
		if spatial:
			extra["spatial"] = spatial
			notes += _placement_note("solenoid", address)
			refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
		unplaced = _spatial_seed()["unplaced_solenoid_objects"].get(str(address))
		if unplaced:
			notes += " Not placed: " + "; ".join(f"the {item['type']} {item['object']} ({item['reason']})" for item in unplaced) + "."
			refs += (VPX_TABLE_SOURCE,)
	physical["notes"] = notes
	status = "validated"
	if number in WINDING_CONFLICT:
		status = "conflicted"
		refs += (MANUAL_ASSEMBLY_SOURCE,)
	return _device(identifier, label, kind, SOLENOID_GROUP, address, availability, refs, status, physical=physical, **extra)


def _unused_q6() -> dict[str, Any]:
	return _device(
		"device.q6-not-used", "Not Used Driver Q6", "coil", SOLENOID_GROUP, 6, "unused", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE) + ALL_RUNS,
		aliases=[{"namespace": "pinmame.solenoid", "value": "6"}, {"namespace": "manual.address", "value": "Q6"}],
		physical={"notes": (
			"Coils Detailed Chart Table (printed page 24) row #6 prints NOT USED on a shaded band: drive transistor Q6, control BRN-BLU "
			"J8-P7, power BRN with dashes in the connection and voltage cells and a blank coil cell. The I/O board wiring diagram (printed "
			"page 90) prints 'Q6 NOT USED' with 'NO COIL AT THIS LOCATION', the Playfield Coil Locations page lists 6 among the coils not "
			"used and draws no coil 6, the retained script registers no callback for it, and no harness run saw the address change."
		)},
		wiring={"board": "Whitestar I/O Power Driver board", "driver_transistor": "Q6", "control_wire": "BRN-BLU", "control_connection": "J8-P7"},
		spatial=not_applicable("unused", MANUAL_SOURCE),
	)


FLIPPER_ENABLE_NOTE = (
	"Coils Detailed Chart Table (printed page 24) row #{q} '{side_upper} FLIPPER ENABLE' (Q{q}, {wire} {pin}, power {power} J10-4/5 "
	"50v, coil cell 22-1080 / 090-5032-00). The I/O board wiring diagram (printed page 90) labels Q{q} '{side_upper} FLIPPER GND' and "
	"draws it, with its pair, in a small box toward the flipper board; the Playfield Coil Locations table names it '{side_title} Flipper "
	"Enable' with no gauge. se_solenoid_w moves physical Q{q} from public {q} to {power_phase}, and core_getSol reports {canonical} as set "
	"whenever {power_phase} is. On Apollo 13 this is a flipper enable, not a per-flip pulse: se.c's own comment reads 'For apollo13, fast "
	"flips is not really necessary: The flipper \"solenoids\" are enable/disable flags'. The 2-Flipper Solid State Flipper Board "
	"520-5080-00 fires the {side} flipper coil (22-1080, 090-5032-00, on the Flipper Assembly {assembly}) from the cabinet button itself "
	"while the CPU holds the enable. The 2-Flipper Wiring Diagram (printed page 99) wires this coil, with its diode, between SSFB "
	"{ssfb_pins} ({coil_wire}) and I/O board {io_pin} ({io_wire}), Q{q}'s output, and the SSFB schematic (printed page 102) drives "
	"{ssfb_pins} (COIL \"{letter}\") through fuse {fuse} from {drivers}. The coil chart's Flipper Coils table (printed page 24) prints "
	"this coil's output as '{output}' on {chart_pins}, against both pages on the pins{driver_clause}; the record follows the wiring "
	"diagram and the schematic. In every gameplay harness run the ROM raised 45-48 together "
	"when the abort handle launch button 9 was pressed with the ball on the shooter lane, dropped them all when a ball was held on the "
	"right ball eject 47, raised them again when a ball was held on the super VUK 48 and dropped them at the drain. sega2.vbs sets "
	"UseSolenoids = 2 ('This game requires UseSolenoids = 2 for proper flipper activation') with GameOnSolenoid = 48, so VPinMAME's "
	"vpmFlips fires the retained table's bats from the flipper keys while 48 is set"
)


def _flipper_enable(address: int) -> dict[str, Any]:
	q, side, canonical, power_phase = (16, "right", 46, 45) if address in (45, 46) else (15, "left", 48, 47)
	wire, pin, power = ("ORG-VIO", "J9-P9", "BLU-YEL") if q == 16 else ("ORG-GRY", "J9-P8", "GRY-YEL")
	assembly = "500-5944-02 (lower right)" if q == 16 else "500-5944-12 (lower left)"
	output = "50v Q2, Q3, / 8vAC SR1" if q == 16 else "50v Q2, Q10, / 8vAC S R2"
	# The 2-Flipper Wiring Diagram (printed page 99) and the SSFB schematic (printed page 102) against the chart's pins.
	ssfb = (
		dict(ssfb_pins="CN2-4/5", coil_wire="BLU/YEL", io_pin="J9-9", io_wire="ORG/VIO", letter="A", fuse="F1", drivers="Q2 (TIP32C) and Q3 (TIP36C)", chart_pins="CN2-7, 8", driver_clause="")
		if q == 16 else
		dict(ssfb_pins="CN2-1/2", coil_wire="GRY/YEL", io_pin="J9-8", io_wire="ORG/GRY", letter="B", fuse="F3", drivers="Q9 (TIP32C) and Q10 (TIP36C)", chart_pins="CN2-4, 5",
			driver_clause=" and on Q2, which the schematic gives to the right coil")
	)
	notes = FLIPPER_ENABLE_NOTE.format(q=q, side=side, side_upper=side.upper(), side_title=side.capitalize(), wire=wire, pin=pin, power=power,
		canonical=canonical, power_phase=power_phase, assembly=assembly, output=output, **ssfb)
	hold_view = address == canonical
	if hold_view:
		notes += f". The retained script binds the bat routine to this address (SolCallback(sL{'R' if q == 16 else 'L'}Flipper), sL{'R' if q == 16 else 'L'}Flipper = {canonical}, line {185 if q == 16 else 186})."
		notes += f" It mirrors public {power_phase}, which carries the manual address Q{q}, so it carries no manual alias of its own."
	else:
		notes += f"; the retained script binds SolCallback({q}) to a DOF-only routine (line {183 if q == 15 else 184})."
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE, VPM_LIBRARY_SOURCE) + ALL_RUNS
	identifier = f"device.q{q}-{side}-flipper-enable" + ("-hold-view" if hold_view else "")
	return _device(
		identifier, f"{side.capitalize()} Flipper Enable" + (" (Hold View)" if hold_view else ""), "control_signal", SOLENOID_GROUP, address, "used", refs,
		aliases=[{"namespace": "pinmame.solenoid", "value": str(address)}] + ([] if hold_view else [{"namespace": "manual.address", "value": f"Q{q}"}]),
		roles=[f"flipper.lower.{side}"], physical={"notes": notes},
		wiring={"board": "Whitestar I/O Power Driver board", "driver_transistor": f"Q{q}", "control_wire": wire, "control_connection": pin},
		spatial=not_applicable("internal_nonvisual", CORE_SOURCE, MANUAL_SOURCE),
	)


MAGNET_NOTE = (
	"The Aux. Data Line rows of the Coils Detailed Chart Table Continued (printed page 25) list '#1 Magnet Grab' and '#2 Magnet Hold', "
	"both on the Magnet Driver board under the playfield with the same control (BLUE, P4) and power (YEL-VIO, P3, 50v) cells: two modes "
	"of one magnet. The Playfield Magnet Interface & 7-Segment Display Board Diagram (printed page 93) draws the board 520-5130-06 "
	"latching the I/O board's auxiliary data on its own connector J2: I/O board J2 pins 1, 2, 3 and 5 (ORN/BRN, ORN/RED, ORN/BLK, "
	"ORN/YEL) reach the board's J2 pins 9, 1, 2 and 3, labelled D0-D3 and BCD0-BCD3 for the 7-segment digit; I/O J2-6 (ORN/GRN) "
	"reaches its J2-6, D4 'HOLD'; I/O J2-7 (ORN/BLU) reaches its J2-5, D5, whose label reads 'DN' on the scan and may be 'ON'; "
	"and I/O J2-8 (ORN/VIO) and J2-9 (ORN/GRY) reach its J2-8 and J2-7, labelled D6 and D7 with no signal name. The clock "
	"(I/O J3-11 BLU/WHT) and clear (I/O J3-12 WHT/BRN/BLK) reach its J2-10 and J2-4. The page prints the PORT DATA table "
	"'D4 HOLD' and 'D5 DN [?]' under the brace 'MOON MAGNET'. The board drives the gate of MOSFET Q3 on the "
	"AUX-DRV Magnet Driver 520-5130-02 (BLU/WHT, 18 gauge), which switches the MOON MAGNET coil (BLU, driver terminal 4); the "
	"coil's other end reaches +50V through a fuse the diagram prints as 3A, in series with the coil, while the driver's terminal 3 "
	"(YEL/VIO) has its own +50V connection, to the flyback diode D10. The I/O board wiring diagram (printed page 90) feeds the "
	"driver from J10 P4/5 YEL/VIO 50 VDC through a 4A S/B fuse, and the backbox fuse chart lists a 4A 250v Slo-Blo 50v DC 'Moon "
	"Magnet' fuse under the playfield near the back. Whether the 3A coil fuse and the 4A slow-blow are one fuse read two ways is not "
	"settled; no recreation consumes it. The Moon Unit Assembly (printed page 82) "
	"carries the Magnet Coil "
	"(090-5042-01 on the scan, not certain) inside the moon. se.c's 520-5130-06 block ('a modulated magnet driver (2 bits Hold/On to "
	"define between 3 operation modes)') latches the board's data on DSTB and publishes D5 at public 33 and D4 at public 34, and clears "
	"both on ESTB; it drives no other output for this board. "
)


def _magnet(address: int) -> dict[str, Any]:
	bit = "D5" if address == 33 else "D4"
	label = "Moon Magnet Grab (D5)" if address == 33 else "Moon Magnet Hold (D4)"
	notes = MAGNET_NOTE + (
		"This is D5, the bit the diagram labels 'DN' (or 'ON'), on ORN/BLU from I/O board J2-7 to the interface board's J2-5. The chart names the two modes Grab and Hold and the "
		"diagram names D4 HOLD, so the record names D5 Grab by elimination; se.c's 'Hold/On' agrees that D5 is the other bit. "
		if address == 33 else
		"This is D4, the bit the diagram labels HOLD, on ORN/GRN from I/O board J2-6 to the interface board's J2-6, the chart's "
		"'Magnet Hold'. "
	) + (
		"Both addresses drive the one moon magnet, so a recreation energizes that magnet when either is set and may model the hold mode "
		"as the weaker of the two. No scenario brought a ball to the moon. "
	) + (
		"The only change at 33 in any harness run was one pulse of about 0.8 s in apollo13's trap-door probe, in the coil sequence the "
		"ROM ran at boot with the lock trough empty (5, 4, 1, 3, 14, 2, 18, 9, 10, 11, 23, 12, 13, 33, then 5), like the ball search the "
		"dedicated-input probe shows. "
		if address == 33 else
		"No harness run saw it change. "
	) + (
		"The retained script binds only this bit: SolCallback(34) = \"SolMoon\" (line 194) turns the cvpmMagnet mmoon (InitMagnet "
		"mMoonLock, line 333) on while the moon is home, and the moon routine reads Controller.Solenoid(34) (lines 1360, 1375)."
		if address == 34 else
		"The retained script binds no callback to 33."
	)
	identifier = f"device.{address}-{slug(label)}"
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE) + ALL_RUNS
	extra: dict[str, Any] = {}
	spatial = located("solenoid", address, identifier, "effect")
	if spatial:
		extra["spatial"] = spatial
		notes += _placement_note("solenoid", address)
		refs += (VPX_TABLE_SOURCE,)
	return _device(
		identifier, label, "magnet", SOLENOID_GROUP, address, "used", refs,
		aliases=[{"namespace": "pinmame.solenoid", "value": str(address)}, {"namespace": "manual.address", "value": bit}],
		physical={"location": "inside the moon", "notes": notes},
		# The board's own J2 pins; the I/O board pins (J2-7 and J2-6) and the magnet's +50 V feed are in the notes.
		wiring={"board": "Playfield Magnet Interface & 7-Segment Display Board 520-5130-06", "control_wire": "ORN/BLU" if address == 33 else "ORN/GRN",
			"control_connection": "J2-5" if address == 33 else "J2-6", "nominal_voltage_v": 50, "voltage_type": "dc"},
		**extra,
	)


def solenoid_outputs() -> list[dict[str, Any]]:
	items = [_q_output(number) for number in Q_OUTPUTS]
	items.append(_unused_q6())
	items.append(_device(
		"virtual.15-fast-flip-game-on", "Whitestar Fast-Flip / Game-On State (apollo13 only)", "virtual", SOLENOID_GROUP, 15, "used",
		(CORE_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE) + ALL_RUNS,
		aliases=[{"namespace": "pinmame.solenoid", "value": "15"}],
		physical={"notes": (
			"se.c sets public 15 while the ROM's fast-flip byte is non-zero. MACHINE_INIT(se) places that byte at CPU RAM 0x122 for a "
			"driver whose name matches 'apollo13' in its first eight characters, with the comment that on this game the flipper "
			"solenoids are already enable flags and the state is kept 'for consistency'; apollo1, apollo2 and apollo14 do not match and "
			"leave 15 at zero. In the apollo13 gameplay run 15 rose and fell with the flipper enables 45-48; in the apollo2 and apollo1 "
			"runs it never changed. The retained script binds SolCallback(15) to a DOF-only routine (line 183). Physical Q15 is the left "
			"flipper enable at public 47; never wire this state to a transistor."
		)},
		spatial=not_applicable("virtual", CORE_SOURCE),
	))
	items.append(_device(
		"virtual.16-remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "virtual", SOLENOID_GROUP, 16, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.solenoid", "value": "16"}],
		physical={"notes": "se_solenoid_w masks physical Q16 off public 16 (sols &= 0xffff3fff) and publishes it at 45/46; nothing else drives 16."},
		spatial=not_applicable("virtual", CORE_SOURCE),
	))
	items.extend([_magnet(33), _magnet(34)])
	for address in range(35, 45):
		items.append(_device(
			f"virtual.{address}-reserved", f"Reserved Address {address}", "virtual", SOLENOID_GROUP, address, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
			aliases=[{"namespace": "pinmame.solenoid", "value": str(address)}],
			physical={"notes": "A Whitestar auxiliary-board address: the 520-5130-06 block in se.c writes only 33 and 34, and nothing else drives this one for these drivers."},
			spatial=not_applicable("virtual", CORE_SOURCE),
		))
	items.extend(_flipper_enable(address) for address in (45, 46, 47, 48))
	items.append(_device(
		"virtual.49-simulated-shooter", "Unused Simulated Ball Shooter", "virtual", SOLENOID_GROUP, 49, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.solenoid", "value": "49"}],
		physical={"notes": "PinMAME's reserved simulation output; the machine's auto launch is Q2 at public 2."},
		spatial=not_applicable("virtual", CORE_SOURCE),
	))
	items.append(_device(
		"virtual.50-reserved", "Reserved Address 50", "virtual", SOLENOID_GROUP, 50, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.solenoid", "value": "50"}],
		physical={"notes": "The last address below PinMAME's custom-solenoid boundary (custSol is 0 for these drivers); nothing drives it."},
		spatial=not_applicable("virtual", CORE_SOURCE),
	))
	return sorted(items, key=lambda item: item["binding"]["device"])


# --- Lamps ---------------------------------------------------------------------------------------------
# address -> (label, grid name, bulb)
LAMPS: dict[int, tuple[str, str, str]] = {
	1: ("Grid: Life Support", "GRID: Life Support", "#555"), 2: ("Grid: Manual Burn", "GRID: Manual Burn", "#555"),
	3: ("Grid: CO2", "GRID: CO2", "#555"), 4: ("Grid: Master Alarm", "GRID: Master Alarm", "#555"),
	5: ("Grid: Rocket 2-Ball", "GRID: Rocket 2-Ball", "#555"), 6: ("Grid: Docking", "GRID: Docking", "#555"),
	7: ("Grid: Moon's Gravity", "GRID: Moon's Gravity", "#555"), 8: ("Grid: Orbiter", "GRID: Orbiter", "#555"),
	9: ("Shoot Again", "SHOOT AGAIN", "#44"), 10: ("Special (Right Outlane)", "SPECIAL (Right Outlane)", "#44"),
	11: ("Lite Orbit (Right Return)", "LITE ORBIT (Rt Return)", "#44"), 12: ("Lite Orbit (Left Return)", "LITE ORBIT (Lt Return)", "#44"),
	13: ("Special (Left Outlane)", "SPECIAL (Left Outlane)", "#44"), 15: ("Grid: Lite Extra Ball", "GRID: Lite Extra Ball", "#555"),
	16: ("Grid: Under Volt", "GRID: Under Volt", "#555"),
	17: ("Orbit Progress 8", "ORBIT PROGRESS #8", "#555"), 18: ("Orbit Progress 7", "ORBIT PROGRESS #7", "#555"),
	19: ("Orbit Progress 6", "ORBIT PROGRESS #6", "#44"), 20: ("Orbit Progress 5", "ORBIT PROGRESS #5", "#44"),
	21: ("Orbit Progress 4", "ORBIT PROGRESS #4", "#44"), 22: ("Orbit Progress 3", "ORBIT PROGRESS #3", "#44"),
	23: ("Orbit Progress 2", "ORBIT PROGRESS #2", "#44"), 24: ("Orbit Progress 1", "ORBIT PROGRESS #1", "#44"),
	25: ("Video", "VIDEO", "#44"), 26: ("Extra Ball", "EXTRA BALL", "#44"), 27: ("Right Eject Flame", "Right Eject Flame", "#44"),
	28: ("Start Mission (LEM)", "START MISSION (LEM)", "#44"),
	29: ("Orbit Progress 12", "ORBIT PROGRESS #12", "#44"), 30: ("Orbit Progress 11", "ORBIT PROGRESS #11", "#44"),
	31: ("Orbit Progress 10", "ORBIT PROGRESS #10", "#44"), 32: ("Orbit Progress 9", "ORBIT PROGRESS #9", "#44"),
	33: ("Moon 4-Bank (Left)", "MOON 4-Bank (Left)", "#555"), 34: ("Moon 4-Bank (Middle-Left)", "MOON 4-Bank (Mid-Lt)", "#555"),
	35: ("Moon 4-Bank (Middle-Right)", "MOON 4-Bank (Mid-Rt)", "#555"), 36: ("Moon 4-Bank (Right)", "MOON 4-Bank (Right)", "#555"),
	37: ("(D)OCK", "( D )OCK", "#44"), 38: ("D(O)CK", "D( O )CK", "#555"), 39: ("DO(C)K", "DO( C )K", "#555"), 40: ("DOC(K)", "DOC( K )", "#555"),
	41: ("Left Orbit", "Left ORBIT", "#44"), 42: ("Food", "FOOD", "#555"), 43: ("Right Orbit Flame", "Right Orbit Flame", "#44"),
	44: ("Right Ramp Flame", "Right Ramp Flame", "#555"), 45: ("Rocket Flame", "Rocket Flame", "#555"), 46: ("Spinner Flame", "Spinner Flame", "#555"),
	47: ("Left Orbit Flame", "Left Orbit Flame", "#44"), 48: ("Battery", "BATTERY", "#555"),
	49: ("Moon Hurry-Up (Ramp)", "Moon Hurry-Up (Ramp)", "#555"), 50: ("1-(3) Top Lane Right", "1-( 3 ) Top Lane Right", "#44"),
	51: ("(1)-3 Top Lane Left", "( 1 )-3 Top Lane Left", "#44"), 52: ("A13 Spinner Lane", "A13 Spinner Lane", "#44"),
	53: ("Right Orbit", "Right ORBIT", "#555"), 54: ("Right Turbo Bumper", "Right Turbo Bumper", "#555"),
	55: ("Bottom Turbo Bumper", "Bottom Turbo Bumper", "#555"), 56: ("Left Turbo Bumper", "Left Turbo Bumper", "#555"),
	57: ("Start Button", "START BUTTON", "#44"), 60: ("Water", "WATER", "#555"), 61: ("Up-Down Post", "Up-Down Post", "#44"),
	62: ("Mystery", "MYSTERY", "#555"), 63: ("13 Ball Blastoff", "13 BALL BLASTOFF", "#44"), 64: ("Blastoff Letter (Ramp)", "BLASTOFF LETTER (Ramp)", "#555"),
	**{65 + index: (f"Blastoff Letter {letter} ({index + 1})", f"{'BLASTOFF'[:index]}( {letter} ){'BLASTOFF'[index + 1:]}", "#44") for index, letter in enumerate("BLASTOFF")},
}
UNUSED_LAMPS = (14, 58, 59, *range(73, 81))
# White boxes on the lamp location drawing (above the playfield).
LAMPS_ABOVE = (28, 49, 63, 64, *range(65, 73))
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U10"), ("YEL-RED", "J13-P8", "U11"), ("YEL-ORG", "J13-P7", "U12"), ("YEL-BLK", "J13-P6", "U13"), ("YEL-GRN", "J13-P5", "U14"), ("YEL-BLU", "J13-P4", "U15"), ("YEL-VIO", "J13-P3", "U16"), ("YEL-GRY", "J13-P1", "U17")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), ("RED", "J12-P11")]
LAMP_WIRING_NOTE = (
	" Wiring follows the Playfield Lamp Wiring Diagram (printed page 92) and the cabinet wiring diagram's credit button lamp, which "
	"agree that lamp drive 1 is YEL/BRN on J13 pin 9 through drive 8, YEL/GRY on pin 1; the Lamp Matrix Grid (printed page 26) prints "
	"the same colours against J13-1 to J13-9 in the reverse order."
)
# Lamps the gameplay runs did not see change: address -> the runs that missed it.
# Lamps whose side the location drawing and the grid's names disagree on (conflict.orbit-flame-sides).
ORBIT_FLAME_SIDE_CONFLICT = (43, 47)
LAMPS_NOT_SEEN = {66: "apollo2 and apollo1", **{address: "any run" for address in range(67, 73)}}


def lamp_id(address: int) -> str:
	if address in LAMPS:
		return f"lamp.{address}-{slug(LAMPS[address][0])}"
	return f"lamp.{address}-not-used"


def _lamp_wiring(address: int) -> dict[str, Any]:
	row, column = divmod(address - 1, 8)
	drive_wire, drive_connection, driver = LAMP_DRIVE[column]
	return_wire, return_connection = LAMP_RETURN[row]
	return {
		"board": "Whitestar I/O Power Driver board lamp matrix", "drive_wire": drive_wire, "drive_connection": drive_connection,
		"return_wire": return_wire, "return_connection": return_connection, "return_component": f"column driver {driver}; row transistor Q{33 + row}",
	}


def lamp_outputs() -> list[dict[str, Any]]:
	off_playfield = _spatial_seed()["off_playfield_lamps"]
	items: list[dict[str, Any]] = []
	for address in range(1, 81):
		row, column = divmod(address - 1, 8)
		identifier = lamp_id(address)
		aliases = [{"namespace": "pinmame.lamp", "value": str(address)}, {"namespace": "manual.address", "value": str(address)}]
		notes = f"Printed lamp-matrix row {row + 1}, column {column + 1}."
		if address in UNUSED_LAMPS:
			notes += (
				" The Lamp Matrix Grid (printed page 26) prints this cell NOT USED, shaded, with no bulb, and the lamp location page lists it "
				"under 'The following Lamps are not used: 14, 58, 59, 73, 74, 75, 76, 77, 78, 79, 80'; the retained script assigns no light "
				"to it. Every gameplay harness run saw the ROM's lamp shows change it: PinMAME publishes the lamp-matrix data the ROM writes "
				"whether or not a bulb sits in the cell, so that traffic is the light show, not a socket."
			)
			items.append(_device(identifier, f"Not Used Lamp {address}", "lamp", LAMP_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE) + ALL_RUNS,
				aliases=aliases, physical={"notes": notes + LAMP_WIRING_NOTE}, wiring=_lamp_wiring(address), spatial=not_applicable("unused", MANUAL_SOURCE)))
			continue
		label, printed, bulb = LAMPS[address]
		refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
		physical: dict[str, Any] = {"location": label, "part_number": "165-5002-00" if bulb == "#555" else "165-5000-44"}
		notes += f' The grid prints "{printed}" with the lamp cell "{bulb} Bulb".'
		if address in LAMPS_ABOVE:
			notes += " The lamp location drawing (printed page 27) draws it in a white box: located above the playfield."
		else:
			notes += " The lamp location drawing (printed page 27) draws it in a black box: located below the playfield."
		if address in (52, 61):
			notes += " The drawing draws it as a black circle."
		if address in range(65, 73):
			notes += " The drawing draws 65-72, the BLASTOFF letters, in a row above the top edge of the playfield."
		if address == 63:
			notes += " The drawing draws it at the top left corner."
		if address in (43, 47):
			notes += (
				" The location drawing draws 43 on the player's left and 47 on the right, the other way round from the grid's labels ('Right "
				"Orbit Flame' for 43, 'Left Orbit Flame' for 47). The retained table agrees with the labels, placing 43 on the right (x 0.814) "
				"and 47 on the left (x 0.144). No harness run lit either lamp during the orbit steps. The record keeps the grid's names and "
				"the table's placements, marks both conflicted and records the disagreement as conflict.orbit-flame-sides."
			)
		if address in (54, 55, 56):
			notes += " The turbo bumper parts (printed page 75) list the #555 Wedge Base Bulb 165-5002-00 in a #555 socket 077-5206-00 under each red cap."
		if address == 57:
			physical["location"] = "cabinet (start button)"
			notes += (
				" The drawing draws it outside the bottom edge of the playfield at the lower left, and the cabinet wiring diagram draws the "
				"CREDIT BUTTON LAMP with its diode between I/O board J12 pin 9 RED/GRY ('LAMP RETURN 8') and J13 pin 9 YEL/BRN ('LAMP DRIVE 1'): "
				"the lamp in the start button."
			)
		notes += (
			" The lamp page's bulb notes put #555 (Wedge) 165-5002-00 on 'the Lamp Boards, Turbo Bumpers, & Ramp Entrance Sign' and #44 "
			"(Bayonet) 165-5000-44 in 'the remainder of the matrix'; the record follows each cell's printed bulb."
		)
		if address == 66:
			notes += " Of the gameplay harness runs only apollo13's saw it change; failing to observe it in the others says nothing against its fitment."
			refs += ALL_RUNS
		elif address in LAMPS_NOT_SEEN:
			notes += " No gameplay harness run saw it change, which says nothing against its fitment."
			refs += ALL_RUNS
		else:
			notes += " Every gameplay harness run saw the ROM drive it."
			refs += ALL_RUNS
		extra: dict[str, Any] = {"aliases": aliases, "wiring": _lamp_wiring(address)}
		if address == 57:
			extra["roles"] = ["cabinet.start-button-lamp"]
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
		else:
			spatial = located("lamp", address, identifier, "emitter")
			if spatial:
				extra["spatial"] = spatial
				notes += (
					" Retained table script: the LampCallback Lamps (line 4058) feeds Controller.ChangedLamps into the Lampz fader "
					"(lines 4078-4081), whose assignments (lines 4114-4306) drive the object placed here."
				)
				notes += _placement_note("lamp", address)
				refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
			elif str(address) in off_playfield:
				entry = off_playfield[str(address)]
				objects = ", ".join(f"{item['type']} {item['object']}" for item in entry["objects"])
				notes += f" No placement: the retained table draws it with {objects}, and {entry['reason']}."
				refs += (VPX_TABLE_SOURCE,)
		physical["notes"] = notes + LAMP_WIRING_NOTE
		status = "validated"
		if address in ORBIT_FLAME_SIDE_CONFLICT:
			status = "conflicted"
			extra["spatial"]["status"] = "conflicted"
			for placement in extra["spatial"]["placements"]:
				placement["provenance"]["status"] = "conflicted"
		items.append(_device(identifier, label, "lamp", LAMP_GROUP, address, "used", refs, status, physical=physical, **extra))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	seed = _spatial_seed()
	entries = seed["gi"]["0"]
	placements = [{
		"id": f"gi.relay.emitter.{index}", "role": "emitter", "space": "playfield", "x": entry["x"], "y": entry["y"],
		"provenance": provenance("observed", VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE),
	} for index, entry in enumerate(entries, start=1)]
	notes = (
		"One G.I. relay on the I/O Power Driver board switches the 6.3v AC G.I. supply. The I/O board wiring diagram (printed page 90) "
		"draws J14 'FROM XFORMER' (YEL on pins 1-3, YEL/WHT on pins 4-6), a DPDT 'G RELAY' whose coil, with a 1N4004 diode across it, "
		"takes 20 VDC on its terminal 8 and its driver Q200 ('RLY DRV') on terminal 7, and J15 'TO PLFD GI' with four fused taps "
		"(WHT/BRN, WHT/YEL, WHT/GRN, WHT/VIO on pins 1-4) and the returns BRN, YEL, GRN, VIO on pins 6-9. The I/O board theory of "
		"operation (printed page 110) says the relay 'is controlled by Q200 which supplies power to the 24V coil winding' and that 'There"
		" are 4 taps on J15 each fused at 5A for this 6VAC source': page 90 gives the supply the coil is fed from and page 110 the coil's"
		" rating. The backbox fuse chart (manual PDF page 3) names the four "
		"fuses: F24 'G.I. Lamp Insert Left', F25 'G.I. Lamp Lower Half Playfield', F26 'G.I. Lamp Insert Right & Coin Door' and F27 "
		"'G.I. Lamp Upper Half Playfield'. The relay also lights the backbox insert's G.I. (the Backbox Insert Flash Lamp Locations page, "
		"printed page 22, draws about 30 #44 G.I. bulbs on 2-lug sockets 077-5000-00 along the insert) and the two coin-door lamps (the "
		"cabinet wiring diagram's J15-8 pin 3 GRN and pin 7 WHT/GRN). No page prints the playfield G.I. bulb count, so the record gives "
		"no quantity. se.c publishes the relay as GI 0; every gameplay harness run saw it switch on in attract mode and blink with the "
		"coins, the launch, the moon bank target 32, the ramp exits, the top lane, the outlanes, the rocket and center ejects, the left "
		"flipper button step and the drain, and go off while a ball was held on the right ball eject. The retained "
		f"table binds it: GICallback = UpdateGI (line 533) switches the GI collection and its overlays. {len(entries)} of its lights draw "
		"a bulb and none sits within 0.010 of another, so each is placed as one socket, observed only; "
		f"{len(seed['unplaced_gi_lights'])} more light stacks draw no bulb and mark no socket, so they place nothing. No placement carries a "
		"string or a fuse."
	)
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE, VPX_TABLE_SOURCE) + ALL_RUNS,
		aliases=[{"namespace": "pinmame.gi", "value": "0"}],
		physical={"location": "playfield, backbox insert and coin door", "notes": notes},
		wiring={"board": "Whitestar I/O Power Driver board G.I. relay", "power_wire": "YEL / YEL-WHT 6.3v AC through F24-F27", "power_connection": "J14/J15", "nominal_voltage_v": 6.3, "voltage_type": "ac"},
		spatial={"status": "observed", "placements": placements},
	)]


def displays() -> list[dict[str, Any]]:
	entry = _spatial_seed()["display"]["0"][0]
	return [
		{
			"id": "display.dmd", "label": "128x32 Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32,
			"physical_location": "cabinet_or_service",
			"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, *ALL_RUNS),
			"spatial": not_applicable("cabinet_or_service", CORE_SOURCE, MANUAL_SOURCE),
		},
		{
			"id": "display.playfield-7-segment", "label": "Playfield 7-Segment Digit", "kind": "segment", "controller_index": 1, "segment_start": 0,
			"width": 1, "height": 1, "physical_location": "playfield",
			"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, VPX_SCRIPT_SOURCE, *ALL_RUNS),
			"spatial": {"status": "observed", "placements": [{
				"id": "display.playfield-7-segment.display", "role": "display", "space": "playfield", "x": entry["x"], "y": entry["y"],
				"provenance": provenance("observed", MANUAL_SOURCE, CORE_SOURCE, VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE),
			}]},
		},
	]


# --- Mechanisms ----------------------------------------------------------------------------------------
def _mechanism(suffix: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, refs: tuple[str, ...], assembly: str | None = None, positions: list[dict[str, Any]] | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": f"mechanism.{suffix}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior}
	if assembly:
		result["assembly_part_number"] = assembly
	if positions:
		result["positions"] = positions
	result["provenance"] = provenance("validated", *refs)
	return result


def mechanisms() -> list[dict[str, Any]]:
	common = (MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE)
	run = common + ALL_RUNS
	s = switch_id
	q = q_output_id
	return [
		_mechanism("trough", "5-ball trough with lock ball and up-kicker", "kicker", [q(17), q(1)], [s(10), s(11), s(12), s(13), s(14), s(15)],
			"Five balls rest in the 5-Ball Trough (OPTO) Assembly at the lower right on the roller micro switches 10 (left) to 14 (right). "
			"The lock ball coil Q17 (Lock Ball Assembly 500-5684-01) lets the right-most ball through to the trough up-kicker, where the opto "
			"15 sees it, and the up-kicker coil Q1 kicks it up into the shooter lane; the remaining balls roll one place to the right. Hold "
			"each occupied position at 1. The Clear Ball Trough test (printed page 28) describes the same path: 'eject the ball to the "
			"Trough Up-Kicker, eject from the Trough Up-Kicker into the Shooter Lane'. In every gameplay run the ROM energized Q17 on Start "
			"and released it when the ball reached 15, raised Q1 until 15 cleared, and pulsed Q17 again after the drain refilled 14. "
			"The retained table's SolTroughLock kicks the ball from sw14 to sw15 and SolBallRelease kicks it from sw15 into the shooter lane.",
			run),
		_mechanism("shooter", "Auto launch and abort handle", "kicker", [q(2)], [s(16), s(9)],
			"A served ball rests on the shooter-lane switch 16 of the Auto Ball Launch (Shooter Lane) Assembly 500-5969-01-44 (printed page "
			"70). The player launches it with the Abort Handle (Ball Launch) Assembly 500-6046-00-44, a 'T' style handle on the cabinet whose "
			"\"D4\" switch is 9, and the ROM fires the auto launch coil Q2 (24-940). In every gameplay run a press of 9 with the ball on 16 "
			"drew nine pulses of Q2 and raised the flipper enables. The retained table writes 9 from its plunger key and kicks its "
			"AutoPlunger kicker from Q2.", run, assembly="500-5969-01-44"),
		_mechanism("right-eject", "Right ball eject", "kicker", [q(3)], [s(47)],
			"A Regular VUK Assembly 500-5839-02-44 (printed page 74, coil 27-1500, Micro Switch (Loop Type) 180-5116-00) at the right edge "
			"of the playfield, hidden under the LEM and butyrate (printed page 5): a ball rests on 47 until Q3 kicks it back up. The rules "
			"(printed page 7) light the Lander Video Mode here. In every gameplay run a ball held on 47 started that video mode (the DMD "
			"frames of steps 48 and 49) and drew no kick within the step: the ROM dropped the flipper enables 45-48 and switched the G.I. "
			"off. Q3 fired once later, during the left flipper button step 54, after the video mode's frames; what triggered it is not "
			"established. Lamp 27 'Right Eject Flame' marks it. The retained table holds the ball in the kicker sw47k and kicks it from Q3.",
			run, assembly="500-5839-02-44"),
		_mechanism("center-eject", "Center ball eject", "kicker", [q(4)], [s(54)],
			"The second Regular VUK Assembly 500-5839-02-44 (coil 27-1500), to the player's left of the moon in the upper middle: the table "
			"puts its kicker sw54k at x 0.502539 and the moon at x 0.677040, and the Playfield Coil Locations drawing, a bottom view, draws "
			"coil 4 on the moon's other side. A ball rests on 54 until Q4 kicks it. In every gameplay run a ball held on 54 drew two Q4 pulses and its release a "
			"third. The retained table holds the ball in the kicker sw54k and kicks it from Q4.", run, assembly="500-5839-02-44"),
		_mechanism("super-vuk", "Super VUK under the arch", "kicker", [q(14)], [s(48)],
			"The Super VUK Assembly (Under Arch) 500-5880-00-44 (printed page 74, coil 24-940, Micro Switch (Loop Type) 180-5116-00) at the "
			"lower left. The Plastic Under Trough 545-5637-00-44 (Playfield - Ramps, printed page 57) collects balls dropped below the "
			"playfield at its 'Trough Entrance from Moon' and 'Trough Entrance from Rocket'; IPDB describes balls the moon or the rocket drops "
			"beneath the playfield. The Playfield Overview (printed page 5): 'When a ball is fed into the trough via the Rocket (Up Position)"
			" or the Moon Magnet, the ball rolls down to this VUK and is kicked out and fed into the 5-Ball Trough.' A ball rests on 48 until"
			" Q14 kicks it up into the 5-Ball Trough, which serves it to the shooter lane, where the auto launch returns it to play (the "
			"page's Rocket Ramp note: 'This ball will roll down to the bottom arch and will be served back into play via the autolaunch'). In"
			" every gameplay run a ball held on 48 drew ten Q14 pulses; the scenario kept 48 closed through them, so apollo2 and apollo1 then"
			" displayed the ROM's '#14 SUPER VUK (UNDER ARCH) COIL MALFUNCTION' alert, an artifact of the scenario. The retained table queues"
			" balls on its SubSlot kickers and kicks them out of SubwayBallReleaseSuperVUK from Q14 (lines 699-740), its comment on "
			"SolCallback(14) reading 'VUK under apron controlling rocket ball from subway to TroughVUKOut' (line 182).",
			run + (IDENTITY_SOURCE,), assembly="500-5880-00-44"),
		_mechanism("rocket", "Rocket ramp with motorized rocket and mini-VUK", "motorized", [q(20), q(5)], [s(50), s(51), s(43)],
			"The Rocket Ramp Assembly 500-6020-00-44 (printed page 80): a rocket ship 545-5649-00 on a trough, lit by two #89 bulbs on "
			"laydown sockets (flash lamp 8's rocket bulbs), with a Mini-VUK Assembly 515-6441-00 (coil 28-1050, Q5) and the micro switch 43 "
			"at its ball eject. Its Motor, Bracket & Cam Sub-Assembly 515-6414-00 (printed page 81) carries the Bowman motor 515-6383-00 "
			"(24v AC, 6 RPM; Appendix F 'Rocket Up/Down Movement') and two micro switches 180-5052-00 either side of the cam: 50 'Rocket "
			"Home (Down)' and 51 'Rocket Up' (Apollo Specific Rocket Test, printed page 30). Q20 energizes the rocket motor relay; the motor "
			"turns the cam, which raises and lowers the rocket between the two switches. IPDB: 'Moving rocket to shoot pinballs into. Balls "
			"are then either held or dropped below the playfield.' In every gameplay run a ball held on 43 drew nine Q5 pulses and its "
			"release one more; no run energized Q20, so 50 stayed closed and 51 open. The rules (printed page 8) start multiball with it: "
			"'The Rocket will elevate, kick the ball out, and the remaining balls will be issued from the 8-Ball Lock Trough.' The retained "
			"table starts its Rocket primitive's travel on each rising edge of Q20 and lets it run on to the next limit, sets 51 at the top "
			"and 50 at home, and kicks a held ball out of sw43k from Q5.",
			run + (IDENTITY_SOURCE,), assembly="500-6020-00-44",
			positions=[
				{"id": "mechanism.rocket.home", "label": "Home (down)", "sensors": [s(50)], "description": "Rocket down at rest, the rocket home switch closed."},
				{"id": "mechanism.rocket.up", "label": "Up", "sensors": [s(51)], "description": "Rocket raised by the cam, the rocket up switch closed."},
			]),
		_mechanism("moon", "Rotating moon with magnet", "motorized", [q(19), "device.33-moon-magnet-grab-d5", "device.34-moon-magnet-hold-d4"], [s(36), s(37)],
			"The Moon Unit Assembly 500-6021-00-44 (printed page 82) at the upper right: two moon halves on a shaft and gear assembly, turned "
			"by a drive belt kept taut by a roller under the playfield, with the magnet coil inside. Its Motor, Bracket & Cam Sub-Assembly "
			"515-6407-00 (printed page 83) carries the Multi Motor 515-6487-00 (24v AC, 6 RPM; Appendix F 'Moon Unit Up/Down Movement') and "
			"two roller micro switches labelled 'Switch Home' (36) and 'Switch Forward' (37). Q19 energizes the moon motor relay. IPDB: "
			"'Rotating moon grabs balls via an electromagnet and carries the ball up to the playfield glass and down into a hole where it is "
			"dropped beneath the playfield.' The magnet is one coil on the Magnet Driver 520-5130-02, switched by the two mode bits PinMAME "
			"publishes at 33 (D5, Grab) and 34 (D4, Hold). No harness run energized Q19 or brought a ball to the magnet; the only change at "
			"either bit was one pulse of 33 in apollo13's boot coil sequence in the trap-door probe. The retained table's MoonTimer turns its Moon "
			"primitive forward while Q19 is on and sets 37 at the forward end; once Q19 drops it keeps turning the moon back to home, "
			"clearing 37 on the way and setting 36 there (lines 1352-1384). It turns its cvpmMagnet on from 34 while the moon is home; its MoonLock trigger stops a ball under the magnet.",
			run + (IDENTITY_SOURCE,), assembly="500-6021-00-44",
			positions=[
				{"id": "mechanism.moon.home", "label": "Home", "sensors": [s(36)], "description": "Moon at its home rotation, the moon home switch closed."},
				{"id": "mechanism.moon.forward", "label": "Forward", "sensors": [s(37)], "description": "Moon turned to its forward rotation, the moon forward switch closed."},
			]),
		_mechanism("eight-ball-lock", "8-ball lock trough", "kicker", [q(22)], [s(17), s(18), s(19), s(20), s(21), s(22), s(23), s(24)],
			"The 8-Ball Lock Trough Assembly 500-6025-00-44 (printed page 78) along the top left holds up to eight balls on the eight "
			"positions of one membrane switch 181-5000-00 (17 at the top to 24 at the bottom), read through the Switch Membrane Interface "
			"Board 520-5130-03. The 8-Ball Lock Plunger Assembly 500-5867-01-44 (coil 27-1500, Q22) '(Locks balls in the 8-Ball Lock Trough "
			"Assy.)' and releases them; the 8-Ball Trough Exit Wire Ramp 515-6388-00-44 carries them out (printed page 5: 'The plunger "
			"retracts allowing the eight balls to roll into the ramp and exit over the \"K\" in \"DOCK\" targets.'). IPDB: 'Trough at top left of "
			"playfield hold eight balls. 13-ball multiball.' A recreation starts with all eight positions closed. No harness run released "
			"the lock. The retained table drops its MultiBallPost, kicks the balls out of sw17b-sw24b and clears 17-24 from Q22.",
			run + (IDENTITY_SOURCE,), assembly="500-6025-00-44"),
		_mechanism("trap-door", "Upper trough trap door", "diverter", [q(21)], [],
			"The Upper Trough/Trap Door Assy. 500-6031-00-44 (printed page 79), attached to the Back Panel Assembly 500-6028-00-44 at the top"
			" centre edge of the playfield: a trough with a trap door plate on a shaft, swung by a crank arm from the 28-1050 coil Q21. It "
			"routes launched balls (printed page 5): 'From the Ball Launch, balls are fed through the trap door to fill the 8-Ball Lock "
			"Trough or pass over the closed trap door to enter the top lanes.' With the door open, a ball from the shooter lane wire ramp "
			"drops through into the 8-ball lock trough; with it closed, the ball rolls over it into the top lanes '1' and '3'. Q21 on opens "
			"it: in the trap-door probe, which boots with the lock trough empty, every ROM displayed 'PLEASE STAND BY RELOADING 8 BALL LOCK "
			"MECHANISM!' and, while it reloaded, held Q21 on for about 1.5 s after auto launch pulses (two holds while the ball sat on the shooter lane switch 16, one as it "
			"left), and in the "
			"gameplay runs, which hold the lock full, Q21 never fired. A recreation opens the door while Q21 is on and closes it when Q21 "
			"drops. No switch senses it. The retained table's section 'trap door to 8-ball lock' swings its trapDoorPrim primitive from Q21, "
			"lifting the ramp Ramp029 and swapping the colliders Ramp139 and ramp030 while Q21 is on (lines 757-785).",
			common + ALL_RUNS, assembly="500-6031-00-44"),
		_mechanism("up-down-ramp", "Up/down ramp", "diverter", [q(18)], [],
			"The Up-Down Metal Ramp Assy. 500-6042-00-44 (printed page 77) snaps in between the top loop rails and is lifted by the Up-Down "
			"Ramp Plunger Assembly 500-6044-00-44 (coil 27-1500, Q18) through its post link. The Playfield Overview (printed page 5): 'When "
			"the ramp is down, a ball shot via the left orbit will roll up onto this ramp and exit onto the dual wire ramp dropping the ball "
			"over the left return lane. otherwise left or right orbit shot can be made.' No switch senses its position. In every gameplay run"
			" closing the plastic ramp's right exit switch 56 raised Q18 and held it until the left outlane 57 dropped it. The retained table"
			" raises its RampLiftVisual and swaps the colliders RampLiftUp and RampLiftDown while Q18 is on.",
			run, assembly="500-6044-00-44"),
		_mechanism("ramp-exit-diverter", "Plastic ramp exit diverter", "diverter", [], [s(44), s(56)],
			"A passive diverter at the exit of the Plastic Ramp Assembly 500-6027-00-44 (printed pages 84-85): the Diverter Plate 535-7511-00"
			" on the Base Plate Assembly 515-6427-00 with a Spring 265-5041-00 (items 13-15). The Playfield Overview (printed page 5, "
			"'Plastic Ramp & Exit Ramp Ball Diverter Assemblies'): 'When the ball exits, the diverter will move closing the left or right "
			"exit.' No coil drives it; the ball moves it. Its two exits carry the Exit Switch Sub-Assemblies 515-6469-00, the switches 44 "
			"(left) and 56 (right); the ramp's entrance gate switch 55 is before it. The retained table models it as a two-position toggle "
			"that each exiting ball flips: the triggers DiverterTriggerLeft and DiverterTriggerRight swap the collidable walls Diverter1 and "
			"Diverter2 and swing the RampDiverter primitive (lines 1051-1081).",
			(MANUAL_SOURCE, VPX_SCRIPT_SOURCE), assembly="500-6027-00-44"),
		_mechanism("up-down-post", "Up/down post between the flippers", "other", [q(23)], [],
			"The Up-Down Post Assembly 500-6023-00-44 (printed page 73, coil 27-1500, Q23) between the flippers, lit by lamp 61 'Up-Down "
			"Post'. IPDB: 'Up-post between flippers prevents ball drains for the first 30 seconds of the multiball.' The rules (printed page "
			"8) say 'The Up/Down Bumper Post remains up for about the first 10 seconds of 13 Ball Play': two readings of the same "
			"multiball that disagree, and no run started it. No switch senses it. In every gameplay run a ball on the rocket eject drew one Q23 "
			"pulse; Q23 also rose during the left flipper button step 54 and fell during the right one, after the right-eject video mode and "
			"the super VUK steps, cause not established. The retained table raises its DrainPost primitive from Q23.", run + (IDENTITY_SOURCE,),
			assembly="500-6023-00-44"),
		_mechanism("lower-flippers", "Lower flippers on the solid state flipper board", "other",
			["device.q15-left-flipper-enable", "device.q15-left-flipper-enable-hold-view", "device.q16-right-flipper-enable", "device.q16-right-flipper-enable-hold-view"],
			[s(63), s(64), "switch.81-synthetic-right-flipper-end-of-stroke", "switch.83-synthetic-left-flipper-end-of-stroke"],
			"Left (500-5944-12) and right (500-5944-02) flipper assemblies with 22-1080 coils on the 2-Flipper Solid State Flipper Board "
			"520-5080-00 (printed pages 100-103). The board fires each coil from its cabinet button itself, 50 V for the stroke and the 8-9 V "
			"AC hold through SR1/SR2 while the button is held, and reports the buttons to the CPU on matrix switches 63 and 64. Each "
			"end-of-stroke switch (180-5149-00) is a normally closed contact in series with its cabinet button on the board's input, which "
			"re-pulses the coil if a shot knocks the bat back 1/16\"; the board page calls it 'strictly an added feature'. The CPU's only "
			"outputs are the enables Q15 (left) and Q16 (right), which PinMAME publishes at 47/48 and 45/46. In every gameplay run the ROM "
			"raised the enables at the launch and dropped them at the drain. PinMAME rewrites 81 and 83 from 46 and 48 (FLIP_SOL includes "
			"FLIP_EOS), so they read 1 while the flippers are enabled; a recreation flips its bats from the buttons while the enable is on.",
			(MANUAL_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE, VPM_LIBRARY_SOURCE) + ALL_RUNS),
		_mechanism("bumpers", "Three turbo bumpers", "other", [q(9), q(10), q(11)], [s(33), s(34), s(35)],
			"Left (Q9/33), bottom (Q10/34) and right (Q11/35) turbo bumpers built from individual parts (printed page 75: coil 26-1200, stack "
			"switch 180-5015-03 with a spoon actuator, a #555 bulb under a red cap); the lamps 56, 55 and 54 light them. Each switch fired its "
			"own coil and the shaker Q7 in every gameplay run. The retained table binds Bumper2, Bumper3 and Bumper1 to 33, 34 and 35.", run),
		_mechanism("slingshots", "Slingshots", "other", [q(12), q(13)], [s(61), s(62)],
			"Left (Q12/61) and right (Q13/62) slingshots (500-5849-01, two switches 180-5054-00 each, wired in parallel to one matrix "
			"position; coil 26-1200); each switch fired its "
			"own coil in every gameplay run.", run, assembly="500-5849-01"),
		_mechanism("shaker", "Cabinet shaker motor", "other", [q(7)], [],
			"The Shaker Motor Assembly 515-5893-00 (printed page 76) in the cabinet: a vibrator motor 041-5029-00 with two weights on a "
			"bracket, driven through the Shaker Motor Board from Q7. IPDB: 'Shaker motor inside cabinet for earthquake-like effects.' In "
			"every gameplay run the ROM pulsed Q7 with each turbo bumper and with the launch and the ejects. The retained table shakes its "
			"Rocket primitive from Q7.", run + (IDENTITY_SOURCE,), assembly="515-5893-00"),
	]


# --- Drivers -------------------------------------------------------------------------------------------
def drivers() -> list[dict[str, Any]]:
	catalog = load_json(ROOT / "catalog/pinmame.json")
	by_id = {driver["id"]: driver for driver in catalog["drivers"] if driver["id"] in DRIVER_IDS}
	if set(by_id) != set(DRIVER_IDS):
		raise RuntimeError(f"Apollo 13 driver family differs from the catalog: {sorted(set(DRIVER_IDS) ^ set(by_id))}")
	records = []
	for driver_id in sorted(DRIVER_IDS):
		source = by_id[driver_id]
		record = {key: source[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if source.get("clone_of"):
			record["clone_of"] = source["clone_of"]
		record["physical_compatibility"] = "identical"
		record["variant_notes"] = BASE_DRIVER_NOTE + DRIVER_NOTES[driver_id]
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
# Every excerpt is a text transcription; none carries a rendered crop.
IMAGE_DERIVATIONS: dict[str, str] = {}


def _excerpt(name: str, locator: str, *, method: str = "manual", reviewed: bool = True, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	record: dict[str, Any] = {"id": f"excerpt.apollo-13.{name}", "locator": locator, "path": f"evidence/excerpts/{MACHINE_ID}/{name}.md", "sha256": EXCERPT_FILE_HASHES[f"{name}.md"]}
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
		_excerpt("switch-matrix", "PDF page 30, printed page 20, Switch Matrix Grid and Dedicated Switches; PDF page 31, printed page 21, Switch Matrix Descriptions with Part Numbers and Locations and the location drawing"),
		_excerpt("lamp-matrix", "PDF page 36, printed page 26, Lamp Matrix Grid; PDF page 37, printed page 27, Lamp Matrix Location and bulb notes"),
		_excerpt("coil-table", "PDF pages 34-35, printed pages 24-25, Coils Detailed Chart Table, flash lamps, Aux. Data Line and Flipper Coils"),
		_excerpt("coil-flash-locations", "PDF page 33, printed page 23, Playfield Coil Locations and Playfield Flash Lamp Locations; PDF page 38, printed page 28, flash lamp and trough tests"),
		_excerpt("apollo-specific-tests", "PDF page 40, printed page 30, Apollo Specific menu: Rocket, Moon and 7-Segment LED tests"),
		_excerpt("backbox-display", "PDF page 64, printed page 54, Backbox - General Parts with the dot matrix display; PDF page 3, backbox layout and fuse chart"),
		_excerpt("power-driver-wiring", "PDF page 100, printed page 90, I/O Power Driver Board Detailed Wiring Diagram"),
		_excerpt("playfield-wiring", "PDF pages 101-102, printed pages 91-92, Playfield Switch and Lamp Wiring Diagrams"),
		_excerpt("magnet-7segment-board", "PDF page 103, printed page 93, Playfield Magnet Interface & 7-Segment Display Board Diagram"),
		_excerpt("trough-opto", "PDF pages 104-106, printed pages 94-96, Trough Up-Kicker OPTO theory, troubleshooting and alignment"),
		_excerpt("cabinet-wiring", "PDF page 108, printed page 98, Cabinet/Coin Door Wiring Diagram"),
		_excerpt("flipper-board", "PDF pages 109-113, printed pages 99-103, 2-Flipper Wiring Diagram and Solid State Flipper Board theory, flowchart, schematic and layout"),
		_excerpt("gi-wiring", "PDF page 32, printed page 22, Backbox Insert Flash Lamp Locations; PDF page 120, printed page 110, I/O board G.I. paragraph (OCR text only)",
			method="mixed", reviewed=False, credit="curator; PDF page 32 read from the rendered page, the PDF page 120 paragraph from Windows OCR text only, of which only the phrase '24V coil winding' was compared with a 110 dpi render"),
		_excerpt("playfield-overview-rules", "PDF pages 15, 17 and 18, printed pages 5, 7 and 8, Playfield Overview captions and the rules that name a playfield device"),
		_excerpt("mechanism-assemblies", "PDF pages 66-67, 74, 75, 80-96 and 144-145, printed pages 56-57, 64, 65, 70-86 and 134-135, playfield assemblies, boards, wedge base bulbs and Appendix F (selected items)", reviewed=False),
	]


def source_records() -> list[dict[str, Any]]:
	def describe(driver: str) -> str:
		raw_runs = load_json(ROOT / RUNTIME_PATHS[driver])["runtime"]["raw_runs"]
		return ", ".join(f"{raw['name']} (run.json SHA-256 {raw['sha256'][:12]}..., directory manifest {RUN_MANIFESTS[raw['name']][:12]}...)" for raw in raw_runs)

	records: list[dict[str, Any]] = [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for the apollo13 clone tree (" + ", ".join(DRIVER_IDS) + "); src/wpc/driver.c lines 1364-1367",
			"license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c INITGAME macro (lines 12-15: FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L), swCol 0, lampCol 2, custSol 0), the "
				"se_apollo layout (lines 26-30: the 128x32 DMD and one hidden 7-segment digit at index 1) and the four Apollo 13 drivers "
				"(lines 31-75: INITGAME(..., GEN_WS, se_apollo, SE_BOARDID_520_5130_06), their CPU and display ROMs, the shared sound ROMs "
				"and de_mSES1); src/wpc/se.h SE_BOARDID_520_5130_06 (line 107) and SE_COMPORTS 'Dip SW300' (line 23, mask 0x001f); "
				"src/wpc/se.c fast-flip block publishing public 15 (lines 183-191), MACHINE_INIT(se) (line 357; the 'apollo13' name sets "
				"the fast-flip byte at CPU RAM 0x122, lines 386-389), the output types (lines 425-436 and 445: solenoids 25-32 #89 bulbs for "
				"the root apollo13), ram_w's memory-protect gate on -3 (line 593), switch_r (~core_getSwCol, line 641), dedswitch_r (line "
				"654), dip_r (line 665), se_solenoid_w (Q15/Q16 masked off and published at 47/45, line 669), the G.I. relay at gi[0] "
				"(line 829) and the 520-5130-06 board block (lines 904-916: ESTB clears the digit and 33/34, DSTB loads the BCD digit and "
				"publishes D5 at 33 and D4 at 34); src/wpc/core.c core_updateSw (FLIP_SOL includes FLIP_EOS, core.h lines 160-161, so "
				"lines 1839-1870 rewrite the lower EOS bits 81/83 from core_getSol(46/48) after CORE_FLIPSTROKETIME). None of these files "
				"carries the BSD-3-Clause marker, so the pinned LICENSE leaves them under the older MAME terms."
			),
			"license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": CONTROLLER_PROFILE_SHA256,
			"locator": (
				"Whitestar public switch (-3..0, 1-64, 81-88), DIP 1-8, solenoid 1-50, lamp and GI 0 address rules and their notes; sha256 is "
				"the profile file this record was checked against, and the curator refuses to run when the file no longer matches it"
			),
			"license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_SOURCE, "kind": "human_review", "uri": IPDB_URL, "sha256": IPDB_PAGE_SHA256, "acquired_at": "2026-12-04T10:10:22Z",
			"locator": (
				"IPDB machine 3592 'Apollo 13' (Sega Pinball, October 1995, model 44, Sega/Stern Whitestar, 6 players), read from the "
				f"Wayback Machine capture {IPDB_WAYBACK_URL} because the live site is Cloudflare-gated; the capture is retained gzip-compressed "
				f"under {MANUALS_DIRECTORY}. Its documentation list carries the English manual whose bytes match the retained copy."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"excerpts": [_excerpt("ipdb-page", f"IPDB machine 3592 page, {IPDB_WAYBACK_URL}", reviewed=False, credit=QUOTE_CREDIT)],
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": f"external:{MANUALS_DIRECTORY}/{MANUAL_NAME}", "original_filename": MANUAL_NAME,
			"sha256": MANUAL_SHA256, "acquired_at": "2026-12-04T10:10:15Z",
			"locator": (
				"Sega Apollo 13 operations manual (152 scanned pages, no text layer; printed page = PDF page - 10 in Sections 3-5). PDF 3 the "
				"backbox layout and fuse chart; PDF 30-40 the switch, lamp and coil tables, location drawings and diagnostics; PDF 64-96 the "
				"parts and assembly pages; PDF 100-113 the I/O board, playfield, magnet board, opto, cabinet and flipper board pages; PDF 120 "
				f"the I/O board theory; PDF 144-145 Appendix F. It is the file {MANUAL_URL} that IPDB's machine page lists."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Sega Pinball, Inc.; hosted by the Internet Pinball Machine Database",
			"excerpts": _manual_excerpts(),
		},
		{
			"id": MANUAL_ASSEMBLY_SOURCE, "kind": "manual", "uri": f"external:{MANUALS_DIRECTORY}/{MANUAL_NAME}", "original_filename": MANUAL_NAME,
			"sha256": MANUAL_SHA256, "acquired_at": "2026-12-04T10:10:15Z",
			"locator": (
				"The coil parts lists on the assembly pages of the same manual file, recorded apart from its coil tables because they "
				"disagree with them: the 5-Ball Trough (OPTO) Assembly (PDF 81, printed page 71: the up-kicker coil 23-800 090-5001-00 and "
				"the lock ball coil 25-1240 090-5034-00), the Slingshot Assemblies 500-5849-01 and the Up-Down Post Assembly (PDF 83, "
				"printed page 73), the turbo bumper parts (PDF 85, printed page 75), the Up-Down Ramp Plunger Assembly (PDF 87, printed "
				"page 77) and the 8-Ball Lock Plunger Assembly (PDF 88, printed page 78); transcribed in excerpt.apollo-13.mechanism-assemblies."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Sega Pinball, Inc.; hosted by the Internet Pinball Machine Database",
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "known_working": True,
			"uri": f"external:pinmame-vpx-sources/{VPX_DIRECTORY}/" + quote(TABLE_NAME),
			"original_filename": TABLE_NAME, "sha256": TABLE_SHA256, "acquired_at": "2026-12-04T10:37:38Z",
			"locator": (
				f"Retained Apollo 13 (Sega 1995) w VR Room v2.1.4 recreation ({TABLE_BYTES} bytes). Exact playfield bounds are {TABLE_BOUNDS}; "
				f"normalized coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}. Geometry authority only for the objects its "
				"embedded script binds; the placement seed tools/seeds/sega/apollo-13-1995-spatial.json lists them."
			),
			"license": "NOASSERTION", "attribution": "Table authors credited in the retained table", "rights": "NOASSERTION",
		},
		{
			"id": VPX_SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True,
			"uri": f"external:pinmame-vpx-sources/{VPX_DIRECTORY}/" + quote("Apollo 13 (Sega 1995) w VR Room v2.1.4/script.vbs"),
			"original_filename": "script.vbs", "sha256": SCRIPT_SHA256, "acquired_at": SCRIPT_EXTRACTED_AT,
			"locator": (
				"The retained table's embedded script as vpxtool git:v0.33.3 `extract` wrote it. Runtime authority for controller callbacks: Const cGameName = "
				"\"apollo13\", LoadVPM \"01560000\", \"SEGA2.VBS\", 3.56, UseLamps = 0, the trough and lock kickers, the moon cvpmMagnet, the "
				"SolCallback table, the Lampz lamp fader, the G.I. callback, the 7-segment LED reader and the switch handlers. Known table "
				"defects: the lock position 22's release handler is misnamed (sw22_Unhit for the kicker sw22b), and it binds no callback to "
				"the magnet's Grab bit 33. It never writes the EOS inputs 81/83, which PinMAME rewrites from the flipper outputs."
			),
			"license": "NOASSERTION", "attribution": "Table authors credited in the retained table", "rights": "NOASSERTION",
			"excerpts": [_excerpt("vpx-script-bindings", "Every non-comment line of the embedded script that binds the controller, with its line number", credit=QUOTE_CREDIT)],
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{EXTRACTION_MANIFEST_RELATIVE_PATH.as_posix()}", "sha256": EXTRACTION_MANIFEST_SHA256,
			"acquired_at": EXTRACTION_MANIFEST_WRITTEN_AT,
			"locator": (
				"Canonical manifest covering every sorted relative POSIX path, byte size and SHA-256 under the vpxtool git:v0.33.3 `extract` extraction "
				f"'{EXTRACTION_RELATIVE_PATH.as_posix()}'; manifest SHA-256 {EXTRACTION_MANIFEST_SHA256}; {EXTRACTION_FILE_COUNT} files, "
				f"{EXTRACTION_TOTAL_BYTES} bytes. Bounds are {TABLE_BOUNDS}."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": VPX_OBJ_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{VPX_DIRECTORY}/" + quote(OBJ_EXPORT_RELATIVE_PATH.relative_to(VPX_DIRECTORY).as_posix()),
			"sha256": OBJ_EXPORT_SHA256, "acquired_at": OBJ_EXPORT_WRITTEN_AT,
			"locator": (
				"vpxtool git:v0.33.3 `export obj --units vpu` of the retained table, the world-space mesh of every object (OBJ x is "
				"playfield x, OBJ y is playfield y and OBJ z is minus the height). Used to place the parts the table models as baked "
				"primitives with no stored centre of their own (the moon, the rocket, the lifting ramp, the trap door, the ramp lamp panels "
				"P49 and P64) at the centre of their world-space bounds, and each turbo bumper lamp at the centre of the bulb piece under its "
				"cap. Control: the largest bumperbase1 piece centres on the bumper Bumper1's stored centre."
			),
			"license": "NOASSERTION", "attribution": "vpxtool export of the retained table",
		},
		{
			"id": VPX_CORPUS_SOURCE, "kind": "vpx_script",
			"uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{VPX_CORPUS_REVISION}/" + quote(CORPUS_PATH, safe="/"),
			"revision": VPX_CORPUS_REVISION, "sha256": CORPUS_SCRIPT_SHA256,
			"locator": (
				"Pinned corpus copy of the same table's script with its whitespace reformatted and two physics lines patched; every binding "
				"line the excerpt quotes appears in it with the same tokens. It corroborates the bindings, not independently, because both are "
				"one table's script."
			),
			"license": "NOASSERTION", "attribution": "Authors credited in " + CORPUS_PATH + " and repository contributors",
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-review-artifacts/vpm-script-libs/sega2.vbs",
			"original_filename": "sega2.vbs", "sha256": VPM_SEGA2_SHA256, "acquired_at": VPM_LIBRARY_COPIED_AT,
			"locator": (
				"VPinMAME Sega/Stern library for GoldenEye and Apollo 13 that the retained table loads, copied from the contributor's Visual "
				f"Pinball Scripts folder beside the core.vbs it executes, retained as vpm-script-libs/core-3.62.vbs (SHA-256 {VPM_CORE_SHA256}). It defines GameOnSolenoid = 48 and UseSolenoids = 2, swBlack "
				"0 / swGreen -1 / swRed -2 / swMemoryProtect -3, swStartButton 3, swTilt 1, swSlamTilt 8 (a NOT USED cell on Apollo 13, whose "
				"slam tilt is 7), swCoin3 4 / swCoin1 5 / swCoin2 6, swLRFlip 64 and swLLFlip 63; core.vbs gives sLRFlipper 46 and sLLFlipper 48."
			),
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega2.vbs header, constants and flipper setting (lines 1-39) and key handlers (lines 72-112); core.vbs flipper and solenoid lines", credit=QUOTE_CREDIT)],
		},
	]
	for driver in ("apollo13", "apollo2", "apollo1"):
		archive_sha256, members, version = ROM_ARCHIVES[driver]
		records.append({
			"id": ROM_SOURCES[driver], "kind": "rom_static_analysis", "uri": f"external:vpinmame-roms/{driver}.zip", "revision": version, "sha256": archive_sha256,
			"locator": f"User-authorized read-only archive whose members match the pinned {driver} ROM set ({members}); used to identify the ROM the harness booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Sega Pinball game code; ROM bytes remain external",
		})
	for driver in ("apollo13", "apollo2", "apollo1"):
		records.append({
			"id": RUNTIME_SOURCES[driver], "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_PATHS[driver]}", "revision": PINMAME_REVISION,
			"sha256": _file_sha256(ROOT / RUNTIME_PATHS[driver]), "acquired_at": RUN_TIMES[driver][-1],
			"locator": (
				f"Four hash-pinned LibPinMAME harness runs of {driver} (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}..., built from "
				f"{PINMAME_REVISION[:8]}) from empty NVRAM with built-in mechanisms off: {describe(driver)}, their run.json written "
				f"{RUN_TIMES[driver][0]}, {RUN_TIMES[driver][1]}, {RUN_TIMES[driver][2]} and {RUN_TIMES[driver][3]}. Scenarios under tools/harness-scenarios/whitestar; "
				"tools/apollo_13_runtime_evidence.py (extractor version 4) derives the committed per-step transitions from the retained runs. "
				f"{HARNESS_COVERAGE} {PROBE_COVERAGE} {IN_PLAY_PROBE_COVERAGE} {TRAP_DOOR_PROBE_COVERAGE}"
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		})
	return records


# --- Build ---------------------------------------------------------------------------------------------
def _check_controller_profile() -> None:
	if _file_sha256(CONTROLLER_PROFILE_PATH) != CONTROLLER_PROFILE_SHA256:
		raise RuntimeError(
			"controllers/pinmame/whitestar.json changed since this record was checked against it; review the Apollo 13 controller facts "
			"against the new profile, then update CONTROLLER_PROFILE_SHA256"
		)


def conflicts() -> list[dict[str, Any]]:
	return [{
		"id": "conflict.coil-windings",
		"path": "outputs[binding.group=pinmame.output.solenoid,binding.device=1].physical",
		"description": (
			"The manual's pages disagree three ways on the trough up-kicker Q1's winding: the Coils Detailed Chart (printed page 24) "
			"prints 25-1240 / 090-5036-01, the Playfield Coil Locations table (printed page 23) and the I/O Power Driver Board Wiring "
			"Diagram (printed page 90) print 24-940, and the 5-Ball Trough (OPTO) Assembly page (printed page 71) lists the up-kicker "
			"coil as 23-800 090-5001-00. No two of the coil-specific pages agree, so no reading has the support of agreeing sources. A "
			"recreation that models the kick strength needs the fitted winding, so the record gives Q1 no part number. Resolution path: "
			"read the coil wrapper on an original Apollo 13's trough up-kicker, or find a Sega parts list or service "
			"bulletin for this game; an owner of the machine or a parts supplier could provide either."
		),
		"source_refs": [MANUAL_SOURCE, MANUAL_ASSEMBLY_SOURCE],
		"status": "unresolved",
	}, {
		"id": "conflict.orbit-flame-sides",
		"path": "outputs[binding.group=pinmame.output.lamp,binding.device=43|47]",
		"description": (
			"The lamp location drawing (printed page 27) draws lamp 43 on the player's left and 47 on the right. The lamp grid (printed page "
			"26) names 43 'Right Orbit Flame' and 47 'Left Orbit Flame', and the retained table binds 43 at x 0.814 and 47 at x 0.144, with "
			"the grid. No harness run lit either lamp during the orbit steps, so no run shows which socket each public address reaches. "
			"A recreation that swaps them lights the wrong orbit's flame; the "
			"record keeps the grid's names and the table's placements, both conflicted. Resolution path: run the single-lamp test on an "
			"original Apollo 13 for lamps 43 and 47 and see which side lights; an owner could do it."
		),
		"source_refs": [MANUAL_SOURCE, VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE],
		"status": "unresolved",
	}]


def build() -> dict[str, Any]:
	_check_controller_profile()
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Apollo 13", "manufacturer": "Sega", "year": 1995, "kind": "physical_pinball", "model_number": "44",
			"ipdb_id": 3592, "opdb_id": "G411e-MJrEL",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx"},
		},
		"coverage": {
			"status": "partial",
			"missing": ["spatial_placement", "unresolved_conflicts"],
			"dimensions": {
				"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "conflicted",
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
		"knowledge": {"path": "knowledge/sega/apollo-13-1995.md", "status": "complete"},
		"conflicts": conflicts(),
	}
	identifiers = [device["id"] for device in definition["inputs"] + definition["outputs"]]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"Apollo 13 device identifiers are not unique: {duplicates}")
	known = set(identifiers)
	for mechanism in definition["mechanisms"]:
		unknown = [item for item in mechanism["actuators"] + mechanism["sensors"] if item not in known]
		if unknown:
			raise RuntimeError(f"Apollo 13 mechanism {mechanism['id']} names unknown devices: {unknown}")
	return definition


# --- Extraction manifest -------------------------------------------------------------------------------
def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Apollo 13 retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest", "version": 1,
		"files": [{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)} for path in paths],
	}


def configured_vpx_sources_root(*, required: bool) -> Path | None:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		if required:
			raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained Apollo 13 extraction")
		return None
	return Path(value).expanduser().resolve()


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"Apollo 13 retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)):
		raise RuntimeError("Apollo 13 retained extraction manifest does not match the files under the extraction")
	files = actual["files"]
	identity = (len(files), sum(int(item["size"]) for item in files), hashlib.sha256(manifest_path.read_bytes()).hexdigest())
	if identity != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise RuntimeError(f"Apollo 13 retained extraction identity mismatch: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")
	return actual


def write_extraction_manifest(source_root: Path) -> Path:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	write_json(manifest_path, build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH))
	return manifest_path


# --- Spatial report ------------------------------------------------------------------------------------
def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	devices = definition["inputs"] + definition["outputs"]
	statuses: dict[str, list[str]] = {"validated": [], "observed": [], "candidate": [], "conflicted": []}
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
	seed = _spatial_seed()
	unplaced_flashers = "; ".join(
		f"flash lamp {number - 24} (Q{number}) {len(seed['solenoid'].get(str(number), []))} of {quantity} placed, "
		+ FLASHER_UNPLACED_NOTE.get(number, f"{FLASHER_OFF_PLAYFIELD.get(number)} off the playfield")
		for number, quantity in FLASHER_QUANTITY.items()
	)
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {
			"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": f"x/{PLAYFIELD_WIDTH:g}; 0=left, 1=right", "y": f"y/{PLAYFIELD_HEIGHT:g}; 0=rear/backglass, 1=apron/player",
		},
		"source_hashes": {
			"table_sha256": TABLE_SHA256, "embedded_script_sha256": SCRIPT_SHA256, "manual_sha256": MANUAL_SHA256,
			"spatial_seed_sha256": _file_sha256(SPATIAL_SEED_PATH), "obj_export_sha256": OBJ_EXPORT_SHA256,
		},
		"extraction": {
			"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "total_bytes": EXTRACTION_TOTAL_BYTES, "manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			"manifest_uri": f"external:pinmame-vpx-sources/{EXTRACTION_MANIFEST_RELATIVE_PATH.as_posix()}", "source_ref": VPX_EXTRACTION_SOURCE,
		},
		"placement_status": {name: sorted(items) for name, items in statuses.items()},
		"not_applicable_device_count": not_applicable_count,
		"without_placements": sorted(without),
		"projection_classes": {
			"switch": (
				"The stored centre of the VPX object the embedded script binds to each switch (trigger, target, kicker, bumper, spinner, "
				"gate, slingshot wall). The trough VUK opto 15 is projected onto the kicker sw15 at the up-kicker position, which the table "
				"models instead of the opto pair; the moon switches 36 and 37 and the rocket switches 50 and 51, which the script sets from "
				"the moon and rocket primitives' rotation, are projected onto the centres of those primitives' world-space bounds. The "
				"battery switch 49 carries one placement per target."
			),
			"lamp": (
				"The playfield insert lamps are projected onto the bulb light, or the insert primitive, that the Lampz fader drives for each: "
				"the table models no bulb or socket under the playfield, so each point is the insert's position, not a measured socket. The "
				"ramp lamp panels 49 and 64 are projected onto the centres of the primitives the table bakes on the ramp. The turbo bumper "
				"lamps 54-56 are placed at the centre of the bulb piece the table models under each cap."
			),
			"solenoid": (
				"The kicker, bumper, slingshot wall or post the script fires. The lifting ramp and the trap door are projected onto the "
				"centres of the primitives the script moves, the 8-ball lock plunger onto the post it drops, "
				"the auto launch onto the AutoPlunger kicker, and both moon magnet mode bits onto the magnet trigger mMoonLock. Flash lamps "
				"are placed on the flasher dome primitives the script fires or projected onto the lights it switches; the four domes standing "
				"for F5's and F6's below-playfield bulbs are projections too."
			),
			"display": "The playfield 7-segment digit is placed on the light mb on which the script paints the digit it decodes.",
			"gi": "The lights of the table's GI collection that draw a bulb, each one socket; observed only, without string or fuse assignment.",
		},
		"unresolved_geometry": [
			"No placement has been checked against the factory location drawings by a callout fit, so every placement stays observed.",
			"The playfield insert lamps, the ramp lamp panels and the moon, rocket, ramp, trap door and lock plunger placements are projections onto lights and primitives, not measured sockets or mechanisms.",
			"Flash lamp bulbs without a placement: " + unplaced_flashers + ". The backpanel and backbox insert bulbs have no playfield position; the playfield bulbs the table models only as render lights need the flash lamp location drawing measured.",
			"Flash lamp 6 (Q30): all three bulbs are on the playfield by the I/O board wiring diagram, the location drawing and the back "
			"panel's three domes (which belong to F4, F5 and F7), against the coil chart's backpanel bulb. The table's domes Flasherbase4 and"
			" Flasherbase3 stand at the drawing's rocket-area and lower left boxes; it models no dome at the top left corner, so that bulb "
			"has no placement.",
			"Flash lamp 5 (Q29): the table's Flasherbase5 is one of the three upright back-panel domes (with Flasherbase6 for F4 and "
			"Flasherbase7 for F7), so it is F5's back-panel bulb and is not placed; the upper right playfield bulb has no table object.",
			"Flash lamps 5 and 6: the location drawing draws F5's two lower right bulbs and F6's rocket-area and lower left bulbs below the "
			"playfield, and the table models above-playfield domes at those boxes (Flasherbase1, Flasherbase2, Flasherbase4 and "
			"Flasherbase3), so the four placements are projections onto the domes, not the bulbs' own sockets.",
			"The moon and rocket motor relays Q19 and Q20 sit on the two Aux. Relay Boards under the rear of the playfield (printed page 64);"
			" the table models neither relay, so neither has a placement.",
			"Lamps 43 and 47 keep the table's placements (43 on the right, 47 on the left) with conflicted status: the lamp location drawing "
			"puts them the other way round (conflict.orbit-flame-sides).",
			"The slingshot switches 61 and 62 are two contacts each, wired in parallel; each placement is the slingshot wall's centre "
			"standing for both, and the contacts' own positions are not placed.",
			"Lamps 63 and 65-72 (the 13 BALL BLASTOFF sign and the BLASTOFF letters) stand on the back panel above the playfield's rear edge in the table, off the playfield plane, and have no placement.",
			f"The table models {len(seed['gi']['0'])} G.I. sockets that draw a bulb and {len(seed['unplaced_gi_lights'])} light stacks that do not; no page prints the playfield G.I. bulb count or a socket drawing.",
		],
		"promotion_decision": (
			"partial: the flash lamps' unplaced playfield and backpanel bulbs, the back-panel lamps, the moon and rocket motor relays, "
			"the shared slingshot placements and every projection remain unplaced or unconfirmed by a drawing, so spatial_placement "
			"stays in coverage.missing. The backbox insert bulbs are off the playfield and do not block it; their quantities stay in "
			"the flash lamp inventory."
		),
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	lines = [
		"# Apollo 13 (Sega, 1995) spatial blockers", "",
		f"Retained VPX SHA-256 `{TABLE_SHA256}`; script `{SCRIPT_SHA256}`; {EXTRACTION_FILE_COUNT}-file extraction manifest `{EXTRACTION_MANIFEST_SHA256}`; manual `{MANUAL_SHA256}`.", "",
		f"Bounds: `{TABLE_BOUNDS}`. Every canonical coordinate is x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g} rounded to at most six places.", "",
		"## Placement status", "",
	]
	for name, items in report["placement_status"].items():
		lines.append(f"- `{name}`: {len(items)} devices")
	lines += [f"- controlled `not_applicable` records: {report['not_applicable_device_count']}", f"- used devices with no placement record: {len(report['without_placements'])}", ""]
	lines += [f"  - `{item}`" for item in report["without_placements"]]
	lines += ["", "## Projection classes", ""]
	lines += [f"- **{name}:** {text}" for name, text in report["projection_classes"].items()]
	lines += ["", "## Unresolved physical geometry", ""]
	lines += [f"- {item}" for item in report["unresolved_geometry"]]
	lines += ["", "## Promotion decision", "", report["promotion_decision"], ""]
	return "\n".join(lines)


# --- Generation ----------------------------------------------------------------------------------------
def generate(root: Path = ROOT) -> Path:
	if AUTHOR_READY_PATH.exists():
		raise RuntimeError(f"Refusing to overwrite an author-ready Apollo 13 artifact: {AUTHOR_READY_PATH}")
	definition = build()
	write_json(PARTIAL_PATH, definition)
	report = build_spatial_report(definition)
	write_json(SPATIAL_REPORT_PATH, report)
	write_text(SPATIAL_REPORT_MARKDOWN_PATH, render_spatial_report(report))
	KNOWLEDGE_PATH.parent.mkdir(parents=True, exist_ok=True)
	KNOWLEDGE_PATH.write_bytes(KNOWLEDGE_SEED_PATH.read_bytes())
	return PARTIAL_PATH


def check(root: Path = ROOT) -> None:
	if AUTHOR_READY_PATH.exists():
		raise RuntimeError(f"Stale Apollo 13 author-ready artifact: {AUTHOR_READY_PATH}")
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
			raise RuntimeError(f"Apollo 13 deterministic artifact drift: {path}")
	print("Apollo 13 definition, knowledge note and spatial report match the deterministic curator.")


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
		print(f"Apollo 13 extraction manifest written: {write_extraction_manifest(source_root)}")
	elif args.verify_extraction:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		verify_extraction_manifest(source_root)
		print("Apollo 13 retained extraction matches its pinned manifest identity.")
	elif args.check:
		check(ROOT)
	else:
		print(f"Wrote {generate(ROOT)}")


if __name__ == "__main__":
	main()
