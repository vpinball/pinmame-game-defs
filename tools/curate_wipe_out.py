"""Curate the physical Gottlieb Wipe Out (1993) machine definition.

The builder is side-effect free and deterministic: every reviewed label is a literal here, so regeneration reproduces
the canonical definition, its pinned seed and the spatial report byte for byte without reading the external evidence
roots. ``--check`` refuses drift, and ``--regenerate`` is the only path that writes them.

Wipe Out is a Gottlieb System 3 DMD machine (``GEN_GTS3``, ``mGTS3DMDS``) with the drivers ``wipeout`` and ``wipeouta``, both
declared ``INITGAME2(..., DMD, FLIP8182, 4, SNDBRD_GTS3, 4)``: the cabinet port flagged ``0x8000`` (coins, Start, Tournament and
Front Door on public 0-6), cabinet-wired flippers copied into matrix switches 81 and 82 from PinMAME's flipper column (public
143 and 141), and ``hw.lampCol = 4``, so no auxiliary driver board and no lamps 120-127. The ROM's own service tests
name every switch, lamp and solenoid, and a harness run of each pairs the name with the public address it drives or reads
(``evidence/runtime/gts3/wipe-out-wipeout-service-tests.json``). The instruction manual adds the wiring, coils, fuses and bulbs
(``tools/seeds/gottlieb/wipe-out-1993-manual.json``).

Playfield positions are those of the retained VPX table, whose embedded script binds every controller address as the pinned
script does; ``verify_retained_table`` re-derives each literal from the retained extraction and OBJ export.
``tools/wipe_out_register.py`` compares them with a factory drawing and with photographs of real machines, and
``apply_photographs`` validates the ones these confirm. ``drawing_check`` does the same with the plain playfield drawing of the
manual. The rest stay ``observed``.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import re
import sys
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text

if str(Path(__file__).resolve().parent) not in sys.path:
	sys.path.insert(0, str(Path(__file__).resolve().parent))

import gts3_manual
import wipe_out_register
from playfield_register import extrapolation_figures


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.wipe-out.1993"
PARTIAL_PATH = ROOT / "machines/partial/gottlieb/wipe-out-1993.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/gottlieb/wipe-out-1993.json"
STATUS = "partial"
DEFINITION_PATH = AUTHOR_READY_PATH if STATUS == "author_ready" else PARTIAL_PATH
STALE_DEFINITION_PATH = PARTIAL_PATH if STATUS == "author_ready" else AUTHOR_READY_PATH
SEED_PATH = ROOT / "tools/seeds/gottlieb/wipe-out-1993.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/gottlieb/wipe-out-1993.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/gottlieb/wipe-out-1993.md"
KNOWLEDGE_PATH = "knowledge/gottlieb/wipe-out-1993.md"
EXCERPT_DIRECTORY = ROOT / "evidence/excerpts" / MACHINE_ID
RUNTIME_EVIDENCE_PATH = ROOT / "evidence/runtime/gts3/wipe-out-wipeout-service-tests.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-gts3"
IDENTITY_SOURCE = "identity.gottlieb.wipe-out.1993"
SHEET_SOURCE = "manual.wipe-out.sammy-instruction-sheet"
RUNTIME_SOURCE = "runtime.wipe-out.wipeout-service-tests"
SCRIPT_SOURCE = "vpx-script.wipe-out-edizzle-kiwi-1-1-0"
VPM_LIBRARY_SOURCE = "vpm-script-library.gts3-vbs"
VPM_LIBRARY_URI = "external:pinmame-review-artifacts/vpm-script-libs/gts3.vbs"
VPM_GTS3_SHA256 = "66c329fa86e97d2f10a8036a9a6527be6a67ce59bb3591962aa1c8a9da101314"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"

STANDALONE_REVISION = "15d112648a1b94b9f59eb8b3c335d57283653c50"
IPDB_PAGE_SHA256 = "1d55de5b7cf52cabce9f580ca63565482b847ca2c86a0ffb7e475f640c0ce5a6"
SHEET_COVER_SHA256 = "811cc18c393a07614e26abe66084c6e763cac54318a2843794a8bed6db6bba22"
SHEET_PLAY_SHA256 = "ddf15f79ebfd10ac4db062423896f9c6c14d64e1a0905d43578f4654f323ff0c"
# The pinned Git blob (LF, 47,645 bytes); the local checkout materializes it with CRLF as 6425d07d...
SCRIPT_SHA256 = "3c5939f32ee0ccba07ee50e32d737954d78accd2a0edf01c426a6afecd7d726b"
SCRIPT_CHECKOUT_SHA256 = "6425d07dfa7c960f5b4a0cd64a07167de6a427efcccef24511326bfd06de93e0"

# The retained table, under the working root's vpx-sources.
VPX_TABLE_SOURCE = "vpx-table.wipe-out-edizzle-kiwi-1-1-0"
VPX_EXTRACTION_SOURCE = "vpx-extraction.wipe-out-edizzle-kiwi-1-1-0"
VPX_OBJ_SOURCE = "vpx-obj-export.wipe-out-edizzle-kiwi-1-1-0"
VPX_DIRECTORY = Path("gottlieb/wipe-out-1993/edizzle-kiwi-v1.1.0")
TABLE_FILENAME = "Wipe Out (Premier 1993) 1.1.0.vpx"
TABLE_RELATIVE_PATH = VPX_DIRECTORY / "source" / TABLE_FILENAME
TABLE_SHA256 = "9365d68fd0106176f5a89c87ff0d572bd17143eab597a655f12fc3f736af18c5"
TABLE_BYTES = 64176128
# The embedded script as vpxtool extracts it (CRLF, 49,192 bytes).
EMBEDDED_SCRIPT_SHA256 = "d7198561431baad2f01581fac13afdf02ef9d4f778c28d5e8de418e246551ed5"
EXTRACTION_RELATIVE_PATH = VPX_DIRECTORY / "extracted-vpxtool"
EXTRACTION_MANIFEST_RELATIVE_PATH = VPX_DIRECTORY / "extracted-vpxtool.manifest.json"
EXTRACTION_FILE_COUNT = 1369
EXTRACTION_TOTAL_BYTES = 81147811
# SHA-256 of the canonical manifest bytes, so a changed extraction with a refreshed manifest is refused.
EXTRACTION_MANIFEST_SHA256 = "f4453517ae78113d7b005afad7d62876e98bcf2575d3f0d9a72a6cbcdb29ff74"
OBJ_RELATIVE_PATH = VPX_DIRECTORY / "export-obj-vpu" / "Wipe Out (Premier 1993) 1.1.0.obj"
OBJ_SHA256 = "954ccaf7e588c9bb32143bc25edcabeb98c18fcb8f7ba974ca15a93f7842e673"
VPXTOOL_VERSION = "vpxtool git:v0.33.3"

# Photographs of real machines, retained under the review-artifacts root with their pages and digests.
PHOTOGRAPH_DIRECTORY = "gottlieb.wipe-out.1993/machine-photographs-2027-01-01"
PHOTOGRAPH_MANIFEST_SHA256 = "70301c1d9b94474e91da1467a2eb75564041a7dffacbe03831458976ff8b7034"
PHOTOGRAPH_SOURCE = "photographs.wipe-out.2027-01-01"

# The instruction manual: page images of a public scan, and two readings of its plain playfield drawing.
MANUAL_SOURCE = "manual.gottlieb.wipe-out.operation"
MANUAL_URI = "https://www.scribd.com/document/649634248/Wipe-Out-Gottlieb-1993-Manual"
MANUAL_DIRECTORY = "by-machine/gottlieb.wipe-out.1993/scribd-649634248"
MANUAL_MANIFEST_SHA256 = "bf1616825b25a9a00bafb04ffaecb62756e421c8219e5bec04cd5aa62b31127b"
DRAWING_SOURCE = "drawing-readings.wipe-out.2027-01-01"
FACTS_PATH = ROOT / "tools/seeds/gottlieb/wipe-out-1993-manual.json"
DRAWING_PATH = ROOT / "tools/seeds/gottlieb/wipe-out-1993-drawing.json"

PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2162.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2162"

# (left, right) in the driver's own FLIP_SWNO macro order (FLIP8182).
FLIP_SWNO = (81, 82)

DRIVER_IDS = ("wipeout", "wipeouta")
DRIVER_COMPATIBILITY = {
	"wipeout": (
		"identical",
		"Root driver (gprom.bin, CRC 1161cdb7), declared INITGAME2(wipeout, DMD, FLIP8182, 4, SNDBRD_GTS3, 4) in pinned "
		"src/wpc/gts3games.c lines 482-493. Its power-up screen reads WIPEOUT / (Install 4 Balls) / Game #738/2, ID #000000 / GPROM "
		"CHECKSUM-1F9B; 738 is IPDB's model number for the machine. Every runtime probe here ran on it, and the known-working "
		"script loads it (cGameName = \"wipeout\").",
	),
	"wipeouta": (
		"compatible",
		"Another program ROM for the same machine (wipe_out_738_gprom.bin, CRC 968da1ac) with the same DMD, sound and game "
		"declaration as wipeout (gts3games.c lines 495-503). PinMAME's comment there says that the other ROMs were identical when "
		"dumped and that this one also reports itself as revision 2. It was not run here, because the ROM is not in the library used, "
		"so no difference in its rules is known.",
	),
}

# --- Switches. Public addresses are Gottlieb's own decimal numbers (gts3_sw2m): tens digit strobe, units digit return.
# ROM_SWITCH_NAMES is the name the Switch Matrix Test (self-test 5) displays while the host holds the address at 1.
ROM_SWITCH_NAMES = {
	0: "COIN CHUTE #1 -LEFT", 1: "COIN CHUTE #2 -RIGHT", 2: "COIN CHUTE #3 -CENTER", 3: "COIN CHUTE #4",
	5: "TOURNAMENT", 6: "FRONT DOOR (SERVICE)", 7: "DROP TARGET #1", 10: "TOP POP BUMPER", 11: "CENTER POP BUMPER",
	12: "BOTTOM POP BUMPER", 13: "LEFT KICKING RUBBER", 14: "RIGHT KICKING RUBBER", 15: "TOP R KICKING RUBBER",
	16: "SPOT TARGET \"M\"", 17: "DROP TARGET #2", 20: "TOP LEFT RO - SLALOM", 21: "CENTER LEFT RO-SLALOM",
	22: "BOTTOM LEFT RO-SLALOM", 23: "PANIC BUTTON - INNER", 24: "OUTHOLE", 25: "SHOOTER LANE RO", 26: "SPOT TARGET \"O\"",
	27: "DROP TARGET #3", 30: "TOP RIGHT RO - SLALOM", 31: "CENTER R RO - SLALOM", 32: "BOTTOM R RO - SLALOM",
	33: "PANIC BUTTON - OUTER", 34: "TROUGH", 35: "UPKICKER", 36: "SPOT TARGET \"G\"", 37: "DROP TARGET #4",
	80: "LEFT SCOOP (OPTO)", 81: "LEFT FLIPPER", 82: "RIGHT FLIPPER", 85: "ROLLUNDER", 92: "\"B\" SPOT TARGET",
	93: "\"O\" SPOT TARGET", 94: "\"W\" SPOT TARGET", 95: "\"L\" SPOT TARGET", 100: "R RAMP (OPTO)", 102: "LEFT OUT ROLLOVER",
	103: "RIGHT OUT ROLLOVER", 104: "SKI LIFT ROLLOVER", 105: "CENTER SPOT TARG \"L\"", 110: "STARTING GATE (OPTO)",
	112: "LEFT RETURN ROLLOVER", 113: "RIGHT RETURN ROLLOVER", 115: "LEFT SPOT TARGET \"U\"",
}
MATRIX_ADDRESSES = tuple(column * 10 + row for column in range(12) for row in range(8))
UNUSED_SWITCHES = frozenset(address for address in MATRIX_ADDRESSES if address not in ROM_SWITCH_NAMES and address != 4)
SWITCH_LABELS = {
	0: "Coin Chute #1 (Left)", 1: "Coin Chute #2 (Right)", 2: "Coin Chute #3 (Center)", 3: "Coin Chute #4",
	4: "Credit Button (Start)", 5: "Tournament Button", 6: "Front Door (Service)", 7: "Drop Target #1",
	10: "Top Pop Bumper", 11: "Center Pop Bumper", 12: "Bottom Pop Bumper", 13: "Left Kicking Rubber",
	14: "Right Kicking Rubber", 15: "Top Right Kicking Rubber", 16: "MOGUL Spot Target \"M\"", 17: "Drop Target #2",
	20: "Top Left Slalom Rollover", 21: "Center Left Slalom Rollover", 22: "Bottom Left Slalom Rollover",
	23: "Panic Button (Inner)", 24: "Outhole", 25: "Shooter Lane Rollover", 26: "MOGUL Spot Target \"O\"", 27: "Drop Target #3",
	30: "Top Right Slalom Rollover", 31: "Center Right Slalom Rollover", 32: "Bottom Right Slalom Rollover",
	33: "Panic Button (Outer)", 34: "Trough", 35: "Upkicker", 36: "MOGUL Spot Target \"G\"", 37: "Drop Target #4",
	80: "Left Scoop Opto", 81: "Left Flipper (Matrix Copy)", 82: "Right Flipper (Matrix Copy)", 85: "Rollunder",
	92: "BOWL Spot Target \"B\"", 93: "BOWL Spot Target \"O\"", 94: "BOWL Spot Target \"W\"", 95: "BOWL Spot Target \"L\"",
	100: "Right Ramp Opto", 102: "Left Outlane Rollover", 103: "Right Outlane Rollover", 104: "Ski Lift Rollover",
	105: "MOGUL Spot Target \"L\" (Center)", 110: "Starting Gate Opto", 112: "Left Return Rollover", 113: "Right Return Rollover",
	115: "MOGUL Spot Target \"U\" (Left)",
}
OPTO_SWITCHES = frozenset({80, 100, 110})
CABINET_SWITCH_ROLES = {
	0: "cabinet.coin", 1: "cabinet.coin", 2: "cabinet.coin", 3: "cabinet.coin", 4: "cabinet.start", 5: "cabinet.service",
	6: "cabinet.coin-door", 81: "cabinet.flipper", 82: "cabinet.flipper",
}
CABINET_SWITCH_TYPES = {4: "button", 5: "button"}
# What the ROM did with the address at 1 outside the Switch Matrix Test.
ROM_RUNTIME = {
	0: "the Front Door Test counted a coin on chute 1 for each pulse at 1 (run front-door), and two pulses gave one credit in attract mode (run gameplay)",
	1: "the Front Door Test counted a coin on chute 2 for the pulse at 1 (run front-door)",
	2: "the Front Door Test counted a coin on chute 3 for the pulse at 1 (run front-door)",
	3: "the Front Door Test counted a coin on chute 4 for the pulse at 1 (run front-door)",
	4: "with one credit a pulse at 1 started a game (run gameplay)",
	7: "the bank's reset (11) fired when the last of the four drop targets closed (runs gameplay, ski-lift)",
	17: "the bank's reset (11) fired when the last of the four drop targets closed (runs gameplay, ski-lift)",
	27: "the bank's reset (11) fired when the last of the four drop targets closed (runs gameplay, ski-lift)",
	37: "the bank's reset (11) fired when it closed as the last of the four drop targets (runs gameplay, ski-lift)",
	10: "of three pulses at 1 during a game the first and third fired its coil (1), and each flashed the lamp in its cap (14) (run gameplay)",
	11: "of three pulses at 1 during a game the second fired its coil (2), and each flashed the lamp in its cap (15) (run gameplay)",
	12: "of three pulses at 1 during a game the first fired its coil (3), and each flashed the lamp in its cap (16) (run gameplay)",
	13: "of three pulses at 1 during a game the first and third fired its coil (4) (run gameplay)",
	14: "of three pulses at 1 during a game the first fired its coil (5) (run gameplay)",
	15: "of three pulses at 1 during a game the first two fired its coil (6) (run gameplay)",
	16: "a pulse at 1 flashed 18, LEFT CENTER #67 (run gameplay)",
	26: "a pulse at 1 flashed 18, LEFT CENTER #67 (run gameplay)",
	36: "a pulse at 1 flashed 18, LEFT CENTER #67 (run gameplay)",
	20: "a pulse at 1 with the ball on the slalom flashed the six flashers 17-22 (run slalom)",
	31: "a pulse at 1 with the ball on the slalom flashed the six flashers 17-22 (run slalom)",
	22: "as the third slalom rollover of a run it ended the slalom: the ROM turned the game-over relay (32) on again, which hands the buttons back to the flippers (run slalom)",
	24: "at Start and after a drain the ROM fired 29, OUTHOLE, while it was at 1 (runs gameplay, tilt)",
	25: "the flasher 19, which the ROM flashes while a ball is to be served, stopped after the ball closed it (run gameplay)",
	33: "a pulse at 1 flashed 21, RIGHT CENTER #67 (run gameplay)",
	34: "every game here was started with it and the outhole switch (24) at 1 (runs gameplay, ski-lift, slalom, tilt)",
	35: "closing it in a game started the round HOT DOGGIN': the ROM turned the playfield lights off with 31 for about 6 s and then kicked the ball out with 10 (run gameplay)",
	80: "a pulse at 1 flashed 18, LEFT CENTER #67 (run gameplay)",
	85: "a pulse at 1 flashed 20, RIGHT TOP #67 (run gameplay)",
	92: "the fourth of the BOWL targets to close (95, after 92, 93 and 94) flashed the six flashers 17-22 (run gameplay)",
	93: "the fourth of the BOWL targets to close (95, after 92, 93 and 94) flashed the six flashers 17-22 (run gameplay)",
	94: "the fourth of the BOWL targets to close (95, after 92, 93 and 94) flashed the six flashers 17-22 (run gameplay)",
	95: "it closed as the fourth of the BOWL targets, after 92, 93 and 94, and flashed the six flashers 17-22 (run gameplay)",
	100: "a pulse at 1 flashed 20, RIGHT TOP #67 (run gameplay), and with it just before, closing the starting gate opto (110) began a slalom run (run slalom)",
	104: "the first ball to close it in a game made the ROM turn on 25, SKI LIFT MOTOR RELAY, and serve another ball with 28 at once (runs gameplay, ski-lift)",
	110: "held at 1 after a pulse of the right ramp opto (100) it began a slalom run: the ROM turned the game-over relay (32) and the ski lift gate (7) off, and about 2.2 s later the gate on again with a pulse of the starting gate's plunger (13) (run slalom)",
	81: "with the left flipper button (143), which core_updateSw copies into it, at 1, the menu stepped to the next item (run nvram-init)",
	82: "with the right flipper button (141), which core_updateSw copies into it, at 1, the menu selected SELF-TEST and each test stepped to its next item (runs lamp-matrix, solenoids, front-door)",
}
# The known-working script's writer for each playfield switch. The embedded script has the same line numbers.
SCRIPT_WRITERS = {
	7: "the dtDrop drop target object writes it, 1 while the target is down (line 203)",
	17: "the dtDrop drop target object writes it, 1 while the target is down (line 203)",
	27: "the dtDrop drop target object writes it, 1 while the target is down (line 203)",
	37: "the dtDrop drop target object writes it, 1 while the target is down (line 203)",
	10: "Bumper1_Hit pulses it (line 450)", 12: "Bumper2_Hit pulses it (line 451)", 11: "Bumper3_Hit pulses it (line 452)",
	13: "the left slingshot pulses it (lines 460-483)", 14: "the right slingshot pulses it (lines 493-516)",
	15: "the top right slingshot pulses it (lines 526-547)",
	16: "sw16_Hit pulses it (line 561)", 26: "sw26_Hit pulses it (line 562)", 36: "sw36_Hit pulses it (line 563)",
	105: "sw105_Hit pulses it (line 564)", 115: "sw115_Hit pulses it (line 565)", 92: "sw92_Hit pulses it (line 566)",
	93: "sw93_Hit pulses it (line 567)", 94: "sw94_Hit pulses it (line 568)", 95: "sw95_Hit pulses it (line 569)",
	23: "sw23_Hit writes 1 and sw23_Unhit 0 (lines 570-571)", 33: "sw33_Hit pulses it (line 573)",
	24: "bsTrough.InitSw names it the stack's entry switch, 1 while a drained ball waits in the outhole (line 192)",
	34: "bsTrough.InitSw names it the stack's first position, 1 while the trough holds a ball (line 192)",
	35: "sw35_hit writes 1 (line 435), and RightKicker 0 when it kicks the ball out (line 419)",
	20: "sw20_hit writes 1 and sw20_unhit 0 (lines 593-594)", 21: "sw21_hit writes 1 and sw21_unhit 0 (lines 595-596)",
	22: "sw22_hit writes 1 and sw22_unhit 0 (lines 597-598)", 30: "sw30_hit writes 1 and sw30_unhit 0 (lines 599-600)",
	31: "sw31_hit writes 1 and sw31_unhit 0 (lines 601-602)", 32: "sw32_hit writes 1 and sw32_unhit 0 (lines 603-604)",
	25: "sw25_hit writes 1 and sw25_unhit 0 (lines 606-607)", 80: "sw80_hit writes 1 and sw80_unhit 0 (lines 609-610)",
	85: "sw85_hit writes 1 and sw85_unhit 0 (lines 612-613)", 100: "sw100_hit writes 1 and sw100_unhit 0 (lines 614-615)",
	102: "sw102_hit writes 1 and sw102_unhit 0 (lines 616-617)", 112: "sw112_hit writes 1 and sw112_unhit 0 (lines 618-619)",
	113: "sw113_hit writes 1 and sw113_unhit 0 (lines 620-621)", 103: "sw103_hit writes 1 and sw103_unhit 0 (lines 622-623)",
	104: "sw104_hit writes 1 and sw104_unhit 0 (lines 624-625)", 110: "sw110_hit writes 1 and sw110_unhit 0 (lines 627-628)",
}

# --- Solenoids. ROM_COIL_NAMES[public] is the Relay & Solenoid Test's name for driver (public - 1).
ROM_COIL_NAMES = {
	1: "TOP POP BUMPER", 2: "CENTER POP BUMPER", 3: "BOTTOM POP BUMPER", 4: "LEFT KICKING RUBBER", 5: "RIGHT KICKING RUBBER",
	6: "TOP R.KICKING RUBBER", 7: "SKI LIFT GATE", 8: "LEFT SLALOM", 9: "RIGHT SLALOM", 10: "UPKICKER", 11: "4 BANK RESET",
	12: "(NOT USED)", 13: "STARTING GATE PLUNGER", 14: "TOP POP BUMPER #44", 15: "CENTER POP BUMPER #44",
	16: "BOTTOM POP BUMPER #44", 17: "LEFT BOTTOM #67", 18: "LEFT CENTER #67", 19: "LEFT TOP #67", 20: "RIGHT TOP #67",
	21: "RIGHT CENTER #67", 22: "RIGHT BOTTOM #67", 23: "LIGHTBOX #904 (3)", 24: "LIGHTBOX #904 (3)",
	25: "SKI LIFT MOTOR RELAY", 26: "LIGHTBOX RELAY (A)", 27: "TICKET/COIN METER", 28: "BALL RELEASE", 29: "OUTHOLE",
	30: "KNOCKER", 31: "TILT RELAY (T)", 32: "GAME OVER RELAY (Q)",
}
SOLENOID_LABELS = {
	1: "Top Pop Bumper Coil", 2: "Center Pop Bumper Coil", 3: "Bottom Pop Bumper Coil", 4: "Left Kicking Rubber Coil",
	5: "Right Kicking Rubber Coil", 6: "Top Right Kicking Rubber Coil", 7: "Ski Lift Gate", 8: "Left Slalom Coil",
	9: "Right Slalom Coil", 10: "Upkicker Coil", 11: "4-Bank Drop Target Reset", 12: "Not Used (Solenoid 12)",
	13: "Starting Gate Plunger", 14: "Top Pop Bumper Flasher", 15: "Center Pop Bumper Flasher", 16: "Bottom Pop Bumper Flasher",
	17: "Left Bottom Flasher", 18: "Left Center Flasher", 19: "Left Top Flasher", 20: "Right Top Flasher",
	21: "Right Center Flasher", 22: "Right Bottom Flasher", 23: "Lightbox Flashers #1", 24: "Lightbox Flashers #2",
	25: "Ski Lift Motor Relay", 26: "Lightbox Relay (A)", 27: "Ticket/Coin Meter", 28: "Ball Release", 29: "Outhole Kicker",
	30: "Knocker", 31: "Tilt Relay (T)", 32: "Game Over Relay (Q)",
}
FLASHER_SOLENOIDS = frozenset(range(14, 25))
LIGHTBOX_FLASHERS = frozenset({23, 24})
UNUSED_SOLENOIDS = frozenset({12})
SOLENOID_KIND = {25: "relay", 26: "relay", 31: "relay", 32: "relay"}
SOLENOID_CALLBACKS = {
	7: "skiliftgate (line 637), which swings the gate blade GateF1 to its end position while the output is on and back when it is off (lines 674-682)",
	8: "LSlalom (line 639), which tips the slalom to one side: it makes one of the two rows of rubbers along the slalom solid and the other not, and turns the two side blades (lines 869-915)",
	9: "RSlalom (line 640), which tips the slalom to the other side (lines 917-963)",
	10: "RightKicker (line 641), which kicks the ball out of Kicker sw35 and opens 35 (lines 416-425)",
	11: "dtDropSDUp (line 642), which raises the dtDrop drop targets 7, 17, 27 and 37",
	13: "startgate (line 644), which drops the pin BL2 while the output is on and raises it again when it is off (lines 692-699)",
	14: "its lamp 154 (line 645), drawn as the sprite f114 (line 1151)", 15: "its lamp 155 (line 646), which fades l115 (line 1152)",
	16: "its lamp 156 (line 647), which fades l116 (line 1153)", 17: "its lamp 157 (line 648), which fades l117 (line 1154)",
	18: "its lamp 158 (line 649), which fades l118 and the sprite f118 (lines 1155-1156)",
	19: "its lamp 159 (line 650), which fades l119 and the sprite f119 (lines 1157-1158)",
	20: "its lamp 160 (line 651), which fades l120 and the sprite f120 (lines 1159-1160)",
	21: "its lamp 161 (line 652), which fades l121 and the sprite f121 (lines 1161-1162)",
	22: "its lamp 162 (line 653), which fades L122 (line 1163)",
	23: "its lamp 163 (line 654), which fades the three backbox sprites f123, f123a and f123b (lines 1167-1169)",
	24: "its lamp 164 (line 655), which fades the three backbox sprites f124, f124a and f124b (lines 1171-1173)",
	25: "SkiLiftMotor (line 656), which runs the lift's belt while the output is on and carries a waiting ball from Kicker KSLIn1-3 to KSLOut (lines 705-863)",
	26: "LightBox (line 657), which turns the backbox lights fbb1-fbb41 off while the relay is on (lines 664-668)",
	28: "bsTrough.SolOut (line 658), which kicks the lead ball out of the trough stack at Kicker Ballrelease",
	29: "bsTrough.SolIn (line 659), which moves a drained ball from the outhole into the stack",
	30: "a knocker sound (line 660)",
	31: "TiltRelay (line 661), which turns the playfield G.I. collection off while the relay is on (lines 994-1001)",
	32: "SolRun (line 662), which passes the state to vpmNudge.SolGameOn and lets the slingshots kick (lines 1003-1013)",
}
SOLENOID_RUNTIME = {
	1: "fired on pulses of its switch 10 during a game (run gameplay)", 2: "fired on a pulse of its switch 11 during a game (run gameplay)",
	3: "fired on a pulse of its switch 12 during a game (run gameplay)", 4: "fired on pulses of its switch 13 during a game (run gameplay)",
	5: "fired on a pulse of its switch 14 during a game (run gameplay)", 6: "fired on pulses of its switch 15 during a game (run gameplay)",
	7: (
		"went on about 2.2 s after Start. It went off while a slalom run was prepared (run slalom), during a round started at the "
		"upkicker and at the end of a ball (run gameplay), at a tilt (run tilt) and when the second ball of a game closed the ski "
		"lift rollover (104) (run ski-lift)"
	),
	8: "fired once for each press of the left flipper button (143) while a slalom run held the game-over relay (32) off (run slalom), and in the ball search (run gameplay)",
	9: "fired once for each press of the right flipper button (141) while a slalom run held the game-over relay (32) off (run slalom), and in the ball search (run gameplay)",
	10: "fired about 10 s after the upkicker switch (35) closed, when the round it starts began, and again in the ball search (run gameplay)",
	11: "fired at Start, when the last of the four drop targets closed, and at the end of a ball (runs gameplay, ski-lift)",
	13: "pulsed about 2.2 s after the starting gate opto (110) closed in a slalom run, for 0.42 s (run slalom), and for about 1.6 s in the ball search (run gameplay)",
	14: "flashed on each pulse of switch 10 (run gameplay)", 15: "flashed on each pulse of switch 11 (run gameplay)",
	16: "flashed on each pulse of switch 12 (run gameplay)", 17: "flashed with 18-22 when the BOWL targets were completed and on slalom rollovers (runs gameplay, slalom)",
	18: "flashed on the MOGUL targets 16, 26 and 36 and on the left scoop opto (80) (run gameplay)",
	19: "flashed after a ball was served, until the shooter lane rollover (25), and when the drop targets were completed (run gameplay)",
	20: "flashed on the rollunder (85) and the right ramp opto (100) (run gameplay)", 21: "flashed on the outer panic button switch (33) (run gameplay)",
	22: "flashed with 17-21 when the BOWL targets were completed and on slalom rollovers (runs gameplay, slalom)",
	23: "alternated with 24 all through a round, while 26 kept the lightbox dark (run gameplay)",
	24: "alternated with 23 all through a round, while 26 kept the lightbox dark (run gameplay)",
	25: (
		"went on when the first ball of a game closed the ski lift rollover (104) and stayed on for about 7.5 s, as long as the ball "
		"kept the rollover closed (run ski-lift), and ran for about 7.5 s in the ball search (run gameplay); it also rose once after a tilt (run tilt)"
	),
	26: "stayed on for the length of a round started at the upkicker (run gameplay) and went on with the tilt relay (31) at a tilt (run tilt)",
	28: "served a ball at Start, after a drain and at once when a ball closed the ski lift rollover (104) (runs gameplay, ski-lift)",
	29: "fired after 28 at Start, and again about every 2 s while the host held the outhole switch (24) at 1 (run gameplay)",
	31: "went on at the third pulse of the tilt switch (-7) and off after the ball had drained (run tilt), and for about 6 s before a round started at the upkicker (run gameplay)",
	32: "went on at Start, off at a tilt, and off for the length of a slalom run (runs gameplay, tilt, slalom)",
}
CABINET_SOLENOIDS = {26: "backbox", 27: "cabinet", 30: "cabinet", 32: "cabinet"}

# --- Lamps. ROM_LAMP_NAMES is the Lamp Matrix Test's name for each LAMP:nn (A0-B7 = 100-117) it blinked.
ROM_LAMP_NAMES = {
	0: "SKI AGAIN", 1: "CREDIT BUTTON", 11: "\"TO SKI LIFT\"", 12: "R CARDHOLDER \"S\"", 13: "R CARDHOLDER \"K\"",
	14: "R CARDHOLDER \"I\"", 15: "R CARDHOLDER \"E\"", 16: "R CARDHOLDER \"R\"", 17: "R CARDHOLDER \"S\"",
	23: "LEFT RELEASE SLALOM", 24: "LIGHT BONUS HOLD", 25: "SUPER JACKPOT", 26: "BONUS HOLD", 27: "LEFT DIAMOND (SCOOP)",
	33: "SPOT TARGET \"O\"", 34: "SPOT TARGET \"G\"", 35: "DOUBLE YOUR SCORE", 36: "OPENS SKI LIFT GATE", 37: "SPOT TARGET \"M\"",
	42: "TOP LEFT SLALOM", 43: "CENTER LEFT SLALOM", 44: "BOTTOM LEFT SLALOM", 45: "SNOWBOARD PUMP SHOT",
	46: "ADVANCE PANIC BUTTON", 47: "RIGHT DIAMOND (RAMP)", 54: "#1", 55: "#2", 56: "RIGHT EXTRA BALL", 57: "PANIC BUTTON",
	63: "LIGHT BONUS", 64: "RIGHT RELEASE SLALOM", 65: "MULTIBALL AVALANCHE", 66: "MYSTERY", 67: "ENTER ROUND",
	72: "TOP RIGHT SLALOM", 73: "CENTER RIGHT SLALOM", 74: "BOTTOM RIGHT SLALOM", 75: "LIGHT SLALOM", 76: "COLLECT BONUS",
	77: "SPOT TARGET \"U\"", 80: "SNOWBOARDING #4", 81: "MOGUL #5", 82: "RIP THE CRUD #1", 83: "HOT DOGGIN' #2",
	85: "NEVER/EVER 10 MIL", 86: "NEVER/EVER EXTRA BALL", 87: "SPOT TARGET \"L\"", 90: "BONUS HELD", 91: "TRIPLE DIAMOND RUN",
	92: "SPECIAL", 93: "PANIC BUTTON #3", 94: "COURSE BONUS CIRCLE", 95: "COURSE BONUS SQUARE", 96: "COURSE BONUS DIAMOND",
	97: "COURSE BONUS 2DIAMOND", 100: "POPS \"ADD BONUS\"", 101: "TOP CENTER DIAMOND", 102: "TOP CENTER \"SLALOM\"",
	103: "TOP CENTER \"5 MIL\"", 104: "\"B\" TARGET", 105: "\"O\" TARGET", 106: "\"W\" TARGET", 107: "\"L\" TARGET",
}
LAMP_LABELS = {
	0: "Ski Again", 1: "Credit Button", 11: "To Ski Lift", 12: "SKIERS \"S\" (First)", 13: "SKIERS \"K\"", 14: "SKIERS \"I\"",
	15: "SKIERS \"E\"", 16: "SKIERS \"R\"", 17: "SKIERS \"S\" (Last)", 23: "Left Release Slalom", 24: "Light Bonus Hold",
	25: "Super Jackpot", 26: "Bonus Hold", 27: "Left Diamond (Scoop)", 33: "MOGUL \"O\"", 34: "MOGUL \"G\"",
	35: "Double Your Score", 36: "Opens Ski Lift Gate", 37: "MOGUL \"M\"", 42: "Top Left Slalom", 43: "Center Left Slalom",
	44: "Bottom Left Slalom", 45: "Snowboard Pump Shot", 46: "Advance Panic Button", 47: "Right Diamond (Ramp)", 54: "#1",
	55: "#2", 56: "Right Extra Ball", 57: "Panic Button", 63: "Light Bonus", 64: "Right Release Slalom",
	65: "Multiball Avalanche", 66: "Mystery", 67: "Enter Round", 72: "Top Right Slalom", 73: "Center Right Slalom",
	74: "Bottom Right Slalom", 75: "Light Slalom", 76: "Collect Bonus", 77: "MOGUL \"U\"", 80: "Snowboarding (Round #4)",
	81: "Mogul (Round #5)", 82: "Rip the Crud (Round #1)", 83: "Hot Doggin' (Round #2)", 85: "Never/Ever 10 Million",
	86: "Never/Ever Extra Ball", 87: "MOGUL \"L\"", 90: "Bonus Held", 91: "Triple Diamond Run", 92: "Special",
	93: "Panic Button (Round #3)", 94: "Course Bonus Circle", 95: "Course Bonus Square", 96: "Course Bonus Diamond",
	97: "Course Bonus Double Diamond", 100: "Pops \"Add Bonus\"", 101: "Top Center Diamond", 102: "Top Center \"Slalom\"",
	103: "Top Center \"5 Mil\"", 104: "BOWL Target \"B\"", 105: "BOWL Target \"O\"", 106: "BOWL Target \"W\"", 107: "BOWL Target \"L\"",
}
LAMP_ADDRESSES = MATRIX_ADDRESSES
LED_LAMPS = frozenset(range(12, 18))
# The lamps on the slalom, which the script draws as bulb-cover primitives.
SLALOM_LAMPS = {42: "l42p", 43: "l43p", 44: "l44p", 72: "l72p", 73: "l73p", 74: "l74p"}
# The line on which the script's UpdateLamps binds each lamp.
SCRIPT_LAMP_LINES = {
	0: 1075, 11: 1077, 12: 1079, 13: 1080, 14: 1081, 15: 1082, 16: 1083, 17: 1084, 23: 1086, 24: 1087, 25: 1088, 26: 1089,
	27: 1090, 33: 1092, 34: 1093, 35: 1094, 36: 1095, 37: 1096, 42: 1098, 43: 1099, 44: 1100, 45: 1101, 46: 1102, 47: 1103,
	54: 1105, 55: 1106, 56: 1107, 57: 1108, 63: 1110, 64: 1111, 65: 1112, 66: 1113, 67: 1114, 72: 1116, 73: 1117, 74: 1118,
	75: 1119, 76: 1120, 77: 1121, 80: 1123, 81: 1124, 82: 1125, 83: 1126, 85: 1128, 86: 1129, 87: 1130, 90: 1133, 91: 1134,
	92: 1135, 93: 1136, 94: 1137, 95: 1138, 96: 1139, 97: 1140, 100: 1142, 101: 1143, 102: 1144, 103: 1145, 104: 1146,
	105: 1147, 106: 1148, 107: 1149,
}

# --- Placements. Retained-table objects as (item type, x, y) in VPX units: a Wall's drag-point mean, a HitTarget's or
# Primitive's stored position, otherwise the stored centre. verify_retained_table re-derives every value.
TABLE_POINTS: dict[str, tuple[str, float, float]] = {
	"l0": ("Light", 432.49997, 1781.0001), "l11": ("Light", 567.0, 119.0), "l12": ("Light", 508.0, 1961.0),
	"l13": ("Light", 551.5, 1937.25), "l14": ("Light", 595.0, 1913.25), "l15": ("Light", 638.5, 1889.5),
	"l16": ("Light", 682.0, 1865.625), "l17": ("Light", 725.25, 1841.75), "l23": ("Light", 55.74997, 1455.7501),
	"l24": ("Light", 115.24997, 1408.7501), "l25": ("Light", 257.24997, 1386.5001), "l26": ("Light", 214.49997, 1322.2501),
	"l27": ("Light", 170.74998, 1259.2501), "l33": ("Light", 318.0, 1100.0001), "l34": ("Light", 335.5, 1024.5001),
	"l35": ("Light", 357.99997, 1319.7501), "l36": ("Light", 329.49997, 1246.0001), "l37": ("Light", 300.0, 1175.0001),
	"l45": ("Light", 554.5, 1115.0001), "l46": ("Light", 587.5, 1045.5001), "l47": ("Light", 620.0, 975.5),
	"l54": ("Light", 554.25, 1313.0001), "l55": ("Light", 592.25, 1252.5001), "l56": ("Light", 629.75, 1191.5001),
	"l57": ("Light", 673.75, 1122.0001), "l63": ("Light", 749.75, 1408.7501), "l64": ("Light", 809.25, 1455.7501),
	"l65": ("Light", 596.5, 1401.5001), "l66": ("Light", 640.0, 1338.7501), "l67": ("Light", 687.0, 1275.0001),
	"l75": ("Light", 322.49997, 933.5), "l76": ("Light", 304.99997, 857.5), "l77": ("Light", 287.5, 779.5001),
	"l80": ("Light", 347.12497, 1637.2501), "l81": ("Light", 517.75, 1637.2501), "l82": ("Light", 347.12497, 1447.2501),
	"l83": ("Light", 517.75, 1447.2501), "l85": ("Light", 431.99997, 1129.0001), "l86": ("Light", 424.99997, 1052.5001),
	"l87": ("Light", 418.5, 975.5001), "l90": ("Light", 433.0, 1715.25), "l91": ("Light", 433.0, 1663.25),
	"l92": ("Light", 433.0, 1609.75), "l93": ("Light", 432.375, 1541.5001), "l94": ("Light", 432.49997, 1462.0001),
	"l95": ("Light", 432.49997, 1390.0001), "l96": ("Light", 432.49997, 1318.7501), "l97": ("Light", 432.5, 1234.0),
	"l100": ("Light", 450.0, 610.75), "l101": ("Light", 564.25, 236.25), "l102": ("Light", 564.5, 363.75),
	"l103": ("Light", 565.125, 442.0), "l104": ("Light", 539.7394, 529.5383), "l105": ("Light", 538.5497, 587.5015),
	"l106": ("Light", 539.0906, 644.3832), "l107": ("Light", 539.0115, 700.3593), "L117": ("Light", 142.5, 1681.5),
	"L122": ("Light", 723.0, 1681.5), "BL2": ("Wall", 768.0, 246.0), "sw7": ("HitTarget", 198.25, 1129.3337),
	"sw16": ("HitTarget", 183.75, 1096.1265), "sw17": ("HitTarget", 211.25, 1074.5), "sw20": ("Trigger", 731.748, 501.61945),
	"sw21": ("Trigger", 759.02374, 697.04297), "sw22": ("Trigger", 786.5835, 894.5082), "sw23": ("Trigger", 733.88135, 1046.6992),
	"sw25": ("Trigger", 898.25, 1893.0), "sw26": ("HitTarget", 197.25, 1040.6407), "sw27": ("HitTarget", 224.25, 1019.0),
	"sw30": ("Trigger", 811.94147, 491.18726), "sw31": ("Trigger", 839.9825, 686.9813), "sw32": ("Trigger", 866.9538, 882.2861),
	"sw33": ("HitTarget", 743.5, 1035.0), "sw35": ("Kicker", 755.25, 1184.25), "sw36": ("HitTarget", 210.625, 984.75),
	"sw37": ("HitTarget", 237.55548, 963.11145), "sw80": ("Trigger", 76.0, 931.0), "sw85": ("Trigger", 494.55554, 145.66669),
	"sw92": ("HitTarget", 628.55554, 486.6667), "sw93": ("HitTarget", 633.125, 538.5), "sw94": ("HitTarget", 637.5, 589.0),
	"sw95": ("HitTarget", 641.88885, 639.5556), "sw100": ("Trigger", 732.2771, 145.45253), "sw102": ("Trigger", 51.5, 1555.0),
	"sw103": ("Trigger", 813.25, 1555.0), "sw104": ("Trigger", 51.53395, 649.463), "sw105": ("HitTarget", 397.0, 902.29596),
	"sw110": ("Trigger", 748.0, 223.0), "sw112": ("Trigger", 138.01877, 1532.6356), "sw113": ("Trigger", 726.99945, 1532.6799),
	"sw115": ("HitTarget", 303.0, 708.5), "GiL1": ("Light", 184.0, 1712.0), "GiL2": ("Light", 681.0, 1712.0),
	"GiL3": ("Light", 185.5, 1550.0), "GiL4": ("Light", 679.5, 1550.0), "GiL5": ("Light", 56.25, 1278.0),
	"GiL6": ("Light", 819.5, 1295.5), "GiL7": ("Light", 145.0, 1078.0), "GiL8": ("Light", 169.5, 963.5), "GiL9": ("Light", 806.5, 1023.5),
	"GiL10": ("Light", 792.5, 904.0), "GiL11": ("Light", 76.0, 777.5), "GiL12": ("Light", 241.0, 728.5), "GiL13": ("Light", 682.0, 558.5),
	"GiL14": ("Light", 235.0, 511.5), "GiL15": ("Light", 664.5, 418.0), "GiL16": ("Light", 57.5, 408.0), "GiL17": ("Light", 394.5, 295.5),
	"GiL18": ("Light", 484.0, 295.5), "GiL19": ("Light", 87.0, 196.0), "GiL20": ("Light", 894.0, 140.5), "GiL21": ("Light", 282.5, 89.5),
	"GiL22": ("Light", 565.5, 89.5), "Ballrelease": ("Kicker", 737.0, 1889.0), "BRubber": ("Bumper", 831.0, 920.0),
	"Bumper1": ("Bumper", 445.0, 438.0), "Bumper2": ("Bumper", 406.0, 810.0), "Bumper3": ("Bumper", 317.0, 610.5),
	"Drain": ("Kicker", 452.0, 2037.0), "GateF1": ("Flipper", 277.0, 404.75),
	"LeftSlingShot": ("Wall", 220.31717833333335, 1506.5602333333334), "PulegiaSL": ("Primitive", 164.0, 341.0),
	"RightSlingShot": ("Wall", 644.1828216666667, 1506.5602333333334), "RightTopSlingShot": ("Wall", 749.0664466666667, 863.917605),
}
# Primitives whose stored position is not the part's centre: the world bounding-box centre of each in the retained
# `export obj --units vpu` (OBJ x and y are playfield x and y), rounded to six decimals.
MESH_POINTS: dict[str, tuple[float, float]] = {
	"Dome1": (767.223475, 1053.96465), "Dome2": (143.5, 1020.50002), "Dome3": (59.759487, 548.86433), "Dome4": (645.06008, 519.92624),
	"l42p": (682.805205, 482.8069), "l43p": (710.35865, 684.4351), "l44p": (738.96888, 886.428565), "l72p": (860.704175, 458.88168),
	"l73p": (885.8443, 661.33198), "l74p": (909.99301, 863.9129),
}
DROP_TARGETS = ("sw7", "sw17", "sw27", "sw37")
# The object the script binds to each playfield switch.
SWITCH_OBJECTS = {
	7: "sw7", 10: "Bumper1", 11: "Bumper3", 12: "Bumper2", 13: "LeftSlingShot", 14: "RightSlingShot", 15: "RightTopSlingShot",
	16: "sw16", 17: "sw17", 20: "sw20", 21: "sw21", 22: "sw22", 23: "sw23", 24: "Drain", 25: "sw25", 26: "sw26", 27: "sw27",
	30: "sw30", 31: "sw31", 32: "sw32", 33: "sw33", 35: "sw35", 36: "sw36", 37: "sw37", 80: "sw80", 85: "sw85", 92: "sw92",
	93: "sw93", 94: "sw94", 95: "sw95", 100: "sw100", 102: "sw102", 103: "sw103", 104: "sw104", 105: "sw105", 110: "sw110",
	112: "sw112", 113: "sw113", 115: "sw115",
}
SWITCH_PROJECTIONS = {
	34: ("Ballrelease", "The script keeps the trough as a virtual stack and has no object for this switch. It is projected onto the trough exit, Kicker Ballrelease."),
}
SOLENOID_OBJECTS = {
	1: "Bumper1", 2: "Bumper3", 3: "Bumper2", 4: "LeftSlingShot", 5: "RightSlingShot", 6: "RightTopSlingShot", 7: "GateF1",
	8: "BRubber", 9: "BRubber", 10: "sw35", 11: "DROP_TARGETS", 13: "BL2", 14: "Bumper1", 15: "Bumper3", 16: "Bumper2",
	17: "L117", 18: "Dome2", 19: "Dome3", 20: "Dome4", 21: "Dome1", 22: "L122", 25: "PulegiaSL", 28: "Ballrelease", 29: "Drain",
}
SOLENOID_PROJECTED = {
	4: "the left kicking rubber it drives; the coil has no object of its own",
	5: "the right kicking rubber it drives; the coil has no object of its own",
	6: "the top right kicking rubber it drives; the coil has no object of its own",
	7: "the pivot of the gate blade it swings; the coil has no object of its own",
	8: "the post at the front end of the slalom, the playfield part it tips; the coil has no object of its own",
	9: "the post at the front end of the slalom, the playfield part it tips; the coil has no object of its own",
	10: "the hole the script kicks the ball out of; the coil has no object of its own",
	11: "the middle of the four drop targets it raises; the coil has no object of its own",
	25: "a pulley of the lift's belt, which its motor turns; the relay and the motor have no object of their own",
	28: "the trough exit the script releases balls from; the coil has no object of its own",
	29: "the outhole kicker the script receives drained balls on; the coil has no object of its own",
}
FLASHER_NOTES = {
	14: "the top pop bumper, whose cap it lights", 15: "the center pop bumper, whose cap it lights", 16: "the bottom pop bumper, whose cap it lights",
	17: "Light L117 beside the left flipper", 18: "the dome over the drop targets", 19: "the dome on the mountain at the left edge",
	20: "the dome over the BOWL targets", 21: "the dome over the upkicker", 22: "Light L122 beside the right flipper",
}
# Playfield G.I.: the lights with a modelled bulb in the script's GI collection, which TiltRelay switches with relay 31.
GI_BULBS = tuple(f"GiL{index}" for index in range(1, 23))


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
		raise RuntimeError(f"Wipe Out retained extraction is missing: {extraction_root}")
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
		raise RuntimeError(f"Wipe Out retained table has no {kind} {name}: {path}")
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


def verify_retained_table(source_root: Path) -> None:
	"""Re-derive every placement literal from the retained table; raise on any difference."""
	table = source_root / TABLE_RELATIVE_PATH
	if not table.is_file() or table.stat().st_size != TABLE_BYTES or _file_sha256(table) != TABLE_SHA256:
		raise RuntimeError(f"Wipe Out retained table is missing or not the pinned one: {table}")
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file() or _file_sha256(manifest_path) != EXTRACTION_MANIFEST_SHA256:
		raise RuntimeError(f"Wipe Out retained extraction manifest is missing or not the pinned one: {manifest_path}")
	extraction = source_root / EXTRACTION_RELATIVE_PATH
	manifest = load_json(manifest_path)
	if canonical_bytes(manifest) != canonical_bytes(build_extraction_manifest(extraction)):
		raise RuntimeError("Wipe Out retained extraction does not match its manifest")
	if len(manifest["files"]) != EXTRACTION_FILE_COUNT or sum(item["size"] for item in manifest["files"]) != EXTRACTION_TOTAL_BYTES:
		raise RuntimeError("Wipe Out retained extraction file count or byte total is not the pinned one")
	if _file_sha256(extraction / "script.vbs") != EMBEDDED_SCRIPT_SHA256:
		raise RuntimeError("Wipe Out retained table's embedded script is not the pinned one")
	for name, (kind, x, y) in TABLE_POINTS.items():
		if _table_object_point(extraction, kind, name) != (x, y):
			raise RuntimeError(f"Wipe Out table point {name} does not match the retained {kind}")
	obj = source_root / OBJ_RELATIVE_PATH
	if not obj.is_file() or _file_sha256(obj) != OBJ_SHA256:
		raise RuntimeError(f"Wipe Out retained OBJ export is missing or not the pinned one: {obj}")
	if _obj_mesh_centres(obj, set(MESH_POINTS)) != MESH_POINTS:
		raise RuntimeError("Wipe Out mesh points do not match the retained OBJ export")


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
	if name == "DROP_TARGETS":
		return tuple(sum(TABLE_POINTS[target][axis] for target in DROP_TARGETS) / len(DROP_TARGETS) for axis in (1, 2))
	_, x, y = TABLE_POINTS[name]
	return (x, y)


def object_label(name: str) -> str:
	if name == "DROP_TARGETS":
		return f"mean of the HitTargets {', '.join(DROP_TARGETS)}"
	return f"Primitive {name} (world mesh centre)" if name in MESH_POINTS else f"{TABLE_POINTS[name][0]} {name}"


def object_refs(*names: str) -> tuple[str, ...]:
	return TABLE_REFS + ((VPX_OBJ_SOURCE,) if any(name in MESH_POINTS for name in names) else ())


def located(identifier: str, role: str, names: list[str]) -> dict[str, Any]:
	placements = []
	for index, name in enumerate(names, start=1):
		x, y = norm(*object_point(name))
		placements.append({
			"id": f"{identifier}.{role}" + (f".{index}" if len(names) > 1 else ""), "role": role, "space": "playfield",
			"x": x, "y": y, "provenance": provenance(*object_refs(name), status="observed"),
		})
	return {"status": "observed", "placements": placements}


def _excerpt(identifier: str, locator: str, filename: str, method: str, transcribed_by: str, reviewed: bool = True) -> dict[str, Any]:
	path = EXCERPT_DIRECTORY / filename
	return {
		"id": identifier, "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path),
		"method": method, "transcribed_by": transcribed_by, "reviewed": reviewed,
	}


def source_records() -> list[dict[str, Any]]:
	script_path = "Wipe%20Out%20%28Premier%201993%29%201.1.0/Wipe%20Out%20%28Premier%201993%29%201.1.0.vbs"
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION, "locator": "Pinned PinmameGetGames catalog records for wipeout and its clone wipeouta",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/gts3games.c lines 9 (DMD = GTS3_dispDMD), 17 (FLIP8182 = FLIP_SWNO(81,82)), 21 (GTS3_dispDMD, one 32x128 "
				"CORE_DMD), 56-61 (INITGAME2: core_tGameData {GEN_GTS3, disptype, {flippers, 4, lamps, 0, sb, 0}} and "
				"GTS32_INPUT_PORTS_START) and 479-504 (the Wipe Out #738 block: both INITGAME2 declarations, ROM sets and "
				"CORE_GAMEDEFNV/CORE_CLONEDEFNV on mGTS3DMDS); src/wpc/gts3.h line 55 GTS32_COMPORTS (coins 0-3, Start 4, Tournament 5 "
				"and Front Door 6 toggles, flag 0x8000), lines 101 (GTS3_SOLSMOOTH 4) and 108-111 (GTS3_SWDIAG -8, GTS3_SWTILT -7, "
				"GTS3_SWSLAM -6, GTS3_SWPRIN -5); src/wpc/gts3.c xvia_0_a_r (the matrix returns read as ~core_getSwCol), dmd_u4_pb_r "
				"(test and tilt, not inverted), xvia_0_b_w (twelve-column lamp and switch strobe), line 467 (GTS3_interface_update calls "
				"core_updateSw with solenoid 32 as the flipper enable), lines 493-500 (gts3_sw2m/gts3_m2sw), lines 665-672 (gts3dmd_init: "
				"nGI = 0, nLamps = 64 + lampCol * 8, outputs 26/31/32 typed as the A and T relays and Q game-on) and 763-767 (the wipeout "
				"block: outputs 14-24 typed as #89 'Playfield flashers', lamps 2-7 '6 LEDs' and 11-17 ''SKIERS' LEDs'); src/wpc/core.c "
				"core_updateSw (flipSwCol 15 for GEN_GTS3, the FLIP_SWNO copy and synthetic 45-48) and core_getAllSol; src/wpc/gen.h "
				"GEN_GTS3 0x0020000000000"
			),
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts3.json", "revision": "repository",
			"locator": "Gottlieb System 3 decimal switch and lamp numbering, cabinet test inputs -8 to -5, the cabinet port on 0-6, the 140-147 flipper column, solenoids 1-32 and synthetic 45-48, and the auxiliary-board lamps 120-127",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": IDENTITY_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=2799",
			"revision": "live page 2027-01-01", "sha256": IPDB_PAGE_SHA256, "acquired_at": "2027-01-01T11:40:59Z",
			"locator": (
				"IPDB machine 2799 'Wipe Out' (Premier Technology, trade name Gottlieb, October 1993, model 738, Gottlieb System 3, 2,150 "
				"units), saved as rendered in a browser (retained as manuals/by-machine/gottlieb.wipe-out.1993/ipdb/ipdb-2799.html, with "
				"the page's pictures). It lists the English manual and the ROMs as 'Availability limited by copyright' without a link; the manual cited here comes from elsewhere. The "
				"title, manufacturer, model number 738 (which the ROM's power-up screen prints as Game #738/2) and the System 3 MPU match "
				"the machine being curated."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"excerpts": [
				_excerpt("excerpt.wipe-out.ipdb-page", "IPDB machine 2799 page, saved 2027-01-01", "ipdb-page.md", "manual", "curator, read from the retained HTML"),
			],
		},
		{
			"id": SHEET_SOURCE, "kind": "manual", "uri": "https://archive.org/details/gottlieb_wipeout",
			"original_filename": "[Gottlieb - SAMMY] WIPEOUT (PNG).zip: wo_02.png", "sha256": SHEET_PLAY_SHA256, "acquired_at": "2027-01-01T12:00:01Z",
			"locator": (
				"The Japanese importer Sammy's two-page instruction sheet for Wipe Out (Premier Technology, 1993), Internet Archive item "
				"gottlieb_wipeout, uploaded 2019-03-17. The recorded SHA-256 is that of wo_02.png, its page 'HOW TO PLAY' with the "
				f"factory's top view of the assembled playfield; wo_01.png, the cover, is {SHEET_COVER_SHA256}. Both are retained with the "
				"item's metadata under manuals/by-machine/gottlieb.wipe-out.1993/internet-archive/, and acquisition.json beside them gives "
				"each file's address and digest. It explains the rules and draws the parts; it prints no switch, lamp or coil numbers."
			),
			"license": "NOASSERTION", "attribution": "Premier Technology and Sammy", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.wipe-out.instruction-sheet", "wo_01.png and wo_02.png, all text", "instruction-sheet.md", "manual", "curator, read from the retained pictures and translated"),
			],
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH.relative_to(ROOT).as_posix()}",
			"revision": PINMAME_REVISION, "sha256": _file_sha256(RUNTIME_EVIDENCE_PATH),
			"locator": (
				"Pinned LibPinMAME runs of wipeout, each from a new state directory holding only the factory-settings NVRAM: the Lamp "
				"Matrix, Relay & Solenoid and Switch Matrix self-tests, each step paired with the public address it drove or the host held "
				"and with the text the DMD showed, read glyph by glyph by tools/gts3_dmd_text.py, plus the Front Door Test, two tournament "
				"and coin-door probes, and four scripted games: general play, the ski lift, a slalom run and a tilt. Raw runs, DMD "
				"frames, NVRAM and the manifest are retained outside the repository."
			),
			"license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes, NVRAM and DMD frames remain external",
		},
		{
			"id": SCRIPT_SOURCE, "kind": "vpx_script",
			"uri": f"https://github.com/jsm174/vpx-standalone-scripts/blob/{STANDALONE_REVISION}/{script_path}",
			"revision": STANDALONE_REVISION, "original_filename": "Wipe Out (Premier 1993) 1.1.0.vbs", "sha256": SCRIPT_SHA256,
			"known_working": True,
			"locator": (
				"Edizzle and Kiwi's Wipe Out (Premier 1993) VPX 1.1.0 table script in the pinned known-working corpus. The recorded SHA-256 "
				f"is the 47,645-byte LF blob at the pinned revision; the local checkout materializes it with CRLF as {SCRIPT_CHECKOUT_SHA256}. "
				"Runtime authority: cGameName = \"wipeout\" (line 38), LoadVPM GTS3.VBS (line 124), UseSolenoids = 2 (line 132), the trough "
				"and drop-bank objects (lines 189-204), the key handlers (lines 349-381), the switch writers (lines 416-628), the solenoid "
				"callbacks (lines 637-1013) and UpdateLamps (lines 1073-1217). The retained table embeds the same script; only two lines "
				"about the desktop trim (261 and 269) differ, so the line numbers are the same."
			),
			"license": "NOASSERTION", "attribution": "Edizzle and Kiwi; pinned copy in jsm174/vpx-standalone-scripts", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.wipe-out.script-bindings", "Wipe Out (Premier 1993) 1.1.0.vbs lines 38-1217, controller bindings", "script-bindings.md", "manual", "curator, read from the pinned script"),
			],
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{_uri_path(TABLE_RELATIVE_PATH)}",
			"original_filename": TABLE_FILENAME, "sha256": TABLE_SHA256, "acquired_at": "2027-01-01T11:41:00Z",
			"locator": (
				f"Edizzle and Kiwi's Wipe Out (Premier 1993) VPX 1.1.0 ({TABLE_BYTES:,} bytes), copied on 2027-01-01 from the contributor's "
				f"table collection. Its embedded script (SHA-256 {EMBEDDED_SCRIPT_SHA256}) binds every controller address as the pinned script "
				f"does. Exact playfield bounds are {TABLE_BOUNDS}; normalized coordinates are x/952 and y/2162. Geometry authority for "
				"script-bound table objects."
			),
			"license": "NOASSERTION", "attribution": "Edizzle and Kiwi", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt(
					"excerpt.wipe-out.vpx-table-objects", "gameitems/*.json and the OBJ export, placed objects and their bindings",
					"vpx-table-objects.md", "mixed", "curator, generated from the retained extraction and checked against an overlay on the playfield image",
				),
			],
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": MANUAL_URI, "original_filename": "Wipe Out Gottlieb 1993 Manual",
			"sha256": MANUAL_MANIFEST_SHA256, "acquired_at": "2027-01-01T22:43:00Z",
			"locator": (
				"Wipe Out, Game #738, instruction manual (Premier Technology, 1993): 84 page images of a scan, 904 x 1170 pixels each. "
				f"The digest is that of the pages' manifest, retained as manuals/{MANUAL_DIRECTORY}/pages.manifest.json. Notes cite the printed page numbers; "
				"the excerpts also give the image number."
			),
			"license": "NOASSERTION", "attribution": "Premier Technology (Gottlieb)", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt(f"excerpt.wipe-out.manual-{filename[:-3]}", locator, filename, "manual", "curator, read from the page images")
				for filename, locator in (
					("switch-assignments.md", "printed page 65, switch list"),
					("lamp-and-solenoid-assignments.md", "printed page 66, lamp and solenoid lists"),
					("switch-matrix.md", "printed pages 50-51, diagram 30098"),
					("lamp-matrix.md", "printed pages 52-54, diagram 30099"),
					("playboard-schematic.md", "printed pages 55-56, diagram 30100"),
					("cabinet-and-lightbox.md", "printed pages 1, 59-62 and 74, diagrams 30102 and 28541"),
					("fuses-and-coils.md", "printed pages 22 and 25 and the coil chart"),
					("parts-list.md", "printed pages 67, 72 and 73"),
					("rules.md", "printed pages 2-4"),
				)
			],
		},
		{
			"id": DRAWING_SOURCE, "kind": "human_review",
			"uri": f"external:pinmame-review-artifacts/{load_json(DRAWING_PATH)['retained_artifacts']['directory']}/manifest.json",
			"sha256": load_json(DRAWING_PATH)["retained_artifacts"]["manifest_sha256"], "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				"Two readers' pixel marks on the plain playfield drawing on the last page of the instruction manual, made one after the other without table data. "
				"tools/seeds/gottlieb/wipe-out-1993-drawing.json holds the marks used, and tools/gts3_manual.py fits them. The importer's instruction sheet prints the same "
				"drawing, so the two count as one source."
			),
			"license": "NOASSERTION", "attribution": "Readings of a Premier Technology (Gottlieb) drawing", "rights": "NOASSERTION",
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{_uri_path(EXTRACTION_MANIFEST_RELATIVE_PATH)}",
			"sha256": EXTRACTION_MANIFEST_SHA256, "acquired_at": "2027-01-01T11:41:42Z",
			"locator": (
				f"Retained {VPXTOOL_VERSION} extraction of the table, {EXTRACTION_FILE_COUNT} files and {EXTRACTION_TOTAL_BYTES:,} bytes, with "
				"a full sorted path/size/SHA-256 manifest whose own SHA-256 is this record's sha256. A Wall is placed at the mean of its "
				"drag points, a HitTarget or Primitive at its stored position, every other object at its stored centre."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": VPX_OBJ_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{_uri_path(OBJ_RELATIVE_PATH)}",
			"sha256": OBJ_SHA256, "acquired_at": "2027-01-01T12:09:40Z",
			"locator": (
				f"{VPXTOOL_VERSION} `export obj --units vpu` of the table, the world-space mesh of every object (OBJ x is playfield x, OBJ y "
				"is playfield y). Used for primitives whose stored position is not the part's centre: the six bulb covers on the slalom, "
				"which store the slalom's pivot, and the four flash domes. Each is placed at its world bounding-box centre. Control: the "
				"same export's dome Dome2 centres at (143.5, 1020.5), which is Light l118's stored centre."
			),
			"license": "NOASSERTION", "attribution": "vpxtool export of the retained table",
		},
		{
			"id": PHOTOGRAPH_SOURCE, "kind": "human_review",
			"uri": f"external:pinmame-review-artifacts/{PHOTOGRAPH_DIRECTORY}/manifest.json", "sha256": PHOTOGRAPH_MANIFEST_SHA256,
			"acquired_at": "2027-01-01T12:00:00Z",
			"locator": (
				"Photographs of nine real machines from Pinside market ads, the site's Wipe Out gallery and a forum topic: ten of complete "
				"playfields, two of undersides, one of the ski lift and two of the starting gate, and three forum topics by owners. "
				"README.md beside them gives each page. tools/seeds/gottlieb/wipe-out-1993-photo-register.json and wipe-out-1993-cameras.json "
				"hold the pixel reads of two readers, and tools/wipe_out_register.py measures the parts."
			),
			"license": "NOASSERTION", "attribution": "Pinside members", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.wipe-out.machine-photographs", "What the cited photographs and topics show", "machine-photographs.md", "manual", "curator, read from the retained photographs and pages"),
			],
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "original_filename": "gts3.vbs", "sha256": VPM_GTS3_SHA256,
			"locator": (
				"The VPinMAME script library the known-working script loads (LoadVPM \"01210000\", \"GTS3.VBS\", 3.10), retained with core.vbs "
				f"(SHA-256 {VPM_CORE_SHA256}). GTS3.VBS defines swLRFlip = 141, swLLFlip = 143, swTilt = -7 and GameOnSolenoid = 32 and writes "
				"the flipper addresses from the flipper keys in vpmKeyDown/vpmKeyUp; core.vbs defines sLRFlipper = 46 and sLLFlipper = 48 "
				"and the vpmNudge TiltSwitch pulse."
			),
			"license": "NOASSERTION", "attribution": "VPinMAME / Visual Pinball script-library maintainers", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.wipe-out.vpm-script-library", "gts3.vbs lines 21-123 and core.vbs lines 1120-2865", "vpm-script-library.md", "manual", "curator, read from the library files"),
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
	" Wipe Out's game data sets no inverted-switch mask and gts3.c's xvia_0_a_r hands the CPU the complement of the matrix "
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
			"retained self-test run enters and steps the tests with it: two presses at 1 bring up TEST MODE and the menu, and each "
			"further press steps to the next self-test (runs lamp-matrix, solenoids, switch-matrix, front-door)."
		), (RUNTIME_SOURCE,)),
		-7: ("Tilt", "cabinet.tilt", "tilt", (
			"GTS3_SWTILT on the cabinet port, read through dmd_u4_pb_r on VIA U4 PB4 without inversion. The third pulse at 1 in one ball "
			"tilted the game: the ROM turned on the tilt and lightbox relays (31, 26) and turned off the game-over relay (32) and the "
			"ski lift gate (7) until the ball had drained (run tilt), so the ROM reads it active at 1. GTS3.VBS names it swTilt = -7. "
			"The known-working script sets vpmNudge.TiltSwitch = 151 (line 185), which is no address System 3 publishes, so its nudge "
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
		"switch.cabinet-5", "Communications Adapter Present", "virtual", "pinmame.input.switch", -5, "optional", core + (RUNTIME_SOURCE,),
		physical={
			"location": "CPU board auxiliary connector (optional communications adapter)",
			"notes": (
				"GTS3_SWPRIN, which PinMAME reads back into the printer status that aux1_r returns for the optional communications "
				"adapter (printer) on the CPU board's auxiliary connector: at 1 the status reads ready, at 0 not connected. It is not a "
				"matrix switch, and held at 1 inside the Switch Matrix Test it put no SWITCH line of its own on the display (run "
				"switch-matrix). A recreation without the adapter leaves it at 0."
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
					f"Strobe {column}, return {row}." + MATRIX_TEST_NOTE.format(address=address, shown=shown(address), name="(NOT USED)")
					+ " The ROM scans the position and calls it unused; the known-working script never writes it."
				)},
				spatial=not_applicable("unused", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		label = SWITCH_LABELS[address]
		notes = f"Strobe {column}, return {row}."
		if address in FLIP_SWNO:
			notes += (
				f" In the Switch Matrix Test, holding the flipper button {143 if address == 81 else 141} at 1 displayed "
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
				" The Switch Matrix Test was not asked about it: Start is one of the self-tests' own controls. Lamp 1 is the button's "
				"lamp, which the Lamp Matrix Test names CREDIT BUTTON. GTS32_COMPORTS calls it START1, and GTS3.VBS writes it from the "
				"start key (swStartButtonX = 4)."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		if address == 5:
			notes += (
				" A service button. Closed in attract mode with the front door switch (6) at 0 it showed FREE PLAY = OFF, GAME FEATURES = "
				"NORMAL, SPECIAL/REPLAY = NORMAL, EXTRA BALL = NORMAL and CLOSE DOOR TO BEGIN PLAY; with 6 at 1 the attract screens went on "
				"(run front-door-level, frames read by eye). The known-working script never writes it."
			)
		if address == 6:
			notes += (
				" The ROM reads 1 as the closed door: with it at 0, closing the tournament button (5) brought up a menu that ends CLOSE DOOR "
				"TO BEGIN PLAY, setting it to 1 while 5 stayed closed removed the menu, and setting it back to 0 brought the menu again (run "
				"front-door-level, frames read by eye). Coins and Start worked at either level (runs tournament-door, gameplay). The "
				"known-working script never writes it."
			)
		if address in (0, 1, 2, 3):
			notes += (
				f" GTS3.VBS names it swCoin{address + 1} = {address:02d}, and GTS32_COMPORTS rewrites it from a coin key only with PinMAME "
				"keyboard handling on. Whether a machine has this chute depends on the coin door it was built with, so the input is optional."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		if address in FLIP_SWNO:
			side, button = ("left", 143) if address == 81 else ("right", 141)
			notes += (
				f" The driver declares FLIP_SWNO(81,82) with no FLIP_SOL, so core_updateSw copies the {side} flipper button from PinMAME's "
				f"flipper column (public {button}) into this switch on every update; it cannot be driven directly, because a host write here "
				f"is overwritten on the next update. Drive {button}. The known-working script also writes {address} from the flipper key "
				f"before it calls vpmKeyDown/vpmKeyUp, which writes {button} (lines {350 if address == 81 else 351} and "
				f"{369 if address == 81 else 370}): a defect with no effect, since the copy overwrites it."
			)
			refs += (SCRIPT_SOURCE, VPM_LIBRARY_SOURCE)
		if address in (10, 11, 12, 13, 14, 15):
			notes += (
				" PinMAME smooths System 3 solenoids over four frames (GTS3_SOLSMOOTH), which can swallow a short coil pulse, so a pulse "
				"without a coil edge here does not show that the ROM skipped it."
			)
		if address in (23, 33):
			notes += (
				" The panic button is one large target with two switches, inner and outer by the ROM's names. The script gives the outer one "
				"the face of the target, HitTarget sw33, and the inner one a trigger just before it, sw23."
			)
		if address in (16, 26, 36, 105, 115):
			notes += " The five MOGUL targets are 16 M, 26 O, 36 G, 115 U and 105 L; each has an insert, lamps 37, 33, 34, 77 and 87."
		if address in (20, 21, 22, 30, 31, 32):
			notes += " It sits in a slot of the tilting slalom, a playfield of its own above the main one."
		if address in (102, 103, 112, 113):
			notes += (
				" Two photographed undersides show a small board printed SMART SWITCH at the outlane and return-lane slots. An owner describes "
				"Gottlieb's smart switches as piezo strips that give the matrix a signal when bent, and leaf switches as a substitute that works."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 104:
			notes += (
				" An owner names the part, in a topic about this switch, as a smart switch, part 28625, 'a roll over that starts the ski lift for "
				"multiball'."
			)
			physical["part_number"] = "28625"
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 110:
			notes += (
				" An owner whose starting gate kept a ball, and whose release pin moved up and down by itself after a game, found this opto "
				"reading on all the time in the switch test and cured it by replacing both of its opto LEDs, emitter and receiver."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address in (34, 35):
			physical["switch_type"] = "microswitch"
			notes += f" One photographed underside shows a microswitch tagged SW{address}."
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 24:
			notes += " The machine holds four balls: the power-up screen reads Install 4 Balls. The script's bsTrough holds three (line 196)."
		if address in SWITCH_OBJECTS:
			name = SWITCH_OBJECTS[address]
			notes += f" Placed at the retained table's {object_label(name)}, which the script binds to this address."
			extra["spatial"] = located(identifier, "sensor", [name])
			refs += object_refs(name)
		elif address in SWITCH_PROJECTIONS:
			name, reason = SWITCH_PROJECTIONS[address]
			notes += f" {reason}"
			extra["spatial"] = located(identifier, "sensor", [name])
			refs += object_refs(name)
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
			pair, slalom = ("45/46", 9) if side == "right" else ("47/48", 8)
			notes = (
				f"{base} This is the {side} cabinet flipper button as the ROM receives it. The driver declares FLIP_SWNO(81,82) with no "
				"FLIP_SOL, so with keyboard handling off (the LibPinMAME default) core_updateSw reads this bit as the host wrote it, copies "
				f"it into matrix switch {matrix[side]} on every update and fabricates the synthetic {pair} flipper outputs from it while the "
				f"game-over relay (32) is energized. Drive this address, not {matrix[side]}. In play a press raised {pair} (run gameplay). "
				f"During a slalom run the ROM holds 32 off and answers a press with {slalom}, {ROM_COIL_NAMES[slalom]}, instead (run slalom). "
				"In the self-tests it is the menu's "
				f"{'select' if side == 'right' else 'step'} control (L FLIPPER TO STEP, R FLIPPER TO SELECT). GTS3.VBS names it "
				f"swL{'R' if side == 'right' else 'L'}Flip = {address} and writes it from the flipper key in vpmKeyDown/vpmKeyUp, which the "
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
				"locals.flipMask carries this end-of-stroke bit only when hw.flippers sets FLIP_EOS, and FLIP_SWNO(81,82) does not, so "
				"core_updateSw neither synthesizes it nor copies it anywhere: PinMAME models no end-of-stroke switch on this machine."
			)
		else:
			reason = (
				"core_updateSw copies only the two lower button bits into the matrix and the synthetic outputs; this upper-button bit would "
				"join locals.flipMask only if hw.flippers set the matching upper FLIP_SW bit, which FLIP_SWNO(81,82) does not. The machine has "
				"two flippers (IPDB)."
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
		if address in UNUSED_SOLENOIDS:
			notes += " It never rose in the retained games, and the known-working script binds nothing to it ('12 - Not Used', line 643)."
			items.append(_device(
				identifier, SOLENOID_LABELS[address], "coil", "pinmame.output.solenoid", address, "unused", refs,
				physical={"notes": notes}, spatial=not_applicable("unused", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		if address in SOLENOID_RUNTIME:
			notes += f" In the retained games it {SOLENOID_RUNTIME[address]}."
		if address in SOLENOID_CALLBACKS:
			notes += f" The known-working script binds SolCallback({address}) to {SOLENOID_CALLBACKS[address]}."
		if address in range(1, 7):
			notes += (
				" The CPU fires it from its switch: the ROM, not a separate special-solenoid circuit, closes the loop, so a consumer only "
				"drives the switch. The known-working script assigns no callback to it and kicks the ball with the table's own bumper and "
				"slingshot physics (lines 450-555)."
			)
		if address in (8, 9):
			other = "right" if address == 8 else "left"
			notes += (
				f" The slalom is a playfield of its own that the player tips with the flipper buttons: this coil answers the "
				f"{'left' if address == 8 else 'right'} button and {9 if address == 8 else 8} the {other} one (run slalom). Each press gave one "
				"pulse of about 0.14 s or less, however long the button was held, so the slalom keeps the side it was last tipped to. Neither the ROM's "
				f"name nor the manual says whether the coil pulls or pushes the {'left' if address == 8 else 'right'} side down."
			)
		if address in (14, 15, 16):
			notes += " The ROM names it #44, as the manual does too, the small bulb in the bumper's cap; PinMAME's wipeout block (gts3.c lines 763-767) types outputs 14-24 alike as #89 'Playfield flashers'."
		elif address in LIGHTBOX_FLASHERS:
			notes += " The ROM's name says three #904 bulbs in the lightbox, as the manual does too, so it lights the backglass; PinMAME's wipeout block (gts3.c lines 763-767) types it as a #89 bulb."
		elif address in FLASHER_SOLENOIDS:
			notes += " The ROM's name ends in #67, the flasher bulb, as the manual's does too; PinMAME's wipeout block (gts3.c lines 763-767) models it as a #89 bulb."
		if address == 7:
			notes += (
				" The gate closes the lane to the ski lift. In the retained table the blade lies across the lane while the output is off and "
				"stands clear of it while it is on, and lamp 36 is named OPENS SKI LIFT GATE, so on means open."
			)
		if address == 13:
			notes += (
				" A pin that holds balls at the top of the slalom. Photographs of a machine show it standing up in the slalom's rear end with "
				"two balls waiting behind it."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 25:
			notes += (
				" An owner's topic names it the B relay: its contacts switch 50 V AC to the lift's motor, and cleaning them cured a lift "
				"that did not run."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 26:
			notes += " PinMAME's System 3 init types it as the 'A' relay: lightbox insert (backbox) illumination."
		if address == 27:
			notes += " An optional cabinet accessory output: the known-working script assigns no callback to it and no game run fired it."
		if address == 30:
			notes += " No game run fired it."
		if address == 31:
			notes += (
				" PinMAME's System 3 init types it as the 'T' relay, general illumination. The ROM calls it the tilt relay: it switches the "
				f"playfield G.I. off when energized, which the known-working script reproduces. The placements are the {len(GI_BULBS)} lights with "
				"a modelled bulb, GiL1-GiL22, of the collection the script switches with this relay. GiL23-GiL25 light the three bumper caps "
				"without a bulb of their own and are left out, as the ROM gives those caps outputs 14-16."
			)
			refs += (VPX_TABLE_SOURCE, VPX_EXTRACTION_SOURCE)
		if address == 32:
			notes += (
				" PinMAME's System 3 init types it as the 'Q' relay, game on, and passes its state to core_updateSw as the flipper enable: the "
				"synthetic flipper outputs 45-48 follow the buttons only while it is on. That is how the ROM takes the flippers away during a "
				"slalom run. GTS3.VBS names it GameOnSolenoid = 32."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		kind = "flasher" if address in FLASHER_SOLENOIDS else SOLENOID_KIND.get(address, "coil")
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {}
		if address in LIGHTBOX_FLASHERS or address in CABINET_SOLENOIDS:
			physical["location"] = CABINET_SOLENOIDS.get(address, "backbox")
			extra["spatial"] = not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE)
			if address in LIGHTBOX_FLASHERS:
				physical["quantity"] = 3
		elif address == 31:
			physical["location"] = "relay in the cabinet or backbox; the placements are the playfield G.I. it switches"
			extra["spatial"] = located(identifier, "emitter", list(GI_BULBS))
		else:
			obj = SOLENOID_OBJECTS[address]
			if address in FLASHER_NOTES:
				notes += f" Placed at {FLASHER_NOTES[address]} ({object_label(obj)})."
			elif address in SOLENOID_PROJECTED:
				notes += f" Projected onto {SOLENOID_PROJECTED[address]} ({object_label(obj)})."
			else:
				notes += f" Placed at the retained table's {object_label(obj)}."
			extra["spatial"] = located(identifier, "emitter" if kind == "flasher" else "effect", [obj])
			refs += object_refs(obj)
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
				"relay 32 is energized, and core_getAllSol publishes the power and hold outputs of a pair together. Wipe Out's flippers are "
				"cabinet-wired (FLIP_SWNO(81,82), no FLIP_SOL), so no CPU driver stands behind it. Each press in play raised the pair (run "
				"gameplay); during a slalom run and after a tilt, with 32 off, a press raised nothing here (runs slalom, tilt). core.vbs names the "
				f"hold output s{'LR' if button == 141 else 'LL'}Flipper = {46 if button == 141 else 48}, from which the known-working script turns "
				f"its {'right' if button == 141 else 'left'} flipper (lines {387 if button == 141 else 388}-410)."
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
			notes = (
				f"Strobe {column}, row {row}. The Lamp Matrix Test steps through LAMP:{shown(address)} and names it (NOT USED); the "
				"known-working script binds no lamp to it, and it never changed in the retained games."
			)
			if 2 <= address <= 7:
				notes += " PinMAME's wipeout block types lamps 2-7 as '6 LEDs' (gts3.c line 765), a type without a name or a lamp behind it here."
			items.append(_device(
				identifier, f"Not Used (Lamp {address})", "lamp", "pinmame.output.lamp", address, "unused", core + (RUNTIME_SOURCE, SCRIPT_SOURCE),
				physical={"notes": notes}, spatial=not_applicable("unused", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		notes = (
			f"Strobe {column}, row {row}. In the Lamp Matrix Test LAMP:{shown(address)} blinks this public address while the display names it "
			f"{ROM_LAMP_NAMES[address]} (run lamp-matrix)."
		)
		refs = core + (RUNTIME_SOURCE,)
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {}
		if address == 1:
			notes += " The lamp in the cabinet's credit (Start) button; the known-working script binds no object to it."
			physical["location"] = "cabinet"
			extra["spatial"] = not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE)
			items.append(_device(identifier, LAMP_LABELS[address], "lamp", "pinmame.output.lamp", address, "used", refs, physical={**physical, "notes": notes}, **extra))
			continue
		obj = SLALOM_LAMPS.get(address, f"l{address}")
		notes += f" The known-working script's UpdateLamps binds its object {obj} to it (line {SCRIPT_LAMP_LINES[address]})."
		if address in LED_LAMPS:
			notes += (
				" PinMAME's wipeout block types it as a strobed LED among its 'SKIERS' LEDs (gts3.c line 766). The six letters stand in a row "
				"on the apron's card holder; the instruction sheet calls them the SKIERS LED lamps, which show the letters collected."
			)
			refs += (SHEET_SOURCE,)
		if address == 11:
			notes += (
				" PinMAME types it with the SKIERS LEDs (lamps 11-17, gts3.c line 766), but it is not one of the six letters: the table has it on "
				"the back panel, above the lane to the ski lift."
			)
		if address in SLALOM_LAMPS:
			notes += " It lights a bulb cover on the tilting slalom, beside the lane's rollover."
		if address in (80, 81, 82, 83, 93):
			notes += " One of the five numbered rounds, which the ball starts at the upkicker; the sheet's mini-round lamps show the one being played and those cleared."
			refs += (SHEET_SOURCE,)
		if address == 91:
			notes += " The sheet names Triple Diamond Run as the final round, which starts once the five numbered ones are complete."
			refs += (SHEET_SOURCE,)
		notes += f" Placed at the retained table's {object_label(obj)}."
		extra["spatial"] = located(identifier, "emitter", [obj])
		refs += (SCRIPT_SOURCE,) + object_refs(obj)
		physical["notes"] = notes
		items.append(_device(identifier, LAMP_LABELS[address], "lamp", "pinmame.output.lamp", address, "used", refs, physical=physical, **extra))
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
			"mechanism.trough", "Outhole, trough, ball release and shooter lane", "kicker", [29, 28], [24, 34, 25],
			"The machine holds four balls (the power-up screen reads Install 4 Balls, and the manual's parts list has four). A drained ball lands on the OUTHOLE switch (24); the "
			"OUTHOLE coil (29) kicks it into the trough, whose TROUGH switch (34) reports a ball, and BALL RELEASE (28) feeds the lead ball into "
			"the shooter lane, where the SHOOTER LANE RO (25) sees it. Every game here was started with 34 and 24 both at 1: the ROM turned on 32, "
			"reset the four drop targets (11), fired 28 and then 29, and flashed the left top flasher (19) until the ball reached 25. While the "
			"host left 24 at 1 after a drain, the ROM fired 28 and 29 again about every 2 s (run gameplay).",
			*m, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.ski-lift", "Ski lift, its gate and its motor", "motorized", [7, 25], [104],
			"The ski lift is a belt at the left that carries a ball from the playfield to a ramp behind the mountain, which leads across the rear "
			"to the slalom's starting gate. SKI LIFT GATE (7) opens the lane to it and stays on, open, through most of a game. A ball in the lane "
			"closes SKI LIFT ROLLOVER (104). For the first ball of a game the ROM turned on SKI LIFT MOTOR RELAY (25), which switches 50 V AC to "
			"the belt's motor, and served another ball at the same moment; the motor ran about 7.5 s. For the second ball, after two rounds of "
			"the drop targets, it turned the gate off, did not run the motor, served a ball and began a light show (run ski-lift). The sheet: with "
			"SHOOT HERE on the display, two balls shot into the lift gate one after the other and a ball in the Enter Round hole start "
			"multiball. The script carries up to three balls on the belt at once, 424 units in 107 steps (lines 705-863). In "
			"the manual a motor for 50 V AC and 40 RPM turns the conveyor belt over two rollers, hitting the drop targets or the flashing U target opens the gate, and the "
			"rollover (104) starts the slalom when its lamp flashes.",
			*m, SHEET_SOURCE, PHOTOGRAPH_SOURCE, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.slalom", "Player-tipped slalom with starting gate", "other", [8, 9, 13], [100, 110, 20, 21, 22, 30, 31, 32],
			"The slalom is a narrow playfield above the right half of the main one, sloping from the rear to the front, that the player tips to "
			"the left and right with the flipper buttons (IPDB: 'Player-controlled tilting slalom'). Balls reach it from the right ramp (opto 100) "
			"and from the ski lift, and wait at its top behind the STARTING GATE PLUNGER (13), a pin, where the STARTING GATE opto (110) sees "
			"them. With 100 pulsed and 110 then held at 1, the ROM turned off the game-over relay (32), which takes the flippers away, and the "
			"ski lift gate (7); about 2.2 s later it turned the gate on again and pulsed the pin for 0.42 s to let the ball go. From then on a "
			"press of the left button (143) fired LEFT SLALOM (8) and of the right button (141) RIGHT SLALOM (9), one short pulse a press. The "
			"ball runs over three pairs of rollovers, left 20, 21, 22 and right 30, 31, 32 from rear to front, each beside a lamp: 42, 43, 44 and "
			"72, 73, 74. The third rollover turned 32 on again, and the flippers were back (run slalom). Without 100 first, closing 110 for a "
			"moment started no slalom (run ski-lift). In the table the slalom swings by one degree between its two sides and ends near the front "
			"post at the upkicker. By the manual both coils pull on one link and plungers assembly under the slalom, and the pin stands on a "
			"spring over its coil, which pulls it down. A ball in a lit outlane also releases the captive ball into the slalom lanes.",
			*m, IDENTITY_SOURCE, SHEET_SOURCE, PHOTOGRAPH_SOURCE, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.upkicker", "Upkicker, the Enter Round hole", "kicker", [10], [35],
			"A hole at the right under the slalom's front end, the sheet's Enter Round hole. A ball in it closes UPKICKER (35). In the scripted game "
			"this began the round HOT DOGGIN': the ROM turned the playfield lights off with the tilt relay (31) for about 6 s, turned the lightbox "
			"off with 26 for the whole round, fired 10 to lift the ball out as the round's count began, and shut the ski lift gate (7) until the "
			"round ended with the drain (run gameplay). The script models it as a kicker that throws the ball up (lines 416-436). The manual: "
			"the hole enters the current round when its lamp flashes, gives mystery when that flashes, and locks the ball and starts multiball when avalanche flashes.",
			*m, SHEET_SOURCE, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.4-bank", "4-bank drop targets", "drop_target_bank", [11], [7, 17, 27, 37],
			"Four drop targets, DROP TARGET #1-#4 (7, 17, 27, 37, from front to rear), reset together by 4 BANK RESET (11). The ROM fired the reset "
			"at Start, as soon as the last of the four closed, and at the end of a ball (runs gameplay, ski-lift). In the ski-lift run "
			"two completed banks came between the first lock and the second (run ski-lift). By the manual a drop target scores 100,000 and "
			"opens the ski lift gate (7).",
			*m, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.panic-button", "Panic button target", "other", [], [23, 33],
			"One large target at the front end of the slalom, above the upkicker, with an inner and an outer switch (23, 33). A hit on the outer one "
			"flashed 21 (run gameplay); the inner one drew no output. The script pulses 33 when the ball hits the target's face and holds 23 while "
			"the ball is in the trigger before it (lines 570-574). The manual's target assembly 29714 is one metal target with a round hole: its own arm closes one pair of leaf "
			"contacts, and a second arm behind the hole the other. So the inner switch needs a hit in the middle, and a ball that gives it can close the outer one too. By its rules "
			"the outer one scores 5,000 and the inner one 100,000.",
			*m, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.cpu-fired-coils", "Pop bumpers and kicking rubbers", "other", [1, 2, 3, 4, 5, 6], [10, 11, 12, 13, 14, 15],
			"Three pop bumpers (switches 10, 11 and 12, coils 1, 2 and 3, cap lamps 14, 15 and 16) and three kicking rubbers (switches 13, 14 and "
			"15, coils 4, 5 and 6): the two slingshots over the flippers and one at the right under the slalom. System 3 has no special-solenoid "
			"circuit: the CPU reads each switch and fires its coil (run gameplay), so a consumer drives only the switch. IPDB counts two "
			"slingshots and does not list the third. The script assigns no callbacks to these coils and kicks with its own physics. The manual gives each kicking "
			"rubber two switches on one address. The bumpers' switches are smart switches that answer the hit at once.",
			*m, IDENTITY_SOURCE, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.flippers", "Two flippers, cabinet-wired", "other", [32], [81, 82],
			"Two flippers. The cabinet buttons fire them through the flipper circuit while the GAME OVER RELAY (Q, 32) is energized, so no CPU "
			"driver appears for them in the solenoid test; PinMAME fabricates 45-48 from the buttons at 141 and 143 while 32 is on. The ROM reads "
			"the buttons at matrix switches 81 and 82, which core_updateSw copies from 143 and 141. It turns 32 off for a slalom run, so that the "
			"buttons tip the slalom and the flippers stay down. Each coil has a winding for power and one for hold, and a contact at the end of the stroke between them.",
			*m, VPM_LIBRARY_SOURCE, IDENTITY_SOURCE, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.relays-and-cabinet", "Relays, knocker and coin meter", "other", [26, 31, 30, 27], [],
			"The LIGHTBOX RELAY (A, 26) switches the backbox lightbox illumination and the TILT RELAY (T, 31) the playfield G.I., which goes out "
			"while it is energized (PinMAME's System 3 init types them as the A and T relays; the script turns its backbox and playfield G.I. off "
			"while each is on). Besides a tilt, the ROM uses both for effects at the start of and during a round (run gameplay). KNOCKER (30) is in "
			"the cabinet, and TICKET/COIN METER (27) drives an optional ticket dispenser or coin meter.",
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
	return {name: norm(*object_point(name)) for name in (*TABLE_POINTS, *MESH_POINTS)}


def measured() -> tuple[dict[str, Any], dict[str, Any]]:
	"""The register's seed and result against the table's own points."""
	seed, cameras = wipe_out_register.load(), wipe_out_register.load(wipe_out_register.CAMERAS)
	if {seed["machine_id"], cameras["machine_id"]} != {MACHINE_ID}:
		raise RuntimeError("the Wipe Out photograph seeds do not belong to this machine")
	return seed, wipe_out_register.measure(seed, cameras, normalized_points())


def compared_object(name: str, seed: dict[str, Any], cameras: dict[str, Any]) -> str:
	"""The table object a confirmed placement was compared with."""
	name = wipe_out_register.FOLLOWS.get(name, name)
	if name in wipe_out_register.RAISED:
		return cameras["parts"][wipe_out_register.RAISED[name]]["object"]
	(item,) = [check["object"] for check in seed["positions"][name]["checks"] if "object" in check]
	return item


def _measured_note(place: dict[str, Any], seed: dict[str, Any]) -> str:
	if "part" in place:
		return (
			f"cameras fitted to {place['photos']} photographs of complete machines put it at ({place['x']}, {place['y']}), {place['offset']} from "
			f"here; other lenses and reads move that by up to {place['moves']}, and by up to {place['moves_at_worst']} with every read at its worst"
		)
	pages = {check["page"].removesuffix("-second") for check in place["checks"] if "page" in check}
	shown_by = [text for key, text in (
		(wipe_out_register.DRAWING, "the factory's drawing in the instruction sheet"), ("underside-a", "a photographed underside"),
		("underside-f", "the underside of another machine" if "underside-a" in pages else "a photographed underside"),
	) if key in pages]
	largest = max(check["offset"] for check in place["checks"])
	text = f"the table's playfield picture shows it here, and {' and '.join(shown_by)} within {largest:.4f} of there"
	if "extrapolation" in place:
		claim = place["extrapolation"]
		text += f". It lies beyond the controls of the pages that settle it ({extrapolation_figures(claim)}); the two differ by {claim['disagreement']:.4f}"
	return text


def apply_photographs(definition: dict[str, Any], seed: dict[str, Any], result: dict[str, Any]) -> None:
	"""Validate every placement the drawing and the photographs confirm. The coordinates stay the table's."""
	cameras, points = wipe_out_register.load(wipe_out_register.CAMERAS), normalized_points()
	located_items = {
		item["id"]: (device, item) for collection in ("inputs", "outputs") for device in definition[collection]
		for item in (device.get("spatial") or {}).get("placements", [])
	}
	places = wipe_out_register.places(result)
	missing = sorted(set(places) - set(located_items))
	if missing:
		raise RuntimeError(f"Wipe Out photographs name unknown placements: {missing}")
	for name, place in places.items():
		device, item = located_items[name]
		if (item["x"], item["y"]) != points[compared_object(name, seed, cameras)]:
			raise RuntimeError(f"Wipe Out placement {name} is not at the object it was compared with")
		pages = {check.get("page") for check in place.get("checks", ())}
		refs = [*((SHEET_SOURCE,) if wipe_out_register.DRAWING in pages else ()), *((PHOTOGRAPH_SOURCE,) if "part" in place or pages & {"underside-a", "underside-f"} else ())]
		item["provenance"]["status"] = "validated"
		item["provenance"]["source_refs"] += refs
		device["provenance"]["source_refs"] += [ref for ref in refs if ref not in device["provenance"]["source_refs"]]
		if all(other["provenance"]["status"] == "validated" for other in device["spatial"]["placements"]):
			device["spatial"]["status"] = "validated"
		subject = f"Placement {name.rsplit('.', 1)[1]} is confirmed" if len(device["spatial"]["placements"]) > 1 else "The position is confirmed"
		if "acts_on" in place:
			subject += f" as that of {place['acts_on']}, the part it acts on"
		device["physical"]["notes"] += f" {subject}: {_measured_note(place, seed)}."
	for name, (x, y) in wipe_out_register.seen_once(seed, points).items():
		device, item = located_items[name]
		part = "switch" if name.startswith("switch.") else "coil"
		device["physical"]["notes"] += f" One photographed underside shows the {part} itself near ({x}, {y}), {math.dist((x, y), (item['x'], item['y'])):.3f} from here; nothing else checks that, so the position stays the table's."
		if PHOTOGRAPH_SOURCE not in device["provenance"]["source_refs"]:
			device["provenance"]["source_refs"].append(PHOTOGRAPH_SOURCE)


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
			"id": MACHINE_ID, "name": "Wipe Out", "manufacturer": "Gottlieb", "year": 1993, "kind": "physical_pinball",
			"model_number": "738", "ipdb_id": 2799, "opdb_id": "G5w3q-MQYr0",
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
			raise RuntimeError(f"Wipe Out device {field}s are not unique: {repeated}")
	gts3_manual.apply_facts(definition, manual_facts(), MANUAL_SOURCE)
	apply_photographs(definition, *measured())
	return definition


def drawing_check() -> dict[str, Any]:
	return gts3_manual.check_drawing(_assemble(), drawing_seed())


def build() -> dict[str, Any]:
	definition = _assemble()
	gts3_manual.apply_drawing(definition, drawing_seed(), DRAWING_SOURCE, MANUAL_SOURCE)
	return definition


SPATIAL_BLOCKERS = [
	"Playfield G.I., emitters 2-22 of the tilt relay (31): the wiring hides their sockets on the two undersides found, or shows one on one "
	"picture alone. Holes of the table's own playfield picture lie under most of them, but that is the table again. The manual counts 21 lamps on the playboard and three on the "
	"slalom; the table has 22 with a bulb, and three without one for the slalom. A stripped board from below, or an underside with the harness tied back, would settle them.",
	"Parts at the rear: switches 85, 100 and 110, the ski lift gate (7), the starting gate's pin (13) and the back-panel lamp 11. The "
	"factory's drawing stops short of them or covers them, no photographed underside reaches the rear squarely, and the cameras "
	"place the pin and lamp 11 no closer than .023-.024 once the reads are mixed, over the .02 allowed. A photograph from above "
	"with the slalom and the rear ramp off would settle them.",
	"Spot targets 16, 26, 36, 105 and 115, drop targets 7, 17, 27 and 37 with the reset coil 11, and the panic button's 23 and 33: no two "
	"independent reads of the same point of a target's face were made. The drawing hides the drop targets and M-O-G under the ski lift and the plastics, has only the ball deflector in front "
	"of 105, and shows the panic button as a step in a plastic's edge.",
	"The kicking rubbers' switches 13-15, which have two contacts each and one wall in the table, and the top kicking rubber's coil (6), which the slalom covers on the drawing.",
	"Rollovers 25, 103, 112 and 113: the drawing has the slots of 25 and 103 within .011 of the table's, but beyond its controls, since the board's front right corner does not fit. Its "
	"lane lines do not match the slots at 112 and 113. An underside shows a switch's board and not the slot; the boards at 103 were read .007 and "
	".033 away on two machines. The left scoop opto 80 and the ski lift rollover 104 have no check at all.",
	"Outhole and trough (24, 34, 28, 29) and the ski lift motor relay (25): the table has virtual objects or none. One underside shows the two "
	"switches and two coils; a second machine's would settle them. The motor is placed on a pulley of the belt, and the drawing shows only the belt.",
	"Lamps 24 and 97. 24: no reader marked it on a page that could check it. 97: one reading of an underside lies .0211 away, just over the .02 allowed, though the "
	"drawing agrees within .002.",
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
		"source_hashes": {"embedded_script_sha256": EMBEDDED_SCRIPT_SHA256, "table_sha256": TABLE_SHA256, "obj_export_sha256": OBJ_SHA256},
		"photograph_check": {"source_refs": [SHEET_SOURCE, PHOTOGRAPH_SOURCE], **wipe_out_register.report(*measured())},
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
			[{"group": "pinmame.input.switch", "address": address, "reason": reason} for address, (_, reason) in sorted(SWITCH_PROJECTIONS.items())]
			+ [{"group": "pinmame.output.solenoid", "address": address, "reason": f"Projected onto {reason}."} for address, reason in sorted(SOLENOID_PROJECTED.items())]
		),
		"excluded_object_classes": [
			"GiL<n>d and GiL<n>T<target> Light doubles of the G.I. bulbs, and GiLS1-GiLS3 under the slalom, which have no bulb mesh",
			"GiL23-GiL25, the glow of the three pop bumpers, whose cap lamps are outputs 14-16",
			"Flasher sprites f<n> and the backbox sprites fbb1-fbb41, f123, f123a, f123b, f124, f124a and f124b; a sprite is a render helper, not a socket",
			"The slalom's rubbers and side blades (BRubberSX/DX<n>, FlipperSxS, FlipperDxS), which model its tipping and carry no address",
		],
		"unresolved": sorted(unresolved),
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	check = report["photograph_check"]
	lines = [
		"# Wipe Out (Gottlieb, 1993) spatial review",
		"",
		f"Status: {report['status']}. The machine record stays `partial` at `machines/partial/gottlieb/wipe-out-1993.json`; its spatial "
		f"dimension stays open because of the {len(report['blockers'])} blockers below.",
		"",
		f"The geometry source is the retained `{TABLE_FILENAME}`, SHA-256 `{TABLE_SHA256}`. Its embedded script (SHA-256 "
		f"`{EMBEDDED_SCRIPT_SHA256}`) binds every controller address as the pinned known-working script does. Bounds are `{TABLE_BOUNDS}`; "
		"every coordinate is x/952 and y/2162, rounded to at most six places. "
		"`evidence/excerpts/gottlieb.wipe-out.1993/vpx-table-objects.md` lists each placed object and its coordinate, and the curator's "
		"`verify_retained_table` re-derives every coordinate from the retained extraction and OBJ export.",
		"",
		"## Evidence decisions",
		"",
		"- Every published coordinate is that of the table object the script binds to the address. Nothing was moved.",
		"- The six bulb covers on the slalom and the four flash domes are placed at the centre of their world-space mesh.",
		"- Coils and the trough switch, which have no object of their own, are documented projections onto their mechanism's object.",
		f"- {len(check['measured']) + len(check['raised']) + len(check['follow_a_measured_part'])} placements are validated by `tools/wipe_out_register.py`, which compares them "
		"with sources other than the table. The factory's top view as the instruction sheet prints it, a drawing of the assembled playfield, and two "
		"photographed undersides are each fitted to inserts of the table's playfield picture. Two readers marked every page without table data, and "
		f"every mark lies within {check['limit']} normalized of the table's object.",
		"- An insert that only the drawing shows is validated by it, as it draws the part itself, its controls enclose it and no other page "
		"disagrees. The drawing shows where an insert is, not which lamp lights it; that comes from the ROM's names and the script.",
		"- On an underside a rollover shows its switch board, which stands beside the slot or over a part of it: the two readers and the two "
		"machines put the boards of 102, 103, 112 and 113 up to .033 from the table's slots. So those marks neither check a rollover nor "
		"control a page.",
		"- Parts above the board are located by cameras fitted to ten photographs of eight complete machines. Their controls are patches of "
		"printed artwork, found in the photograph and in the table's playfield picture by image matching, so they tie each camera to the "
		"playfield's own print and not to a modelled part. A part counts only if it moves by no more than .02 with every lens the controls allow "
		"and every mixture of the two readers' marks.",
		f"- {len(report['drawing_check']['placements'])} more placements are validated on the manual's plain playfield drawing, as its section below says. The instruction sheet prints the "
		"same drawing in another scan, so the two count as one source, and the inserts that only the sheet confirmed are not among the controls.",
		"- The drawing and the photographs disagree about the slalom: the drawing puts its caps and slots .017 to .032 left of the table's, the "
		"photographs of eight machines within .013. The photographs show real machines, so they decide, and the drawing is not used for the slalom.",
		"",
		"## Measured on flat pages",
		"",
		"| Placement | x, y | Checks | Largest offset | Controls |",
		"| --- | --- | --- | --- | --- |",
	]
	for name, item in check["measured"].items():
		reach = "enclosed" if item["enclosed"] else f"beyond: {extrapolation_figures(item['extrapolation'])}; the two differ by {item['extrapolation']['disagreement']:.4f}"
		lines.append(f"| `{name}` | {item['x']}, {item['y']} | {item['checks']} | {item['largest_offset']} | {reach} |")
	lines += [
		"",
		"## Located above the board",
		"",
		"x, y is where the cameras see the part; the placement keeps the table's coordinate.",
		"",
		"| Placement | Seen at x, y | From the table | Photographs | Moves with lens and reads | With all reads at their worst |",
		"| --- | --- | --- | --- | --- | --- |",
	]
	for name, item in check["raised"].items():
		lines.append(f"| `{name}` | {item['x']}, {item['y']} | {item['offset']} | {item['photos']} | {item['moves']} | {item['moves_at_worst']} |")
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
			raise RuntimeError(f"refusing to replace the author-ready Wipe Out definition with a {STATUS} one: {stale}")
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
		raise RuntimeError(f"Wipe Out is recorded {STATUS} but a stale artifact exists at {STALE_DEFINITION_PATH}")
	definition = build()
	expected = canonical_bytes(definition)
	if not definition_path.is_file() or definition_path.read_bytes() != expected:
		raise RuntimeError(f"Wipe Out definition drifted from its deterministic curator: {definition_path}")
	if not seed_path.is_file() or seed_path.read_bytes() != expected:
		raise RuntimeError(f"Wipe Out seed is not byte-identical to the definition: {seed_path}")
	report = build_spatial_report(definition)
	report_path = root / SPATIAL_REPORT_PATH.relative_to(ROOT)
	markdown_path = root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT)
	if not report_path.is_file() or report_path.read_bytes() != canonical_bytes(report):
		raise RuntimeError(f"Wipe Out spatial report drifted from its deterministic curator: {report_path}")
	if not markdown_path.is_file() or markdown_path.read_text(encoding="utf-8") != render_spatial_report(report):
		raise RuntimeError(f"Wipe Out spatial review drifted from its deterministic curator: {markdown_path}")
	print("Wipe Out definition, seed, and spatial report match the deterministic curator.")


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
