"""Curate the physical Gottlieb Frank Thomas' Big Hurt (1995) machine definition.

The builder is side-effect free and deterministic: every reviewed label is a literal here or in the committed board-scan
seed, so regeneration reproduces the canonical definition, its pinned seed and the spatial report byte for byte without
reading the external evidence roots. ``--check`` refuses drift, and ``--regenerate`` is the only path that writes them.

Big Hurt is a Gottlieb System 3 DMD machine (``GEN_GTS3``, ``mGTS3DMDS``) with one driver, ``bighurt``, declared as
``INITGAME2(bighurt, DMD, FLIP8283, 4, SNDBRD_GTS3, 5)``: the cabinet port flagged ``0x8000`` (coins, Start, Tournament and
Front Door on public 0-6), cabinet-wired flippers copied into matrix switches 82 and 83 from PinMAME's flipper column
(public 143 and 141), and ``hw.lampCol = 5``, which adds the auxiliary driver board's eight outputs at lamps 120-127. No
service manual is retained: IPDB lists it as limited by copyright. The ROM's own service tests name every switch, lamp,
solenoid and auxiliary driver, and a harness run of each pairs the name with the public address it drives or reads
(``evidence/runtime/gts3/big-hurt-bighurt-service-tests.json``).

Playfield positions come from the retained VPX recreation by ninuzzu. A flat scan of the bare factory playfield, which
another retained table carries among its images, checks them: ``board_checks`` fits the scan to the table with every
control near a part held out, and a position is ``validated`` only when the part's own hole, slot or insert on the scan
and the other retained table's bound object both land within 0.025 of it. Two reviewed exceptions rest on the scan:
``SECOND_OVERRULED`` lists parts the bare board itself identifies where the other table disagrees, and ``BOARD_PLACED``
inserts take their position from the scan. A light without a bulb is a projection onto the part it lights; an insert's
light is ``validated`` when ``underside_checks`` also finds its socket or lamp board behind the insert on a photograph of
the wired underside. ``big_hurt_register`` measures 32 more placements on a second bare board and on undersides of other machines and
moves them there (``apply_photographs``). Everything else stays ``observed``.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

import big_hurt_register
import photo_fit
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text
from playfield_register import extrapolation_figures


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.frank-thomas-big-hurt.1995"
PARTIAL_PATH = ROOT / "machines/partial/gottlieb/frank-thomas-big-hurt-1995.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/gottlieb/frank-thomas-big-hurt-1995.json"
STATUS = "partial"
DEFINITION_PATH = AUTHOR_READY_PATH if STATUS == "author_ready" else PARTIAL_PATH
STALE_DEFINITION_PATH = PARTIAL_PATH if STATUS == "author_ready" else AUTHOR_READY_PATH
SEED_PATH = ROOT / "tools/seeds/gottlieb/frank-thomas-big-hurt-1995.json"
BOARD_SCAN_PATH = ROOT / "tools/seeds/gottlieb/frank-thomas-big-hurt-1995-board-scan.json"
UNDERSIDE_PATH = ROOT / "tools/seeds/gottlieb/frank-thomas-big-hurt-1995-underside.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/gottlieb/frank-thomas-big-hurt-1995.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/gottlieb/frank-thomas-big-hurt-1995.md"
KNOWLEDGE_PATH = "knowledge/gottlieb/frank-thomas-big-hurt-1995.md"
KNOWLEDGE_SEED_PATH = ROOT / "tools/seeds/gottlieb/frank-thomas-big-hurt-1995.md"
EXCERPT_DIRECTORY = ROOT / "evidence/excerpts" / MACHINE_ID
RUNTIME_EVIDENCE_PATH = ROOT / "evidence/runtime/gts3/big-hurt-bighurt-service-tests.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-gts3"
IDENTITY_SOURCE = "identity.gottlieb.frank-thomas-big-hurt.1995"
CARD_SOURCE = "manual.big-hurt.switch-location-card"
FUSE_SOURCE = "manual.big-hurt.fuse-card"
PHOTO_SOURCE = "photo.big-hurt.left-loop"
RULES_SOURCE = "rules.big-hurt.fspa-guide-1-1-2"
RUNTIME_SOURCE = "runtime.big-hurt.bighurt-service-tests"
SCRIPT_SOURCE = "vpx-script.big-hurt-ninuzzu"
PINNED_SCRIPT_SOURCE = "vpx-script.big-hurt-bigus1"
PINNED_REVISION_SOURCE = "vpx-script.big-hurt-pba-004"
VPX_TABLE_SOURCE = "vpx-table.big-hurt-ninuzzu"
VPX_EXTRACTION_SOURCE = "vpx-extraction.big-hurt-ninuzzu"
VPX_OBJ_SOURCE = "vpx-obj-export.big-hurt-ninuzzu"
SECOND_TABLE_SOURCE = "vpx-table.big-hurt-archive"
SECOND_SCRIPT_SOURCE = "vpx-script.big-hurt-archive"
SECOND_EXTRACTION_SOURCE = "vpx-extraction.big-hurt-archive"
BOARD_SCAN_SOURCE = "playfield-scan.big-hurt.bare-board"
UNDERSIDE_SOURCE = "photo.big-hurt.underside"
MEASURED_SOURCE = "photographs.big-hurt.2026-12-25"
MEASURED_DIRECTORY = "gottlieb.frank-thomas-big-hurt.1995/machine-photographs-2026-12-25"
MEASURED_MANIFEST_SHA256 = "f0dab06782fb4f2e27a7fef3e5a3530b43983670b5725e8c7efd81aa9ba6a00d"
VPM_LIBRARY_SOURCE = "vpm-script-library.gts3-vbs"
VPM_LIBRARY_URI = "external:pinmame-review-artifacts/vpm-script-libs/gts3.vbs"
VPM_GTS3_SHA256 = "66c329fa86e97d2f10a8036a9a6527be6a67ce59bb3591962aa1c8a9da101314"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"

TABLE_SCRIPTS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
PINNED_SCRIPT_SHA256 = "565f903273ab1f278c193bd0e749767f4215aee7f148f54004814326ba8be3e0"
PINNED_REVISION_SHA256 = "7a035304d9ab0454528897b03f900114c836bd54007175ce8ad74cf18e5ff6c5"
IPDB_PAGE_SHA256 = "fb15f66b6d0f4b9fac5ad265757d5e3c7bea307df3452429b38420f6680fb6c8"
RULES_SHA256 = "130d07a432215cd6674110dfe346f44d2e10a9927be4e279bc058a11145d079d"
CARD_SHA256 = "3108c57f083ed23aa167e7b7fddd10db14f6c53c98b07767c14646b47e914b5f"
FUSE_CARD_SHA256 = "a8c0d777fae86ee15f29eafb86ac3453ca8c5a1088b7567a1e371c28c9fa8d66"
VPXTOOL_VERSION = "vpxtool git:v0.33.3"

# The geometry table: ninuzzu's VPX recreation, under the working root's vpx-sources.
VPX_DIRECTORY = Path("gottlieb/frank-thomas-big-hurt-1995")
TABLE_FILENAME = "Frank Thomas Big Hurt (Gottlieb 1995) LW.vpx"
TABLE_RELATIVE_PATH = VPX_DIRECTORY / "lw-vpu-22253/source" / TABLE_FILENAME
TABLE_SHA256 = "c4e9edd4e677979548486928b9c3f8c659757a2ad1bca3817d04c22d229c28da"
TABLE_BYTES = 48111616
SCRIPT_SHA256 = "68b121c54bada7cad96c965614b72a4121112a95bdca372e3f75aadf33564b63"
EXTRACTION_RELATIVE_PATH = VPX_DIRECTORY / "lw-vpu-22253/source/Frank Thomas Big Hurt (Gottlieb 1995) LW"
EXTRACTION_MANIFEST_RELATIVE_PATH = VPX_DIRECTORY / "lw-vpu-22253/extracted-vpxtool.manifest.json"
EXTRACTION_FILE_COUNT = 737
EXTRACTION_TOTAL_BYTES = 60784387
EXTRACTION_MANIFEST_SHA256 = "2f792004fe7b8b27cd167a2c9755ea7766e83492726c388c1e4a5ef003bd4225"
OBJ_RELATIVE_PATH = VPX_DIRECTORY / "lw-vpu-22253/export-obj-vpu/Frank Thomas Big Hurt (Gottlieb 1995) LW.obj"
OBJ_SHA256 = "135862ea1d58d862dc56160e71706c3612df3155e36096e98efeec7c3acad514"
PLAYFIELD_WIDTH = 966.0
PLAYFIELD_HEIGHT = 2140.0
TABLE_BOUNDS = "left=0 top=0 right=966 bottom=2140"

# The second table, a different build, compared object by object; its images hold the bare-board scan.
SECOND_TABLE_FILENAME = "Big Hurt (Gottlieb 1995).vpx"
SECOND_TABLE_RELATIVE_PATH = VPX_DIRECTORY / "lw-archive" / SECOND_TABLE_FILENAME
SECOND_TABLE_SHA256 = "0069389ad74fa97cf0b01fadf90fba9717d9105c4ea38d8d9e64e967dff3c574"
SECOND_TABLE_BYTES = 100483072
SECOND_SCRIPT_SHA256 = "f6c5d214be1d75ce48f549dc198539f173a5c00bc643fa8b8a1fd92c7ab4ffbf"
SECOND_EXTRACTION_RELATIVE_PATH = VPX_DIRECTORY / "lw-archive/Big Hurt (Gottlieb 1995)"
SECOND_EXTRACTION_MANIFEST_RELATIVE_PATH = VPX_DIRECTORY / "lw-archive/extracted-vpxtool.manifest.json"
SECOND_EXTRACTION_FILE_COUNT = 745
SECOND_EXTRACTION_TOTAL_BYTES = 117393952
SECOND_EXTRACTION_MANIFEST_SHA256 = "4ec061c4abf5ab4ab9290488e44bfb49ed6460fc08c578fbebb3a03cfff570cf"
SECOND_WIDTH = 1000.0
SECOND_HEIGHT = 2350.0
BOARD_SCAN_RELATIVE_PATH = SECOND_EXTRACTION_RELATIVE_PATH / "images/Playfield.jpg"
BOARD_SCAN_SHA256 = "dfc9f40d2f5db96bff97e733c05ae22095acce004bf38ade2b30409cabdc6082"

AGREEMENT_LIMIT = 0.025
# Scan points this close to a part take no share in checking it.
HOLD_OUT = 0.02
# How far a board edge or front hole may lie from where the table's bounds or the bare board put it and still widen the checked area.
EDGE_LIMIT = 0.015
# How closely a part on the scan must meet its table object for the scan to overrule the second table.
OVERRULE_LIMIT = 0.01
# How far apart, in pixels of the underside photograph, the two readings of one part may lie.
READING_LIMIT = 30
UNDERSIDE_SHA256 = "fe5a505bc31b0a04f1f85d2a7cee98029504458fa1f2cb31544a05943877c9a8"

# (left, right) in the driver's own FLIP_SWNO macro order (FLIP8283).
FLIP_SWNO = (82, 83)
DRIVER_IDS = ("bighurt",)
DRIVER_COMPATIBILITY = {
	"bighurt": (
		"identical",
		"The only Big Hurt driver (gprom.bin with dsprom.bin), declared INITGAME2(bighurt, DMD, FLIP8283, 4, SNDBRD_GTS3, 5) in "
		"pinned src/wpc/gts3games.c lines 667-680 and catalogued with CORE_GAMEDEFNV(bighurt, \"Big Hurt (rev. 3)\", 1995, "
		"\"Gottlieb\", mGTS3DMDS, 0); its power-up screen reads BIG HURT / (Install 4 Balls) / Game #745/3, ID #000000 / GPROM "
		"CHECKSUM-E4F1, and model 745 is IPDB's model number for the machine. Every runtime probe here ran on it, and every "
		"retained script loads it.",
	),
}

# --- Switches. Public addresses are Gottlieb's own decimal numbers (gts3_sw2m): tens digit strobe, units digit return.
# ROM_SWITCH_NAMES is the name the Switch Edges self-test displays while the host holds the address at 1.
ROM_SWITCH_NAMES = {
	0: "COIN CHUTE #1 -LEFT", 1: "COIN CHUTE #2 -RIGHT", 2: "COIN CHUTE #3 -CENTER", 3: "COIN CHUTE #4",
	5: "TOURNAMENT", 6: "FRONT DOOR (SERVICE)", 7: "#1 DROP TARGET", 10: "LEFT POP BUMPER", 11: "RIGHT POP BUMPER",
	12: "LEFT KICKING RUBBER", 13: "RIGHT KICKING RUBBER", 14: "TROUGH", 17: "#2 DROP TARGET", 20: "SHOOTER LANE ROLLOVER",
	21: "RIGHT UPKICKER", 22: "HOLE KICKER", 23: "GLOVE", 24: "OUTHOLE", 27: "#3 DROP TARGET",
	80: "LEFT TOP (OPTO)", 81: "RIGHT TOP (OPTO)", 82: "LEFT FLIPPER", 83: "RIGHT FLIPPER", 85: "LEFT OUTLANE",
	86: "RIGHT OUTLANE", 87: "LEFT SCOREBOARD", 90: "LEFT RAMP (OPTO)", 91: "RIGHT RAMP (OPTO)",
	95: "LEFT RETURN ROLLOVER", 96: "RIGHT RETURN ROLLOVER", 97: "RIGHT SCOREBOARD", 100: "HOME RUN (OPTO)",
	101: "SCOOP (OPTO)", 105: "LEFT TOP TARGET", 106: "RIGHT TOP ROLLOVER", 107: "CAPTIVE BALL ROLLOVER",
	110: "LEFT UPKICKER (OPTO)", 115: "BOTTOM LEFT TARGET", 116: "RIGHT SIDE ROLLOVER", 117: "GLOVE (ALL THE WAY)",
}
MATRIX_ADDRESSES = tuple(column * 10 + row for column in range(12) for row in range(8))
UNUSED_SWITCHES = frozenset(address for address in MATRIX_ADDRESSES if address not in ROM_SWITCH_NAMES and address != 4)
SWITCH_LABELS = {
	0: "Coin Chute #1 (Left)", 1: "Coin Chute #2 (Right)", 2: "Coin Chute #3 (Center)", 3: "Coin Chute #4",
	4: "Credit Button (Start)", 5: "Tournament Button", 6: "Front Door (Service)",
	7: "Drop Target #1", 10: "Left Pop Bumper", 11: "Right Pop Bumper", 12: "Left Kicking Rubber (Slingshot)",
	13: "Right Kicking Rubber (Slingshot)", 14: "Trough", 17: "Drop Target #2", 20: "Shooter Lane Rollover",
	21: "Right Upkicker", 22: "Hole Kicker (Big Hurt Pothole)", 23: "Glove", 24: "Outhole", 27: "Drop Target #3",
	80: "Left Top Opto (Left Loop)", 81: "Right Top Opto (Right Loop)", 82: "Left Flipper (Matrix Copy)",
	83: "Right Flipper (Matrix Copy)", 85: "Left Outlane", 86: "Right Outlane", 87: "Left Scoreboard Target",
	90: "Left Ramp Opto (Left Gap)", 91: "Right Ramp Opto (Right Gap)", 95: "Left Return Rollover", 96: "Right Return Rollover",
	97: "Right Scoreboard Target", 100: "Home Run Hole Opto", 101: "Scoop Opto", 105: "Left Top Target (Trade)",
	106: "Right Top Rollover (Load Bases)", 107: "Captive Ball Rollover", 110: "Left Upkicker Opto",
	115: "Bottom Left Target (Card)", 116: "Right Side Rollover", 117: "Glove, All the Way (Catch)",
}
OPTO_SWITCHES = frozenset({80, 81, 90, 91, 100, 101, 110})
CABINET_SWITCH_ROLES = {
	0: "cabinet.coin", 1: "cabinet.coin", 2: "cabinet.coin", 3: "cabinet.coin", 4: "cabinet.start", 5: "cabinet.service",
	6: "cabinet.coin-door", 82: "cabinet.flipper", 83: "cabinet.flipper",
}
CABINET_SWITCH_TYPES = {4: "button", 5: "button"}
# What the ROM did with the address at 1 outside the Switch Edges self-test.
ROM_RUNTIME = {
	0: "Two closures gave one credit (runs gameplay, tournament-door).",
	4: "In play it started a game once a credit was in (runs gameplay, multiball, tournament-door).",
	7: "In play the closed switch scored 30,000; with 17 and 27 closed as well the ROM fired the bank reset (8) and turned the center ramp lift (12) on (run gameplay).",
	10: "In play its pulses fired coil 1 (one of three) and the pop bumper area flasher (22), and changed the Bullpen award (run gameplay).",
	11: "In play its pulses fired coil 2 (one of three) and the pop bumper area flasher (22), and changed the Bullpen award (run gameplay).",
	12: "In play its pulses fired coil 3 (one of three) (run gameplay).",
	13: "In play its pulses fired coil 4 (two of three) (run gameplay).",
	14: "Both scripted games set it to 1 at power-up; the host opened it for each served ball and closed it again as the next one rolled up.",
	17: "In play the closed switch scored 30,000, and with all three closed the ROM fired 8 and 12 (run gameplay).",
	20: "In the multiball the second ball closing it made the ROM fire the shooter lane kicker (5) (run multiball).",
	21: "In play, held for 1.5 s, it started a round (ALL-STARS); the ROM fired the right upkicker (6) 2.3 s after it had opened again (run gameplay).",
	22: "In play, held, it fired the top right hole kicker (13) and showed SPELL FOR DOUBLE JACKPOT / BIG HURT (run gameplay).",
	23: "In play it scored 100,000 (run gameplay).",
	24: "Both scripted games started with it at 1, the fourth ball waiting; at Start the ROM fired the outhole coil (29). A drain on it turned the game-over relay (32) off and gave the bonus.",
	27: "In play it was the third target down, on which the ROM fired the bank reset (8) and the center ramp lift (12) (run gameplay).",
	80: "In play it closed the top ball gate (17) that 81 had opened (run gameplay).",
	81: "In play it opened the top ball gate (17) (runs gameplay, multiball).",
	85: "In play it added to the trading cards (TOTAL 3 CARDS) (run gameplay).",
	87: "In play it led to the GRAND SLAM letters (run gameplay).",
	90: "In play it completed an inning (1 INNING COMPLETED / Super Jackpot = 200 Million) (run gameplay).",
	91: "In play it showed PLAYER'S CHOICE and offered an award chosen with the flipper buttons (run multiball).",
	97: "In play it led to the GRAND SLAM letters (run gameplay).",
	100: "In play, with the center ramp raised, it made the ROM drop the ramp lift (12) (runs gameplay, multiball).",
	101: "In play it gave a walk (WALK / TOTAL RUNS / 3) (run gameplay).",
	107: "In play, as the first switch after the plunge, it was followed by the bank reset (8) (run gameplay).",
	110: "In play, held for 1.5 s, it fired the top left upkicker (7) twice (run gameplay); in the multiball it collected the jackpot (run multiball).",
	117: "In play, with 23, it scored 1,100,000 (run gameplay).",
}
# Closed before the controller starts: the coin door shut, and four balls at rest in the trough and the outhole.
INITIAL_ACTIVE = frozenset({6, 14, 24})
# The retained geometry table's script writer for each playfield switch.
SCRIPT_WRITERS = {
	7: "sw7_dropped only pulses it when a ball knocks the target down (line 400), while a drop by its trip coil goes through dtDrop.SolHit, which holds it at 1 until the bank reset (lines 140-144 and 176)",
	17: "sw17_dropped only pulses it when a ball knocks the target down (line 401), while a drop by its trip coil goes through dtDrop.SolHit, which holds it at 1 until the bank reset (lines 140-144 and 177)",
	27: "sw27_dropped only pulses it when a ball knocks the target down (line 402), while a drop by its trip coil goes through dtDrop.SolHit, which holds it at 1 until the bank reset (lines 140-144 and 178)",
	10: "sw10_Hit pulses it (line 405)", 11: "sw11_Hit pulses it (line 406)", 12: "sw12_SlingShot pulses it (line 408)",
	13: "sw13_SlingShot pulses it (line 409)", 14: "Slot1_Hit writes 1 and Slot1_UnHit 0 (lines 222-223), the trough's release position",
	20: "the plungerIM impulse plunger holds it at 1 while the ball rests on Trigger sw20 (lines 147-154)",
	21: "the bsRVUK saucer holds it at 1 while a ball sits in Kicker sw21 (lines 116-121)",
	22: "the bsUpSaucer saucer holds it at 1 while a ball sits in Kicker sw22 (lines 124-129)",
	23: "Gloves_Hit pulses it on any hit on the glove above the playfield (line 460)",
	24: "Drain_Hit writes 1 and Drain_UnHit 0 (lines 237-245)",
	80: "sw80_Hit pulses it (line 411)", 81: "sw81_Hit pulses it (line 413)", 85: "sw85_Hit writes 1 and sw85_UnHit 0 (lines 423-424)",
	86: "sw86_Hit writes 1 and sw86_UnHit 0 (lines 426-427)", 87: "sw87_Hit pulses it (line 419)",
	90: "sw90_Hit pulses it (line 415)", 91: "sw91_Hit pulses it (line 417)", 95: "sw95_Hit writes 1 and sw95_UnHit 0 (lines 429-430)",
	96: "sw96_Hit writes 1 and sw96_UnHit 0 (lines 432-433)", 97: "sw97_Hit pulses it (line 421)",
	100: "sw100_Hit pulses it (line 435)", 101: "sw101_Hit pulses it (line 437)", 105: "sw105_Hit pulses it (line 440)",
	106: "sw106_Hit writes 1 and sw106_UnHit 0 (lines 444-445)", 107: "sw107_Hit writes 1 and sw107_UnHit 0 (lines 448-449)",
	110: "the bsLVUK saucer holds it at 1 while a ball sits in Kicker sw110 (lines 132-137)",
	115: "sw115_Hit pulses it (line 441)", 116: "sw116_Hit writes 1 and sw116_UnHit 0 (lines 452-453)",
	117: "Gloves_Hit pulses it when the ball hits the glove at a speed above 15 (lines 461-462)",
}

# --- Solenoids. ROM_COIL_NAMES[public] is the Relay & Solenoid Test's name for driver (public - 1).
ROM_COIL_NAMES = {
	1: "LEFT POP BUMPER", 2: "RIGHT POP BUMPER", 3: "LEFT KICKING RUBBER", 4: "RIGHT KICKING RUBBER", 5: "SHOOTER LANE KICKER",
	6: "BOTTOM RIGHT UPKICKER", 7: "TOP LEFT UPKICKER", 8: "3 BANK RESET", 9: "#1 DROP TARGET TRIP", 10: "#2 DROP TARGET TRIP",
	11: "#3 DROP TARGET TRIP", 12: "CENTER RAMP LIFT", 13: "TOP RIGHT HOLE KICKER", 14: "SHOOTER LNE RAMP LIFT",
	15: "(NOT USED)", 16: "RIGHT PLUNGER GATE", 17: "TOP BALL GATE", 18: "L. DOME (CARDHOLDER)", 19: "R. DOME (CARDHOLDER)",
	20: "\"HOME RUN\" #67", 21: "\"GRAND SLAM\" #67", 22: "POP BUMPER AREA #67", 23: "(NOT USED)", 24: "(NOT USED)",
	25: "GLOVE MOTOR RELAY (B)", 26: "LIGHTBOX RELAY (A)", 27: "TICKET/COIN METER", 28: "BALL RELEASE", 29: "OUTHOLE",
	30: "KNOCKER", 31: "TILT RELAY (T)", 32: "GAME OVER RELAY (Q)",
}
UNUSED_SOLENOIDS = frozenset({15, 23, 24})
SOLENOID_LABELS = {
	1: "Left Pop Bumper Coil", 2: "Right Pop Bumper Coil", 3: "Left Kicking Rubber Coil", 4: "Right Kicking Rubber Coil",
	5: "Shooter Lane Kicker", 6: "Bottom Right Upkicker Coil", 7: "Top Left Upkicker Coil", 8: "3-Bank Drop Target Reset",
	9: "Drop Target #1 Trip", 10: "Drop Target #2 Trip", 11: "Drop Target #3 Trip", 12: "Center Ramp Lift",
	13: "Top Right Hole Kicker", 14: "Shooter Lane Ramp Lift", 15: "Not Used (Solenoid 15)", 16: "Right Plunger Gate",
	17: "Top Ball Gate", 18: "Left Dome Flasher (Cardholder)", 19: "Right Dome Flasher (Cardholder)", 20: "Home Run Flasher",
	21: "Grand Slam Flasher", 22: "Pop Bumper Area Flasher", 23: "Not Used (Solenoid 23)", 24: "Not Used (Solenoid 24)",
	25: "Glove Motor Relay (B)", 26: "Lightbox Relay (A)", 27: "Ticket/Coin Meter", 28: "Ball Release", 29: "Outhole Kicker",
	30: "Knocker", 31: "Tilt Relay (T)", 32: "Game Over Relay (Q)",
}
FLASHER_SOLENOIDS = frozenset({18, 19, 20, 21, 22})
SOLENOID_KIND = {25: "relay", 26: "relay", 31: "relay", 32: "relay"}
SOLENOID_CALLBACKS = {
	1: "a bumper sound (line 168)", 2: "a bumper sound (line 169)", 3: "a slingshot sound (line 170)", 4: "a slingshot sound (line 171)",
	5: "AutoPlungerIM (line 172), which fires the impulse plunger at Trigger sw20",
	6: "bsRVUK.SolOut (line 173), which lifts the ball out of Kicker sw21",
	7: "bsLVUK.SolOut (line 174), which lifts the ball out of Kicker sw110",
	8: "dtDrop.SolDropUp (line 175), which raises the three drop targets",
	9: "dtDrop.SolHit 1 (line 176), which drops target sw7", 10: "dtDrop.SolHit 2 (line 177), which drops target sw17",
	11: "dtDrop.SolHit 3 (line 178), which drops target sw27",
	12: "CenterRampLift (line 179), which holds the center ramp raised while the output is on (lines 277-287)",
	13: "bsUpSaucer.SolOut (line 180), which kicks the ball out of Kicker sw22",
	14: "ShooterRampLift (line 181), which holds the shooter lane ramp raised while the output is on (lines 290-300)",
	16: "TopPostMove (line 182), which drops the post at the top right while the output is on and raises it when it turns off (lines 303-309)",
	17: "vpmSolGate TopGate (line 183), which opens the gate at the top of the loop while the output is on",
	18: "lamp 148 (line 184), the lights F18, F18a and F18b", 19: "lamp 149 (line 185), the lights F19, F19a and F19b",
	20: "lamp 150 (line 186), the light F20", 21: "lamp 151 (line 187), the light F21", 22: "lamp 152 (line 188), the light F22",
	25: "GloveMotor (line 189), which swings the glove from side to side while the relay is on (lines 349-364)",
	26: "GIRelay (line 190), which turns its GI collection off while the relay is on (lines 474-486)",
	28: "ReleaseBall (line 203), which kicks the ball out of trough position Slot1 (lines 254-260)",
	29: "SolOuthole (line 204), which kicks the drained ball from Drain toward the trough (lines 247-252)",
	30: "a knocker sound (line 194)",
	31: "TiltRelay (line 195), which turns the same GI collection off while the relay is on (lines 488-500)",
	32: "vpmNudge.SolGameOn (line 196)",
}
SOLENOID_RUNTIME = {
	1: "In play it answered switch 10 (run gameplay).",
	2: "In play it answered switch 11 (run gameplay).",
	3: "In play it answered switch 12 (run gameplay).",
	4: "In play it answered switch 13 (run gameplay).",
	5: "In the multiball it launched the second ball when that ball closed 20 (run multiball); the first ball of a game and the third multiball ball drew no pulse.",
	6: "In play it fired once, 2.3 s after switch 21 had opened again (run gameplay).",
	7: "In play it fired twice while switch 110 was held (run gameplay).",
	8: "The ROM fired it at Start and when all three targets were down (run gameplay).",
	9: "The ROM fired it at Start, with 8 and 11, to set up the skill shot (run gameplay).",
	10: "Neither scripted game fired it; the self-test did.",
	11: "The ROM fired it at Start, with 8 and 9, to set up the skill shot (run gameplay).",
	12: "The ROM turned it on when the third drop target went down and when a multiball started, and off when the home run opto (100) closed (runs gameplay, multiball).",
	13: "In play it fired once while switch 22 was held (run gameplay).",
	14: "The ROM energized it as the balls of a multiball were served (run multiball).",
	16: "In play it went on when the left flipper button closed and off when the right one did (run gameplay).",
	17: "In play it went on when the right top opto (81) closed and off when the left top opto (80) did (run gameplay).",
	18: "The ROM flashed it through both scripted games.",
	19: "The ROM flashed it through both scripted games.",
	20: "In play it flashed when the third drop target went down (run gameplay).",
	21: "Neither scripted game fired it; the self-test did.",
	22: "In play every pop bumper hit flashed it (run gameplay).",
	25: "The ROM turned it on at Start and kept it on in play; it rose again at the tilt (runs gameplay, multiball).",
	26: "The ROM held it on in the opening show after Start and at the tilt (runs gameplay, multiball).",
	28: "The ROM fired it at Start and to serve multiball balls (runs gameplay, multiball).",
	29: "The ROM fired it 1.0-1.1 s after the ball release (28) at Start, just before the host opened 24 in one game and just after in the other (runs gameplay, multiball).",
	30: "Neither scripted game fired it; the self-test did.",
	31: "The ROM held it on in the opening show after Start, pulsed it in play and held it on at the tilt (runs gameplay, multiball).",
	32: "The ROM turned it on at Start and off at the drain and at the tilt (runs gameplay, multiball).",
}
CABINET_SOLENOIDS = {26: "backbox", 27: "cabinet", 30: "cabinet", 32: "cabinet"}
FUSE_CIRCUITS = {
	1: "F15 left pop bumper", 2: "F16 right pop bumper", 3: "F17 left kicking rubber", 4: "F18 right kicking rubber",
	5: "F28 shooter lane kicker", 6: "F29 bottom right upkicker", 7: "F30 top left upkicker", 8: "F22 3 position bank",
	12: "F23 center ramp lift", 13: "F27 ball release, outhole, top right hole kicker", 14: "F24 shooter lane ramp",
	16: "F25 top right plunger", 17: "F26 top ball gate", 28: "F27 ball release, outhole, top right hole kicker",
	29: "F27 ball release, outhole, top right hole kicker",
}

# --- Lamps. ROM_LAMP_NAMES is the Lamp Matrix Test's name for each LAMP:nn (A0-B7 = 100-117) it blinked.
ROM_LAMP_NAMES = {
	0: "\"SHOOT AGAIN\"", 1: "CREDIT BUTTON", 2: "\"COMBO\"", 3: "\"WALK\"", 4: "\"ATTEMPT STEAL\"", 5: "100 MILLION",
	6: "\"BIG ORBIT SHOT\"", 7: "\"BIG HURT SHOT\"", 10: "\"SHOOT THE GAP\"", 20: "\"50 MILLION\"", 21: "\"500 MILLION\"",
	22: "\"? MILLION\"", 23: "\"COMBO\"", 24: "\"EXTRA BALL\"", 25: "\"ADV. JACKPOT\"", 26: "\"500 THOUSAND", 27: "\"5 MILLION",
	30: "\"PLAYERS CHOICE\"", 31: "\"GOLDEN GLOVE\"", 32: "\"FRANK'S HR DERBY\"", 33: "\"STEAL HOME\"", 34: "\"#35 ALL-STARS\"",
	35: "\"FRANK THOMAS CARDS\"", 36: "\"NIGHT GAME\"", 37: "\"WORLD SERIES\"", 40: "LEFT POP BUMPER", 41: "RIGHT POP BUMPER",
	42: "LEFT ROOF #1", 43: "LEFT ROOF #2", 44: "LEFT ROOF #3", 45: "RIGHT ROOF #1", 46: "RIGHT ROOF #2", 47: "RIGHT ROOF #3",
	50: "\"LOAD BASES\"", 51: "\"SPELL BIG HURT\"", 52: "\"1ST BASE\"", 53: "\"2ND BASE\"", 54: "\"3RD BASE\"",
	55: "\"SHOOT LEFT GAP\"", 56: "\"SHOOT GLOVE\"", 57: "\"SHOOT RIGHT GAP\"", 60: "\"FRANK THOMAS CARDS\"",
	61: "LEFT \"RAISE RAMP\"", 65: "CAPTIVE BALL \"COMBO\"", 66: "\"CARD\"", 67: "\"TRADE\"", 70: "RIGHT OUTLANE SPECIAL",
	71: "RIGHT \"RAISE RAMP\"", 75: "\"CARD TRADE\"", 76: "\"BEGIN ROUND\"", 77: "\"EXTRA BALL\"", 80: "DROP TARGET \"COMBO\"",
	81: "\"SAFE\"", 82: "\"HOME RUN\"", 83: "\"GRAND SLAM\"", 84: "\"DOUBLE\"", 85: "#1 DROP TARGET", 86: "#2 DROP TARGET",
	87: "#3 DROP TARGET", 91: "LEFT SCOREBOARD", 92: "CENTER SCOREBOARD", 93: "RIGHT SCOREBOARD", 94: "LEFT RAMP #1",
	95: "LEFT RAMP #2", 96: "RIGHT RAMP #1", 97: "RIGHT RAMP #2",
}
LAMP_ADDRESSES = MATRIX_ADDRESSES
LAMP_LABELS = {
	0: "Shoot Again", 1: "Credit Button Lamp", 2: "Scoop \"Combo\"", 3: "Scoop \"Walk\"", 4: "Scoop \"Attempt Steal\"",
	5: "Right Loop \"100 Million\"", 6: "Right Loop \"Big Orbit Shot\"", 7: "Right Loop \"Big Hurt Shot\"", 10: "Shoot the Gap",
	20: "Left Loop \"50 Million\"", 21: "Left Loop \"500 Million\"", 22: "Left Loop \"? Million\"", 23: "Left Loop \"Combo\"",
	24: "Left Loop \"Extra Ball\"", 25: "Left Loop \"Adv. Jackpot\"", 26: "Left Loop \"500 Thousand\"", 27: "Left Loop \"5 Million\"",
	30: "Players Choice", 31: "Golden Glove", 32: "Frank's HR Derby", 33: "Steal Home", 34: "#35 All-Stars",
	35: "Frank Thomas Cards (Round)", 36: "Night Game", 37: "World Series", 40: "Left Pop Bumper Lamp", 41: "Right Pop Bumper Lamp",
	42: "Left Roof Lamp #1", 43: "Left Roof Lamp #2", 44: "Left Roof Lamp #3", 45: "Right Roof Lamp #1", 46: "Right Roof Lamp #2",
	47: "Right Roof Lamp #3", 50: "Load Bases", 51: "Spell Big Hurt", 52: "1st Base", 53: "2nd Base", 54: "3rd Base",
	55: "Shoot Left Gap", 56: "Shoot Glove", 57: "Shoot Right Gap", 60: "Left Outlane \"Frank Thomas Cards\"",
	61: "Left Return \"Raise Ramp\"", 65: "Captive Ball \"Combo\"", 66: "Card", 67: "Trade", 70: "Right Outlane Special",
	71: "Right Return \"Raise Ramp\"", 75: "Card Trade", 76: "Begin Round", 77: "Right Loop \"Extra Ball\"",
	80: "Drop Target \"Combo\"", 81: "Drop Target \"Safe\"", 82: "Home Run", 83: "Grand Slam", 84: "Double",
	85: "Drop Target #1 Lamp", 86: "Drop Target #2 Lamp", 87: "Drop Target #3 Lamp", 91: "Left Scoreboard Lamp",
	92: "Center Scoreboard Lamp", 93: "Right Scoreboard Lamp", 94: "Left Ramp Lamp #1", 95: "Left Ramp Lamp #2",
	96: "Right Ramp Lamp #1", 97: "Right Ramp Lamp #2",
}
# --- Auxiliary driver board (hw.lampCol = 5): lamps 120-127. Aux Driver Test names, driver n = lamp 120 + n.
ROM_AUX_NAMES = {
	120: "LEFT RAMP #1 -67", 121: "LEFT RAMP #2 -67", 122: "LEFT RAMP #3 -67", 123: "RIGHT RAMP #1 -67", 124: "RIGHT RAMP #2 -67",
	125: "RIGHT RAMP #3 -67", 126: "SCOOP -67", 127: "R. UPKICKER DOME -67",
}
AUX_LABELS = {
	120: "Left Ramp Flasher #1", 121: "Left Ramp Flasher #2", 122: "Left Ramp Flasher #3", 123: "Right Ramp Flasher #1",
	124: "Right Ramp Flasher #2", 125: "Right Ramp Flasher #3", 126: "Scoop Flasher", 127: "Right Upkicker Dome Flasher",
}
PLACEMENT_NOTES = {
	80: "An owner's photograph shows the opto bracket across the left loop lane, and the switch card prints its label near x 0.21, both left of the table's trigger.",
	100: "The table puts its trigger on the subway below the home run hole.",
}

# --- Placements. TABLE_POINTS holds the retained geometry table's objects as (item type, x, y) in VPX units: a Wall's
# drag-point mean, a HitTarget's or Primitive's stored position, otherwise the stored centre; MESH_POINTS the world-space
# centres of the primitives whose stored position is not the part's centre. verify_retained_table re-derives every value.
TABLE_POINTS: dict[str, tuple[str, float, float]] = {
	"sw7": ("HitTarget", 597.7541, 754.4572), "sw17": ("HitTarget", 643.70544, 788.32886),
	"sw27": ("HitTarget", 690.23474, 820.8578), "sw10": ("Bumper", 627.36334, 619.9928),
	"sw11": ("Bumper", 788.19543, 461.35373), "sw12": ("Wall", 222.5421275, 1518.1372999999999),
	"sw13": ("Wall", 655.08366, 1518.1386), "sw20": ("Trigger", 911.0744, 1875.1426), "sw21": ("Kicker", 790.766, 1158.1938),
	"sw22": ("Kicker", 737.4342, 184.20567), "sw80": ("Trigger", 330.9588, 71.40601), "sw81": ("Trigger", 886.8564, 280.14264),
	"sw85": ("Trigger", 54.710293, 1548.3721), "sw86": ("Trigger", 824.47473, 1574.0819),
	"sw87": ("Trigger", 324.46216, 201.68883), "sw90": ("Trigger", 116.07112, 119.76526),
	"sw91": ("Trigger", 873.38885, 114.23966), "sw95": ("Trigger", 121.63789, 1505.1311),
	"sw96": ("Trigger", 756.433, 1550.8204), "sw97": ("Trigger", 576.9817, 197.53554),
	"sw100": ("Trigger", 393.77905, 234.17673), "sw101": ("Trigger", 272.60513, 813.9072),
	"sw105": ("HitTarget", 190.81592, 728.0383), "sw106": ("Trigger", 669.86316, 287.4982),
	"sw107": ("Trigger", 52.49115, 781.7076), "sw110": ("Kicker", 208.9135, 389.60944),
	"sw115": ("HitTarget", 110.38065, 924.9252), "sw116": ("Trigger", 851.1712, 713.0553),
	"LeftFlipper": ("Flipper", 278.9049, 1759.751), "RightFlipper": ("Flipper", 600.8284, 1759.751),
	"LeftFlipper1": ("Flipper", 80.5505, 1176.459), "Slot1": ("Kicker", 724.63904, 1862.8553),
	"Drain": ("Kicker", 439.17453, 2027.3536), "DropPost": ("Wall", 864.2606991666667, 419.09558666666663),
	"TopGate": ("Gate", 480.81006, 63.25627), "Light0": ("Light", 438.45065, 1758.4259),
	"Light2": ("Light", 310.6699, 1025.6821), "Light3": ("Light", 298.0212, 950.5884),
	"Light4": ("Light", 286.52844, 876.53455), "Light5": ("Light", 651.97345, 1143.0193),
	"Light6": ("Light", 687.9403, 1067.8771), "Light7": ("Light", 724.74713, 994.8516),
	"Light10": ("Light", 43.20671, 1415.2056), "Light20": ("Light", 69.28972, 479.60593),
	"Light21": ("Light", 65.036026, 400.91278), "Light22": ("Light", 76.99179, 327.2091),
	"Light23": ("Light", 173.61418, 872.53766), "Light24": ("Light", 149.0601, 776.2778),
	"Light25": ("Light", 126.23828, 700.78296), "Light26": ("Light", 103.825386, 629.205),
	"Light27": ("Light", 83.92476, 550.10016), "Light30": ("Light", 811.0111, 413.96683),
	"Light31": ("Light", 438.59482, 1378.757), "Light32": ("Light", 440.26477, 1316.5162),
	"Light33": ("Light", 437.63135, 1252.3444), "Light34": ("Light", 434.6153, 1207.3898),
	"Light35": ("Light", 442.33057, 1144.5142), "Light36": ("Light", 438.1967, 1087.3741),
	"Light37": ("Light", 439.3828, 1027.6127), "Light40": ("Light", 624.39856, 620.3644),
	"Light41": ("Light", 781.81274, 479.90164), "Light50": ("Light", 672.51587, 154.28513),
	"Light51": ("Light", 736.04944, 101.483665), "Light52": ("Light", 546.8471, 1641.5105),
	"Light53": ("Light", 443.13663, 1529.2573), "Light54": ("Light", 338.14584, 1641.6249),
	"Light55": ("Light", 350.3177, 1477.2732), "Light56": ("Light", 443.36636, 1444.7208),
	"Light57": ("Light", 527.8866, 1470.5137), "Light60": ("Light", 56.76337, 1421.1814),
	"Light61": ("Light", 126.82593, 1393.2169), "Light65": ("Light", 78.28741, 1009.8635),
	"Light66": ("Light", 166.898, 976.0748), "Light67": ("Light", 229.26082, 811.06647),
	"Light70": ("Light", 828.3466, 1422.3392), "Light71": ("Light", 757.18115, 1392.0787),
	"Light75": ("Light", 697.75275, 1290.439), "Light76": ("Light", 728.0027, 1243.7664),
	"Light77": ("Light", 615.4681, 1215.5486), "Light80": ("Light", 579.59357, 1040.7109),
	"Light81": ("Light", 532.3707, 993.1452), "Light82": ("Light", 440.00873, 954.5196),
	"Light83": ("Light", 439.94836, 870.2892), "Light84": ("Light", 439.08038, 794.0884),
	"Light85": ("Light", 536.578, 921.5916), "Light86": ("Light", 584.81464, 965.5754),
	"Light87": ("Light", 634.34033, 1010.62585), "Light91": ("Light", 320.8356, 192.82487),
	"Light92": ("Light", 439.61884, 188.15936), "Light93": ("Light", 549.173, 188.25107),
	"F18a": ("Light", 49.98609, 1793.3793), "F19a": ("Light", 835.97003, 1787.9829), "F22": ("Light", 670.3792, 470.33078),
	"F1": ("Light", 361.29263, 398.75446), "F3": ("Light", 80.92301, 141.89517), "F4": ("Light", 544.5477, 428.38742),
	"F6": ("Light", 862.94415, 167.61679), "F7": ("Light", 161.34262, 581.39246), "F8b": ("Light", 846.4162, 1107.122),
	"Gi1": ("Light", 206.93578, 1585.1752), "Gi2": ("Light", 172.80759, 1533.1514), "Gi3": ("Light", 708.4524, 1533.7753),
	"Gi4": ("Light", 671.6191, 1587.4644), "Gi5": ("Light", 54.320065, 1256.9167), "Gi6": ("Light", 832.70044, 1244.8007),
	"Gi7": ("Light", 861.55676, 1008.77094), "Gi8": ("Light", 726.4007, 777.1806), "Gi9": ("Light", 588.285, 487.13782),
	"Gi10": ("Light", 300.21524, 490.0973), "Gi11": ("Light", 149.27454, 489.1108), "Gi12": ("Light", 44.701237, 607.4956),
	"Gi13": ("Light", 61.472435, 234.58328), "Gi14": ("Light", 791.51245, 62.925365), "Gi15": ("Light", 924.69507, 209.91988),
	"Gi16": ("Light", 150.261, 128.03702), "Gi17": ("Light", 52.59355, 1088.2698), "Gi18": ("Light", 170.97847, 1702.5555),
	"Gi19": ("Light", 699.7641, 1710.4478), "Gi20": ("Light", 786.7748, 466.1842), "Gi22": ("Light", 818.2914, 357.40955),
	"Gi23": ("Light", 629.99506, 285.77173), "Gi24": ("Light", 708.7276, 285.77173), "Gi25": ("Light", 859.1416, 838.2836),
}
MESH_POINTS: dict[str, tuple[float, float]] = {
	"GloveToy": (436.46699, 335.14913),
	"CenterRamp": (436.976535, 494.92015),
	"ShootRamp": (912.270775, 1516.613),
}
# The second table's objects, as its own script binds them, used only to compare. Its handlers for 107 and 116 name no
# object the table contains, so it takes no side on those two.
SECOND_POINTS: dict[str, tuple[str, float, float]] = {
	"Light51": ("Light", 693.03394, 165.5527), "Light50": ("Light", 762.08704, 107.86204),
	"Light22": ("Light", 81.646255, 355.45358), "Light21": ("Light", 69.27339, 439.6842),
	"Light20": ("Light", 76.01607, 520.7299), "Light27": ("Light", 93.247345, 600.1422),
	"Light26": ("Light", 110.84057, 678.9993), "Light25": ("Light", 130.6036, 768.824),
	"Light24": ("Light", 154.15062, 848.8154), "Light23": ("Light", 181.62242, 938.0391),
	"Light67": ("Light", 233.878, 877.3644), "Light4": ("Light", 304.71243, 955.4652),
	"Light3": ("Light", 317.26877, 1032.9188), "Light2": ("Light", 325.0994, 1116.1323),
	"Light66": ("Light", 181.48306, 1062.1461), "Light65": ("Light", 81.28504, 1101.6915),
	"Light84": ("Light", 455.4806, 861.57275), "Light83": ("Light", 456.2063, 950.72754),
	"Light82": ("Light", 462.00815, 1044.0591), "Light37": ("Light", 456.07895, 1117.6754),
	"Light36": ("Light", 453.7387, 1184.3074), "Light35": ("Light", 438.42715, 1240.0015),
	"Light34": ("Light", 453.99948, 1311.0898), "Light33": ("Light", 457.28928, 1363.4427),
	"Light32": ("Light", 461.75894, 1431.782), "Light31": ("Light", 459.08322, 1498.0421),
	"Light85": ("Light", 570.159, 956.16205), "Light86": ("Light", 616.77814, 1004.25543),
	"Light87": ("Light", 667.7049, 1054.0911), "Light81": ("Light", 541.0857, 1077.2833),
	"Light80": ("Light", 600.06805, 1130.976), "Light7": ("Light", 744.27313, 1082.8268),
	"Light6": ("Light", 711.4125, 1161.453), "Light5": ("Light", 675.76904, 1239.9171),
	"Light77": ("Light", 635.9714, 1317.9758), "Light76": ("Light", 758.22516, 1356.6915),
	"Light75": ("Light", 722.97253, 1404.848), "Light61": ("Light", 128.65855, 1512.7136),
	"Light71": ("Light", 783.6703, 1513.3773), "Light60": ("Light", 55.76896, 1543.7554),
	"Light70": ("Light", 848.6711, 1541.7163), "Light55": ("Light", 360.89023, 1606.0599),
	"Light56": ("Light", 458.19162, 1570.103), "Light57": ("Light", 548.4312, 1602.5985),
	"Light52": ("Light", 565.2705, 1785.7448), "Light53": ("Light", 456.77097, 1663.4047),
	"Light54": ("Light", 352.43442, 1784.1508), "Light0": ("Light", 454.3375, 1912.4597),
	"F18a": ("Light", 104.459854, 1844.7286), "F19a": ("Light", 808.4599, 1840.7286),
	"F22": ("Light", 690.44305, 514.4931), "sw85": ("Trigger", 58.191532, 1682.8854),
	"sw95": ("Trigger", 129.09764, 1638.2228), "sw96": ("Trigger", 781.48096, 1684.7108),
	"sw86": ("Trigger", 851.0425, 1711.5963), "sw106": ("Trigger", 657.69275, 263.27435),
	"sw105": ("HitTarget", 222.51793, 745.5801), "sw115": ("HitTarget", 134.24553, 912.2141),
	"sw22": ("Kicker", 765.625, 201.0), "sw110": ("Kicker", 215.0, 425.5), "sw21": ("Kicker", 844.9981, 1207.6819),
	"sw12": ("Wall", 225.7527775, 1654.258025), "sw13": ("Wall", 693.0809475, 1652.1462000000001),
	"DropPost": ("Wall", 931.5, 361.0), "sw10": ("Bumper", 653.1875, 681.82776), "sw11": ("Bumper", 738.5, 402.5),
	"Light40": ("Light", 650.81665, 675.46643), "Light41": ("Light", 816.002, 513.2959), "sw7": ("Wall", 618.5, 821.0),
	"sw17": ("Wall", 664.5, 857.5), "sw27": ("Wall", 710.5, 893.0), "sw20": ("Trigger", 946.2963, 2111.8328),
	"sw80": ("Trigger", 199.62688, 134.03497), "sw81": ("Trigger", 838.4958, 200.77975),
	"sw87": ("Wall", 562.28705, 215.51593), "sw90": ("Gate", 58.39531, 245.45108), "sw91": ("Trigger", 856.0, 188.0),
	"sw97": ("Wall", 320.80298, 225.34859), "sw100": ("Kicker", 446.48773, 193.47083), "sw101": ("Trigger", 290.0, 770.0),
	"Drain": ("Kicker", 461.96515, 2112.248), "TopGate": ("Wall", 407.393005, 42.970174),
	"Light10": ("Light", 90.53247, 1404.5826), "Light30": ("Light", 773.1674, 347.08322),
}
SECOND_OBJECT_NAMES = {name: name for name in SECOND_POINTS} | {
	"F18a": "Flasher18",
	"F19a": "Flasher19",
	"F22": "Flasher22",
	"sw22": "Sw22",
	"sw110": "Sw110",
	"sw12": "LeftSlingShot",
	"sw13": "RightSlingShot",
	"DropPost": "Plungergate",
	"sw10": "Bumper1",
	"sw11": "Bumper2",
	"sw20": "swplunger",
	"TopGate": "Topgate",
}
# The second table's lights for outputs 20 and 21, whose placed inserts already compare with its lamps 82 and 83.
SECOND_CROSSED_FLASHERS = {20: ("Flasher20", 380.4599, 932.7283), 21: ("Flasher21", 348.4599, 796.7283)}
SECOND_UNBOUND = {
	"sw107": "its SW107_Hit handler has no object (the trigger at that slot is named 107)",
	"sw116": "its SW116_Hit handler has no object (the trigger at that slot is named Sw6)",
}

SWITCH_OBJECTS = {
	7: "sw7", 10: "sw10", 11: "sw11", 14: "Slot1", 17: "sw17", 20: "sw20", 21: "sw21", 22: "sw22", 24: "Drain", 27: "sw27",
	80: "sw80", 81: "sw81", 85: "sw85", 86: "sw86", 87: "sw87", 90: "sw90", 91: "sw91", 95: "sw95", 96: "sw96", 97: "sw97",
	100: "sw100", 101: "sw101", 105: "sw105", 106: "sw106", 107: "sw107", 110: "sw110", 115: "sw115", 116: "sw116",
}
SWITCH_PROJECTIONS = {
	12: ("sw12", "Projected onto the retained table's slingshot wall sw12, whose centre falls on the kicker-arm opening; the switch contacts themselves are not modelled."),
	13: ("sw13", "Projected onto the retained table's slingshot wall sw13, whose centre falls on the kicker-arm opening; the switch contacts themselves are not modelled."),
	23: ("GloveToy", "Projected onto the glove, Primitive GloveToy (world mesh centre in the middle of its swing, the pose the table initializes; its glove stops wherever it is when 25 turns off). Where the machine parks the glove and where the switch is mounted are not known."),
	117: ("GloveToy", "Projected onto the glove, Primitive GloveToy (world mesh centre in the middle of its swing, the pose the table initializes; its glove stops wherever it is when 25 turns off). Where the machine parks the glove and where the switch is mounted are not known."),
}
# Switches both tables only model as a ball sitting in a kicker, so the hole is known and the contact is not.
SWITCH_PROXIES = frozenset({21, 22, 110})
UNSEEN_CONTACT_NOTE = " That places the opening, not the contact itself, which no source shows, so the position stays observed."
# Coils placed at the part they move or kick, with the object that stands for it.
SOLENOID_OBJECTS = {
	1: ("sw10", "the left pop bumper"), 2: ("sw11", "the right pop bumper"), 3: ("sw12", "the left slingshot"),
	4: ("sw13", "the right slingshot"), 5: ("sw20", "the ball's rest position in the shooter lane"),
	6: ("sw21", "the right upkicker's hole"), 7: ("sw110", "the left upkicker's hole"), 8: ("sw17", "the middle target of the 3-bank"),
	9: ("sw7", "drop target #1"), 10: ("sw17", "drop target #2"), 11: ("sw27", "drop target #3"),
	12: ("CenterRamp", "the center ramp's lifting section"), 13: ("sw22", "the Big Hurt pothole"),
	14: ("ShootRamp", "the shooter lane ramp"), 16: ("DropPost", "the post at the top right that the output drops"),
	17: ("TopGate", "the gate at the top of the loop"), 25: ("GloveToy", "the glove the relay's motor swings"),
	28: ("Slot1", "the trough's release position"), 29: ("Drain", "the outhole"),
}
FLASHER_LIGHTS = {
	18: ("F18a", "Light F18a under its left apron dome, which the script lights from it"),
	19: ("F19a", "Light F19a under its right apron dome, which the script lights from it"),
	20: ("Light82", (
		"the \"HOME RUN\" insert's Light Light82, because the ROM's quoted name is that insert's printed legend. The table lights "
		"its F20 for this output instead, which sits under the GRAND SLAM insert, while its F21 for output 21 sits under HOME "
		"RUN: its two flashers are crossed against the board's legends"
	)),
	21: ("Light83", (
		"the \"GRAND SLAM\" insert's Light Light83, because the ROM's quoted name is that insert's printed legend. The table "
		"lights its F21 for this output instead, which sits under the HOME RUN insert, while its F20 for output 20 sits under "
		"GRAND SLAM: its two flashers are crossed against the board's legends"
	)),
	22: ("F22", "Light F22, at the round insert between the two pop bumpers, which the script lights from it"),
}
FLASHERS_PROJECTED = frozenset({20, 21})
AUX_LIGHTS = {120: "F1", 122: "F3", 123: "F4", 125: "F6", 126: "F7", 127: "F8b"}
UNPLACED_LAMPS = {
	**{address: (
		"No placement: the retained table draws it only as the Flasher sprite "
		f"L{address} on its scoreboard roof, a render helper with no bulb, and the second table draws a sprite too"
	) for address in range(42, 48)},
	**{address: "No placement: no retained script binds an object to it (both tables' lines for lamps 94-97 are missing or commented out)" for address in range(94, 98)},
}
# The bulbs of the retained table's GI collection: every member draws a bulb mesh. There is no Gi21.
GI_BULBS = tuple(f"Gi{number}" for number in range(1, 26) if number != 21)


# The only placed Lights the retained table draws with a bulb. Every other one is an insert overlay or a bare glow.
BULB_MESH_LIGHTS = frozenset({"F1", "F4", *GI_BULBS})


# Parts whose own opening or printed legend on the bare factory board settles the second table's different position.
SECOND_OVERRULED = {
	"sw11": "the board's right pop bumper opening", "sw21": "the board's only grooved ball hole", "sw105": "the board's upper standup target cut-out",
	"sw106": "the only slot in the board's top right lane", "sw115": "the board's lower standup target cut-out",
	"Light50": "the legend LOAD BASES printed on the insert", "Light51": "the legend SPELL BIG HURT printed on the insert",
}
# Inserts the geometry table puts more than 0.02 from the board's own; they are placed where the scan shows them.
BOARD_PLACED = ("Light85", "Light86", "Light87")


def bulbless(name: str) -> bool:
	"""Whether a placed object is a Light with no bulb, which marks a lit part and never a socket."""
	return name in TABLE_POINTS and TABLE_POINTS[name][0] == "Light" and name not in BULB_MESH_LIGHTS


def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def _uri_path(path: Path) -> str:
	return path.as_posix().replace(" ", "%20").replace("(", "%28").replace(")", "%29")


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Big Hurt retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest",
		"version": 1,
		"files": [
			{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)}
			for path in paths
		],
	}


def _table_object_point(extraction_root: Path, kind: str, name: str) -> tuple[float, float]:
	path = extraction_root / "gameitems" / f"{kind}.{name}.json"
	if not path.is_file():
		raise RuntimeError(f"Big Hurt retained table has no {kind} {name}: {path}")
	item = load_json(path)[kind]
	if kind == "Wall":
		points = item["drag_points"]
		return (sum(point["x"] for point in points) / len(points), sum(point["y"] for point in points) / len(points))
	if kind in ("Primitive", "HitTarget"):
		return (item["position"]["x"], item["position"]["y"])
	return (item["center"]["x"], item["center"]["y"])


def _obj_mesh_centres(obj_path: Path, names: set[str]) -> dict[str, tuple[float, float]]:
	bounds: dict[str, list[float]] = {}
	current = None
	with obj_path.open("r", encoding="utf-8", errors="replace") as stream:
		for line in stream:
			if line.startswith(("o ", "g ")):
				current = line[2:].strip() if line[2:].strip() in names else None
			elif current and line.startswith("v "):
				x, y = map(float, line.split()[1:3])
				box = bounds.setdefault(current, [x, x, y, y])
				box[:] = [min(box[0], x), max(box[1], x), min(box[2], y), max(box[3], y)]
	return {name: (round((box[0] + box[1]) / 2, 6), round((box[2] + box[3]) / 2, 6)) for name, box in bounds.items()}


def _verify_table(
	source_root: Path, what: str, table: Path, table_bytes: int, table_sha: str, extraction: Path, manifest_path: Path,
	manifest_sha: str, file_count: int, total_bytes: int, script_sha: str, points: dict[str, tuple[str, float, float]],
	size: tuple[float, float],
) -> None:
	table = source_root / table
	if not table.is_file() or table.stat().st_size != table_bytes or _file_sha256(table) != table_sha:
		raise RuntimeError(f"Big Hurt retained {what} is missing or not the pinned one: {table}")
	manifest_path = source_root / manifest_path
	if not manifest_path.is_file() or _file_sha256(manifest_path) != manifest_sha:
		raise RuntimeError(f"Big Hurt retained {what} extraction manifest is missing or not the pinned one: {manifest_path}")
	extraction = source_root / extraction
	manifest = load_json(manifest_path)
	if canonical_bytes(manifest) != canonical_bytes(build_extraction_manifest(extraction)):
		raise RuntimeError(f"Big Hurt retained {what} extraction does not match its manifest")
	if len(manifest["files"]) != file_count or sum(item["size"] for item in manifest["files"]) != total_bytes:
		raise RuntimeError(f"Big Hurt retained {what} extraction file count or byte total is not the pinned one")
	if _file_sha256(extraction / "script.vbs") != script_sha:
		raise RuntimeError(f"Big Hurt retained {what}'s embedded script is not the pinned one")
	bounds = load_json(extraction / "gamedata.json")
	if tuple(bounds[side] for side in ("left", "top", "right", "bottom")) != (0.0, 0.0, *size):
		raise RuntimeError(f"Big Hurt retained {what} bounds are not the ones its coordinates are normalized with")
	for name, (kind, x, y) in points.items():
		item = SECOND_OBJECT_NAMES[name] if points is SECOND_POINTS else name
		if _table_object_point(extraction, kind, item) != (x, y):
			raise RuntimeError(f"Big Hurt {what} point {name} does not match the retained {kind} {item}")


def verify_retained_table(source_root: Path) -> None:
	"""Re-derive every placement and comparison literal from the retained tables; raise on any difference."""
	_verify_table(
		source_root, "table", TABLE_RELATIVE_PATH, TABLE_BYTES, TABLE_SHA256, EXTRACTION_RELATIVE_PATH, EXTRACTION_MANIFEST_RELATIVE_PATH,
		EXTRACTION_MANIFEST_SHA256, EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, SCRIPT_SHA256, TABLE_POINTS,
		(PLAYFIELD_WIDTH, PLAYFIELD_HEIGHT),
	)
	_verify_table(
		source_root, "second table", SECOND_TABLE_RELATIVE_PATH, SECOND_TABLE_BYTES, SECOND_TABLE_SHA256, SECOND_EXTRACTION_RELATIVE_PATH,
		SECOND_EXTRACTION_MANIFEST_RELATIVE_PATH, SECOND_EXTRACTION_MANIFEST_SHA256, SECOND_EXTRACTION_FILE_COUNT,
		SECOND_EXTRACTION_TOTAL_BYTES, SECOND_SCRIPT_SHA256, SECOND_POINTS, (SECOND_WIDTH, SECOND_HEIGHT),
	)
	for name, (kind, _, _) in TABLE_POINTS.items():
		if kind == "Light":
			light = load_json(source_root / EXTRACTION_RELATIVE_PATH / "gameitems" / f"Light.{name}.json")["Light"]
			if light["show_bulb_mesh"] == bulbless(name):
				raise RuntimeError(f"Big Hurt retained table does not draw Light {name} as recorded")
	for name, x, y in SECOND_CROSSED_FLASHERS.values():
		if _table_object_point(source_root / SECOND_EXTRACTION_RELATIVE_PATH, "Light", name) != (x, y):
			raise RuntimeError(f"Big Hurt second table's Light {name} moved")
	items = source_root / SECOND_EXTRACTION_RELATIVE_PATH / "gameitems"
	names = {path.name.split(".", 1)[1].rsplit(".", 1)[0].casefold() for path in items.glob("*.json")}
	if names & set(SECOND_UNBOUND):
		raise RuntimeError(f"Big Hurt second table does contain {sorted(names & set(SECOND_UNBOUND))}")
	for path, digest in ((source_root / OBJ_RELATIVE_PATH, OBJ_SHA256), (source_root / BOARD_SCAN_RELATIVE_PATH, BOARD_SCAN_SHA256)):
		if not path.is_file() or _file_sha256(path) != digest:
			raise RuntimeError(f"Big Hurt retained file is missing or not the pinned one: {path}")
	if _obj_mesh_centres(source_root / OBJ_RELATIVE_PATH, set(MESH_POINTS)) != MESH_POINTS:
		raise RuntimeError("Big Hurt mesh points do not match the retained OBJ export")


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


def shown(address: int) -> str:
	"""How the service tests print an address: 00-97, then A0-A7 and B0-B7 for 100-117."""
	return f"{address:02d}" if address < 100 else ("A" if address < 110 else "B") + str(address % 10)


def provenance(*source_refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(source_refs)}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*source_refs)}


TABLE_REFS = (VPX_TABLE_SOURCE, VPX_EXTRACTION_SOURCE, SCRIPT_SOURCE)


def norm(x: float, y: float) -> tuple[float, float]:
	"""Normalize a retained-table coordinate (VPX units) into the canonical playfield space."""
	return (round(x / PLAYFIELD_WIDTH, 6), round(y / PLAYFIELD_HEIGHT, 6))


def object_point(name: str) -> tuple[float, float]:
	if name in MESH_POINTS:
		return MESH_POINTS[name]
	_, x, y = TABLE_POINTS[name]
	return (x, y)


def object_label(name: str) -> str:
	return f"Primitive {name} (world mesh centre)" if name in MESH_POINTS else f"{TABLE_POINTS[name][0]} {name}"


def board_controls() -> list[tuple[tuple[float, ...], tuple[float, float]]]:
	return [(tuple(read["pixel"]), norm(*object_point(read["object"]))) for read in load_json(BOARD_SCAN_PATH)["reads"] if read["control"]]


@lru_cache(maxsize=1)
def board_fit() -> tuple[float, ...]:
	"""The homography from the bare-board scan to the table, fitted on every control."""
	return photo_fit.fit(board_controls())


@lru_cache(maxsize=1)
def board_checks() -> dict[str, dict[str, Any]]:
	"""Compare each part read on the bare-board scan with its table object and the second table's bound object.

	One homography maps the whole flat scan onto the table. For each part it is fitted again without every control within
	HOLD_OUT of the part, so no part takes a share in its own check, and a part outside the hull of the remaining controls
	is extrapolated. The board's side edges, once they meet the table's bounds, widen that hull. Reads of kind ``reference`` (flipper pivots and G.I. socket holes) only
	serve as controls. ``confirmed`` needs the read inside that hull and within AGREEMENT_LIMIT of the table object, and the
	second table's bound object, where it has one, within AGREEMENT_LIMIT too, unless the board itself overrules it
	(SECOND_OVERRULED). For a part of BOARD_PLACED the second table is compared with the scan's position, which places it.
	"""
	seed = load_json(BOARD_SCAN_PATH)
	if (seed["image"]["sha256"], seed["machine_id"]) != (BOARD_SCAN_SHA256, MACHINE_ID):
		raise RuntimeError("Big Hurt board-scan seed was read from another image")
	reads = seed["reads"]
	controls = board_controls()
	whole = board_fit()
	edges = [(bound, photo_fit.apply(whole, pixel)) for bound, side in ((0, "left"), (1, "right")) for pixel in seed["board_edges"][side]]
	if any(abs(point[0] - bound) > EDGE_LIMIT for bound, point in edges):
		raise RuntimeError("Big Hurt board edges on the scan do not meet the table's bounds")
	checks: dict[str, dict[str, Any]] = {}
	for read in reads:
		if read["kind"] == "reference":
			continue
		name = read["object"]
		known = norm(*object_point(name))
		remaining = [pair for pair in controls if photo_fit.distance(pair[1], known) >= HOLD_OUT]
		position = photo_fit.apply(photo_fit.fit(remaining), read["pixel"])
		offset = photo_fit.distance(position, known)
		enclosed = photo_fit.inside(known, photo_fit.convex_hull([point for _, point in remaining] + [point for _, point in edges]))
		second = None
		if name in SECOND_POINTS:
			_, x, y = SECOND_POINTS[name]
			second_point = (x / SECOND_WIDTH, y / SECOND_HEIGHT)
			second = photo_fit.distance(second_point, position if name in BOARD_PLACED else known)
		elif name not in SECOND_UNBOUND:
			raise RuntimeError(f"Big Hurt board read {name} has no second-table object and no reason")
		if name in checks:
			raise RuntimeError(f"Big Hurt board read {name} is listed twice")
		overruled = name in SECOND_OVERRULED
		if overruled and not (offset <= OVERRULE_LIMIT and photo_fit.distance(second_point, position) > AGREEMENT_LIMIT):
			raise RuntimeError(f"the bare board does not overrule the second table on Big Hurt's {name}")
		checks[name] = {
			"part": read["part"], "offset": round(offset, 4), "enclosed": enclosed, "second_offset": None if second is None else round(second, 4),
			"position": (round(position[0], 4), round(position[1], 4)), "overruled": overruled,
			"confirmed": enclosed and offset <= AGREEMENT_LIMIT and (second is None or second <= AGREEMENT_LIMIT or overruled),
		}
	return checks


def placed_point(name: str) -> tuple[float, float]:
	"""The normalized position a placement on this object takes: the table's, or the bare board's for BOARD_PLACED."""
	return board_checks()[name]["position"] if name in BOARD_PLACED else norm(*object_point(name))


@lru_cache(maxsize=1)
def underside_checks() -> dict[str, dict[str, Any]]:
	"""Compare the lamp sockets seen in one underside photograph with the inserts they serve.

	The two readings of each part must agree within READING_LIMIT. The lens holes that pass fix the photograph on the placed
	inserts. Each is checked with itself left out of the fit; a socket whose hole is hidden takes no part in it.
	The front holes and the side edges of the board stay out of the fit: they must land where the bare-board scan puts them,
	within EDGE_LIMIT, and then widen the checked area. ``confirmed`` needs the insert inside the hull of those points and the other holes, and its hole, where one shows, and its socket ring,
	where a bracket carries one, within AGREEMENT_LIMIT of it.
	"""
	seed = load_json(UNDERSIDE_PATH)
	if (seed["image"]["sha256"], seed["machine_id"]) != (UNDERSIDE_SHA256, MACHINE_ID):
		raise RuntimeError("Big Hurt underside seed was read from another photograph")
	parts: dict[str, dict[str, Any]] = {}
	for read in seed["reads"]:
		if read["object"] in parts or ("socket" in read) == bool(read.get("lamp_board")):
			raise RuntimeError(f"Big Hurt underside read {read['object']} is listed twice or shows no lamp")
		pixels = {}
		for kind in ("hole", "socket"):
			if kind in read:
				(ax, ay), (bx, by) = read[kind]
				pixels[kind] = ((ax + bx) / 2, (ay + by) / 2)
		spread = max(math.dist(*read[kind]) for kind in pixels)
		parts[read["object"]] = {"pixels": pixels, "spread": round(spread, 1), "lamp_board": read.get("lamp_board", False), "read_alike": spread <= READING_LIMIT}
	pairs = {name: (part["pixels"]["hole"], placed_point(name)) for name, part in parts.items() if part["read_alike"] and "hole" in part["pixels"]}
	whole = photo_fit.fit(pairs.values())
	frame = []
	for hole in seed["front_holes"]:
		point = photo_fit.apply(whole, hole["pixel"])
		if photo_fit.distance(point, photo_fit.apply(board_fit(), hole["scan"])) > EDGE_LIMIT:
			raise RuntimeError(f"the underside photograph and the bare board disagree on Big Hurt's {hole['part']}")
		frame.append(point)
	for side, pixels in load_json(BOARD_SCAN_PATH)["board_edges"].items():
		edge = [photo_fit.apply(board_fit(), pixel)[0] for pixel in pixels]
		points = [photo_fit.apply(whole, pixel) for pixel in seed["board_edges"][side]]
		if any(abs(point[0] - sum(edge) / len(edge)) > EDGE_LIMIT for point in points):
			raise RuntimeError(f"the underside photograph and the bare board disagree on the board's {side} edge")
		frame += points
	checks: dict[str, dict[str, Any]] = {}
	for name, part in parts.items():
		others = [pair for other, pair in pairs.items() if other != name]
		fitted = photo_fit.fit(others)
		known = placed_point(name)
		offsets = {kind: round(photo_fit.distance(photo_fit.apply(fitted, pixel), known), 4) for kind, pixel in part["pixels"].items()}
		enclosed = photo_fit.inside(known, photo_fit.convex_hull([point for _, point in others] + frame))
		checks[name] = part | {
			"offsets": offsets, "enclosed": enclosed, "confirmed": part["read_alike"] and enclosed and max(offsets.values()) <= AGREEMENT_LIMIT,
		}
	return checks


def socket_shown(name: str) -> bool:
	return underside_checks().get(name, {}).get("confirmed", False)


def confirmed(name: str) -> bool:
	return board_checks().get(name, {}).get("confirmed", False)


def second_offset(name: str) -> float | None:
	"""How far the second table's bound object lies from the placed one, in the canonical space."""
	if name not in SECOND_POINTS:
		return None
	_, x, y = SECOND_POINTS[name]
	return round(photo_fit.distance((x / SECOND_WIDTH, y / SECOND_HEIGHT), placed_point(name)), 4)


PROJECTION_NOTE = (
	". That confirms the lit part, not its socket: the table draws no bulb there and the scan shows the board from above, so "
	"this is a projection and stays observed."
)


def check_note(name: str) -> str:
	"""What the bare-board scan and the second table say about a placed object."""
	entry = board_checks().get(name)
	second = second_offset(name)
	parts = []
	if entry is not None:
		text = f"on the scan of the bare factory playfield, {entry['part']} lies {entry['offset']:.4f} (normalized) from " + ("the table's light, so the scan's position is used" if name in BOARD_PLACED else "it")
		if not entry["enclosed"]:
			text += ", but outside the other controls, so that is extrapolated"
		elif entry["offset"] > AGREEMENT_LIMIT:
			text += ", beyond the 0.025 limit"
		parts.append(text)
	if second is not None:
		parts.append(
			f"the second retained table's bound object, {SECOND_POINTS[name][0]} {SECOND_OBJECT_NAMES[name]}, is {second:.4f} away"
			+ ((f", but {SECOND_OVERRULED[name]} settles it" if name in SECOND_OVERRULED else ", beyond the 0.025 limit") if second > AGREEMENT_LIMIT else "")
		)
	elif name in SECOND_UNBOUND:
		parts.append(f"the second retained table takes no side, because {SECOND_UNBOUND[name]}")
	if not parts:
		return ""
	text = "; ".join(parts)
	sentence = f" {text[0].upper()}{text[1:]}"
	under = underside_checks().get(name)
	if confirmed(name) and bulbless(name) and under is not None and under["confirmed"]:
		kinds = {"hole": "lens hole", "socket": "socket ring"}
		return sentence + (
			f". A photograph of the wired underside, fitted on the other lens holes, shows its lamp {'on a long lamp board across the insert' if under['lamp_board'] else 'socket at the insert'}: "
			+ " and ".join(f"the {kinds[kind]} lies {value:.4f} from the position" for kind, value in under["offsets"].items()) + "."
		)
	if confirmed(name) and bulbless(name):
		return sentence + PROJECTION_NOTE
	return sentence + ("." if confirmed(name) else "; the position stays observed.")


def object_refs(name: str) -> tuple[str, ...]:
	return TABLE_REFS + ((UNDERSIDE_SOURCE,) if socket_shown(name) else ()) + ((VPX_OBJ_SOURCE,) if name in MESH_POINTS else ()) + ((BOARD_SCAN_SOURCE,) if name in board_checks() else ()) + ((SECOND_TABLE_SOURCE, SECOND_SCRIPT_SOURCE) if name in SECOND_POINTS or name in SECOND_UNBOUND else ()) + ((SECOND_EXTRACTION_SOURCE,) if name in SECOND_UNBOUND else ())


def located(identifier: str, role: str, names: list[str], force_observed: bool = False) -> dict[str, Any]:
	placements = []
	for index, name in enumerate(names, start=1):
		x, y = placed_point(name)
		status = "validated" if confirmed(name) and (not bulbless(name) or socket_shown(name)) and not force_observed else "observed"
		placements.append({
			"id": f"{identifier}.{role}" + (f".{index}" if len(names) > 1 else ""), "role": role, "space": "playfield",
			"x": x, "y": y, "provenance": provenance(*object_refs(name), status=status),
		})
	overall = "validated" if all(item["provenance"]["status"] == "validated" for item in placements) else "observed"
	return {"status": overall, "placements": placements}


def merge_refs(refs: tuple[str, ...], *extra: str) -> tuple[str, ...]:
	return tuple(dict.fromkeys(refs + extra))


def _excerpt(identifier: str, locator: str, filename: str, method: str, transcribed_by: str, reviewed: bool = True) -> dict[str, Any]:
	path = EXCERPT_DIRECTORY / filename
	return {
		"id": identifier, "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path),
		"method": method, "transcribed_by": transcribed_by, "reviewed": reviewed,
	}


def source_records() -> list[dict[str, Any]]:
	manuals = f"external:pinmame-manuals/by-machine/{MACHINE_ID}"
	corpus = f"https://github.com/sverrewl/vpxtable_scripts/blob/{TABLE_SCRIPTS_REVISION}"
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION, "locator": "Pinned PinmameGetGames catalog record for bighurt, a root driver with no clones",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/gts3games.c lines 9 (DMD = GTS3_dispDMD), 18 (FLIP8283 = FLIP_SWNO(82,83)), 21 (GTS3_dispDMD, one "
				"32x128 CORE_DMD), 56-61 (INITGAME2) and 667-680 (the Big Hurt #745 block: INITGAME2(bighurt, DMD, FLIP8283, 4, "
				"SNDBRD_GTS3, 5), its ROM set and CORE_GAMEDEFNV(bighurt) on mGTS3DMDS); src/wpc/gts3.h line 55 GTS32_COMPORTS "
				"(coins 0-3, Start 4, Tournament 5 and Front Door 6 toggles, flag 0x8000), lines 101 (GTS3_SOLSMOOTH 4) and "
				"108-111 (GTS3_SWDIAG -8, GTS3_SWTILT -7, GTS3_SWSLAM -6, GTS3_SWPRIN -5); src/wpc/gts3.c xvia_0_a_r (the matrix "
				"returns read as ~core_getSwCol), dmd_u4_pb_r (test and tilt, not inverted), xvia_0_b_w (twelve-column lamp and "
				"switch strobe), xvia_1_b_w (the auxiliary board into lampMatrix[12]), line 467 (core_updateSw with solenoid 32 "
				"as the flipper enable), lines 493-500 (gts3_sw2m/gts3_m2sw), lines 665-672 (gts3dmd_init: nGI = 0, nLamps = 64 + "
				"lampCol * 8, outputs 26/31/32 typed as the A and T relays and Q game-on) and 692-695 (the bighurt block: outputs "
				"18-22 typed as #89 'Playfield & Backbox flashers' and lamps 120-127 as 'Aux board flashers'); src/wpc/core.c "
				"core_updateSw (flipSwCol 15 for GEN_GTS3, the FLIP_SWNO copy and synthetic 45-48) and core_getAllSol; "
				"src/wpc/gen.h GEN_GTS3 0x0020000000000"
			),
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts3.json", "revision": "repository",
			"locator": "Gottlieb System 3 decimal switch and lamp numbering, cabinet test inputs -8 to -5, the cabinet port on 0-6, the 140-147 flipper column, solenoids 1-32 and synthetic 45-48, and the auxiliary-board lamps 120-127",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": IDENTITY_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=3591",
			"revision": "Wayback capture 2025-01-08", "sha256": IPDB_PAGE_SHA256, "acquired_at": "2025-01-08T05:36:11Z",
			"locator": (
				"IPDB machine 3591 'Frank Thomas' Big Hurt' (Premier Technology, trade name Gottlieb, June 1995, model 745, "
				"Gottlieb System 3, 1,985 units), read from the raw Wayback capture of that time and retained as "
				f"manuals/by-machine/{MACHINE_ID}/ipdb-3591.html. It lists the English manual as 'Availability limited by "
				"copyright' without a link. The title, manufacturer, model number 745 (which the ROM's power-up screen prints "
				"as Game #745/3) and the System 3 MPU match the machine being curated."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"excerpts": [
				_excerpt("excerpt.big-hurt.ipdb-page", "IPDB machine 3591 page, Wayback capture of 2025-01-08", "ipdb-page.md", "manual", "curator, read from the retained HTML"),
			],
		},
		{
			"id": CARD_SOURCE, "kind": "manual", "uri": f"{manuals}/ipdb-images/image-6.jpg", "revision": "photograph of the printed card",
			"sha256": CARD_SHA256,
			"locator": (
				"The machine's own printed card \"BIG HURT GAME #745 SWITCH LOCATIONS\", photographed by Don Thompson for IPDB "
				"machine 3591: a top view of the assembled playfield with every playfield switch number on or beside its part. "
				"It confirms which part carries each number and on which side; its photograph is too distorted near the top to "
				"check a position."
			),
			"license": "NOASSERTION", "attribution": "Premier Technology; photograph by Don Thompson, Internet Pinball Database", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.big-hurt.switch-location-card", "The whole printed card, every label", "switch-location-card.md", "manual", "independent reader without table data; checked against the picture by the curator"),
			],
		},
		{
			"id": FUSE_SOURCE, "kind": "manual", "uri": f"{manuals}/ipdb-images/image-19.jpg", "revision": "photograph of the machine",
			"sha256": FUSE_CARD_SHA256,
			"locator": "Fuse card F15-F30 in an underside photograph on IPDB machine 3591: the circuits' names, which list three flippers and every coil mechanism; its ratings are not legible",
			"license": "NOASSERTION", "attribution": "Premier Technology; photograph from the Internet Pinball Database", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.big-hurt.fuse-card", "Fuse card, rows F15-F30", "fuse-card.md", "manual", "curator, read from the retained photograph"),
			],
		},
		{
			"id": PHOTO_SOURCE, "kind": "human_review", "uri": f"{manuals}/pinside-images/1ef28fb3158d.jpg", "revision": "archive image 1ef28fb3158d",
			"sha256": "48a958eea602645b7ce1065804d603c6f8c8d1c9fcd848eb777bbaaa295bd9d0",
			"locator": "Owner's photograph of the partly stripped upper left playfield on Pinside: the black opto bracket across the left loop lane and the hole behind the center ramp; perspective view, so it gives no coordinate",
			"license": "NOASSERTION; photograph retained locally only", "attribution": "Pinside contributor", "rights": "NOASSERTION",
		},
		{
			"id": RULES_SOURCE, "kind": "human_review", "uri": f"{manuals}/rulesheet-BIGHURT.htm", "revision": "version 1.1.2, Wayback capture 2026-01-03",
			"sha256": RULES_SHA256, "acquired_at": "2026-01-03T05:13:17Z",
			"locator": "The Free State Pinball Association's Guide to Frank Thomas' Big Hurt, version 1.1.2: the playfield description and ball paths of a player who knew the machine",
			"license": "NOASSERTION", "attribution": "Stephen Jonke with Ken Walthew", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.big-hurt.rule-sheet", "Playfield and rules sections, statements about parts and ball paths", "rule-sheet.md", "manual", "curator, condensed from the retained HTML"),
			],
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH.relative_to(ROOT).as_posix()}",
			"revision": PINMAME_REVISION, "sha256": _file_sha256(RUNTIME_EVIDENCE_PATH),
			"locator": (
				"Pinned LibPinMAME runs of bighurt, each from a new state directory holding only the factory-settings NVRAM: the "
				"Lamp Matrix, Relay & Solenoid, Aux Driver and Switch Edges self-tests, each step paired with the public address "
				"it drove or the host held and with the text the DMD showed, plus the Front Door Test, two tournament and front-door "
				"probes and two scripted games. Raw runs, DMD frames, NVRAM and the manifest are retained outside the repository."
			),
			"license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes, NVRAM and DMD frames remain external",
		},
		{
			"id": PINNED_SCRIPT_SOURCE, "kind": "vpx_script", "uri": f"{corpus}/Big%20Hurt%20%28Gottlieb%201995%29%20LW.vbs",
			"revision": TABLE_SCRIPTS_REVISION, "original_filename": "Big Hurt (Gottlieb 1995) LW.vbs", "sha256": PINNED_SCRIPT_SHA256,
			"known_working": True,
			"locator": (
				"The script of bigus1's Big Hurt table in the pinned known-working corpus, annotated 'Thalamus - seems ok' there. "
				"Its author, object names and handlers differ from ninuzzu's table, so its switch constants (lines 47-91), lamp "
				"assignments (lines 96-187) and coil callbacks (lines 195-225) are an independent witness to every binding."
			),
			"license": "NOASSERTION", "attribution": "bigus1; pinned copy in sverrewl/vpxtable_scripts", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.big-hurt.pinned-script-bindings", "Big Hurt (Gottlieb 1995) LW.vbs lines 47-867, controller bindings", "pinned-script-bindings.md", "manual", "curator, read from the pinned script"),
			],
		},
		{
			"id": PINNED_REVISION_SOURCE, "kind": "vpx_script", "uri": f"{corpus}/PBA_BigHurt_004.vbs",
			"revision": TABLE_SCRIPTS_REVISION, "original_filename": "PBA_BigHurt_004.vbs", "sha256": PINNED_REVISION_SHA256,
			"locator": "A later revision of ninuzzu's script in the pinned corpus ('Table not verified yet' there): the same author and bindings as the retained table, so it corroborates and never independently confirms",
			"license": "NOASSERTION", "attribution": "ninuzzu; pinned copy in sverrewl/vpxtable_scripts", "rights": "NOASSERTION",
		},
		{
			"id": SCRIPT_SOURCE, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/{_uri_path(EXTRACTION_RELATIVE_PATH)}/script.vbs",
			"original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": (
				"The script embedded in the retained geometry table: cGameName bighurt (line 51), LoadVPM gts3.VBS (line 54), the "
				"trough, saucer, drop-bank and plunger objects (lines 116-260), the coil callbacks (lines 168-204), the glove "
				"(lines 349-364), the switch writers (lines 400-468) and the lamp and flasher maps (lines 511-551)"
			),
			"license": "NOASSERTION", "attribution": "ninuzzu", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.big-hurt.ninuzzu-script-bindings", "script.vbs lines 51-551, controller bindings", "ninuzzu-script-bindings.md", "manual", "curator, read from the extracted script"),
			],
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_uri_path(TABLE_RELATIVE_PATH)}",
			"original_filename": TABLE_FILENAME, "sha256": TABLE_SHA256,
			"locator": (
				f"ninuzzu's VPX recreation of Big Hurt ({TABLE_BYTES:,} bytes, file 22253 on VPUniverse; table information saved "
				f"2024-11-16, revision 19). Exact playfield bounds are {TABLE_BOUNDS}; normalized coordinates are x/966 and "
				"y/2140. Geometry authority for the script-bound table objects."
			),
			"license": "NOASSERTION", "attribution": "ninuzzu", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt(
					"excerpt.big-hurt.vpx-table-objects", "gameitems/*.json and the OBJ export, placed objects, their bindings and checks",
					"vpx-table-objects.md", "mixed", "curator, generated from the retained extractions and the board-scan reads",
				),
			],
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{_uri_path(EXTRACTION_MANIFEST_RELATIVE_PATH)}", "sha256": EXTRACTION_MANIFEST_SHA256,
			"locator": (
				f"Retained {VPXTOOL_VERSION} extraction of that table, {EXTRACTION_FILE_COUNT} files and {EXTRACTION_TOTAL_BYTES:,} "
				"bytes, with a full sorted path/size/SHA-256 manifest whose own SHA-256 is this record's sha256. A Wall is placed "
				"at the mean of its drag points, a HitTarget at its stored position, every other object at its stored centre."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": VPX_OBJ_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_uri_path(OBJ_RELATIVE_PATH)}", "sha256": OBJ_SHA256,
			"locator": (
				f"{VPXTOOL_VERSION} `export obj --units vpu` of that table, the world-space mesh of every object (OBJ x is playfield "
				"x, OBJ y is playfield y). Used for the glove GloveToy, the center ramp's lifting section CenterRamp and the "
				"shooter lane ramp ShootRamp, each at its world bounding-box centre. Control: the same export's drop target sw7 "
				"centres at (597.75408, 754.4572), within 0.001 units of its stored position."
			),
			"license": "NOASSERTION", "attribution": "vpxtool export of the retained table",
		},
		{
			"id": SECOND_TABLE_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_uri_path(SECOND_TABLE_RELATIVE_PATH)}",
			"original_filename": SECOND_TABLE_FILENAME, "sha256": SECOND_TABLE_SHA256,
			"locator": (
				f"A second retained Big Hurt table ({SECOND_TABLE_BYTES:,} bytes, bounds 1000x2350) whose object names, bounds, "
				"trough and ramps differ from ninuzzu's. It never supplies a coordinate; each object its own script binds is "
				"compared with the placed one."
			),
			"license": "NOASSERTION", "attribution": "Unnamed table author", "rights": "NOASSERTION",
		},
		{
			"id": SECOND_SCRIPT_SOURCE, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/{_uri_path(SECOND_EXTRACTION_RELATIVE_PATH)}/script.vbs",
			"original_filename": "script.vbs", "sha256": SECOND_SCRIPT_SHA256,
			"locator": "The script embedded in the second table: coil callbacks (lines 18-69), switch handlers (lines 225-292) and UpdateLamps (lines 516-591), which name the object compared for each address",
			"license": "NOASSERTION", "attribution": "Unnamed table author", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.big-hurt.archive-script-bindings", "script.vbs lines 18-756, controller bindings", "archive-script-bindings.md", "manual", "curator, read from the extracted script"),
			],
		},
		{
			"id": SECOND_EXTRACTION_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{_uri_path(SECOND_EXTRACTION_MANIFEST_RELATIVE_PATH)}", "sha256": SECOND_EXTRACTION_MANIFEST_SHA256,
			"locator": f"Retained {VPXTOOL_VERSION} extraction of the second table, {SECOND_EXTRACTION_FILE_COUNT} files and {SECOND_EXTRACTION_TOTAL_BYTES:,} bytes, with the same kind of manifest; its images hold the bare-board scan",
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": UNDERSIDE_SOURCE, "kind": "human_review", "uri": f"{manuals}/pinside-images/market_98455_10.jpg", "revision": "Pinside classified ad 98455, photograph 10, acquired 2026-12-24",
			"sha256": UNDERSIDE_SHA256,
			"locator": (
				"Owner's 1688x3000 photograph of the complete wired underside, its front edge at the top: the lens holes, the lamp sockets "
				"on their brackets, the long lamp boards and the printed switch numbers. Two readers read the holes and sockets separately "
				"without table data (tools/seeds/gottlieb/frank-thomas-big-hurt-1995-underside.json)."
			),
			"license": "NOASSERTION; photograph retained locally only", "attribution": "Pinside contributor", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.big-hurt.underside-reads", "Every lens hole and lamp socket read on the photograph, with its fitted distance", "underside-reads.md", "mixed", "two independent readers without table data; table generated by the curator"),
			],
		},
		{
			"id": MEASURED_SOURCE, "kind": "human_review",
			"uri": f"external:pinmame-review-artifacts/{MEASURED_DIRECTORY}/manifest.json", "sha256": MEASURED_MANIFEST_SHA256,
			"acquired_at": "2026-12-25T21:28:57Z",
			"locator": (
				"Nine photographs from a Pinside topic and Pinside market listings: a second bare factory playfield and the wired undersides of "
				"five machines. README.md beside them gives each picture's page and reads.json a second reader's readings. "
				"tools/seeds/gottlieb/frank-thomas-big-hurt-1995-photo-register.json holds the pixel reads and "
				"tools/big_hurt_register.py measures the parts."
			),
			"license": "NOASSERTION", "attribution": "Pinside members", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.big-hurt.measured-photographs", "What the measured photographs show", "measured-photographs.md", "manual", "curator, read from the retained photographs"),
			],
		},
		{
			"id": BOARD_SCAN_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_uri_path(BOARD_SCAN_RELATIVE_PATH)}",
			"original_filename": "Playfield.jpg", "sha256": BOARD_SCAN_SHA256,
			"locator": (
				"A flat 3045x6488 scan of the bare factory playfield, with its printed legends, routed slots and drilled holes and no "
				"parts fitted, carried among the second table's images; no object of that table displays it. Independent readers "
				"read the centre of every insert, slot, cut-out and bumper opening used here without any table data "
				"(tools/seeds/gottlieb/frank-thomas-big-hurt-1995-board-scan.json)."
			),
			"license": "NOASSERTION", "attribution": "Premier Technology artwork; scan by an unnamed contributor", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.big-hurt.board-scan", "Every part read on the scan, with its fitted offset", "board-scan-reads.md", "mixed", "independent readers without table data; table generated by the curator"),
			],
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "original_filename": "gts3.vbs", "sha256": VPM_GTS3_SHA256,
			"locator": (
				"The VPinMAME script library the retained scripts load, retained with core.vbs (SHA-256 "
				f"{VPM_CORE_SHA256}). GTS3.VBS defines swLRFlip = 141, swLLFlip = 143, swTilt = -7 and GameOnSolenoid = 32 and "
				"writes the flipper addresses from the flipper keys in vpmKeyDown/vpmKeyUp; core.vbs defines sLRFlipper = 46 and "
				"sLLFlipper = 48 and the vpmNudge TiltSwitch pulse."
			),
			"license": "NOASSERTION", "attribution": "VPinMAME / Visual Pinball script-library maintainers", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.big-hurt.vpm-script-library", "gts3.vbs lines 21-123 and core.vbs lines 1120-2865", "vpm-script-library.md", "manual", "curator, read from the library files"),
			],
		},
	]


def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], **extra: Any) -> dict[str, Any]:
	device: dict[str, Any] = {
		"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address},
		"availability": availability, "provenance": provenance(*refs),
		"aliases": [{"namespace": "pinmame.switch" if group == "pinmame.input.switch" else ("pinmame.lamp" if group == "pinmame.output.lamp" else "pinmame.coil"), "value": str(address)}],
	}
	device.update(extra)
	return device


READ_PATH_NOTE = (
	" Big Hurt's game data sets no inverted-switch mask and gts3.c's xvia_0_a_r hands the CPU the complement of the "
	"matrix column, so public 1 is the closed contact the CPU sees: the matrix contact rests open and closes when the "
	"device is actuated."
)
EDGES_TEST_NOTE = (
	" In the Switch Edges Test, holding public {address} at 1 alone displayed SWITCH:{shown} and the ROM's name "
	"\"{name}\" (run switch-edges)."
)


def input_devices() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	core = (CORE_SOURCE, CONTROLLER_SOURCE)
	cabinet = {
		-8: ("Test (Diagnostic) Button", "service.test", "button", (
			"GTS3_SWDIAG on the cabinet port (internal column 0), read through dmd_u4_pb_r on VIA U4 PB3 without inversion. "
			"Every retained self-test run enters and steps the tests with it: two presses at 1 bring up TEST MODE and the "
			"menu, and each further press steps to the next self-test."
		), (RUNTIME_SOURCE,)),
		-7: ("Tilt", "cabinet.tilt", "tilt", (
			"GTS3_SWTILT on the cabinet port, read through dmd_u4_pb_r on VIA U4 PB4 without inversion. The third pulse at 1 "
			"in a scripted game showed TILT, turned the game-over relay (32) off and the tilt relay (31), the lightbox relay "
			"(26) and the glove relay (25) on (run multiball), so the ROM reads it active at 1. GTS3.VBS names it swTilt = -7. "
			"The retained tables set vpmNudge.TiltSwitch = 151 (ninuzzu's line 98), which is no address System 3 publishes, so "
			"their nudge tilt pulses nothing the ROM reads: a defect in those tables."
		), (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE, SCRIPT_SOURCE)),
		-6: ("Slam Tilt", "cabinet.slam-tilt", "tilt", (
			"GTS3_SWSLAM on the cabinet port, read through VIA U4 CA1 on the DMD generation. A pulse at 1 inside the Front "
			"Door Test ended the test (run front-door), so the ROM reads it active at 1. GTS3.VBS names it swSlamTilt = -6."
		), (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)),
	}
	for address, (label, role, switch_type, notes, refs) in cabinet.items():
		items.append(_device(
			f"switch.cabinet-{abs(address)}", label, "switch", "pinmame.input.switch", address, "used", core + refs,
			roles=[role], normally_closed=False,
			physical={"location": "coin door and cabinet", "switch_type": switch_type, "notes": notes},
			spatial=not_applicable("cabinet_or_service", *core),
		))
	items.append(_device(
		"switch.cabinet-5", "Communications Adapter Present", "virtual", "pinmame.input.switch", -5, "optional", core + (RUNTIME_SOURCE,),
		physical={
			"location": "CPU board auxiliary connector (optional communications adapter)",
			"notes": (
				"GTS3_SWPRIN, which PinMAME reads back into the printer status that aux1_r returns for the optional "
				"communications adapter (printer) on the CPU board's auxiliary connector: at 1 the status reads ready, at 0 "
				"not connected. It is not a matrix switch, and held at 1 inside the Switch Edges Test it put no SWITCH line of "
				"its own on the display (run switch-edges). A recreation without the adapter leaves it at 0."
			),
		},
		spatial=not_applicable("virtual", *core),
	))
	for address in MATRIX_ADDRESSES:
		identifier = f"switch.matrix-{address}"
		column, row = divmod(address, 10)
		if address in UNUSED_SWITCHES:
			items.append(_device(
				identifier, f"Not Used (Matrix Position {address})", "switch", "pinmame.input.switch", address, "unused",
				core + (RUNTIME_SOURCE,),
				physical={"notes": (
					f"Strobe {column}, return {row}." + EDGES_TEST_NOTE.format(address=address, shown=shown(address), name="(NOT USED)")
					+ " The ROM scans the position and calls it unused; no retained script writes it and the factory switch card prints no such number."
				)},
				spatial=not_applicable("unused", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		label = SWITCH_LABELS[address]
		notes = f"Strobe {column}, return {row}."
		if address in ROM_SWITCH_NAMES:
			if address in FLIP_SWNO:
				notes += (
					f" In the Switch Edges Test, holding the flipper button {143 if address == 82 else 141} at 1 displayed "
					f"SWITCH:{address} and the ROM's name \"{ROM_SWITCH_NAMES[address]}\" (run switch-edges)."
				)
			else:
				notes += EDGES_TEST_NOTE.format(address=address, shown=shown(address), name=ROM_SWITCH_NAMES[address])
		refs: tuple[str, ...] = core + (RUNTIME_SOURCE,)
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {}
		if address in ROM_RUNTIME:
			notes += f" {ROM_RUNTIME[address]}"
		if address in SCRIPT_WRITERS:
			notes += f" The retained table's script treats it as actuated at 1: {SCRIPT_WRITERS[address]}; bigus1's pinned script writes the same number."
			notes += f" The factory switch-location card prints SW {shown(address) if address >= 10 else address} at the part."
			refs += (SCRIPT_SOURCE, PINNED_SCRIPT_SOURCE, CARD_SOURCE)
		notes += READ_PATH_NOTE
		if address in OPTO_SWITCHES:
			physical["switch_type"] = "opto"
			notes += " The ROM's own name marks it as an opto; the matrix contact rests open by the read-path rule above, whatever the beam does."
		if address in CABINET_SWITCH_TYPES:
			physical["switch_type"] = CABINET_SWITCH_TYPES[address]
		if address == 4:
			notes += (
				" The Switch Edges Test names no line for it: Start is one of the self-tests' own controls. It started both "
				"scripted games once a credit was in. Lamp 1 is the button's lamp, which the Lamp Matrix Test names CREDIT "
				"BUTTON. GTS32_COMPORTS calls it START1, and GTS3.VBS writes it from the start key."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		if address == 5:
			notes += (
				" A service button inside the coin door. Closing it in attract mode showed GAME FEATURES = NORMAL, SPECIAL/REPLAY "
				"= NORMAL, EXTRA BALL = NORMAL and CLOSE DOOR TO BEGIN PLAY while the front door switch (6) was at 0; Start then began a game (run "
				"tournament-door). With 6 at 1, the closed door, it did nothing (run front-door-level)."
			)
		if address == 6:
			notes += (
				" The ROM reads 1 as the closed door: with it at 0, closing the tournament switch (5) twice brought up CLOSE DOOR TO "
				"BEGIN PLAY; moving it to 1 while 5 was held removed that screen, moving it back to 0 restored it, and with it at "
				"1 closing 5 did nothing, before and after (run front-door-level). So the closed door holds the contact closed and "
				"the contact is open while the door is open. The game took coins at either level (run tournament-door held it at 1 "
				"while coining; run gameplay left it at 0). bigus1's pinned script agrees: its key to open the coin door writes 0 "
				"while pressed and 1 when released (lines 491 and 519). ninuzzu's script writes 1 only while its Front Door "
				"(Service) key is held (lines 379 and 388), so that table normally runs as if the door were open."
			)
			refs += (SCRIPT_SOURCE, PINNED_SCRIPT_SOURCE)
		if address in (0, 1, 2, 3):
			notes += (
				f" The Front Door Test counts it as coin chute {address + 1} (run front-door). GTS3.VBS names it swCoin{address + 1}, "
				"and GTS32_COMPORTS rewrites it from a coin key only with PinMAME keyboard handling on."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		if address in FLIP_SWNO:
			button = 143 if address == 82 else 141
			notes += (
				f" The driver declares FLIP_SWNO(82,83) with no FLIP_SOL, so core_updateSw copies the {'left' if address == 82 else 'right'} "
				f"flipper button from PinMAME's flipper column (public {button}) into this switch on every update; it cannot be "
				f"driven directly, because a host write here is overwritten on the next update. Drive {button}. The retained "
				f"tables also write {address} from the flipper key (ninuzzu's lines 375-376), a defect with no effect."
			)
			refs += (SCRIPT_SOURCE, VPM_LIBRARY_SOURCE)
		if address in SWITCH_OBJECTS:
			name = SWITCH_OBJECTS[address]
			notes += f" Placed at the retained table's {object_label(name)}, which its script binds to this address." + check_note(name)
			if address in SWITCH_PROXIES:
				notes += " Both tables model the switch as a ball sitting in that kicker." + UNSEEN_CONTACT_NOTE
			extra["spatial"] = located(identifier, "sensor", [name], force_observed=address in SWITCH_PROXIES)
			refs = merge_refs(refs, *object_refs(name))
		elif address in SWITCH_PROJECTIONS:
			name, reason = SWITCH_PROJECTIONS[address]
			notes += f" {reason}" + check_note(name)
			if confirmed(name):
				notes += UNSEEN_CONTACT_NOTE
			extra["spatial"] = located(identifier, "sensor", [name], force_observed=True)
			refs = merge_refs(refs, *object_refs(name))
		if address in PLACEMENT_NOTES:
			notes += f" {PLACEMENT_NOTES[address]}"
			if address == 80:
				refs = merge_refs(refs, PHOTO_SOURCE, CARD_SOURCE)
		physical["notes"] = notes
		if address in CABINET_SWITCH_ROLES:
			extra["roles"] = [CABINET_SWITCH_ROLES[address]]
			physical["location"] = "coin door and cabinet" if address in (0, 1, 2, 3, 4, 5, 6) else "matrix copy of the cabinet flipper button"
			extra["spatial"] = not_applicable("cabinet_or_service", *core)
		extra["normally_closed"] = False
		if address in INITIAL_ACTIVE:
			extra["initial_active"] = True
		items.append(_device(identifier, label, "switch", "pinmame.input.switch", address, "used", refs, physical=physical, **extra))
	items += flipper_column_inputs()
	return items


FLIPPER_COLUMN = (
	(140, "CORE_SWLRFLIPEOSBIT", 0x01, "Lower Right", "right", "eos"),
	(141, "CORE_SWLRFLIPBUTBIT", 0x02, "Lower Right", "right", "button"),
	(142, "CORE_SWLLFLIPEOSBIT", 0x04, "Lower Left", "left", "eos"),
	(143, "CORE_SWLLFLIPBUTBIT", 0x08, "Lower Left", "left", "button"),
	(144, "CORE_SWURFLIPEOSBIT", 0x10, "Upper Right", "right", "eos"),
	(145, "CORE_SWURFLIPBUTBIT", 0x20, "Upper Right", "right", "button"),
	(146, "CORE_SWULFLIPEOSBIT", 0x40, "Upper Left", "left", "eos"),
	(147, "CORE_SWULFLIPBUTBIT", 0x80, "Upper Left", "left", "button"),
)


def flipper_column_inputs() -> list[dict[str, Any]]:
	core = (CORE_SOURCE, CONTROLLER_SOURCE)
	matrix = {"left": FLIP_SWNO[0], "right": FLIP_SWNO[1]}
	items: list[dict[str, Any]] = []
	for address, constant, bit, position, side, kind in FLIPPER_COLUMN:
		base = (
			f"PinMAME flipper switch column (internal column 15, which core_updateSw uses for GEN_GTS3), bit {constant} = "
			f"0x{bit:02X}, published at {address} through gts3_m2sw(15, row) = 140 + row."
		)
		if address in (141, 143):
			notes = (
				f"{base} This is the {side} cabinet flipper button as the ROM receives it. The driver declares FLIP_SWNO(82,83) "
				"with no FLIP_SOL, so with keyboard handling off (the LibPinMAME default) core_updateSw reads this bit as the host "
				f"wrote it, copies it into matrix switch {matrix[side]} on every update and fabricates the synthetic "
				f"{'45/46' if side == 'right' else '47/48'} flipper outputs from it while the game-over relay (32) is energized. "
				f"Drive this address, not {matrix[side]}. In the self-tests it is the menu's "
				f"{'select' if side == 'right' else 'step'} control (TEST MODE screen: L FLIPPER TO STEP, R FLIPPER TO SELECT). "
				+ (
					"Pressed in a scripted game it raised 45 and 46, turned the right plunger gate (16) off (run gameplay) and took "
					"the offered PLAYERS CHOICE award (run multiball)."
					if side == "right" else
					"Pressed in a scripted game it raised 47 and 48 and turned the right plunger gate (16) on (run gameplay)."
				)
				+ f" GTS3.VBS names it swL{'R' if side == 'right' else 'L'}Flip = {address} and writes it from the flipper key in "
				"vpmKeyDown/vpmKeyUp."
				+ (" The left button also works the upper left flipper." if side == "left" else "")
			)
			items.append({
				"id": f"switch.flipper-column-{address}",
				"label": f"{position} Flipper Button (PinMAME Flipper Column)",
				"kind": "switch",
				"binding": {"group": "pinmame.input.switch", "device": address},
				"availability": "used",
				"provenance": provenance(*core, RUNTIME_SOURCE, VPM_LIBRARY_SOURCE, SCRIPT_SOURCE),
				"aliases": [{"namespace": "pinmame.switch", "value": str(address)}],
				"roles": [f"flipper.lower.{side}.button"],
				"normally_closed": False,
				"physical": {"location": "cabinet flipper button", "switch_type": "button", "notes": notes},
				"spatial": not_applicable("cabinet_or_service", *core),
			})
			continue
		if kind == "eos":
			reason = (
				"locals.flipMask carries this end-of-stroke bit only when hw.flippers sets FLIP_EOS, and FLIP_SWNO(82,83) does "
				"not, so core_updateSw neither synthesizes it nor copies it anywhere: PinMAME models no end-of-stroke switch on "
				"this machine."
			)
		else:
			reason = (
				"core_updateSw copies only the two lower button bits into the matrix and the synthetic outputs; this upper-button "
				"bit would join locals.flipMask only if hw.flippers set the matching upper FLIP_SW bit, which FLIP_SWNO(82,83) "
				"does not. The upper left flipper has no button of its own."
			)
		reason += (
			" A host write survives in the column, but the ROM cannot read it there: xvia_0_a_r reads the matrix only through "
			"core_getSwCol with the twelve-bit lamp/switch strobe, which reaches internal columns 1-12."
		)
		items.append({
			"id": f"switch.flipper-column-{address}",
			"label": f"Unused Flipper Column {position} {'End-of-Stroke' if kind == 'eos' else 'Button'} ({address})",
			"kind": "switch",
			"binding": {"group": "pinmame.input.switch", "device": address},
			"availability": "unused",
			"provenance": provenance(*core),
			"aliases": [{"namespace": "pinmame.switch", "value": str(address)}],
			"physical": {"location": "internal public address space", "switch_type": "other", "notes": f"{base} {reason}"},
			"spatial": not_applicable("unused", *core),
		})
	return items


def solenoid_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	core = (CORE_SOURCE, CONTROLLER_SOURCE)
	for address in range(1, 33):
		driver = address - 1
		name = ROM_COIL_NAMES[address]
		notes = (
			f"The Relay & Solenoid Test names driver {driver} {name if name.startswith(chr(34)) else chr(34) + name + chr(34)}, and the credit button fired public {address} there "
			"(run solenoids; the displayed driver number is the public address minus one)."
		)
		refs = core + (RUNTIME_SOURCE,)
		identifier = f"device.{slug(SOLENOID_LABELS[address])}"
		if address in UNUSED_SOLENOIDS:
			items.append(_device(
				identifier, SOLENOID_LABELS[address], "coil", "pinmame.output.solenoid", address, "unused", refs,
				physical={"notes": notes + " The ROM calls the driver unused, neither scripted game fired it, and no retained script binds it."},
				spatial=not_applicable("unused", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		if address in SOLENOID_RUNTIME:
			notes += f" {SOLENOID_RUNTIME[address]}"
		if address in FUSE_CIRCUITS:
			notes += f" The machine's fuse card lists its circuit as {FUSE_CIRCUITS[address]}."
			refs += (FUSE_SOURCE,)
		if address in SOLENOID_CALLBACKS:
			notes += f" The retained table's script binds it to {SOLENOID_CALLBACKS[address]}."
			refs += (SCRIPT_SOURCE, PINNED_SCRIPT_SOURCE)
		if address in (1, 2, 3, 4):
			notes += (
				" The CPU fires it from its switch: the ROM, not a separate special-solenoid circuit, closes the loop, so a "
				"consumer only drives the switch. The script plays the sound here and kicks the ball with the table's own physics."
			)
		if address in FLASHER_SOLENOIDS:
			notes += (
				(" The ROM's name ends in #67, the flasher bulb;" if address in (20, 21, 22) else " The ROM names the domes on the two sides of the apron's card holder;")
				+ " PinMAME's bighurt block (gts3.c lines 692-693) models it as a #89 bulb among its 'Playfield & Backbox flashers'."
			)
		if address == 26:
			notes += " PinMAME's System 3 init types it as the 'A' relay: lightbox insert (backbox) illumination. The retained table turns its playfield GI collection off with it too, a table simplification."
		if address == 27:
			notes += " An optional cabinet accessory output: the retained script leaves its callback empty and neither scripted game fired it. bigus1's pinned script plays the knocker sound for it as well as for the knocker (30) (lines 220 and 223), a table defect: the ROM names the two separately."
			refs += (SCRIPT_SOURCE, PINNED_SCRIPT_SOURCE)
		if address == 31:
			notes += (
				" PinMAME's System 3 init types it as the 'T' relay, general illumination: energized, it switches the playfield "
				f"G.I. off. The placements are the {len(GI_BULBS)} bulb lights of the retained table's GI collection, which its "
				"TiltRelay switches with this relay. On the scan of the bare factory playfield 22 of them lie on a round lamp-socket "
				"hole, within 0.007 (normalized); Gi22 lies on none and Gi20 falls inside the right pop bumper opening. The scan shows further holes of that size, and without a manual "
				"no G.I. bulb count or wiring is known, so there is no quantity. The undersides show a socket at further holes, and the machines "
				"differ: at the left edge two have the bulb in the hole of emitter 5 and two in the next hole, 0.023 away, and one "
				"machine's hole of emitter 15 is empty. Sockets also stand at the holes of emitters 11 and 16, but beyond what the "
				"photographs' controls can prove."
			)
			refs += (VPX_TABLE_SOURCE, VPX_EXTRACTION_SOURCE, BOARD_SCAN_SOURCE)
		if address == 32:
			notes += (
				" PinMAME's System 3 init types it as the 'Q' relay, game on, and passes its state to core_updateSw as the "
				"flipper enable: the synthetic flipper outputs 45-48 follow the buttons only while it is on. GTS3.VBS names it "
				"GameOnSolenoid = 32."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		kind = "flasher" if address in FLASHER_SOLENOIDS else SOLENOID_KIND.get(address, "coil")
		availability = "optional" if address == 27 else "used"
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {}
		if address in CABINET_SOLENOIDS:
			physical["location"] = CABINET_SOLENOIDS[address]
			extra["spatial"] = not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE)
		elif address in FLASHER_LIGHTS:
			obj, text = FLASHER_LIGHTS[address]
			projected = address in FLASHERS_PROJECTED
			notes += f" {'Projected onto' if projected else 'Placed at'} {text}." + ("" if projected else check_note(obj))
			if projected:
				name, x, y = SECOND_CROSSED_FLASHERS[address]
				distance = photo_fit.distance((x / SECOND_WIDTH, y / SECOND_HEIGHT), norm(*object_point(obj)))
				notes += (
					f" The second retained table lights its Light {name} for this output, {distance:.4f} (normalized) away, beyond the "
					"0.025 limit; it too draws no bulb."
				)
			elif address in (18, 19):
				notes += " Both tables' lights are bare glows without a bulb, so the position is the dome's glow centre, not a socket."
			extra["spatial"] = located(identifier, "emitter", [obj], force_observed=projected)
			refs = merge_refs(refs, *object_refs(obj))
		elif address in SOLENOID_OBJECTS:
			obj, text = SOLENOID_OBJECTS[address]
			notes += f" Placed at {text}, the retained table's {object_label(obj)}." + check_note(obj)
			extra["spatial"] = located(identifier, "effect", [obj])
			refs = merge_refs(refs, *object_refs(obj))
		elif address == 31:
			physical["location"] = "relay in the cabinet or backbox; the placements are the playfield G.I. it switches"
			extra["spatial"] = located(identifier, "emitter", list(GI_BULBS))
		physical["notes"] = notes
		items.append(_device(
			identifier, SOLENOID_LABELS[address], kind, "pinmame.output.solenoid", address, availability, refs, physical=physical, **extra,
		))
	synthetic = {
		45: ("Synthetic Lower Right Flipper Power", 141), 46: ("Synthetic Lower Right Flipper Hold", 141),
		47: ("Synthetic Lower Left Flipper Power", 143), 48: ("Synthetic Lower Left Flipper Hold", 143),
	}
	for address, (label, button) in synthetic.items():
		items.append(_device(
			f"device.{slug(label)}", label, "virtual", "pinmame.output.solenoid", address, "used", core + (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE, SCRIPT_SOURCE),
			roles=["internal.synthetic-flipper"],
			physical={"notes": (
				f"PinMAME fabricates it from the flipper button at public {button} (core_updateSw, CORE_FIRSTLFLIPSOL = 45) while "
				"the game-over relay 32 is energized, and core_getAllSol publishes the power and hold outputs of a pair together. "
				"Big Hurt's flippers are cabinet-wired (FLIP_SWNO(82,83), no FLIP_SOL), so no CPU driver stands behind it. "
				f"Pressing {button} in the scripted game raised the pair (run gameplay). core.vbs names the hold output "
				f"s{'LR' if button == 141 else 'LL'}Flipper = {46 if button == 141 else 48}, and the retained table moves "
				+ ("the lower right flipper" if button == 141 else "both left flippers, lower and upper,")
				+ f" from it (line {198 if button == 141 else 199})."
			)},
			spatial=not_applicable("virtual", *core),
		))
	return items


def lamp_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	core = (CORE_SOURCE, CONTROLLER_SOURCE)
	for address in LAMP_ADDRESSES:
		column, row = divmod(address, 10)
		identifier = f"lamp.matrix-{address}"
		if address not in ROM_LAMP_NAMES:
			items.append(_device(
				identifier, f"Not Used (Lamp {address})", "lamp", "pinmame.output.lamp", address, "unused", core + (RUNTIME_SOURCE, PINNED_SCRIPT_SOURCE),
				physical={"notes": (
					f"Strobe {column}, row {row}. The Lamp Matrix Test steps through LAMP:{shown(address)} and names it (NOT USED); "
					"no retained script binds a lamp to it."
				)},
				spatial=not_applicable("unused", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		name = ROM_LAMP_NAMES[address]
		notes = (
			f"Strobe {column}, row {row}. In the Lamp Matrix Test LAMP:{shown(address)} blinks this public address while the "
			f"display names it {name} (run lamp-matrix); a quoted name is the insert's printed text."
		)
		if address in (26, 27):
			notes += " The ROM prints this name without its closing quote."
		refs = core + (RUNTIME_SOURCE,)
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {}
		if address == 1:
			notes += " The lamp in the cabinet's credit (Start) button; no retained script binds an object to it."
			physical["location"] = "cabinet"
			extra["spatial"] = not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE)
		elif address in UNPLACED_LAMPS:
			notes += f" {UNPLACED_LAMPS[address]}, so the lamp is not placed."
			refs += (SCRIPT_SOURCE, SECOND_SCRIPT_SOURCE)
		else:
			obj = f"Light{address}"
			if address in (91, 92, 93):
				notes += (
					f" The retained table's Lights({address}) array and bigus1's pinned script bind their Light {address} to it; the second "
					f"table binds its Flasher sprite F{address} (lines 585-587)."
				)
			else:
				notes += f" The retained table's Lights({address}) array, bigus1's pinned script and the second table all bind their Light {address} to it."
			if address in (10, 30):
				notes += " Its legend is not on the bare board: it lights a raised sign."
			elif address in (91, 92, 93):
				notes += " It lights one of the three scoreboard signs above the center ramp."
			elif address in (40, 41):
				notes += " It sits inside the pop bumper."
			elif address in (85, 86, 87):
				notes += " It lights a baseball insert before the drop targets."
			elif address in (50, 51):
				notes += " The board's printed legends show the second table has lamps 50 and 51 swapped."
			notes += (" Placed at the insert on the bare-board scan, not at the retained table's" if obj in BOARD_PLACED else " Placed at the retained table's") + f" Light {obj}." + check_note(obj)
			extra["spatial"] = located(identifier, "emitter", [obj])
			refs = merge_refs(refs, PINNED_SCRIPT_SOURCE, SECOND_SCRIPT_SOURCE, *object_refs(obj))
		physical["notes"] = notes
		items.append(_device(identifier, LAMP_LABELS[address], "lamp", "pinmame.output.lamp", address, "used", refs, physical=physical, **extra))
	for address in range(120, 128):
		name = ROM_AUX_NAMES[address]
		notes = (
			f"Auxiliary driver board output {address - 120}: Big Hurt declares hw.lampCol = 5, so gts3.c's xvia_1_b_w writes VIA U5 "
			"port B into lampMatrix[12], published at 120-127, and PinMAME's bighurt block (gts3.c lines 694-695) calls them 'Aux "
			"board flashers' and models their brightness as #89 bulbs, where the ROM's names give #67. The Aux Driver Test names "
			f"driver {address - 120} \"{name}\" and the credit button blinked public {address} there (run aux-drivers); the Lamp "
			"Check self-test flashes 120-127 with the lamps. The second table and bigus1's script bind them to solenoid numbers "
			"PinMAME never publishes or not at all, so in those tables they never light: a table defect."
		)
		refs = core + (RUNTIME_SOURCE, SCRIPT_SOURCE, SECOND_SCRIPT_SOURCE)
		extra = {}
		if address in AUX_LIGHTS:
			obj = AUX_LIGHTS[address]
			notes += f" Placed at the retained table's Light {obj}, which its AddBurst list lights from this address (lines 537-551)."
			extra["spatial"] = located(f"lamp.aux-{address}", "emitter", [obj])
			refs = merge_refs(refs, *object_refs(obj))
		else:
			notes += f" The retained table draws it only as the Flasher sprite F{address - 119}, a render helper with no bulb, so it is not placed."
			refs += (VPX_TABLE_SOURCE, VPX_EXTRACTION_SOURCE)
		items.append(_device(f"lamp.aux-{address}", AUX_LABELS[address], "flasher", "pinmame.output.lamp", address, "used", refs, physical={"notes": notes}, **extra))
	return items


def displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd", "label": "128x32 dot-matrix display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32,
		"physical_location": "cabinet_or_service",
		"spatial": not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE),
		"provenance": provenance(CORE_SOURCE, RUNTIME_SOURCE),
	}]


def mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, actuators: list[int], sensors: list[int], behavior: str, *refs: str) -> dict[str, Any]:
		return {
			"id": identifier, "label": label, "kind": kind, "actuators": [f"device.{slug(SOLENOID_LABELS[address])}" for address in actuators],
			"sensors": [f"switch.matrix-{address}" for address in sensors], "behavior": behavior, "provenance": provenance(*refs),
		}

	m = (RUNTIME_SOURCE, SCRIPT_SOURCE, PINNED_SCRIPT_SOURCE)
	return [
		mechanism(
			"mechanism.trough", "Outhole, trough and ball release", "kicker", [29, 28], [24, 14],
			"The machine holds four balls (the power-up screen reads Install 4 Balls). The tested startup state has TROUGH (14) and "
			"OUTHOLE (24) both closed, as with three balls in the trough and the fourth in the outhole: both harness games set them "
			"to 1 within 0.02 s of PinMAME reporting that it runs. Which ball position the machine's own 14 senses is not shown. "
			"ninuzzu's table and the second table make it the release position; bigus1's script makes it the third position of its "
			"ball stack. The tables also start differently. ninuzzu's InitTrough creates four balls and writes 14 and 24 to 1 "
			"after Controller.Run (lines 88, 160 and 210-217). bigus1's script gives its stack four balls and stages a separate "
			"ball at Drain (lines 312-328); when that ball falls back in, Drain_Hit adds it and the stack closes 24 (lines "
			"596-599). The second table's stack starts with three balls and 24 open (lines 149-153). At Start the ROM fired BALL "
			"RELEASE (28), which feeds a ball to the shooter lane, and 1.0-1.1 s later OUTHOLE (29), which kicks the waiting ball "
			"into the trough. In one game 29 rose 0.04 s before the host opened 24, in the other 0.02 s after; whether the ROM "
			"needs 24 closed at Start was not tested. It fired 28 again when it started a multiball and when it served the third ball, and after a "
			"drain that left the trough short it showed Ball missing or stuck / Place 1 ball in outhole (runs gameplay, "
			"multiball).",
			*m, SECOND_SCRIPT_SOURCE,
		),
		mechanism(
			"mechanism.shooter-lane", "Shooter lane kicker, lifting ramp and plunger gate", "kicker", [5, 14, 16], [20],
			"The ball waits on SHOOTER LANE ROLLOVER (20) for a manual plunger; SHOOTER LANE KICKER (5) launches it for the player "
			"(the rule sheet calls it a combo plunger). The retained table models SHOOTER LANE RAMP LIFT (14) as a ramp in the "
			"lane that lies down at rest, so a plunged ball climbs onto the raised rail that carries it across to the upper left "
			"flipper for the skill shot (IPDB counts three ramps; the rule sheet: the plunged ball is fed to the upper left "
			"flipper), and that lifts out of the way while 14 is on, so the ball stays in the lane below and reaches the top of "
			"the playfield. The ROM pulsed 5 and 14 when the second multiball ball closed 20 (run multiball). RIGHT PLUNGER GATE "
			"(16, the fuse card's top right plunger) drops a post at the top right while it is on; at rest the post is up. During "
			"the scripted game the ROM turned 16 on with the left flipper button and off with the right (run gameplay).",
			*m, RULES_SOURCE, FUSE_SOURCE,
		),
		mechanism(
			"mechanism.center-ramp", "Lifting center ramp, home run hole and scoreboard targets", "motorized", [12], [90, 91, 100, 87, 97],
			"A very wide metal ramp carries the ball over the Warning Track, a trench behind it. With its centre section down, a "
			"solid shot goes left into the Left Gap (LEFT RAMP opto, 90), straight into the home run hole behind it (HOME RUN "
			"opto, 100, below the playfield) or right into the Right Gap and Players Choice (RIGHT RAMP opto, 91). A weak shot "
			"drops into the trench and rolls left toward the left flipper or right to the pop bumpers. CENTER RAMP LIFT (12) "
			"raises the centre section and holds it up while it is on, which exposes the shots behind it: the BIG HURT sign, which "
			"swivels back when a ball hits it and drops the ball into the home run hole, and the large scoreboard targets beside it (87 and 97), which add GRAND SLAM "
			"letters. In play the ROM turned 12 on when the third drop target went down and off when the home run opto closed; "
			"starting a multiball turned it on too (runs gameplay, multiball).",
			*m, RULES_SOURCE,
		),
		mechanism(
			"mechanism.glove", "Moving baseball glove", "motorized", [25], [23, 117],
			"A baseball glove above the center ramp swings from side to side and blocks shots. GLOVE MOTOR RELAY (B) (25) runs its "
			"motor; the ROM turned it on at Start and again at the tilt. A weak hit closes GLOVE (23) and scored 100K, a solid "
			"one also pushes it to GLOVE, ALL THE WAY (117), a catch, worth 1.1M in the run (run gameplay; the rule sheet: a "
			"single 100K, a catch 1M). With the ramp raised the glove holds a caught ball and drops it on the other side. The "
			"retained table swings it 25 degrees each way and pulses 117 above a hit speed of 15; bigus1's script models a "
			"one-solenoid reversing motor of 70 positions. No switch reports the glove's position.",
			*m, RULES_SOURCE,
		),
		mechanism(
			"mechanism.3-bank", "3-bank drop targets with separate trips", "drop_target_bank", [8, 9, 10, 11], [7, 17, 27],
			"DROP TARGET #1-#3 (7, 17, 27) stand in a slanted bank right of the center ramp. 3 BANK RESET (8) raises all three and "
			"each trip coil (9, 10, 11) drops one target by itself. The ROM sets up the skill shot this way: at Start it reset "
			"the bank and tripped two targets, leaving one up. With all three down it fired 8 and raised the center ramp (run "
			"gameplay). Hold each switch at 1 while its target is down, however it fell. The harness only shows the ROM's answer to "
			"the three switches held by hand; it never wrote one after a trip. The holding comes from the scripts: ninuzzu's trips "
			"go through dtDrop.SolHit, and bigus1's ball hits through dtDropR.Hit (lines 547-549), and in core.vbs both leave the "
			"switch at 1 until the bank reset. On a ball hit ninuzzu's table only pulses it. The second table's hit handlers are named Sw25_Dropped, Sw26_Dropped and Sw27_Dropped (lines 252-254) "
			"while its targets are the walls sw7, sw17 and sw27, so a ball hit there reports nothing. bigus1's trip "
			"callbacks call DropSol_On (lines 561-589), which core.vbs implements as the bank reset, so they clear the switch and "
			"then drop the wall without setting it. All three are table defects.",
			*m, SECOND_SCRIPT_SOURCE, VPM_LIBRARY_SOURCE,
		),
		mechanism(
			"mechanism.holes-and-upkickers", "Left and right upkickers, Big Hurt pothole and the subways", "kicker", [7, 6, 13], [110, 21, 22, 101],
			"Three ball holds. The home run hole behind the center ramp drops the ball past the opto (100) into a subway that leads "
			"left to the LEFT UPKICKER (opto 110, coil 7), which throws it up onto the left habitrail. The Left Scoop is an "
			"inverted scoop on the playfield, not a hole: it turns the ball up past the SCOOP opto (101) onto the habitrail that "
			"feeds the upper left flipper. The Bullpen hole below the pop bumpers leads, in both retained tables and bigus1's script, "
			"through a subway to the RIGHT UPKICKER (21, coil 6), the right hole that starts rounds and feeds the right flipper; the "
			"rule sheet has the ball feed the right flipper after a pop bumper hit and roll to the right scoop otherwise. The Big "
			"Hurt pothole (HOLE KICKER, 22, coil 13) beside the Load Bases lane (106) kicks the ball down to the pop bumpers. In "
			"play the ROM fired 7 twice while 110 was held, 13 once while 22 was held, and 6 once, 2.3 s after 21 had opened again "
			"(run gameplay).",
			*m, SECOND_SCRIPT_SOURCE, RULES_SOURCE,
		),
		mechanism(
			"mechanism.captive-ball", "Captive ball lane", "other", [], [107],
			"A captive ball sits in its own lane at the left edge, just above the upper left flipper; it is a fifth ball that never "
			"joins the four in play. A ball shot at it drives it up the lane over CAPTIVE BALL ROLLOVER (107), and it rolls back "
			"down to rest below the rollover, so 107 is open at rest. The retained table creates the ball at its kicker CapBall "
			"(line 157), 0.038 of the playfield length below the rollover, and holds 107 at 1 only while the ball lies on it "
			"(lines 448-449). No coil moves it. The right inlane lights it for a combo (rule sheet).",
			*m, RULES_SOURCE,
		),
		mechanism(
			"mechanism.loop-gate", "Loop with its top ball gate", "gate", [17], [80, 81, 106],
			"LEFT TOP (80) and RIGHT TOP (81) optos sit at the two sides of the loop behind the playfield. At rest TOP BALL GATE "
			"(17) stops a ball coming round from the right at the top, and it falls into the Load Bases lane (106) or the Big Hurt "
			"pothole (22); the rule sheet describes the lit Big Hurt Shot so. When the ball crossed 81 the ROM opened the gate to "
			"let it go round, and closed it once the ball crossed 80 (run gameplay). Both tables model the gate open while 17 is on.",
			*m, SECOND_SCRIPT_SOURCE, RULES_SOURCE,
		),
		mechanism(
			"mechanism.cpu-fired-coils", "Pop bumpers and slingshots", "other", [1, 2, 3, 4], [10, 11, 12, 13],
			"Two pop bumpers (switches 10 and 11, coils 1 and 2) and two slingshots, which the ROM calls kicking rubbers (switches 12 "
			"and 13, coils 3 and 4). System 3 has no special-solenoid circuit: the CPU reads each switch and fires its coil, so a "
			"consumer drives only the switch. Three quick pulses of each switch fired the coil on one or two of them (run "
			"gameplay), which PinMAME's four-frame solenoid smoothing could explain. Each bumper hit also flashed 22, and it "
			"steps the Bullpen award. The rule sheet notes that holding both flipper buttons stops the bumpers; that was not run.",
			*m, RULES_SOURCE,
		),
		mechanism(
			"mechanism.flippers", "Three flippers on two buttons, cabinet-wired", "other", [32], [82, 83],
			"Two flippers at the bottom and one at the upper left, all of normal size (rule sheet; the fuse card gives each its own "
			"fuse). The left button works both left flippers. The cabinet buttons fire them through the flipper circuit while the "
			"GAME OVER RELAY (Q, 32) is energized, so no CPU driver appears for them in the solenoid test; PinMAME fabricates "
			"45-48 from the buttons at 141 and 143 while 32 is on. The ROM reads the buttons at matrix switches 82 and 83, which "
			"core_updateSw copies from 143 and 141, and uses them to choose awards.",
			*m, VPM_LIBRARY_SOURCE, RULES_SOURCE, FUSE_SOURCE,
		),
		mechanism(
			"mechanism.relays-and-cabinet", "Relays, knocker and coin meter", "other", [26, 31, 30, 27], [],
			"The LIGHTBOX RELAY (A, 26) switches the backbox lightbox illumination and the TILT RELAY (T, 31) the playfield G.I., "
			"which goes out while it is energized (PinMAME's System 3 init types them as the A and T relays). The ROM energizes both "
			"in its opening show and at a tilt, and pulses 31 as an effect in play. The KNOCKER (30) is in the cabinet, and "
			"TICKET/COIN METER (27) drives an optional ticket dispenser or coin meter.",
			*m, CORE_SOURCE,
		),
	]


def relationships() -> list[dict[str, Any]]:
	return [
		{
			"id": f"relationship.flipper-column-{button}-to-matrix-{target}", "kind": "direct",
			"source": f"switch.flipper-column-{button}", "destination": f"switch.matrix-{target}",
			"provenance": provenance(CORE_SOURCE, RUNTIME_SOURCE),
		}
		for button, target in ((141, FLIP_SWNO[1]), (143, FLIP_SWNO[0]))
	]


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


COVERAGE_MISSING = ["spatial_placement"]


@lru_cache(maxsize=1)
def measured() -> dict[str, dict[str, Any]]:
	"""The placements the photographs measure, by placement id."""
	return big_hurt_register.places(big_hurt_register.measure(big_hurt_register.load(), board_fit()))


def _measured_note(item: dict[str, Any]) -> str:
	largest = max(check["offset"] for check in item["checks"])
	count = len(item["checks"])
	if item["page"] == "board-ch":
		text = f"where a second bare factory playfield shows it, and {'one underside shows' if count == 1 else f'{count} undersides show'} the part within {largest:.4f} of there"
	else:
		text = f"where one underside shows it, and {'another shows' if count == 1 else f'{count} others show'} it within {largest:.4f} of there"
	if "extrapolation" in item:
		text += (
			f". It lies beyond the controls of a photograph that settles it ({extrapolation_figures(item['extrapolation'])}); the two "
			f"differ by {item['extrapolation']['disagreement']:.4f}"
		)
	return text


# What the undersides show at the measured parts that need more than a socket in a hole.
MEASURED_REMARKS = {
	"switch.matrix-14.sensor": "The lever's end stands at the right end of the slot in the wood, with SW 14 printed beside it.",
	"switch.matrix-24.sensor": "The lever's end stands in the open channel in front of the flippers, with SW 24 printed beside it; on two machines a ball rests there.",
	"device.shooter-lane-kicker.effect": "That is the short bar of the kicker's arm at the front end of the shooter lane, where it meets the ball.",
	"device.outhole-kicker.effect": "The coil itself, printed 26451, stands in the same channel to the right, at about (0.61, 0.95).",
	"device.pop-bumper-area-flasher.emitter": "The underside shows the lens with its lamp cup at the edge.",
	"lamp.aux-123.emitter": "The socket hangs in its own round hole behind the glove.",
	**{f"lamp.matrix-{address}.emitter": "Its lamp is soldered on a long lamp board that covers the insert; only the edge of the lens shows beside the board." for address in (24, 26, 27)},
	**{f"lamp.matrix-{address}.emitter": "Its lamp is soldered on the long lamp board over the insert, between two joints that lie there." for address in (33, 34)},
	"lamp.matrix-53.emitter": "The lamp's bracket crosses the lens; the harness hides its socket.",
}


def apply_photographs(definition: dict[str, Any], result: dict[str, dict[str, Any]]) -> None:
	"""Move every placement the photographs measure to where they show it, and validate it."""
	located_items = {
		item["id"]: (device, item) for collection in ("inputs", "outputs") for device in definition[collection]
		for item in (device.get("spatial") or {}).get("placements", [])
	}
	missing = sorted((set(result) | set(MEASURED_REMARKS)) - set(located_items))
	if missing:
		raise RuntimeError(f"Big Hurt photographs name unknown placements: {missing}")
	several: list[str] = []
	for name, place in result.items():
		device, item = located_items[name]
		if item["provenance"]["status"] != "observed":
			raise RuntimeError(f"Big Hurt placement {name} is already validated")
		moved = photo_fit.distance((item["x"], item["y"]), (place["x"], place["y"]))
		item.update(x=place["x"], y=place["y"], provenance=provenance(VPX_EXTRACTION_SOURCE, BOARD_SCAN_SOURCE, MEASURED_SOURCE))
		device["provenance"]["source_refs"] = list(merge_refs(tuple(device["provenance"]["source_refs"]), BOARD_SCAN_SOURCE, MEASURED_SOURCE))
		if all(other["provenance"]["status"] == "validated" for other in device["spatial"]["placements"]):
			device["spatial"]["status"] = "validated"
		if len(device["spatial"]["placements"]) > 1:
			several.append(f"{name.rsplit('.', 1)[1]} ({place['x']}, {place['y']}): {_measured_note(place)}")
			continue
		notes = device["physical"]["notes"]
		for before, after in (
			("Placed at the insert on the bare-board scan, not at", "The bare-board scan shows the insert away from"), ("Placed at the retained table's", "The retained table has it at its"), ("Placed at", "The scripts' part is"),
			("so the scan's position is used", "where the photographs put it too"), (PROJECTION_NOTE, "."), ("; the position stays observed.", "."),
		):
			notes = notes.replace(before, after)
		if "acts_on" in place:
			notes += f" The placement is that of {place['acts_on']}, the switch it kicks the ball off: {_measured_note(place)}."
		else:
			notes += f" Its placement is {_measured_note(place)}."
		notes += f" That is {moved:.4f} from the " + ("scan's position." if name in ("lamp.matrix-85.emitter", "lamp.matrix-86.emitter") else "table's object.")
		if name in MEASURED_REMARKS:
			notes += f" {MEASURED_REMARKS[name]}"
		device["physical"]["notes"] = notes
	relay = located_items["device.tilt-relay-t.emitter.1"][0]
	relay["physical"]["notes"] += " Measured on photographs, by placement number: " + "; ".join(several) + ". The other placements stay observed."


def build() -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Frank Thomas' Big Hurt", "manufacturer": "Gottlieb", "year": 1995, "kind": "physical_pinball",
			"model_number": "745", "ipdb_id": 3591, "opdb_id": "G4kzN-MQpYx",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx", "provenance": provenance(VPX_TABLE_SOURCE, status="observed")},
		},
		"coverage": {
			"status": STATUS,
			"missing": COVERAGE_MISSING,
			"dimensions": {
				"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated",
				"physical_wiring": "unknown", "mechanisms": "observed", "variant_coverage": "validated",
				"recreation_knowledge": "validated", "display_inventory": "validated", "spatial_placement": "observed",
			},
		},
		"controller": {"platform": "pinmame.gts3", "hardware_generation": "0x20000000000", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": input_devices(),
		"outputs": solenoid_outputs() + lamp_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": source_records(),
		"knowledge": {"path": KNOWLEDGE_PATH, "status": "complete"},
		"conflicts": [],
	}
	apply_photographs(definition, measured())
	identifiers = [device["id"] for device in definition["inputs"] + definition["outputs"]]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"Big Hurt device identifiers are not unique: {duplicates}")
	labels = [device["label"] for device in definition["outputs"] if device["binding"]["group"] == "pinmame.output.lamp"]
	repeated = sorted({label for label in labels if labels.count(label) > 1})
	if repeated:
		raise RuntimeError(f"Big Hurt lamp labels are not unique: {repeated}")
	cited = {ref for source in (definition["inputs"], definition["outputs"], definition["mechanisms"], definition["displays"], definition["relationships"]) for item in source for ref in item["provenance"]["source_refs"]}
	unknown = cited - {source["id"] for source in definition["sources"]}
	if unknown:
		raise RuntimeError(f"Big Hurt cites unknown sources: {sorted(unknown)}")
	return definition


def render_table_objects(definition: dict[str, Any]) -> str:
	"""The generated excerpt of every placed table object, its coordinate and its checks."""
	uses: dict[tuple[float, float], list[str]] = {}
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			group = {"pinmame.input.switch": "switch", "pinmame.output.solenoid": "coil", "pinmame.output.lamp": "lamp"}[device["binding"]["group"]]
			for placement in (device.get("spatial") or {}).get("placements", []):
				uses.setdefault((placement["x"], placement["y"]), []).append(
					f"{group} {device['binding']['device']} (" + ("placed on photographs instead" if placement["id"] in measured() else placement["provenance"]["status"]) + ")"
				)
	moved = ", ".join(f"{name} ({', '.join(str(v) for v in norm(*object_point(name)))})" for name in BOARD_PLACED)
	lines = [
		"# Big Hurt retained-table objects",
		"",
		f"Source: `{TABLE_FILENAME}` (SHA-256 `{TABLE_SHA256}`), {VPXTOOL_VERSION} extraction (manifest SHA-256 "
		f"`{EXTRACTION_MANIFEST_SHA256}`) and `export obj --units vpu` (SHA-256 `{OBJ_SHA256}`). Bounds {TABLE_BOUNDS}; "
		"normalized x = x/966, y = y/2140, rounded to six places.",
		"",
		"Each row is a placed object, the addresses placed on it with their status, its coordinate as read from the extraction (or "
		"the OBJ export for primitives whose stored position is not the part's centre), and the distance in the normalized space "
		f"to the object the second table (SHA-256 `{SECOND_TABLE_SHA256}`) binds to the same address. The normalized columns give the "
		f"placed position, which for three lights is the bare board's instead of the table's own: {moved}. The addresses marked \"placed on "
		"photographs instead\" are listed in `measured-photographs.md` and the spatial report.",
		"",
		"| Object | Addresses | x | y | Normalized x | Normalized y | Second table's object | Distance |",
		"| --- | --- | ---: | ---: | ---: | ---: | --- | ---: |",
	]
	for name in [*TABLE_POINTS, *MESH_POINTS]:
		x, y = object_point(name)
		point = placed_point(name)
		if point not in uses:
			continue
		second = second_offset(name)
		other = f"{SECOND_POINTS[name][0]} `{SECOND_OBJECT_NAMES[name]}`" if second is not None else ("none bound" if name in SECOND_UNBOUND else "not compared")
		lines.append(f"| {object_label(name)} | {', '.join(uses[point])} | {x} | {y} | {point[0]} | {point[1]} | {other} | {'' if second is None else f'{second:.4f}'} |")
	return "\n".join(lines) + "\n"


def render_board_reads() -> str:
	"""The generated excerpt of every part read on the bare-board scan."""
	seed = load_json(BOARD_SCAN_PATH)
	checks = board_checks()
	lines = [
		"# Reads on the bare-board scan",
		"",
		f"Source: `images/Playfield.jpg` of the second retained table's extraction (SHA-256 `{BOARD_SCAN_SHA256}`), a flat "
		f"{seed['image']['width']}x{seed['image']['height']} scan of the bare factory playfield with its printed legends, slots and "
		"holes. Independent readers read each pixel on the scan without any table data; the retained table's object was matched "
		"afterwards.",
		"",
		"Offset is the distance in the normalized space between the read, mapped by a homography fitted on every control at least "
		f"{HOLD_OUT} away from the part, and the table object. \"Enclosed\" says whether the part lies inside the hull of those "
		f"controls and the board's side edges, which meet the table's x bounds within {EDGE_LIMIT}. A part is confirmed when it is "
		f"enclosed, its offset is at most {AGREEMENT_LIMIT} and the second table's bound object, where it binds one, is as close. For "
		f"the {len(SECOND_OVERRULED)} parts marked \"overruled\" the table object meets the board within {OVERRULE_LIMIT} while the second table's lies "
		"beyond the limit from the board itself: " + "; ".join(f"{name}: {why}" for name, why in SECOND_OVERRULED.items()) + ". "
		f"{', '.join(BOARD_PLACED)} are placed where the scan shows the insert, and there the second table is compared with the scan.",
		"",
		"| Part on the scan | Pixel | Table object | Control | Offset | Enclosed | Second table | Confirmed |",
		"| --- | --- | --- | --- | ---: | --- | ---: | --- |",
	]
	for read in seed["reads"]:
		if read["kind"] == "reference":
			continue
		entry = checks[read["object"]]
		second = "none bound" if entry["second_offset"] is None else f"{entry['second_offset']:.4f}" + (" (overruled)" if entry["overruled"] else "")
		lines.append(
			f"| {read['part']} | {read['pixel'][0]:g}, {read['pixel'][1]:g} | {read['object']} | {'yes' if read['control'] else 'no'} | "
			f"{entry['offset']:.4f} | {'yes' if entry['enclosed'] else 'no'} | {second} | {'yes' if entry['confirmed'] else 'no'} |"
		)
	lines += ["", "Reads that only serve as controls: " + "; ".join(
		f"{read['part']} at {read['pixel'][0]:g}, {read['pixel'][1]:g} ({read['object']})" for read in seed["reads"] if read["kind"] == "reference"
	) + "."]
	return "\n".join(lines) + "\n"


def render_underside_reads() -> str:
	"""The generated excerpt of every lens hole and lamp socket read on the underside photograph."""
	seed = load_json(UNDERSIDE_PATH)
	lines = [
		"# Reads on the underside photograph",
		"",
		f"Source: photograph 10 of Pinside classified ad 98455 (SHA-256 `{UNDERSIDE_SHA256}`), {seed['image']['width']}x{seed['image']['height']}, a "
		"complete wired playfield from below with its front edge at the top.",
		"",
		seed["method"],
		"",
		"Distances are normalized. One homography maps the photograph onto the placed inserts; each part is checked with itself left "
		f"out of the fit. A part counts only when its two readings lie within {READING_LIMIT} pixels, and it confirms a lamp when it is "
		f"enclosed by the checked points and every distance is at most {AGREEMENT_LIMIT}.",
		"",
		"| Insert | Hole, both readings | Socket, both readings | Hole distance | Socket distance | Enclosed | Confirms the lamp |",
		"| --- | --- | --- | ---: | ---: | --- | --- |",
	]
	checks = underside_checks()

	def pixels(value: list[list[int]] | None, missing: str) -> str:
		return "; ".join(f"{x}, {y}" for x, y in value) if value else missing

	for read in seed["reads"]:
		entry = checks[read["object"]]
		outcome = "yes" if entry["confirmed"] else "no" if entry["read_alike"] else f"no, the readings lie {entry['spread']:g} pixels apart"
		lines.append(
			f"| {read['object']} | {pixels(read.get('hole'), 'hidden')} | {pixels(read.get('socket'), 'on a lamp board')} | "
			+ " | ".join(f"{entry['offsets'][kind]:.4f}" if kind in entry["offsets"] else "" for kind in ("hole", "socket"))
			+ f" | {'yes' if entry['enclosed'] else 'no'} | {outcome} |"
		)
	holes = "; ".join(f"{hole['part']} at {hole['pixel'][0]}, {hole['pixel'][1]} (scan {hole['scan'][0]}, {hole['scan'][1]})" for hole in seed["front_holes"])
	edges = "; ".join(f"{side}: " + ", ".join(f"({x}, {y})" for x, y in points) for side, points in seed["board_edges"].items())
	lines += [
		"",
		f"Front holes, which land within {EDGE_LIMIT} of the same holes on the bare-board scan: {holes}.",
		"",
		f"Points on the board's side edges, which land within {EDGE_LIMIT} of the same edges on the scan: {edges}.",
	]
	return "\n".join(lines) + "\n"


SPATIAL_BLOCKERS = [
	"No factory location drawing is retained: IPDB lists the English manual as limited by copyright and no other copy was "
	"found. The machine's printed switch-location card confirms each switch number, part and side, but the only photograph of "
	"it is too distorted near the top to check a position.",
	"The two retained tables disagree by more than 0.025 on the loop, ramp, home run and scoop optos (80, 81, 90, 91, 100, 101), the "
	"scoreboard targets (87, 97), the plunger gate post (16), the flashers 18-21 (0.07-0.13 apart) and the lamps 10 and 30, and the bare "
	"board does not settle them.",
	"The optos, the scoreboard and dome lamps, the raised signs, the gates and the glove are not on the bare board, and nothing else "
	"retained can check them. The undersides show SHOOTER LANE ROLLOVER (20) only as a long leaf switch whose end is hidden, and the "
	"ball release coil (28), printed 26451, in the cut-out at (0.86, 0.95), but not where it meets the ball.",
	"No source shows where the contacts of the slingshots (12, 13), the upkickers (21, 110) and the hole kicker (22) sit; they are "
	"projected onto the opening.",
	"The undersides show the lamp of 33 inserts. For lamps 2-4, 6 and 7 a lamp board covers the insert, but which of its solder joints "
	"carry the lamp cannot be told; for 20-23, 25, 50, 65, 75 and 82 no lamp could be read, mostly because the harness or a bracket is in the way; and two sockets stand under the "
	"insert of 83, where one may be flasher 21. Those placements are projections onto the lit part. Apart from flashers 120 and 123, "
	"the tables draw no bulb for the dome, sign and flasher lights either.",
	"Lamps 94-97 (ramp lamps) are bound by no table; lamps 42-47 (roof lamps) and auxiliary flashers 121 and 124 are drawn only "
	"as sprites, so none is placed.",
	"Flashers 20 and 21 are projected onto the inserts whose legends the ROM's names quote; the table crosses them, and nothing "
	"shows whether the flasher bulbs sit under those inserts.",
	f"Solenoid 31 (Tilt Relay, playfield G.I.): the {len(GI_BULBS)} placements are the bulb lights the table's TiltRelay switches. "
	"Undersides show the socket of 11 of them. For 11 and 16 the photographs' controls do not reach far enough, a mechanism or the harness "
	"hides the others, one lies on no hole, and the machines put the bulb of 5 in two different holes. The board has further holes of "
	"that size, so the bulb count and which bulbs the relay feeds stay unknown.",
]


def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	located_inputs, located_outputs, omitted_inputs, omitted_outputs = [], [], [], []
	na_inputs: dict[str, list[int]] = {}
	na_outputs: dict[str, list[dict[str, Any]]] = {}
	statuses: dict[str, int] = {}
	placement_count = 0
	for collection, located_list, omitted in (("inputs", located_inputs, omitted_inputs), ("outputs", located_outputs, omitted_outputs)):
		for device in definition[collection]:
			binding: Any = device["binding"]["device"] if collection == "inputs" else {"group": device["binding"]["group"], "address": device["binding"]["device"]}
			spatial = device.get("spatial")
			if spatial is None:
				omitted.append(binding)
			elif spatial["status"] == "not_applicable":
				(na_inputs if collection == "inputs" else na_outputs).setdefault(spatial["reason"], []).append(binding)
			else:
				located_list.append(binding)
				for item in spatial["placements"]:
					placement_count += 1
					statuses[item["provenance"]["status"]] = statuses.get(item["provenance"]["status"], 0) + 1

	def output_key(item: dict[str, Any]) -> tuple[str, int]:
		return (item["group"], item["address"])

	checks = board_checks()
	moved = {
		("lamp" if device["binding"]["group"] == "pinmame.output.lamp" else item["role"], device["binding"]["device"])
		for device in definition["outputs"] for item in (device.get("spatial") or {}).get("placements", []) if item["id"] in measured() and device["binding"]["device"] != 31
	}
	return {
		"format": "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": MACHINE_ID,
		"status": "observed",
		"blockers": SPATIAL_BLOCKERS,
		"coordinate_convention": {
			"space": "playfield",
			"source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": "x/966; 0=left, 1=right",
			"y": "y/2140; 0=rear/backglass, 1=apron/player",
		},
		"extraction": {"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "source_ref": VPX_EXTRACTION_SOURCE},
		"source_hashes": {
			"embedded_script_sha256": SCRIPT_SHA256, "table_sha256": TABLE_SHA256, "obj_export_sha256": OBJ_SHA256,
			"second_table_sha256": SECOND_TABLE_SHA256, "board_scan_sha256": BOARD_SCAN_SHA256, "underside_photograph_sha256": UNDERSIDE_SHA256,
		},
		"board_scan_check": {
			"agreement_limit": AGREEMENT_LIMIT, "hold_out": HOLD_OUT, "parts": len(checks),
			"confirmed": sorted(name for name, entry in checks.items() if entry["confirmed"]),
			"unconfirmed": sorted(name for name, entry in checks.items() if not entry["confirmed"]),
			"overruled_second_table": dict(SECOND_OVERRULED), "placed_from_the_scan": {name: list(checks[name]["position"]) for name in BOARD_PLACED},
			"largest_enclosed_offset": max(entry["offset"] for entry in checks.values() if entry["enclosed"]),
		},
		"underside_check": {
			"agreement_limit": AGREEMENT_LIMIT, "reading_limit_pixels": READING_LIMIT, "edge_limit": EDGE_LIMIT,
			"confirmed": sorted(name for name, entry in underside_checks().items() if entry["confirmed"]),
			"unconfirmed": sorted(name for name, entry in underside_checks().items() if not entry["confirmed"]),
			"largest_confirmed_offset": max(value for entry in underside_checks().values() if entry["confirmed"] for value in entry["offsets"].values()),
		},
		"photograph_check": {"source_ref": MEASURED_SOURCE, **big_hurt_register.report(seed := big_hurt_register.load(), big_hurt_register.measure(seed, board_fit()))},
		"placement_count": placement_count,
		"placement_status_counts": dict(sorted(statuses.items())),
		"resolved_input_addresses": sorted(located_inputs),
		"resolved_output_bindings": sorted(located_outputs, key=output_key),
		"not_applicable_inputs": {reason: sorted(values) for reason, values in sorted(na_inputs.items())},
		"not_applicable_outputs": {reason: sorted(values, key=output_key) for reason, values in sorted(na_outputs.items())},
		"omitted_inputs": sorted(omitted_inputs),
		"omitted_outputs": sorted(omitted_outputs, key=output_key),
		"projections": (
			[{"group": "pinmame.input.switch", "address": address, "reason": reason} for address, (_, reason) in sorted(SWITCH_PROJECTIONS.items())]
			+ [
				{"group": "pinmame.input.switch", "address": address, "reason": f"Projected onto the hole, {object_label(SWITCH_OBJECTS[address])}; no source shows the contact itself."}
				for address in sorted(SWITCH_PROXIES)
			]
			+ [{"group": "pinmame.output.solenoid", "address": address, "reason": f"Coil placed at {text} ({object_label(obj)})."} for address, (obj, text) in sorted(SOLENOID_OBJECTS.items()) if ("effect", address) not in moved]
			+ [{"group": "pinmame.output.solenoid", "address": address, "reason": f"Projected onto {FLASHER_LIGHTS[address][1]}."} for address in sorted(FLASHERS_PROJECTED)]
			+ [
				{"group": "pinmame.output.solenoid", "address": address, "reason": f"Projected onto the lit part at {FLASHER_LIGHTS[address][1]}; the table draws no bulb."}
				for address in sorted(set(FLASHER_LIGHTS) - FLASHERS_PROJECTED) if ("emitter", address) not in moved
			]
			+ [
				{"group": "pinmame.output.lamp", "address": address, "reason": f"Projected onto the lit part at Light Light{address}; the table draws no bulb."}
				for address in sorted(set(ROM_LAMP_NAMES) - set(UNPLACED_LAMPS) - {1}) if not socket_shown(f"Light{address}") and ("lamp", address) not in moved
			]
			+ [
				{"group": "pinmame.output.lamp", "address": address, "reason": f"Projected onto the lit part at Light {name}; the table draws no bulb."}
				for address, name in sorted(AUX_LIGHTS.items()) if bulbless(name)
			]
		),
		"excluded_object_classes": [
			"Flasher sprites (L42-L47, L91b-L93b, F2, F5 and the F<n>a/F<n>b overlays): a sprite is a render helper, not a socket",
			"Light<n>a doubles the script fades with Light<n>",
			"Lights F20 and F21, which the table crosses against the printed inserts",
			"The second table's coordinates: they only check the placed ones",
			"Cabinet, side-blade and backbox objects",
		],
		"unresolved": [],
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	scan, under = report["board_scan_check"], report["underside_check"]
	lines = [
		"# Frank Thomas' Big Hurt (Gottlieb, 1995) spatial review",
		"",
		f"Status: {report['status']}. The machine record stays `partial` at `machines/partial/gottlieb/frank-thomas-big-hurt-1995.json`; "
		f"its spatial dimension stays open because of the {len(report['blockers'])} spatial blockers below.",
		"",
		f"The geometry source is ninuzzu's retained `{TABLE_FILENAME}`, SHA-256 `{TABLE_SHA256}` (embedded script SHA-256 "
		f"`{SCRIPT_SHA256}`). Bounds are `{TABLE_BOUNDS}`; every coordinate is x/966 and y/2140, rounded to at most six places. "
		"`evidence/excerpts/gottlieb.frank-thomas-big-hurt.1995/vpx-table-objects.md` lists each placed object, and the curator's "
		"`verify_retained_table` re-derives every coordinate from the retained extractions and OBJ export.",
		"",
		"## Evidence decisions",
		"",
		"- A placement is the table object the script binds to the address, or a documented projection onto the part a coil moves.",
		f"- The check is a flat scan of the bare factory playfield (SHA-256 `{BOARD_SCAN_SHA256}`) that the second retained table "
		"carries among its images without displaying it. Independent readers read inserts, slots, cut-outs and holes on it "
		"without table data; `tools/seeds/gottlieb/frank-thomas-big-hurt-1995-board-scan.json` holds every read, and "
		"`board-scan-reads.md` its fitted offset.",
		f"- One homography maps the scan onto the table. Each part is checked with every control within {scan['hold_out']} of it "
		f"left out. A position is `validated` only when the part lies inside the hull of the remaining controls and the board's side "
		f"edges, its read lands within {scan['agreement_limit']} of the table object, and the second table's own bound object is as close. {len(scan['confirmed'])} "
		f"of {scan['parts']} read parts pass; the largest enclosed offset is {scan['largest_enclosed_offset']:.4f}.",
		f"- For {len(scan['overruled_second_table'])} parts ({', '.join(scan['overruled_second_table'])}) the second table disagrees, but the placed object meets the part's own opening or "
		f"printed legend on the board within {OVERRULE_LIMIT} and the second table's does not meet it within {AGREEMENT_LIMIT}, so the board settles them.",
		f"- Lamps 85-87: the table's lights lie 0.022-0.024 from the baseball inserts of the board. They are placed where the scan shows the inserts, "
		"which the second table's lights meet within 0.005.",
		"- The second table never moves a coordinate. For switches 107 and 116 its script's handlers name no object in the table, so "
		"it takes no side there; the scan's slot and the factory switch card settle them.",
		"- A light without a bulb mesh marks an insert, dome or sign, not a socket. Its placement stays `observed` even where the scan "
		"confirms the insert, unless an underside photograph also shows its socket or lamp board there.",
		f"- The underside photograph (SHA-256 `{UNDERSIDE_SHA256}`) shows a complete wired playfield. Two readers read its lens holes and "
		"lamp sockets separately, without table data, and `underside-reads.md` lists both readings. Fitted on the other lens holes, "
		f"{len(under['confirmed'])} of {len(under['confirmed']) + len(under['unconfirmed'])} inserts have their hole and socket within {under['agreement_limit']}, the farthest socket at "
		f"{under['largest_confirmed_offset']:.4f}; a bracket holds the bulb at a slant, so the ring sits beside the hole. The position stays the insert's.",
		f"- {len(measured())} more placements are measured on photographs by `tools/big_hurt_register.py`: a second bare board or an underside gives "
		"the place, an underside of another machine must show the part there within 0.02, and a second reader read the undersides without the "
		"positions. `measured-photographs.md` says what they show; `photograph_check` in the JSON report has every figure.",
		"- Apart from lamps 85-87 and the placements measured on photographs, coordinates stay the geometry table's; the scan only confirms them.",
		"- Primitives whose stored position is not the part's centre (the glove and the two lifting ramps) are placed at the centre "
		"of their world-space mesh from `vpxtool export obj --units vpu`.",
		"- Backbox and cabinet devices take controlled `not_applicable` records.",
		"",
		"## Read parts not confirmed",
		"",
	]
	checks = board_checks()
	for name in scan["unconfirmed"]:
		entry = checks[name]
		reasons = []
		if not entry["enclosed"]:
			reasons.append("outside the other controls")
		if entry["offset"] > AGREEMENT_LIMIT:
			reasons.append("the read is beyond the limit")
		if entry["second_offset"] is not None and entry["second_offset"] > AGREEMENT_LIMIT:
			reasons.append(f"the second table's object is {entry['second_offset']:.4f} away")
		lines.append(f"- {name} ({entry['part']}): offset {entry['offset']:.4f}; {', '.join(reasons)}")
	lines += ["", "## Measured on photographs", "", "| Placement | Position | Shown by | Checks | Largest offset | Beyond the controls |", "| --- | --- | --- | --- | ---: | --- |"]
	for name, item in report["photograph_check"]["measured"].items():
		beyond = f"{extrapolation_figures(item['extrapolation'])}; apart {item['extrapolation']['disagreement']:.4f}" if "extrapolation" in item else ""
		lines.append(f"| `{name}` | {item['x']}, {item['y']} | {item['page']} | {', '.join(check['page'] for check in item['checks'])} | {item['largest_offset']:.4f} | {beyond} |")
	for name, part in report["photograph_check"]["follow_a_measured_part"].items():
		lines += ["", f"`{name}` takes the position of `{part}`."]
	lines += ["", "## Explicit projections", ""]
	for entry in report["projections"]:
		short = {"pinmame.input.switch": "Switch", "pinmame.output.solenoid": "Solenoid", "pinmame.output.lamp": "Lamp"}[entry["group"]]
		lines.append(f"- {short} {entry['address']}: {entry['reason']}")
	lines += [
		"",
		"## Counts",
		"",
		f"- Placements: {report['placement_count']} ({', '.join(f'{k} {v}' for k, v in report['placement_status_counts'].items())})",
		f"- Located input addresses: {len(report['resolved_input_addresses'])}",
		f"- Located output bindings: {len(report['resolved_output_bindings'])}",
		f"- Inputs with an omitted spatial key: {len(report['omitted_inputs'])}",
		f"- Outputs with an omitted spatial key: {len(report['omitted_outputs'])}",
	]
	for reason, values in report["not_applicable_inputs"].items():
		lines.append(f"- Inputs with a controlled `{reason}` record: {len(values)}")
	for reason, values in report["not_applicable_outputs"].items():
		lines.append(f"- Outputs with a controlled `{reason}` record: {len(values)}")
	lines += ["", "## Excluded table objects", ""] + [f"- {entry}" for entry in report["excluded_object_classes"]]
	lines += ["", "## Blockers", ""] + [f"- {blocker}" for blocker in report["blockers"]]
	lines += [
		"",
		"## Promotion decision",
		"",
		"Every controller address is enumerated with a semantic disposition taken from the ROM's own service tests, the mechanisms "
		"are covered, and polarity is settled for every switch by the read path and, for the front door, by a ROM probe. Promotion to `author_ready` is refused because of "
		"the blockers above, so `coverage.missing` is `[\"spatial_placement\"]`. The instruction manual's switch, lamp and coil "
		"location drawings would close most of them.",
		"",
	]
	return "\n".join(lines)


def knowledge_note() -> str:
	"""The recreation note, kept as a pinned seed."""
	return KNOWLEDGE_SEED_PATH.read_bytes().decode("utf-8")


def generated_excerpts(root: Path = ROOT) -> dict[Path, str]:
	"""The generated excerpts; their text does not depend on the excerpt digests the definition records."""
	directory = root / EXCERPT_DIRECTORY.relative_to(ROOT)
	placed = {"inputs": input_devices(), "outputs": solenoid_outputs() + lamp_outputs()}
	return {
		directory / "vpx-table-objects.md": render_table_objects(placed), directory / "board-scan-reads.md": render_board_reads(),
		directory / "underside-reads.md": render_underside_reads(),
	}


def generate(root: Path = ROOT) -> Path:
	stale = root / STALE_DEFINITION_PATH.relative_to(ROOT)
	if stale.exists():
		if STATUS != "author_ready":
			raise RuntimeError(f"refusing to replace the author-ready Big Hurt definition with a {STATUS} one: {stale}")
		stale.unlink()
	for path, text in generated_excerpts(root).items():
		write_text(path, text)
	definition = build()
	write_json(root / DEFINITION_PATH.relative_to(ROOT), definition)
	write_json(root / SEED_PATH.relative_to(ROOT), definition)
	report = build_spatial_report(definition)
	write_json(root / SPATIAL_REPORT_PATH.relative_to(ROOT), report)
	write_text(root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT), render_spatial_report(report))
	write_text(root / KNOWLEDGE_PATH, knowledge_note())
	return root / DEFINITION_PATH.relative_to(ROOT)


def check(root: Path = ROOT) -> None:
	if (root / STALE_DEFINITION_PATH.relative_to(ROOT)).exists():
		raise RuntimeError(f"Big Hurt is recorded {STATUS} but a stale artifact exists at {STALE_DEFINITION_PATH}")
	for path, text in generated_excerpts(root).items():
		if not path.is_file() or path.read_bytes() != text.encode("utf-8"):
			raise RuntimeError(f"Big Hurt generated excerpt drifted from its deterministic curator: {path}")
	definition = build()
	report = build_spatial_report(definition)
	expected = {
		DEFINITION_PATH: canonical_bytes(definition), SEED_PATH: canonical_bytes(definition), SPATIAL_REPORT_PATH: canonical_bytes(report),
		SPATIAL_REPORT_MARKDOWN_PATH: render_spatial_report(report).encode("utf-8"),
		ROOT / KNOWLEDGE_PATH: knowledge_note().encode("utf-8"),
	}
	for path, content in expected.items():
		actual = root / path.relative_to(ROOT)
		if not actual.is_file() or actual.read_bytes() != content:
			raise RuntimeError(f"Big Hurt artifact drifted from its deterministic curator: {actual}")
	print("Big Hurt definition, seed, excerpts, spatial report and knowledge note match the deterministic curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator, the definition, and the pinned seed")
	mode.add_argument("--regenerate", action="store_true", help="Write the definition, the pinned seed, the generated excerpts, the spatial report and the knowledge note")
	args = parser.parse_args()
	if args.check:
		check(ROOT)
	else:
		print(f"Wrote {generate(ROOT)}")


if __name__ == "__main__":
	main()
