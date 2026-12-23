"""Curate the physical Stern Sharkey's Shootout (2000) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and reads two committed seeds, the placements (tools/sharkey_s_shootout_spatial_seed.py rebuilds
them from the retained table) and the factory drawing callouts, so regeneration reproduces the canonical artifact
byte for byte without the external evidence roots. ``--check`` refuses drift, and ``--regenerate`` is the only path
that writes the definition, its knowledge note and its spatial report.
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
import drawing_callouts  # noqa: E402


MACHINE_ID = "stern.sharkey-s-shootout.2000"
NAME = "Sharkey's Shootout"
SLUG = "sharkey-s-shootout-2000"
DEFINITION_PATH = ROOT / f"machines/author-ready/stern/{SLUG}.json"
STALE_PARTIAL_PATH = ROOT / f"machines/partial/stern/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/stern/{SLUG}.md"
KNOWLEDGE_SEED_PATH = ROOT / f"tools/seeds/stern/{SLUG}.md"
SPATIAL_SEED_PATH = ROOT / f"tools/seeds/stern/{SLUG}-spatial.json"
CALLOUT_SEED_PATH = ROOT / f"tools/seeds/stern/{SLUG}-callouts.json"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/stern/{SLUG}.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / f"reports/spatial/stern/{SLUG}.md"
RUNTIME_EVIDENCE_PATH = "evidence/runtime/whitestar/sharkey-s-shootout-service-tests-and-gameplay.json"
RUNTIME_207_PATH = "evidence/runtime/whitestar/sharkey-s-shootout-shrky207-coils-and-flippers.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_IPDB_SOURCE = "ipdb.4492.sharkey-s-shootout"
IDENTITY_OPDB_SOURCE = "opdb.grwv0.sharkey-s-shootout"
MANUAL_SOURCE = "manual.stern.sharkey-s-shootout.2000"
VPX_TABLE_SOURCE = "vpx-table.sharkey-s-shootout-1-2"
VPX_SCRIPT_SOURCE = "vpx-script.sharkey-s-shootout-1-2"
VPX_EXTRACTION_SOURCE = "vpx-extraction.sharkey-s-shootout-1-2"
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.sharkey-s-shootout.service-tests-and-gameplay"
RUNTIME_207_SOURCE = "runtime.sharkey-s-shootout.shrky207"
ROM_SOURCE = "rom.stern.sharkey-s-shootout.2-11"
ROM_207_SOURCE = "rom.stern.sharkey-s-shootout.2-07"
PLAYFIELD_PHOTO_SOURCE = "photo.sharkey-s-shootout.playfield"
MYSTERY_PHOTO_SOURCE = "photo.sharkey-s-shootout.mystery-ball"
UNDERSIDE_PHOTO_SOURCE = "photo.sharkey-s-shootout.under-lower-playfield"
RULESHEET_SOURCE = "rulesheet.sharkey-s-shootout.jonke-0-51"
OWNER_POST_SOURCE = "owner-post.sharkey-s-shootout.mystery-millions"
CALLOUT_SOURCE = "drawing-callouts.sharkey-s-shootout.2026-12-23"

RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "ed5f263d010928c2ea9ebef0a9ab1f18e6534ef62122bdb4af51581b7bbbcdfb"
ROM_207_ARCHIVE_SHA256 = "6a2d972c1f5ef2391f76c47b0f83a84620089b4b481811dc84e9b70351a057e1"
# Retained harness run directory -> SHA-256 of its manifest.json (tools/sharkey_s_shootout_runtime_evidence.py pins the same values).
RUN_MANIFESTS = {
	"shrkysht-after-rack-control": "458f8bb9f28009bf7db32bade712bec47015cb3e26f59e177ca77a19c64776cf",
	"shrkysht-dedicated-switch-test": "d72477d1e4c487a0f115fe49ad967eaa0443775372685a29d9609540bbe29f80",
	"shrkysht-flippers-and-post-save": "eb6c884329581dcd4d627e921f8ed9c311c11ba2872e7854a2226e76155553d8",
	"shrkysht-launch-through-orbit": "8d2194623f5997f3dfe458b2c24402849cc63c7bda085c34e6f54f0a46b5fcf2",
	"shrkysht-left-orbit-shots": "a27335f77764e3e109529ac1e90b6170cea1649171c98da0a20b5bec084641cc",
	"shrkysht-locks-and-super-vuk": "b15a7cac1a5f6f983c9bf4d3a85442b8f8ea7a7e22dd7b13657400ce0799f045",
	"shrkysht-mystery-ball-start": "334aca253039030d1446d30a4f61306f4e90bafe9f648f7efef8177b2b52253c",
	"shrkysht-mystery-ball-test": "3c804bca9641a20070796f7d9f83c25ca6330dd73e79981a30527c102492711e",
	"shrkysht-rack-gameplay": "b398cfa070102d29ac07384c1282f6b4e9bfcd3d817f4b4dc48186df617bb0bc",
	"shrkysht-shots-gameplay": "9d17e029f0ea7d06f0c332cba2fbce90decff5d62084e439a74345b1a517e477",
	"shrkysht-single-coil-test": "bff2b2ea8621f3385183654a634c849b1bc00158f2da84753bba95bd7af16bdc",
	"shrkysht-single-lamp-test": "db51fb9db367732e849c72d31c750e325577a7c7d17adfb16aa37834a546b6a3",
	"shrkysht-stacking-opto": "19cf07efee2e821b96c647f9c33850c6df7c17001750cc7d97405117a6fec4dd",
	"shrkysht-super-vuk-after-rack": "b7b387d7436a3ca0544dfa804045f9632729affbf6dba1e9448fc7ffb7a282df",
	"shrkysht-switch-test": "be7960e728ee7638c0d03e21a88ce2146d233e207ecac6dcf458fe9c593d5acf",
}
RUN_MANIFESTS_207 = {
	"shrky207-flippers-and-post-save": "ac3954fedb61190a8c3ef986406674f998e2fe825e5d5f941ed6df397b79254f",
	"shrky207-single-coil-test": "9696829a4fa04719812dc8cfd38705b7cea478dcd01fb91d0741cb3895d4d8e1",
}

TABLE_NAME = "Sharkey's Shootout (Stern 2000) 1.2.vpx"
TABLE_SHA256 = "3b75789feab1da142bd0e74160c317218b7956b85f472de6028e253d57309147"
SCRIPT_SHA256 = "d9be8e8f1c29ebe5cedada2946681ba7851086d49be8f63b029167f31e712a45"
PLAYFIELD_WIDTH = 935.0
PLAYFIELD_HEIGHT = 2162.0
TABLE_BOUNDS = "left=0 top=0 right=935 bottom=2162"
EXTRACTION_FILE_COUNT = 1034
EXTRACTION_TOTAL_BYTES = 113092630
EXTRACTION_MANIFEST_SHA256 = "163a4990e4d603b32dd4d4c7412a639dbc913f2e4bacb61428857cae5e164dba"
EXTRACTION_RELATIVE_PATH = Path(f"stern/{SLUG}/extracted-1.2")
EXTRACTION_MANIFEST_RELATIVE_PATH = Path(f"stern/{SLUG}/extracted-1.2.manifest.json")

MANUAL_SHA256 = "70501cde406a23e7dfc1a8530fa16f20a82d38a9ec6b61f84041166c9e186cbf"
MANUAL_ORIGINAL_NAME = "Stern_2000_Sharkey_s_Shootout_Game_Manual_with_paginated_schematics.pdf"
MANUAL_URL = f"https://web.archive.org/web/20220705150321id_/https://www.ipdb.org/files/4492/{MANUAL_ORIGINAL_NAME}"
IPDB_CAPTURE_SHA256 = "1a3f2b755bb7d7f09d3e4dd9a734e6171e11b97293611ee5cad8c24c92cfbb33"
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
	"segames.c builds every driver from one INITGAME(shrkysht, GEN_WS_1, se_dmd128x32, SE_BOARDID_520_5192_00_J2), so routing, "
	"lamp columns, display and expander board are identical."
)
_NO_FAST_FLIP = (
	" se.c enables its fast-flip watch only for a driver whose name begins with shrkysht, so this driver never raises public 15; a host "
	"must not wait for that address to enable the flippers."
)
DRIVER_NOTES = {
	"shrkysht": f"CPU 2.11 with the English display ROM A2.01, the version the retained table loads. {_SHARED} It is the only driver that publishes the game-on state at public 15.",
	"shrky_fr": f"CPU 2.11 with the French display ROM. {_SHARED}{_NO_FAST_FLIP}",
	"shrky_gr": f"CPU 2.11 with the German display ROM. {_SHARED}{_NO_FAST_FLIP}",
	"shrky_it": f"CPU 2.11 with the Italian display ROM. {_SHARED}{_NO_FAST_FLIP}",
	"shrky207": f"CPU 2.07 in English. {_SHARED}{_NO_FAST_FLIP} Harness runs confirm the same coil order, the same flipper addresses and no public 15.",
}


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, grid text, grid location line, page 15 part cell, switch type, availability, roles, pulse)
PHOTOS = {
	PLAYFIELD_PHOTO_SOURCE: ("image-15.jpg", 36760, "e83048a1bbe8b3ad59433e58d91445d1f1a2d3b7a773471edb837ed5607ab7eb", "Ilkka Hieta", "photograph of the whole playfield: the left wire ramp from the Mystery Ball to the left return lane and the right wire ramp to the right one"),
	MYSTERY_PHOTO_SOURCE: ("image-12.jpg", 33106, "8a6f76f8c150ef815555fb5dfa1a55dffef83a5bb963c5a2adc04e1f5ad44116", "John Gray", "photograph of the Mystery Ball: the wire ramp at the platform's front mouth and the one at its right side"),
	UNDERSIDE_PHOTO_SOURCE: ("image-13.jpg", 33107, "cb0d9419f392792025e53dd70ec163ac9e52da87826d1bb66a37333ddf28284d", "John Gray", "photograph of the lower playfield from below: both slingshot assemblies with their blade switch stacks"),
}
MICRO, LEAF, OPTO, BUTTON = "microswitch", "leaf", "opto", "button"
SWITCHES: dict[int, tuple[str, str, str, str, str, str, tuple[str, ...], bool]] = {
	1: ("Left Post Save Button", "LEFT BUTTON (POST SAVE™)", "on Cabinet side", "180-5160-00", BUTTON, "used", ("cabinet.post-save.left",), False),
	2: ("4th Coin Slot", "4TH COIN SLOT", "on Coin Door", "180-5024-00", "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT", "on Coin Door", "(Future Use)", "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", "on Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", "on Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", "on Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT", "on Coin Door", "(Future Use)", "other", "optional", ("cabinet.coin.fifth",), True),
	8: ("Right Post Save Button", "RIGHT BUTTON (POST SAVE™)", "on Cabinet side", "180-5160-00", BUTTON, "used", ("cabinet.post-save.right",), False),
	9: ("Playfield Glass Switch", "PLAYFIELD GLASS SWITCH", "on Cabinet", "180-5123-00", "other", "used", ("cabinet.playfield-glass",), False),
	10: ("Lockdown Switch", "LOCKDOWN SWITCH", "on Cabinet", "180-5123-00", "other", "used", ("cabinet.lockdown-bar",), False),
	11: ("4-Ball Trough 1 (Left)", "4-BALL TROUGH #1 (LEFT)", "on Assembly", "180-5119-02", MICRO, "used", ("ball.position",), False),
	12: ("4-Ball Trough 2", "4-BALL TROUGH #2", "on Assembly", "180-5119-02", MICRO, "used", ("ball.position",), False),
	13: ("4-Ball Trough 3", "4-BALL TROUGH #3", "on Assembly", "180-5119-02", MICRO, "used", ("ball.position",), False),
	14: ("4-Ball Trough VUK Opto", "4-BALL TROUGH VUK OPTO", "on Assembly", "BOT TRANS: 520-5173-00, BOT REC: 520-5174-00", OPTO, "used", ("ball.position",), False),
	15: ("4-Ball Stacking Opto", "4-BALL STACKING OPTO", "on Assembly", "TOP TRANS: 520-5173-00, TOP REC: 520-5174-00", OPTO, "used", ("ball.path",), False),
	16: ("Shooter Lane", "SHOOTER LANE", "Under Playfield", "180-5157-00", MICRO, "used", ("ball.position",), False),
	**{16 + n: (f"7-Bank Drop Target {n}", f"7-BANK DROP TRGT ({n})", "on Assembly", "180-5158-00", MICRO, "used", (), False) for n in range(1, 8)},
	24: ("Single Drop Target", "SINGLE DROP TRGT", "on Assembly", "180-5158-00", MICRO, "used", (), False),
	**{24 + n: (f"PAYOFF Stand-Up Target {letter}", f"STAND-UP TARGET {word}", "on Assembly", "500-6189-16R", LEAF, "used", (), True) for n, letter, word in (
		(1, "P", "( P ) AYOFF"), (2, "A", "P ( A ) YOFF"), (3, "Y", "PA ( Y ) OFF"), (4, "O", "PAY ( O ) FF"), (5, "F1", "PAYO ( F ) F"), (6, "F2", "PAYOF ( F )"))},
	31: ("Left Orbit", "LEFT ORBIT", "Under Playfield", "500-6227-01", MICRO, "used", ("ball.path",), True),
	32: ("Inside Right Orbit", "INSIDE RIGHT ORBIT", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	**{32 + n: (f"Mystery Ball Opto {n} ({side})", f"MYSTERY BALL OPTO #{n}", "on Assembly", "165-5036-00", OPTO, "used", ("position.mark",), False) for n, side in ((1, "Left"), (2, "Bottom"), (3, "Right"), (4, "Top"))},
	38: ("Left Orbit Spinner", "SPINNER (LT ORBIT)", "on Assembly", "180-5010-04", MICRO, "used", (), True),
	39: ("Right Orbit Bottom", "RIGHT ORBIT BOTTOM", "Above Playfield", "180-5087-00", MICRO, "used", ("ball.path",), True),
	40: ("Right Orbit Top", "RIGHT ORBIT TOP", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	41: ("Left Ramp Enter", "LEFT RAMP ENTER", "on Assembly", "180-5087-00", MICRO, "used", ("ball.path",), True),
	42: ("Left Ramp Exit", "LEFT RAMP EXIT", "on Assembly", "180-5087-00", MICRO, "used", ("ball.path",), True),
	43: ("Under-Trough", "UNDER-TROUGH", "on Assembly", "180-5057-00", MICRO, "used", ("ball.path",), True),
	44: ("Super VUK", "SUPER VUK", "on Assembly", "180-5052-00", MICRO, "used", ("ball.position",), False),
	45: ("Sneak-In", "SNEAK-IN", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	46: ("Left Top Lane", "LEFT TOP LANE", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	47: ("Middle Top Lane", "MIDDLE TOP LANE", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	48: ("Right Top Lane", "RIGHT TOP LANE", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	49: ("Left Turbo Bumper", "LEFT TURBO BUMPER", "on Assembly", "180-5015-03", LEAF, "used", (), True),
	50: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", "on Assembly", "180-5015-03", LEAF, "used", (), True),
	51: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", "on Assembly", "180-5015-03", LEAF, "used", (), True),
	52: ("Tournament Start Button", "TOUR. START BUTTON", "Cabinet Front", "180-5174-00", BUTTON, "optional", ("cabinet.tournament-start",), False),
	53: ("Center Stand-Up Target", "STAND-UP TRGT (CENTER)", "on Assembly", "500-6228-05", LEAF, "used", (), True),
	54: ("Start Button", "START BUTTON", "Cabinet Front", "180-5174-00", BUTTON, "used", ("cabinet.start",), False),
	55: ("Slam Tilt", "SLAM TILT", "on Coin Door", "180-5022-00", LEAF, "used", ("cabinet.slam-tilt",), True),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "Inside Cabinet", "HANGER 535-5319-00, CONTACT 535-7563-01", "tilt", "used", ("cabinet.tilt",), True),
	57: ("Left Outlane", "LEFT OUTLANE", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	58: ("Left Return Lane", "LEFT RETURN LANE", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	59: ("Left Slingshot", "LEFT SLINGSHOT", "on Assembly", "180-5054-00", LEAF, "used", (), True),
	60: ("Right Outlane", "RIGHT OUTLANE", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	61: ("Right Return Lane", "RIGHT RETURN LANE", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", "on Assembly", "180-5054-00", LEAF, "used", (), True),
}
UNUSED_SWITCHES = (37, 63, 64)
DOTS_SWITCHES = (*range(16, 25), 44)
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]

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
	88: ("Upper Left Flipper Button", "#5 UPPER FLIPPER BUTTON", "GRY-GRN", "CN6-P7", "cabinet", ("flipper.upper.left.button",), "button", False, "DS-5"),
}

# --- Solenoid data -------------------------------------------------------------------------------------
# Q number -> (label, printed name, kind, availability, coil or bulb cell, power wire, power connection, voltage, control wire, control connection)
TRIP = "32-1250 / 515-6916-01"
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "used", "24-940 / 090-5036-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-RED", "J8-P3"),
	3: ("Super VUK", "SUPER VUK", "coil", "used", "23-800 / 090-5001-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-ORG", "J8-P4"),
	4: ("Single Drop Target Trip", "SINGLE DROP TRGT (TRIP)", "coil", "used", TRIP, "YEL-VIO", "J10-P4/5", 50, "BRN-YEL", "J8-P5"),
	5: ("7-Bank Drop Target Reset", "7-BANK DROP TARGET (RESET)", "coil", "used", "23-1100 / 090-5030-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-GRN", "J8-P6"),
	6: ("Single Drop Target Reset", "SINGLE DROP TARGET (RESET)", "coil", "used", "24-940 / 090-5036-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-BLU", "J8-P7"),
	7: ("Super VUK and Right Orbit Flashers", "FLASH: SVUK, R. ORBIT X2", "flasher", "used", "#906 Bulb / 165-5004-00", "ORG", "J6-P10", 20, "BRN-VIO", "J8-P8"),
	8: ("Jackpot Flashers", "FLASH: JACKPOT X3", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "BRN-GRY", "J8-P9"),
	9: ("Left Turbo Bumper", "LEFT TURBO BUMPER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BLU-BRN", "J9-P1"),
	10: ("Right Turbo Bumper", "RIGHT TURBO BUMPER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BLU-RED", "J9-P2"),
	11: ("Bottom Turbo Bumper", "BOTTOM TURBO BUMPER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BLU-ORG", "J9-P4"),
	12: ("Top Orbit Magnet", "TOP ORBIT MAGNET", "magnet", "used", "24-780 / 090-5061-00", "VIO-YEL", "J10-P3", 50, "BLU-YEL", "J9-P5"),
	13: ("Mystery Ball Magnet", "MYSTERY BALL MAGNET", "magnet", "used", "22-650 / 090-5042-01", "VIO-YEL", "J10-P3", 50, "BLU-GRN", "J9-P6"),
	14: ("Upper Left Flipper", "UPPER FLIPPER (50v RED/YEL)", "coil", "used", "23-1100 / 090-5030-00T", "RED-YEL / GRY-YEL", "J10-P1/2", 50, "BLU-BLK", "J9-P7"),
	15: ("Left Flipper", "LEFT FLIPPER (50v RED/YEL)", "coil", "used", "23-1100 / 090-5030-00T", "RED-YEL / GRY-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8"),
	16: ("Right Flipper", "RIGHT FLIPPER (50v RED/YEL)", "coil", "used", "23-1100 / 090-5030-00T", "RED-YEL / BLU-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9"),
	17: ("Left Slingshot", "LEFT SLINGSHOT", "coil", "used", "23-800 / 090-5001-00T", "BRN", "J7-P1", 20, "VIO-BRN", "J7-P2"),
	18: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", "used", "23-800 / 090-5001-00T", "BRN", "J7-P1", 20, "VIO-RED", "J7-P3"),
	19: ("Left Orbit Ball Deflector", "BALL DEFLECTOR", "coil", "used", "26-1200 / 090-5044-00T", "BRN", "J7-P1", 20, "VIO-ORG", "J7-P4"),
	20: ("Mystery Ball Motor Relay", "MTR DRV RELAY BD", "relay", "used", "Relay Bd. / 520-5010-00", "BRN", "J7-P1", 20, "VIO-YEL", "J7-P6"),
	21: ("Left Corner Flashers", "FLASH: LEFT CORNER X2", "flasher", "used", "#906 Bulb / 165-5004-00", "ORG", "J6-P10", 20, "VIO-GRN", "J7-P7"),
	22: ("Right Orbit Flasher", "FLASH: RIGHT ORBIT X1", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "VIO-BLU", "J7-P8"),
	23: ("Mystery Ball Flashers", "FLASH: MYSTERY BALL X2", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "VIO-BLK", "J7-P9"),
	24: ("Optional Coin Meter", "OPTIONAL COIN METER", "coil", "optional", "Meter 5v / 091-5000-00", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	**{24 + n: (f"7-Bank Drop Target {n} Trip", f"7-BANK DROP TRGT ({n}) (TRIP)", "coil", "used", TRIP, "BRN", "J7-P1", 20, wire, f"J6-P{n}") for n, wire in enumerate(("BLK-BRN", "BLK-RED", "BLK-ORG", "BLK-YEL", "BLK-GRN", "BLK-BLU", "BLK-VIO"), start=1)},
	32: ("9 Ball Flasher", "FLASH: 9 BALL X1", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "BLK-GRY", "J6-P8"),
}
PUBLIC_BINDING = {15: 48, 16: 46}
# public address -> (label, printed name, coil cell, control wire, control connection)
AUX_OUTPUTS = {
	33: ("Left Post Save Ball Deflector", "AUX 1: LEFT UP/DOWN POST", "26-1200 / 090-5044-00T", "WHT", "CN2-P5"),
	34: ("Center Up/Down Post", "AUX 2: CENTER UP/DOWN POST", "23-1100 / 090-5030-00T", "RED", "CN2-P4"),
	35: ("Right Post Save Ball Deflector", "AUX 3: RIGHT UP/DOWN POST", "26-1200 / 090-5044-00T", "ORG", "CN2-P3"),
}

# --- Lamp data -----------------------------------------------------------------------------------------
# address -> (label, printed name, bulb cell)
B555, B44 = "#555 Bulb", "#44 Bulb"
LAMPS: dict[int, tuple[str, str, str]] = {
	**{n: (f"Arch LED Check {n}", f"ARCH LED CHECK {n}", "Tournie Only") for n in range(1, 7)},
	7: ("Left Post Save", "LEFT POST SAVE™", B555), 8: ("Right Post Save", "RIGHT POST SAVE™", B555),
	9: ("Jeanette Lee", "JEANETTE LEE", B44), 10: ("Sticks", "STICKS", B555), 11: ("Dr. Wood", "DR. WOOD", B555), 12: ("Sharkey", "SHARKEY", B555),
	13: ("Tex", "TEX", B555), 14: ("Mr. Grey", "MR. GREY", B555), 15: ("8 Ball Lower", "8 BALL LOWER", B555), 16: ("9 Ball Lower", "9 BALL LOWER", B44),
	**{16 + n: (f"Prize Money {value}", f"PRIZE MONEY {value}", B555) for n, value in enumerate(("$100,000", "$50,000", "$25,000", "$10,000", "$5,000", "$1,000"), start=1)},
	23: ("Shoot Again", "SHOOT AGAIN", B555), 24: ("Bottom Up Post", "BOTTOM UP POST", B555),
	25: ("PAYOFF P", "( P ) AYOFF", B555), 26: ("PAYOFF A", "P ( A ) YOFF", B555), 27: ("PAYOFF Y", "PA ( Y ) OFF", B555),
	28: ("PAYOFF O", "PAY ( O ) FF", B555), 29: ("PAYOFF F1", "PAYO ( F ) F", B555), 30: ("PAYOFF F2", "PAYOF ( F )", B555),
	31: ("Top Right Jackpot Arrow", "TOP RIGHT JACKPOT ARROW", B555), 32: ("Collect Combination", "COLLECT COMBINATION", B555),
	**{32 + n: (f"7-Bank {n} Ball", f"7-BANK ({n}) BALL", B555) for n in range(1, 8)},
	40: ("Advance Bumper Pool", "ADVANCE BUMPER POOL", B555),
	41: ("POOL P", "( P ) OOL", B555), 42: ("POOL O1", "P ( O ) OL", B555), 43: ("POOL O2", "PO ( O ) L", B555), 44: ("POOL L", "POO ( L )", B555),
	45: ("Collect Hurry Up", "COLLECT HURRY UP", B555), 46: ("Single Drop Target (8 Ball)", "SINGLE D/T (8 BALL)", B555), 47: ("Single Drop Target (Lock)", "SINGLE D/T (LOCK)", B555),
	48: ("Lower Right Jackpot Arrow", "LOWER RIGHT JACKPOT ARROW", B555), 49: ("Hurry Up", "HURRY UP", B555), 50: ("Upper 9 Ball", "UPPER 9 BALL", B555),
	51: ("Top Left Jackpot Arrow", "TOP LEFT JACKPOT ARROW", B555), 52: ("Mystery ? Ball", "MYSTERY ? BALL", B555), 53: ("Start Combination", "START COMBINATION", B555),
	54: ("Ramp Jackpot Arrow", "RAMP JACKPOT ARROW", B555), 55: ("9 Ball Sign", "9 BALL (SIGN)", B555), 56: ("Reverse English Sign", "REVERSE ENGL. (SIGN)", B555),
	57: ("CUE C", "( C ) UE", B555), 58: ("CUE U", "C ( U ) E", B555), 59: ("CUE E", "CU ( E )", B555), 60: ("Skill Shot", "SKILL SHOT", B555),
	61: ("Left Turbo Bumper", "LEFT TURBO BUMPER", B555), 62: ("Right Turbo Bumper", "RT TURBO BUMPER", B555), 63: ("Bottom Turbo Bumper", "BOT TURBO BUMPER", B555), 64: ("8 Ball Sign", "8 BALL (SIGN)", B555),
	65: ("Advance Prize Money", "ADVANCE PRIZE MONEY", B555), 66: ("Extra Ball", "EXTRA BALL", B555), 67: ("Right Inside Jackpot Arrow", "R. INSIDE JACKPOT ARROW", B555),
	71: ("Start Button", "START BUTTON", B555), 72: ("Tournament Button", "TOURNAMENT BUTTON", B555),
}
UNUSED_LAMPS = (68, 69, 70, *range(73, 81))
DOTS_LAMPS = (55, 56, 61, 62, 63, 64)
BULB_PART = {B555: "165-5002-00", B44: "165-5000-44"}
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U17"), ("YEL-RED", "J13-P8", "U16"), ("YEL-ORG", "J13-P7", "U15"), ("YEL-BLK", "J13-P6", "U14"), ("YEL-GRN", "J13-P5", "U13"), ("YEL-BLU", "J13-P4", "U12"), ("YEL-VIO", "J13-P3", "U11"), ("YEL-GRY", "J13-P1", "U10")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), (None, "J12-P11")]

SWITCH_SCRIPT = {
	**{n: "cvpmBallStack trough (InitSw 0,14,13,12,11,10, line 390)" for n in (11, 12, 13, 14)},
	15: "SolTrough pulses 15 on every trough kick (line 165)",
	16: "trigger sw16 holds 16 (lines 519-520)",
	**{16 + n: f"wall B{n} is member {n} of the seven-target cvpmDropTarget (line 414)" for n in range(1, 8)},
	24: "wall W8 is the single cvpmDropTarget (line 418)",
	**{24 + n: f"wall W{n} pulses {24 + n} (line {528 + n})" for n in range(1, 7)},
	31: "trigger LL holds 31 (lines 535-536)", 32: "trigger Trigger2 holds 32 (lines 537-538)",
	**{n: "UpdateMystery writes the four optos from the ball's position (lines 454-464)" for n in (33, 34, 35, 36)},
	38: "spinner LLoop pulses 38 (line 539)", 39: "trigger Trigger7 holds 39 (lines 540-541)", 40: "trigger Trigger3 holds 40 (lines 542-543)",
	41: "trigger Trigger4 holds 41 (lines 544-545)", 42: "trigger Trigger5 holds 42 (lines 546-547)",
	43: "none in effect: Trigger8's handlers write 43, but the table has no Trigger8 object; trigger sw43 destroys the ball that reaches it and adds it to the Super VUK ball stack, writing no switch (lines 502-505, 548-549)",
	44: "the Super VUK ball stack holds 44 (line 403)", 45: "trigger Trigger1 holds 45 (lines 551-552)",
	46: "trigger trigLaneA holds 46 (lines 553-554)", 47: "trigger trigLaneB holds 47 (lines 555-556)", 48: "trigger TrigLaneC holds 48 (lines 557-558)",
	49: "Bumper1 pulses 49 (line 290)",
	50: "none: Bumper2 pulses 49 instead of 50 (line 292), a table defect",
	51: "Bumper3 pulses 51 (line 294)", 53: "wall CTARGET pulses 53 (line 562)", 56: "vpmNudge.TiltSwitch = 56 (line 371)",
	57: "trigger LeftOutlane holds 57 (lines 564-565)", 58: "trigger LeftInlane holds 58 (lines 566-567)",
	59: "none: the left slingshot writes 26 instead of 59 (line 235), a table defect",
	60: "trigger RightOutlane holds 60 (lines 568-569)", 61: "trigger RightInlane holds 61 (lines 570-571)",
	62: "none: the right slingshot writes 27 instead of 62 (line 257), a table defect",
	1: "the left MagnaSave key holds 1 (lines 102, 111)", 8: "the right MagnaSave key holds 8 (lines 103, 112)",
	9: "set to 1 at table start (line 430)", 10: "set to 1 at table start (line 431)",
}

# What the ROM did when a gameplay run closed the switch.
GAMEPLAY_RESPONSE = {
	1: "it fired the left ball deflector (33) when held alone and the centre post (34) together with 8",
	5: "each coin pulsed the optional coin meter output (24)",
	8: "it fired the right ball deflector (35) when held alone and the centre post (34) together with 1",
	16: "about 0.3 s after a ball left it the ROM raised the left orbit deflector (19) for about 1.7 s, with or without a top-lane hit",
	**{n: "with the other six targets it completed the rack: the display showed 8 BALL LIT and the bank reset (5) fired" for n in range(17, 24)},
	**{n: "with the other five targets it completed PAYOFF, which lit Post Save" for n in range(25, 31)},
	31: "after a ball had come up the right orbit it started the Black Widow hurry-up with the single drop-target reset (6) and flasher 22; on a left orbit shot it raised the left orbit deflector (19) about 0.9 s later",
	38: "with the Reverse English sign (lamp 56) lit it fired the left orbit deflector (19) within 0.1 s; otherwise it fired nothing",
	39: "in ordinary play it fired the top orbit magnet (12) and the left orbit deflector (19), after a completed rack only the magnet, and during a launch neither",
	41: "it energized the Mystery Ball magnet (13)",
	42: "it tripped the single drop target (4) and started the Mystery Ball motor (20)",
	43: "it tripped one of the seven drop targets (29 in the run)",
	44: "it fired the Super VUK (3) about 2 s after the ball came to rest, or about 7 s after it when a rack had just been completed, and counted no lock; flasher 7 flashed just before the coil fired",
	47: "as the lit skill shot it scored 5,000,000",
	49: "it fired the left bumper (9)", 50: "it fired the right bumper (10)", 51: "it fired the bottom bumper (11)",
	54: "it served a ball (1)", 56: "the second closure tilted the game: the game-on state and general illumination went off",
	59: "it fired the left slingshot (17)", 62: "it fired the right slingshot (18)",
}


def switch_id(address: int) -> str:
	return f"switch.{address}-{slug(SWITCHES[address][0])}" if address in SWITCHES else f"switch.{address}-not-used"


def dedicated_id(address: int) -> str:
	return f"switch.{f'n{-address}' if address < 0 else address}-{slug(DEDICATED[address][0])}"


def provenance(status: str, *source_refs: str) -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(source_refs))}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance("validated", *source_refs)}


def _spatial_seed() -> dict[str, Any]:
	return load_json(SPATIAL_SEED_PATH)


def _callout_seed() -> dict[str, Any]:
	return load_json(CALLOUT_SEED_PATH)


def located(category: str, address: int, role: str) -> tuple[dict[str, Any], str]:
	"""Spatial record and note for one device. Measurements without a second drawing lie inside their page's controls."""
	seed, placements, parts = _callout_seed(), [], []
	for entry in _spatial_seed()[category][str(address)]:
		if "measured" in entry:
			x, y = drawing_callouts.measured(seed, entry["id"])
			measurement = seed["measurements"][entry["id"]]
			page = re.search(r"PDF page (\d+)", seed["pages"][measurement["page"]]["locator"])
			assert page is not None
			parts.append(f"{entry['measured']}, measured on PDF page {page.group(1)}")
			status, refs = ("validated" if entry["id"] in seed["excluded_checks"] else "observed"), (MANUAL_SOURCE, CALLOUT_SOURCE)
			if category == "switch" and address in (59, 62):
				refs += (UNDERSIDE_PHOTO_SOURCE,)
		else:
			x, y = entry["x"], entry["y"]
			parts.append(f"table {entry['type']} {entry['object']}" + (f" ({entry['projection']})" if entry.get("projection") else ""))
			status, refs = "observed", (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
			if entry["id"] in seed["excluded_checks"]:
				# A projection the drawings cannot check sits on an object whose own callouts confirm it.
				status, refs = "validated", (MANUAL_SOURCE, VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE, CALLOUT_SOURCE)
		placements.append({"id": entry["id"], "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(status, *refs)})
	note = "" if category == "gi" else " Placement: " + "; ".join(parts) + "."
	return {"status": "validated" if all(p["provenance"]["status"] == "validated" for p in placements) else "observed", "placements": placements}, note


def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], notes: str, *, aliases: tuple[tuple[str, str], ...] = (), physical: dict[str, Any] | None = None, **extra: Any) -> dict[str, Any]:
	return {
		"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "availability": availability,
		"provenance": provenance("validated", *refs),
		"aliases": [{"namespace": namespace, "value": value} for namespace, value in aliases],
		"physical": {**(physical or {}), "notes": notes}, **extra,
	}


# --- Inputs --------------------------------------------------------------------------------------------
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
			switch_id(address), f"Not Used Matrix Position {address}", "switch", SWITCH_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE),
			"The switch matrix grid prints this cell NOT USED and the location drawing has no such number.", normally_closed=False, pulse=False,
			spatial=not_applicable("unused", MANUAL_SOURCE), **common,
		)
	label, printed, mounting, part, switch_type, availability, roles, pulse = SWITCHES[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type}
	if re.fullmatch(r"\d{3}-\d{4}-\d{2}R?", part):
		physical["assembly_part_number" if part.startswith("500-") else "part_number"] = part
	notes = f'Matrix column {column + 1}, row {row + 1}. Printed "{printed}", {mounting}, part {part}. The ROM\'s Switch Test shows this name and these wires.'
	if address in DOTS_SWITCHES:
		notes += " Its diode is on a terminal strip."
	if address in (59, 62):
		physical["quantity"] = 2
		notes += " Two blade switches in parallel."
	if address in (14, 15):
		notes += (
			" One of two beams on the dual opto boards; public 1 is a blocked beam, which the opto board reports as a closed contact, so the input "
			"is normally open."
		)
	if address == 15:
		notes += " It sits above the up-kicker position and sees a second ball stacked there. Held at 1 with a full trough, the ROM kept firing the trough up-kicker (1); at 0 it stayed quiet."
	if address in range(33, 37):
		notes += (
			" Slotted opto OPB804 165-5036-00 on board 520-5194-00, the number the switch table prints; it is read through the ball's cam. The Mystery Ball test shows it closed while the cam's flag breaks the beam, so "
			"public 1 is a blocked beam and the input is normally open. Eight positions are coded by one or two adjacent closed optos."
		)
	if address in (9, 10):
		notes += " The harness runs left it at 0 and coins, service tests and games ran normally."
	if address == 43:
		notes += " A ball rolling through the metal under-trough from the rear right closes it on its way to the Super VUK."
	if address == 45:
		notes += " The switch is in the passage from the bumper area under the left ramp to the left orbit lane, not in a top lane."
	if address in (3, 7):
		notes += " Wired for a future coin slot; no switch is fitted."
	if address == 49:
		notes += " The part table on PDF page 29 misprints its row as 4."
	if address == 52:
		notes += " Active only with adjustment 52 on; the button belongs to the tournament equipment."
	if address in SWITCH_SCRIPT:
		notes += f" Table script: {SWITCH_SCRIPT[address]}."
		refs += (VPX_SCRIPT_SOURCE,)
	if address in GAMEPLAY_RESPONSE:
		notes += f" In the gameplay runs {GAMEPLAY_RESPONSE[address]}."
	if address in (4, 5, 6, 54, 55, 56):
		refs += (VPM_LIBRARY_SOURCE,)
	extra: dict[str, Any] = {"normally_closed": False, "pulse": pulse, **common}
	if roles:
		extra["roles"] = list(roles)
	if address in (9, 10, 11, 12, 13, 14):
		extra["initial_active"] = True
	if any(role.startswith("cabinet.") for role in roles):
		physical["location"] = "coin door" if "Coin Door" in mounting else "cabinet"
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	else:
		extra["spatial"], placement = located("switch", address, "sensor")
		notes += placement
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
			f" The physical contact rests closed and opens about 1/16\" when the {side} flipper is energized; if a ball forces the bat back, the CPU "
			f"repeats the 40 ms pulse. Hosts should not drive this address: FLIP_SOL(FLIP_L) makes PinMAME overwrite public {address} from flipper "
			f"output {output}, publishing 1 while the bat is up. The switch grid prints CN6-P1/-P11 as the common ground of the dedicated inputs; the flipper circuit page draws this switch's black wire to J16-P10."
		)
	elif address in (82, 84):
		other = "45 and 46" if address == 82 else "47 and 48"
		notes += f" Public 1 is a pressed button. In the harness runs holding it during a game drove public {other}."
		refs += (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)
		if address == 84:
			notes += " This is the half-way contact of the double-stacked left button; the full press also closes public 88."
	elif address == 88:
		notes += (
			" The full-press contact of the double-stacked left button. Public 88 at 1 fires only the upper left flipper (14), and 84 alone never does. "
			"sega.vbs has no constant for 88 and maps its staged left key to 83, so a table must write 88 itself."
		)
		refs += (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)
	else:
		notes += " Public 1 is a pressed button. The service-test runs navigated the Portals menu with it."
		refs += (RUNTIME_SOURCE,)
	if address in (81, 83):
		extra["spatial"], placement = located("switch", address, "sensor")
		notes += placement
	else:
		if address in (82, 84, 88):
			notes += " The cabinet wiring page returns the button to CN7-P10; the flipper circuit page draws all flipper switches to J16-P10. Both are ground."
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	return _device(dedicated_id(address), label, "switch", SWITCH_GROUP, address, "used", refs, notes, aliases=tuple(aliases), physical=physical, wiring=wiring, **extra)


def input_devices() -> list[dict[str, Any]]:
	items = [_dedicated(address) for address in (-3, -2, -1, 0)]
	items += [_matrix_switch(address) for address in range(1, 65)]
	items += [_dedicated(address) for address in (81, 82, 83, 84)]
	items += [_device(
		f"switch.{address}-flipper-column-hole", f"Unused Flipper-Column Input {address}", "switch", SWITCH_GROUP, address, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
		"dedswitch_r reads only public 81-84 and 88 of the flipper column.", aliases=(("pinmame.switch", str(address)),), normally_closed=False, pulse=False,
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


# --- Outputs -------------------------------------------------------------------------------------------
SOLENOID_SCRIPT = {
	1: "SolTrough kicks the trough ball stack and pulses 15 (lines 120, 162-167)", 2: "SolAutofire fires the impulse plunger on swPlunger (line 121)",
	3: "bsVUK.SolOut (line 122)", 4: "dtSingle.SolHit 1 (line 123)", 5: "dtDrop.SolDropUp (line 124)", 6: "dtSingle.SolDropUp (line 125)",
	7: "Multi107 lights l107a and l107b (line 127)", 8: "SolFlasher sets lamp numbers 108 and 118, for which the table draws nothing (line 128)",
	12: "magnet OMag on trigger OrbitMag (lines 383-387)", 13: "magnet Mag on trigger MyMag (lines 377-381)",
	14: "none; the script moves Flipper1 together with the left flipper instead", 17: "sound only (line 134)", 18: "sound only (line 135)", 19: "raises wall LoopPost (line 136)",
	20: "cvpmMech mMystery advances a simulated position and UpdateMystery writes the optos from it (lines 421-427, 454-464); nothing on the table moves", 21: "Multi121 lights l121 only (line 139)", 22: "sets lamp number 122, for which the table draws nothing (line 140)",
	23: "SolFlasherB lights mball1 and mball2 (line 141)", 32: "SolFlasherC sets lamp number 132, for which the table draws nothing (line 151)",
	**{24 + n: f"dtDrop.SolHit {n} (line {143 + n})" for n in range(1, 8)},
	15: "SolLFlipper on sLLFlipper (line 155)", 16: "SolRFlipper on sLRFlipper (line 154)",
}
SOLENOID_NOTES = {
	1: "Fires when a game starts and whenever another ball is due.",
	2: "Kicks the ball resting in the shooter lane; the fitted plunger is also manual.",
	3: "Kicks a ball out of the vertical up-kicker behind the bumpers.",
	4: "Drops the single target under ROM control.",
	5: "Raises all seven targets. It fires at power-up and after a completed rack.",
	6: "Raises the single target. It fires at power-up. The assembly page fits the coil as 090-5036-00B, with the diode at the bottom. Early games have the 1-Bank Drop Target 500-6345-11 with a 23-1100 coil, later games 500-6440-01 with this 24-940; the coil type must match the assembly.",
	7: "Two mini-mars domes: one at the Super VUK by the top lanes, one in the right rear corner.",
	8: "Three inserts' bayonet sockets: beside the ramp entrance, right of the right bumper and beside the Mystery Ball.",
	12: "Holds a ball at the top of the orbit. The core is flush with the playfield.",
	13: "Holds the ball on the Mystery Ball platform while the display settles the award. The core is in the platform where the left ramp ends.",
	14: "Its own transistor and its own cabinet contact (public 88). PinMAME publishes it as a plain solenoid, not in the flipper block 45-48.",
	19: "A tapered post at the top of the left orbit. It rises while the coil is energized and drops by spring.",
	20: "Transistor Q20 switches relay board 520-5010-00 on the left side of the playfield's underside; the relay switches 24v AC to the 20 RPM motor inside the Mystery Ball. The placement is the motor's.",
	21: "Two mini-mars domes: one in the left rear corner and one beside the ramp.",
	22: "One bayonet socket under the right orbit's insert.",
	23: "Two #89 bulbs inside the Mystery Ball, one stand-up and one laydown socket.",
	24: "Fitted only with the optional coin meter; the ROM pulses it on every coin. The coil chart and the cabinet wiring put its red 5 V feed on J16-P7; the I/O board wiring page prints J16-P8.",
	32: "One bayonet socket under the 9 Ball insert at the left orbit.",
}
# The 1-Bank Drop Target page (PDF 89) fits the reset coil with its diode at the bottom, which the coil chart prints as -00T.
ASSEMBLY_COIL_PART = {6: "090-5036-00B"}
FLASHER_QUANTITY = {7: 2, 8: 3, 21: 2, 22: 1, 23: 2, 32: 1}


def q_id(number: int) -> str:
	return f"device.q{number}-{slug(Q_OUTPUTS[number][0])}"


def aux_id(address: int) -> str:
	return f"device.aux{address - 32}-{slug(AUX_OUTPUTS[address][0])}"


def _q_output(number: int) -> dict[str, Any]:
	label, printed, kind, availability, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	address = PUBLIC_BINDING.get(number, number)
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {"part_number": ASSEMBLY_COIL_PART.get(number, part.split(" / ")[-1])}
	if number in FLASHER_QUANTITY:
		physical["quantity"] = FLASHER_QUANTITY[number]
	notes = f'Coil chart row #{number} "{printed}", {part}. Step {number} of the ROM\'s Single Coil Test shows this name and fires public {address}.'
	if number in SOLENOID_NOTES:
		notes += f" {SOLENOID_NOTES[number]}"
	if number in PUBLIC_BINDING:
		side = "left" if number == 15 else "right"
		notes += (
			f" se.c masks Q{number} off public {number} and publishes it as the lower {side} flipper: public {address} is the coil to bind and "
			f"{address - 1} is its drive state, not a second winding. The CPU applies 40 ms, then 1 ms every 12 ms while the button is held."
		)
	if 25 <= number <= 31:
		notes += " Drops this target under ROM control, for example as the roving Trick Shot target."
	if number in SOLENOID_SCRIPT:
		notes += f" Table script: {SOLENOID_SCRIPT[number]}."
		refs += (VPX_SCRIPT_SOURCE,)
	extra: dict[str, Any] = {}
	if number == 24:
		extra = {"roles": ["cabinet.coin-meter"], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)}
		physical["location"] = "cabinet"
	else:
		extra["spatial"], placement = located("solenoid", address, "emitter" if kind == "flasher" else "effect")
		notes += placement
	return _device(
		q_id(number), label, kind, SOLENOID_GROUP, address, availability, refs, notes, physical=physical,
		aliases=(("pinmame.solenoid", str(address)), ("manual.address", f"Q{number}")),
		wiring={
			"board": IO_BOARD, "driver_transistor": f"Q{number}", "control_wire": control_wire, "control_connection": control_connection, "power_wire": power_wire,
			"power_connection": power_connection, "nominal_voltage_v": voltage, "voltage_type": "dc",
		}, **extra,
	)


AUX_NOTES = {
	33: "Raises the post over the left outlane while energized; the left Post Save button drives it.",
	34: "Raises the post between the lower flippers while energized; both Post Save buttons together drive it.",
	35: "Raises the post over the right outlane while energized; the right Post Save button drives it.",
}
AUX_SCRIPT = {33: ("LeftPost", 156), 34: ("Post", 157), 35: ("RightPost", 158)}


def _aux_output(address: int) -> dict[str, Any]:
	label, printed, part, control_wire, control_connection = AUX_OUTPUTS[address]
	spatial, placement = located("solenoid", address, "effect")
	wall, line = AUX_SCRIPT[address]
	return _device(
		aux_id(address), label, "coil", SOLENOID_GROUP, address, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, VPX_SCRIPT_SOURCE),
		f'Coil chart row "{printed}", {part}, on the solenoid expander at I/O board connector J2. Standard equipment on this game, not a UK option. '
		f"se.c latches the expander's three outputs into public 33-35, and step {address} of the Single Coil Test fires public {address}. {AUX_NOTES[address]} "
		f"Table script: raises wall {wall} (line {line}).{placement}",
		aliases=(("pinmame.solenoid", str(address)), ("manual.address", f"AUX {address - 32}")), physical={"part_number": part.split(" / ")[-1]},
		wiring={
			"board": "Solenoid Expander board 520-5192-00", "driver_transistor": f"Q{address - 32}", "control_wire": control_wire, "control_connection": control_connection,
			"power_wire": "BRN", "power_connection": "J7-P1", "nominal_voltage_v": 20, "voltage_type": "dc",
		}, spatial=spatial,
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
		"tilt. Only driver shrkysht publishes it; the runs of shrky207 never raised it, and the language drivers have no watch address either."
	), VPM_LIBRARY_SOURCE, RUNTIME_SOURCE, RUNTIME_207_SOURCE))
	items.append(_virtual(16, "remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "unused", "se.c moves transistor Q16 to 45/46 and nothing else drives 16."))
	for address, side, number in ((45, "Right", 16), (47, "Left", 15)):
		items.append(_virtual(address, f"{side.lower()}-flipper-drive-state", f"{side} Flipper Drive State", "used", (
			f"The accumulated drive of transistor Q{number}. It rises and falls with public {address + 1}, where the one {side.lower()} flipper coil is bound."
		), RUNTIME_SOURCE))
	for address in (36, *range(37, 45), 49, 50):
		items.append(_virtual(address, "reserved", f"Reserved Address {address}", "unused", (
			"The expander has three outputs, 33-35; nothing drives 36." if address == 36 else "PinMAME's simulated ball shooter; this machine's auto launch is public 2." if address == 49
			else "Nothing in se.c drives this address for these drivers."
		)))
	return sorted(items, key=lambda item: item["binding"]["device"])


LAMP_NOTES = {
	**{n: "One of six LEDs along the left edge of the apron arch, on the LED board of the optional tournament header kit. The table draws lamps 1-6 along the back panel instead, so the placement comes from the drawing." for n in range(1, 7)},
	24: "Lights the centre post between the lower flippers from below. The table has no light for it (its NFadeL call is commented out).",
	**{n: "Bulb inside a sign above the playfield. The unused-lamp list on PDF page 35 names it by mistake; the grid, the drawing on the same page and the ROM's lamp test all have it." for n in (55, 56, 64)},
	**{n: "Bulb under the bumper's blue cap." for n in (61, 62, 63)},
}


def lamp_id(address: int) -> str:
	return f"lamp.{address}-{slug(LAMPS[address][0])}" if address in LAMPS else f"lamp.{address}-not-used"


def lamp_outputs() -> list[dict[str, Any]]:
	items = []
	for address in range(1, 81):
		row, column = divmod(address - 1, 8)
		drive_wire, drive_connection, driver = LAMP_DRIVE[column]
		return_wire, return_connection = LAMP_RETURN[row]
		common: dict[str, Any] = {
			"aliases": (("pinmame.lamp", str(address)), ("manual.address", str(address))),
			"wiring": {
				"board": f"{IO_BOARD} lamp matrix", "drive_wire": drive_wire, "drive_connection": drive_connection, **({"return_wire": return_wire} if return_wire else {}),
				"return_connection": return_connection if return_wire else f"{return_connection} (not connected)", "return_component": f"column driver {driver}; row transistor Q{33 + row}",
			},
		}
		if address in UNUSED_LAMPS:
			items.append(_device(
				lamp_id(address), f"Not Used Lamp {address}", "lamp", LAMP_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
				"The lamp matrix grid prints this cell NOT USED and the ROM's Single Lamp Test names it so.", spatial=not_applicable("unused", MANUAL_SOURCE), **common,
			))
			continue
		label, printed, bulb = LAMPS[address]
		refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
		physical = {"part_number": BULB_PART[bulb]} if bulb in BULB_PART else {}
		notes = f'Matrix row {row + 1}, column {column + 1}. Printed "{printed}", {bulb}. The ROM\'s Single Lamp Test shows this name and lights it.'
		if address in DOTS_LAMPS:
			notes += " Its diode is on a terminal strip."
		if address in LAMP_NOTES:
			notes += f" {LAMP_NOTES[address]}"
		availability = "optional" if address <= 6 or address == 72 else "used"
		if address in (71, 72):
			physical["location"] = "cabinet front"
			extra: dict[str, Any] = {"roles": ["cabinet.start" if address == 71 else "cabinet.tournament-start"], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)}
		else:
			spatial, placement = located("lamp", address, "emitter")
			if address in range(7, 68) and address != 24:
				notes += f" Table script: NFadeL drives light l{address} from this address (line {644 + address})."
				refs = (*refs, VPX_SCRIPT_SOURCE)
			extra, notes = {"spatial": spatial}, notes + placement
		items.append(_device(lamp_id(address), label, "lamp", LAMP_GROUP, address, availability, refs, notes, physical=physical, **extra, **common))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	spatial, _ = located("gi", 0, "emitter")
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE),
		"One relay, driven by transistor Q200, switches 6.3v AC to four fused circuits, so all of them follow public 0 together: B (F24) ten cabinet light board bulbs and two at the upper "
		"right, Y (F25) twelve on the right side, G (F26) ten at the lower and middle left and two in the coin door, V (F27) twelve at the upper left and middle. The 36 "
		"lettered playfield sockets of the wiring drawing are placed; the ten cabinet and two coin-door bulbs are not on the playfield. The page's footnote allows "
		"quantities to change in production. The ten cabinet and 36 playfield bulbs are #44 (165-5000-44) and the two coin-door bulbs #555. PinMAME publishes 9 for on and 0 for off; the light went off on tilt. Sockets G03, G09, Y04, V05 "
		"and Y12 are measured on the drawing because the table models no separate bulb there; the others sit on the table's bulbs. The backbox tube is not on this relay.",
		aliases=(("pinmame.gi", "0"),), physical={"location": "playfield, cabinet light board and coin door", "quantity": 48},
		wiring={"board": f"{IO_BOARD} G.I. relay", "driver_transistor": "Q200", "power_wire": "YEL / YEL-WHT", "power_connection": "J14-P1 to P6", "nominal_voltage_v": 6.3, "voltage_type": "ac"},
		spatial=spatial,
	)]


def displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd", "label": "Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32, "physical_location": "cabinet_or_service",
		"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE), "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE),
	}]


# --- Mechanisms ----------------------------------------------------------------------------------------
def _mechanism(suffix: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, refs: tuple[str, ...], assembly: str | None = None, positions: list[dict[str, Any]] | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": f"mechanism.{suffix}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior}
	if assembly:
		result["assembly_part_number"] = assembly
	if positions:
		result["positions"] = positions
	result["provenance"] = provenance("validated", *refs)
	return result


# The Mystery Ball's signs in the order the motor brings them round, with the optos the cam closes.
MYSTERY_POSITIONS = (
	("Hurry Up", (33,)), ("Post Save", (33, 36)), ("Extra Ball", (36,)), ("Multiball", (35, 36)), ("Mystery", (35,)), ("Jackpot", (34, 35)),
	("Prize Money", (34,)), ("Mystery Millions", (33, 34)),
)


def mechanisms() -> list[dict[str, Any]]:
	common = (MANUAL_SOURCE, VPX_SCRIPT_SOURCE)
	run = common + (RUNTIME_SOURCE,)
	s, q, d = switch_id, q_id, dedicated_id
	return [
		_mechanism("trough", "Four-ball trough", "kicker", [q(1)], [s(11), s(12), s(13), s(14), s(15)],
			"Drained balls roll into the trough and rest on roller switches 11, 12 and 13 and in front of opto 14, the up-kicker position. Four balls close "
			"11-14. Q1 kicks the ball at 14 up into the shooter lane and the others roll down one place. Opto 15 is above the up-kicker and sees a ball "
			"stacked on another; with 15 held at 1 and a full trough the ROM kept repeating Q1.", run, "500-6318-24"),
		_mechanism("shooter", "Ball shooter and auto launch", "kicker", [q(2)], [s(16), s(39), s(40)],
			"The served ball rests on switch 16. The player pulls the plunger or the ROM fires the arm of Q2. When the ball leaves the lane the ROM raises "
			"the left orbit deflector. The ball passes gate 39 and 40, the one-way gate and the magnet, stops at the deflector and falls into the top lanes. During the launch 39 and 40 neither pulsed the magnet nor counted a lock.", run, "500-6092-02"),
		_mechanism("top-orbit-deflector", "Left orbit ball deflector", "diverter", [q(19)], [s(16), s(31), s(38), s(39), s(46), s(47), s(48)],
			"A sleeved post at the top of the left orbit, where the left lane and the entries of the top lanes part. Energized it stands up; released, its spring pulls it below the playfield. "
			"What a raised post does depends on where the ball comes from. A ball from the right, launched or shot up the right orbit, stops at it and drops into the top lanes 46-48. A ball shot up the left orbit "
			"(38, then 31) falls back down the left lane to the upper flipper. The game calls that Reverse English: while its sign lamp 56 was lit, closing spinner 38 raised the post within 0.1 s, before the ball reached 31. "
			"With the sign dark, 38 did nothing and the post rose only about 0.9 s after 31, too late to stop a ball on its way up. Such a ball goes on to the one-way gate at the rear right, which should turn it back towards the top lanes; the gate's direction is inferred, and the rulesheet also speaks of balls that go all the way round. "
			"The ROM also raised the post about 0.3 s after the ball left the shooter lane, whether or not a top lane was hit, and together with the magnet Q12 when 39 closed during ordinary play. Each pulse lasted about 1.7 s. "
			"After a completed rack 39 pulsed only Q12. Adjustment 49 \"Top Post Comes Up\" sets for which shots lit on the right orbit the post feeds a left orbit ball to the upper flipper, from where that shot can be made.", (*run, RULESHEET_SOURCE), "500-6433-00-72"),
		_mechanism("top-orbit-magnet", "Top orbit magnet", "other", [q(12)], [s(39)],
			"A magnet core flush with the playfield at the top of the orbit. A ball from the right closes 39 and 40, passes the one-way gate (bracket 535-5269-06, wire gate 535-8441-00) and then reaches the magnet. The gate stands at about x 0.78, y 0.04; "
			"it has to let launched balls through from right to left, and by its name it stops a ball from the left. No source prints its direction. "
			"The ROM pulses the magnet when 39 closes, but not during a launch. That slows or stops the ball between the gate and the top lanes, so it cannot roll back down the right orbit: by the rulesheet the outer right orbit shot goes to the CUE lanes 46-48.", (*run, RULESHEET_SOURCE)),
		_mechanism("left-flipper", "Lower left flipper", "other", [q(15)], [d(84), d(83)],
			"One 23-1100 coil on Q15, public 48. The half-way press of the double-stacked left button closes 84; the CPU applies 40 ms at 50v DC, then 1 ms every "
			"12 ms. The end-of-stroke contact 83 opens at the top of the stroke and closes again if a ball pushes the bat back, which repeats the 40 ms pulse.",
			common + (RUNTIME_SOURCE, CORE_SOURCE), "500-5944-14"),
		_mechanism("right-flipper", "Lower right flipper", "other", [q(16)], [d(82), d(81)],
			"One 23-1100 coil on Q16, public 46, driven like the left one from button 82 with end-of-stroke contact 81.", common + (RUNTIME_SOURCE, CORE_SOURCE), "500-5944-04"),
		_mechanism("upper-left-flipper", "Upper left flipper", "other", [q(14)], [d(88)],
			"A third 23-1100 flipper at the left side, on Q14 (public 14) and without an end-of-stroke switch. Only the full press of the double-stacked left "
			"button (88) operates it, so a player can hold the lower left flipper up alone.", (MANUAL_SOURCE, RUNTIME_SOURCE), "500-5944-34"),
		_mechanism("left-slingshot", "Left slingshot", "kicker", [q(17)], [s(59)], "Either of two blade switches behind the rubber closes 59 and the ROM fires Q17.", (*run, UNDERSIDE_PHOTO_SOURCE), "500-5849-00"),
		_mechanism("right-slingshot", "Right slingshot", "kicker", [q(18)], [s(62)], "Either of two blade switches behind the rubber closes 62 and the ROM fires Q18.", (*run, UNDERSIDE_PHOTO_SOURCE), "500-5849-00"),
		_mechanism("left-bumper", "Left turbo bumper", "kicker", [q(9)], [s(49)], "A ball on the skirt closes 49 and the ROM fires Q9, which pulls the ring down. Lamp 61 lights the blue cap.", run),
		_mechanism("right-bumper", "Right turbo bumper", "kicker", [q(10)], [s(50)], "A ball on the skirt closes 50 and the ROM fires Q10. Lamp 62 lights the blue cap.", run),
		_mechanism("bottom-bumper", "Bottom turbo bumper", "kicker", [q(11)], [s(51)], "A ball on the skirt closes 51 and the ROM fires Q11. Lamp 63 lights the blue cap.", run),
		_mechanism("seven-bank", "Seven-target drop bank (1 to 7 Ball)", "drop_target_bank", [q(5), *(q(24 + n) for n in range(1, 8))], [s(16 + n) for n in range(1, 8)],
			"Seven targets in a line at the right side, target 1 to 7 on switches 17-23, closed while down. Each has its own trip coil, Q25 to Q31 in the same "
			"order, and Q5 raises all seven. The ROM resets the bank at power-up and when a rack is complete, and it uses the trips to leave only the targets a "
			"rule needs standing: for the Trick Shot it raises the bank and drops five, which leaves two adjacent targets standing. In two runs those were 5 and 6, and 3 and 4.", run, "500-6345-07"),
		_mechanism("single-drop-target", "Single drop target", "drop_target_bank", [q(4), q(6)], [s(24)],
			"One target at the upper right that blocks the lane marked LOCK. It closes 24 while down. Later games have assembly 500-6440-01 with a 24-940 reset coil, early games 500-6345-11 with a 23-1100 one; each needs its own coil type. While it is down, a ball passes over it into the outer lane, through the gate (39) and over 40 to the magnet at the top. Q6 raises it and Q4 drops it. The ROM raises it at power-up and drops it when a game starts. "
			"It is the target of the Black Widow hurry-up: when that starts, Q6 raises it, the display shows SHOOT DROP TARGET with a value that counts down from 10,000,000, and closing 24 collects the value. In the runs the hurry-up started when a ball went up the right orbit and on to 31; the rulesheet lights it that way and starts it with the next left orbit shot. "
			"In one run Q4 dropped the target during the hurry-up, 0.4 s after a ball had left the ramp at 42.", (*run, RULESHEET_SOURCE), "500-6440-01"),
		_mechanism("super-vuk", "Super VUK and under-trough", "kicker", [q(3)], [s(43), s(44)],
			"The up-kicker stands in the hole to the right of the bumpers. The metal under-trough 535-8681-00 leads to it from an opening at the rear end of the inner right orbit lane "
			"and closes 43 as the ball rolls through: a shot up that lane closes 32, 43 and 44 in this order. The hole can also be hit from the playfield, which closes 44 alone. The ball at rest closes 44 and Q3 throws it up and out; the retained table "
			"sends it to the left, towards the bumpers. During normal play the ROM kicked a resting ball out after about 2 s; after a completed rack it first "
			"finished its messages, fired about 7 s after 44 had closed and, while it stayed closed, again about once a second. It held no ball for multiball: on ball 1 "
			"each closing of 32 or 39 in the right orbit counted a lock, and at the third one the display showed MULTIBALL and the ROM fired trough coil Q1 repeatedly to serve more balls.", (*run, RULESHEET_SOURCE), "500-6184-05"),
		_mechanism("mystery-ball", "Mystery Ball", "toy", [q(20), q(13)], [s(33), s(34), s(35), s(36), s(41), s(42)],
			"A black ball at the rear right, where the left ramp's wireform ends on platform weldment 515-7092-00. Its outer shell 545-5897-01, with the question mark and a clear window, is fixed. Inside it, motor assembly 515-7095-00-72 turns the value dome 545-5950-00, which carries the eight award signs, together with cam plate and hub 515-7094-00; the sign behind the window is the award. A ball entering the ramp closes 41 and, with the Mystery Ball lit, the ROM "
			"energizes magnet Q13 in the platform; the ball closes exit gate 42 as it arrives and the magnet holds it. Relay Q20 then runs the 20 RPM motor, so one "
			"turn takes about 3 s. The cam turns clockwise seen from above and its flag bracket closes one or two of the four optos in each position and none between two signs, and the ROM stops the motor "
			"on the sign it wants. At game start the ROM runs the motor and stops it at the next sign; when no opto closed within about 2 s it stopped the motor and played on. Flasher Q23 lights the ball from inside. The ROM released the magnet about 1.4 s after it had stopped the motor. "
			"Two wireforms lead off the platform. The one at its front mouth, left wire ramp 535-8433-00, crosses the playfield to the left side and drops the ball into the left return lane (58); the one at its right side, "
			"right wire ramp 535-8432-01, runs down the right side to the right return lane (61). The retained table's platform has the same two openings with a dividing wall just in front of the magnet. The magnet catches a ramp shot while the Mystery Ball is lit and, by the rulesheet, the second of two ramp shots in a row; a ball it does not catch continues to the right return lane. A ball that was caught normally goes to the left return lane once the magnet lets go. There is no diverter. One owner reports that a caught ball sometimes goes right instead, and only after the Mystery Millions award.",
			(*run, PLAYFIELD_PHOTO_SOURCE, MYSTERY_PHOTO_SOURCE, RULESHEET_SOURCE, OWNER_POST_SOURCE), "515-7095-00-72", [{
				"id": f"position.{slug(name)}", "label": name, "sensors": [s(n) for n in optos],
				"description": f"Sign {index} of 8 in the order the motor brings them to the window; optos {' and '.join(map(str, optos))} closed.",
			} for index, (name, optos) in enumerate(MYSTERY_POSITIONS, 1)]),
		_mechanism("left-post-save", "Left outlane Post Save deflector", "diverter", [aux_id(33)], [s(1)],
			"A post that rises over the left outlane while Aux 1 is energized, returned by spring. The ROM fires it when the left Post Save button closes 1 "
			"while Post Save is lit; adjustment 51 sets how long the feature stays lit.", run, "500-5788-02"),
		_mechanism("right-post-save", "Right outlane Post Save deflector", "diverter", [aux_id(35)], [s(8)],
			"The mirror of the left one: button 8 fires Aux 3. A ball can come to rest behind and to the right of this post. By the rulesheet the ROM then raises the post by itself after a short while, which throws the ball into the shooter lane; no run covers that.", (*run, RULESHEET_SOURCE), "500-5788-02"),
		_mechanism("center-post", "Center up/down post", "diverter", [aux_id(34)], [s(1), s(8)],
			"A post with a red cap between the lower flippers. Pressing both Post Save buttons together raises it through Aux 2. Lamp 24 lights it from below. An operator who does not want the post closes its hole with the black plastic plug 545-5232-01 from the spare parts bag.", run, "500-6293-00"),
	]


# --- Drivers -------------------------------------------------------------------------------------------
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


# --- Sources -------------------------------------------------------------------------------------------
def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def _derivation(page: int, crop: str, xref: int, size: str) -> str:
	return (
		f"manual.pdf page {page}, crop box {crop}, scanned page rendered at its native resolution (embedded image xref {xref}, 1704px across 8.52in), "
		f"rendered at 200 dpi, grayscale, {size} WebP quality 80"
	)


IMAGE_DERIVATIONS = {
	"switch-locations": _derivation(29, "0.08,0.05,0.55,0.93", 144, "799x1936"),
	"lamp-locations": _derivation(35, "0.1,0.04,0.96,0.9", 174, "1462x1892"),
	"coil-flash-locations": _derivation(31, "0.08,0.04,0.97,0.96", 154, "1513x2024"),
	"gi-wiring": _derivation(99, "0.05,0.04,0.97,0.96", 494, "1564x2024"),
	"playfield-parts-below": _derivation(66, "0.03,0.02,0.98,0.97", 329, "1615x2090"),
	"flipper-circuit": _derivation(102, "0.04,0.03,0.97,0.96", 509, "1581x2046"),
}


def _excerpt(name: str, locator: str, *, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	path = EXCERPT_ROOT / f"{name}.md"
	record: dict[str, Any] = {"id": f"excerpt.sharkey-s-shootout.{name}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path)}
	if name in IMAGE_DERIVATIONS:
		image = EXCERPT_ROOT / f"{name}.webp"
		record |= {"image": image.relative_to(ROOT).as_posix(), "image_sha256": _file_sha256(image), "image_derivation": IMAGE_DERIVATIONS[name]}
	return record | {"method": "manual", "transcribed_by": credit, "reviewed": True}


def _runs(path: str, manifests: dict[str, str]) -> str:
	return ", ".join(f"{raw['name']} (run.json SHA-256 {raw['sha256'][:12]}..., directory manifest {manifests[raw['name']][:12]}...)" for raw in load_json(ROOT / path)["runtime"]["raw_runs"])


def source_records() -> list[dict[str, Any]]:
	table_uri = f"external:pinmame-vpx-sources/stern/{SLUG}/"
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for shrkysht and its clones shrky207, shrky_fr, shrky_gr and shrky_it.",
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c line 617 INITGAME(shrkysht, GEN_WS_1, se_dmd128x32, SE_BOARDID_520_5192_00_J2) with FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L) and two "
				"extra lamp columns, and the five ROM sets; src/wpc/se.c switch_r (~core_getSwCol), dedswitch_r (81-84 and 88), dip_r, se_solenoid_w (Q15 and Q16 "
				"moved to 47 and 45), the 520-5192-00 latch at 33-35 (lines 838-843), the fast-flip watch for driver names beginning with shrkysht (public 15), the "
				"G.I. relay at gi[0] and the memory-protect gate on -3; src/wpc/core.c core_updateSw, which rewrites end-of-stroke inputs 81 and 83."
			),
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "controllers/pinmame/whitestar.json"),
			"locator": "Whitestar public switch, DIP, solenoid, lamp and GI address rules and notes", "license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_IPDB_SOURCE, "kind": "human_review", "uri": "https://web.archive.org/web/20250108043938id_/https://www.ipdb.org/machine.cgi?id=4492",
			"sha256": IPDB_CAPTURE_SHA256, "acquired_at": "2026-12-23T08:16:40Z",
			"locator": (
				"Wayback Machine capture of IPDB machine 4492: Stern Pinball, September 2000, model 72, Whitestar, 3 flippers, 3 pop bumpers, 8 drop targets, 1 spinner; "
				f"design by John Borg, concept by Dwight Sullivan. Retained at external:pinmame-manuals/by-machine/{MACHINE_ID}/ipdb-4492.html."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors; archived by the Internet Archive",
		},
		{
			"id": IDENTITY_OPDB_SOURCE, "kind": "human_review", "uri": "internal:families/opdb/grwv0.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "families/opdb/grwv0.json"),
			"locator": "Committed OPDB family GRwv0, whose one machine is GRwv0-MJ99E", "license": "NOASSERTION", "attribution": "Open Pinball Database contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": MANUAL_URL, "original_filename": MANUAL_ORIGINAL_NAME, "sha256": MANUAL_SHA256, "acquired_at": "2026-12-23T08:16:52Z",
			"locator": (
				"Stern Sharkey's Shootout game manual with schematics, 156-page scan of IPDB machine 4492's file, retrieved from the Internet Archive and retained as "
				f"external:pinmame-manuals/by-machine/{MACHINE_ID}/manual.pdf. Printed page numbers are 14 lower than PDF pages."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Stern Pinball, Inc.; hosted by the Internet Pinball Database",
			"excerpts": [
				_excerpt("switch-matrix", "PDF page 28, printed page 14, switch matrix grid and dedicated switches; part column from PDF page 29, printed page 15"),
				_excerpt("switch-locations", "PDF page 29, printed page 15, switch location drawing"),
				_excerpt("lamp-matrix", "PDF page 34, printed page 20, lamp matrix grid"),
				_excerpt("lamp-locations", "PDF page 35, printed page 21, lamp location drawing"),
				_excerpt("coil-table", "PDF page 96, printed page 82, Coils Detailed Chart Table"),
				_excerpt("coil-flash-locations", "PDF page 31, printed page 17, coil and flash lamp location drawings"),
				_excerpt("gi-wiring", "PDF page 99, printed page 85, General Illumination circuit"),
				_excerpt("playfield-parts-below", "PDF page 66, printed page 52, general playfield parts and switches (below)"),
				_excerpt("flipper-circuit", "PDF page 102, printed page 88, 3-flipper circuit wiring diagram"),
				_excerpt("cabinet-wiring", "PDF page 104, printed page 90, cabinet and coin door wiring; PDF page 101, printed page 87, terminal strips and fuses"),
				_excerpt("mechanism-assemblies", "PDF pages 67, 78-94 and 97, printed pages 53, 64-80 and 83, assembly drawings and part tables"),
				_excerpt("mystery-ball-test", "PDF page 38, printed page 24, Mystery Ball test; PDF pages 136-137, printed pages 122-123, opto board"),
				_excerpt("game-operation", "PDF pages 17-18, game operation and instruction card; PDF page 53, adjustments 46-52"),
			],
		},
		*({
			"id": identifier, "kind": "human_review", "uri": f"https://www.ipdb.org/images/4492/{name}", "original_filename": name, "sha256": digest, "acquired_at": "2026-12-23T08:16:52Z",
			"locator": f"IPDB machine 4492, image {number}, {subject}, retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/photos/{name}.",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": f"{credit}; hosted by the Internet Pinball Database",
		} for identifier, (name, number, digest, credit, subject) in PHOTOS.items()),
		{
			"id": RULESHEET_SOURCE, "kind": "human_review", "uri": "https://pinballnirvana.com/forums/resources/sharkeys-shootout-stern-2000-vp8.3159/",
			"sha256": "81bb285e726d39d29d56dc6afa93dae9ea9ce0f8e003d6e0033d47021152182c", "acquired_at": "2026-12-23T10:55:00Z",
			"locator": f"Player's rulesheet, version 0.51 of 2000-11-30, on the page of a VP8 table; page retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/web/pinballnirvana-3159-rulesheet.html.",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Stephen Jonke; hosted by Pinball Nirvana",
			"excerpts": [_excerpt("mystery-ball-returns", "Loops, Black Widow Hurry Up, ball traps, Reverse English, Left Passage, Right Hole, Left Ramp, Mystery Ball, Trick Shot and introduction of the rulesheet; post 1 of the owner's topic", credit="curator, quoted from the pages")],
		},
		{
			"id": OWNER_POST_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/mystery-millions-on-sharkey-s-shootout-question",
			"sha256": "2d88dc6329c3bc4f6330afe5bcca0d4c6799d004295c986087d33bed8b779274", "acquired_at": "2026-12-23T10:58:00Z",
			"locator": f"Post 1, an owner's observation of their own machine; text retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/web/pinside-mystery-millions-post-1.txt and quoted in the rulesheet's excerpt.",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "E_Tenn_Pinball; hosted by Pinside",
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "known_working": True, "uri": table_uri + quote(TABLE_NAME), "original_filename": TABLE_NAME, "sha256": TABLE_SHA256,
			"locator": (
				f"Retained VPX recreation. Playfield bounds {TABLE_BOUNDS}; normalized coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}. "
				f"Placement seed tools/seeds/stern/{SLUG}-spatial.json."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "freneticamnesic (table author)",
		},
		{
			"id": VPX_SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True, "uri": table_uri + "extracted-1.2/script.vbs", "original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": (
				"Embedded script of the retained table: cGameName shrkysht, SEGA.VBS 3.10. Known defects: slingshots write 26 and 27 instead of 59 and 62, Bumper2 pulses 49 "
				"instead of 50, the upper flipper follows the left flipper instead of callback 14, the trough stack writes 10, nothing writes 43, and the Mystery Ball turns "
				"through its signs in the reverse of the ROM's test order."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "freneticamnesic (table author)",
			"excerpts": [_excerpt("vpx-script-bindings", "Controller-binding lines of extracted-1.2/script.vbs", credit="curator, quoted from the script file")],
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table", "uri": table_uri + "extracted-1.2.manifest.json",
			"locator": (
				"Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under extracted-1.2; manifest SHA-256 "
				f"{EXTRACTION_MANIFEST_SHA256}; {EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes, extracted with vpxtool."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/libraries/vpinmame-3.61/sega.vbs", "original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": f"VPinMAME Sega/Stern Whitestar script library the table loads, retained beside core.vbs (SHA-256 {VPM_CORE_SHA256}).",
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs lines 20-39 (constants), 52-69 (DIP form) and 72-88 (key handler)", credit="curator, quoted from the library file")],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/shrkysht.zip", "revision": "2.11", "sha256": ROM_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive with the pinned shrkysht 2.11 ROM set; identifies the ROM the harness booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Stern Pinball game code",
		},
		{
			"id": ROM_207_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/shrky207.zip", "revision": "2.07", "sha256": ROM_207_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive with the pinned shrky207 2.07 ROM set; identifies the ROM the harness booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Stern Pinball game code",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_EVIDENCE_PATH),
			"locator": (
				f"{len(RUN_MANIFESTS)} LibPinMAME harness runs of shrkysht 2.11 (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}...) from empty NVRAM with built-in mechanisms off: "
				f"{_runs(RUNTIME_EVIDENCE_PATH, RUN_MANIFESTS)}. Scenarios are under tools/harness-scenarios/whitestar; tools/sharkey_s_shootout_runtime_evidence.py derives the evidence."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		{
			"id": RUNTIME_207_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_207_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_207_PATH),
			"locator": f"Two harness runs of shrky207 2.07 under the same conditions: {_runs(RUNTIME_207_PATH, RUN_MANIFESTS_207)}.",
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		{
			"id": CALLOUT_SOURCE, "kind": "human_review", "uri": f"internal:tools/seeds/stern/{SLUG}-callouts.json", "sha256": _file_sha256(CALLOUT_SEED_PATH),
			"locator": (
				"Factory drawing check of PDF pages 29, 31, 35, 66 and 99: a placement is validated when its own callout lands within 0.07 normalized of it under "
				"both fits (tools/drawing_callouts.py). Placements measured on one drawing are checked on another; the two Mystery Ball bulbs have "
				f"one drawing only and lie inside its controls, and the seven-target bank's reset coil, the four Mystery Ball optos and the three sign lamps have no callout that marks the single part; the optos are measured on the assembly drawing of PDF page 93, registered onto page 31. The sockets of lamps 7-23, 25-54, 57-60 and 65-67 are measured on page 66, whose controls are mechanical parts only (36 on page 99), and agree with the same sockets on page 99 within 0.015. The trough switches and the end-of-stroke contacts are carried between pages 29, 66, 80 and 81 over shared mounting features; the bumper blade switches come from pages 66 and 83, the up-kicker's switch from pages 66 and 90, the slingshot blade switches from page 84 and the underside photograph (tools/sharkey_s_shootout_registrations.py). Reads, overlays and the generator are retained under review-artifacts/{_callout_seed()['retained_artifacts']['directory']}."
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
			"id": MACHINE_ID, "name": NAME, "manufacturer": "Stern", "year": 2000, "kind": "physical_pinball", "model_number": "72", "ipdb_id": 4492, "opdb_id": "GRwv0-MJ99E",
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
	devices = definition["inputs"] + definition["outputs"]
	identifiers = [device["id"] for device in devices]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"{NAME} device identifiers are not unique: {duplicates}")
	for mechanism in definition["mechanisms"]:
		unknown = [item for item in mechanism["actuators"] + mechanism["sensors"] if item not in identifiers]
		if unknown:
			raise RuntimeError(f"{NAME} mechanism {mechanism['id']} names unknown devices: {unknown}")
	decisions = drawing_callouts.apply_to_definition(definition, _callout_seed(), CALLOUT_SOURCE)
	disagreeing = sorted(identifier for identifier, decision in decisions["placements"].items() if not decision["agrees"])
	unvalidated = [placement["id"] for device in devices for placement in device["spatial"].get("placements", []) if placement["provenance"]["status"] != "validated"]
	if disagreeing or unvalidated:
		raise RuntimeError(f"{NAME} placements without a drawing confirmation: {disagreeing or unvalidated}")
	return definition


# --- Extraction manifest -------------------------------------------------------------------------------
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


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"{NAME} retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)):
		raise RuntimeError(f"{NAME} retained extraction manifest does not match the files under the extraction")
	files = actual["files"]
	identity = (len(files), sum(int(item["size"]) for item in files), hashlib.sha256(canonical_bytes(actual)).hexdigest())
	if identity != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise RuntimeError(f"{NAME} retained extraction identity mismatch: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")
	return actual


def write_extraction_manifest(source_root: Path) -> Path:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	manifest = build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)
	if hashlib.sha256(canonical_bytes(manifest)).hexdigest() != EXTRACTION_MANIFEST_SHA256:
		raise RuntimeError(f"{NAME} extraction differs from its pinned identity; the retained manifest stays as it is")
	if manifest_path.exists():
		if manifest_path.read_bytes() != canonical_bytes(manifest):
			raise RuntimeError(f"{NAME} retained extraction manifest was changed; it stays as it is: {manifest_path}")
		return manifest_path
	write_json(manifest_path, manifest)
	return manifest_path


# --- Spatial report ------------------------------------------------------------------------------------
def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	devices = definition["inputs"] + definition["outputs"]
	placed = [device for device in devices if device["spatial"]["status"] == "validated"]
	seed = _callout_seed()
	check_result = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"])
	projections = {
		entry["id"]: entry["projection"]
		for category in ("switch", "solenoid", "lamp", "gi") for entries in _spatial_seed()[category].values() for entry in entries if entry.get("projection")
	}
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {
			"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": f"x/{PLAYFIELD_WIDTH:g}; 0=left, 1=right", "y": f"y/{PLAYFIELD_HEIGHT:g}; 0=rear/backglass, 1=apron/player",
		},
		"source_hashes": {
			"table_sha256": TABLE_SHA256, "embedded_script_sha256": SCRIPT_SHA256, "manual_sha256": MANUAL_SHA256,
			"spatial_seed_sha256": _file_sha256(SPATIAL_SEED_PATH), "callout_seed_sha256": _file_sha256(CALLOUT_SEED_PATH),
		},
		"extraction": {
			"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "total_bytes": EXTRACTION_TOTAL_BYTES, "manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			"manifest_uri": f"external:pinmame-vpx-sources/stern/{SLUG}/extracted-1.2.manifest.json", "source_ref": VPX_EXTRACTION_SOURCE,
		},
		"drawing_callout_check": drawing_callouts.summary(seed, check_result, f"tools/seeds/stern/{SLUG}-callouts.json", _file_sha256(CALLOUT_SEED_PATH)),
		"placed_device_count": len(placed),
		"placement_count": sum(len(device["spatial"]["placements"]) for device in placed),
		"not_applicable_device_count": len(devices) - len(placed),
		"table_projections": projections,
		"measured_placements": {
			identifier: {"page": seed["pages"][item["page"]]["locator"].split(",")[0], "normalized": item["normalized"], "checked_on": seed["pages"][seed["checks"][identifier]["page"]]["locator"].split(",")[0] if identifier in seed["checks"] else None}
			for identifier, item in sorted(seed["measurements"].items())
		},
		"unchecked_placements": dict(sorted(seed["excluded_checks"].items())),
		"unresolved_geometry": [],
		"promotion_decision": "author_ready: every used or optional playfield device has a placement confirmed on a factory drawing or projected onto a confirmed part, and every other device has a controlled not-applicable record.",
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	check_result = report["drawing_callout_check"]
	lines = [
		f"# {NAME} (Stern, 2000) spatial audit", "",
		f"Retained VPX SHA-256 `{TABLE_SHA256}`; script `{SCRIPT_SHA256}`; {EXTRACTION_FILE_COUNT}-file extraction manifest `{EXTRACTION_MANIFEST_SHA256}`; manual `{MANUAL_SHA256}`.", "",
		f"Bounds: `{TABLE_BOUNDS}`. Table coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}, rounded to at most six places.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record.", "",
		"## Drawing callout check", "",
		f"{check_result['rule']} It validates {check_result['validated']} of the {check_result['checked']} placements it checks ([seed](../../../{check_result['seed']})).", "",
		"## Placements projected from another table object", "",
	]
	lines += [f"- `{identifier}`: {text}." for identifier, text in report["table_projections"].items()]
	lines += ["", "## Placements measured on a factory drawing", "", "The table has no object for these parts, or none at the part's own position.", "", "| Placement | Measured on | x, y | Checked on |", "| --- | --- | --- | --- |"]
	lines += [f"| `{identifier}` | {item['page']} | {item['normalized'][0]}, {item['normalized'][1]} | {item['checked_on'] or 'no second callout, see below'} |" for identifier, item in report["measured_placements"].items()]
	lines += ["", "Placements the callout check leaves out:", ""]
	lines += [f"- `{identifier}`: {text}." for identifier, text in report["unchecked_placements"].items()]
	lines += ["", "## Promotion decision", "", report["promotion_decision"], ""]
	return "\n".join(lines)


# --- Generation ----------------------------------------------------------------------------------------
def artifacts() -> tuple[tuple[Path, bytes], ...]:
	if STALE_PARTIAL_PATH.exists():
		raise RuntimeError(f"Stale {NAME} partial definition: {STALE_PARTIAL_PATH}")
	definition = build()
	report = build_spatial_report(definition)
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
	mode.add_argument("--write-extraction-manifest", action="store_true", help="Write the retained full-file VPX extraction manifest")
	mode.add_argument("--verify-extraction", action="store_true", help="Verify the retained extraction against its pinned manifest identity")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		print(f"{NAME} extraction manifest written: {write_extraction_manifest(configured_vpx_sources_root())}")
	elif args.verify_extraction:
		verify_extraction_manifest(configured_vpx_sources_root())
		print(f"{NAME} retained extraction matches its pinned manifest identity.")
	elif args.check:
		check()
	else:
		print(f"Wrote {generate()}")


if __name__ == "__main__":
	main()
