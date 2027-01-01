"""Curate the physical Gottlieb Super Mario Bros. (1992) machine definition.

The builder is side-effect free and deterministic: every reviewed label is a literal here, so regeneration reproduces
the canonical definition, its pinned seed and the spatial report byte for byte without reading the external evidence
roots. ``--check`` refuses drift, and ``--regenerate`` is the only path that writes them.

Super Mario Bros. is a Gottlieb System 3 DMD machine (``GEN_GTS3``, ``mGTS3DMDS``). Its six drivers are all declared
``INITGAME1(..., DMD, FLIP4547, 3, SNDBRD_GTS3, 4)``: the first-generation cabinet port flagged ``0x4000`` (coins and Start on
public 0-4, no Tournament or Front Door switch), cabinet-wired flippers copied into matrix switches 45 and 47 from PinMAME's
flipper column (public 143 and 141), and ``hw.lampCol = 4``, so no auxiliary driver board and no lamps 120-127. The ROM's
own service tests name every switch, lamp and solenoid, and a harness run of each pairs the name with the public address it
drives or reads (``evidence/runtime/gts3/super-mario-bros-smb2-service-tests.json``). The instruction manual has the same
names, and the wiring, coils, fuses and bulbs; ``tools/seeds/gottlieb/super-mario-bros-1992-manual.json`` holds them and
``tools/gts3_manual.py`` applies them.

Playfield positions are those of the retained VPX table, whose embedded script binds every controller address as the pinned
script does; ``verify_retained_table`` re-derives each literal from the retained extraction.
``tools/super_mario_bros_register.py`` compares them with four photographs of a bare, unused playfield, and
``apply_photographs`` validates the ones these confirm. The manual's plain playfield drawing settles some
more (``super-mario-bros-1992-drawing.json``). The rest stay ``observed``.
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
import super_mario_bros_register


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.super-mario-bros.1992"
PARTIAL_PATH = ROOT / "machines/partial/gottlieb/super-mario-bros-1992.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/gottlieb/super-mario-bros-1992.json"
STATUS = "partial"
DEFINITION_PATH = AUTHOR_READY_PATH if STATUS == "author_ready" else PARTIAL_PATH
STALE_DEFINITION_PATH = PARTIAL_PATH if STATUS == "author_ready" else AUTHOR_READY_PATH
SEED_PATH = ROOT / "tools/seeds/gottlieb/super-mario-bros-1992.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/gottlieb/super-mario-bros-1992.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/gottlieb/super-mario-bros-1992.md"
KNOWLEDGE_PATH = "knowledge/gottlieb/super-mario-bros-1992.md"
EXCERPT_DIRECTORY = ROOT / "evidence/excerpts" / MACHINE_ID
RUNTIME_EVIDENCE_PATH = ROOT / "evidence/runtime/gts3/super-mario-bros-smb2-service-tests.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-gts3"
IDENTITY_SOURCE = "identity.gottlieb.super-mario-bros.1992"
RUNTIME_SOURCE = "runtime.super-mario-bros.smb2-service-tests"
SCRIPT_SOURCE = "vpx-script.super-mario-bros-ninuzzu-tom-tower"
VPM_LIBRARY_SOURCE = "vpm-script-library.gts3-vbs"
VPM_LIBRARY_URI = "external:pinmame-review-artifacts/vpm-script-libs/gts3.vbs"
VPM_GTS3_SHA256 = "66c329fa86e97d2f10a8036a9a6527be6a67ce59bb3591962aa1c8a9da101314"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"

SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
SCRIPT_FILENAME = "SMB-TT-NZ_1.3.vbs"
SCRIPT_SHA256 = "20677395d294c001e627d7c2e57d2ff283c64eba60455de4ed748f71b9734bb6"
IPDB_PAGE_SHA256 = "a7c33b7ee4fd17e5f74523f4961e7e75828f70fdd2afa35d40a7ec27b6e1041b"
IPDB_BACK_PANEL_SHA256 = ("016bac50398d68c7a81295b7f2fbfbf0275303a2cba06909c5a289714a4fb398", "c5e2abe5ba331cd4fd1fcead293785b736bb7530ff86d67cf6ca838c52cb52d6")

# The retained table, under the working root's vpx-sources.
VPX_TABLE_SOURCE = "vpx-table.super-mario-bros-ninuzzu-tom-tower"
VPX_EXTRACTION_SOURCE = "vpx-extraction.super-mario-bros-ninuzzu-tom-tower"
VPX_DIRECTORY = Path("gottlieb/super-mario-bros-1992/ninuzzu-tom-tower")
TABLE_FILENAME = "Super Mario Bros (Gottlieb 1992).vpx"
TABLE_RELATIVE_PATH = VPX_DIRECTORY / "source" / TABLE_FILENAME
TABLE_SHA256 = "e090f2219627f599582ddbba6d2be0875598e474534258e0536cdb6df1be8109"
TABLE_BYTES = 32477184
# The embedded script as vpxtool extracts it (31,044 bytes).
EMBEDDED_SCRIPT_SHA256 = "9ca17dbed4bd8d925d24f502006895c3be6287934d7f155f1b92e570257530c7"
EXTRACTION_RELATIVE_PATH = VPX_DIRECTORY / "extracted-vpxtool"
EXTRACTION_MANIFEST_RELATIVE_PATH = VPX_DIRECTORY / "extracted-vpxtool.manifest.json"
EXTRACTION_FILE_COUNT = 788
EXTRACTION_TOTAL_BYTES = 46776205
# SHA-256 of the canonical manifest bytes, so a changed extraction with a refreshed manifest is refused.
EXTRACTION_MANIFEST_SHA256 = "a5d751a2d62d763714b5cf7f2b2ea8707d8d479c016eacf6c4613b19fdb7c51d"
VPXTOOL_VERSION = "vpxtool git:v0.33.3"

# Photographs of real machines and of a bare playfield, retained under the review-artifacts root with their pages and digests.
PHOTOGRAPH_DIRECTORY = "gottlieb.super-mario-bros.1992/machine-photographs-2027-01-01"
PHOTOGRAPH_MANIFEST_SHA256 = "e9a2e7af137cd8c0e52dc18ff06b2eb0cc359dfc9eeaa8d011237e6916c4ab8b"
PHOTOGRAPH_SOURCE = "photographs.super-mario-bros.2027-01-01"

# The instruction manual: page images of a public scan, and two readings of its plain playfield drawing.
MANUAL_SOURCE = "manual.gottlieb.super-mario-bros.operation"
MANUAL_URI = "https://www.scribd.com/document/675555709/Super-Mario-Bros-Gottlieb-1992-Manual-1"
MANUAL_DIRECTORY = "by-machine/gottlieb.super-mario-bros.1992/scribd-675555709"
MANUAL_MANIFEST_SHA256 = "ad754ccd027d8db17f4b8d770d3e088956730908db68f777084202fc44920cbd"
DRAWING_SOURCE = "drawing-readings.super-mario-bros.2027-01-01"
FACTS_PATH = ROOT / "tools/seeds/gottlieb/super-mario-bros-1992-manual.json"
DRAWING_PATH = ROOT / "tools/seeds/gottlieb/super-mario-bros-1992-drawing.json"

PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2162.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2162"

# (left, right) in the driver's own FLIP_SWNO macro order (FLIP4547).
FLIP_SWNO = (45, 47)

DRIVER_IDS = ("smb", "smb1", "smb2", "smb3", "smbv1", "smbv2")
DECLARED = "declared INITGAME1(..., DMD, FLIP4547, 3, SNDBRD_GTS3, 4) like the whole family"
DRIVER_COMPATIBILITY = {
	"smb": (
		"compatible",
		f"Root driver (g733.bin, CRC 1d8c4df8), {DECLARED} in pinned src/wpc/gts3games.c lines 281-289. PinMAME's comment there says that it is "
		"limited to 20 credits and defaults to 10. It was not run here: the ROM set in the library used lacks the display ROM this revision "
		"needs, so no further difference in its rules is known.",
	),
	"smb1": (
		"compatible",
		f"Revision 1 (g733-1.bin, CRC fa1f6e52), {DECLARED} (gts3games.c lines 291-299). PinMAME's comment there says that the limit is 24 credits from "
		"this revision on. Its rules were not compared with those of smb2.",
	),
	"smb2": (
		"identical",
		f"Revision 2 (gprom2.bin, CRC 5b0f44c4), {DECLARED} (gts3games.c lines 302-310). PinMAME's comment says that this pair of program and display "
		"ROM was found in a working game. Every runtime probe here ran on it. Its power-up screen reads Super Mario World / Premier Game #733 "
		"/ (Install 3 Balls) / GPROM CHECKSUM-441C; 733 is IPDB's model number for the machine.",
	),
	"smb3": (
		"compatible",
		f"Revision 3 (gprom3.bin, CRC 5a40822c), {DECLARED} (gts3games.c lines 312-321). PinMAME's comment says that its display ROM has more "
		"translated strings but lacks the adjustments 57 and 58 that smb2 introduced. The known-working script loads it (cGameName = \"smb3\"). It "
		"was not run here: the ROM set in the library used lacks its display ROM.",
	),
	"smbv1": (
		"compatible",
		f"The Spanish machine sold under licence by Vifico, revision 1 (27c512.u2.bin, CRC d2db2f09), {DECLARED} (gts3games.c lines 324-332). "
		"PinMAME's comments say that the program equals g733-1.bin but for one text, and that the display ROM holds Spanish instead of French texts "
		"and shows VIFICO instead of GAME OVER in attract mode. It was not run here.",
	),
	"smbv2": (
		"compatible",
		f"The Spanish Vifico machine with a later program ROM (gprom_v.bin, CRC a50f1b45), {DECLARED} (gts3games.c lines 334-342). PinMAME's comment says "
		"that its label was almost blank and that it seems to match revision 2 best. It was not run here.",
	),
}

# --- Switches. Public addresses are Gottlieb's own decimal numbers (gts3_sw2m): tens digit strobe, units digit return.
# ROM_SWITCH_NAMES is the name the Switch Matrix Test (self-test 5) displays while the host holds the address at 1.
ROM_SWITCH_NAMES = {
	0: "LEFT COIN CHUTE #1", 1: "RIGHT COIN CHUTE #2", 2: "CENTER COIN CHUTE #3", 3: "COIN CHUTE #4", 5: "SHOOTER BUTTON",
	6: "(SPARE)", 7: "(SPARE)", 10: "LEFT POP BUMPER", 11: "TOP POP BUMPER", 12: "BOTTOM POP BUMPER", 13: "L. KICKING RUBBER (2)",
	14: "R. KICKING RUBBER (2)", 15: "(SPARE)", 16: "LEFT UPKICKER", 17: "TOP RAMP (OPTO)", 20: "LEFT SPOT TARGET",
	21: "TOP SPOT TARGET (2)", 22: "BOTTOM SPOT TARGET", 23: "LEFT RAMP SPOT TARGET", 24: "UPPER SPOT TARGET", 25: "(SPARE)",
	26: "RIGHT UPKICKER", 27: "LOWER TROUGH (OPTO)", 30: "ROLLOVER DROP TARGET", 31: "(SPARE)", 32: "SHOOTER LANE ROLLOVER",
	33: "OUTHOLE", 34: "TROUGH", 35: "(SPARE)", 36: "UPPER UPKICKER", 37: "(SPARE)", 40: "*TOP RIGHT ROLLOVER",
	41: "*L. OUTLANE ROLLOVER", 42: "*L. RETURN ROLLOVER", 43: "*R. RETURN ROLLOVER", 44: "*R. OUTLANE ROLLOVER", 45: "LEFT FLIPPER",
	46: "*UPPER ROLLOVER", 47: "RIGHT FLIPPER",
}
MATRIX_ADDRESSES = tuple(column * 10 + row for column in range(12) for row in range(8))
SPARE_SWITCHES = frozenset(address for address, name in ROM_SWITCH_NAMES.items() if name == "(SPARE)")
UNNAMED_SWITCHES = frozenset(address for address in MATRIX_ADDRESSES if address not in ROM_SWITCH_NAMES and address != 4)
SWITCH_LABELS = {
	0: "Coin Chute #1 (Left)", 1: "Coin Chute #2 (Right)", 2: "Coin Chute #3 (Center)", 3: "Coin Chute #4",
	4: "Credit Button (Start)", 5: "Shooter Button", 10: "Left Pop Bumper", 11: "Top Pop Bumper", 12: "Bottom Pop Bumper",
	13: "Left Kicking Rubber", 14: "Right Kicking Rubber", 16: "Left Upkicker", 17: "Top Ramp Opto", 20: "Left Spot Target",
	21: "Top Spot Target", 22: "Bottom Spot Target", 23: "Left Ramp Spot Target", 24: "Upper Spot Target", 26: "Right Upkicker",
	27: "Lower Trough Opto (Mario's Cave)", 30: "Rollover Drop Target (Shield)", 32: "Shooter Lane Rollover", 33: "Outhole", 34: "Trough",
	36: "Upper Upkicker", 40: "Top Right Rollover", 41: "Left Outlane Rollover", 42: "Left Return Rollover",
	43: "Right Return Rollover", 44: "Right Outlane Rollover", 45: "Left Flipper (Matrix Copy)", 46: "Upper Rollover",
	47: "Right Flipper (Matrix Copy)",
}
OPTO_SWITCHES = frozenset({17, 27})
CABINET_SWITCH_ROLES = {
	0: "cabinet.coin", 1: "cabinet.coin", 2: "cabinet.coin", 3: "cabinet.coin", 4: "cabinet.start", 5: "cabinet.launch",
	45: "cabinet.flipper", 47: "cabinet.flipper",
}
CABINET_SWITCH_TYPES = {4: "button", 5: "button"}
# What the ROM did with the address at 1 outside the Switch Matrix Test.
ROM_RUNTIME = {
	0: "the Front Door Test counted a coin on chute 1 for each pulse at 1 (run front-door), and two pulses gave one credit in attract mode (run gameplay)",
	1: "the Front Door Test counted a coin on chute 2 for the pulse at 1 (run front-door)",
	2: "the Front Door Test counted a coin on chute 3 for the pulse at 1 (run front-door)",
	3: "the Front Door Test counted a coin on chute 4 for the pulse at 1 (run front-door)",
	4: "with one credit a pulse at 1 started a game (run gameplay)",
	5: "with a ball on the shooter lane rollover (32) a pulse at 1 fired the shooter coil (9) (runs gameplay, multiball)",
	10: "closing it during a game fired its coil (1) and flashed 22, UPPER LEFT (run gameplay)",
	11: "closing it during a game fired its coil (2) and flashed 24, UPPER RIGHT (run gameplay)",
	12: "closing it during a game fired its coil (3) and flashed 23, UPPER CENTER (run gameplay)",
	13: "closing it during a game fired its coil (4) and flashed 21, BOTTOM LEFT (run gameplay)",
	14: "closing it during a game fired its coil (5) and flashed 18, RIGHT RAMP (run gameplay)",
	16: "held at 1 during a game it made the ROM fire its coil (10) until the host opened it again (run upkickers); with multiball lit the ROM first released a second ball (run multiball)",
	17: "a pulse at 1 during a game flashed the eight playfield flashers 17-24 (run gameplay)",
	20: "a pulse at 1 during a game scored 30,000 (run gameplay)",
	21: "a pulse at 1 during a game scored 30,000 (run gameplay)",
	22: "a pulse at 1 during a game scored 30,000 (run gameplay)",
	23: "a pulse at 1 during a game scored 100,000 (run gameplay)",
	24: "a pulse at 1 during a game scored 3,000 and flashed 22, UPPER LEFT (run gameplay)",
	26: "held at 1 during a game it made the ROM collect the lit award and fire its coil (11) until the host opened it again (runs gameplay, awards)",
	27: "a pulse at 1 during a game flashed 20, CASTLE (run gameplay); in multiball it scored the jackpot (run multiball)",
	30: (
		"closed it stands for the shield lying down: after an Invincible award the ROM pulsed the shield reset (6) again and again while the host held it "
		"at 1 (run awards) and never while it was at 0 (run shield)"
	),
	32: "every ball was served with it at 1 while the ball lay in the shooter lane, and in multiball the ROM fired the shooter (9) by itself as the second ball closed it (run multiball)",
	33: "the ROM fired the outhole coil (29) while it was at 1, in attract mode, at Start and after a drain (runs gameplay, tilt)",
	34: "the ROM released a ball (28) with it at 1, and it opens when that ball has left (run gameplay)",
	36: "held at 1 during a game it made the ROM fire its coil (12) until the host opened it again (runs gameplay, upkickers)",
	40: "a pulse at 1 during a game flashed 17, 18 and 23 (run gameplay)",
	41: "with the kicksave lamp (40) lit it made the ROM fire the kicksave (8) and flash 21, BOTTOM LEFT (run gameplay)",
	42: "a pulse at 1 during a game scored 50,000 (run gameplay)",
	43: "a pulse at 1 during a game scored 50,000 (run gameplay)",
	45: "with the left flipper button (143), which core_updateSw copies into it, at 1, the test menu opened the game adjustments (run nvram-init)",
	47: "with the right flipper button (141), which core_updateSw copies into it, at 1, each self-test stepped to its next item (runs lamp-matrix, solenoids)",
}
# The known-working script's writer for each playfield switch; the script-bindings excerpt gives the lines.
SCRIPT_WRITERS = {
	5: "the plunger key writes 1 on key down and 0 on key up", 10: "Bumper1_Hit pulses it", 11: "Bumper3_Hit pulses it", 12: "Bumper2_Hit pulses it",
	13: "LeftSlingShot_Slingshot pulses it", 14: "RightSlingShot_Slingshot pulses it",
	16: "sw16a_hit writes 1, and LeftKicker writes 0 when it kicks the ball out", 17: "sw17_Hit writes 1 and sw17_UnHit 0",
	20: "sw20_Hit pulses it", 21: "sw21_Hit and sw21a_Hit, its two targets, both pulse it", 22: "sw22_Hit pulses it", 23: "sw23_Hit pulses it",
	24: "sw24_Hit pulses it", 26: "sw26a_hit writes 1, and RightKicker writes 0 when it kicks the ball out", 27: "sw27_hit pulses it",
	30: "the dtDrop drop target object writes it, 1 while the target is down", 32: "sw32_Hit writes 1 and sw32_UnHit 0",
	33: "Drain_Hit writes 1 and Drain_UnHit 0", 34: "Slot3_Hit writes 1 and Slot3_UnHit 0: it is 1 while the third place of the trough holds a ball",
	36: "sw36_hit writes 1, and UpperKicker writes 0 when it kicks the ball out", 40: "sw40_Hit writes 1 and sw40_UnHit 0",
	41: "sw41_Hit writes 1 and sw41_UnHit 0", 42: "sw42_Hit writes 1 and sw42_UnHit 0", 43: "sw43_Hit writes 1 and sw43_UnHit 0",
	44: "sw44_Hit writes 1 and sw44_UnHit 0", 46: "sw46_Hit writes 1 and sw46_UnHit 0",
}

# --- Solenoids. ROM_COIL_NAMES[public] is the Relay & Solenoid Test's name for driver (public - 1).
ROM_COIL_NAMES = {
	1: "LEFT POP BUMPER", 2: "TOP POP BUMPER", 3: "BOTTOM POP BUMPER", 4: "LEFT KICKING RUBBER", 5: "RIGHT KICKING RUBBER",
	6: "SHIELD RESET", 7: "SHIELD TRIP", 8: "KICKSAVE", 9: "SHOOTER", 10: "LEFT UPKICKER", 11: "RIGHT UPKICKER", 12: "UPPER UPKICKER",
	13: "#67-#1 (2)", 14: "#67-#2 (2)", 15: "#67-#3 (2)", 16: "#67-#4 (2)", 17: "#67-LEFT RAMP", 18: "#67-RIGHT RAMP",
	19: "#67-MARIO'S CAVE (2)", 20: "#67-CASTLE (2)", 21: "#67-BOTTOM LEFT", 22: "#67-UPPER LEFT", 23: "#67-UPPER CENTER (2)",
	24: "#67-UPPER RIGHT (2)", 25: "MOTOR RELAY", 26: "LIGHTBOX RELAY (A)", 27: "TICKET/COIN METER", 28: "BALL RELEASE", 29: "OUTHOLE",
	30: "KNOCKER", 31: "TILT RELAY (T)", 32: "GAME OVER RELAY (Q)",
}
SOLENOID_LABELS = {
	1: "Left Pop Bumper Coil", 2: "Top Pop Bumper Coil", 3: "Bottom Pop Bumper Coil", 4: "Left Kicking Rubber Coil",
	5: "Right Kicking Rubber Coil", 6: "Shield Reset", 7: "Shield Trip", 8: "Kicksave", 9: "Shooter", 10: "Left Upkicker Coil",
	11: "Right Upkicker Coil", 12: "Upper Upkicker Coil", 13: "Backbox Flashers #1", 14: "Backbox Flashers #2", 15: "Backbox Flashers #3",
	16: "Backbox Flashers #4", 17: "Left Ramp Flasher", 18: "Right Ramp Flasher", 19: "Mario's Cave Flashers", 20: "Castle Flashers",
	21: "Bottom Left Flasher", 22: "Upper Left Flasher", 23: "Upper Center Flashers", 24: "Upper Right Flashers",
	25: "Castle Motor Relay", 26: "Lightbox Relay (A)", 27: "Ticket/Coin Meter", 28: "Ball Release", 29: "Outhole Kicker", 30: "Knocker",
	31: "Tilt Relay (T)", 32: "Game Over Relay (Q)",
}
FLASHER_SOLENOIDS = frozenset(range(13, 25))
BACKBOX_FLASHERS = frozenset(range(13, 17))
# The ROM's names print the number of bulbs behind these outputs.
FLASHER_PAIRS = frozenset({13, 14, 15, 16, 19, 20, 23, 24})
SOLENOID_KIND = {25: "relay", 26: "relay", 31: "relay", 32: "relay"}
SOLENOID_CALLBACKS = {
	6: "dtDrop.SolDropUp, which raises the drop target sw30 between the flippers and opens 30",
	7: "dtDrop.SolDropDown, which drops the target and closes 30",
	8: "Ballsave, which enables the kicker ballsaver in the left outlane while the output is on, so that it throws the ball back up",
	9: "Shooter, which fires the Plunger object", 10: "LeftKicker, which kicks the ball out of Kicker sw16a and opens 16",
	11: "RightKicker, which kicks the ball out of Kicker sw26a and opens 26", 12: "UpperKicker, which kicks the ball out of Kicker sw36 and opens 36",
	13: "its lamp 153, which fades the sprites f13 and f13a; its comment calls it 'Mario speaking Flasher'",
	14: "its lamp 154, which fades f14; its comment calls it 'Mario speaking Flasher'",
	15: "its lamp 155, which fades f15 and f15a; its comment asks 'castle/princess ??????'",
	16: "its lamp 156, which fades f16-f16c; its comment asks 'luigi and yoshi????????'",
	17: "its lamp 157, which fades f17-f17c", 18: "its lamp 158, which fades f18-f18c", 19: "its lamp 159, which fades f19",
	20: "its lamp 160, which fades f20-f20d", 21: "its lamp 161, which fades f21", 22: "its lamp 162, which fades f22-f22c",
	23: "its lamp 163, which fades f23-f23g", 24: "its lamp 164, which fades f24-f24f",
	25: "CastleRotate, which turns the castle while the output is on and lets it run down when it goes off",
	26: "GIRelay, which turns the table's G.I. off while the relay is on",
	28: "ReleaseBall, which kicks the lead ball out of the trough at Kicker Slot1",
	29: "SolOuthole, which kicks the ball from the Drain into the trough", 30: "SolKnocker, a knocker sound",
	31: "TiltRelay, which turns the table's G.I. off while the relay is on", 32: "vpmNudge.SolGameOn, which enables the flippers and the tilt",
}
SOLENOID_RUNTIME = {
	1: "fired when its switch 10 closed during a game (run gameplay)", 2: "fired when its switch 11 closed during a game (run gameplay)",
	3: "fired when its switch 12 closed during a game (run gameplay)", 4: "fired when its switch 13 closed during a game (run gameplay)",
	5: "fired when its switch 14 closed during a game (run gameplay)",
	6: "pulsed again and again while an Invincible award ran and the host held the drop target switch (30) at 1, and not with 30 at 0 (runs awards, shield)",
	7: "fired at the start of every ball (run gameplay) and when an Invincible award ended with the drop target switch (30) at 1 (run awards)",
	8: "fired when the left outlane rollover (41) closed with the kicksave lamp (40) lit (run gameplay)",
	9: "fired on the shooter button (5) with a ball on the shooter lane rollover (32), and by itself when the second ball of multiball closed that rollover (runs gameplay, multiball)",
	10: "fired while its switch 16 was closed, several times if the ball stayed (runs upkickers, multiball), and in the ball search (run gameplay)",
	11: "fired while its switch 26 was closed (runs gameplay, upkickers, awards), and in the ball search (run gameplay)",
	12: "fired while its switch 36 was closed (runs gameplay, upkickers), and in the ball search (run gameplay)",
	13: "flashed together with 14 at many moments of every game, and with 14, 15 and 16 at the jackpot (runs gameplay, multiball)",
	14: "flashed together with 13 at many moments of every game, and with 13, 15 and 16 at the jackpot (runs gameplay, multiball)",
	15: "flashed with 13, 14 and 16 at the jackpot (run multiball) and as an award was collected (run awards)",
	16: "flashed with 13, 14 and 15 at the jackpot (run multiball) and as an award was collected (run awards)",
	17: "flashed on the top right rollover (40), with 18-24 on the top ramp opto (17) and with 21 and 23 after the upper upkicker had emptied (run gameplay)",
	18: "flashed on the right kicking rubber (14), on the top right rollover (40) and as the right upkicker kicked (run gameplay)",
	19: "flashed on the top spot target (21) (run gameplay)",
	20: "flashed on the lower trough opto (27) and all through a lit round (runs gameplay, awards)",
	21: "flashed on the left kicking rubber (13) and as the left upkicker and the kicksave fired (runs gameplay, upkickers)",
	22: "flashed on the left pop bumper (10), the upper spot target (24) and as the upper upkicker kicked (run gameplay)",
	23: "flashed on the bottom pop bumper (12) and the top right rollover (40) (run gameplay)",
	24: "flashed on the top pop bumper (11) and on the plunge (run gameplay)",
	25: "turned on while an award was collected, once for 2.4 s and twice until the run ended more than two minutes later (runs awards, shield), as multiball began, until that run ended (run multiball), and for half a second in the ball search (run gameplay)",
	26: "turned on with the jackpot for about 5.6 s (run multiball), for 5 s from about half a second after a ball had closed the left upkicker switch (16) (run upkickers), during two of the awards collected at the right upkicker (runs awards, shield) and with the tilt relay (31) at a tilt (run tilt)",
	28: "released a ball at Start, after a drain and when a ball in the left upkicker started multiball (runs gameplay, multiball)",
	29: "fired while the outhole switch (33) was at 1 (run gameplay)",
	31: "went on with the lightbox relay (26) at the second pulse of the tilt switch (-7) and off after the ball had drained (run tilt), for 0.13 s about half a second after a ball had closed the left upkicker switch (16) (run upkickers), and with 26 during one collected award, for 7.2 s, ten short blinks and 4.3 s (run shield)",
	32: "went on with the first ball, off at a tilt and between balls (runs gameplay, tilt)",
}
CABINET_SOLENOIDS = {26: "backbox", 27: "cabinet", 30: "cabinet", 32: "cabinet"}

# --- Lamps. ROM_LAMP_NAMES is the Lamp Matrix Test's name for each LAMP:nn (A0-B7 = 100-117) it blinked.
ROM_LAMP_NAMES = {
	0: "SHOOT AGAIN", **{n: f"LED CASTLE {n}" for n in range(1, 8)}, 10: "SHELL #1", 11: "SHELL #2", 12: "SHELL #3", 13: "10,000,000",
	14: "5,000,000", 15: "3,000,000", 16: "2,000,000", 17: "1,000,000", 20: "BONUS CHANCE", 21: "LEFT ADVANCE \"SUPER\"", 22: "LEFT KEY",
	23: "MULTI-BALL", 24: "LEFT RAMP \"!\"", 25: "LEFT RAMP SHELL", 26: "\"1\"", 27: "QUICK SHOT", 30: "\"S\"", 31: "\"U\"", 32: "\"P\"", 33: "\"E\"",
	34: "\"R\"", 35: "\"?\"", 36: "RIGHT ADVANCE \"SUPER\"", 37: "RIGHT KEY", 40: "KICKSAVE", 41: "LEFT INVINCIBLE", 42: "LIGHT BULLET",
	43: "LIGHT QUICK SHOT", 44: "RIGHT INVINCIBLE", 45: "LEFT POP BUMPER", 46: "TOP POP BUMPER", 47: "BOTTOM POP BUMPER", 50: "BULLET #1",
	51: "BULLET #2", 52: "BULLET #3", 53: "BULLET #4", 54: "RIGHT EXTRA BALL", 55: "SPECIAL", 56: "CASTLE", 57: "JACKPOT", 60: "FEATHER",
	61: "BOMB", 62: "COIN #1", 63: "COIN #2", 64: "COIN #3", 65: "COIN #4", 66: "GHOST", 67: "LEFT EXTRA BALL", 70: "LEFT P.B. \"!\"",
	71: "LEFT P.B. SHELL", 72: "BOTTOM P.B. \"!\"", 73: "BOTTOM P.B. SHELL", 74: "RIGHT \"!\"", 75: "RIGHT SHELL", 76: "\"3\"", 77: "\"LIGHT ?\"",
	80: "SHOOTER BUTTON", 81: "LED DOUBLE AWARD", 82: "LED CAVE COUNTUP", 83: "LED CASTLE EXTRA BALL", 84: "LED \"!\"",
	85: "LED YOSHI'S COUNTDOWN", 86: "LED MEGA-BUMPERS", 87: "LED BOMB", 90: "UPPER LEFT \"!\"", 91: "UPPER KEY", 92: "UPPER 20,000,000",
	93: "UPPER \"2\"", 94: "UPPER YOSHI", 95: "UPPER RIGHT \"!\"", 96: "UPPER ADVANCE SUPER", 97: "UPPER \"4\"", 100: "(SPARE)", 101: "(SPARE)",
	**{100 + 10 * (k // 8) + k % 8: f"ISLAND {k // 2} #{k % 2 + 1}" for k in range(2, 16)},
}
LAMP_LABELS = {
	0: "Shoot Again", **{n: f"Castle LED #{n}" for n in range(1, 8)}, 10: "Shell #1", 11: "Shell #2", 12: "Shell #3", 13: "10 Million", 14: "5 Million",
	15: "3 Million", 16: "2 Million", 17: "1 Million", 20: "Bonus Chance", 21: "Left Advance SUPER", 22: "Left Key", 23: "Multiball",
	24: "Left Ramp \"!\"", 25: "Left Ramp Shell", 26: "Shot \"1\"", 27: "Quick Shot", 30: "SUPER \"S\"", 31: "SUPER \"U\"", 32: "SUPER \"P\"",
	33: "SUPER \"E\"", 34: "SUPER \"R\"", 35: "Right Upkicker \"?\"", 36: "Right Advance SUPER", 37: "Right Key", 40: "Kicksave", 41: "Left Invincible",
	42: "Light Bullet", 43: "Light Quick Shot", 44: "Right Invincible", 45: "Left Pop Bumper Lamp", 46: "Top Pop Bumper Lamp",
	47: "Bottom Pop Bumper Lamp", 50: "Bullet #1", 51: "Bullet #2", 52: "Bullet #3", 53: "Bullet #4", 54: "Right Extra Ball", 55: "Special",
	56: "Castle", 57: "Jackpot", 60: "Feather", 61: "Bomb", 62: "Coin #1", 63: "Coin #2", 64: "Coin #3", 65: "Coin #4", 66: "Ghost",
	67: "Left Extra Ball", 70: "Left Pop Bumper \"!\"", 71: "Left Pop Bumper Shell", 72: "Bottom Pop Bumper \"!\"", 73: "Bottom Pop Bumper Shell",
	74: "Right \"!\"", 75: "Right Shell", 76: "Shot \"3\"", 77: "Light \"?\"", 80: "Shooter Button Lamp", 81: "Double Award LED",
	82: "Cave Countup LED", 83: "Castle Extra Ball LED", 84: "\"!\" LED", 85: "Yoshi's Countdown LED", 86: "Mega-Bumpers LED", 87: "Bomb LED",
	90: "Upper Left \"!\"", 91: "Upper Key", 92: "Upper 20 Million", 93: "Shot \"2\" (Upper)", 94: "Upper Yoshi", 95: "Upper Right \"!\"",
	96: "Upper Advance SUPER", 97: "Shot \"4\" (Upper)",
	**{100 + 10 * (k // 8) + k % 8: f"Island {k // 2} #{k % 2 + 1}" for k in range(2, 16)},
}
LAMP_ADDRESSES = MATRIX_ADDRESSES
SPARE_LAMPS = frozenset(address for address, name in ROM_LAMP_NAMES.items() if name == "(SPARE)")
ISLAND_LAMPS = frozenset(address for address, name in ROM_LAMP_NAMES.items() if name.startswith("ISLAND"))
CASTLE_LEDS, BILLBOARD_LEDS, UPPER_LAMPS = frozenset(range(1, 8)), frozenset(range(81, 88)), frozenset(range(90, 98))
# The table names the light it binds l<n>, except these; three lights share each pop bumper's lamp.
LAMP_OBJECTS = {45: "l45a", 46: "l46a", 47: "l47a", 95: "L95"}

# --- Placements. Retained-table objects as (item type, x, y) in VPX units: a Wall's drag-point mean, a HitTarget's or
# Primitive's stored position, otherwise the stored centre. verify_retained_table re-derives every value.
TABLE_POINTS: dict[str, tuple[str, float, float]] = {
	"Bumper1": ("Bumper", 432.1313, 735.9343), "Bumper2": ("Bumper", 595.946, 897.7511),
	"Bumper3": ("Bumper", 646.0525, 680.8474), "sw20": ("HitTarget", 403.91257, 827.9294),
	"sw21": ("HitTarget", 291.16257, 484.23953), "sw21a": ("HitTarget", 320.53757, 484.11453),
	"sw22": ("HitTarget", 588.3895, 980.1794), "sw23": ("HitTarget", 224.78893, 863.387),
	"sw24": ("HitTarget", 329.573, 178.17929), "Drain": ("Kicker", 435.13675, 2033.2189), "Slot1": ("Kicker", 737.676, 1860.4847),
	"Slot3": ("Kicker", 627.25, 1927.75), "ballsaver": ("Kicker", 56.463963, 1671.0925), "sw16a": ("Kicker", 125.7836, 1163.4786),
	"sw26a": ("Kicker", 749.5052, 1161.2201), "sw27": ("Kicker", 638.18976, 359.4325), "sw36": ("Kicker", 230.384, 130.66),
	"F19": ("Light", 273.75, 565.25), "F20": ("Light", 604.5, 277.0), "F20a": ("Light", 688.5, 300.0),
	"L95": ("Light", 362.799, 335.92886), "l0": ("Light", 436.1955, 1696.4307), "l1": ("Light", 471.39764, 1991.9308),
	"l2": ("Light", 514.54535, 1967.0378), "l3": ("Light", 555.66754, 1941.2065), "l4": ("Light", 597.5216, 1916.7845),
	"l5": ("Light", 638.0879, 1890.7733), "l6": ("Light", 678.0793, 1869.0101), "l7": ("Light", 720.2013, 1843.3444),
	"l10": ("Light", 380.78442, 1624.7102), "l11": ("Light", 436.1851, 1624.8932), "l12": ("Light", 494.8977, 1625.5776),
	"l13": ("Light", 436.43152, 1544.7368), "l14": ("Light", 437.90698, 1453.663), "l15": ("Light", 438.08536, 1397.2129),
	"l16": ("Light", 437.38306, 1337.3231), "l17": ("Light", 437.57483, 1276.7954), "l20": ("Light", 257.79623, 1423.2498),
	"l21": ("Light", 227.38028, 1365.443), "l22": ("Light", 200.41551, 1307.6682), "l23": ("Light", 172.31679, 1246.7317),
	"l24": ("Light", 217.22398, 1118.0245), "l25": ("Light", 194.50648, 1039.2985), "l26": ("Light", 169.06909, 987.35144),
	"l27": ("Light", 140.56357, 912.2655), "l30": ("Light", 287.33597, 1274.5118), "l31": ("Light", 354.13254, 1214.2653),
	"l32": ("Light", 435.2472, 1192.5789), "l33": ("Light", 518.7266, 1213.9722), "l34": ("Light", 586.65546, 1274.8309),
	"l35": ("Light", 632.161, 1390.1489), "l36": ("Light", 663.3617, 1327.689), "l37": ("Light", 691.1307, 1269.0768),
	"l40": ("Light", 57.330814, 1555.0487), "l41": ("Light", 58.57548, 1447.0006), "l42": ("Light", 126.619736, 1447.713),
	"l43": ("Light", 746.2482, 1448.2878), "l44": ("Light", 816.2491, 1447.2107), "l45a": ("Light", 430.70142, 732.3749),
	"l46a": ("Light", 645.1459, 682.15265), "l47a": ("Light", 598.9235, 886.9934), "l50": ("Light", 459.72757, 1067.6714),
	"l51": ("Light", 478.55865, 972.9362), "l52": ("Light", 500.68677, 880.51776), "l53": ("Light", 521.298, 786.46436),
	"l54": ("Light", 534.7048, 721.23956), "l55": ("Light", 547.02264, 652.4231), "l56": ("Light", 570.4468, 555.4812),
	"l57": ("Light", 592.60754, 457.4344), "l60": ("Light", 266.12717, 1060.129), "l61": ("Light", 248.8696, 971.94885),
	"l62": ("Light", 298.69257, 930.79877), "l63": ("Light", 298.8159, 882.33923), "l64": ("Light", 299.0152, 836.5058),
	"l65": ("Light", 299.23138, 787.1483), "l66": ("Light", 297.70087, 729.2453), "l67": ("Light", 292.6757, 646.19995),
	"l70": ("Light", 386.4615, 966.1812), "l71": ("Light", 404.00665, 888.8607), "l72": ("Light", 551.8081, 1115.8975),
	"l73": ("Light", 577.76666, 1043.0709), "l74": ("Light", 632.9328, 1152.0756), "l75": ("Light", 666.3771, 1079.0306),
	"l76": ("Light", 681.4132, 1020.5818), "l77": ("Light", 708.5898, 947.493), "l81": ("Light", 643.43304, 862.31555),
	"l82": ("Light", 660.18304, 828.80853), "l83": ("Light", 676.7958, 788.4861), "l84": ("Light", 694.01263, 752.22894),
	"l85": ("Light", 711.25806, 724.3502), "l86": ("Light", 732.47186, 681.7502), "l87": ("Light", 746.3747, 639.1205),
	"l90": ("Light", 216.79048, 338.71375), "l91": ("Light", 220.90727, 282.21362), "l92": ("Light", 228.60027, 223.76828),
	"l93": ("Light", 294.64154, 322.0406), "l94": ("Light", 309.42755, 255.37216), "l96": ("Light", 385.20966, 284.87082),
	"l97": ("Light", 408.05502, 232.65694), "light1": ("Light", 679.7187, 1730.874), "light2": ("Light", 174.2031, 1540.7472),
	"light3": ("Light", 699.46, 1541.1073), "light4": ("Light", 826.83484, 1229.9908), "light5": ("Light", 708.8263, 550.2767),
	"light6": ("Light", 476.0651, 424.7791), "light7": ("Light", 745.7682, 325.00446), "light8": ("Light", 186.09534, 713.1898),
	"light9": ("Light", 66.83356, 1044.4727), "light10": ("Light", 56.70022, 1283.7759),
	"light11": ("Light", 551.0973, 372.46124), "light12": ("Light", 206.37006, 1594.3495),
	"light13": ("Light", 193.8738, 1729.8347), "light14": ("Light", 120.54092, 1689.7155),
	"light15": ("Light", 666.863, 1595.4861), "light16": ("Light", 381.5901, 501.05066),
	"light17": ("Light", 753.0516, 1690.7548), "light18": ("Light", 844.466, 116.00086), "Plunger": ("Plunger", 901.0, 2121.2158),
	"Prim_Castle": ("Primitive", 648.4322, 261.40723), "Prim_Dome1": ("Primitive", 450.36926, 401.97092),
	"Prim_Dome2": ("Primitive", 197.87796, 738.7823), "Prim_Dome3": ("Primitive", 855.80054, 835.4347),
	"Prim_Dome4": ("Primitive", 757.6127, 1129.1964), "Prim_Dome5": ("Primitive", 261.80002, -2.112833),
	"Prim_Dome6": ("Primitive", 476.0, -2.112833), "Prim_Dome7": ("Primitive", 690.2, -2.112833),
	"bulbcover1": ("Primitive", 86.632, -1.172833), "bulbcover2": ("Primitive", 143.752, -1.172833),
	"bulbcover3": ("Primitive", 200.87201, -1.172833), "bulbcover4": ("Primitive", 334.62802, -1.172833),
	"bulbcover5": ("Primitive", 400.316, -1.172833), "bulbcover6": ("Primitive", 553.588, -1.172833),
	"bulbcover7": ("Primitive", 619.276, -1.172833), "bulbcover8": ("Primitive", 757.792, -1.172833),
	"bulbcover9": ("Primitive", 814.91205, -1.172833), "bulbcover10": ("Primitive", 872.03204, -1.172833),
	"sw17": ("Trigger", 782.78204, 389.7181), "sw32": ("Trigger", 900.47784, 1923.4214), "sw40": ("Trigger", 792.7421, 366.69223),
	"sw41": ("Trigger", 54.81555, 1646.5), "sw42": ("Trigger", 124.87805, 1554.3438), "sw43": ("Trigger", 746.14105, 1554.4688),
	"sw44": ("Trigger", 814.26605, 1555.1562), "sw46": ("Trigger", 137.25, 212.65625),
	"LeftSlingShot": ("Wall", 226.5003475, 1529.9654249999999), "RightSlingShot": ("Wall", 645.9381175, 1529.9654249999999),
	"sw30": ("Wall", 437.512715, 1846.9431),
}
# The object the script binds to each playfield switch.
SWITCH_OBJECTS = {
	10: ("Bumper1",), 11: ("Bumper3",), 12: ("Bumper2",), 13: ("LeftSlingShot",), 14: ("RightSlingShot",), 16: ("sw16a",), 17: ("sw17",), 20: ("sw20",),
	21: ("sw21", "sw21a"), 22: ("sw22",), 23: ("sw23",), 24: ("sw24",), 26: ("sw26a",), 27: ("sw27",), 30: ("sw30",), 32: ("sw32",), 33: ("Drain",),
	34: ("Slot3",), 36: ("sw36",), 40: ("sw40",), 41: ("sw41",), 42: ("sw42",), 43: ("sw43",), 44: ("sw44",), 46: ("sw46",),
}
SOLENOID_OBJECTS = {
	1: ("Bumper1",), 2: ("Bumper3",), 3: ("Bumper2",), 4: ("LeftSlingShot",), 5: ("RightSlingShot",), 6: ("sw30",), 7: ("sw30",), 8: ("ballsaver",), 9: ("Plunger",),
	10: ("sw16a",), 11: ("sw26a",), 12: ("sw36",), 17: ("Prim_Dome2",), 18: ("Prim_Dome4",), 19: ("F19",), 20: ("F20", "F20a"),
	21: ("BOTTOM_LEFT_HOLE",), 22: ("Prim_Dome5",), 23: ("Prim_Dome1", "Prim_Dome6"), 24: ("Prim_Dome3", "Prim_Dome7"), 25: ("Prim_Castle",), 28: ("Slot1",),
	29: ("Drain",),
}
SOLENOID_PROJECTED = {
	4: "the left kicking rubber it drives; the coil has no object of its own",
	5: "the right kicking rubber it drives; the coil has no object of its own",
	6: "the drop target it raises; the coil has no object of its own",
	7: "the drop target it drops; the coil has no object of its own",
	10: "the hole the script kicks the ball out of; the coil has no object of its own",
	11: "the hole the script kicks the ball out of; the coil has no object of its own",
	12: "the hole the script kicks the ball out of; the coil has no object of its own",
	25: "the castle its motor turns; the relay and the motor have no object of their own",
	28: "the front end of the trough, from which the script releases balls; the coil has no object of its own",
	29: "the outhole kicker the script receives drained balls on; the coil has no object of its own",
}
FLASHER_NOTES = {
	17: "the dome at the left ramp", 18: "the dome over the right upkicker", 19: "the one light the table gives it, under the left of the cave",
	20: "the two lights at the castle", 22: "the left dome on the back panel", 23: "the dome over the pop bumpers and the middle dome on the back panel",
	24: "the dome at the right edge and the right dome on the back panel",
}
# The one output that is not placed at a table object: a hole of the bare board, as read on the table's playfield picture.
BOTTOM_LEFT_HOLE = (0.0721, 0.6147)
# Playfield G.I.: the lights with a modelled bulb in the collection GI, and the ten bulb covers on the back panel, whose glow is the collection GIbulbs.
GI_BULBS = tuple(f"light{index}" for index in range(1, 19)) + tuple(f"bulbcover{index}" for index in range(1, 11))
# Objects on the back panel, which the table puts up to 2.2 units behind the playfield's rear edge.
BACK_PANEL = frozenset({"Prim_Dome5", "Prim_Dome6", "Prim_Dome7", *(f"bulbcover{index}" for index in range(1, 11))})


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
		raise RuntimeError(f"Super Mario Bros. retained extraction is missing: {extraction_root}")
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
		raise RuntimeError(f"Super Mario Bros. retained table has no {kind} {name}: {path}")
	item = load_json(path)[kind]
	if kind == "Wall":
		points = item["drag_points"]
		return (sum(point["x"] for point in points) / len(points), sum(point["y"] for point in points) / len(points))
	if kind in ("Primitive", "HitTarget"):
		return (item["position"]["x"], item["position"]["y"])
	return (item["center"]["x"], item["center"]["y"])


def verify_retained_table(source_root: Path) -> None:
	"""Re-derive every placement literal from the retained table; raise on any difference."""
	table = source_root / TABLE_RELATIVE_PATH
	if not table.is_file() or table.stat().st_size != TABLE_BYTES or _file_sha256(table) != TABLE_SHA256:
		raise RuntimeError(f"Super Mario Bros. retained table is missing or not the pinned one: {table}")
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file() or _file_sha256(manifest_path) != EXTRACTION_MANIFEST_SHA256:
		raise RuntimeError(f"Super Mario Bros. retained extraction manifest is missing or not the pinned one: {manifest_path}")
	extraction = source_root / EXTRACTION_RELATIVE_PATH
	manifest = load_json(manifest_path)
	if canonical_bytes(manifest) != canonical_bytes(build_extraction_manifest(extraction)):
		raise RuntimeError("Super Mario Bros. retained extraction does not match its manifest")
	if len(manifest["files"]) != EXTRACTION_FILE_COUNT or sum(item["size"] for item in manifest["files"]) != EXTRACTION_TOTAL_BYTES:
		raise RuntimeError("Super Mario Bros. retained extraction file count or byte total is not the pinned one")
	if _file_sha256(extraction / "script.vbs") != EMBEDDED_SCRIPT_SHA256:
		raise RuntimeError("Super Mario Bros. retained table's embedded script is not the pinned one")
	for name, (kind, x, y) in TABLE_POINTS.items():
		if _table_object_point(extraction, kind, name) != (x, y):
			raise RuntimeError(f"Super Mario Bros. table point {name} does not match the retained {kind}")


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
	"""Where a placement goes: the object's place, a back-panel object at the playfield's rear edge, or the measured hole."""
	if name == "BOTTOM_LEFT_HOLE":
		return BOTTOM_LEFT_HOLE
	_, x, y = TABLE_POINTS[name]
	return norm(x, 0.0 if name in BACK_PANEL else y)


def object_label(name: str) -> str:
	return f"{TABLE_POINTS[name][0]} {name}"


def located(identifier: str, role: str, names: tuple[str, ...]) -> dict[str, Any]:
	placements = []
	for index, name in enumerate(names, start=1):
		x, y = normalized(name)
		refs = (PHOTOGRAPH_SOURCE, VPX_EXTRACTION_SOURCE) if name == "BOTTOM_LEFT_HOLE" else TABLE_REFS
		placements.append({
			"id": f"{identifier}.{role}" + (f".{index}" if len(names) > 1 else ""), "role": role, "space": "playfield",
			"x": x, "y": y, "provenance": provenance(*refs, status="observed"),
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
			"revision": PINMAME_REVISION, "locator": "Pinned PinmameGetGames catalog records for smb and its clones smb1, smb2, smb3, smbv1 and smbv2",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/gts3games.c lines 9 (DMD = GTS3_dispDMD), 14 (FLIP4547 = FLIP_SWNO(45,47)), 21 (GTS3_dispDMD, one 32x128 "
				"CORE_DMD), 49-54 (INITGAME1: core_tGameData {GEN_GTS3, disptype, {flippers, 4, lamps, 0, sb, 0}} and "
				"GTS31_INPUT_PORTS_START) and 278-342 (the Super Mario Bros. #733 block: six INITGAME1 declarations, ROM sets and "
				"CORE_GAMEDEFNV/CORE_CLONEDEFNV on mGTS3DMDS); src/wpc/gts3.h line 35 GTS31_COMPORTS (coins 0-3 and Start 4, flag 0x4000: "
				"no Tournament or Front Door switch), lines 101 (GTS3_SOLSMOOTH 4) and 108-111 (GTS3_SWDIAG -8, GTS3_SWTILT -7, "
				"GTS3_SWSLAM -6, GTS3_SWPRIN -5); src/wpc/gts3.c xvia_0_a_r (the matrix returns read as ~core_getSwCol), dmd_u4_pb_r "
				"(test and tilt, not inverted), xvia_0_b_w (twelve-column lamp and switch strobe), line 467 (GTS3_interface_update calls "
				"core_updateSw with solenoid 32 as the flipper enable), lines 470-490 (SWITCH_UPDATE, which writes public 0-4 only with PinMAME's "
				"keyboard handling on), lines 493-500 (gts3_sw2m/gts3_m2sw), lines 665-672 (gts3dmd_init: nGI = 0, nLamps = 64 + lampCol * 8, "
				"outputs 26/31/32 typed as the A and T relays and Q game-on) and 731-735 (the smb block: outputs 13-24 typed as #89 'Playfield "
				"flashers', lamps 1-7 '7 Castle LEDs' and 81-87 '7 Billboard LEDs'); src/wpc/core.c core_updateSw (flipSwCol 15 for GEN_GTS3, the "
				"FLIP_SWNO copy and synthetic 45-48) and core_getAllSol; src/wpc/gen.h GEN_GTS3 0x0020000000000"
			),
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts3.json", "revision": "repository",
			"locator": "Gottlieb System 3 decimal switch and lamp numbering, cabinet test inputs -8 to -5, the cabinet port on 0-6, the 140-147 flipper column, solenoids 1-32 and synthetic 45-48, and the auxiliary-board lamps 120-127",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": IDENTITY_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=2435",
			"revision": "live page 2027-01-01", "sha256": IPDB_PAGE_SHA256, "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				"IPDB machine 2435 'Super Mario Bros.' (Premier Technology, trade name Gottlieb, April 25, 1992, model 733, Gottlieb System 3, 4,200 "
				"units), saved as rendered in a browser (retained as manuals/by-machine/gottlieb.super-mario-bros.1992/ipdb/ipdb-2435.html) with "
				f"two of its pictures of a machine's back panel, image-34.jpg (SHA-256 {IPDB_BACK_PANEL_SHA256[0]}) and image-36.jpg (SHA-256 "
				f"{IPDB_BACK_PANEL_SHA256[1]}). It lists the English manual and the ROMs as 'Availability limited by copyright' without a link; the manual cited here comes from elsewhere. The "
				"title, manufacturer, model number 733 (which the ROM's power-up screen prints as Premier Game #733) and the System 3 MPU match "
				"the machine being curated."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"excerpts": [
				_excerpt("excerpt.super-mario-bros.ipdb-page", "IPDB machine 2435 page, saved 2027-01-01", "ipdb-page.md", "manual", "curator, read from the retained HTML"),
			],
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH.relative_to(ROOT).as_posix()}",
			"revision": PINMAME_REVISION, "sha256": _file_sha256(RUNTIME_EVIDENCE_PATH),
			"locator": (
				"Pinned LibPinMAME runs of smb2, each from a new state directory holding only the factory-settings NVRAM: the Lamp "
				"Matrix, Relay & Solenoid and Switch Matrix self-tests, each step paired with the public address it drove or the host held "
				"and with the text the DMD showed, read glyph by glyph by tools/gts3_dmd_text.py, plus the Front Door Test, a probe of the "
				"unnamed switch columns, and six scripted games: general play, the three upkickers, the awards with the shield down and with it "
				"up, multiball and a tilt. Raw runs, DMD frames, NVRAM and the manifest are retained outside the repository."
			),
			"license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes, NVRAM and DMD frames remain external",
		},
		{
			"id": SCRIPT_SOURCE, "kind": "vpx_script",
			"uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{SCRIPT_REVISION}/{SCRIPT_FILENAME}",
			"revision": SCRIPT_REVISION, "original_filename": SCRIPT_FILENAME, "sha256": SCRIPT_SHA256, "known_working": True,
			"locator": (
				"Ninuzzu and Tom Tower's Super Mario Bros. VPX table script (script by edizzle and ninuzzu, sound changes by Thalamus) in the "
				"pinned known-working corpus, a 35,288-byte LF blob. Runtime authority: cGameName = \"smb3\", LoadVPM GTS3.VBS 3.26, the trough and "
				"the drop target, the key handlers, the switch writers, the solenoid callbacks and UpdateLamps. The retained table embeds the version "
				"without the sound changes; every controller binding is the same in both. Its header names another IPDB number (2579) and its "
				"splash line another year (1994) than IPDB gives this machine."
			),
			"license": "NOASSERTION", "attribution": "Ninuzzu, Tom Tower and edizzle; pinned copy in sverrewl/vpxtable_scripts", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.super-mario-bros.script-bindings", f"{SCRIPT_FILENAME}, controller bindings", "script-bindings.md", "manual", "curator, read from the pinned script"),
			],
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{_uri_path(TABLE_RELATIVE_PATH)}",
			"original_filename": TABLE_FILENAME, "sha256": TABLE_SHA256, "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				f"Ninuzzu and Tom Tower's Super Mario Bros. VPX table ({TABLE_BYTES:,} bytes), copied on 2027-01-01 from the contributor's "
				f"table collection. Its embedded script (SHA-256 {EMBEDDED_SCRIPT_SHA256}) binds every controller address as the pinned script "
				f"does. Exact playfield bounds are {TABLE_BOUNDS}; normalized coordinates are x/952 and y/2162. Geometry authority for "
				"script-bound table objects."
			),
			"license": "NOASSERTION", "attribution": "Ninuzzu and Tom Tower", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt(
					"excerpt.super-mario-bros.vpx-table-objects", "gameitems/*.json, placed objects and their bindings",
					"vpx-table-objects.md", "mixed", "curator, generated from the retained extraction",
				),
			],
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": MANUAL_URI, "original_filename": "Super Mario Bros Gottlieb 1992 Manual 1",
			"sha256": MANUAL_MANIFEST_SHA256, "acquired_at": "2027-01-01T22:43:00Z",
			"locator": (
				"Super Mario Bros., Game #733, instruction manual (Premier Technology, 1992): 82 page images of a scan, 852 x 1115 pixels each, with the addenda of May and July 1992. "
				f"The digest is that of the pages' manifest, retained as manuals/{MANUAL_DIRECTORY}/pages.manifest.json. Notes cite the printed page numbers; "
				"the excerpts also give the image number."
			),
			"license": "NOASSERTION", "attribution": "Premier Technology (Gottlieb)", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt(f"excerpt.super-mario-bros.manual-{filename[:-3]}", locator, filename, "manual", "curator, read from the page images")
				for filename, locator in (
					("switch-assignments.md", "printed page 65, switch list"),
					("lamp-and-solenoid-assignments.md", "printed page 66, lamp and solenoid lists"),
					("switch-matrix.md", "printed pages 50-51, diagram 28769"),
					("lamp-matrix.md", "printed pages 53-54"),
					("playboard-schematic.md", "printed pages 55-56, diagram 28770"),
					("cabinet-and-lightbox.md", "printed pages 59-62 and 73, diagrams 28766 and 28541"),
					("fuses-and-coils.md", "printed page 25 and the addenda"),
					("parts-list.md", "printed pages 67 and 68"),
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
				"tools/seeds/gottlieb/super-mario-bros-1992-drawing.json holds the marks used, and tools/gts3_manual.py fits them."
			),
			"license": "NOASSERTION", "attribution": "Readings of a Premier Technology (Gottlieb) drawing", "rights": "NOASSERTION",
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{_uri_path(EXTRACTION_MANIFEST_RELATIVE_PATH)}",
			"sha256": EXTRACTION_MANIFEST_SHA256, "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				f"Retained {VPXTOOL_VERSION} extraction of the table, {EXTRACTION_FILE_COUNT} files and {EXTRACTION_TOTAL_BYTES:,} bytes, with "
				"a full sorted path/size/SHA-256 manifest whose own SHA-256 is this record's sha256. A Wall is placed at the mean of its "
				"drag points, a HitTarget or Primitive at its stored position, every other object at its stored centre. images/SMB-pf.png is the "
				"table's playfield picture, 1804 x 4096 pixels over the whole playfield."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": PHOTOGRAPH_SOURCE, "kind": "human_review",
			"uri": f"external:pinmame-review-artifacts/{PHOTOGRAPH_DIRECTORY}/manifest.json", "sha256": PHOTOGRAPH_MANIFEST_SHA256,
			"acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				"Photographs from Pinside: four of a bare, unused main playfield from above (board-1.jpg to board-4.jpg, rear to front, from an "
				"owner's restoration topic), one underside of a complete machine, two of backbox lamp panels and three complete playfields. README.md "
				"beside them gives each page. tools/seeds/gottlieb/super-mario-bros-1992-photo-register.json holds the pixel reads of two readers, "
				"and tools/super_mario_bros_register.py measures the parts."
			),
			"license": "NOASSERTION", "attribution": "Pinside members", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.super-mario-bros.machine-photographs", "What the cited photographs show", "machine-photographs.md", "manual", "curator, read from the retained photographs"),
			],
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "original_filename": "gts3.vbs", "sha256": VPM_GTS3_SHA256,
			"locator": (
				"The VPinMAME script library the known-working script loads (LoadVPM \"01560000\", \"gts3.VBS\", 3.26), retained with core.vbs "
				f"(SHA-256 {VPM_CORE_SHA256}). GTS3.VBS defines swLRFlip = 141, swLLFlip = 143, swTilt = -7 and GameOnSolenoid = 32 and writes "
				"the flipper addresses from the flipper keys in vpmKeyDown/vpmKeyUp; core.vbs defines sLRFlipper = 46 and sLLFlipper = 48 "
				"and the vpmNudge TiltSwitch pulse."
			),
			"license": "NOASSERTION", "attribution": "VPinMAME / Visual Pinball script-library maintainers", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.super-mario-bros.vpm-script-library", "gts3.vbs lines 21-123 and core.vbs lines 1120-2865", "vpm-script-library.md", "manual", "curator, read from the library files"),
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
			"GTS3_SWTILT on the cabinet port, read through dmd_u4_pb_r on VIA U4 PB4 without inversion. The second pulse at 1 in one ball "
			"tilted the game: the ROM showed TILT, turned on the tilt and lightbox relays (31, 26), turned off the game-over relay (32) and "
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
		if address in SPARE_SWITCHES | UNNAMED_SWITCHES:
			if address in SPARE_SWITCHES:
				reason = MATRIX_TEST_NOTE.format(address=address, shown=shown(address), name="(SPARE)") + " The ROM scans the position and calls it spare"
			else:
				reason = (
					" The Switch Matrix Test has no name for it: with any address of 50-117 held at 1 it displayed none, while it went on naming "
					"switches 0-47 (runs switch-matrix, switch-matrix-rest)"
				)
			items.append(_device(
				identifier, f"Not Used (Matrix Position {address})", "switch", "pinmame.input.switch", address, "unused",
				core + (RUNTIME_SOURCE,),
				physical={"notes": f"Strobe {column}, return {row}.{reason}; the known-working script never writes it."},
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
				" The Switch Matrix Test was not asked about it: Start is one of the self-tests' own controls. GTS31_COMPORTS calls it START1, and "
				"GTS3.VBS writes it from the start key (swStartButtonX = 4)."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		if address == 5:
			notes += (
				" A button on the cabinet that launches the ball, there is no plunger to pull; lamp 80, SHOOTER BUTTON, is its lamp. GTS31_COMPORTS has no "
				"key for it and PinMAME's keyboard handling leaves it alone. Later System 3 games have the Tournament button at this address."
			)
		if address in (0, 1, 2, 3):
			notes += (
				f" GTS3.VBS names it swCoin{address + 1} = {address:02d}, and GTS31_COMPORTS rewrites it from a coin key only with PinMAME "
				"keyboard handling on. Whether a machine has this chute depends on the coin door it was built with, so the input is optional."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		if address in FLIP_SWNO:
			side, button = ("left", 143) if address == FLIP_SWNO[0] else ("right", 141)
			notes += (
				f" The driver declares FLIP_SWNO(45,47) with no FLIP_SOL, so core_updateSw copies the {side} flipper button from PinMAME's "
				f"flipper column (public {button}) into this switch on every update; it cannot be driven directly, because a host write here "
				f"is overwritten on the next update. Drive {button}. The known-working script also writes {address} from the flipper key "
				f"before it calls vpmKeyDown/vpmKeyUp, which writes {button}: a defect with no effect, since the copy overwrites it. Do not confuse "
				f"this input with the synthetic flipper output that has the same number."
			)
			refs += (SCRIPT_SOURCE, VPM_LIBRARY_SOURCE)
		if address in (10, 11, 12, 13, 14):
			notes += (
				" PinMAME smooths System 3 solenoids over four frames (GTS3_SOLSMOOTH), which can swallow a short coil pulse, so a pulse "
				"without a coil edge does not show that the ROM skipped it."
			)
		if address in (13, 14, 21):
			physical["quantity"] = 2
		if address in (13, 14):
			notes += " The ROM's (2) means two contacts behind the rubber, wired to one address. Where each sits is not known, so the one placement is the middle of the rubber's kicking wall."
		if address == 21:
			notes += " The ROM's (2) are two targets side by side on one address, and the table has both. The bare board has one long slot for the pair."
		if address == 17:
			notes += " It sees a ball on the ramp at the rear right, just before the top right rollover (40)."
		if address == 27:
			notes += (
				" The ball falls into the cave at the castle, passes this opto in a trough under the playfield and rolls to the right upkicker, where "
				"it closes 26; the script's objects sw27 and Subway show that way. The table has the switch at the hole, not at the opto."
			)
		if address == 30:
			notes += (
				" The switch belongs to one drop target between the flippers, the shield. The ROM calls it a rollover drop target because a ball rolls "
				"over it while it is down, which is where it rests: the script drops it at start, and the ROM trips it (7) with every ball."
			)
		if address == 33:
			notes += " The machine holds three balls: the power-up screen reads Install 3 Balls."
		if address in SWITCH_OBJECTS:
			names = SWITCH_OBJECTS[address]
			if address == 34:
				notes += " Projected onto the table's Kicker Slot3, the trough place whose ball the script reports here."
			else:
				notes += f" Placed at the retained table's {' and '.join(object_label(name) for name in names)}, which the script binds to this address."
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
				f"{base} This is the {side} cabinet flipper button as the ROM receives it. The driver declares FLIP_SWNO(45,47) with no "
				"FLIP_SOL, so with keyboard handling off (the LibPinMAME default) core_updateSw reads this bit as the host wrote it, copies "
				f"it into matrix switch {matrix[side]} on every update and fabricates the synthetic {pair} flipper outputs from it while the "
				f"game-over relay (32) is energized. Drive this address, not {matrix[side]}. In play a press raised {pair} (run gameplay). "
				f"{'In the self-tests it steps to the next item (runs lamp-matrix, solenoids).' if side == 'right' else 'In TEST MODE it opens the game adjustments (run nvram-init).'} "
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
				"locals.flipMask carries this end-of-stroke bit only when hw.flippers sets FLIP_EOS, and FLIP_SWNO(45,47) does not, so "
				"core_updateSw neither synthesizes it nor copies it anywhere: PinMAME models no end-of-stroke switch on this machine."
			)
		else:
			reason = (
				"core_updateSw copies only the two lower button bits into the matrix and the synthetic outputs; this upper-button bit would "
				"join locals.flipMask only if hw.flippers set the matching upper FLIP_SW bit, which FLIP_SWNO(45,47) does not. The third "
				"flipper, on the mini-playfield, moves with the left button in the known-working script."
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
		if address in SOLENOID_RUNTIME:
			notes += f" In the retained games it {SOLENOID_RUNTIME[address]}."
		if address in SOLENOID_CALLBACKS:
			notes += f" The known-working script binds SolCallback({address}) to {SOLENOID_CALLBACKS[address]}."
		if address in range(1, 6):
			notes += (
				" The CPU fires it from its switch: the ROM, not a separate special-solenoid circuit, closes the loop, so a consumer only "
				"drives the switch. The known-working script assigns no callback to it and kicks the ball with the table's own bumper and "
				"slingshot physics."
			)
		if address in FLASHER_SOLENOIDS:
			notes += " The ROM's name begins with #67, the flasher bulb"
			notes += ", and ends in (2), its number of bulbs" if address in FLASHER_PAIRS else ""
			notes += ", as the manual does too; PinMAME's smb block (gts3.c lines 731-735) models it as a #89 bulb."
		if address in BACKBOX_FLASHERS:
			notes += (
				" No name or table object puts it on the playfield. A photographed lamp panel from behind a machine's translite carries eight large bulbs, "
				"the four pairs of outputs 13-16."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 6:
			notes += " It raises the shield, so that no ball can drain between the flippers, while 7 drops it. It is fired again whenever the target is found down."
		if address == 19:
			notes += " The ROM counts two bulbs, the table has one light; the second has no place here, because the retained sources do not place it."
		if address == 21:
			notes += (
				" The table puts its light F21 beside the left upkicker, at (111, 1087) of its units. The underside of a real machine shows one large cylindrical "
				"socket, at the large hole in the left edge of the board, in front of the brick picture, and none at the table's place. Two readers' marks of the hole on a "
				f"photograph of the bare board agree with the table's playfield picture, where it lies at ({BOTTOM_LEFT_HOLE[0]}, {BOTTOM_LEFT_HOLE[1]}), so the output is placed there. That "
				"this socket belongs to this output rests on the ROM's name and on the one underside."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 25:
			notes += (
				" IPDB lists one toy, a revolving castle, and the script turns the castle with this output. A photographed underside "
				"shows a motor below the castle."
			)
			refs += (IDENTITY_SOURCE, PHOTOGRAPH_SOURCE)
		if address == 26:
			notes += (
				" PinMAME's System 3 init types it as the 'A' relay: lightbox insert (backbox) illumination. The script switches the playfield lights with it, as with 31: "
				"a simplification of a table without a backbox."
			)
		if address == 27:
			notes += " An optional cabinet accessory output: the known-working script assigns no callback to it and no game run fired it."
		if address == 30:
			notes += " No game run fired it."
		if address == 31:
			notes += (
				" PinMAME's System 3 init types it as the 'T' relay, general illumination. The ROM calls it the tilt relay: it switches the "
				"playfield G.I. off when energized, which the known-working script reproduces. Placements 1-18 are the lights with a modelled bulb, "
				"light1-light18, of the collection the script switches with this relay. Placements 19-28 are the ten bulb covers of the back panel, from left to right, whose "
				"glow the script switches with them; photographs of a machine show a row of bulbs there. The table puts them 1.2 units behind the playfield's "
				"rear edge, and they are placed on it."
			)
			refs += (VPX_TABLE_SOURCE, VPX_EXTRACTION_SOURCE, IDENTITY_SOURCE)
		if address == 32:
			notes += (
				" PinMAME's System 3 init types it as the 'Q' relay, game on, and passes its state to core_updateSw as the flipper enable: the "
				"synthetic flipper outputs 45-48 follow the buttons only while it is on. GTS3.VBS names it GameOnSolenoid = 32."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		kind = "flasher" if address in FLASHER_SOLENOIDS else SOLENOID_KIND.get(address, "coil")
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {}
		if address in FLASHER_PAIRS:
			physical["quantity"] = 2
		if address in BACKBOX_FLASHERS or address in CABINET_SOLENOIDS:
			physical["location"] = CABINET_SOLENOIDS.get(address, "backbox")
			extra["spatial"] = not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE)
		elif address == 31:
			physical["location"] = "relay in the cabinet or backbox; the placements are the playfield G.I. it switches"
			extra["spatial"] = located(identifier, "emitter", GI_BULBS)
		else:
			names = SOLENOID_OBJECTS[address]
			if address in FLASHER_NOTES:
				notes += f" Placed at {FLASHER_NOTES[address]} ({', '.join(object_label(name) for name in names)})."
			elif address in SOLENOID_PROJECTED:
				notes += f" Projected onto {SOLENOID_PROJECTED[address]} ({object_label(names[0])})."
			elif address != 21:
				notes += f" Placed at the retained table's {object_label(names[0])}."
			if address in (22, 23, 24):
				notes += " The table puts the back panel's dome 2.1 units behind the playfield's rear edge, and it is placed on that edge."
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
				"relay 32 is energized, and core_getAllSol publishes the power and hold outputs of a pair together. Super Mario Bros.'s flippers are "
				"cabinet-wired (FLIP_SWNO(45,47), no FLIP_SOL), so no CPU driver stands behind it. A press in play raised the pair (run "
				"gameplay); after a tilt, with 32 off, a press raised nothing here (run tilt). core.vbs names the "
				f"hold output s{'LR' if button == 141 else 'LL'}Flipper = {46 if button == 141 else 48}, from which the known-working script turns "
				f"its {'right flipper' if button == 141 else 'left flipper and the third flipper on the mini-playfield together'}."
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
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {}
		if address == 80 or address in ISLAND_LAMPS:
			if address == 80:
				notes += " The lamp in the cabinet's shooter button (5)."
				physical["location"] = "cabinet"
			else:
				notes += (
					f" One of the two lamps of island {name[7]} behind the backbox translite; the game has seven worlds, each with a castle to destroy. The ROM does not say what #1 and #2 of an "
					"island stand for, and the runs that were made do not settle it."
				)
				physical["location"] = "backbox"
				refs += (PHOTOGRAPH_SOURCE,)
			notes += " The known-working script binds no object to it."
			extra["spatial"] = not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE)
			items.append(_device(identifier, LAMP_LABELS[address], "lamp", "pinmame.output.lamp", address, "used", refs, physical={**physical, "notes": notes}, **extra))
			continue
		obj = LAMP_OBJECTS.get(address, f"l{address}")
		extra_refs: tuple[str, ...] = ()
		if address in (45, 46, 47):
			notes += f" The known-working script's UpdateLamps binds three lights at the bumper to it, l{address}, l{address}a and l{address}b."
		else:
			notes += f" The known-working script's UpdateLamps binds its light {obj} to it."
		if address in CASTLE_LEDS:
			notes += " PinMAME's smb block types it as a strobed LED, one of '7 Castle LEDs' (gts3.c line 733). The table has the seven in a row on the apron, and a photographed apron has them over a strip that reads 1 2 3 4 5 6 7 CASTLES COMPLETED."
			extra_refs = (PHOTOGRAPH_SOURCE,)
		if address in BILLBOARD_LEDS:
			notes += " PinMAME's smb block types it as a strobed LED, one of '7 Billboard LEDs' (gts3.c line 734). They stand on a billboard above the board, which the table models; photographs show them beside the names of the awards that the right upkicker gives."
			extra_refs = (PHOTOGRAPH_SOURCE,)
		if address in UPPER_LAMPS:
			notes += " It is on the elevated mini-playfield at the rear left."
		if address in (26, 93, 76, 97):
			notes += " The four numbered shots are 1 (lamp 26), 2 (93), 3 (76) and 4 (97); together they light multiball (23)."
		notes += f" Placed at the retained table's {object_label(obj)}."
		extra["spatial"] = located(identifier, "emitter", (obj,))
		refs += TABLE_REFS + extra_refs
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
			"mechanism.trough", "Outhole, trough, ball release and shooter", "kicker", [29, 28, 9], [33, 34, 32, 5],
			"The machine holds three balls (the power-up screen reads Install 3 Balls). A drained ball lands on the OUTHOLE switch (33) and the OUTHOLE coil "
			"(29) kicks it into the trough; the ROM does so whenever 33 is closed, in attract mode too. The one TROUGH switch (34) is closed while all three balls "
			"lie in the trough. At Start the ROM dropped the shield (7), turned on 32 and fired BALL RELEASE (28), which feeds the lead ball into the "
			"shooter lane and opens 34. The ball closes the SHOOTER LANE ROLLOVER (32), and the player launches it with the SHOOTER BUTTON (5), which fires the SHOOTER coil "
			"(9). As the second ball of multiball closed 32 the ROM fired 9 without the button (runs gameplay, multiball).",
			*m,
		),
		mechanism(
			"mechanism.shield", "Shield, a drop target between the flippers", "drop_target_bank", [6, 7], [30],
			"One drop target stands between the flippers and, when it is up, closes the drain. It rests down, and then its switch (30) is closed. SHIELD TRIP (7) "
			"drops it, at the start of every ball, and SHIELD RESET (6) raises it. The ROM raises it for the Invincible award: with the host holding 30 at 1 it "
			"pulsed 6 about every 0.4 s while the award ran, as if each pulse had failed, and 7 once at its end (run awards); with 30 at 0, the target up, it "
			"left 6 alone (run shield). A recreation must open 30 on 6 and close it on 7 and when a ball knocks the target down. In the table a ball can "
			"hit the target down, and the ROM then raises it again. The manual calls it a target bank of one position (MA-1504) with a RESET and a TRIP coil, and says that it is raised as well when the player becomes Super Mario and that "
			"knocking it down ends that.",
			*m, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.right-upkicker", "Right upkicker and Mario's Cave", "kicker", [11], [26, 27],
			"The hole at the right collects the lit award: a ball in it closes RIGHT UPKICKER (26), the ROM shows and grants what the '?' lamp (35) and the billboard "
			"LEDs (81-87) offer, and then fires 11, again and again until 26 opens. A ball that enters the cave at the castle passes the LOWER TROUGH opto (27), "
			"which flashes the castle flashers (20), and rolls under the playfield to the same upkicker. In multiball 27 is the jackpot shot: the ROM showed JACKPOT, "
			"darkened the lightbox with 26 for about 5.6 s, flashed 13-17, 20 and 22-24 and raised the next jackpot from 5,000,000 to 10,000,000 (runs gameplay, multiball).",
			*m,
		),
		mechanism(
			"mechanism.left-upkicker", "Left upkicker and the multiball lock", "kicker", [10], [16],
			"The hole at the left. A ball in it closes LEFT UPKICKER (16), and the ROM fires 10 until it opens, flashing 21. In the run upkickers, about half a second after 16 "
			"had closed, it switched the playfield lights off with 31 for 0.13 s and the lightbox with 26 for 5 s, and it fired 10 about 1 s after that. With multiball lit (lamp 23, after the four numbered shots) the ROM keeps the ball there, turns the castle "
			"(25), releases a second ball with 28, shoots it with 9 and then kicks the first one out: two-ball multiball (run multiball). By the manual a player who is Super Mario gets three balls.",
			*m, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.upper-upkicker", "Upper upkicker and the mini-playfield", "kicker", [12], [36, 24, 46],
			"The elevated mini-playfield at the rear left (IPDB: 'Elevated mini-playfield') has a flipper of its own, a spot target (24), a rollover (46), eight lamps "
			"(90-97) and the UPPER UPKICKER (36). The ROM fires 12 until 36 opens, flashing 22, and then flashes 17, 21 and 23 (runs gameplay, upkickers). In the table "
			"the kicker throws the ball up from the mini-playfield.",
			*m, IDENTITY_SOURCE,
		),
		mechanism(
			"mechanism.castle", "Revolving castle", "toy", [25], [],
			"A castle at the rear right that a motor for 50 V AC and 37.5 RPM turns (IPDB: 'Revolving Castle'). The ROM switches the motor with MOTOR RELAY (25): "
			"on while an award was collected, once for 2.4 s and twice until the run ended more than two minutes later, on as multiball began, until that run ended, "
			"and on for half a second in the ball search (runs awards, shield, multiball, gameplay). No switch reports its position, so it stops wherever it is. "
			"In the table it turns while the output is on and runs down slowly afterwards.",
			*m, IDENTITY_SOURCE, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.kicksave", "Kicksave in the left outlane", "kicker", [8], [41],
			"The LEFT OUTLANE ROLLOVER (41) makes the ROM fire KICKSAVE (8) while the kicksave lamp (40) is lit, which throws the ball back up the outlane; 21 flashes with "
			"it (run gameplay). The kicksave (MA-1413) is a plunger in line with its coil, and by the manual it works all the time while the player is invincible. In the table the kicker lies about 25 units in front of the rollover and is armed only while 8 is on.",
			*m, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.cpu-fired-coils", "Pop bumpers and kicking rubbers", "other", [1, 2, 3, 4, 5], [10, 11, 12, 13, 14],
			"Three pop bumpers (switches 10, 11 and 12, coils 1, 2 and 3, lamps 45, 46 and 47) and the two slingshots over the flippers (switches 13 and 14, two contacts each, coils 4 and 5). "
			"System 3 has no special-solenoid circuit: the CPU reads each switch and fires its coil (run gameplay), so a consumer drives only the switch. The script "
			"assigns no callbacks to these coils and kicks with its own physics.",
			*m,
		),
		mechanism(
			"mechanism.flippers", "Three flippers, cabinet-wired", "other", [32], [45, 47],
			"Three flippers (IPDB): two at the front and a third on the mini-playfield. The cabinet buttons fire them while the GAME OVER RELAY (Q, 32) is energized, so no CPU "
			"driver appears for them in the solenoid test; PinMAME fabricates 45-48 from the buttons at 141 and 143 while 32 is on. The script moves the third flipper "
			"with the left one, and the manual gives the left button two contacts, one for each flipper on that side. Each coil has a winding for power and one for hold, and a contact at the end of the stroke between them. The ROM reads the buttons at matrix switches 45 and 47, which core_updateSw copies from 143 and 141.",
			*m, VPM_LIBRARY_SOURCE, IDENTITY_SOURCE, MANUAL_SOURCE,
		),
		mechanism(
			"mechanism.relays-and-cabinet", "Relays, knocker and coin meter", "other", [26, 31, 30, 27], [],
			"The LIGHTBOX RELAY (A, 26) switches the backbox lightbox illumination and the TILT RELAY (T, 31) the playfield G.I., which goes out "
			"while it is energized (PinMAME's System 3 init types them as the A and T relays). Besides a tilt, the ROM uses them for light effects: 26 at the jackpot, and one or both "
			"while a ball waits in the left upkicker and while some awards are collected (runs multiball, upkickers, awards, shield). KNOCKER (30) is in the cabinet, and TICKET/COIN METER (27) drives an optional ticket dispenser or coin meter.",
			*m,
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
	seed = super_mario_bros_register.load()
	if seed["machine_id"] != MACHINE_ID:
		raise RuntimeError("the Super Mario Bros. photograph seed does not belong to this machine")
	return seed, super_mario_bros_register.measure(seed, normalized_points())


def apply_photographs(definition: dict[str, Any], result: dict[str, Any]) -> None:
	"""Validate every placement the bare board confirms. The coordinates stay the table's."""
	points = normalized_points()
	located_items = {
		item["id"]: (device, item) for collection in ("inputs", "outputs") for device in definition[collection]
		for item in (device.get("spatial") or {}).get("placements", [])
	}
	places = super_mario_bros_register.places(result)
	missing = sorted(set(places) - set(located_items))
	if missing:
		raise RuntimeError(f"Super Mario Bros. photographs name unknown placements: {missing}")
	for name, place in places.items():
		device, item = located_items[name]
		(compared,) = [check["object"] for check in place["checks"] if "object" in check]
		if (item["x"], item["y"]) != points[compared]:
			raise RuntimeError(f"Super Mario Bros. placement {name} is not at the object it was compared with")
		item["provenance"]["status"] = "validated"
		item["provenance"]["source_refs"].append(PHOTOGRAPH_SOURCE)
		if PHOTOGRAPH_SOURCE not in device["provenance"]["source_refs"]:
			device["provenance"]["source_refs"].append(PHOTOGRAPH_SOURCE)
		if all(other["provenance"]["status"] == "validated" for other in device["spatial"]["placements"]):
			device["spatial"]["status"] = "validated"
		subject = f"Placement {name.rsplit('.', 1)[1]} is confirmed" if len(device["spatial"]["placements"]) > 1 else "The position is confirmed"
		if "acts_on" in place:
			subject += f" as that of {place['acts_on']}, the part it acts on"
		offsets = [check["offset"] for check in place["checks"] if "page" in check]
		table_offset = max(check["offset"] for check in place["checks"] if "object" in check)
		device["physical"]["notes"] += (
			f" {subject}: a bare, unused playfield has its {place['opening']} there. Two readers' marks on its photographs lie within {max(offsets):.4f} of the same opening on "
			f"the table's playfield picture, and the table's object within {table_offset:.4f}."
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
			"id": MACHINE_ID, "name": "Super Mario Bros.", "manufacturer": "Gottlieb", "year": 1992, "kind": "physical_pinball",
			"model_number": "733", "ipdb_id": 2435, "opdb_id": "GRBzQ-MLO1j",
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
			raise RuntimeError(f"Super Mario Bros. device {field}s are not unique: {repeated}")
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
	"The mini-playfield: spot target 24, of which the drawing shows the bracket only, and rollover 46, whose slot the drawing has .045 to the left of the table's trigger. Photographs of complete machines from above, fitted as cameras, or a "
	"bare upper board would settle them.",
	"The LEDs 81-87 on the billboard: the drawing has them .011 to .021 off the table's, each nearer to a neighbour's place on it. The billboard stands above the board, so either can be right; two photographs from different sides would settle it.",
	"Flashers 19 and 20 in the cave and the castle, which no drawing shows; the manual and the ROM count two bulbs for each, and the table has one for 19. Flasher 21 is placed at the board's large hole, whose socket one underside shows; "
	"a second machine's underside would settle it. Flasher 22 and the second bulbs of 23 and 24 are on the lightstrip along the rear edge, which photographs show only at an angle.",
	"Playfield G.I., emitters 1, 11, 13, 14 and 16-28 of the tilt relay (31). At 1 and 13 the hole on the photographs lies about .013 from the one on the table's "
	"picture, without an explanation. At 18 the board has a hole as large as a flasher's. The readers found no hole that belongs to 11 and 16, and 14 and 17 lie in openings of the "
	"flipper area. 19-28 are on the lightstrip. The manual counts 15 lamps on the playboard, one on the upper playboard and ten on the lightstrip, while the table has eighteen and ten.",
	"The kicking rubbers' switches (13, 14): each has two contacts and the table one wall. Top spot target 21: the bare board has one slot for the pair of targets and the table two objects.",
	"Top ramp opto 17, whose number the manual prints on both sides of the castle, and lower trough opto 27 under the playfield, which the table puts at the cave's hole.",
	"Outhole and trough (33, 34, 28, 29), the shooter (9) and the kicksave (8): the table has virtual objects or the moved part, and the drawing shows none of the coils. "
	"Two undersides with their parts legible would settle them; one was found.",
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
		"photograph_check": {"source_refs": [PHOTOGRAPH_SOURCE], **super_mario_bros_register.report(measured()[1])},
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
			[{"group": "pinmame.input.switch", "address": 34, "reason": "Projected onto Kicker Slot3, the trough place whose ball the script reports here."}]
			+ [{"group": "pinmame.output.solenoid", "address": address, "reason": f"Projected onto {reason}."} for address, reason in sorted(SOLENOID_PROJECTED.items())]
		),
		"rear_edge_objects": sorted(BACK_PANEL),
		"excluded_object_classes": [
			"l45, l45b, l46, l46b, l47 and l47b, further lights of the three pop bumper lamps",
			"Lights F13-F16 and their sprites: the table shows the backbox flashers on the playfield",
			"Lights and sprites F17-F24 beside the domes and F20b, which draw the glow of the placed flashers, and F21, which stands where a real machine has no socket",
			"Flasher1-Flasher10, the glow of the back panel's ten bulb covers, and l81a-l81a5; a sprite is a render helper, not a socket",
			"Kickers sw16, sw26 and Subway's ramps, which only catch and lead the ball",
		],
		"unresolved": sorted(unresolved),
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	check = report["photograph_check"]
	lines = [
		"# Super Mario Bros. (Gottlieb, 1992) spatial review",
		"",
		f"Status: {report['status']}. The machine record stays `partial` at `machines/partial/gottlieb/super-mario-bros-1992.json`; its spatial "
		f"dimension stays open because of the {len(report['blockers'])} blockers below.",
		"",
		f"The geometry source is the retained `{TABLE_FILENAME}`, SHA-256 `{TABLE_SHA256}`. Its embedded script (SHA-256 "
		f"`{EMBEDDED_SCRIPT_SHA256}`) binds every controller address as the pinned known-working script does. Bounds are `{TABLE_BOUNDS}`; "
		"every coordinate is x/952 and y/2162, rounded to at most six places. "
		"`evidence/excerpts/gottlieb.super-mario-bros.1992/vpx-table-objects.md` lists each placed object and its coordinate, and the curator's "
		"`verify_retained_table` re-derives every coordinate from the retained extraction.",
		"",
		"## Evidence decisions",
		"",
		"- Every published coordinate is that of the table object the script binds to the address, with two exceptions. The three domes and the ten bulb covers on the back "
		"panel, which the table puts 1.2 to 2.1 units behind the playfield's rear edge, are placed on that edge. Flasher 21 is placed at a hole of the bare board instead of the "
		"table's light, .12 away, because a machine's underside shows the large socket there.",
		"- Coils and the trough switch, which have no object of their own, are documented projections onto their mechanism's object.",
		f"- {len(check['measured']) + len(check['follow_a_measured_part'])} placements are validated by `tools/super_mario_bros_register.py`. Four photographs show a bare, unused "
		"main playfield from above, rear to front. Each is fitted to the table's playfield picture by the inserts, holes and slots that both show and by patches of printed "
		f"artwork matched between them. Two readers marked every photograph without table data. A placement counts if both pictures have its opening, every mark and the table's object lie within {check['limit']} "
		"normalized of it, and the controls of at least one photograph enclose it. A control closer than .02 to the placement takes no part in its check.",
		"- The bare board shows where an opening is, not which lamp or switch belongs to it. For lamps that comes from the printed insert, the ROM's names and the script; "
		"the eleven G.I. holes carry no print, and their device is the one relay that switches them all.",
		"- One control, the large hole in the upper right red area, was dropped from two photographs, where it missed the fit by .013. The marks of the G.I. "
		"holes at emitters 1 and 13 miss the picture's by as much, so these two stay observed.",
		"- All four photographs show one board. So no position outside their controls is accepted.",
		f"- {len(report['drawing_check']['placements'])} more placements are validated on the manual's plain playfield drawing, as the section below says.",
		"",
		"## Measured on the bare board",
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
			raise RuntimeError(f"refusing to replace the author-ready Super Mario Bros. definition with a {STATUS} one: {stale}")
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
		raise RuntimeError(f"Super Mario Bros. is recorded {STATUS} but a stale artifact exists at {STALE_DEFINITION_PATH}")
	definition = build()
	expected = canonical_bytes(definition)
	if not definition_path.is_file() or definition_path.read_bytes() != expected:
		raise RuntimeError(f"Super Mario Bros. definition drifted from its deterministic curator: {definition_path}")
	if not seed_path.is_file() or seed_path.read_bytes() != expected:
		raise RuntimeError(f"Super Mario Bros. seed is not byte-identical to the definition: {seed_path}")
	report = build_spatial_report(definition)
	report_path = root / SPATIAL_REPORT_PATH.relative_to(ROOT)
	markdown_path = root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT)
	if not report_path.is_file() or report_path.read_bytes() != canonical_bytes(report):
		raise RuntimeError(f"Super Mario Bros. spatial report drifted from its deterministic curator: {report_path}")
	if not markdown_path.is_file() or markdown_path.read_text(encoding="utf-8") != render_spatial_report(report):
		raise RuntimeError(f"Super Mario Bros. spatial review drifted from its deterministic curator: {markdown_path}")
	print("Super Mario Bros. definition, seed, and spatial report match the deterministic curator.")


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
