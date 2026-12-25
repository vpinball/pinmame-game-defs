"""Curate the physical Gottlieb Surf 'n Safari (1991) machine definition.

The builder is deterministic: regeneration reproduces the definition, its pinned seed and the spatial report byte for byte
from the literals here and the tracked seeds, and copies the knowledge note from its seed. ``--check`` refuses drift;
``--regenerate`` is the only path that writes.

Surf 'n Safari is a System 3 alphanumeric machine (``GEN_GTS3``, ``mGTS3BS``, alpha generation 2), declared as
``INITGAME1(surfnsaf, ALPHA, FLIP67, 3/*?*/, SNDBRD_GTS3, 4)``. The ROM's own service tests name every switch, lamp and
solenoid, and a harness run of each pairs the name with the public address
(``evidence/runtime/gts3/surf-n-safari-surfnsaf-service-tests.json``). Of the service manual only the playboard schematic is
retained; it gives the wiring, the coil numbers and the lamp counts.

Positions are the objects of the retained v1.0.0 table
(``tools/seeds/gottlieb/surf-n-safari-1991-table-objects.json``), or measurements where the table has no object at the part. A
photo register (``tools/seeds/gottlieb/surf-n-safari-1991-photo-register.json``) measures holes, inserts and parts on
photographs of a bare board and of two machines. A placement is ``validated`` only when two pictures, and the table object if
there is one, agree within the register's limit and the pictures' other controls surround it, or the register's terms for a
point beyond them hold; every other one is ``observed``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any
from urllib.parse import quote

import playfield_register
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes, write_json, write_text


ROOT = Path(__file__).resolve().parents[1]
TITLE = "Surf 'n Safari"
MACHINE_ID = "gottlieb.surf-n-safari.1991"
DEFINITION_PATH = ROOT / "machines/partial/gottlieb/surf-n-safari-1991.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/gottlieb/surf-n-safari-1991.json"
SEEDS = ROOT / "tools/seeds/gottlieb"
SEED_PATH = SEEDS / "surf-n-safari-1991.json"
KNOWLEDGE_SEED_PATH = SEEDS / "surf-n-safari-1991-knowledge.md"
TABLE_OBJECTS_PATH = SEEDS / "surf-n-safari-1991-table-objects.json"
REGISTER_PATH = SEEDS / "surf-n-safari-1991-photo-register.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/gottlieb/surf-n-safari-1991.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/gottlieb/surf-n-safari-1991.md"
KNOWLEDGE_PATH = "knowledge/gottlieb/surf-n-safari-1991.md"
EXCERPT_DIRECTORY = ROOT / "evidence/excerpts" / MACHINE_ID
RUNTIME_EVIDENCE_PATH = ROOT / "evidence/runtime/gts3/surf-n-safari-surfnsaf-service-tests.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-gts3"
IDENTITY_SOURCE = "identity.gottlieb.surf-n-safari.1991"
CARD_SOURCE = "manual.gottlieb.surf-n-safari.1991.french-instruction-card"
SETUP_CARD_SOURCE = "manual.gottlieb.surf-n-safari.1991.setup-card"
RULE_SHEET_SOURCE = "rule-sheet.gottlieb.surf-n-safari.1991.mjk"
UNDERSIDE_SOURCE = "photographs.gottlieb.surf-n-safari.1991.underside-legends"
SCHEMATIC_SOURCE = "manual.gottlieb.surf-n-safari.1991.playboard-schematic"
MACHINES_SOURCE = "photographs.gottlieb.surf-n-safari.1991.undersides-and-coin-door"
PHOTO_SOURCE = "photographs.gottlieb.surf-n-safari.1991"
REGISTER_SOURCE = "photo-register.gottlieb.surf-n-safari.1991"
RUNTIME_SOURCE = "runtime.surf-n-safari.surfnsaf-service-tests"
SCRIPT_SOURCE = "vpx-script.fe695e9b9e20df81"
OLDER_SCRIPT_SOURCE = "vpx-script.db12b0663d81de83"
VPM_LIBRARY_SOURCE = "vpm-script-library.gts3-vbs"
VPX_TABLE_SOURCE = "vpx-table.surf-n-safari-kiwi-1-0-0"
VPX_EXTRACTION_SOURCE = "vpx-extraction.surf-n-safari-kiwi-1-0-0"

SCRIPT_SHA256 = "fe695e9b9e20df81e9c72b357077c8b7d150a57aeea4c5ac5c053ae2a1731b95"
SCRIPT_REVISION = "15d112648a1b94b9f59eb8b3c335d57283653c50"
SCRIPT_PATH = "Surf'n Safari v1.3.4/Surf'n Safari v1.3.4.vbs"
OLDER_SCRIPT_SHA256 = "db12b0663d81de837a42426f9837bda8a1a5803f1a165ffe5933badea1b62bfb"
OLDER_SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
VPM_LIBRARY_SHA256 = "66c329fa86e97d2f10a8036a9a6527be6a67ce59bb3591962aa1c8a9da101314"
RULE_SHEET_SHA256 = "0ababdf5ea67b83bd886009a2e161ced352bf91d3219eebcc8c42afa1c716273"
IPDB_CAPTURE = "20251124094945"
IPDB_PAGE_SHA256 = "4c172d59d28e8bc93466f99d9413dbfd26438b06b0e6b36b5d49e901a0aab844"
CARD_SHA256 = "4a52518b179bc545f3471d4739e1932301a2522073db9f391ec6b4549d20d7a9"
SETUP_CARD_SHA256 = "8fa10c5a8f33aec4bd5ebd37640e95472a923be602358589c9b3c5e2a4c273ed"
PHOTO_DIRECTORY = f"{MACHINE_ID}/photos"
PHOTO_MANIFEST_SHA256 = "96678ef66c06f9023d4b5b29f0f2662a855c23374d8eb0ea490abc3a5cc95d2f"
MACHINES_DIRECTORY = f"{MACHINE_ID}/photos-2026-12-25"
MACHINES_MANIFEST_SHA256 = "abb268c92916a3c77d1d4e9b961246a5def1b5cef976551f75e88bb3eb819ba6"
SCHEMATIC_FILENAME = "3703290_e11ff46e5cde.jpeg"
SCHEMATIC_SHA256 = "281fd06564eda776c5dd4bbacd73eb8987dbcccff0175ca58abeaa5f8bd911ba"
GALLERY_URI = "https://pinside.com/pinball/machine/surf-n-safari/gallery"
ACQUIRED_AT = "2026-12-24T00:00:00Z"
MACHINES_ACQUIRED_AT = "2026-12-25T00:00:00Z"

VPX_DIRECTORY = Path("gottlieb/surf-n-safari-1991")
TABLE_FILENAME = "Surf _n Safari (Gottlieb 1991).vpx"
TABLE_RELATIVE_PATH = VPX_DIRECTORY / "source" / TABLE_FILENAME
TABLE_SHA256 = "50a4b943c1e825743c9683ba69eca144f367eb2326edf894071c5d59458d5650"
TABLE_BYTES = 28205056
EMBEDDED_SCRIPT_SHA256 = "c8fa4adda409c6c505e7947fa08bdfc6593764fbbad931b6fa21acf87c37e4ef"
EXTRACTION_RELATIVE_PATH = VPX_DIRECTORY / "extracted-vpxtool"
EXTRACTION_MANIFEST_RELATIVE_PATH = VPX_DIRECTORY / "extracted-vpxtool.manifest.json"
EXTRACTION_FILE_COUNT = 1844
EXTRACTION_TOTAL_BYTES = 69592153
EXTRACTION_MANIFEST_SHA256 = "dfddeef123f25d3427f0a403de98f9b0ed54bc252233050792fe157b6224616e"

PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2162.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2162"
COVERAGE_MISSING = ["spatial_placement"]

# (left, right) in the driver's own FLIP_SWNO macro order (FLIP67).
FLIP_SWNO = (6, 7)
MATRIX_ADDRESSES = tuple(column * 10 + row for column in range(12) for row in range(8))

DRIVER_COMPATIBILITY = {
	"surfnsaf": (
		"identical",
		"The production driver, declared INITGAME1(surfnsaf, ALPHA, FLIP67, 3/*?*/, SNDBRD_GTS3, 4) in pinned "
		"src/wpc/gts3games.c lines 244-251. Its power-up screen reads SURF 'N SAFARI / 731 (3 BALLS) 69AC, and 731 is IPDB's "
		"model number. Every runtime probe here ran on it, and the known-working script loads it.",
	),
	"surfnsat": (
		"identical",
		"Surf 'n Safari (Tournament MOD), a 2022 modification of the game ROM by an unknown author (gts3games.c lines "
		"253-260: 'unknown so far who did the MOD'). It keeps surfnsaf's four sound ROMs, machine driver mGTS3BS and "
		"INITGAME1 parameters, so it runs on unchanged hardware. Its game ROM is not in the authorized library, so its rule "
		"changes are not described and no probe ran on it.",
	),
}

# --- Switches. ROM_SWITCH_NAMES is what the Switch Matrix Test displays while the host holds the address at 1.
ROM_SWITCH_NAMES = {
	0: "(L) COIN CHUTE 1", 1: "(R) COIN CHUTE 2", 2: "(C) COIN CHUTE 3", 3: "COIN CHUTE 4", 5: "OUTHOLE",
	6: "LEFT FLIPPER", 7: "RIGHT FLIPPER", 10: "LEFT POP BUMPER", 11: "RIGHT POP BUMPER", 12: "BOTTOM POP BUMPER",
	13: "LEFT KICK RUBBER", 14: "RIGHT KICK RUBBER", 15: "EB KICKING TARGET", 16: "CENTER DT 1", 17: "RIGHT DT 1",
	20: "SPINNER", 21: "TOP HOLE", 22: "ARCADE TARGET", 23: "LEFT OUT RO", 24: "RIGHT OUT RO", 25: "TROUGH",
	26: "CENTER DT 2", 27: "RIGHT DT 2", 30: "SHOOTER LANE", 31: "TOP RIGHT RO", 32: "MILLION TARGET",
	33: "LEFT RETURN RO", 34: "RIGHT RETURN RO", 35: "LEFT HOLE", 36: "CENTER DT 3", 37: "RIGHT DT 3",
	50: "LEFT RAPIDS OPTO", 51: "RIGHT RAPIDS OPTO", 52: "WHIRL LOOP OPTO",
}
# The test calls these positions only SWITCH <n>, n counting the matrix in eights. No machine has a switch for them.
SPARE_SWITCHES = {address: f"SWITCH {(address // 10) * 8 + address % 10}" for address in MATRIX_ADDRESSES if 40 <= address <= 77 and address not in ROM_SWITCH_NAMES}
SWITCH_LABELS = {
	0: "Left Coin Chute", 1: "Right Coin Chute", 2: "Center Coin Chute", 3: "Fourth Coin Chute", 4: "Start (Credit) Button",
	5: "Outhole", 6: "Left Flipper Button (Matrix Copy)", 7: "Right Flipper Button (Matrix Copy)", 10: "Left Pop Bumper",
	11: "Right Pop Bumper", 12: "Bottom Pop Bumper", 13: "Left Kicking Rubber (Slingshot)",
	14: "Right Kicking Rubber (Slingshot)", 15: "Souvenirs Kicking Target", 16: "Splash Drop Target 1 (Left)",
	17: "Snack Attack Drop Target 1 (Rear)", 20: "Boomerang Spinner", 21: "Plunge Hole (Top Hole)", 22: "Arcade Target",
	23: "Left Outlane Rollover", 24: "Right Outlane Rollover", 25: "Ball Trough (Three Balls Home)",
	26: "Splash Drop Target 2 (Center)", 27: "Snack Attack Drop Target 2 (Center)", 30: "Shooter Lane",
	31: "Top Right Rollover", 32: "Three Million Target", 33: "Left Return (Inlane) Rollover",
	34: "Right Return (Inlane) Rollover", 35: "Pipeline Hole (Left Hole)", 36: "Splash Drop Target 3 (Right)",
	37: "Snack Attack Drop Target 3 (Front)", 50: "Left Rapids Ramp Opto", 51: "Right Rapids Ramp Opto",
	52: "Whirlpool Loop Opto",
}
CABINET_SWITCH_ROLES = {0: "cabinet.coin", 1: "cabinet.coin", 2: "cabinet.coin", 3: "cabinet.coin", 4: "cabinet.start", 6: "cabinet.flipper", 7: "cabinet.flipper"}
SWITCH_RUNTIME = {
	0: "two pulses earned one credit (run gameplay), and in the Front Door Test it advanced counter 1 alone (run front-door)",
	1: "it advanced counter 2 alone in the Front Door Test (run front-door)",
	2: "it advanced counter 3 alone in the Front Door Test (run front-door)",
	3: "it advanced counter 4 alone in the Front Door Test (run front-door)",
	4: "with a credit it started the game: the ROM energized 32 and fired 8, 9 and 28 (run gameplay)",
	5: "the ROM fired OUTHOLE (29) for every ball held on it (runs gameplay, tilt and both multiball runs)",
	10: "pulses fired coil 1 and the flasher 15", 11: "pulses fired coil 2 and the flasher 15",
	12: "pulses fired coil 3 and the flasher 15", 13: "pulses fired coil 4", 14: "pulses fired coil 5", 15: "pulses fired coil 6",
	16: "with 26 and 36 also down the ROM fired the bank reset 8", 26: "with 16 and 36 also down the ROM fired the bank reset 8",
	36: "with 16 and 26 also down the ROM fired the bank reset 8", 17: "with 27 and 37 also down the ROM fired the bank reset 9",
	27: "with 17 and 37 also down the ROM fired the bank reset 9", 37: "with 17 and 27 also down the ROM fired the bank reset 9",
	20: "a pulse scored and flashed 16", 21: "a ball held on it drew a PLUNGE AWARD and then TOP HOLE (10)",
	22: "a pulse scored and fired no coil", 24: "a pulse drew EXIT AWARD and raised the relays 26 and 31",
	25: "the ROM served the next ball only after the host had closed it again",
	31: "a pulse scored nothing in run gameplay; in run multiball-plunge-missed the locked ball was released once a pop bumper hit followed it",
	32: "a pulse scored", 33: "a pulse scored", 34: "a pulse scored",
	35: "a ball held on it drew LEFT HOLE (7); with the lock lit the ROM kept it there and served another (runs multiball-plunge-made and -missed)",
	50: "a pulse flashed 16, 21 and 22", 51: "a pulse after one of 50 flashed 16, 24 and 25 and the backglass flashers 11-14",
	52: "a pulse flashed 17-20 and displayed WHIRLPOOL -",
}
SCRIPT_WRITERS = {
	4: "swStartButton = 4 (line 169)", 5: "bsTrough.InitSw 5, 0, 0, 25 names it the entry switch and Drain_Hit adds the ball (lines 213 and 639)",
	10: "Bumper1_Hit pulses it (line 631)", 11: "Bumper2_Hit pulses it (line 632)", 12: "Bumper3_Hit pulses it (line 633)",
	13: "LeftSlingshot_Slingshot pulses it (line 578)", 14: "RightSlingshot_Slingshot pulses it (line 604)",
	15: "sw15_Slingshot pulses it (line 672)", 16: "cdtBank sets it as sw16 drops (lines 239 and 679)",
	26: "cdtBank sets it as sw26 drops (lines 239 and 682)", 36: "cdtBank sets it as sw36 drops (lines 239 and 685)",
	17: "ddtBank sets it as sw17 drops (lines 245 and 688)", 27: "ddtBank sets it as sw27 drops (lines 245 and 691)",
	37: "ddtBank sets it as sw37 drops (lines 245 and 694)", 20: "sw20_Spin pulses it (line 636)",
	21: "bsUK.InitSaucer sw21, 21 holds it while the ball sits there (lines 223 and 640)", 22: "sw22_Hit pulses it (line 674)",
	23: "sw23_Hit and sw23_UnHit (lines 644-645)", 24: "sw24_Hit and sw24_UnHit (lines 646-647)",
	25: "bsTrough.InitSw gives it to the third trough position, with .Balls = 3 (lines 213 and 217)",
	30: "sw30_Hit and sw30_UnHit (lines 648-649)", 31: "sw31_Hit and sw31_UnHit (lines 650-651)",
	32: "sw32_Hit pulses it (line 668)", 33: "sw33_Hit and sw33_UnHit (lines 652-653)", 34: "sw34_Hit and sw34_UnHit (lines 654-655)",
	35: "bsLK.InitSaucer sw35, 35 holds it while the ball sits there (lines 231 and 641)",
	50: "sw50_Hit and sw50_UnHit (lines 658-659)", 51: "sw51_Hit and sw51_UnHit (lines 660-661)",
	52: "sw52 and sw52a, two triggers on opposite sides of the bowl, both write it (lines 662-665)",
}
SWITCH_OBJECTS = {
	5: ("outhole-switch",), 10: ("Bumper1",), 11: ("Bumper2",), 12: ("Bumper3",), 13: ("sling-left-rear", "sling-left-front"),
	14: ("sling-right-rear", "sling-right-front"), 15: ("target-15",), 16: ("sw16",), 26: ("sw26",), 36: ("sw36",), 17: ("sw17",), 27: ("sw27",), 37: ("sw37",),
	20: ("sw20",), 21: ("sw21",), 22: ("target-22",), 23: ("sw23",), 24: ("sw24",), 25: ("trough-switch",), 30: ("sw30",), 31: ("slot-31",),
	32: ("Psw32",), 33: ("sw33",), 34: ("sw34",), 35: ("sw35",), 50: ("sw50",), 51: ("sw51",), 52: ("sw52", "sw52a"),
}
# What the register measured for a placement that takes its position from it instead of from a table object.
MEASURED = {
	"outhole-switch": "the two screws of the leaf switch at the far end of the drain chute (the table's Drain is the hole the ball falls into)",
	"sling-left-rear": "the rear one of the two holes its contacts reach through behind the left rubber",
	"sling-left-front": "the front one of those holes",
	"sling-right-rear": "the rear one of the two holes its contacts reach through behind the right rubber",
	"sling-right-front": "the front one of those holes",
	"kicker-left": "the slot in which the kicker's arm moves, between the two contacts",
	"kicker-right": "the slot in which the kicker's arm moves, between the two contacts",
	"target-15": "the target, in its triangular opening",
	"target-22": "the target, in its slanted opening",
	"trough-switch": "the two screws of the L-shaped plate that holds the switch at the slanted trough slot's end",
	"slot-31": "the middle of the slot in which the switch's wire moves (the table's trigger lies up to 0.016 from it)",
	"bank-centre": "the middle of the slot in which the three targets stand",
	"bank-right": "the middle of the slot in which the three targets stand",
	"flash-rear": "the bulb of the socket that comes from the rear",
	"flash-side": "the open end of the socket that comes from the side, where its bulb begins",
	"release-opening": "the square cut-out in which the release coil works (the table's object is a ball position)",
	"coil-bay": "the bay of the L-shaped cut-out that holds the coil",
	"tall-left": "the foot of the left long socket",
	"tall-right": "the foot of the right long socket",
}
# The feet of the two long sockets are measured, but their bulbs reach about 0.04 further to the rear.
FOOT_ONLY = frozenset({"tall-left", "tall-right"})

# --- Solenoids. The Relay+Solenoid Test numbers its drivers from 0; the public address is one higher.
ROM_COIL_NAMES = {
	1: "LEFT POP BUMPER", 2: "RIGHT POP BUMPER", 3: "BOTTOM POP BUMPER", 4: "LEFT KICK RUBBER", 5: "RIGHT KICK RUBBER",
	6: "KICKING TARGET", 7: "LEFT HOLE", 8: "CENTER DT RESET", 9: "RIGHT DT RESET", 10: "TOP HOLE", 11: "BACKGLASS 67 1",
	12: "BACKGLASS 67 2", 13: "BACKGLASS 67 3", 14: "BACKGLASS 67 4", 15: "POP BUMPER 67", 16: "UNDER RAMP 67",
	17: "WHIRLPOOL 67 1", 18: "WHIRLPOOL 67 2", 19: "WHIRLPOOL 67 3", 20: "WHIRLPOOL 67 4", 21: "LEFT DOME 67 1",
	22: "LEFT DOME 67 2", 23: "SPINNER 67 250K", 24: "ARCADE TARGET 67", 25: "RIGHT DOME 67", 26: "A RELAY GI LAMPS",
	27: "COIN MET/TIX COIL", 28: "BALL RELEASE", 29: "OUTHOLE", 30: "KNOCKER", 31: "T RELAY GI LAMPS", 32: "Q RELAY FLIPPERS",
}
SOLENOID_LABELS = {
	1: "Left Pop Bumper Coil", 2: "Right Pop Bumper Coil", 3: "Bottom Pop Bumper Coil", 4: "Left Kicking Rubber Coil",
	5: "Right Kicking Rubber Coil", 6: "Souvenirs Kicking Target Coil", 7: "Pipeline Hole Up-Kicker", 8: "Splash Drop Bank Reset",
	9: "Snack Attack Drop Bank Reset", 10: "Plunge Hole Up-Kicker", 11: "Backglass Flasher 1", 12: "Backglass Flasher 2",
	13: "Backglass Flasher 3", 14: "Backglass Flasher 4", 15: "Pop Bumper Flasher", 16: "Under Ramp Flasher",
	17: "Whirlpool Dome Flasher 1", 18: "Whirlpool Dome Flasher 2", 19: "Whirlpool Dome Flasher 3", 20: "Whirlpool Dome Flasher 4",
	21: "Left Ramp Dome Flasher", 22: "Rear Left Dome Flasher", 23: "Spinner 250K Flasher", 24: "Arcade Target Flasher",
	25: "Right Ramp Dome Flasher", 26: "A Relay (Lightbox Illumination)", 27: "Coin Meter / Ticket Coil", 28: "Ball Release",
	29: "Outhole Kicker", 30: "Knocker", 31: "T Relay (Playfield General Illumination)", 32: "Q Relay (Flipper Enable)",
}
FLASHER_SOLENOIDS = frozenset(range(11, 26))
SOLENOID_KIND = {26: "relay", 31: "relay", 32: "relay"}
SOLENOID_CALLBACKS = {
	7: "bsLKBallRelease (line 719), which ejects the ball from sw35", 8: "dtcbank (line 720), which raises sw16, sw26 and sw36",
	9: "dtdbank (line 721), which raises sw17, sw27 and sw37", 10: "bsCKBallRelease (line 722), which ejects the ball from sw21",
	11: "its lamp 131 (line 723)", 12: "its lamp 132 (line 724)", 13: "its lamp 133 (line 725)", 14: "its lamp 134 (line 726)",
	15: "its lamp 125, the light l125 (lines 727 and 999)", 16: "its lamp 150, the lights fur1 and fur2 (lines 728 and 1037-1038)",
	17: "its lamp 197 (line 729)", 18: "its lamp 198 (line 730)", 19: "its lamp 199 (line 731)", 20: "its lamp 190 (line 732)",
	21: "its lamp 171 (line 733)", 22: "its lamp 172 (line 734)", 23: "its lamp 122, the light l122 (lines 735 and 998)",
	24: "its lamp 151, the light f151 (lines 736 and 1041)", 25: "its lamp 175 (line 737)",
	26: "Lightbox (line 738), which turns the lightbox illumination off while 26 is on (lines 827-831)",
	28: "bsTroughSolOut (line 739)", 29: "bsTrough.SolIn (line 740)", 30: "KnockerSound (line 741), a sound only",
	31: "GIRelay (line 742), which turns every G.I. light off while 31 is on (lines 808-812)",
	32: "SolRun (line 743), which enables play",
}
SOLENOID_RUNTIME = {
	1: "answered the pop bumper switch 10", 2: "answered the pop bumper switch 11", 3: "answered the pop bumper switch 12",
	4: "answered the kick rubber switch 13", 5: "answered the kick rubber switch 14", 6: "answered the kicking target switch 15",
	7: "ejected a ball held on 35 (run gameplay), and released the locked ball when multiball began or the skill shot was missed (runs multiball-plunge-made and -missed)",
	8: "rose at Start and once 16, 26 and 36 were all down", 9: "rose at Start and once 17, 27 and 37 were all down",
	10: "ejected a ball held on 21", 15: "flashed with each pop bumper", 16: "flashed with the spinner and both ramp optos",
	21: "flashed with the left ramp opto 50", 22: "flashed with the left ramp opto 50", 24: "flashed with the right ramp opto 51",
	25: "flashed with the right ramp opto 51", 23: "flashed when a ball was locked (runs multiball-plunge-made and -missed)",
	26: "rose with 31 for the outlane's EXIT AWARD", 28: "served each ball", 29: "kicked every drained ball",
	31: "rose with 26 for the outlane's EXIT AWARD, and on the third tilt pulse until the next ball was served (run tilt)",
	32: "was energized with each ball served and dropped on the tilt (run tilt)",
	**{address: "flashed with the right ramp opto 51 and in attract mode" for address in range(11, 15)},
	**{address: "flashed with the whirlpool opto 52" for address in range(17, 21)},
}
CABINET_SOLENOIDS = {
	26: "relay in the cabinet or backbox", 27: "cabinet (optional coin meter or ticket dispenser)", 30: "cabinet",
	32: "relay in the cabinet or backbox", **{address: "backbox, behind the backglass" for address in range(11, 15)},
}
SOLENOID_OBJECTS = {
	1: ("Bumper1",), 2: ("Bumper2",), 3: ("Bumper3",), 4: ("kicker-left",), 5: ("kicker-right",), 6: ("target-15",),
	7: ("sw35",), 8: ("bank-centre",), 9: ("bank-right",), 10: ("sw21",), 15: ("flash-rear", "flash-side"), 16: ("fur1", "fur2"), 17: ("Flasher24B6",),
	18: ("Flasher24B4",), 19: ("Flasher24B3",), 20: ("Flasher24B5",), 21: ("Flasher24B2",), 22: ("Flasher24B7",),
	23: ("l122",), 24: ("f151",), 25: ("Flasher24B1",), 28: ("release-opening",), 29: ("coil-bay",),
}
SOLENOID_PROJECTED = {23: "the centre of the 250K insert that its bulb lights from beside it"}
# The manual's Playboard Schematic Diagram: (name, driver pin, drive wire, supply wire at the load, coil or relay part, volts).
SCHEMATIC = {
	1: ("LEFT POP BUMPER", "A3J5-1", "200", "011", "16570", 48), 2: ("RIGHT POP BUMPER", "A3J5-2", "211", "022", "16570", 48),
	3: ("BOTTOM POP BUMPER", "A3J5-3", "222", "033", "16570", 48), 4: ("LEFT KICKING RUBBER", "A3J5-4", "233", "044", "5195", 48),
	5: ("RIGHT KICKING RUBBER", "A3J5-5", "244", "055", "5195", 48), 6: ("KICKING TARGET", "A3J5-6", "255", "066", "5195", 48),
	7: ("LEFT UPKICKER", "A3J5-7", "266", "888", "16570", 48), 8: ("CENTER 3 BANK RESET", "A3J5-8", "277", "188", "26926", 48),
	9: ("RIGHT 3 BANK RESET", "A3J5-18", "300", "188", "26926", 48), 10: ("TOP UPKICKER", "A3J5-17", "311", "888", "16570", 48),
	11: ("LIGHTBOX INSERT #1", "A3J5-16", "322", "622", None, 20), 12: ("LIGHTBOX INSERT #2", "A3J5-15", "333", "633", None, 20),
	13: ("LIGHTBOX INSERT #3", "A3J5-14", "344", "644", None, 20), 14: ("LIGHTBOX INSERT #4", "A3J5-13", "355", "655", None, 20),
	15: ("POP BUMPERS", "A3J5-12", "366", "666", None, 20), 16: ("UNDER RAPIDS RAMP", "A3J5-11", "377", "677", None, 20),
	17: ("#1 WHIRLPOOL DOME", "A3J6-17", "100", "800", None, 20), 18: ("#2 WHIRLPOOL DOME", "A3J6-16", "111", "811", None, 20),
	19: ("#3 WHIRLPOOL DOME", "A3J6-15", "122", "822", None, 20), 20: ("#4 WHIRLPOOL DOME", "A3J6-14", "133", "833", None, 20),
	21: ("#1 L. RAPIDS DOME", "A3J6-13", "144", "844", None, 20), 22: ("#2 L. RAPIDS DOME", "A3J6-12", "155", "855", None, 20),
	23: ("SPINNER \"250,000\"", "A3J6-11", "166", "866", None, 20), 24: ("ARCADE TARGET", "A3J6-10", "177", "877", None, 20),
	25: ("R. RAPIDS DOME", "A3J6-1", "500", "600", None, 20), 26: ("LB INSERT ILLUM RELAY (A)", "A3J6-2", "511", "588", "16890", 20),
	27: ("TKT/COIN MTR", "A3J6-3", "522", None, None, None), 28: ("BALL RELEASE", "A3J6-4", "533", "077", "26451", 48),
	29: ("OUTHOLE", "A3J6-5", "544", "077", "26451", 48), 30: ("KNOCKER", "A3J6-6", "555", None, None, None),
	31: ("TILT RELAY (T)", "A3J6-7", "566", "588", "16890", 20), 32: ("GAME OVER RELAY (Q)", "A3J6-8", "577", "588", "16890", 20),
}
FLASHER_BULBS = {address: 2 if address <= 16 else 1 for address in range(11, 26)}
FUSES = {
	1: "F15 'LEFT POP BUMPER'", 2: "F16 'RIGHT POP BUMPER'", 3: "F17 'BOTTOM POP BUMPER'", 4: "F18 'KICKING RUBBER'",
	5: "F19 'KICKING RUBBER'", 6: "F20 'KICKING TARGET'", 7: "F23 'UPKICKERS'", 8: "F22 'TARGET BANK RESET'",
	9: "F22 'TARGET BANK RESET'", 10: "F23 'UPKICKERS'", 28: "F21 'BALL RELEASE / OUTHOLE'", 29: "F21 'BALL RELEASE / OUTHOLE'",
}
GI_BOARD_LIGHTS = tuple(f"Bulb{index}" for index in range(1, 15))
GI_REAR_LIGHTS = tuple(f"BulbTop{index}" for index in range(1, 15))
GI_LONG_SOCKETS = ("tall-left", "tall-right")

# --- Lamps, named by the Lamp Matrix Test.
GRID = {7: "PIPELINE", 8: "RAPIDS", 9: "BOOMERANG", 10: "SPLASH", 11: "WHIRLPOOL"}
GRID_ROWS = ("Exit Row", "Arcade Row", "Lock Row", "Souvenirs Row", "Super Score Row")
ROM_LAMP_NAMES = {
	0: "SHOOT AGAIN", 1: "EVERYTHING DOUBLE", 2: "SPECIAL", 3: "EXTRA SPECIAL", 4: "RIGHT SPOT SLIDE", 5: "LEFT EXIT",
	6: "RIGHT EXIT", 7: "BIRD", 10: '"1"', 11: '"2"', 12: "EXTRA BALL", 13: "100,000", 14: "200,000", 15: "300,000",
	16: "SUPER", 17: "LION", 20: "PIPELINE", 21: "ADVANCE DOUBLE", 22: "LEFT LOCK", 23: "RAPIDS", 24: "RECYCLE SHOT",
	25: "MILLION", 26: "CENTER DT 500K", 27: "SPLASH", 30: "WHIRLPOOL", 31: "ADVANCE ARCADE", 32: "BOOMERANG",
	33: "LEFT SPOT SLIDE", 34: "RIGHT DT 1", 35: "RIGHT DT 2", 36: "RIGHT DT 3", 37: "MONKEY", 40: "SPINNER 50,000",
	41: "SPINNER 50,000", 42: "LEFT BILL ILUM 1", 43: "LEFT BILL ILUM 2", 44: "GO FOR THE RECORD", 45: "SPECIAL",
	46: "LIGHT MILLION", 47: "JACKPOT", 50: "RIGHT BILL ILUM 1", 51: "RIGHT BILL ILUM 2", 52: "50,000", 53: "100,000",
	54: "200,000", 55: "1 MILLION", 56: "PLUNGE LOCK", 57: "PLUNGE RANDOM", 60: '"D" 1', 61: '"O" 1', 62: '"U" 1',
	63: '"B" 1', 64: '"L" 1', 65: '"E"', 66: "RODNEY'S NOSE", 67: "ELEPHANT", 77: '"D" 2', 87: '"O" 2', 97: '"U" 2',
	107: '"B" 2', 117: '"L" 2',
	**{column * 10 + row: f"{name} {row + 1}" for column, name in GRID.items() for row in range(5)},
	**{column * 10 + 5 + half: f"AWARD {half + 1}" for column in GRID for half in range(2)},
}
LAMP_LABELS = {
	0: "Shoot Again", 1: "Double Everything", 2: "Special (Bonus Grid)", 3: "Extra Special (Bonus Grid)",
	4: "Right Advance Random Slide", 5: "Left Exit Award", 6: "Right Exit Award", 7: "Rapids Bird (Toucan)", 10: "Souvenirs 1",
	11: "Souvenirs 2", 12: "Souvenirs Extra Ball", 13: "Arcade 100K", 14: "Arcade 200K", 15: "Arcade 300K",
	16: "Arcade Super Score", 17: "Arcade Lion", 20: "Pipeline Arrow", 21: "Pipeline Advance Double", 22: "Pipeline Lock",
	23: "Rapids Arrow", 24: "Rapids Recycle Shot", 25: "Three Million Target Insert", 26: "Splash Drop Targets 500K", 27: "Splash Arrow",
	30: "Whirlpool Arrow", 31: "Advance Arcade", 32: "Boomerang Arrow", 33: "Left Advance Random Slide",
	34: "Snack Attack Target 1 (5K)", 35: "Snack Attack Target 2 (50K)", 36: "Snack Attack Target 3 (500K)", 37: "Whirlpool Monkey",
	40: "Boomerang Spinner 50K (Front)", 41: "Boomerang Spinner 50K (Rear)", 42: "Rapids Sign Illumination 1",
	43: "Rapids Sign Illumination 2", 44: "Rapids Sign Go For Record", 45: "Rapids Sign Special",
	46: "Rapids Sign Million Whirlpool", 47: "Rapids Sign Jackpot", 50: "Whirlpool Sign Illumination 1",
	51: "Whirlpool Sign Illumination 2", 52: "Whirlpool Sign 50K", 53: "Whirlpool Sign 100K", 54: "Whirlpool Sign 200K",
	55: "Whirlpool Sign Million", 56: "Plunge Sign Lock", 57: "Plunge Sign Random Award", 66: "Rodney's Nose",
	67: "Boomerang Elephant",
	**{address: f"Backglass {ROM_LAMP_NAMES[address].replace(chr(34), '')}" for address in (60, 61, 62, 63, 64, 65, 77, 87, 97, 107, 117)},
	**{column * 10 + row: f"{name.title()} Column {row + 1} ({GRID_ROWS[row]})" for column, name in GRID.items() for row in range(5)},
	**{column * 10 + 5 + half: f"{name.title()} Column Award {half + 1}" for column, name in GRID.items() for half in range(2)},
}
BACKGLASS_LAMPS = frozenset({60, 61, 62, 63, 64, 65, 77, 87, 97, 107, 117})
# gts3.c lines 587-592 type these, by index, as strobed LEDs.
LED_LAMPS = frozenset({44, 45, 46, 47, 52, 53, 54, 55, 67})
LAMP_OBJECTS = {
	42: ("BulbTop15",), 43: ("BulbTop16",), 50: ("BulbTop18",), 51: ("BulbTop17",), 56: ("Bulb56",), 57: ("Bulb57",), 66: ("LedS", "LedD"),
	**{address: (f"l{address}",) for address in ROM_LAMP_NAMES if address not in BACKGLASS_LAMPS and not 42 <= address <= 57 and address != 66},
}
# The retained table draws these only as glow sprites, which mark no bulb. They are listed in the report, not placed.
SIGN_LAMPS = (44, 45, 46, 47, 52, 53, 54, 55)
INSERT_LAMPS = tuple(sorted(address for address, names in LAMP_OBJECTS.items() if names == (f"l{address}",)))
# The retained v1.0.0 script lights only a glow sprite in front of each of these bulbs and domes; the v1.3.4 script also drives
# the bulb or dome itself. Table object: (sprite, v1.3.4 object, v1.3.4 line). The object is the one nearest the sprite.
VERSION_MATCH = {
	"BulbTop15": ("f42", "BulbTop42", 1002), "BulbTop16": ("f43", "BulbTop43", 1005), "BulbTop18": ("f50", "BulbTop50", 1016),
	"BulbTop17": ("f51", "BulbTop51", 1018), "Bulb56": ("f56", "Bulb56", 1029), "Bulb57": ("f57", "Bulb57", 1032),
	"LedS": ("f66", "Led66", 1035), "LedD": ("f66a", "Led66a", 1036), "Flasher24B2": ("f171", "Flasher24B171", 1113),
	"Flasher24B7": ("f172", "Flasher24B172", 1117), "Flasher24B1": ("f175", "Flasher24B175", 1121), "Flasher24B5": ("f190", "Flasher24B190", 1124),
	"Flasher24B6": ("f197", "Flasher24B197", 1127), "Flasher24B4": ("f198", "Flasher24B198", 1130), "Flasher24B3": ("f199", "Flasher24B199", 1133),
}
# These bulbs lie on their side, so the stored point is the base in its socket and the glass stands up to 27 table units in front.
SIDEWAYS_BULBS = frozenset({*(f"BulbTop{index}" for index in range(1, 19)), "LedS", "LedD"})
INSERT_PROJECTION = "the centre of the insert its light l<n> covers, or the round end of a long insert that two lamps share, not the bulb's socket below it"

TABLE_OBJECTS: dict[str, dict[str, Any]] = load_json(TABLE_OBJECTS_PATH)["objects"]


def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def norm(name: str) -> tuple[float, float]:
	item = TABLE_OBJECTS[name]
	return round(item["x"] / PLAYFIELD_WIDTH, 6), round(item["y"] / PLAYFIELD_HEIGHT, 6)


REGISTER = playfield_register.evaluate(load_json(REGISTER_PATH), {name: norm(name) for name in TABLE_OBJECTS})


def settled(name: str) -> bool:
	"""Another picture confirms the part, and either controls surround it on both or the register's terms for a point beyond them hold."""
	entry = REGISTER["positions"].get(name)
	return entry is not None and (entry["enclosed"] or "extrapolation" in entry) and any("page" in check for check in entry["checks"])


def confirmed(name: str) -> bool:
	"""The part is settled, and the table object of that name, if there is one, is at it."""
	return settled(name) and (name in MEASURED or any(check.get("object") == name for check in REGISTER["positions"][name]["checks"]))


def position(name: str) -> tuple[float, float]:
	if name in MEASURED:
		return REGISTER["positions"][name]["x"], REGISTER["positions"][name]["y"]
	return norm(name)


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest", "version": 1,
		"files": [{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)} for path in paths],
	}


def verify_retained_table(source_root: Path) -> None:
	"""Re-derive every table object from the retained table; raise on any difference."""
	table = source_root / TABLE_RELATIVE_PATH
	if not table.is_file() or table.stat().st_size != TABLE_BYTES or _file_sha256(table) != TABLE_SHA256:
		raise RuntimeError(f"{TITLE} retained table is missing or not the pinned one: {table}")
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file() or _file_sha256(manifest_path) != EXTRACTION_MANIFEST_SHA256:
		raise RuntimeError(f"{TITLE} retained extraction manifest is missing or not the pinned one: {manifest_path}")
	extraction = source_root / EXTRACTION_RELATIVE_PATH
	manifest = load_json(manifest_path)
	if canonical_bytes(manifest) != canonical_bytes(build_extraction_manifest(extraction)):
		raise RuntimeError(f"{TITLE} retained extraction does not match its manifest")
	if len(manifest["files"]) != EXTRACTION_FILE_COUNT or sum(item["size"] for item in manifest["files"]) != EXTRACTION_TOTAL_BYTES:
		raise RuntimeError(f"{TITLE} retained extraction file count or byte total is not the pinned one")
	if _file_sha256(extraction / "script.vbs") != EMBEDDED_SCRIPT_SHA256:
		raise RuntimeError(f"{TITLE} retained table's embedded script is not the pinned one")
	gamedata = load_json(extraction / "gamedata.json")
	if (gamedata["left"], gamedata["top"], gamedata["right"], gamedata["bottom"]) != (0.0, 0.0, PLAYFIELD_WIDTH, PLAYFIELD_HEIGHT):
		raise RuntimeError(f"{TITLE} retained table bounds do not match the normalization")
	for name, expected in TABLE_OBJECTS.items():
		kind = expected["kind"]
		item = load_json(extraction / "gameitems" / f"{kind}.{name}.json")[kind]
		if kind == "Flasher":
			point = (item["pos_x"], item["pos_y"])
		else:
			stored = item["position"] if kind in ("Primitive", "HitTarget") else item["center"]
			point = (stored["x"], stored["y"])
		if point != (expected["x"], expected["y"]):
			raise RuntimeError(f"{TITLE} table object {name} does not match the retained {kind}")
		if kind == "Light" and item["show_bulb_mesh"] != (not re.fullmatch(r"l\d+", name)):
			raise RuntimeError(f"{TITLE} light {name} does not show the bulb mesh its placement rests on")


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold().replace("'", "")).strip("-")


def shown(address: int) -> str:
	"""How the service tests print an address: 00-97, then A0-A7 and B0-B7 for 100-117."""
	return f"{address:02d}" if address < 100 else ("A" if address < 110 else "B") + str(address % 10)


def provenance(*source_refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(source_refs))}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*source_refs)}


TABLE_REFS = (VPX_TABLE_SOURCE, VPX_EXTRACTION_SOURCE)


def located(identifier: str, role: str, names: tuple[str, ...]) -> dict[str, Any]:
	placements = []
	for index, name in enumerate(names, start=1):
		x, y = position(name)
		refs = (*(() if name in MEASURED else TABLE_REFS), *((SCRIPT_SOURCE,) if name in VERSION_MATCH or name in GI_REAR_LIGHTS else ()), *((REGISTER_SOURCE,) if name in MEASURED or confirmed(name) else ()))
		placements.append({
			"id": f"{identifier}.{role}" + (f".{index}" if len(names) > 1 else ""), "role": role, "space": "playfield", "x": x, "y": y,
			"provenance": provenance(*refs, status="validated" if confirmed(name) and name not in FOOT_ONLY else "observed"),
		})
	return {"status": "validated" if all(item["provenance"]["status"] == "validated" for item in placements) else "observed", "placements": placements}


def version_note(names: tuple[str, ...]) -> str:
	"""How the retained table's bulb or dome was matched to the object the known-working script drives."""
	matched = [(name, *VERSION_MATCH[name]) for name in names if name in VERSION_MATCH]
	if not matched:
		return ""
	return " The retained v1.0.0 script lights only a sprite; the bulb or dome is the one nearest it, matched to the object v1.3.4 drives: " + "; ".join(
		f"{name}, sprite {sprite}, v1.3.4 {later} (line {line})" for name, sprite, later, line in matched
	) + "." + (" The point is the bulb's base, not its glass." if SIDEWAYS_BULBS & set(names) else "")


def placement_note(names: tuple[str, ...]) -> str:
	return _placement_note(names) + version_note(names)


def extrapolation_note(name: str) -> str:
	"""The figures the placement rules ask for where a position lies beyond a photograph's controls."""
	figures = REGISTER["positions"][name].get("extrapolation")
	if figures is None:
		return ""
	pages = "; ".join(
		f"{page}: {item['beyond_hull']} beyond its controls, " + (f"{item['held_out']} controls held out over {item['hold_out_distance']}, worst error {item['worst_held_out_error']}" if "held_out" in item else f"which surround it, largest left-out error {item['leave_one_out_max']}")
		for page, item in figures["pages"].items()
	)
	return f" It lies beyond the controls of the photographs that settle it ({pages}); the two differ by {figures['disagreement']}."


def _placement_note(names: tuple[str, ...]) -> str:
	if all(name in MEASURED for name in names):
		notes = []
		for name in names:
			offsets = [check["offset"] for check in REGISTER["positions"][name]["checks"]]
			notes.append(f" Measured on photographs (photo register, {name}): {MEASURED[name]}; the other pictures show it within {max(offsets)}." + extrapolation_note(name))
		return "".join(notes)
	labels = " and ".join(f"{TABLE_OBJECTS[name]['kind']} {name}" for name in names)
	note = f" Placed at the retained table's {labels}"
	if all(confirmed(name) for name in names):
		return note + ", which photographs confirm (photo register)." + "".join(map(extrapolation_note, names))
	return note + "."


def _excerpt(identifier: str, locator: str, filename: str, transcribed_by: str, method: str = "manual") -> dict[str, Any]:
	path = EXCERPT_DIRECTORY / filename
	return {
		"id": f"excerpt.surf-n-safari.{identifier}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path),
		"method": method, "transcribed_by": transcribed_by, "reviewed": True,
	}


def source_records() -> list[dict[str, Any]]:
	photo_rights = "The photographers retain copyright; the images are kept outside the repository"
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned PinmameGetGames catalog records for surfnsaf and its clone surfnsat",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/gts3games.c lines 7 (ALPHA = GTS3_dispAlpha), 11 (FLIP67 = FLIP_SWNO(6,7)), 26-29 (two 20-digit CORE_SEG16 "
				"rows starting at digits 0 and 20), 49-54 (INITGAME1 with GTS31_INPUT_PORTS_START) and 244-260 (the surfnsaf and "
				"surfnsat blocks); src/wpc/gts3.h lines 35-47 GTS31_COMPORTS (COIN2, COIN1, COIN3, COIN4 and START1 on bits "
				"0x0001-0x0010, so public 0-4), 108-111 (test -8, tilt -7, slam -6, printer -5) and 204 (mGTS3BS = gts3_1bs); "
				"src/wpc/gts3.c line 66 xvia_0_a_r (the matrix returns read as ~core_getSwCol), 78-88 alpha_u4_pb_r (alpha "
				"generation 2: the test switch on PB3 and tilt on PB4, not inverted), 467 (core_updateSw with solenoid 32 as the "
				"flipper enable), 470-491 (SWITCH_UPDATE: slam drives VIA U4 CA1), 493-504 (gts3_sw2m/gts3_m2sw), 507-533 (nGI = 0, "
				"the two G.I. relays are solenoid outputs; outputs 26, 31 and 32 are the 'A' relay for the lightbox, the 'T' relay "
				"for the G.I. and 'Q', GameOn), 587-592 (the surfnsa block: outputs 11-25 typed as #89 'Playfield & Backbox "
				"flashers', lamps 44-47 and 52-55 as strobed-LED billboards and lamp 67 as 'Monster Nostrils'), 614-617 (alpha "
				"generation 2) and 1035-1044 and 1077 (aux1_r, the printer status); src/wpc/core.c line 1796 (flipSwCol 15 for "
				"GEN_GTS3) and core_updateSw (the FLIP_SWNO copy and synthetic 45-48). None of these files carries the "
				"'// license:BSD-3-Clause' first line, so they stay under the inherited old MAME licence"
			),
			"license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts3.json", "revision": "repository",
			"locator": "Gottlieb System 3 decimal switch and lamp numbering, cabinet test inputs -8 to -5, the cabinet port, the 140-147 flipper column, solenoids 1-32 and synthetic 45-48",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": IDENTITY_SOURCE, "kind": "human_review",
			"uri": f"https://web.archive.org/web/{IPDB_CAPTURE}id_/https://www.ipdb.org/machine.cgi?id=2461",
			"revision": f"Wayback capture {IPDB_CAPTURE}", "sha256": IPDB_PAGE_SHA256, "acquired_at": ACQUIRED_AT,
			"locator": (
				"IPDB machine 2461 'Surf 'n Safari' (Premier Technology, trade name Gottlieb, November 1991, model 731, System 3, 2,006 "
				f"units), retained as review-artifacts/{PHOTO_DIRECTORY}/ipdb-2461/machine-page.html. The title, manufacturer, MPU and "
				"model number, which the ROM's power-up screen prints, match the machine being curated. It lists no manual"
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"excerpts": [_excerpt("ipdb-page", f"IPDB machine 2461 page, Wayback capture {IPDB_CAPTURE}", "ipdb-page.md", "curator, read from the retained HTML")],
		},
		{
			"id": CARD_SOURCE, "kind": "manual", "uri": "https://www.ipdb.org/images/2461/image-16.jpg", "sha256": CARD_SHA256,
			"acquired_at": ACQUIRED_AT, "original_filename": "image-16.jpg",
			"locator": f"Photograph of the factory's French instruction card 28593 (3 balls), IPDB machine 2461 image 16, retained as review-artifacts/{PHOTO_DIRECTORY}/ipdb-2461/image-16.jpg. A player's card, not a service document",
			"license": "NOASSERTION", "attribution": "Premier Technology (card); Jean-Pierre Renault (photograph); Internet Pinball Database", "rights": photo_rights,
			"excerpts": [_excerpt("french-instruction-card", "The whole card", "french-instruction-card.md", "curator, read from the photograph")],
		},
		{
			"id": SETUP_CARD_SOURCE, "kind": "manual", "uri": GALLERY_URI, "sha256": SETUP_CARD_SHA256, "acquired_at": ACQUIRED_AT,
			"original_filename": "470_84b2e294be17.jpg",
			"locator": f"Scan of the factory setup card 28595, retained as review-artifacts/{PHOTO_DIRECTORY}/pinside-gallery/470_84b2e294be17.jpg: the three-ball instruction and an unlabelled plan drawing of the assembled playfield. No coordinate is taken from the drawing",
			"license": "NOASSERTION", "attribution": "Premier Technology (card); a Pinside gallery contributor (scan)", "rights": photo_rights,
			"excerpts": [_excerpt("setup-card", "The whole card", "setup-card.md", "curator, read from the scan")],
		},
		{
			"id": RULE_SHEET_SOURCE, "kind": "human_review", "uri": "http://www.nic.funet.fi/pub/doc/games/pinball/Rules/surfnsafari",
			"sha256": RULE_SHEET_SHA256, "acquired_at": ACQUIRED_AT, "original_filename": "surfnsafari",
			"locator": f"The MJK Guide to Surf 'N Safari, updated 29 June 1993, retained as manuals/by-machine/{MACHINE_ID}/rules/surfnsafari.txt. A player's description of the playfield and rules, not a service document",
			"license": "NOASSERTION", "attribution": "Martin Keates", "rights": "\"as public domain as it can be\" (the author)",
			"excerpts": [_excerpt("rule-sheet", "The playfield section through the end-of-ball bonus", "rule-sheet.md", "curator, copied from the retained text")],
		},
		{
			"id": SCHEMATIC_SOURCE, "kind": "manual", "uri": "https://pinside.com/pinball/forum/topic/surf-n-safari-vertical-up-kicker-problem",
			"sha256": SCHEMATIC_SHA256, "acquired_at": MACHINES_ACQUIRED_AT, "original_filename": SCHEMATIC_FILENAME,
			"locator": f"The printed service manual, pages 49-50: Playboard Schematic Diagram 28139, 09-06-91, for #731. An owner's photograph (post 3703290), retained as review-artifacts/{MACHINES_DIRECTORY}/{SCHEMATIC_FILENAME}. Of the rest of the manual only one page on the self-tests was seen, so it gives no switch or lamp matrix wiring",
			"license": "NOASSERTION", "attribution": "Premier Technology (manual); a Pinside contributor (photograph)", "rights": photo_rights,
			"excerpts": [_excerpt("playboard-schematic", "The whole sheet", "playboard-schematic.md", "curator, read from the photograph")],
		},
		{
			"id": MACHINES_SOURCE, "kind": "human_review", "uri": f"external:pinmame-review-artifacts/{MACHINES_DIRECTORY}/manifest.json",
			"sha256": MACHINES_MANIFEST_SHA256, "acquired_at": MACHINES_ACQUIRED_AT,
			"locator": (
				"Photographs of three more machines from Pinside for-sale topics (ads 59675, 79431 and 166195): undersides, a stripped "
				"playfield from above and the back of a coin door; and four forum topics in which owners describe the optos, the trough "
				"switch and an up-kicker coil. The manifest lists each file and sources.json its address and time"
			),
			"license": "NOASSERTION", "attribution": "Pinside contributors", "rights": photo_rights,
			"excerpts": [_excerpt("undersides", "Switches, lamp sockets, coin door and the owners' reports", "undersides.md", "curator, read from the photographs and topics")],
		},
		{
			"id": UNDERSIDE_SOURCE, "kind": "human_review", "uri": GALLERY_URI, "acquired_at": ACQUIRED_AT,
			"locator": f"Three photographs of a stripped playfield's underside (470_4ded5bc78bab.jpg, 470_9b9f63f29d7e.jpg and 470_4c1163fea2c8.jpg under review-artifacts/{PHOTO_DIRECTORY}/pinside-gallery/): the factory's printed fuse list F15-F23 and the coil part numbers beside their positions",
			"license": "NOASSERTION", "attribution": "Pinside gallery contributors", "rights": photo_rights,
			"excerpts": [_excerpt("underside-legends", "The printed fuse list and coil part numbers", "underside-legends.md", "curator, read from the photographs")],
		},
		{
			"id": PHOTO_SOURCE, "kind": "human_review", "uri": f"external:pinmame-review-artifacts/{PHOTO_DIRECTORY}/manifest.json",
			"sha256": PHOTO_MANIFEST_SHA256, "acquired_at": ACQUIRED_AT,
			"locator": (
				"The retained photographs of real machines, listed by path, size and SHA-256 in this manifest: IPDB machine 2461's images, "
				"Pinside's Surf 'n Safari gallery, and the photographs of two restoration topics, "
				"https://pinside.com/pinball/forum/topic/surf-n-safari-my-first-restoration-1 and "
				"https://pinside.com/pinball/forum/topic/which-rubbers-leds-and-other-miscellaneous-parts-for-surf-n-safari. The excerpt "
				"says what the cited ones show; no coordinate comes from them"
			),
			"license": "NOASSERTION", "attribution": "Mark Squires, Jasper van Eeden and Jean-Pierre Renault through the Internet Pinball Database; Pinside contributors", "rights": photo_rights,
			"excerpts": [_excerpt("owner-photographs", "The cited photographs, described", "owner-photographs.md", "curator, described from the retained photographs")],
		},
		{
			"id": REGISTER_SOURCE, "kind": "human_review", "uri": f"internal:{REGISTER_PATH.relative_to(ROOT).as_posix()}", "revision": "repository",
			"sha256": _file_sha256(REGISTER_PATH),
			"locator": (
				"Pixel reads on 13 photographs of a bare board and of the machines of Pinside ads 59675 and 166195, each fitted to the "
				"table by a homography on named controls, and on the retained table's own drawing of the bare playfield, which that table "
				"maps edge to edge; evaluated by tools/playfield_register.py. Each position is read on one picture and checked on another, "
				"and against its table object if it has one, with every control at the part held out"
			),
			"license": "NOASSERTION", "attribution": "Independent readers of the retained photographs; Kiwi (the drawing)",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH.relative_to(ROOT).as_posix()}",
			"revision": PINMAME_REVISION, "sha256": _file_sha256(RUNTIME_EVIDENCE_PATH),
			"locator": (
				"Pinned LibPinMAME runs of surfnsaf: the Lamp Matrix, Relay+Solenoid, Switch Matrix and Front Door self-tests, each step "
				"paired with the public address it drove or the host held and with the text on the displays, plus one scripted game, a "
				"tilt, and two multiball starts. Raw runs, display frames, NVRAM and the manifest are retained outside the repository"
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes and NVRAM remain external",
		},
		{
			"id": SCRIPT_SOURCE, "kind": "vpx_script",
			"uri": f"https://github.com/jsm174/vpx-standalone-scripts/blob/{SCRIPT_REVISION}/{quote(SCRIPT_PATH, safe='/')}",
			"revision": SCRIPT_REVISION, "original_filename": "Surf'n Safari v1.3.4.vbs", "sha256": SCRIPT_SHA256, "known_working": True,
			"locator": (
				"Kiwi's VPX recreation v1.3.4, the runtime authority: cGameName = \"surfnsaf\" (line 53), the trough, holes and drop banks "
				"(lines 211-245), the switch writers (lines 578-694), the solenoid callbacks (lines 719-743) and the lamp drawing (lines "
				"902-1158). The retained v1.0.0 table is an earlier version by the same author. It gives the "
				"geometry only: its script lights a glow sprite where v1.3.4 also drives the bulb or dome (lines 1002-1036 and 1113-1133), "
				"never lights the 14 rear bulbs (lines 1095-1108), and has no bulb at all for the sign lamps 44-47 and 52-55, for which "
				"v1.3.4 adds Led44-Led55"
			),
			"license": "NOASSERTION", "attribution": "Kiwi; pinned copy in jsm174/vpx-standalone-scripts", "rights": "NOASSERTION",
			"excerpts": [_excerpt("script-bindings", "Setup, switch writers, solenoid callbacks and lamp drawing", "script-bindings.md", "curator, copied from the pinned script")],
		},
		{
			"id": OLDER_SCRIPT_SOURCE, "kind": "vpx_script",
			"uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{OLDER_SCRIPT_REVISION}/{quote('Surf' + chr(39) + 'n Safari v1.1.1.vbs', safe='/')}",
			"revision": OLDER_SCRIPT_REVISION, "original_filename": "Surf'n Safari v1.1.1.vbs", "sha256": OLDER_SCRIPT_SHA256,
			"locator": "The v1.1.1 script of the same table lineage. It corroborates and never independently confirms",
			"license": "NOASSERTION", "attribution": "Kiwi; pinned copy in sverrewl/vpxtable_scripts", "rights": "NOASSERTION",
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{quote(TABLE_RELATIVE_PATH.as_posix(), safe='/')}",
			"original_filename": TABLE_FILENAME, "sha256": TABLE_SHA256, "acquired_at": ACQUIRED_AT,
			"locator": (
				f"Kiwi's v1.0.0 table ({TABLE_BYTES:,} bytes), copied from the contributor's table collection. Bounds are {TABLE_BOUNDS}; "
				"normalized coordinates are x/952 and y/2162. Geometry authority for the placed objects"
			),
			"license": "NOASSERTION", "attribution": "Kiwi", "rights": "NOASSERTION",
			"excerpts": [_excerpt("vpx-table-objects", "gameitems/*.json, the placed objects and the script lines that name them", "vpx-table-objects.md", "curator, generated from the retained extraction", "mixed")],
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{quote(EXTRACTION_MANIFEST_RELATIVE_PATH.as_posix(), safe='/')}",
			"sha256": EXTRACTION_MANIFEST_SHA256, "acquired_at": ACQUIRED_AT,
			"locator": f"vpxtool 0.33.3 extraction of the table, {EXTRACTION_FILE_COUNT:,} files and {EXTRACTION_TOTAL_BYTES:,} bytes, with a sorted path/size/SHA-256 manifest whose own SHA-256 is this record's sha256. A HitTarget, Primitive or Flasher is placed at its stored position, every other object at its stored centre",
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-review-artifacts/vpm-script-libs/gts3.vbs",
			"original_filename": "gts3.vbs", "sha256": VPM_LIBRARY_SHA256,
			"locator": "The VPinMAME script library the known-working script loads: swCoin1-4 = 00-03, the start button 4, the test, tilt and slam inputs -8, -7 and -6, swLRFlip = 141, swLLFlip = 143 and GameOnSolenoid = 32",
			"license": "NOASSERTION", "attribution": "VPinMAME / Visual Pinball script-library maintainers", "rights": "NOASSERTION",
			"excerpts": [_excerpt("vpm-script-library", "gts3.vbs named addresses", "vpm-script-library.md", "curator, copied from the library file")],
		},
	]


CORE_REFS = (CORE_SOURCE, CONTROLLER_SOURCE)


def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], **extra: Any) -> dict[str, Any]:
	namespace = {"pinmame.input.switch": "pinmame.switch", "pinmame.output.lamp": "pinmame.lamp", "pinmame.output.solenoid": "pinmame.coil"}[group]
	return {
		"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "availability": availability,
		"provenance": provenance(*refs), "aliases": [{"namespace": namespace, "value": str(address)}], **extra,
	}


READ_PATH_NOTE = (
	" The game data sets no inverted-switch mask and xvia_0_a_r hands the CPU the complement of the matrix column, so public 1 is "
	"the closed contact the CPU sees, and the Switch Matrix Test reads ALL SWITCHES OPEN with every address at 0: the matrix "
	"contact rests open."
)


def matrix_test_note(address: int, name: str, held: int | None = None) -> str:
	run = "switch-matrix-c" if address in FLIP_SWNO or address > 81 else ("switch-matrix-a" if address <= 41 else "switch-matrix-b")
	return f" In the Switch Matrix Test, holding public {address if held is None else held} at 1 alone displayed \"{name}\" with ={shown(address)} (run {run})."


def input_devices() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	cabinet = {
		-8: ("Test (Diagnostic) Button", "service.test", "button", (
			"GTS3_SWDIAG on the cabinet port, read on alpha generation 2 through alpha_u4_pb_r on VIA U4 PB3 without inversion. "
			"Presses at 1 step through the self-tests (runs nvram-init, lamp-matrix, solenoids, switch-matrix-a and front-door)."
		), ()),
		-7: ("Tilt", "cabinet.tilt", "tilt", (
			"GTS3_SWTILT on the cabinet port, read on VIA U4 PB4 without inversion. Held at 1 in the Switch Matrix Test it showed TILT "
			"(run switch-matrix-c). In play the third pulse tilted the game (run tilt). The known-working script sets "
			"vpmNudge.TiltSwitch = 151 (line 206), an address System 3 does not publish, so its nudge tilt reaches nothing: a defect "
			"in that table."
		), (SCRIPT_SOURCE,)),
		-6: ("Slam Tilt", "cabinet.slam-tilt", "tilt", (
			"GTS3_SWSLAM on the cabinet port, which on alpha generation 2 drives VIA U4 CA1. Held at 1 in the Switch Matrix Test it "
			"ended the test and showed the score screen (run switch-matrix-c)."
		), ()),
	}
	for address, (label, role, switch_type, notes, refs) in cabinet.items():
		items.append(_device(
			f"switch.cabinet-{abs(address)}", label, "switch", "pinmame.input.switch", address, "used", (*CORE_REFS, RUNTIME_SOURCE, VPM_LIBRARY_SOURCE, *refs),
			roles=[role], normally_closed=False, physical={"location": "coin door and cabinet", "switch_type": switch_type, "notes": notes},
			spatial=not_applicable("cabinet_or_service", *CORE_REFS),
		))
	items.append(_device(
		"switch.cabinet-5", "Communications Adapter Present", "virtual", "pinmame.input.switch", -5, "optional", (*CORE_REFS, RUNTIME_SOURCE),
		physical={"location": "CPU board auxiliary connector (optional communications adapter)", "notes": (
			"GTS3_SWPRIN, which aux1_r returns as the printer status of the optional communications adapter. It is not a matrix switch: "
			"held at 1 in the Switch Matrix Test it put no line of its own on the display (run switch-matrix-c). A recreation without "
			"the adapter leaves it at 0."
		)},
		spatial=not_applicable("virtual", *CORE_REFS),
	))
	for address in MATRIX_ADDRESSES:
		identifier = f"switch.matrix-{address}"
		column, row = divmod(address, 10)
		notes = f"Strobe {column}, return {row}."
		if address not in SWITCH_LABELS:
			name = SPARE_SWITCHES.get(address, "NOT USED")
			if address in SPARE_SWITCHES:
				items.append(_device(
					identifier, f"Unnamed Switch (Matrix Position {address})", "switch", "pinmame.input.switch", address, "unused", (*CORE_REFS, RUNTIME_SOURCE, SCRIPT_SOURCE, MACHINES_SOURCE),
					physical={"notes": notes + matrix_test_note(address, name) + (
						" The ROM gives the position only its matrix number, no part. No switch is fitted: on the undersides of three machines "
						"every switch is one the test names, or the tilt. A pulse there with a ball in play neither scored nor fired a coil "
						"(run spare-switches), and the known-working script never writes it."
					)},
					spatial=not_applicable("unused", MACHINES_SOURCE, RUNTIME_SOURCE),
				))
				continue
			items.append(_device(
				identifier, f"Not Used (Matrix Position {address})", "switch", "pinmame.input.switch", address, "unused", (*CORE_REFS, RUNTIME_SOURCE, SCRIPT_SOURCE),
				physical={"notes": notes + matrix_test_note(address, name) + " The ROM scans the position and calls it unused, and the known-working script never writes it."},
				spatial=not_applicable("unused", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		refs: list[str] = [*CORE_REFS, RUNTIME_SOURCE]
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {"normally_closed": False}
		if address in ROM_SWITCH_NAMES:
			notes += matrix_test_note(address, ROM_SWITCH_NAMES[address], {6: 143, 7: 141}.get(address))
		if address in SWITCH_RUNTIME:
			notes += f" In the retained runs {SWITCH_RUNTIME[address]}."
		if address in SCRIPT_WRITERS:
			notes += f" The known-working script treats it as actuated at 1: {SCRIPT_WRITERS[address]}."
			refs.append(SCRIPT_SOURCE)
		notes += READ_PATH_NOTE
		if address <= 3:
			notes += " The ROM accepts a coin here. Whether a machine has the switch depends on the coin door it was built with, so the input is optional: the photographs show a door with one slot and doors with two, one microswitch to a slot."
			refs += [VPM_LIBRARY_SOURCE, PHOTO_SOURCE, MACHINES_SOURCE]
			physical["location"] = "coin door"
		if address == 4:
			notes += " Held at 1 alone it put no line of its own on the Switch Matrix Test display: in the self-tests it is the button that fires the displayed driver and answers the factory-settings prompts (runs switch-matrix-a, solenoids and nvram-init). GTS31_COMPORTS calls it START1, and the cabinet labels it START GAME."
			refs += [VPM_LIBRARY_SOURCE, PHOTO_SOURCE]
			physical.update(location="cabinet front, left of the coin door", switch_type="button")
		if address in FLIP_SWNO:
			side, button = ("left", 143) if address == 6 else ("right", 141)
			notes += (
				f" The driver declares FLIP_SWNO(6,7) with no FLIP_SOL, so core_updateSw copies the {side} flipper button from public "
				f"{button} into this switch on every update and overwrites a host write here. Drive {button}. The known-working script "
				f"also writes {address} from its {side} flipper key (lines {483 if address == 6 else 484} and {516 if address == 6 else 517}), without effect."
			)
			refs += [VPM_LIBRARY_SOURCE, SCRIPT_SOURCE]
			physical.update(location="matrix copy of the cabinet flipper button", switch_type="button")
		if address in (50, 51, 52):
			physical["switch_type"] = "opto"
			notes += " The matrix contact is the receiver board's output, which reads open while the beam is clear."
		if address == 50:
			notes += " An owner's photographs show an opto board whose connector is labelled 1A25J2, which the restorer's handwritten tape calls 'L. Ramp Switch', and a slot-shaped window through the channel wall at the ramp's left bend."
			refs.append(PHOTO_SOURCE)
		if address in (50, 51, 52):
			notes += " The playboard schematic draws one transmitter and one receiver on each of the three interface boards, so the address has one beam."
			refs += [SCHEMATIC_SOURCE, MACHINES_SOURCE]
		if address == 52:
			notes += " The beam runs across the whole bowl (an owner writes of brightening the sender 'to get across the long distance across the bowl'), so a circling ball cuts it twice in a lap. The rule sheet's 'two' sensors are its two ends, and the table's two triggers stand where the ball cuts it."
			refs.append(RULE_SHEET_SOURCE)
		if address in (15, 22):
			notes += (
				" The rule sheet's Souvenirs target, at the bottom left above the outlane, which bounces the ball back." if address == 15 else
				" The rule sheet calls it spring loaded like the Souvenirs target and IPDB counts two kickback targets, but the ROM's driver list and the printed fuse list name a single kicking-target coil, and no coil answered this switch, and the undersides show a leaf switch and no coil there: it returns the ball without a coil of its own."
			)
			refs += [RULE_SHEET_SOURCE] if address == 15 else [RULE_SHEET_SOURCE, IDENTITY_SOURCE, UNDERSIDE_SOURCE, MACHINES_SOURCE]
		if address == 25:
			notes += (
				" The factory setup card has three balls placed in the trough. An owner found the 'trough switch for 3rd-ball position' at "
				"its upper end, where the undersides show it. The table has no object for it."
			)
			refs += [SETUP_CARD_SOURCE, MACHINES_SOURCE]
		if address in (13, 14):
			notes += " The rubber has two leaf switches, one toward each end, which share this address: the factory printed an outline for each, and the undersides show both."
			refs += [UNDERSIDE_SOURCE, MACHINES_SOURCE]
			physical["quantity"] = 2
		if address in SWITCH_OBJECTS:
			names = SWITCH_OBJECTS[address]
			notes += placement_note(names)
			if address in (50, 51, 52):
				notes += " No photograph measures the sensor, so its place along the ball's path is the table author's."
			extra["spatial"] = located(identifier, "sensor", names)
			refs += [ref for item in extra["spatial"]["placements"] for ref in item["provenance"]["source_refs"]]
		if address in CABINET_SWITCH_ROLES:
			extra["roles"] = [CABINET_SWITCH_ROLES[address]]
			extra["spatial"] = not_applicable("cabinet_or_service", *CORE_REFS)
		physical["notes"] = notes
		items.append(_device(
			identifier, SWITCH_LABELS[address], "switch", "pinmame.input.switch", address, "optional" if address <= 3 else "used", tuple(refs),
			physical=physical, **extra,
		))
	return items + flipper_column_inputs()


def flipper_column_inputs() -> list[dict[str, Any]]:
	items = []
	for row in range(8):
		address = 140 + row
		side = "right" if row % 4 < 2 else "left"
		level = "lower" if row < 4 else "upper"
		base = f"PinMAME's flipper switch column (internal column 15 for GEN_GTS3), bit 0x{1 << row:02X}, published at {address}."
		if address in (141, 143):
			matrix = FLIP_SWNO[1] if side == "right" else FLIP_SWNO[0]
			items.append(_device(
				f"switch.flipper-column-{address}", f"{side.title()} Flipper Button (PinMAME Flipper Column)", "switch", "pinmame.input.switch", address, "used",
				(*CORE_REFS, RUNTIME_SOURCE, VPM_LIBRARY_SOURCE), roles=[f"flipper.lower.{side}.button"], normally_closed=False,
				physical={"location": "cabinet flipper button", "switch_type": "button", "notes": (
					f"{base} The {side} cabinet flipper button as the host drives it. core_updateSw copies it into matrix switch {matrix} on "
					f"every update and fabricates the synthetic flipper outputs {'45/46' if side == 'right' else '47/48'} from it while the Q "
					f"relay (32) is energized. Held at 1 in the Switch Matrix Test it displayed {side.upper()} FLIPPER =0{matrix} (run "
					f"switch-matrix-c), and pressed in play it raised {'45 and 46' if side == 'right' else '47 and 48'} (run gameplay). gts3.vbs "
					f"names it swL{side[0].upper()}Flip."
				)},
				spatial=not_applicable("cabinet_or_service", *CORE_REFS),
			))
			continue
		part = "Button" if row % 2 else "End-of-Stroke"
		items.append(_device(
			f"switch.flipper-column-{address}", f"Unused Flipper Column {level.title()} {side.title()} {part} ({address})", "switch", "pinmame.input.switch", address,
			"unused", CORE_REFS,
			physical={"location": "internal public address space", "switch_type": "other", "notes": (
				f"{base} FLIP_SWNO(6,7) sets neither an end-of-stroke nor an upper-flipper bit, so core_updateSw copies this one nowhere, and "
				"xvia_0_a_r cannot reach the column. The machine has two flippers."
			)},
			spatial=not_applicable("unused", *CORE_REFS),
		))
	return items


def solenoid_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address, name in ROM_COIL_NAMES.items():
		notes = f"The Relay+Solenoid Test names driver {address - 1} \"{name}\", and the credit button fired public {address} there (run solenoids; the displayed number is the public address minus one)."
		if address == 32:
			notes = (
				f"The Relay+Solenoid Test names driver 31 \"{name}\" (the displayed number is the public address minus one). The relay is on "
				"throughout the self-tests, so there the credit button dropped it and raised it again (run solenoids). The manual's section III.D "
				"says why: 'Solenoid #31 (\"Q\" relay) is always on during this test so as to provide power to devices such as the pop bumpers and "
				"kicking rubbers'."
			)
		refs: list[str] = [*CORE_REFS, RUNTIME_SOURCE]
		if address in SOLENOID_RUNTIME:
			notes += f" In the retained runs it {SOLENOID_RUNTIME[address]}."
		if address in SOLENOID_CALLBACKS:
			notes += f" The known-working script binds it to {SOLENOID_CALLBACKS[address]}."
			refs.append(SCRIPT_SOURCE)
		if address <= 6:
			notes += " The ROM fires it from its switch, so a consumer drives only the switch; the known-working script binds no callback and kicks the ball with the table's own physics."
			refs.append(SCRIPT_SOURCE)
		if address in FUSES:
			notes += f" The fuse list printed on the playfield's underside feeds it from {FUSES[address]}, as the schematic does."
			refs.append(UNDERSIDE_SOURCE)
		schematic_name, pin, drive, supply, part, volts = SCHEMATIC[address]
		notes += f" The manual's playboard schematic prints it as SOL.{address - 1} {schematic_name}, drive wire {drive} on {pin}."
		refs.append(SCHEMATIC_SOURCE)
		if address in (7, 10):
			notes += " The schematic gives it coil A-5195 and fuse F23 1.5 A, but the production board prints 16570 at the hole and 2 A for F23, and an owner found an A-16570 in the rear one."
			refs += [UNDERSIDE_SOURCE, MACHINES_SOURCE]
		if address in FLASHER_SOLENOIDS:
			count = FLASHER_BULBS[address]
			notes += f" It lights {'two #67 bulbs' if count == 2 else 'one #67 bulb'}, fed from +20 V (588) through a {'3.3' if address <= 16 else '6.6'} ohm resistor; PinMAME's surfnsa block models the bulb as a #89."
		if 11 <= address <= 14:
			notes += " It is behind the backglass; which part of the picture each of the four lights is not known."
		if address == 15:
			notes += " Both bulbs lie under the clear insert between the bumpers, one socket from the rear and one from the side."
			refs.append(MACHINES_SOURCE)
		if address == 16:
			notes += " An owner's photograph of the rear with the ramp off shows its two sockets near the table's two bulbs."
			refs.append(PHOTO_SOURCE)
		if address in range(17, 21):
			notes += " The photographs show four red domes on the ring of the bowl. The known-working script puts 17 on the rear right dome, 18 on the front right, 19 on the front left and 20 on the rear left; the schematic numbers them #1 to #4 without saying where they stand."
			refs.append(PHOTO_SOURCE)
		if address in (21, 22, 25):
			notes += {
				21: " The photographs show the amber dome on the left arm of the ramp.", 22: " The photographs show the dark dome in the rear left corner.",
				25: " The photographs show the blue dome on the right side of the ramp.",
			}[address]
			refs.append(PHOTO_SOURCE)
		if address == 26:
			notes += " PinMAME's System 3 init types it as the 'A' relay, lightbox insert illumination."
		if address == 27:
			notes += " An optional cabinet accessory output: the known-working script binds nothing to it and no gameplay run published it."
			refs.append(SCRIPT_SOURCE)
		if address == 30:
			notes += " It rose only in the coil test."
		if address == 31:
			notes += (
				" PinMAME's System 3 init types it as the 'T' relay, general illumination. The schematic feeds two strings of #44 bulbs "
				"(6 VAC, wires 000 and 788) through a contact of it that is closed at rest, so both are lit while it is off: (13) PLAYBOARD "
				"ILLUMINATION and (14) LIGHT STRIP ILLUMINATION. The strip is the light board across the back panel; a photograph of a lit "
				"machine shows its 14 positions, and they are placed at the table's BulbTop1-BulbTop14, each at its base on the rear edge "
				"(only the v1.3.4 script drives them, lines 1095-1108). Under the board the undersides show 16 sockets on that wire pair, "
				"three more than the schematic of September 1991 prints: one over each of 13 drilled holes, which are the table's Bulb1 to "
				"Bulb8 and Bulb10 to Bulb14; one that leans into the opening of the Souvenirs target, the table's Bulb9; and two long ones "
				"side by side under the Pipeline hole, which the table lacks. The quantity counts the sockets seen. The 13 at holes are "
				"confirmed on photographs (photo register)."
			)
			notes += "".join(f" Of these, {name}:" + extrapolation_note(name) for name in GI_BOARD_LIGHTS if confirmed(name) and extrapolation_note(name))
			notes += " The two long sockets are placed at their feet, which are measured; their bulbs reach about 0.04 further to the rear, so they stay observed, like Bulb9 and the strip."
			refs += [PHOTO_SOURCE, MACHINES_SOURCE]
		if address == 32:
			notes += " PinMAME passes its state to core_updateSw as the flipper enable: the synthetic outputs 45-48 follow the buttons only while it is on. gts3.vbs names it GameOnSolenoid."
			refs += [VPM_LIBRARY_SOURCE, PHOTO_SOURCE]
		kind = "flasher" if address in FLASHER_SOLENOIDS else SOLENOID_KIND.get(address, "coil")
		identifier = f"device.{slug(SOLENOID_LABELS[address])}"
		physical: dict[str, Any] = {"part_number": part} if part else {}
		wiring: dict[str, Any] = {"board": "A3 driver board", "drive_connection": pin, "drive_wire": drive}
		if supply:
			wiring.update(power_wire=supply, voltage_type="dc", nominal_voltage_v=volts)
		if address in FLASHER_BULBS:
			physical["quantity"] = FLASHER_BULBS[address]
		if address == 31:
			physical["quantity"] = len(GI_BOARD_LIGHTS + GI_REAR_LIGHTS + GI_LONG_SOCKETS)
		if address in CABINET_SOLENOIDS:
			physical["location"] = CABINET_SOLENOIDS[address]
			spatial = not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE)
		else:
			names = GI_BOARD_LIGHTS + GI_REAR_LIGHTS + GI_LONG_SOCKETS if address == 31 else SOLENOID_OBJECTS[address]
			if address in SOLENOID_PROJECTED:
				notes += f" Placed at {SOLENOID_PROJECTED[address]} ({TABLE_OBJECTS[names[0]]['kind']} {names[0]}), which the photographs confirm (photo register)."
				refs += [MACHINES_SOURCE]
			elif address != 31:
				notes += placement_note(names)
			spatial = located(identifier, "emitter" if kind == "flasher" or address == 31 else "effect", names)
			refs += [ref for item in spatial["placements"] for ref in item["provenance"]["source_refs"]]
		physical["notes"] = notes
		items.append(_device(
			identifier, SOLENOID_LABELS[address], kind, "pinmame.output.solenoid", address, "optional" if address == 27 else "used", tuple(refs),
			physical=physical, wiring=wiring, spatial=spatial,
		))
	for address, (side, winding) in {45: ("Right", "Power"), 46: ("Right", "Hold"), 47: ("Left", "Power"), 48: ("Left", "Hold")}.items():
		label, button = f"Synthetic {side} Flipper {winding}", 141 if side == "Right" else 143
		items.append(_device(
			f"device.{slug(label)}", label, "virtual", "pinmame.output.solenoid", address, "used", (*CORE_REFS, RUNTIME_SOURCE, SCRIPT_SOURCE),
			roles=["internal.synthetic-flipper"],
			physical={"notes": (
				f"PinMAME fabricates it from the flipper button at public {button} while the Q relay (32) is energized. The flippers are "
				f"cabinet-wired, so no CPU driver stands behind it. Pressing {button} in play raised the pair (run gameplay), and the "
				f"known-working script moves its {side.lower()} flipper from the pair's hold output (line {837 if side == 'Right' else 838})."
			)},
			spatial=not_applicable("virtual", *CORE_REFS),
		))
	return items


def lamp_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in MATRIX_ADDRESSES:
		column, row = divmod(address, 10)
		identifier = f"lamp.matrix-{address}"
		name = ROM_LAMP_NAMES[address]
		notes = f"Strobe {column}, row {row}. In the Lamp Matrix Test ={shown(address)} blinks this public address while the display names it {name} (run lamp-matrix)."
		refs: list[str] = [*CORE_REFS, RUNTIME_SOURCE, SCRIPT_SOURCE]
		physical: dict[str, Any] = {}
		if address in LED_LAMPS and address != 67:
			notes += " PinMAME's surfnsa block models it as a strobed LED of the billboard."
		if address == 67:
			notes += " PinMAME's surfnsa block types this index as the 'Monster Nostrils' LED, but the ROM names it ELEPHANT and calls 66 RODNEY'S NOSE: that emulator type is one address off."
		if address == 66:
			notes += " The photographs show two red lights low on the figure's face, under its glasses. PinMAME's 'Monster Nostrils' LED type sits on 67 instead, one address off."
			refs.append(PHOTO_SOURCE)
		if address in (44, 45, 46, 47, 52, 53, 54, 55, 56, 57):
			notes += {
				56: " The photographs show a green bulb on the left, beside the sign's LOCK.", 57: " The photographs show a red bulb on the right, beside the sign's question mark.",
			}.get(address, " The photographs show one bulb over each of the sign's four legends, in this order from left to right.")
			refs.append(PHOTO_SOURCE)
		if address % 10 in (5, 6) and address >= 70:
			notes += " Two addresses light the two halves of the one oblong insert above the column."
		if address in BACKGLASS_LAMPS:
			letter = LAMP_LABELS[address].split()[1]
			notes += f" It lights the letter {letter} of the backglass's D-O-U-B-L-E" + ("." if letter == "E" else ", which has two addresses.")
			refs.append(PHOTO_SOURCE)
			physical["location"] = "backbox, behind the backglass"
			spatial = not_applicable("cabinet_or_service", RUNTIME_SOURCE, PHOTO_SOURCE)
		elif address in SIGN_LAMPS:
			notes += f" The table draws it only as the glow sprite f{address}, which marks no bulb, and no retained photograph measures one, so it is not placed."
			spatial = None
		else:
			names = LAMP_OBJECTS[address]
			if address in INSERT_LAMPS:
				notes += f" The point is {INSERT_PROJECTION}."
			notes += placement_note(names)
			spatial = located(identifier, "emitter", names)
			refs += [ref for item in spatial["placements"] for ref in item["provenance"]["source_refs"]]
		physical["notes"] = notes
		items.append(_device(identifier, LAMP_LABELS[address], "lamp", "pinmame.output.lamp", address, "used", tuple(refs), physical=physical, **({"spatial": spatial} if spatial else {})))
	return items


def displays() -> list[dict[str, Any]]:
	refs = (CORE_SOURCE, RUNTIME_SOURCE)
	return [
		{
			"id": f"display.alpha-{index + 1}", "label": f"{('Upper', 'Lower')[index]} 20-character 16-segment alphanumeric display",
			"kind": "segment", "controller_index": index, "segment_start": index * 20, "width": 20, "physical_location": "cabinet_or_service",
			"spatial": not_applicable("cabinet_or_service", *refs), "provenance": provenance(*refs),
		}
		for index in range(2)
	]


def mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, coils: tuple[int, ...], switches: tuple[int, ...], behavior: str, *refs: str, status: str = "validated") -> dict[str, Any]:
		return {
			"id": f"mechanism.{identifier}", "label": label, "kind": kind, "actuators": [f"device.{slug(SOLENOID_LABELS[address])}" for address in coils],
			"sensors": [f"switch.{'flipper-column' if address >= 140 else 'matrix'}-{address}" for address in switches], "behavior": behavior, "provenance": provenance(RUNTIME_SOURCE, SCRIPT_SOURCE, *refs, status=status),
		}

	return [
		mechanism(
			"trough", "Outhole, three-ball trough, ball release and shooter lane", "kicker", (29, 28), (5, 25, 30),
			"The machine holds three balls (the setup card and the power-up screen). A drained ball lands on OUTHOLE (5) and the coil "
			"OUTHOLE (29) kicks it into the trough; BALL RELEASE (28) feeds a ball to SHOOTER LANE (30), where the player plunges it. TROUGH "
			"(25) closed means three balls home: the ROM fired 29 for every drain and began the next ball only once 25 had closed (runs "
			"gameplay, tilt and both multiball runs). The switch sits at the upper end of the sloping trough, where the third ball rests; "
			"the script gives it to the third trough position. A wire across the lower end keeps a second ball from following into the lane.",
			SETUP_CARD_SOURCE, MACHINES_SOURCE,
		),
		mechanism(
			"splash-drop-targets", "Splash drop bank", "drop_target_bank", (8,), (16, 26, 36),
			"Three drop targets in the centre, in front of the crocodile, numbered 1-3 from left to right (16, 26, 36). The ROM fired CENTER "
			"DT RESET (8) at Start and once all three were down.",
			RULE_SHEET_SOURCE,
		),
		mechanism(
			"snack-attack-drop-targets", "Snack Attack drop bank", "drop_target_bank", (9,), (17, 27, 37),
			"Three drop targets on the right side facing left, numbered 1-3 from the rear to the player (17, 27, 37), beside the inserts 5K, "
			"50K and 500K (lamps 34-36). The ROM fired RIGHT DT RESET (9) at Start and once all three were down.",
			RULE_SHEET_SOURCE,
		),
		mechanism(
			"pipeline-hole", "Pipeline hole, left up-kicker and ball lock", "kicker", (7,), (35,),
			"LEFT HOLE (35) at the left side. LEFT HOLE (7) kicks the ball up into a wire guide that returns it to the left inlane. It is also the "
			"multiball lock: with the lock lit, the ROM left the ball in the hole and served another. When that ball landed in the plunge "
			"hole it served a third and, once that was launched, fired 7 and 10, so three balls were in play. When the second ball "
			"closed TOP RIGHT RO (31) and then a pop bumper, it fired 7 at once, for two balls (runs multiball-plunge-made and -missed).",
			RULE_SHEET_SOURCE, CARD_SOURCE,
		),
		mechanism(
			"plunge-hole", "Plunge hole, top up-kicker and skill shot", "kicker", (10,), (21, 31),
			"TOP HOLE (21) at the rear, beneath the whirlpool, is the skill shot: a soft plunge drops the ball into it, while a hard one goes "
			"on to the pop bumpers and a weak one returns to the plunger. A ball there draws a random PLUNGE AWARD, then TOP HOLE (10) "
			"kicks it up into the wire guide to the right arm of the Rapids ramp, which leads to the right inlane. TOP RIGHT RO (31) is the "
			"rollover at the rear right of it.",
			RULE_SHEET_SOURCE, PHOTO_SOURCE,
		),
		mechanism(
			"rapids-ramp", "Rapids ramp", "other", (), (50, 51),
			"A plastic ramp that enters at the left under the RAPIDS sign, runs around the back of the playfield and comes down the right "
			"side to the right inlane. LEFT RAPIDS OPTO (50) sees the ball on the left arm and RIGHT RAPIDS OPTO (51) on the way across. "
			"In the runs a pass was 50, then 51; the ROM flashed the left domes on 50 and the right dome on 51.",
			RULE_SHEET_SOURCE, PHOTO_SOURCE,
		),
		mechanism(
			"whirlpool", "Whirlpool ramp and bowl", "other", (), (52,),
			"A short ramp under the WHIRLPOOL sign feeds a bowl in which the ball circles before it drops through a hole at the bottom onto the "
			"pop bumpers. The ROM scored WHIRLPOOL for a closure of WHIRL LOOP OPTO (52) and flashed the four domes on the ring (17-20). "
			"One opto beam crosses the whole bowl, so a circling ball cuts it on both sides, twice in a lap, and each cut closes 52 once.",
			RULE_SHEET_SOURCE, PHOTO_SOURCE, SCHEMATIC_SOURCE, MACHINES_SOURCE,
		),
		mechanism(
			"boomerang-spinner", "Boomerang spinner lane", "other", (), (20,),
			"A lane left of the centre targets with a rollunder spinner at its rear end (20). The ball comes back out to the right of the centre "
			"targets.",
			RULE_SHEET_SOURCE, IDENTITY_SOURCE,
		),
		mechanism(
			"bumpers-and-kicking-rubbers", "Pop bumpers, kicking rubbers and kicking target", "other", (1, 2, 3, 4, 5, 6), (10, 11, 12, 13, 14, 15),
			"Three pop bumpers under the whirlpool (switches 10-12, coils 1-3), two kicking rubbers, the slingshots (13 and 14, coils 4 and "
			"5), and the Souvenirs kicking target above the left outlane (15, coil 6). Each rubber has a contact toward either end, both on "
			"its one switch, and the kicker's arm between them. The CPU reads each switch and fires its coil "
			"(run gameplay), so a consumer drives only the switch.",
			CORE_SOURCE, UNDERSIDE_SOURCE, MACHINES_SOURCE,
		),
		mechanism(
			"flippers", "Two flippers, cabinet-wired", "other", (32,), (141, 143),
			"Two flippers fired by the cabinet buttons while the Q relay (32) is energized. PinMAME fabricates 45-48 from the buttons at 141 "
			"and 143 while 32 is on, and copies the buttons into 7 and 6 for the ROM. The buttons ground coils A-25959 (wires 022 and 033), "
			"fed through a contact of the Q relay; a contact on each flipper cuts its strong winding.",
			CORE_SOURCE, VPM_LIBRARY_SOURCE, SCHEMATIC_SOURCE,
		),
		mechanism(
			"relays-and-cabinet", "Illumination relays, knocker and coin meter", "other", (26, 31, 30, 27), (),
			"The 'A' relay (26) switches the lightbox illumination and the 'T' relay (31) the playfield's; each string is dark while its relay is "
			"energized. The ROM raised both for the outlane's EXIT AWARD. On a tilt it raised 31 and dropped the Q relay (32), and the pop "
			"bumper and kicking rubber switches then fired nothing (run tilt): the Q relay's contact feeds the three pop bumpers, both kicking "
			"rubbers, the kicking target and the flippers, while the outhole, the ball release, the up-kickers and the bank resets are fed past it. "
			"KNOCKER (30) is in the cabinet; COIN MET/TIX COIL (27) drives an optional accessory.",
			CORE_SOURCE, PHOTO_SOURCE, SCHEMATIC_SOURCE,
		),
	]


def relationships() -> list[dict[str, Any]]:
	return [
		{
			"id": f"relationship.flipper-column-{button}-to-matrix-{target}", "kind": "direct", "source": f"switch.flipper-column-{button}",
			"destination": f"switch.matrix-{target}", "provenance": provenance(CORE_SOURCE, RUNTIME_SOURCE),
		}
		for button, target in ((141, FLIP_SWNO[1]), (143, FLIP_SWNO[0]))
	]


def drivers() -> list[dict[str, Any]]:
	by_id = {record["id"]: record for record in load_json(ROOT / "catalog/pinmame.json")["drivers"]}
	items = []
	for driver_id, (compatibility, notes) in DRIVER_COMPATIBILITY.items():
		record = by_id[driver_id]
		item = {key: record[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if record.get("clone_of"):
			item["clone_of"] = record["clone_of"]
		items.append({**item, "physical_compatibility": compatibility, "variant_notes": notes})
	return items


def build() -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": TITLE, "manufacturer": "Gottlieb", "year": 1991, "kind": "physical_pinball", "model_number": "731",
			"ipdb_id": 2461, "opdb_id": "G5W0z-MLW6N",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx", "provenance": provenance(VPX_TABLE_SOURCE, status="observed")},
		},
		"coverage": {
			"status": "partial", "missing": COVERAGE_MISSING,
			"dimensions": {
				"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "observed",
				"mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "display_inventory": "validated",
				"spatial_placement": "observed",
			},
		},
		"controller": {"platform": "pinmame.gts3", "hardware_generation": "0x20000000000", "inversion_applied_by_emulator": True},
		"drivers": drivers(), "inputs": input_devices(), "outputs": solenoid_outputs() + lamp_outputs(), "displays": displays(),
		"mechanisms": mechanisms(), "relationships": relationships(), "sources": source_records(),
		"knowledge": {"path": KNOWLEDGE_PATH, "status": "complete"}, "conflicts": [],
	}
	for collection in ("id", "label"):
		values = [device[collection] for device in definition["inputs"] + definition["outputs"]]
		duplicates = sorted({value for value in values if values.count(value) > 1 and not value.startswith("Not Used")})
		if duplicates:
			raise RuntimeError(f"{TITLE} device {collection}s are not unique: {duplicates}")
	return definition


SPATIAL_BLOCKERS = [
	"Switches 50, 51 and 52 (the ramp and whirlpool optos): no retained source measures them. The placements are the table's triggers. "
	"One owner's photograph shows a window at the ramp's left bend, but with the ramp loose. Resolution path: the manual's switch location "
	"drawing, which any owner of the printed manual can scan, or square photographs of the ramp's and bowl's opto windows on an assembled machine.",
	"Lamps 44-47 and 52-55 (the bulbs over the two ramp signs) are not placed: the retained table has only glow sprites for them. Resolution "
	"path: the manual's lamp location drawing, or cameras fitted to several photographs of the assembled machine.",
	"The parts that stand on the ramp, the bowl and the back panel (the seven domes, the two bulbs of 16, the lamps 42, 43, 50 and 51 that light the signs, the plunge "
	"lamps, the crocodile's nose and the light strip) are not on the bare board the register measures, and rest on one table. Resolution "
	"path: the manual's lamp and coil location drawings, or cameras fitted to several photographs of the assembled machine.",
	"The spinner 20 stands above the board on its lane's wires, and three G.I. bulbs under the board (at the Souvenirs target and under the "
	"Pipeline hole) reach away from their measured feet. Resolution path: the manual's location drawings, or a second machine's underside "
	"photographed square on, with the Pipeline up-kicker removed.",
]


def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	located_bindings: list[dict[str, Any]] = []
	omitted: list[dict[str, Any]] = []
	excluded: dict[str, list[dict[str, Any]]] = {}
	statuses: dict[str, int] = {}
	for device in definition["inputs"] + definition["outputs"]:
		binding = {"group": device["binding"]["group"], "address": device["binding"]["device"]}
		spatial = device.get("spatial")
		if spatial is None:
			omitted.append(binding)
		elif spatial["status"] == "not_applicable":
			excluded.setdefault(spatial["reason"], []).append(binding)
		else:
			located_bindings.append(binding)
			for item in spatial["placements"]:
				statuses[item["provenance"]["status"]] = statuses.get(item["provenance"]["status"], 0) + 1

	def ordered(values: list[dict[str, Any]]) -> list[dict[str, Any]]:
		return sorted(values, key=lambda item: (item["group"], item["address"]))

	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID, "status": "observed", "blockers": SPATIAL_BLOCKERS,
		"coordinate_convention": {
			"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": "x/952; 0=left, 1=right", "y": "y/2162; 0=rear/backglass, 1=apron/player",
		},
		"extraction": {"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "source_ref": VPX_EXTRACTION_SOURCE},
		"source_hashes": {
			"embedded_script_sha256": EMBEDDED_SCRIPT_SHA256, "photo_manifest_sha256": PHOTO_MANIFEST_SHA256,
			"machines_manifest_sha256": MACHINES_MANIFEST_SHA256, "schematic_photograph_sha256": SCHEMATIC_SHA256,
			"photo_register_sha256": _file_sha256(REGISTER_PATH), "table_sha256": TABLE_SHA256,
		},
		"placement_count": sum(statuses.values()), "placement_status_counts": dict(sorted(statuses.items())),
		"located_bindings": ordered(located_bindings), "omitted_bindings": ordered(omitted),
		"not_applicable_bindings": {reason: ordered(values) for reason, values in sorted(excluded.items())},
		"photo_register": REGISTER,
		"visual_references": [
			{"address": address, "group": "pinmame.output.lamp", "object": f"f{address}", "x": norm(f"f{address}")[0], "y": norm(f"f{address}")[1], "reason": "Glow sprite over a ramp sign, not a bulb."}
			for address in SIGN_LAMPS
		],
		"projections": [
			*({"group": "pinmame.output.solenoid", "address": address, "reason": f"Placed at {reason}."} for address, reason in SOLENOID_PROJECTED.items()),
			*({"group": "pinmame.output.lamp", "address": address, "reason": f"The point is {INSERT_PROJECTION}."} for address in INSERT_LAMPS),
		],
		"excluded_object_classes": [
			"The second lights Bulb1a-Bulb14a and f151a and the sprites fgit<n>, fur1a, fur2a, f42, f43, f50, f51, f56, f57, f66 and f171-f199, which the script draws beside the placed bulb or dome",
			"The lights Bulb12T17, Bulb12T27 and Bulb11T37, G.I. light seen through a dropped target",
			"Kicker KickerW, the bowl's hole, which writes no switch",
		],
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	pages, positions = report["photo_register"]["pages"], report["photo_register"]["positions"]
	groups: dict[tuple[str, str], list[int]] = {}
	for entry in report["projections"]:
		groups.setdefault((entry["group"].rsplit(".", 1)[1], entry["reason"]), []).append(entry["address"])
	measured = [name for name in positions if name in MEASURED]
	beyond = {name: item["extrapolation"] for name, item in positions.items() if "extrapolation" in item}
	lines = [
		f"# {TITLE} (Gottlieb, 1991) spatial review", "",
		f"Status: {report['status']}. The machine record stays `partial`; the blockers below keep `spatial_placement` missing.", "",
		f"Coordinates are objects of the retained `{TABLE_FILENAME}` v1.0.0 by Kiwi (SHA-256 `{TABLE_SHA256}`), x/952 and y/2162 within "
		f"`{TABLE_BOUNDS}`. `evidence/excerpts/{MACHINE_ID}/vpx-table-objects.md` lists them, and `verify_retained_table` re-derives each from "
		"the retained extraction.", "",
		"## Evidence decisions", "",
		"- A placement is the table object the script binds to the address, or the bulb or dome the script's sprite covers.",
		f"- The photo register measures {len(positions)} parts on 13 photographs, of a bare board and of the machines of Pinside ads 59675 and "
		"166195, and on the retained table's drawing of the bare playfield. A placement can be `validated` only if another picture, and the "
		f"table object if it is at the part, agree within {report['photo_register']['limit']} of the playfield, and the pictures' other controls "
		"surround the part or the terms for a point beyond them hold.",
		f"- {len(measured)} of these are placed at the measurement itself, because the table has no object at the part or a wrong one.",
		"- A lamp's placement is its insert, not the bulb's socket under it.",
		"- The G.I. bulbs: the playboard schematic feeds one string under the board, on wires 000 and 788, and on the photographed undersides the sockets at the 13 holes hang on that pair. "
		"So the relay's lamps at those holes follow from the machine, not from the table's grouping.",
		"- The 14 lamps of the rear light board stand on the back panel, at y = 0.", "",
		"## Photo register", "", "| Picture | Controls | Largest residual | Largest left-out residual |", "| --- | ---: | ---: | ---: |",
		*(f"| {name} | {page['controls']} | {page['residual_max']} | {page['leave_one_out_max']} |" if "residual_max" in page else f"| {name} (the table's drawing) | - | - | - |" for name, page in pages.items()), "",
		"| Part | x | y | Offsets (other pictures, table) | Surrounded |", "| --- | ---: | ---: | --- | --- |",
		*(f"| `{name}` | {item['x']} | {item['y']} | {', '.join(str(check['offset']) for check in item['checks'])} | {'yes' if item['enclosed'] else 'no'} |" for name, item in positions.items()), "",
		"## Parts beyond the controls", "",
		"These parts lie outside the controls of the two photographs that settle them. For each photograph: how far outside, then the largest error "
		"of controls held out over at least twice that distance.", "",
		"| Part | Photograph | Beyond | Held out | Over | Worst error | Difference between the two |", "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
		*(
			f"| `{name}` | {page} | {item['beyond_hull']} | {item.get('held_out', '-')} | {item.get('hold_out_distance', '-')} | {item.get('worst_held_out_error', item.get('leave_one_out_max'))} | {figures['disagreement']} |"
			for name, figures in beyond.items() for page, item in figures["pages"].items()
		), "",
		"## Projections", "",
		*(f"- {group.title()} {', '.join(map(str, addresses))}: {reason}" for (group, reason), addresses in groups.items()), "",
		"## Visual references, not placed", "",
		*(f"- Lamp {entry['address']}: sprite `{entry['object']}` at ({entry['x']}, {entry['y']}). {entry['reason']}" for entry in report["visual_references"]), "",
		"## Counts", "", f"- Placements: {report['placement_count']} ({', '.join(f'{key} {value}' for key, value in report['placement_status_counts'].items())})",
		f"- Located addresses: {len(report['located_bindings'])}",
		f"- Addresses without a spatial record: {', '.join(str(item['address']) for item in report['omitted_bindings'])}",
		*(f"- Controlled `{reason}` records: {len(values)}" for reason, values in report["not_applicable_bindings"].items()), "",
		"## Excluded table objects", "", *(f"- {entry}" for entry in report["excluded_object_classes"]), "",
		"## Blockers", "", *(f"- {blocker}" for blocker in report["blockers"]), "",
		"## Promotion decision", "",
		f"Refused: `coverage.missing` is `{json.dumps(COVERAGE_MISSING)}`. Every address is named and every one without a part is accounted for; the wiring, the G.I. strings and the whirlpool's one beam are "
		"settled. What is missing is a second source for the parts that stand above the board, and any for the eight bulbs over the ramp signs.", "",
	]
	return "\n".join(lines)


def outputs() -> dict[Path, bytes]:
	definition = build()
	report = build_spatial_report(definition)
	knowledge = KNOWLEDGE_SEED_PATH.read_bytes()
	if b"\r" in knowledge:
		raise RuntimeError(f"{TITLE} knowledge seed has a carriage return: {KNOWLEDGE_SEED_PATH}")
	return {
		DEFINITION_PATH: canonical_bytes(definition), SEED_PATH: canonical_bytes(definition), SPATIAL_REPORT_PATH: canonical_bytes(report),
		SPATIAL_REPORT_MARKDOWN_PATH: render_spatial_report(report).encode("utf-8"), ROOT / KNOWLEDGE_PATH: knowledge,
	}


def refuse_author_ready(root: Path) -> None:
	if (root / AUTHOR_READY_PATH.relative_to(ROOT)).exists():
		raise RuntimeError(f"refusing to replace the author-ready {TITLE} definition with a partial one")


def generate(root: Path = ROOT) -> None:
	refuse_author_ready(root)
	for path, payload in outputs().items():
		target = root / path.relative_to(ROOT)
		target.parent.mkdir(parents=True, exist_ok=True)
		write_bytes(target, payload)


def check(root: Path = ROOT) -> None:
	refuse_author_ready(root)
	for path, payload in outputs().items():
		target = root / path.relative_to(ROOT)
		if not target.is_file() or target.read_bytes() != payload:
			raise RuntimeError(f"{TITLE} artifact drifted from its deterministic curator: {path.relative_to(ROOT).as_posix()}")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator and its artifacts")
	mode.add_argument("--regenerate", action="store_true", help="Write the definition, its seed, the spatial report and the knowledge note")
	args = parser.parse_args()
	if args.check:
		check()
		print(f"{TITLE} artifacts match the deterministic curator.")
	else:
		generate()
		print(f"Wrote {DEFINITION_PATH}")


if __name__ == "__main__":
	main()
