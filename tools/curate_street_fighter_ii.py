"""Curate the physical Gottlieb Street Fighter II (1993) machine definition.

The builder is side-effect free and deterministic: every reviewed label is a literal here, so regeneration reproduces
the canonical definition, its pinned seed and the spatial report byte for byte without reading the external evidence
roots. ``--check`` refuses drift, and ``--regenerate`` is the only path that writes them.

Street Fighter II is a Gottlieb System 3 DMD machine (``GEN_GTS3``, ``mGTS3DMDS``). Its three drivers are all declared
``INITGAME2(..., DMD, FLIP8283, 4, SNDBRD_GTS3, 5)``: the cabinet port flagged ``0x8000`` (coins 0-3, Start 4, Tournament 5 and
Front Door 6), cabinet-wired flippers copied into matrix switches 82 and 83 from PinMAME's flipper column (public 143 and 141), and
``hw.lampCol = 5``, which adds the auxiliary driver board's eight flashers on lamps 120-127. The ROM's own service tests name every switch,
lamp and solenoid, and a harness run of each pairs the name with the public address it drives or reads
(``evidence/runtime/gts3/street-fighter-ii-sfight2-service-tests.json``). The instruction manual has the same names, and the wiring, coils, fuses and
bulbs; ``tools/seeds/gottlieb/street-fighter-ii-1993-manual.json`` holds them and ``tools/gts3_manual.py`` applies them.

Playfield positions are those of the retained VPX table, whose embedded script binds every controller address as the pinned
script does; ``verify_retained_table`` re-derives each literal from the retained extraction.
``tools/street_fighter_ii_register.py`` compares them with photographs of a real machine, and ``apply_photographs`` validates the
ones these confirm. The manual's plain playfield drawing settles some more (``street-fighter-ii-1993-drawing.json``). The rest stay ``observed``.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text

if str(Path(__file__).resolve().parent) not in sys.path:
	sys.path.insert(0, str(Path(__file__).resolve().parent))

import gts3_manual
import street_fighter_ii_register


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.street-fighter-ii.1993"
PARTIAL_PATH = ROOT / "machines/partial/gottlieb/street-fighter-ii-1993.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/gottlieb/street-fighter-ii-1993.json"
STATUS = "partial"
DEFINITION_PATH = AUTHOR_READY_PATH if STATUS == "author_ready" else PARTIAL_PATH
STALE_DEFINITION_PATH = PARTIAL_PATH if STATUS == "author_ready" else AUTHOR_READY_PATH
SEED_PATH = ROOT / "tools/seeds/gottlieb/street-fighter-ii-1993.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/gottlieb/street-fighter-ii-1993.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/gottlieb/street-fighter-ii-1993.md"
KNOWLEDGE_PATH = "knowledge/gottlieb/street-fighter-ii-1993.md"
EXCERPT_DIRECTORY = ROOT / "evidence/excerpts" / MACHINE_ID
RUNTIME_EVIDENCE_PATH = ROOT / "evidence/runtime/gts3/street-fighter-ii-sfight2-service-tests.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-gts3"
IDENTITY_SOURCE = "identity.gottlieb.street-fighter-ii.1993"
RUNTIME_SOURCE = "runtime.street-fighter-ii.sfight2-service-tests"
SCRIPT_SOURCE = "vpx-script.street-fighter-ii-vpw-1-1"
VPM_LIBRARY_SOURCE = "vpm-script-library.gts3-vbs"
VPM_LIBRARY_URI = "external:pinmame-review-artifacts/vpm-script-libs/gts3.vbs"
VPM_GTS3_SHA256 = "66c329fa86e97d2f10a8036a9a6527be6a67ce59bb3591962aa1c8a9da101314"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"

SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
SCRIPT_FILENAME = "Street Fighter II (Gottlieb 1993) VPW 1.1.vbs"
SCRIPT_SHA256 = "d0f3ab2af7fcfaebaeb22ea2ebed88cca7f20524699a91a0cf02866d808c2a01"
IPDB_PAGE_SHA256 = "7d3bb4f764f0d6dc6fb1121e0a8a3db9d691694672d24f61939d4d15f10379a1"

# The retained table, under the working root's vpx-sources.
VPX_TABLE_SOURCE = "vpx-table.street-fighter-ii-vpw-1-1"
VPX_EXTRACTION_SOURCE = "vpx-extraction.street-fighter-ii-vpw-1-1"
VPX_DIRECTORY = Path("gottlieb/street-fighter-ii-1993/vpw-1.1")
TABLE_FILENAME = "Street Fighter II (Gottlieb 1993) VPW 1.1.vpx"
TABLE_RELATIVE_PATH = VPX_DIRECTORY / "source" / TABLE_FILENAME
TABLE_SHA256 = "c53df537c0f1fdca2a43fa2a6363bfe961cc5a2fa0df176bb0714011c1286d28"
TABLE_BYTES = 517021696
# The embedded script as vpxtool extracts it (184,926 bytes).
EMBEDDED_SCRIPT_SHA256 = "ced68eba6a6e09e6c0664c2e77fe829308b225991240fcd6cd775ad10136893b"
EXTRACTION_RELATIVE_PATH = VPX_DIRECTORY / "extracted-vpxtool"
EXTRACTION_MANIFEST_RELATIVE_PATH = VPX_DIRECTORY / "extracted-vpxtool.manifest.json"
EXTRACTION_FILE_COUNT = 1932
EXTRACTION_TOTAL_BYTES = 1808208014
# SHA-256 of the canonical manifest bytes, so a changed extraction with a refreshed manifest is refused.
EXTRACTION_MANIFEST_SHA256 = "db0dde8915af539964bffd2ff352ed21f6f03c3fc759fae13924c4af7ed648eb"
VPXTOOL_VERSION = "vpxtool git:v0.33.3"

# Photographs of real machines and parts, retained under the review-artifacts root with their pages and digests.
PHOTOGRAPH_DIRECTORY = "gottlieb.street-fighter-ii.1993/machine-photographs-2027-01-01"
PHOTOGRAPH_MANIFEST_SHA256 = "3fbcd4d17a95cc1ea2f358163e2134b3e05de325f6bec19388ada9c806791492"
PHOTOGRAPH_SOURCE = "photographs.street-fighter-ii.2027-01-01"

# The instruction manual: page images of a public scan, and two readings of its plain playfield drawing.
MANUAL_SOURCE = "manual.gottlieb.street-fighter-ii.operation"
MANUAL_URI = "https://www.scribd.com/document/413307342/Gottlieb-Street-Fighter-2"
MANUAL_DIRECTORY = "by-machine/gottlieb.street-fighter-ii.1993/scribd-413307342"
MANUAL_MANIFEST_SHA256 = "b65fee4a31596f5b0205f2eb75ee88a381fabf38fe22cf263e8217ca588d0923"
DRAWING_SOURCE = "drawing-readings.street-fighter-ii.2027-01-01"
FACTS_PATH = ROOT / "tools/seeds/gottlieb/street-fighter-ii-1993-manual.json"
DRAWING_PATH = ROOT / "tools/seeds/gottlieb/street-fighter-ii-1993-drawing.json"

PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2162.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2162"

# (left, right) in the driver's own FLIP_SWNO macro order (FLIP8283).
FLIP_SWNO = (82, 83)

DRIVER_IDS = ("sfight2", "sfight2a", "sfight2b")
DRIVER_COMPATIBILITY = {
	"sfight2": (
		"identical",
		"Root driver (gprom.bin, CRC 299ad173, and dsprom.bin, CRC e565e5e9), declared INITGAME2(sfight2, DMD, FLIP8283, 4, SNDBRD_GTS3, 5) in pinned "
		"src/wpc/gts3games.c lines 419-427. Its power-up screen reads Street Fighter II / (Install 4 Balls) / Game #735, ID #000000 / GPROM "
		"CHECKSUM-A094; 735 is IPDB's model number for the machine. Every game run here was made with it, and the known-working "
		"script loads it (cGameName = \"sfight2\").",
	),
	"sfight2a": (
		"compatible",
		"Revision 1 of the program ROM (gprom1.bin, CRC 5b42c332) with another display ROM (dsprom2.bin, CRC 80eb7513), the same sound ROMs and the same "
		"declaration (gts3games.c lines 429-437). Its power-up screen ends in GPROM CHECKSUM-A48E. Run here through its Lamp Matrix, Relay & Solenoid, "
		"Switch Matrix and Aux Driver tests: every address has the same name as in sfight2. Its rules were not compared.",
	),
	"sfight2b": (
		"compatible",
		"Revision 2 of the program ROM (gprom2.bin, CRC 26d24c06) with the display ROM of revision 1, the same sound ROMs and the same declaration "
		"(gts3games.c lines 439-447). Its power-up screen ends in GPROM CHECKSUM-9FEF. Run here through its Lamp Matrix, Relay & Solenoid, Switch Matrix "
		"and Aux Driver tests: every address has the same name as in sfight2. Its rules were not compared.",
	),
}

# --- Switches. Public addresses are Gottlieb's own decimal numbers (gts3_sw2m): tens digit strobe, units digit return.
# ROM_SWITCH_NAMES is the name the Switch Matrix Test (self-test 5) displays while the host holds the address at 1; every other
# address but Start (4) reads (SPARE).
MATRIX_ADDRESSES = tuple(column * 10 + row for column in range(12) for row in range(8))
ROM_SWITCH_NAMES = {address: "(SPARE)" for address in MATRIX_ADDRESSES if address != 4} | {
	0: "LEFT COIN CHUTE #1", 1: "RIGHT COIN CHUTE #2", 2: "CENTER COIN CHUTE #3", 3: "COIN CHUTE #4", 5: "TOURNAMENT",
	6: "FRONT DOOR (SERVICE)", 10: "POP BUMPER", 11: "L. KICKING RUBBER", 12: "R. KICKING RUBBER", 13: "TOP LEFT HOLE",
	14: "TOP RIGHT HOLE", 15: "CAR HIT", 20: "INNER BRACELET TARGET", 21: "OUTHOLE", 22: "SHOOTER LANE ROLLOVER",
	30: "OUTER BRACELET TARGET", 31: "TROUGH", 32: "LOOP", 33: "B. L. UPKICKER", 34: "R. UPKICKER", 80: "L. TROUGH RAMP (OPTO)",
	81: "CAR SMASHED (OPTO)", 82: "LEFT FLIPPER", 83: "RIGHT FLIPPER", 90: "R. TROUGH RAMP (OPTO)", 91: "L. WIRE RAMP (OPTO)",
	92: "TOP LEFT TARGET (WH)", 93: "CENTER TARGET 1 (RED)", 94: "R.SIDE TARGET 1 (RED)", 95: "LEFT OUTLANE", 96: "RIGHT OUTLANE",
	100: "TOP LEFT RAMP (OPTO)", 101: "CENTR WIRE RAMP(OPTO)", 102: "TOP CENTER TARGET(WH)", 103: "CENTER TARGET 2 (WH)",
	104: "R.SIDE TARGET 2 (RED)", 105: "L. RETURN ROLLOVER", 106: "R. RETURN ROLLOVER", 110: "TOP RIGHT RAMP (OPTO)",
	111: "RIGHT WIRE RAMP(OPTO)", 112: "TOP RIGHT TARGET (WH)", 113: "CENTER TARGET 3 (RED)", 114: "TOP LEFT ROLLOVER",
	115: "TOP CENTER ROLLOVER", 116: "TOP RIGHT ROLLOVER",
}
SPARE_SWITCHES = frozenset(address for address, name in ROM_SWITCH_NAMES.items() if name == "(SPARE)")
SWITCH_LABELS = {
	0: "Coin Chute #1 (Left)", 1: "Coin Chute #2 (Right)", 2: "Coin Chute #3 (Center)", 3: "Coin Chute #4",
	4: "Credit Button (Start)", 5: "Tournament Button", 6: "Front Door (Service)", 10: "Pop Bumper", 11: "Left Kicking Rubber",
	12: "Right Kicking Rubber", 13: "Top Left Hole", 14: "Top Right Hole", 15: "Car Hit", 20: "Inner Bracelet Target", 21: "Outhole",
	22: "Shooter Lane Rollover", 30: "Outer Bracelet Target", 31: "Trough", 32: "Loop", 33: "Bottom Left Upkicker",
	34: "Bottom Right Upkicker", 80: "Left Trough Ramp Opto", 81: "Car Smashed Opto", 82: "Left Flipper (Matrix Copy)",
	83: "Right Flipper (Matrix Copy)", 90: "Right Trough Ramp Opto", 91: "Left Wire Ramp Opto", 92: "Top Left Target",
	93: "Center Target #1 (Left)", 94: "Right Side Target #1 (Upper)", 95: "Left Outlane", 96: "Right Outlane", 100: "Top Left Ramp Opto",
	101: "Center Wire Ramp Opto", 102: "Top Center Target", 103: "Center Target #2 (Middle)", 104: "Right Side Target #2 (Lower)",
	105: "Left Return Rollover", 106: "Right Return Rollover", 110: "Top Right Ramp Opto", 111: "Right Wire Ramp Opto",
	112: "Top Right Target", 113: "Center Target #3 (Right)", 114: "Top Left Rollover", 115: "Top Center Rollover", 116: "Top Right Rollover",
}
OPTO_SWITCHES = frozenset({80, 81, 90, 91, 100, 101, 110, 111})
CABINET_SWITCH_ROLES = {
	0: "cabinet.coin", 1: "cabinet.coin", 2: "cabinet.coin", 3: "cabinet.coin", 4: "cabinet.start", 5: "service.tournament",
	6: "cabinet.coin-door", 82: "cabinet.flipper", 83: "cabinet.flipper",
}
CABINET_SWITCH_TYPES = {4: "button", 5: "button"}
# What the ROM did with the address at 1 outside the Switch Matrix Test.
ROM_RUNTIME = {
	0: "the Front Door Test counted a coin on chute 1 for each pulse at 1 (run front-door), and two pulses gave one credit in attract mode (run gameplay)",
	1: "the Front Door Test counted a coin on chute 2 for the pulse at 1 (run front-door)",
	2: "the Front Door Test counted a coin on chute 3 for the pulse at 1 (run front-door)",
	3: "the Front Door Test counted a coin on chute 4 for the pulse at 1 (run front-door)",
	4: "with one credit a pulse at 1 started a game (run gameplay)",
	10: "closing it during a game fired its coil (1), flashed 16, LIGHTSTRIP, and scored 3,000 (run gameplay)",
	11: "closing it during a game fired its coil (2) and flashed 19, LEFT FLIPPER (run gameplay)",
	12: "closing it during a game fired its coil (3) and flashed 23, RIGHT FLIPPER (run gameplay)",
	13: "held at 1 during a game it made the ROM fire its coil (10) until the host opened it again (runs gameplay, upkickers)",
	14: "held at 1 during a game it made the ROM fire its coil (11) until the host opened it again (runs gameplay, upkickers)",
	15: "during the car crunch each pulse at 1 flashed 15 and changed the picture of the car on the display (run car); outside it a pulse scored nothing (run gameplay)",
	20: "a pulse at 1 during a game scored 100,000, and while the bracelet countdown ran it doubled the value and then awarded it, 9,040,000 (run bracelet-inner)",
	21: "the ROM fired the outhole coil (29) while it was at 1 with the ball in play or drained (runs gameplay, tilt, multiball)",
	22: "every ball was served with it at 1 while the ball lay in the shooter lane, and the game-over relay (32) went on then (runs gameplay, shots)",
	30: "a pulse at 1 during a game scored 10,000, and while the bracelet countdown ran it awarded the value itself, 4,520,000 (run bracelet-outer)",
	31: "the ROM released a ball (28) with it at 1, and it opens when that ball has left (run gameplay)",
	32: "a pulse at 1 during a game showed NEXT SHOT - 2 MIL PER LOOP and scored 1,000,000 (run shots)",
	33: "held at 1 during a game it defeated the opponent whose arrow was lit and made the ROM fire its coil (4), twice 2 s apart while the host kept it closed (run car)",
	34: "held at 1 during a game it defeated the opponent whose arrow was lit and made the ROM fire its coil (5) (runs fighter, multiball)",
	80: "a pulse at 1 during a game defeated Sagat (runs gameplay, shots); in multiball it scored 100,000 (run multiball)",
	81: "a pulse at 1 during the car crunch ended it with Car Crunch Bonus 5,000,000 and lit WINNER (60) (run car); outside it a pulse scored nothing (run gameplay)",
	82: "with the left flipper button (143), which core_updateSw copies into it, at 1, the test menu stepped to its next line (run nvram-init)",
	83: "with the right flipper button (141), which core_updateSw copies into it, at 1, each self-test stepped to its next item (runs lamp-matrix, solenoids)",
	90: "a pulse at 1 during multiball scored 100,000 (run multiball)",
	91: "a pulse at 1 during a game opened the left plunger gate (6) and showed NEXT CHUN-LI - 10 MILLION (run shots)",
	92: "a pulse at 1 during a game scored 50,000 and set its lamp (54) blinking (runs gameplay, fighter)",
	93: "a pulse at 1 during a game scored 100 (run gameplay)",
	94: "a pulse at 1 during a game scored 1,000 and turned lamp 30 off; with 104 hit too, the next letter of FIGHTER lit (run fighter)",
	95: "a pulse at 1 during a game scored 100,000 (run gameplay)",
	96: "a pulse at 1 during a game scored 100,000 (run gameplay)",
	100: "a pulse at 1 during a game raised the left ramp flap (8) when that was down (run shots)",
	101: "a pulse at 1 during a game opened the right plunger gate (7), raised the right ramp flap (9) and showed GUILE / COMPLETE FOR EXTRA BALL (run shots)",
	102: "a pulse at 1 during a game scored 50,000 and set its lamp (55) blinking (runs gameplay, fighter)",
	103: "a pulse at 1 during a game scored 100 (run gameplay)",
	104: "a pulse at 1 during a game scored 1,000 and turned lamp 31 off; with 94 hit too, the next letter of FIGHTER lit (run fighter)",
	105: "a pulse at 1 during a game scored 10,000 (run gameplay)",
	106: "a pulse at 1 during a game scored 10,000 (run gameplay)",
	110: "a pulse at 1 during a game was followed by the right plunger gate (7) about two seconds later (run shots)",
	112: "a pulse at 1 during a game scored 50,000 and set its lamp (56) blinking (runs gameplay, fighter)",
	113: "a pulse at 1 during a game scored 100 (run gameplay)",
	114: "as the first switch after the plunge it started the bracelet countdown and the motor relay (25) without scoring (run shots)",
	115: "a pulse at 1 during a game scored 10,000 (run shots)",
	116: "a pulse at 1 during a game scored 100,000 (run shots)",
}
# The known-working script's writer for each playfield switch; the script-bindings excerpt gives the lines.
HIT_UNHIT = (13, 14, 22, 32, 33, 34, 80, 90, 91, 95, 96, 101, 105, 106, 110, 111, 114, 115, 116)
SCRIPT_WRITERS = {address: f"sw{address}_Hit writes 1 and sw{address}_UnHit 0" for address in HIT_UNHIT} | {
	address: f"sw{address}_Hit pulses it through its stand-up target routine STHit" for address in (92, 93, 94, 102, 103, 104, 112, 113)
} | {
	5: "the right MagnaSave key writes 1 on key down and 0 on key up", 10: "Bumper1_Hit pulses it", 11: "LeftSlingShot_Slingshot pulses it",
	12: "RightSlingShot_Slingshot pulses it", 15: "UpdateCar_Timer pulses it each time the ball under the window knocks the car on",
	20: "sw30_Hit pulses it", 21: "sw21_Hit writes 1, and sw31b_UnHit, the third trough place, writes 0", 30: "sw20_Hit pulses it",
	31: "sw31a_Hit writes 1 and sw31a_UnHit 0: it is 1 while the second place of the trough holds a ball",
	81: "UpdateCar_Timer pulses it when the car has been knocked 110 units from its place", 100: "sw100_Hit pulses it",
}

# --- Solenoids. ROM_COIL_NAMES[public] is the Relay & Solenoid Test's name for driver (public - 1).
ROM_COIL_NAMES = {
	1: "POP BUMPER", 2: "LEFT KICKING RUBBER", 3: "RIGHT KICKING RUBBER", 4: "BOTTOM LEFT UPKICKER", 5: "BOTTOM RIGHT UPKICKER",
	6: "LEFT PLUNGER GATE", 7: "RIGHT PLUNGER GATE", 8: "LEFT RAMP FLAP", 9: "RIGHT RAMP FLAP", 10: "TOP LEFT HOLE", 11: "TOP RIGHT HOLE",
	12: "(SPARE)", 13: "(SPARE)", 14: "CAR RESET", 15: "TOP LEFT 67", 16: "LIGHTSTRIP 67", 17: "BOTTOM LEFT 67", 18: "LEFT RAMP 67",
	19: "LEFT FLIPPER 67", 20: "BOTTOM RIGHT 67", 21: "CENTER RIGHT 67", 22: "TOP RIGHT 67", 23: "RIGHT FLIPPER 67", 24: "FLIPPER RELAY (S)",
	25: "MOTOR RELAY (B)", 26: "LIGHTBOX GI RELAY (A)", 27: "TICKET/COIN METER", 28: "BALL RELEASE", 29: "OUTHOLE", 30: "KNOCKER",
	31: "TILT RELAY (T)", 32: "GAME OVER RELAY (Q)",
}
SPARE_SOLENOIDS = frozenset(address for address, name in ROM_COIL_NAMES.items() if name == "(SPARE)")
SOLENOID_LABELS = {
	1: "Pop Bumper Coil", 2: "Left Kicking Rubber Coil", 3: "Right Kicking Rubber Coil", 4: "Bottom Left Upkicker Coil",
	5: "Bottom Right Upkicker Coil", 6: "Left Plunger Gate", 7: "Right Plunger Gate", 8: "Left Ramp Flap", 9: "Right Ramp Flap",
	10: "Top Left Hole Kicker", 11: "Top Right Hole Kicker", 12: "Not Used (Solenoid 12)", 13: "Not Used (Solenoid 13)", 14: "Car Reset",
	15: "Top Left Flasher", 16: "Lightstrip Flasher", 17: "Bottom Left Flasher", 18: "Left Ramp Flasher", 19: "Left Flipper Flasher",
	20: "Bottom Right Flasher", 21: "Center Right Flasher", 22: "Top Right Flasher", 23: "Right Flipper Flasher",
	24: "Flipper Relay (S)", 25: "Motor Relay (B)", 26: "Lightbox G.I. Relay (A)", 27: "Ticket/Coin Meter", 28: "Ball Release",
	29: "Outhole Kicker", 30: "Knocker", 31: "Tilt Relay (T)", 32: "Game Over Relay (Q)",
}
FLASHER_SOLENOIDS = frozenset(range(15, 24))
SOLENOID_KIND = {24: "relay", 25: "relay", 26: "relay", 31: "relay", 32: "relay"}
SOLENOID_CALLBACKS = {
	4: "SolOutSw33, which kicks the ball up out of Kicker sw33", 5: "SolOutSw34, which kicks the ball up out of Kicker sw34",
	6: "SolDiv1, which drops the wall Diverter1 while the output is on", 7: "SolDiv2, which drops the wall Diverter2 while the output is on",
	8: "SolDiv3, which swaps the left ramp's entrance from its lowered to its raised shape while the output is on",
	9: "SolDiv4, which swaps the right ramp's entrance from its lowered to its raised shape while the output is on",
	10: "SolOutSw13, which kicks the ball out of Kicker sw13", 11: "SolOutSw14, which kicks the ball out of Kicker sw14",
	14: "CarReset, which lets the car slide back to its place", **{n: f"Flasher{n}, which sets its light F{n}" for n in range(15, 24)},
	24: "SolRFlipper1, which enables the flipper in front of the car for the right flipper key and the car's movement",
	25: "SolSpinChunli, which turns the spinning flipper while the output is on and lets it run down when it goes off",
	26: "SolBG, which turns its backglass light gibg off while the relay is on", 27: "a coil sound",
	28: "SolRelease, which kicks the lead ball out of the trough at Kicker sw31o", 29: "SolTrough, which kicks the ball from Kicker sw21 into the trough",
	30: "Knocker, a knocker sound", 31: "GIState, which turns the table's G.I. off while the relay is on",
}
SOLENOID_RUNTIME = {
	1: "fired when its switch 10 closed during a game (run gameplay)", 2: "fired when its switch 11 closed during a game (run gameplay)",
	3: "fired when its switch 12 closed during a game (run gameplay)",
	4: "fired while its switch 33 was closed, after the ROM had shown its award (runs car, multiball), and in the ball search (run gameplay)",
	5: "fired while its switch 34 was closed (runs fighter, multiball), and in the ball search (run gameplay)",
	6: "went on for 3.2 s as the left wire ramp opto (91) closed, and in the ball search (runs gameplay, shots)",
	7: "went on for 3.2 s as the center wire ramp opto (101) closed and about 2 s after the top right ramp opto (110), and in the ball search (runs gameplay, shots)",
	8: "went on as the first ball was released and then alternated between on and off for seconds to minutes at a time (runs gameplay, shots, upkickers)",
	9: "went on with the center wire ramp opto (101), when multiball began and at other moments, for seconds to minutes at a time, and the motor relay (25) was off meanwhile (runs gameplay, shots, multiball)",
	10: "fired while its switch 13 was closed (runs gameplay, upkickers), and in the ball search (run gameplay)",
	11: "fired while its switch 14 was closed (runs gameplay, upkickers), and in the ball search (run gameplay)",
	14: "fired for about half a second at power-up and for about a second as the car crunch began, and again after the car had been smashed (run car)",
	15: "flashed on every car hit (15) (run car) and with the other eight playfield flashers as an opponent was defeated (run upkickers)",
	16: "flashed on the pop bumper (10) (run gameplay) and with the other eight playfield flashers as an opponent was defeated (run upkickers)",
	17: "flashed with the other eight playfield flashers as an opponent was defeated and as the bottom left upkicker kicked (run car)",
	18: "flashed with the other eight playfield flashers as an opponent was defeated (run upkickers)",
	19: "flashed on the left kicking rubber (11) (run gameplay) and with the other eight playfield flashers as an opponent was defeated (run upkickers)",
	20: "flashed as a ball reached the shooter lane (run gameplay) and with the other eight playfield flashers as an opponent was defeated (run upkickers)",
	21: "flashed as a ball reached the shooter lane (run gameplay) and with the other eight playfield flashers as an opponent was defeated (run upkickers)",
	22: "flashed as a ball reached the shooter lane (run gameplay) and with the other eight playfield flashers as an opponent was defeated (run upkickers)",
	23: "flashed on the right kicking rubber (12) (run gameplay) and with the other eight playfield flashers as an opponent was defeated (run upkickers)",
	24: "went on as the car crunch began, with 14 going off, and off when the car was smashed or the time was up (runs car, upkickers)",
	25: "went on with the first switch hit of a ball; in play it was then on while the right ramp flap (9) was down and off while the flap was raised, but for a second or two at some changes and in the ball search, and it was off during the car crunch (runs gameplay, shots, fighter, multiball, car)",
	28: "released a ball at Start, after a drain and as multiball began (runs gameplay, multiball)",
	29: "fired while the outhole switch (21) was at 1 after the ball release and after a drain (runs gameplay, tilt)",
	31: "went on at the third pulse of the tilt switch (-7) for about a second (run tilt) and for the whole car crunch (runs car, upkickers)",
	32: "went on with the ball in the shooter lane, off at a tilt and during the car crunch, and off for the seconds in which a defeated opponent was shown (runs gameplay, tilt, car)",
}
CABINET_SOLENOIDS = {26: "backbox", 27: "cabinet", 30: "cabinet", 32: "cabinet"}

# --- Lamps. ROM_LAMP_NAMES is the Lamp Matrix Test's name for each LAMP:nn (A0-B7 = 100-117) it blinked; the rest read (SPARE).
ROM_LAMP_NAMES = {address: "(SPARE)" for address in MATRIX_ADDRESSES} | {
	0: "FIGHT AGAIN", 1: "CREDIT BUTTON", **{n: f"CAR GI #{n - 1}" for n in range(2, 8)}, 10: "LEFT OUTLANE", 11: "LEFT RETURN ROLLOVER",
	12: "RIGHT RETURN ROLLOVER", 13: "RIGHT OUTLANE", 14: "CHAMPION CHALLENGE", 15: "B.L. HOLE \"DOUBLE\"", 16: "B.L.HOLE \"ADV TORP\"",
	17: "B.L. HOLE \"E-HONDA\"", 20: "B.R. HOLE \"DOUBLE\"", 21: "B.R.HOLE \"POWER MOVE\"", 22: "B.R. HOLE \"M-BISON\"",
	23: "B.R. HOLE \"BALROG\"", 24: "R. RAMP \"DOUBLE\"", 25: "R. RAMP \"POWER MOVE\"", 26: "R. RAMP \"CHUN-LI\"", 27: "R. RAMP \"VEGA\"",
	30: "BOTTOM SPOT TARGET #1", 31: "BOTTOM SPOT TARGET #2", 32: "LOOP #1 \"DOUBLE\"", 33: "LOOP #2 \"MILLIONS\"", 34: "LOOP #3 \"KEN AND RYU\"",
	35: "SCOOP #1 \"DOUBLE\"", 36: "SCOOP #2 \"ADV GUILE\"", 37: "SCOOP #3 \"GUILE\"", 40: "T.L. RO \"DOUBLE\"", 41: "T.L. RO \"ADVANCE CAR\"",
	42: "T.L. RO \"BLANKA\"", 43: "T.L. HOLE \"DOUBLE\"", 44: "T.L. HOLE \"FLAME\"", 45: "T.L. HOLE \"DHALSIM\"", 46: "CENTER TARG \"EX-BALL\"",
	47: "\"BRACELET VALUE\" TARG", 50: "L. RAMP \"DOUBLE\"", 51: "L. RAMP \"POWER MOVE\"", 52: "L. RAMP \"ZANGIEF\"", 53: "L. RAMP \"SAGAT\"",
	54: "TOP LEFT SPOT", 55: "TOP CENTER SPOT", 56: "TOP RIGHT SPOT", 57: "POP BUMPER", 60: "LOWER PF \"WINNER\"",
	**{61 + index: f"LED \"{letter}\"" for index, letter in enumerate("FIGHTER")},
}
LAMP_LABELS = {
	0: "Fight Again", 1: "Credit Button Lamp", **{n: f"Car G.I. #{n - 1}" for n in range(2, 8)}, 10: "Left Outlane Special", 11: "Left Return Lane Special",
	12: "Right Return Lane Special", 13: "Right Outlane Special", 14: "Champion Challenge", 15: "E. Honda \"Double\"", 16: "E. Honda \"Advance Torpedo\"",
	17: "Defeat E. Honda", 20: "M. Bison \"Double\"", 21: "M. Bison \"Power Move\"", 22: "Defeat M. Bison", 23: "Defeat Balrog",
	24: "Chun-Li \"Double\"", 25: "Chun-Li \"Power Move\"", 26: "Defeat Chun-Li", 27: "Defeat Vega", 30: "Fighter Arrow #1 (Upper)",
	31: "Fighter Arrow #2 (Lower)", 32: "Ken & Ryu \"Double\"", 33: "Ken & Ryu \"Millions\"", 34: "Defeat Ken & Ryu", 35: "Guile \"Double\"",
	36: "Guile \"Advance Guile\"", 37: "Defeat Guile", 40: "Blanka \"Double\"", 41: "Blanka \"Advance Car\"", 42: "Defeat Blanka",
	43: "Dhalsim \"Double\"", 44: "Dhalsim \"Flame\"", 45: "Defeat Dhalsim", 46: "Extra Ball Arrow", 47: "Bracelet Value", 50: "Zangief \"Double\"",
	51: "Zangief \"Power Move\"", 52: "Defeat Zangief", 53: "Defeat Sagat", 54: "Top Left Target Lamp", 55: "Top Center Target Lamp",
	56: "Top Right Target Lamp", 57: "Pop Bumper Lamp", 60: "Lower Playfield \"Winner\"",
	**{61 + index: f"FIGHTER \"{letter}\" LED" + (f" #{'FIGHTER'[:index + 1].count(letter)}" if "FIGHTER".count(letter) > 1 else "") for index, letter in enumerate("FIGHTER")},
}
LAMP_ADDRESSES = MATRIX_ADDRESSES
SPARE_LAMPS = frozenset(address for address, name in ROM_LAMP_NAMES.items() if name == "(SPARE)")
CAR_LAMPS, FIGHTER_LEDS, AUX_LAMPS = frozenset(range(2, 8)), frozenset(range(61, 68)), tuple(range(120, 128))
# The white inserts have two lights at one place: the script binds l<nn>a, and l<nn> follows it.
DOUBLED_LAMPS = frozenset({17, 22, 23, 26, 27, 34, 37, 42, 45, 47, 52, 53})
# The table names the light it binds l<nn>, except these.
LAMP_OBJECTS = {6: "L06", 57: "L57", **{n: f"l{n}a" for n in DOUBLED_LAMPS}, **{n: f"L{n}" for n in range(61, 68)}}

# --- Placements. Retained-table objects as (item type, x, y) in VPX units: a Wall's drag-point mean, a HitTarget's or
# Primitive's stored position, otherwise the stored centre. verify_retained_table re-derives every value.
TABLE_POINTS: dict[str, tuple[str, float, float]] = {
	"Bumper1": ("Bumper", 453.42606, 517.8032), "RightFlipper1": ("Flipper", 493.0396, 1434.8245),
	"SpinningFlipper": ("Flipper", 452.45633, 218.48918), "sw92": ("HitTarget", 351.68768, 379.5534),
	"sw93": ("HitTarget", 418.60083, 626.36176), "sw94": ("HitTarget", 604.62213, 894.8741),
	"sw102": ("HitTarget", 450.22137, 289.7428), "sw103": ("HitTarget", 454.5594, 626.4307),
	"sw104": ("HitTarget", 611.3855, 951.7978), "sw112": ("HitTarget", 538.27716, 356.77808),
	"sw113": ("HitTarget", 489.25253, 626.38434), "sw13": ("Kicker", 142.73344, 148.836), "sw14": ("Kicker", 554.65735, 91.13719),
	"sw21": ("Kicker", 425.94043, 2033.8768), "sw31a": ("Kicker", 718.9885, 1902.9476), "sw31o": ("Kicker", 783.55176, 1874.5701),
	"sw33": ("Kicker", 140.95882, 1119.6322), "sw34": ("Kicker", 797.9194, 1077.4478), "F15": ("Light", 51.398575, 61.671078),
	"F16": ("Light", 452.00333, 50.52041), "F17": ("Light", 48.495804, 1005.32874), "F18": ("Light", 54.64779, 371.67474),
	"F19": ("Light", 148.97795, 1686.8304), "F20": ("Light", 821.594, 1036.0883), "F21": ("Light", 902.9367, 691.57764),
	"F22": ("Light", 897.4684, 177.546), "F23": ("Light", 717.69385, 1686.8307), "L06": ("Light", 512.49304, 1265.3755),
	"L57": ("Light", 453.56686, 517.65295), "L61": ("Light", 468.61053, 1986.2374), "L62": ("Light", 508.30798, 1963.0112),
	"L63": ("Light", 548.00415, 1940.0575), "L64": ("Light", 590.1314, 1915.2131), "L65": ("Light", 631.4484, 1891.7194),
	"L66": ("Light", 671.6851, 1869.0358), "L67": ("Light", 713.00226, 1845.0006), "gi01": ("Light", 232.04962, 1739.8022),
	"gi02": ("Light", 205.46954, 1551.6915), "gi03": ("Light", 60.30635, 1193.7168), "gi04": ("Light", 60.30637, 789.29486),
	"gi05": ("Light", 111.53816, 519.1635), "gi06": ("Light", 235.60121, 431.2029), "gi07": ("Light", 630.87115, 155.63457),
	"gi08": ("Light", 651.4295, 435.15128), "gi09": ("Light", 709.64746, 723.13617), "gi10": ("Light", 645.22, 826.37634),
	"gi11": ("Light", 867.99976, 959.1135), "gi12": ("Light", 803.77466, 1212.3655), "gi13": ("Light", 668.54816, 1552.8464),
	"gi14": ("Light", 642.9321, 1739.9203), "l0": ("Light", 430.30884, 1836.3419), "l02": ("Light", 350.17645, 1344.7307),
	"l03": ("Light", 349.34406, 1265.3755), "l04": ("Light", 349.34406, 1181.5808), "l05": ("Light", 512.49304, 1344.7307),
	"l07": ("Light", 512.49304, 1181.5808), "l10": ("Light", 51.16048, 1441.9081), "l11": ("Light", 119.68504, 1442.5447),
	"l12": ("Light", 742.3651, 1444.6166), "l13": ("Light", 811.3082, 1444.3198), "l14": ("Light", 430.84177, 1646.5621),
	"l15": ("Light", 268.46088, 1369.7897), "l16": ("Light", 231.77715, 1303.3636), "l17a": ("Light", 193.44939, 1233.8385),
	"l20": ("Light", 598.50226, 1411.165), "l21": ("Light", 633.59564, 1350.752), "l22a": ("Light", 669.08636, 1290.7886),
	"l23a": ("Light", 711.28485, 1218.4917), "l24": ("Light", 617.4609, 1197.4584), "l25": ("Light", 646.62964, 1130.9235),
	"l26a": ("Light", 674.2556, 1069.7831), "l27a": ("Light", 707.55414, 991.4), "l30": ("Light", 500.08176, 905.9713),
	"l31": ("Light", 504.96558, 962.8922), "l32": ("Light", 450.65323, 856.7853), "l33": ("Light", 510.89307, 811.15576),
	"l34a": ("Light", 573.75964, 764.29626), "l35": ("Light", 561.9562, 557.0207), "l36": ("Light", 577.0, 481.35138),
	"l37a": ("Light", 592.83234, 407.55566), "l40": ("Light", 111.847694, 820.37366), "l41": ("Light", 95.11292, 745.45404),
	"l42a": ("Light", 77.58797, 670.3924), "l43": ("Light", 336.04538, 704.2914), "l44": ("Light", 316.9061, 629.71155),
	"l45a": ("Light", 298.76282, 556.0835), "l46": ("Light", 453.03867, 721.8493), "l47a": ("Light", 585.95447, 651.96704),
	"l50": ("Light", 296.49454, 916.2524), "l51": ("Light", 278.0372, 848.3017), "l52a": ("Light", 258.83188, 781.0518),
	"l53a": ("Light", 237.02707, 700.3828), "l54": ("Light", 400.28073, 423.59598), "l55": ("Light", 451.1373, 363.63782),
	"l56": ("Light", 513.37445, 445.17773), "l60": ("Light", 429.62967, 1164.7537), "CarP": ("Primitive", 431.18515, 1244.37),
	"LeftRampUp": ("Ramp", 195.091, 581.0942666666666), "RightRampUp": ("Ramp", 729.98617, 884.6476466666667),
	"sw22": ("Trigger", 896.3885, 1891.2778), "sw32": ("Trigger", 733.0123, 310.0), "sw80": ("Trigger", 311.52466, 477.25333),
	"sw90": ("Trigger", 749.5027, 547.54065), "sw91": ("Trigger", 120.09952, 143.65225),
	"sw95": ("Trigger", 53.461353, 1551.2025), "sw96": ("Trigger", 812.71576, 1550.0713),
	"sw100": ("Trigger", 259.41544, 271.6783), "sw101": ("Trigger", 594.1481, 409.23453),
	"sw105": ("Trigger", 135.21562, 1532.3113), "sw106": ("Trigger", 729.7618, 1528.1134),
	"sw110": ("Trigger", 747.0962, 192.01279), "sw111": ("Trigger", 898.148, 131.70364),
	"sw114": ("Trigger", 53.246117, 464.08746), "sw115": ("Trigger", 313.59656, 225.2581),
	"sw116": ("Trigger", 896.83624, 392.88626), "Diverter1": ("Wall", 71.16907983333334, 1254.1296),
	"Diverter2": ("Wall", 807.0746833333333, 1266.1355833333334), "LeftSlingShot": ("Wall", 228.21911166666666, 1510.2605),
	"RightSlingShot": ("Wall", 637.2027633333333, 1510.3939333333335), "sw20": ("Wall", 639.9342575000001, 536.4599599999999),
	"sw30": ("Wall", 638.311325, 538.1569225000001),
}
# The object at each playfield switch. The script swaps the two bracelet targets (20, 30); see their notes.
SWITCH_OBJECTS = {address: (f"sw{address}",) for address in (*HIT_UNHIT, 20, 30, 92, 93, 94, 100, 102, 103, 104, 112, 113)} | {
	10: ("Bumper1",), 11: ("LeftSlingShot",), 12: ("RightSlingShot",), 15: ("CarP",), 21: ("sw21",), 31: ("sw31a",), 81: ("CarP",),
}
SOLENOID_OBJECTS = {
	1: ("Bumper1",), 2: ("LeftSlingShot",), 3: ("RightSlingShot",), 4: ("sw33",), 5: ("sw34",), 6: ("Diverter1",), 7: ("Diverter2",), 8: ("LeftRampUp",),
	9: ("RightRampUp",), 10: ("sw13",), 11: ("sw14",), 14: ("CarP",), **{n: (f"F{n}",) for n in range(15, 24)}, 24: ("RightFlipper1",),
	25: ("SpinningFlipper",), 28: ("sw31o",), 29: ("sw21",),
}
SWITCH_PROJECTED = {
	15: "the car, which the ball under the window hits; the script pulses the switch from the car's movement, and the switch has no object of its own",
	31: "the second place of the trough, whose ball the script reports here",
	81: "the car whose end position the opto sees; the script pulses the switch from the car's movement, and the opto has no object of its own",
}
SOLENOID_PROJECTED = {
	2: "the left kicking rubber it drives; the coil has no object of its own", 3: "the right kicking rubber it drives; the coil has no object of its own",
	4: "the hole the script kicks the ball out of; the coil has no object of its own", 5: "the hole the script kicks the ball out of; the coil has no object of its own",
	8: "the middle of the raised shape of the ramp entrance it lifts; the coil has no object of its own",
	9: "the middle of the raised shape of the ramp entrance it lifts; the coil has no object of its own",
	10: "the hole the script kicks the ball out of; the coil has no object of its own", 11: "the hole the script kicks the ball out of; the coil has no object of its own",
	14: "the car it resets; the coil has no object of its own", 24: "the pivot of the flipper in front of the car, which it enables; the relay has no object of its own",
	25: "the pivot of the spinning flipper its motor turns; the relay and the motor have no object of their own",
	28: "the front end of the trough, from which the script releases balls; the coil has no object of its own",
	29: "the outhole kicker the script receives drained balls on; the coil has no object of its own",
}
# Playfield G.I.: the fourteen lights of the table's collection GI.
GI_BULBS = tuple(f"gi{index:02d}" for index in range(1, 15))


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
		raise RuntimeError(f"Street Fighter II retained extraction is missing: {extraction_root}")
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
		raise RuntimeError(f"Street Fighter II retained table has no {kind} {name}: {path}")
	item = load_json(path)[kind]
	if kind in ("Wall", "Ramp"):
		points = item["drag_points"]
		return (sum(point["x"] for point in points) / len(points), sum(point["y"] for point in points) / len(points))
	if kind in ("Primitive", "HitTarget"):
		return (item["position"]["x"], item["position"]["y"])
	return (item["center"]["x"], item["center"]["y"])


def verify_retained_table(source_root: Path) -> None:
	"""Re-derive every placement literal from the retained table; raise on any difference."""
	table = source_root / TABLE_RELATIVE_PATH
	if not table.is_file() or table.stat().st_size != TABLE_BYTES or _file_sha256(table) != TABLE_SHA256:
		raise RuntimeError(f"Street Fighter II retained table is missing or not the pinned one: {table}")
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file() or _file_sha256(manifest_path) != EXTRACTION_MANIFEST_SHA256:
		raise RuntimeError(f"Street Fighter II retained extraction manifest is missing or not the pinned one: {manifest_path}")
	extraction = source_root / EXTRACTION_RELATIVE_PATH
	manifest = load_json(manifest_path)
	if canonical_bytes(manifest) != canonical_bytes(build_extraction_manifest(extraction)):
		raise RuntimeError("Street Fighter II retained extraction does not match its manifest")
	if len(manifest["files"]) != EXTRACTION_FILE_COUNT or sum(item["size"] for item in manifest["files"]) != EXTRACTION_TOTAL_BYTES:
		raise RuntimeError("Street Fighter II retained extraction file count or byte total is not the pinned one")
	if _file_sha256(extraction / "script.vbs") != EMBEDDED_SCRIPT_SHA256:
		raise RuntimeError("Street Fighter II retained table's embedded script is not the pinned one")
	for name, (kind, x, y) in TABLE_POINTS.items():
		if _table_object_point(extraction, kind, name) != (x, y):
			raise RuntimeError(f"Street Fighter II table point {name} does not match the retained {kind}")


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


def normalized(name: str) -> tuple[float, float]:
	"""Where a placement at the object goes."""
	_, x, y = TABLE_POINTS[name]
	return norm(x, y)


def object_label(name: str) -> str:
	return f"{TABLE_POINTS[name][0]} {name}"


def located(identifier: str, role: str, names: tuple[str, ...]) -> dict[str, Any]:
	placements = []
	for index, name in enumerate(names, start=1):
		x, y = normalized(name)
		placements.append({
			"id": f"{identifier}.{role}" + (f".{index}" if len(names) > 1 else ""), "role": role, "space": "playfield",
			"x": x, "y": y, "provenance": provenance(*TABLE_REFS, status="observed"),
		})
	return {"status": "observed", "placements": placements}


def _excerpt(identifier: str, locator: str, filename: str, method: str, transcribed_by: str, reviewed: bool = True) -> dict[str, Any]:
	path = EXCERPT_DIRECTORY / filename
	return {
		"id": identifier, "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path),
		"method": method, "transcribed_by": transcribed_by, "reviewed": reviewed,
	}


def source_records() -> list[dict[str, Any]]:
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION, "locator": "Pinned PinmameGetGames catalog records for sfight2 and its clones sfight2a and sfight2b",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/gts3games.c lines 9 (DMD = GTS3_dispDMD), 18 (FLIP8283 = FLIP_SWNO(82,83)), 21 (GTS3_dispDMD, one 32x128 "
				"CORE_DMD), 56-61 (INITGAME2: core_tGameData {GEN_GTS3, disptype, {flippers, 4, lamps, 0, sb, 0}} and "
				"GTS32_INPUT_PORTS_START) and 416-447 (the Street Fighter II #735 block: three INITGAME2 declarations, ROM sets and "
				"CORE_GAMEDEFNV/CORE_CLONEDEFNV on mGTS3DMDS); src/wpc/gts3.h line 55 GTS32_COMPORTS (coins 0-3, Start 4, Tournament 5 "
				"and Coin Door 6 toggles, flag 0x8000), lines 101 (GTS3_SOLSMOOTH 4) and 108-111 (GTS3_SWDIAG -8, GTS3_SWTILT -7, "
				"GTS3_SWSLAM -6, GTS3_SWPRIN -5); src/wpc/gts3.c xvia_0_a_r (the matrix returns read as ~core_getSwCol), dmd_u4_pb_r "
				"(test and tilt, not inverted), xvia_0_b_w (twelve-column lamp and switch strobe), lines 302-305 (xvia_1_b_w: with lampCol above 4 "
				"VIA U5 port B goes to lampMatrix[12], public lamps 120-127), line 467 (GTS3_interface_update calls core_updateSw with solenoid 32 "
				"as the flipper enable), lines 470-490 (SWITCH_UPDATE, which writes public 0-6 only with PinMAME's keyboard handling on), lines "
				"493-500 (gts3_sw2m/gts3_m2sw), lines 665-672 (gts3dmd_init: nGI = 0, nLamps = 64 + lampCol * 8, outputs 26/31/32 typed as the A "
				"and T relays and Q game-on) and 740-745 (the sfight2 block: output 24 'S' relay, outputs 15-23 typed as #89 'Playfield flashers', "
				"lamps 61-67 ''FIGHTER' LEDs' and 120-127 'Backbox flasher (from aux board)'); src/wpc/core.c core_updateSw (flipSwCol 15 for "
				"GEN_GTS3, the FLIP_SWNO copy and synthetic 45-48) and core_getAllSol; src/wpc/gen.h GEN_GTS3 0x0020000000000"
			),
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts3.json", "revision": "repository",
			"locator": "Gottlieb System 3 decimal switch and lamp numbering, cabinet test inputs -8 to -5, the cabinet port on 0-6, the 140-147 flipper column, solenoids 1-32 and synthetic 45-48, and the auxiliary-board lamps 120-127",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": IDENTITY_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=2403",
			"revision": "live page 2027-01-01", "sha256": IPDB_PAGE_SHA256, "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				"IPDB machine 2403 'Street Fighter II' (Premier Technology, trade name Gottlieb, March 1993, model 735, Gottlieb System 3, 5,550 "
				"units), saved as rendered in a browser (retained as manuals/by-machine/gottlieb.street-fighter-ii.1993/ipdb/ipdb-2403.html). It "
				"lists the English manual and the ROMs as 'Availability limited by copyright' without a link; the manual cited here comes from elsewhere. The title, manufacturer, model number "
				"735 (which the ROM's power-up screen prints as Game #735) and the System 3 MPU match the machine being curated."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"excerpts": [
				_excerpt("excerpt.street-fighter-ii.ipdb-page", "IPDB machine 2403 page, saved 2027-01-01", "ipdb-page.md", "manual", "curator, read from the retained HTML"),
			],
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": MANUAL_URI, "original_filename": "Gottlieb Street Fighter 2",
			"sha256": MANUAL_MANIFEST_SHA256, "acquired_at": "2027-01-01T22:43:00Z",
			"locator": (
				"Street Fighter II, Game #735, instruction manual (Premier Technology, 1993): 68 page images of a scan, 904 x 1165 pixels each, with the addenda of January and February 1993. "
				f"The digest is that of the pages' manifest, retained as manuals/{MANUAL_DIRECTORY}/pages.manifest.json. Notes cite the printed page numbers; "
				"the excerpts also give the image number."
			),
			"license": "NOASSERTION", "attribution": "Premier Technology (Gottlieb)", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt(f"excerpt.street-fighter-ii.manual-{filename[:-3]}", locator, filename, "manual", "curator, read from the page images")
				for filename, locator in (
					("switch-assignments.md", "printed page 65, switch list"),
					("lamp-and-solenoid-assignments.md", "printed page 66, lamp and solenoid lists"),
					("switch-matrix.md", "printed pages 50-51, diagram 29574"),
					("lamp-matrix.md", "printed pages 53-54, diagram 29575"),
					("playboard-schematic.md", "printed pages 55-56, diagram 29576"),
					("cabinet-and-lightbox.md", "printed pages 59-62 and 72, diagrams 29579 and 29578"),
					("fuses-and-coils.md", "printed page 25 and the addenda"),
					("parts-list.md", "printed pages 67 and 73"),
					("rules.md", "printed pages 2-5"),
				)
			],
		},
		{
			"id": DRAWING_SOURCE, "kind": "human_review",
			"uri": f"external:pinmame-review-artifacts/{load_json(DRAWING_PATH)['retained_artifacts']['directory']}/manifest.json",
			"sha256": load_json(DRAWING_PATH)["retained_artifacts"]["manifest_sha256"], "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				"Two readers' pixel marks on the plain playfield drawing on the last page of the instruction manual, made one after the other without table data. "
				"tools/seeds/gottlieb/street-fighter-ii-1993-drawing.json holds the marks used, and tools/gts3_manual.py fits them."
			),
			"license": "NOASSERTION", "attribution": "Readings of a Premier Technology (Gottlieb) drawing", "rights": "NOASSERTION",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH.relative_to(ROOT).as_posix()}",
			"revision": PINMAME_REVISION, "sha256": _file_sha256(RUNTIME_EVIDENCE_PATH),
			"locator": (
				"Pinned LibPinMAME runs of sfight2, each from a new state directory holding only the factory-settings NVRAM: the Lamp "
				"Matrix, Relay & Solenoid, Switch Matrix and Aux Driver self-tests, each step paired with the public address it drove or the host held "
				"and with the text the DMD showed, read glyph by glyph by tools/gts3_dmd_text.py, plus the Front Door Test, a probe of the coin door "
				"and tournament switches, and nine scripted games: general play, the shots one by one, the two upkickers, the two bracelet targets, the "
				"FIGHTER letters, the car crunch, multiball and a tilt. The four tests that name every address were also run on sfight2a and sfight2b. "
				"Raw runs, DMD frames, NVRAM and the manifest are retained outside the repository."
			),
			"license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes, NVRAM and DMD frames remain external",
		},
		{
			"id": SCRIPT_SOURCE, "kind": "vpx_script",
			"uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{SCRIPT_REVISION}/{_uri_path(Path(SCRIPT_FILENAME))}",
			"revision": SCRIPT_REVISION, "original_filename": SCRIPT_FILENAME, "sha256": SCRIPT_SHA256, "known_working": True,
			"locator": (
				"The script of VPin Workshop's Street Fighter II VPX table, version 1.1, in the pinned known-working corpus, a 187,177-byte LF blob. "
				"Runtime authority: cGameName = \"sfight2\", LoadVPM GTS3.VBS 3.10, the trough, the key handlers, the switch writers, the solenoid "
				"callbacks and vpmMapLights, which binds each light of the collection AllLamps to the lamp number in its timer interval. The retained "
				"table embeds the script with other white space and two other sound functions and without a Table1_exit routine; every controller binding is the same in both."
			),
			"license": "NOASSERTION", "attribution": "VPin Workshop (VPW); pinned copy in sverrewl/vpxtable_scripts", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.street-fighter-ii.script-bindings", f"{SCRIPT_FILENAME}, controller bindings", "script-bindings.md", "manual", "curator, read from the pinned script"),
			],
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{_uri_path(TABLE_RELATIVE_PATH)}",
			"original_filename": TABLE_FILENAME, "sha256": TABLE_SHA256, "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				f"VPin Workshop's Street Fighter II VPX table, version 1.1 ({TABLE_BYTES:,} bytes), copied on 2027-01-01 from the contributor's "
				f"table collection. Its embedded script (SHA-256 {EMBEDDED_SCRIPT_SHA256}) binds every controller address as the pinned script "
				f"does. Exact playfield bounds are {TABLE_BOUNDS}; normalized coordinates are x/952 and y/2162. Geometry authority for "
				"script-bound table objects."
			),
			"license": "NOASSERTION", "attribution": "VPin Workshop (VPW)", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt(
					"excerpt.street-fighter-ii.vpx-table-objects", "gameitems/*.json, placed objects and their bindings",
					"vpx-table-objects.md", "mixed", "curator, generated from the retained extraction",
				),
			],
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{_uri_path(EXTRACTION_MANIFEST_RELATIVE_PATH)}",
			"sha256": EXTRACTION_MANIFEST_SHA256, "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				f"Retained {VPXTOOL_VERSION} extraction of the table, {EXTRACTION_FILE_COUNT} files and {EXTRACTION_TOTAL_BYTES:,} bytes, with "
				"a full sorted path/size/SHA-256 manifest whose own SHA-256 is this record's sha256. A Wall is placed at the mean of its "
				"drag points, a Ramp at that of its three, a HitTarget or Primitive at its stored position, every other object at its stored centre."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": PHOTOGRAPH_SOURCE, "kind": "human_review",
			"uri": f"external:pinmame-review-artifacts/{PHOTOGRAPH_DIRECTORY}/manifest.json", "sha256": PHOTOGRAPH_MANIFEST_SHA256,
			"acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				"Photographs from Pinside: one complete machine from above in four pictures (top-1.jpg to top-4.jpg, rear to front) and from below "
				"(underside-1.jpg), two further undersides, a printed fuse list, a bare raised rear playfield, another complete rear playfield, an apron, an instruction card and a "
				"ramp entrance's lifting mechanism, and the table's own playfield picture, warped back from the baked texture. README.md beside them gives "
				"each page. tools/seeds/gottlieb/street-fighter-ii-1993-photo-register.json holds the pixel reads of two readers, and "
				"tools/street_fighter_ii_register.py measures the parts."
			),
			"license": "NOASSERTION", "attribution": "Pinside members", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.street-fighter-ii.machine-photographs", "What the cited photographs show", "machine-photographs.md", "manual", "curator, read from the retained photographs"),
			],
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "original_filename": "gts3.vbs", "sha256": VPM_GTS3_SHA256,
			"locator": (
				"The VPinMAME script library the known-working script loads (LoadVPM \"03060000\", \"gts3.VBS\", 3.10), retained with core.vbs "
				f"(SHA-256 {VPM_CORE_SHA256}). GTS3.VBS defines swLRFlip = 141, swLLFlip = 143, swTilt = -7 and GameOnSolenoid = 32 and writes "
				"the flipper addresses from the flipper keys in vpmKeyDown/vpmKeyUp; core.vbs defines sLRFlipper = 46 and sLLFlipper = 48 "
				"and the vpmNudge TiltSwitch pulse."
			),
			"license": "NOASSERTION", "attribution": "VPinMAME / Visual Pinball script-library maintainers", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.street-fighter-ii.vpm-script-library", "gts3.vbs lines 21-123 and core.vbs lines 1120-2865", "vpm-script-library.md", "manual", "curator, read from the library files"),
			],
		},
	]


def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], **extra: Any) -> dict[str, Any]:
	device: dict[str, Any] = {
		"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address},
		"availability": availability, "provenance": provenance(*dict.fromkeys(refs)),
		"aliases": [{"namespace": "pinmame.switch" if group == "pinmame.input.switch" else ("pinmame.lamp" if group == "pinmame.output.lamp" else "pinmame.coil"), "value": str(address)}],
	}
	device.update(extra)
	return device


READ_PATH_NOTE = (
	" The driver sets no inverted-switch mask and gts3.c's xvia_0_a_r hands the CPU the complement of the matrix "
	"column, so public 1 is the closed contact the CPU sees, and the Switch Matrix Test reads ALL SWITCHES OPEN with every "
	"address at 0: the matrix contact rests open and closes when the device is actuated."
)
MATRIX_TEST_NOTE = (
	" In the Switch Matrix Test, holding public {address} at 1 alone displayed SWITCH:{shown} and the ROM's name "
	"\"{name}\" (run switch-matrix)."
)


def input_devices() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	core = (CORE_SOURCE, CONTROLLER_SOURCE)
	cabinet = {
		-8: ("Test (Diagnostic) Button", "service.test", "button", (
			"GTS3_SWDIAG on the cabinet port (internal column 0), read through dmd_u4_pb_r on VIA U4 PB3 without inversion. Every "
			"retained self-test run enters and steps the tests with it: one press at 1 brings up TEST MODE, and each further press steps to the "
			"next self-test (runs front-door, lamp-matrix, solenoids, switch-matrix)."
		), (RUNTIME_SOURCE,)),
		-7: ("Tilt", "cabinet.tilt", "tilt", (
			"GTS3_SWTILT on the cabinet port, read through dmd_u4_pb_r on VIA U4 PB4 without inversion. The third pulse at 1 in one ball "
			"tilted the game: the ROM showed TILT, turned on the tilt relay (31) for about a second, turned off the game-over relay (32) and "
			"left the bumper and kicking rubber coils dead until the next ball (run tilt), so the ROM reads it active at 1. GTS3.VBS names it "
			"swTilt = -7. The known-working script sets vpmNudge.TiltSwitch = 151, which is no address System 3 publishes, so its nudge "
			"tilt reaches nothing the ROM reads: a defect in that table."
		), (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE, SCRIPT_SOURCE)),
		-6: ("Slam Tilt", "cabinet.slam-tilt", "tilt", (
			"GTS3_SWSLAM on the cabinet port, read through VIA U4 CA1 on the DMD generation. A pulse at 1 inside the Front Door Test "
			"reset the game to attract mode (GAME OVER, run front-door), so the ROM reads it active at 1. GTS3.VBS names it "
			"swSlamTilt = -6."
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
		"switch.cabinet-5", "Communications Adapter Present", "virtual", "pinmame.input.switch", -5, "optional", core,
		physical={
			"location": "CPU board auxiliary connector (optional communications adapter)",
			"notes": (
				"GTS3_SWPRIN, which PinMAME reads back into the printer status that aux1_r returns for the optional communications "
				"adapter (printer) on the CPU board's auxiliary connector: at 1 the status reads ready, at 0 not connected. It is not a "
				"matrix switch. A recreation without the adapter leaves it at 0."
			),
		},
		spatial=not_applicable("virtual", *core),
	))
	for address in MATRIX_ADDRESSES:
		identifier = f"switch.matrix-{address}"
		column, row = divmod(address, 10)
		if address in SPARE_SWITCHES:
			items.append(_device(
				identifier, f"Not Used (Matrix Position {address})", "switch", "pinmame.input.switch", address, "unused",
				core + (RUNTIME_SOURCE,),
				physical={"notes": (
					f"Strobe {column}, return {row}." + MATRIX_TEST_NOTE.format(address=address, shown=shown(address), name="(SPARE)")
					+ " The ROM scans the position and calls it spare; the known-working script never writes it."
				)},
				spatial=not_applicable("unused", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		label = SWITCH_LABELS[address]
		notes = f"Strobe {column}, return {row}."
		if address in FLIP_SWNO:
			notes += (
				f" In the Switch Matrix Test, holding the flipper button {143 if address == FLIP_SWNO[0] else 141} at 1 displayed "
				f"SWITCH:{address} and the ROM's name \"{ROM_SWITCH_NAMES[address]}\" (run switch-matrix)."
			)
		elif address in ROM_SWITCH_NAMES:
			notes += MATRIX_TEST_NOTE.format(address=address, shown=shown(address), name=ROM_SWITCH_NAMES[address])
		refs: tuple[str, ...] = core + (RUNTIME_SOURCE,)
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {}
		if address in ROM_RUNTIME:
			notes += f" In the retained runs, {ROM_RUNTIME[address]}."
		if address in SCRIPT_WRITERS:
			notes += f" The known-working script treats it as actuated at 1: {SCRIPT_WRITERS[address]}."
			refs += (SCRIPT_SOURCE,)
		notes += READ_PATH_NOTE
		if address in OPTO_SWITCHES:
			physical["switch_type"] = "opto"
			notes += " The ROM's own name marks it as an opto; the matrix contact rests open by the read-path rule above, whatever the beam does."
		if address in CABINET_SWITCH_TYPES:
			physical["switch_type"] = CABINET_SWITCH_TYPES[address]
		if address == 4:
			notes += (
				" The Switch Matrix Test was not asked about it: Start is one of the self-tests' own controls. GTS32_COMPORTS calls it START1, and "
				"GTS3.VBS writes it from the start key (swStartButtonX = 4)."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		if address == 5:
			notes += (
				" A service button. Closed in attract mode with the front door switch (6) at 0 it showed FREE PLAY = OFF, GAME FEATURES = "
				"NORMAL, SPECIAL/REPLAY = NORMAL, EXTRA BALL = NORMAL and CLOSE DOOR TO BEGIN PLAY, and Start began a game all the same (run "
				"tournament-door)."
			)
		if address == 6:
			notes += (
				" The ROM reads 1 as the closed door: with it at 0, closing the tournament button (5) brought up a menu that ends CLOSE DOOR "
				"TO BEGIN PLAY (run tournament-door). Start worked at either level (runs tournament-door, gameplay). The known-working script never writes it."
			)
		if address in (0, 1, 2, 3):
			notes += (
				f" GTS3.VBS names it swCoin{address + 1} = {address:02d}, and GTS32_COMPORTS rewrites it from a coin key only with PinMAME "
				"keyboard handling on. Whether a machine has this chute depends on the coin door it was built with, so the input is optional."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		if address in FLIP_SWNO:
			side, button = ("left", 143) if address == FLIP_SWNO[0] else ("right", 141)
			notes += (
				f" The driver declares FLIP_SWNO(82,83) with no FLIP_SOL, so core_updateSw copies the {side} flipper button from PinMAME's "
				f"flipper column (public {button}) into this switch on every update; it cannot be driven directly, because a host write here "
				f"is overwritten on the next update. Drive {button}. The known-working script also writes {address} from the flipper key "
				f"before it calls vpmKeyDown/vpmKeyUp, which writes {button}: a defect with no effect, since the copy overwrites it."
				f""
			)
			refs += (SCRIPT_SOURCE, VPM_LIBRARY_SOURCE)
		if address in (10, 11, 12):
			notes += (
				" PinMAME smooths System 3 solenoids over four frames (GTS3_SOLSMOOTH), which can swallow a short coil pulse, so a pulse "
				"without a coil edge does not show that the ROM skipped it."
			)
		if address in (11, 12):
			notes += " The one placement is the middle of the rubber's kicking wall; two contacts stand behind the rubber, and where is not known."
		if address == 15:
			notes += (
				" A ball of its own, held under the window in the middle of the playfield, is knocked by the flipper there against a car, and the switch reports each hit."
			)
		if address == 81:
			notes += " It sees the car pushed together to its end."
		if address in (20, 30):
			notes += (
				" One target with a pin in its middle. The ROM doubles the bracelet value for 20 and not for 30 (runs bracelet-inner, bracelet-outer), and the plastic over the target reads CENTER PIN DOUBLE VALUE: "
				"whole in the retained table's picture of the plastic, and ER PIN and E, the ends of two of its lines, on a photograph of a machine. So 20 is the pin and 30 the plate around it. The table has a small wall sw20 in the middle and a wide wall sw30. Its script pulses 30 "
				"from sw20 and 20 from sw30, with the comment 'Switches 20 and 30 need to be swapped. Need to confirm -FIXME'; that gives the double value to the "
				"easier hit, against the ROM's names and the plastic: a defect of that table."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address in (33, 34):
			notes += (
				f" Two ways lead to it: the hole in the playfield, and the passage under the raised {'left' if address == 33 else 'right'} ramp flap, whose opto "
				f"({80 if address == 33 else 90}) the table has on the same level, 80 units under the playfield."
			)
		if address in (80, 90):
			notes += (
				f" It sees a ball that has gone under the raised {'left' if address == 80 else 'right'} ramp flap ({8 if address == 80 else 9}) and rolls to the "
				f"{'left' if address == 80 else 'right'} upkicker ({33 if address == 80 else 34}). The table has it 80 units under the playfield."
			)
		if address in (100, 110):
			notes += f" It is at the rear end of the {'left' if address == 100 else 'right'} ramp."
		if address == 31:
			notes += (
				" The power-up screen reads Install 4 Balls: one stays under the window for the car crunch, and the trough holds three. The manual's parts list counts five balls (item 53, printed page 67) and says "
				"nothing of a fifth one's use."
			)
		if address in SWITCH_OBJECTS:
			names = SWITCH_OBJECTS[address]
			if address in SWITCH_PROJECTED:
				notes += f" Projected onto {SWITCH_PROJECTED[address]} ({object_label(names[0])})."
			elif address in (20, 30):
				notes += f" Placed at the retained table's {object_label(names[0])}, which bears its number."
			else:
				notes += f" Placed at the retained table's {object_label(names[0])}, which the script binds to this address."
			extra["spatial"] = located(identifier, "sensor", names)
			refs += TABLE_REFS
		physical["notes"] = notes
		if address in CABINET_SWITCH_ROLES:
			extra["roles"] = [CABINET_SWITCH_ROLES[address]]
			physical["location"] = "matrix copy of the cabinet flipper button" if address in FLIP_SWNO else "coin door and cabinet"
			extra["spatial"] = not_applicable("cabinet_or_service", *core)
		extra["normally_closed"] = False
		availability = "optional" if address in (0, 1, 2, 3) else "used"
		items.append(_device(identifier, label, "switch", "pinmame.input.switch", address, availability, refs, physical=physical, **extra))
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
			pair = "45/46" if side == "right" else "47/48"
			notes = (
				f"{base} This is the {side} cabinet flipper button as the ROM receives it. The driver declares FLIP_SWNO(82,83) with no "
				"FLIP_SOL, so with keyboard handling off (the LibPinMAME default) core_updateSw reads this bit as the host wrote it, copies "
				f"it into matrix switch {matrix[side]} on every update and fabricates the synthetic {pair} flipper outputs from it while the "
				f"game-over relay (32) is energized. Drive this address, not {matrix[side]}. In play a press raised {pair} (run gameplay). "
				f"{'In the self-tests it steps to the next item (runs lamp-matrix, solenoids).' if side == 'right' else 'In TEST MODE it steps to the next line of the menu (run nvram-init).'} "
				f"GTS3.VBS names it swL{'R' if side == 'right' else 'L'}Flip = {address} and writes it from the flipper key in vpmKeyDown/vpmKeyUp, which the "
				"known-working script calls."
			)
			items.append({
				"id": f"switch.flipper-column-{address}", "label": f"{position} Flipper Button (PinMAME Flipper Column)", "kind": "switch",
				"binding": {"group": "pinmame.input.switch", "device": address}, "availability": "used",
				"provenance": provenance(*core, RUNTIME_SOURCE, VPM_LIBRARY_SOURCE),
				"aliases": [{"namespace": "pinmame.switch", "value": str(address)}],
				"roles": [f"flipper.lower.{side}.button"], "normally_closed": False,
				"physical": {"location": "cabinet flipper button", "switch_type": "button", "notes": notes},
				"spatial": not_applicable("cabinet_or_service", *core),
			})
			continue
		if kind == "eos":
			reason = (
				"locals.flipMask carries this end-of-stroke bit only when hw.flippers sets FLIP_EOS, and FLIP_SWNO(82,83) does not, so "
				"core_updateSw neither synthesizes it nor copies it anywhere: PinMAME models no end-of-stroke switch on this machine."
			)
		else:
			reason = (
				"core_updateSw copies only the two lower button bits into the matrix and the synthetic outputs; this upper-button bit would "
				"join locals.flipMask only if hw.flippers set the matching upper FLIP_SW bit, which FLIP_SWNO(82,83) does not. The upper left "
				"flipper moves with the left button in the known-working script."
			)
		reason += (
			" A host write survives in the column, but the ROM cannot read it there: xvia_0_a_r reads the matrix only through "
			"core_getSwCol with the twelve-bit lamp/switch strobe, which reaches internal columns 1-12."
		)
		items.append({
			"id": f"switch.flipper-column-{address}",
			"label": f"Unused Flipper Column {position} {'End-of-Stroke' if kind == 'eos' else 'Button'} ({address})",
			"kind": "switch", "binding": {"group": "pinmame.input.switch", "device": address}, "availability": "unused",
			"provenance": provenance(*core, *((IDENTITY_SOURCE,) if kind == "button" else ())),
			"aliases": [{"namespace": "pinmame.switch", "value": str(address)}],
			"physical": {"location": "internal public address space", "switch_type": "other", "notes": f"{base} {reason}"},
			"spatial": not_applicable("unused", *core),
		})
	return items


def solenoid_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	core = (CORE_SOURCE, CONTROLLER_SOURCE)
	for address in range(1, 33):
		driver, name, identifier = address - 1, ROM_COIL_NAMES[address], f"device.{slug(SOLENOID_LABELS[address])}"
		notes = (
			f"The Relay & Solenoid Test names driver {driver} \"{name}\", and the credit button fired public {address} there "
			"(run solenoids; the displayed driver number is the public address minus one)."
		)
		refs = core + (RUNTIME_SOURCE, SCRIPT_SOURCE)
		if address in SPARE_SOLENOIDS:
			items.append(_device(
				f"device.not-used-solenoid-{address}", SOLENOID_LABELS[address], "coil", "pinmame.output.solenoid", address, "unused", refs,
				physical={"notes": notes + " The ROM calls it spare, no game run fired it, and the known-working script binds nothing to it."},
				spatial=not_applicable("unused", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		if address in SOLENOID_RUNTIME:
			notes += f" In the retained games it {SOLENOID_RUNTIME[address]}."
		if address in SOLENOID_CALLBACKS:
			notes += f" The known-working script binds {"SolModCallBack" if address in FLASHER_SOLENOIDS else "SolCallback"}({address}) to {SOLENOID_CALLBACKS[address]}."
		if address in range(1, 4):
			notes += (
				" The CPU fires it from its switch: the ROM, not a separate special-solenoid circuit, closes the loop, so a consumer only "
				"drives the switch. The known-working script assigns no callback to it and kicks the ball with the table's own bumper and "
				"slingshot physics."
			)
		if address in FLASHER_SOLENOIDS:
			notes += " The ROM's name ends in 67, the flasher bulb, as the manual does too; PinMAME's sfight2 block (gts3.c lines 740-745) models it as a #89 bulb."
			if address == 19:
				notes += " On a photograph of a machine the hole there holds a far larger bulb than the lamp holes beside it, which are the table's gi01 and gi02."
		if address in (6, 7):
			side, opto = ("left", 91) if address == 6 else ("right", 101)
			notes += (
				f" A plunger that stands in the way of a ball on the {side} side's wire ramp, 50 to 110 units above the playfield in the table, and is pulled back while the "
				f"output is on. The ROM opens it as the ball passes the {SWITCH_LABELS[opto].lower()} ({opto})."
			)
		if address in (8, 9):
			side, opto, hole = ("left", 80, 33) if address == 8 else ("right", 90, 34)
			notes += (
				f" It lifts the entrance of the {side} ramp. Down, a ball runs up the ramp; raised, it runs under it, past the opto {opto} to the upkicker {hole}. "
				"IPDB lists two ramps with an elevating entrance."
			)
			refs += (IDENTITY_SOURCE,)
		if address == 14:
			notes += " The crushed car springs back to its full length when it is fired."
		if address == 24:
			notes += (
				" PinMAME's sfight2 block types it as the 'S' relay, lower playfield GameOn. While it is on, the right flipper button works the flipper in front of the car under the window; "
				"the table's RightFlipper1 follows the right flipper key only then. A photographed underside names a relay \"S\" RELAY, near the shooter lane switch (22)."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 25:
			notes += (
				" IPDB says that one of the five flippers turns through 360 degrees, and the script turns that flipper, on the raised rear "
				"playfield, with this output."
			)
			refs += (IDENTITY_SOURCE,)
		if address == 26:
			notes += " PinMAME's System 3 init types it as the 'A' relay: lightbox insert (backbox) illumination. No game run energized it."
		if address == 27:
			notes += " An optional cabinet accessory output: no game run fired it."
		if address == 30:
			notes += " No game run fired it."
		if address == 31:
			notes += (
				" PinMAME's System 3 init types it as the 'T' relay, general illumination. The ROM calls it the tilt relay: it switches the "
				"playfield G.I. off when energized, which the known-working script reproduces. Besides a tilt the ROM uses it to darken the playfield for the car crunch. The placements are gi01-gi14, the "
				"fourteen lights the script switches with it."
			)
			refs += (VPX_TABLE_SOURCE, VPX_EXTRACTION_SOURCE, PHOTOGRAPH_SOURCE)
		if address == 32:
			notes += (
				" PinMAME's System 3 init types it as the 'Q' relay, game on, and passes its state to core_updateSw as the flipper enable: the "
				"synthetic flipper outputs 45-48 follow the buttons only while it is on. GTS3.VBS names it GameOnSolenoid = 32."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		kind = "flasher" if address in FLASHER_SOLENOIDS else SOLENOID_KIND.get(address, "coil")
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {}
		if address in CABINET_SOLENOIDS:
			physical["location"] = CABINET_SOLENOIDS[address]
			extra["spatial"] = not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE)
		elif address == 31:
			physical["location"] = "relay in the cabinet or backbox; the placements are the playfield G.I. it switches"
			extra["spatial"] = located(identifier, "emitter", GI_BULBS)
		else:
			names = SOLENOID_OBJECTS[address]
			if address in SOLENOID_PROJECTED:
				notes += f" Projected onto {SOLENOID_PROJECTED[address]} ({object_label(names[0])})."
			else:
				notes += f" Placed at the retained table's {object_label(names[0])}."
			extra["spatial"] = located(identifier, "emitter" if kind == "flasher" else "effect", names)
			refs += TABLE_REFS
		physical["notes"] = notes
		items.append(_device(
			identifier, SOLENOID_LABELS[address], kind, "pinmame.output.solenoid", address,
			"optional" if address == 27 else "used", refs, physical=physical, **extra,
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
				f"PinMAME fabricates it from the flipper button at public {button} (core_updateSw, CORE_FIRSTLFLIPSOL = 45) while the game-over "
				"relay 32 is energized, and core_getAllSol publishes the power and hold outputs of a pair together. Street Fighter II's flippers are "
				"cabinet-wired (FLIP_SWNO(82,83), no FLIP_SOL), so no CPU driver stands behind it. A press in play raised the pair (run "
				"gameplay); after a tilt, with 32 off, a press raised nothing here (run tilt). core.vbs names the "
				f"hold output s{'LR' if button == 141 else 'LL'}Flipper = {46 if button == 141 else 48}, from which the known-working script turns "
				f"its {'front right flipper' if button == 141 else 'front left flipper'}."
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
		name = ROM_LAMP_NAMES[address]
		notes = (
			f"Strobe {column}, row {row}. In the Lamp Matrix Test LAMP:{shown(address)} blinks this public address while the display names it "
			f"{name} (run lamp-matrix)."
		)
		if address in SPARE_LAMPS:
			items.append(_device(
				identifier, f"Not Used (Lamp {address})", "lamp", "pinmame.output.lamp", address, "unused", core + (RUNTIME_SOURCE, SCRIPT_SOURCE),
				physical={"notes": notes + " The known-working script binds no lamp to it."}, spatial=not_applicable("unused", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		refs = core + (RUNTIME_SOURCE,)
		if address == 1:
			items.append(_device(
				identifier, LAMP_LABELS[address], "lamp", "pinmame.output.lamp", address, "used", refs + (SCRIPT_SOURCE,),
				physical={"location": "cabinet", "notes": notes + " The lamp in the credit button (4). The table has its light L1 in front of the playfield."},
				spatial=not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		obj = LAMP_OBJECTS.get(address, f"l{address:02d}" if address else "l0")
		extra_refs: tuple[str, ...] = ()
		notes += f" The known-working script binds the table's light {obj} to it through vpmMapLights."
		if address in DOUBLED_LAMPS:
			notes += f" Its second light at the same place, {obj[:-1]}, follows it."
		if address in CAR_LAMPS:
			notes += " It lights the car under the window in the middle of the playfield. The six car lamps were off in play, blinked as the car crunch began and then stayed on until it ended (run car)."
		if address in FIGHTER_LEDS:
			notes += (
				" PinMAME's sfight2 block types it as a strobed LED, one of the ''FIGHTER' LEDs' (gts3.c line 743). A photographed apron has seven LEDs over the letters of "
				"FIGHTER. Each pair of hits on the right side targets (94 and 104) lit the next one (run fighter)."
			)
			extra_refs = (PHOTOGRAPH_SOURCE,)
		if address == 60:
			notes += " The sign under the window that lights when the car is smashed (run car)."
		if address in (10, 11, 12, 13):
			notes += (
				" One of the four SPECIAL inserts in the lanes at the flippers. Completing FIGHTER lit the one in the right return lane (12), and the left flipper button moved it "
				"to the right outlane (13) (run fighter)."
			)
		if address in (30, 31):
			notes += " It points at one of the two right side targets; a hit turned it off, and the second target of the pair turned both on again (run fighter)."
		if address in (54, 55, 56):
			notes += " It blinked from the hit on its target on (runs gameplay, fighter)."
		if address == 47:
			notes += " It blinked while the bracelet countdown ran (run shots)."
		if address == 57:
			notes += " The cap of the pop bumper reads SPECIAL WHEN FLASHING."
			extra_refs = (PHOTOGRAPH_SOURCE,)
		if address in (17, 22, 23, 26, 27, 34, 37, 42, 45, 52, 53):
			notes += " The arrow of an opponent: it blinks while the shot defeats them."
		notes += f" Placed at the retained table's {object_label(obj)}."
		extra = {"spatial": located(identifier, "emitter", (obj,))}
		refs += TABLE_REFS + extra_refs
		items.append(_device(identifier, LAMP_LABELS[address], "lamp", "pinmame.output.lamp", address, "used", refs, physical={"notes": notes}, **extra))
	for address in AUX_LAMPS:
		driver = address - 120
		items.append(_device(
			f"lamp.aux-{address}", f"Backbox Flasher #{driver + 1}", "flasher", "pinmame.output.lamp", address, "used", core + (RUNTIME_SOURCE, SCRIPT_SOURCE),
			physical={"location": "backbox", "notes": (
				f"Auxiliary driver board output {driver}: Street Fighter II declares hw.lampCol = 5, so gts3.c's xvia_1_b_w writes VIA U5 port B into "
				"lampMatrix[12], published at 120-127. PinMAME's sfight2 block calls them 'Backbox flasher (from aux board)' and models them as #89 bulbs, where the manual has #67 (gts3.c "
				f"line 744). The Aux Driver Test names driver {driver} only \"AUX DRIVER {driver}\", and the credit button lit public {address} alone there (run "
				"aux-drivers); the Lamp Check self-test flashes 120-127 one after the other. In the games they flashed in changing order as an opponent was defeated, as the bracelet value was awarded and as the "
				f"car was hit or smashed (runs gameplay, bracelet-inner, car). The script binds the table's light L{address} to it, in a column left of the playfield that stands for the backbox."
			)},
			spatial=not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE),
		))
	return items


def displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd", "label": "128x32 dot-matrix display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32,
		"physical_location": "cabinet_or_service",
		"spatial": not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE, MANUAL_SOURCE),
		"provenance": provenance(CORE_SOURCE, RUNTIME_SOURCE, MANUAL_SOURCE),
	}]


def mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, actuators: list[int], sensors: list[int], behavior: str, *refs: str) -> dict[str, Any]:
		return {
			"id": identifier, "label": label, "kind": kind, "actuators": [f"device.{slug(SOLENOID_LABELS[a])}" for a in actuators],
			"sensors": [f"switch.matrix-{s}" for s in sensors], "behavior": behavior, "provenance": provenance(*refs),
		}

	m = (RUNTIME_SOURCE, SCRIPT_SOURCE, CORE_SOURCE)
	return [
		mechanism(
			"mechanism.trough", "Outhole, trough and ball release", "kicker", [29, 28], [21, 31, 22],
			"The power-up screen reads Install 4 Balls: one stays under the window for the car crunch and three play (the manual's parts list counts five). A drained ball lands on the OUTHOLE switch (21) and the "
			"OUTHOLE coil (29) kicks it into the trough. The one TROUGH switch (31) is closed while the trough is full enough; the script closes it with a ball in the second of its "
			"three places. At Start and after a drain the ROM fires BALL RELEASE (28), which feeds the lead ball into the shooter lane and opens 31. The ball closes the SHOOTER LANE "
			"ROLLOVER (22), at which the ROM turns on the game-over relay (32), and the player launches it with a plunger: no coil stands behind it. For multiball the ROM released the second "
			"ball at once, while the first lay in the right upkicker (runs gameplay, multiball).",
			*m,
		),
		mechanism(
			"mechanism.left-ramp-flap", "Left ramp flap and the left upkicker", "diverter", [8, 4], [100, 80, 33],
			"The entrance of the left ramp is a flap. Down, it leads up the ramp, past the TOP LEFT RAMP opto (100). Raised by LEFT RAMP FLAP (8), it lets the ball run "
			"underneath, past the LEFT TROUGH RAMP opto (80), to the BOTTOM LEFT UPKICKER (33), which has a hole of its own in the playfield too. The ROM moves the flap by itself: in the retained games it was "
			"raised for seconds to minutes and lowered again. A ball in 33 makes the ROM show its award, and some seconds later it fires 4, and again 2 s later if 33 is still closed (run "
			"car). In the table the kicker throws the ball up onto the wire ramps.",
			*m, IDENTITY_SOURCE,
		),
		mechanism(
			"mechanism.right-ramp-flap", "Right ramp flap and the right upkicker", "diverter", [9, 5], [110, 90, 34],
			"The same on the right: the RIGHT RAMP FLAP (9) chooses between the ramp, with the TOP RIGHT RAMP opto (110) at its rear end, and the way underneath past the RIGHT TROUGH RAMP "
			"opto (90) to the BOTTOM RIGHT UPKICKER (34) with its coil 5 (runs fighter, shots, multiball).",
			*m, IDENTITY_SOURCE,
		),
		mechanism(
			"mechanism.plunger-gates", "Plunger gates in the wire ramps", "gate", [6, 7], [91, 101, 111],
			"Two ball stop plungers (MA-1723), LEFT (6) and RIGHT (7), close the wire ramps in front of the lanes at the flippers, so that a ball there waits while they are out. The ROM pulled the left one for 3.2 s as "
			"the LEFT WIRE RAMP opto (91) closed, and the right one for 3.2 s as the CENTER WIRE RAMP opto (101) closed and about 2 s after the TOP RIGHT RAMP opto (110); the RIGHT WIRE RAMP opto "
			"(111) moved neither (runs gameplay, shots). In the table each is a wall 50 to 110 units above the playfield that drops while its output is on. The table also has a wire gate at the "
			"rear right that the balls themselves turn; it has no address.",
			*m,
		),
		mechanism(
			"mechanism.top-holes", "Top left and top right hole", "kicker", [10, 11], [13, 14],
			"Two holes at the rear. A ball in the TOP LEFT HOLE (13) counts for the car crunch (BLANKA-1, CAR CRUSH AT 3 in the run gameplay), and the ROM fires 10 until 13 opens. A ball in the TOP RIGHT "
			"HOLE (14) is kicked out by 11 in the same way. In the table both kick the ball forward and a little to the left.",
			*m,
		),
		mechanism(
			"mechanism.car-crunch", "Car crunch under the playfield window", "toy", [14, 24], [15, 81],
			"Under a window in the middle of the playfield a ball of its own, a flipper and a car on springs stand on a lower playfield (IPDB: 'Smashable car', one flipper 'below the playfield'). When the player chooses the car "
			"crunch the ROM fires CAR RESET (14) for about a second, turns on the tilt relay (31), which darkens the playfield, turns off the game-over relay (32), so that the four "
			"upper flippers are dead, and then turns on FLIPPER RELAY (S, 24), with which the right flipper button works the flipper under the window. The six car lamps (2-7) light. Each hit on the car "
			"closes CAR HIT (15), and the display takes a piece off the car. When the car is pushed together to its end, CAR SMASHED (81) closes, WINNER (60) lights, 24 goes off, 14 resets the car and the ROM awards Car Crunch "
			"Bonus 5,000,000. Without that it ends after a countdown of about five seconds (runs car, upkickers). The ball on the main playfield waits in its hole meanwhile.",
			*m, IDENTITY_SOURCE,
		),
		mechanism(
			"mechanism.spinning-flipper", "Spinning flipper on the raised rear playfield", "rotary", [25], [115],
			"A flipper-shaped arm with Chun-Li on it turns on a raised playfield at the rear (IPDB: one flipper that rotates 360 degrees). MOTOR RELAY (B, 25) runs its motor, for 50 V AC and 120 RPM: on from the first switch hit of a ball while the "
			"right ramp flap (9) is down, off while the flap is raised and during the car crunch (runs gameplay, shots, fighter, multiball, car). No switch reports its position. In the table it turns at 0.64 degrees a millisecond, "
			"which the script's comment calls measured from videos, and runs down in about 1.3 s.",
			*m, IDENTITY_SOURCE, PHOTOGRAPH_SOURCE,
		),
		mechanism(
			"mechanism.cpu-fired-coils", "Pop bumper and kicking rubbers", "other", [1, 2, 3], [10, 11, 12],
			"One pop bumper (switch 10, coil 1, lamp 57) and the two slingshots over the flippers (switches 11 and 12, two contacts each, coils 2 and 3). "
			"System 3 has no special-solenoid circuit: the CPU reads each switch and fires its coil (run gameplay), so a consumer drives only the switch. The script "
			"assigns no callbacks to these coils and kicks with its own physics.",
			*m,
		),
		mechanism(
			"mechanism.flippers", "Three cabinet-wired flippers", "other", [32], [82, 83],
			"Of the five flippers (IPDB), three are ordinary ones on the main playfield: two at the front and one higher on the left. The cabinet buttons fire them while the GAME OVER RELAY (Q, 32) is energized, so no CPU "
			"driver appears for them in the solenoid test; PinMAME fabricates 45-48 from the buttons at 141 and 143 while 32 is on. The manual calls the third one TOP LEFT FLIPPER and gives the left button two contacts, one for each flipper on that side. Each coil has a winding for power and one for hold, "
			"and a contact at the end of the stroke between them. The ROM reads the buttons at matrix switches 82 and 83, which core_updateSw copies from 143 and 141, and uses them in the choices it shows: the left "
			"button takes the million award and the right one Car Crunch or Multiball (runs car, multiball).",
			*m, VPM_LIBRARY_SOURCE, IDENTITY_SOURCE, PHOTOGRAPH_SOURCE,
		),
		mechanism(
			"mechanism.relays-and-cabinet", "Relays, knocker and coin meter", "other", [26, 31, 30, 27], [],
			"The LIGHTBOX GI RELAY (A, 26) switches the backbox lightbox illumination and the TILT RELAY (T, 31) the playfield G.I., which goes out "
			"while it is energized (PinMAME's System 3 init types them as the A and T relays). KNOCKER (30) is in the cabinet, and TICKET/COIN METER (27) drives an optional ticket dispenser or coin meter.",
			*m, MANUAL_SOURCE,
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
		item["physical_compatibility"], item["variant_notes"] = DRIVER_COMPATIBILITY[driver_id]
		items.append(item)
	return items


COVERAGE_MISSING = ["spatial_placement"]


def normalized_points() -> dict[str, tuple[float, float]]:
	"""Every table object in playfield space, by the table's own name."""
	return {name: norm(x, y) for name, (_, x, y) in TABLE_POINTS.items()}


def measured() -> tuple[dict[str, Any], dict[str, Any]]:
	"""The register's seed and result against the table's own points."""
	seed = street_fighter_ii_register.load()
	if seed["machine_id"] != MACHINE_ID:
		raise RuntimeError("the Street Fighter II photograph seed does not belong to this machine")
	return seed, street_fighter_ii_register.measure(seed, normalized_points())


def apply_photographs(definition: dict[str, Any], result: dict[str, Any]) -> None:
	"""Validate every placement the photographs confirm. The coordinates stay the table's."""
	points = normalized_points()
	located_items = {
		item["id"]: (device, item) for collection in ("inputs", "outputs") for device in definition[collection]
		for item in (device.get("spatial") or {}).get("placements", [])
	}
	places = street_fighter_ii_register.places(result)
	missing = sorted(set(places) - set(located_items))
	if missing:
		raise RuntimeError(f"Street Fighter II photographs name unknown placements: {missing}")
	for name, place in places.items():
		device, item = located_items[name]
		(compared,) = [check["object"] for check in place["checks"] if "object" in check]
		if (item["x"], item["y"]) != points[compared]:
			raise RuntimeError(f"Street Fighter II placement {name} is not at the object it was compared with")
		item["provenance"]["status"] = "validated"
		item["provenance"]["source_refs"].append(PHOTOGRAPH_SOURCE)
		if PHOTOGRAPH_SOURCE not in device["provenance"]["source_refs"]:
			device["provenance"]["source_refs"].append(PHOTOGRAPH_SOURCE)
		if all(other["provenance"]["status"] == "validated" for other in device["spatial"]["placements"]):
			device["spatial"]["status"] = "validated"
		subject = f"Placement {name.rsplit('.', 1)[1]} is confirmed" if len(device["spatial"]["placements"]) > 1 else "The position is confirmed"
		if "acts_on" in place:
			subject += f" as that of {place['acts_on']}, the part it acts on"
		pages = sorted({check["page"] for check in place["checks"] if "page" in check} | ({place["page"]} - {"picture"}))
		photographs = len({page.removesuffix("-second") for page in pages})
		offsets = [check["offset"] for check in place["checks"] if "page" in check]
		table_offset = max(check["offset"] for check in place["checks"] if "object" in check)
		device["physical"]["notes"] += (
			f" {subject}: a real machine has its {place['opening']} there. Two readers' marks on {photographs} photograph{'s' if photographs > 1 else ''} of it agree within {max(offsets):.4f}, "
			f"and the table's object lies within {table_offset:.4f}."
		)



def manual_facts() -> dict[str, Any]:
	return load_json(FACTS_PATH)


def drawing_seed() -> dict[str, Any]:
	return load_json(DRAWING_PATH)


def _assemble() -> dict[str, Any]:
	"""Everything but the manual's drawing, whose controls are the placements that stand without it."""
	definition = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Street Fighter II", "manufacturer": "Gottlieb", "year": 1993, "kind": "physical_pinball",
			"model_number": "735", "ipdb_id": 2403, "opdb_id": "G5BYQ-MQdBV",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx", "provenance": provenance(VPX_TABLE_SOURCE, status="observed")},
		},
		"coverage": {
			"status": STATUS,
			"missing": COVERAGE_MISSING,
			"dimensions": {
				"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated",
				"physical_wiring": "validated", "mechanisms": "observed", "variant_coverage": "validated",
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
	devices = definition["inputs"] + definition["outputs"]
	for field in ("id", "label"):
		values = [device[field] for device in devices if field == "id" or device["binding"]["group"] == "pinmame.output.lamp"]
		repeated = sorted({value for value in values if values.count(value) > 1})
		if repeated:
			raise RuntimeError(f"Street Fighter II device {field}s are not unique: {repeated}")
	gts3_manual.apply_facts(definition, manual_facts(), MANUAL_SOURCE)
	apply_photographs(definition, measured()[1])
	return definition


def drawing_check() -> dict[str, Any]:
	return gts3_manual.check_drawing(_assemble(), drawing_seed())


def build() -> dict[str, Any]:
	definition = _assemble()
	gts3_manual.apply_drawing(definition, drawing_seed(), DRAWING_SOURCE, MANUAL_SOURCE)
	return definition


SPATIAL_BLOCKERS = [
	"Optos 110 and 111: the switch location drawing prints SW B0 at a black box on the wire ramp in the right lane, its parts-list item is that of the center wire ramp's opto, and no drawing shows a second box there. For optos 80, 90 and 100 "
	"neither reading has a box within the limit of the table's object. A machine photographed from both sides of its ramps would settle which box is which.",
	"Opto 101: the drawing has its box at (0.667, 0.190) and the table its trigger .043 to the left of it. One drawing against one table settles nothing; a photograph of the center wire ramp would.",
	"Top holes 13 and 14 (coils 10, 11), loop 32, flashers 16, 18 and 22: the plastics and ramps of the drawing cover them, or what it draws lies more than the limit from the table's object. The one photograph of a bare rear playfield shows the "
	"board by itself.",
	"The lower playfield under the window: car switches 15 and 81, car lamps 2-7, WINNER (60) and the car reset (14). The drawings print numbers there and draw no socket or contact.",
	"Lamp 37, the targets 92, 102 and 112, and the rollovers 114 and 116: they lie under plastics or ramps on the drawing, and no photograph has controls around them.",
	"Kicking rubbers (11, 12): two contacts stand behind each and the record has one placement at the wall; no retained source shows the two.",
	"Playfield G.I., emitters 3-14 of the tilt relay (31), and flashers 17, 20 and 23: they lie under plastics or ramps, or the table's light has no opening near it. The manual counts 27 lamps, the table has 14 lights.",
	"Outhole and trough (21, 31, 28, 29) and the coils of the ramp flaps (8, 9): the table has virtual objects or the moved part, and the drawing shows their numbers only.",
]


def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	located_inputs, located_outputs, omitted_inputs, omitted_outputs = [], [], [], []
	na_inputs: dict[str, list[int]] = {}
	na_outputs: dict[str, list[dict[str, Any]]] = {}
	statuses: dict[str, int] = {}
	unresolved = []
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
					status = item["provenance"]["status"]
					statuses[status] = statuses.get(status, 0) + 1
					if status != "validated":
						unresolved.append(item["id"])

	def output_key(item: dict[str, Any]) -> tuple[str, int]:
		return (item["group"], item["address"])

	return {
		"format": "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": MACHINE_ID,
		"status": "observed",
		"blockers": SPATIAL_BLOCKERS,
		"coordinate_convention": {
			"space": "playfield",
			"source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": "x/952; 0=left, 1=right",
			"y": "y/2162; 0=rear/backglass, 1=apron/player",
		},
		"extraction": {"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "source_ref": VPX_EXTRACTION_SOURCE},
		"source_hashes": {"embedded_script_sha256": EMBEDDED_SCRIPT_SHA256, "table_sha256": TABLE_SHA256},
		"photograph_check": {"source_refs": [PHOTOGRAPH_SOURCE], **street_fighter_ii_register.report(measured()[1])},
		"drawing_check": {"source_refs": [MANUAL_SOURCE, DRAWING_SOURCE], **gts3_manual.report(drawing_seed(), drawing_check())},
		"placement_count": sum(statuses.values()),
		"placement_status_counts": dict(sorted(statuses.items())),
		"resolved_input_addresses": sorted(located_inputs),
		"resolved_output_bindings": sorted(located_outputs, key=output_key),
		"not_applicable_inputs": {reason: sorted(values) for reason, values in sorted(na_inputs.items())},
		"not_applicable_outputs": {reason: sorted(values, key=output_key) for reason, values in sorted(na_outputs.items())},
		"omitted_inputs": sorted(omitted_inputs),
		"omitted_outputs": sorted(omitted_outputs, key=output_key),
		"projections": (
			[{"group": "pinmame.input.switch", "address": address, "reason": f"Projected onto {reason}."} for address, reason in sorted(SWITCH_PROJECTED.items())]
			+ [{"group": "pinmame.output.solenoid", "address": address, "reason": f"Projected onto {reason}."} for address, reason in sorted(SOLENOID_PROJECTED.items())]
		),
		"excluded_object_classes": [
			"The second lights l17, l22, l23, l26, l27, l34, l37, l42, l45, l47, l52 and l53, which follow the bound lights at the same places",
			"Lights L1, L120-L127, F01, F02 and gibg beside the playfield, which stand for the cabinet and the backbox",
			"Lightmap and baked-mesh primitives (LM_..., BM_...), which are render helpers; their place is used for no part",
			"Walls WireDiverter1 and WireDiverter2 and triggers TriggerWD1 and TriggerWD2, the wire gate at the rear right that the balls turn",
		],
		"unresolved": sorted(unresolved),
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	check = report["photograph_check"]
	lines = [
		"# Street Fighter II (Gottlieb, 1993) spatial review",
		"",
		f"Status: {report['status']}. The machine record stays `partial` at `machines/partial/gottlieb/street-fighter-ii-1993.json`; its spatial "
		f"dimension stays open because of the {len(report['blockers'])} blockers below.",
		"",
		f"The geometry source is the retained `{TABLE_FILENAME}`, SHA-256 `{TABLE_SHA256}`. Its embedded script (SHA-256 "
		f"`{EMBEDDED_SCRIPT_SHA256}`) binds every controller address as the pinned known-working script does. Bounds are `{TABLE_BOUNDS}`; "
		"every coordinate is x/952 and y/2162, rounded to at most six places. "
		"`evidence/excerpts/gottlieb.street-fighter-ii.1993/vpx-table-objects.md` lists each placed object and its coordinate, and the curator's "
		"`verify_retained_table` re-derives every coordinate from the retained extraction.",
		"",
		"## Evidence decisions",
		"",
		"- Every published coordinate is that of a table object: the one the script binds to the address, or for 20 and 30 the one that bears the number. The script swaps these two; their notes say why "
		"the definition does not.",
		"- Coils, the trough switch and the two car switches, which have no object of their own, are documented projections onto their mechanism's object.",
		f"- {len(check['measured']) + len(check['follow_a_measured_part'])} placements are validated by `tools/street_fighter_ii_register.py`. Four photographs show one complete machine from above, rear to front, and one "
		"its underside. Each is fitted to the table's playfield picture by the inserts, holes and slots that both show and by patches of printed "
		f"artwork matched between them. Two readers marked every photograph without table data. A placement counts if every mark and the table's object lie within {check['limit']} "
		"normalized of it, if both readers marked it on at least one photograph, and if the controls of at least one photograph enclose it. A control closer than .02 to the placement takes no part in its check.",
		"- The photographs show where an insert or slot is, not which lamp or switch belongs to it. For lamps that comes from the printed insert, the ROM's names and the script.",
		"- The retained table's playfield picture is baked into a perspective texture. `playfield-picture.png` is that texture warped back onto the table's plane; the photographs' README.md gives the matrix.",
		"- Controls dropped because they missed the fit: the upper right green insert on `top-1.jpg`, GUILE and its DOUBLE there for the second reader, the left upkicker's hole on `top-2.jpg` and `top-3.jpg`, and "
		"three openings on the underside. `underside-2.jpg` gave too few controls and is not used.",
		"- All five photographs show one machine. So no position outside their controls is accepted.",
		"",
		"## Measured on a real machine",
		"",
		"| Placement | x, y | Opening | Checks | Largest offset |",
		"| --- | --- | --- | --- | --- |",
	]
	for name, item in check["measured"].items():
		lines.append(f"| `{name}` | {item['x']}, {item['y']} | {item['opening']} | {item['checks']} | {item['largest_offset']} |")
	lines += ["", "These take the place of the confirmed part they act on: " + ", ".join(f"`{coil}` ({part})" for coil, part in check["follow_a_measured_part"].items()) + ".", ""]
	lines += gts3_manual.report_lines(report["drawing_check"])
	lines += ["## Explicit projections", ""]
	for entry in report["projections"]:
		lines.append(f"- {'Switch' if entry['group'] == 'pinmame.input.switch' else 'Solenoid'} {entry['address']}: {entry['reason']}")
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
		"Every controller address is enumerated with a semantic disposition taken from the ROM's own service tests, the mechanisms are covered, "
		"and polarity is settled for every switch by the read path, the ROM's Switch Matrix Test and the known-working script. Promotion to "
		f"`author_ready` is refused because {len(report['unresolved'])} placements still rest on one community table's geometry alone, so "
		"`coverage.missing` is `[\"spatial_placement\"]`.",
		"",
	]
	return "\n".join(lines)


def generate(root: Path = ROOT) -> Path:
	stale = root / STALE_DEFINITION_PATH.relative_to(ROOT)
	if stale.exists():
		if STATUS != "author_ready":
			raise RuntimeError(f"refusing to replace the author-ready Street Fighter II definition with a {STATUS} one: {stale}")
		stale.unlink()
	definition = build()
	write_json(root / DEFINITION_PATH.relative_to(ROOT), definition)
	write_json(root / SEED_PATH.relative_to(ROOT), definition)
	report = build_spatial_report(definition)
	write_json(root / SPATIAL_REPORT_PATH.relative_to(ROOT), report)
	write_text(root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT), render_spatial_report(report))
	return root / DEFINITION_PATH.relative_to(ROOT)


def check(root: Path = ROOT) -> None:
	definition_path = root / DEFINITION_PATH.relative_to(ROOT)
	seed_path = root / SEED_PATH.relative_to(ROOT)
	if (root / STALE_DEFINITION_PATH.relative_to(ROOT)).exists():
		raise RuntimeError(f"Street Fighter II is recorded {STATUS} but a stale artifact exists at {STALE_DEFINITION_PATH}")
	definition = build()
	expected = canonical_bytes(definition)
	if not definition_path.is_file() or definition_path.read_bytes() != expected:
		raise RuntimeError(f"Street Fighter II definition drifted from its deterministic curator: {definition_path}")
	if not seed_path.is_file() or seed_path.read_bytes() != expected:
		raise RuntimeError(f"Street Fighter II seed is not byte-identical to the definition: {seed_path}")
	report = build_spatial_report(definition)
	report_path = root / SPATIAL_REPORT_PATH.relative_to(ROOT)
	markdown_path = root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT)
	if not report_path.is_file() or report_path.read_bytes() != canonical_bytes(report):
		raise RuntimeError(f"Street Fighter II spatial report drifted from its deterministic curator: {report_path}")
	if not markdown_path.is_file() or markdown_path.read_text(encoding="utf-8") != render_spatial_report(report):
		raise RuntimeError(f"Street Fighter II spatial review drifted from its deterministic curator: {markdown_path}")
	print("Street Fighter II definition, seed, and spatial report match the deterministic curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator, the definition, and the pinned seed")
	mode.add_argument("--regenerate", action="store_true", help="Write the definition, the pinned seed and the spatial report")
	args = parser.parse_args()
	if args.check:
		check(ROOT)
	else:
		print(f"Wrote {generate(ROOT)}")


if __name__ == "__main__":
	main()
