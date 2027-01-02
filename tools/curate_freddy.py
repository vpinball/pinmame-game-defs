"""Curate the physical Gottlieb Freddy: A Nightmare on Elm Street (1994) machine definition.

The builder is side-effect free and deterministic: every reviewed label is a literal here, so regeneration reproduces
the canonical definition, its pinned seed and the spatial report byte for byte without reading the external evidence
roots. ``--check`` refuses drift, and ``--regenerate`` is the only path that writes them.

Freddy is a Gottlieb System 3 DMD machine (``GEN_GTS3``, ``mGTS3DMDS``). Its two drivers are both declared
``INITGAME2(..., DMD, FLIP8182, 4, SNDBRD_GTS3, 4)``: the cabinet port flagged ``0x8000`` (coins 0-3, Start 4, Tournament 5 and
Front Door 6), cabinet-wired flippers copied into matrix switches 81 and 82 from PinMAME's flipper column (public 143 and 141), and
``hw.lampCol = 4``, so there is no auxiliary lamp column. No service manual is retained: IPDB lists it without hosting it, and only its
playfield parts page was found. The ROM's own service tests name every switch, lamp and solenoid, and a harness run of each pairs the name
with the public address it drives or reads (``evidence/runtime/gts3/freddy-freddy-service-tests.json``).

Playfield positions are those of the retained VPX table, whose embedded script binds every controller address as the pinned
script does; ``verify_retained_table`` re-derives each literal from the retained extraction. ``tools/freddy_register.py`` compares them
with a scan of a real bare playfield and with photographs of real machines, and ``apply_photographs`` validates the ones these confirm. The
rest stay ``observed``.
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

import freddy_register


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.freddy-a-nightmare-on-elm-street.1994"
PARTIAL_PATH = ROOT / "machines/partial/gottlieb/freddy-a-nightmare-on-elm-street-1994.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/gottlieb/freddy-a-nightmare-on-elm-street-1994.json"
STATUS = "partial"
DEFINITION_PATH = AUTHOR_READY_PATH if STATUS == "author_ready" else PARTIAL_PATH
STALE_DEFINITION_PATH = PARTIAL_PATH if STATUS == "author_ready" else AUTHOR_READY_PATH
SEED_PATH = ROOT / "tools/seeds/gottlieb/freddy-a-nightmare-on-elm-street-1994.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/gottlieb/freddy-a-nightmare-on-elm-street-1994.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/gottlieb/freddy-a-nightmare-on-elm-street-1994.md"
KNOWLEDGE_PATH = "knowledge/gottlieb/freddy-a-nightmare-on-elm-street-1994.md"
EXCERPT_DIRECTORY = ROOT / "evidence/excerpts" / MACHINE_ID
RUNTIME_EVIDENCE_PATH = ROOT / "evidence/runtime/gts3/freddy-freddy-service-tests.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-gts3"
IDENTITY_SOURCE = "identity.gottlieb.freddy-a-nightmare-on-elm-street.1994"
RULES_SOURCE = "rulesheet.freddy-a-nightmare-on-elm-street"
RUNTIME_SOURCE = "runtime.freddy.freddy-service-tests"
SCRIPT_SOURCE = "vpx-script.freddy-jpj-1-1b"
VPM_LIBRARY_SOURCE = "vpm-script-library.gts3-vbs"
VPM_LIBRARY_URI = "external:pinmame-review-artifacts/vpm-script-libs/gts3.vbs"
VPM_GTS3_SHA256 = "66c329fa86e97d2f10a8036a9a6527be6a67ce59bb3591962aa1c8a9da101314"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"

SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
SCRIPT_FILENAME = "Freddy A Nightmare On Elm Street (Gottlieb 1994) 1.1b JPJ - Team PP - Hauntfreaks Mod.vbs"
SCRIPT_SHA256 = "2d30cc6b87238f77724c3db45c28e3a1c2ad517822a34d0a3bbcd568e5cb19bf"
IPDB_PAGE_SHA256 = "9a4ad842b1d9636c8d5d61e2a6eab93a2cf7bfb464d5a236843203705d79bce4"
RULE_SHEET_SHA256 = "96a4717c771c490365a0ad9dcaa188781012b5dda4cd2e43a18bbf3f20f75dc9"

# The retained table, under the working root's vpx-sources.
VPX_TABLE_SOURCE = "vpx-table.freddy-jpj-1-1b"
VPX_EXTRACTION_SOURCE = "vpx-extraction.freddy-jpj-1-1b"
VPX_DIRECTORY = Path("gottlieb/freddy-a-nightmare-on-elm-street-1994/tables-archive")
TABLE_FILENAME = "Freddy A Nightmare On Elm Street (Gottlieb 1994).vpx"
TABLE_RELATIVE_PATH = VPX_DIRECTORY / "source" / TABLE_FILENAME
TABLE_SHA256 = "eaf62e3c2851acb110918dfc17ca08d077abed74da0a86771d56136c50d38fb4"
TABLE_BYTES = 99577856
# The embedded script as vpxtool extracts it.
EMBEDDED_SCRIPT_SHA256 = "959095225bb5aaeb5a75c0d12d638147ea30fe25e59e5ba220113b9d395c5eaf"
EXTRACTION_RELATIVE_PATH = VPX_DIRECTORY / "extracted-vpxtool"
EXTRACTION_MANIFEST_RELATIVE_PATH = VPX_DIRECTORY / "extracted-vpxtool.manifest.json"
EXTRACTION_FILE_COUNT = 1032
EXTRACTION_TOTAL_BYTES = 115394336
# SHA-256 of the canonical manifest bytes, so a changed extraction with a refreshed manifest is refused.
EXTRACTION_MANIFEST_SHA256 = "431627f6367a823e92234bf949cc2e0ff966af844a6f99d5dac8ef5253b064e6"
VPXTOOL_VERSION = "vpxtool git:v0.33.3"

# A playfield scan and photographs of real machines and parts, retained under the review-artifacts root with their pages and digests.
PHOTOGRAPH_DIRECTORY = "gottlieb.freddy-a-nightmare-on-elm-street.1994/machine-photographs-2027-01-01"
PHOTOGRAPH_MANIFEST_SHA256 = "90a7a8a1479c4c2c578c1778231276f9f3ae4d76b26f886f87019d73dda1699e"
PHOTOGRAPH_SOURCE = "photographs.freddy-a-nightmare-on-elm-street.2027-01-01"

PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2150.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2150"

# (left, right) in the driver's own FLIP_SWNO macro order (FLIP8182).
FLIP_SWNO = (81, 82)

DRIVER_IDS = ("freddy", "freddy4")
DRIVER_COMPATIBILITY = {
	"freddy": (
		"identical",
		"Root driver, revision 3 of the program ROM (gprom.bin, CRC f0a6f3e6), declared INITGAME2(freddy, DMD, FLIP8182, 4, SNDBRD_GTS3, 4) in pinned "
		"src/wpc/gts3games.c lines 559-567. Its power-up screen reads Freddy / (Install 4 Balls) / Game #744/3, ID #000000 / GPROM "
		"CHECKSUM-AA3C; 744 is IPDB's model number for the machine. Every game run here was made with it, and the known-working "
		"script loads it (cGameName = \"freddy\").",
	),
	"freddy4": (
		"compatible",
		"Revision 4 of the program ROM (gprom4.bin, CRC cd8b46ea) with the same display and sound ROMs and the same declaration "
		"(gts3games.c lines 569-577). Its memory test ends in GPROM CHECKSUM-CC76. Run here through its Lamp Matrix, Relay & Solenoid and "
		"Switch Matrix tests: every address has the same name as in freddy. Its rules were not compared.",
	),
}

# --- Switches. Public addresses are Gottlieb's own decimal numbers (gts3_sw2m): tens digit strobe, units digit return.
# ROM_SWITCH_NAMES is the name the Switch Matrix Test (self-test 5) displays while the host holds the address at 1; every other
# address but Start (4) reads (NOT USED).
MATRIX_ADDRESSES = tuple(column * 10 + row for column in range(12) for row in range(8))
ROM_SWITCH_NAMES = {address: "(NOT USED)" for address in MATRIX_ADDRESSES if address != 4} | {
	0: "COIN CHUTE #1 -LEFT", 1: "COIN CHUTE #2 -RIGHT", 2: "COIN CHUTE #3 -CENTER", 3: "COIN CHUTE #4", 5: "TOURNAMENT",
	6: "FRONT DOOR (SERVICE)", 7: "CLAW SAVE BUTTON", 10: "TOP POP BUMPER", 11: "BOTTOM POP BUMPER", 12: "LEFT KICKING RUBBER",
	13: "RIGHT KICKING RUBBER", 14: "LEFT KICKING TARGET", 15: "RIGHT KICKING TARGET", 16: "BULLSEYE (INNER)", 17: "DROP TARGET 1",
	20: "BOTTOM LEFT UPKICKER", 21: "TOP LEFT UPKICKER", 22: "TROUGH", 23: "OUTHOLE", 24: "MOTOR (BOILER CLOSED)",
	25: "SHOOTER LANE ROLLOVER", 26: "BULLSEYE (OUTER)", 27: "DROP TARGET 2", 34: "MOTOR (BOILER OPEN)", 37: "DROP TARGET 3",
	80: "HEAD UPKICKER (OPTO)", 81: "LEFT FLIPPER", 82: "RIGHT FLIPPER", 90: "TOP LEFT LANE (OPTO)", 92: "LEFT RETURN ROLLOVER",
	93: "RIGHT RETURN ROLLOVER", 94: "BOTTOM LEFT TARGET", 95: "TOP CENTER TARGET", 96: "SOUL TARGET 1", 97: "SOUL TARGET 3",
	100: "BOILER TROUGH (OPTO)", 102: "LEFT OUTLANE", 103: "RIGHT OUTLANE", 104: "TOP LEFT TARGET", 105: "TOP RIGHT TARGET",
	106: "SOUL TARGET 2", 107: "SOUL TARGET 4", 110: "BOILER DOOR (OPTO)",
}
SPARE_SWITCHES = frozenset(address for address, name in ROM_SWITCH_NAMES.items() if name == "(NOT USED)")
SWITCH_LABELS = {
	0: "Coin Chute #1 (Left)", 1: "Coin Chute #2 (Right)", 2: "Coin Chute #3 (Center)", 3: "Coin Chute #4",
	4: "Credit Button (Start)", 5: "Tournament Button", 6: "Front Door (Service)", 7: "Claw Save Button", 10: "Top Pop Bumper",
	11: "Bottom Pop Bumper", 12: "Left Kicking Rubber", 13: "Right Kicking Rubber", 14: "Left Kicking Target", 15: "Right Kicking Target",
	16: "Bullseye Target (Inner)", 17: "Drop Target #1 (Left)", 20: "Bottom Left Upkicker", 21: "Top Left Upkicker", 22: "Trough", 23: "Outhole",
	24: "Boiler Door Closed", 25: "Shooter Lane Rollover", 26: "Bullseye Target (Outer)", 27: "Drop Target #2 (Middle)", 34: "Boiler Door Open",
	37: "Drop Target #3 (Right)", 80: "Freddy's Head Upkicker Opto", 81: "Left Flipper (Matrix Copy)", 82: "Right Flipper (Matrix Copy)",
	90: "Top Left Lane Opto", 92: "Left Return Rollover", 93: "Right Return Rollover", 94: "Bottom Left Target", 95: "Top Center Target",
	96: "Soul Target #1", 97: "Soul Target #3", 100: "Boiler Trough Opto", 102: "Left Outlane", 103: "Right Outlane", 104: "Top Left Target",
	105: "Top Right Target", 106: "Soul Target #2", 107: "Soul Target #4", 110: "Boiler Door Opto",
}
OPTO_SWITCHES = frozenset({80, 90, 100, 110})
CABINET_SWITCH_ROLES = {
	0: "cabinet.coin", 1: "cabinet.coin", 2: "cabinet.coin", 3: "cabinet.coin", 4: "cabinet.start", 5: "service.tournament",
	6: "cabinet.coin-door", 7: "cabinet.game-button", 81: "cabinet.flipper", 82: "cabinet.flipper",
}
CABINET_SWITCH_TYPES = {4: "button", 5: "button", 7: "button"}
# What the ROM did with the address at 1 outside the Switch Matrix Test.
ROM_RUNTIME = {
	0: "the Front Door Test counted a coin on chute 1 for each pulse at 1 (run front-door), and two pulses gave one credit in attract mode (run gameplay)",
	1: "the Front Door Test counted a coin on chute 2 for the pulse at 1 (run front-door)",
	2: "the Front Door Test counted a coin on chute 3 for the pulse at 1 (run front-door)",
	3: "the Front Door Test counted a coin on chute 4 for the pulse at 1 (run front-door)",
	4: "with one credit a pulse at 1 started a game (run gameplay)",
	7: "a pulse at 1 during a game fired the claw (8) once the top left target had lit it, and nothing before that (run saves)",
	10: "closing it during a game fired its coil (1) and flashed 19, POP BUMPER (run gameplay)",
	11: "closing it during a game fired its coil (2) and flashed 19, POP BUMPER (run gameplay)",
	12: "closing it during a game fired its coil (3) and flashed 17, the flashers at the front flippers (run gameplay)",
	13: "closing it during a game fired its coil (4) and flashed 17, the flashers at the front flippers (run gameplay)",
	14: "closing it during a game fired its coil (5) and flashed 19, POP BUMPER (run gameplay)",
	15: "closing it during a game fired its coil (6), flashed 19 and showed Advance Pop Bonus 3,000,000 (run gameplay)",
	16: "a pulse at 1 during a game showed TV activated (run gameplay)",
	17: "with all three drop targets down the ROM reset the bank (16) (run gameplay)",
	20: "held at 1 during a game it made the ROM show MYSTERY AWARD and fire its coil (14), and with the glove flipper lit turn on the glove flipper's relay (25) as well (runs gameplay, glove)",
	21: "held at 1 during a game it made the ROM fire its coil (12) with the flasher 20 (runs gameplay, gates, multiball)",
	22: "the ROM released a ball (28) with it at 1, and it opens when that ball has left (run gameplay)",
	23: "the ROM released the next ball and then fired the outhole coil (29) while it was at 1 after a drain (runs gameplay, saves, tilt)",
	24: "the ROM stopped the door's motor (24) in attract mode as it closed, and during multiball, when it ran the door shut (run boiler)",
	25: "every ball was served with it at 1 while the ball lay in the shooter lane, and the second ball of a multiball made the ROM fire 9 (runs gameplay, multiball)",
	26: "a pulse at 1 during a game scored 30,000 (run multiball)",
	27: "with all three drop targets down the ROM reset the bank (16) (run gameplay)",
	34: "the ROM stopped the door's motor (24) within 80 ms of its closing, once the first playfield switch of the ball had been hit (run boiler)",
	37: "with all three drop targets down the ROM reset the bank (16) (run gameplay)",
	80: "held at 1 during a game it made the ROM fire the head's upkicker (13) and the jaw (15) together (runs gameplay, gates, multiball), and outside a nightmare it scored 3,000,000 (runs gameplay, gates)",
	90: "a pulse at 1 during a game scored 5,000 (runs gates, multiball)",
	92: "a pulse at 1 during a game lit the combo: the next hit on the top right target (105) opened the top left ball gate (10) for 3.8 s (run gates)",
	93: "a pulse at 1 during a game scored 30,000 (run gates)",
	94: "a pulse at 1 during a game scored 30,000 (runs boiler, tilt)",
	95: "a pulse at 1 during a game moved the jaw (15) three times and flashed 21, FREDDY'S HEAD (run gameplay)",
	96: "a pulse at 1 during a game scored 100,000 (runs gameplay, multiball)",
	97: "a pulse at 1 during a game raised the score (run gameplay)",
	100: "a pulse at 1 during a game started Nightmare 1, a two-ball multiball: the ROM released the second ball (28) and opened both ball gates (10, 11) at once (runs boiler, multiball)",
	102: "a pulse at 1 during a game scored 3,000 and fired the kick save (7) the first time; the second time it did not (run saves)",
	103: "a pulse at 1 during a game scored 3,000 (run saves)",
	104: "a pulse at 1 during a game showed Take That, Freddy! / Claw Save Awarded and lit C, L, A and W (runs gameplay, saves)",
	105: "a pulse at 1 during a game scored 300,000 and lit the glove flipper (runs glove, multiball)",
	106: "the display showed 5,000,000 after a pulse at 1 during a game, the second soul target of the run (run gameplay)",
	107: "a pulse at 1 during a game raised the score (run gameplay)",
	110: "a pulse at 1 during a game scored 300,000 (runs boiler, multiball)",
}
# The known-working script's writers (1 means actuated).
SCRIPT_WRITERS = {
	4: "the start key",
	7: "the right MagnaSave key, which also moves the table's two small claw flippers",
	10: "vpmTimer.PulseSw 10 in Bumper1_Hit", 11: "vpmTimer.PulseSw 11 in Bumper2_Hit", 12: "vpmTimer.PulseSw 12 in LeftSlingShot_Slingshot",
	13: "vpmTimer.PulseSw 13 in RightSlingShot_Slingshot", 14: "vpmTimer.PulseSw 14 in SW14_Slingshot", 15: "vpmTimer.PulseSw 15 in SW15_Slingshot",
	16: "vpmTimer.PulseSw 16 in SW16_Slingshot", 17: "the drop target bank DTBank, target 1", 20: "the saucer bsVUKB on sw20", 21: "the saucer bsVUKT on sw21",
	22: "the ball stack bsTrough, whose one trough switch it is", 23: "the ball stack bsTrough, whose entry switch it is",
	24: "the boiler door's mechanism MechBoiler at its first position", 25: "sw25_Hit and sw25_UnHit", 26: "vpmTimer.PulseSw 26 in sw26_Hit",
	27: "the drop target bank DTBank, target 2", 34: "the boiler door's mechanism MechBoiler at its ninth position", 37: "the drop target bank DTBank, target 3",
	80: "the ball stack bsFreddyHead", 90: "sw90_Hit and sw90_UnHit", 92: "sw92_Hit and sw92_UnHit", 93: "sw93_Hit and sw93_UnHit",
	94: "vpmTimer.PulseSw 94 in SW94_hit", 95: "vpmTimer.PulseSw 95 in SW95_hit", 96: "vpmTimer.PulseSw 96 in sw96_Hit",
	97: "vpmTimer.PulseSw 97 in sw97_Hit", 100: "vpmTimer.PulseSw 100 in SubwayEnter_Timer", 102: "sw102_Hit and sw102_UnHit",
	103: "sw103_Hit and sw103_UnHit", 104: "vpmTimer.PulseSw 104 in SW104_hit", 105: "vpmTimer.PulseSw 105 in SW105_hit",
	106: "vpmTimer.PulseSw 106 in sw106_Hit", 107: "vpmTimer.PulseSw 107 in sw107_Hit", 110: "vpmTimer.PulseSw 110 in boilerdoor_Hit",
}

# --- Solenoids. ROM_COIL_NAMES is the Relay & Solenoid Test's (self-test 4) text; the displayed driver is the public address minus one.
ROM_COIL_NAMES = {
	1: "TOP POP BUMPER", 2: "BOTTOM POP BUMPER", 3: "LEFT KICKING RUBBER", 4: "RIGHT KICKING RUBBER", 5: "LEFT KICKING TARGET",
	6: "RIGHT KICKING TARGET", 7: "KICK SAVE", 8: "CENTER CLAW KICKER", 9: "SHOOTER LANE KICKER", 10: "TOP LEFT BALL GATE",
	11: "LOWER RIGHT BALL GATE", 12: "TOP LEFT UPKICKER", 13: "FREDDYS HEAD UPKICKER", 14: "BOTTOM LEFT UPKICKER", 15: "FREDDY'S JAW",
	16: "BANK RESET", 17: "L.& R.FLIPPER 67", 18: "GLOVE FLIPPER 67", 19: "POP BUMPER 67", 20: "TOP LEFT RAMP 67", 21: "FREDDY'S HEAD 67",
	22: "BOILER 67", 23: "FREDDY'S HOUSE 67", 24: "BOILER DOOR MOTOR", 25: "GLOVE FLIP RELAY (B)", 26: "LIGHTBOX RELAY (A)",
	27: "TICKET/COIN METER", 28: "BALL RELEASE", 29: "OUTHOLE", 30: "KNOCKER", 31: "TILT RELAY (T)", 32: "GAME OVER RELAY (Q)",
}
SOLENOID_LABELS = {
	1: "Top Pop Bumper", 2: "Bottom Pop Bumper", 3: "Left Kicking Rubber", 4: "Right Kicking Rubber", 5: "Left Kicking Target",
	6: "Right Kicking Target", 7: "Kick Save", 8: "Center Claw Kicker", 9: "Shooter Lane Kicker", 10: "Top Left Ball Gate",
	11: "Lower Right Ball Gate", 12: "Top Left Upkicker", 13: "Freddy's Head Upkicker", 14: "Bottom Left Upkicker", 15: "Freddy's Jaw",
	16: "Drop Target Bank Reset", 17: "Left and Right Flipper Flashers", 18: "Glove Flipper Flasher", 19: "Pop Bumper Flasher",
	20: "Top Left Ramp Flasher", 21: "Freddy's Head Flashers", 22: "Boiler Flashers", 23: "Freddy's House Flasher", 24: "Boiler Door Motor",
	25: "Glove Flipper Relay (B)", 26: "Lightbox Relay (A)", 27: "Ticket/Coin Meter", 28: "Ball Release", 29: "Outhole", 30: "Knocker",
	31: "Tilt Relay (T)", 32: "Game Over Relay (Q)",
}
FLASHER_SOLENOIDS = frozenset(range(17, 24))
SOLENOID_KIND = {24: "motor", 25: "relay", 26: "relay", 27: "coil", 31: "relay", 32: "relay"}
# The known-working script's callbacks.
SOLENOID_CALLBACKS = {
	7: "SolKickBack (kickback.Fire)", 8: "SolClawSave", 9: "solAutofire (the impulse plunger in the shooter lane)", 10: "SolDivTop (Door02)",
	11: "SolDivBot (Door01)", 12: "solTUK (the saucer sw21)", 13: "bsFreddyHead.SolOut", 14: "bsVUKB.SolOut (the saucer sw20)", 15: "SolMouth (JawP)",
	16: "ResetDrops", 17: "SolLanes (FLaneL, FLaneL1)", 18: "Solflash18", 19: "Solflash19", 20: "SolF24 (Flasherbase1)", 21: "SolFreddy (Flash21, Flash21a, Flash21b)",
	22: "SolF22 (Flash22)", 23: "SolHouse (F25L, F25L1)", 25: "SolGloveFlipper", 27: "Solrelease, which creates a ball: a table defect, since the ROM's name is a ticket or coin meter",
	28: "bsTrough.SolOut", 29: "bsTrough.SolIn", 30: "vpmSolSound (knocker)", 31: "vpmNudge.SolGameOn, which takes the tilt relay for the game-on relay: a table defect", 32: "solGOR",
}
SOLENOID_RUNTIME = {
	1: "fired 66 ms as the top pop bumper (10) closed (run gameplay)", 2: "fired 62 ms as the bottom pop bumper (11) closed (run gameplay)",
	3: "fired 77 ms as the left kicking rubber (12) closed (run gameplay)", 4: "fired 63 ms as the right kicking rubber (13) closed (run gameplay)",
	5: "fired 60 ms as the left kicking target (14) closed (run gameplay)", 6: "fired 64 ms as the right kicking target (15) closed (run gameplay)",
	7: "fired 61 ms as the left outlane (102) closed for the first time in a ball and not the second time (run saves)",
	8: "fired 62 ms for each press of the claw save button (7) while the claw was lit (run saves)",
	9: "fired 114 ms with the second ball of a multiball on the shooter lane rollover (25) (run multiball)",
	10: "came on for 3.8 s as the top right target (105) was hit with the combo lit (run gates), and stayed on for 18 to 30 s from the start of a multiball (runs boiler, gameplay, multiball)",
	11: "came on for 2.3 to 2.6 s at the start of a multiball, while the second ball was served (runs gameplay, multiball)",
	12: "fired 125 to 140 ms with a ball in the top left upkicker (21) (runs gameplay, gates, multiball)",
	13: "fired 140 ms with a ball on the head upkicker's opto (80) (run gameplay)", 14: "fired 139 ms with a ball in the bottom left upkicker (20) (run gameplay)",
	15: "pulsed 60 to 70 ms, three times for a hit on the top center target (95), and for 403 ms together with 13 (run gameplay)",
	16: "fired 138 ms at power-up, before each ball and with all three drop targets down (run gameplay)",
	17: "flashed with either kicking rubber (run gameplay)", 18: "flashed for some seconds as the glove flipper's relay (25) came on (runs gameplay, glove)",
	19: "flashed with the bumpers and kicking targets (run gameplay)", 20: "flashed as the top left upkicker kicked the ball up (runs gameplay, gates)",
	21: "flashed with the jaw (15) (runs gameplay, gates, glove)", 22: "flashed from the release of a ball until the first playfield switch (runs gameplay, boiler)",
	23: "flashed only in multiball, where the seven flashers 23, 22, 20, 21, 19, 18 and 17 lit one after the other in this order (run multiball)",
	24: "ran the boiler door: in attract mode until the door was closed, and in a game until it was open (run boiler)",
	25: "came on with the bottom left upkicker's coil (14) while the glove flipper was lit, and went off some 2 to 5 s later (runs gameplay, glove)",
	26: "flashed in attract mode (runs gameplay, boiler)", 28: "fired 0.48 to 0.56 s for each ball (runs gameplay, boiler, multiball)",
	29: "fired 0.13 to 0.14 s, some 0.8 s after the ball release at Start and after a drain (runs gameplay, boiler)",
	32: "was on from the release of a ball until it drained or the game tilted (runs gameplay, tilt)",
}
CABINET_SOLENOIDS = {26: "backbox", 27: "cabinet", 30: "cabinet", 32: "cabinet"}

# --- Lamps. ROM_LAMP_NAMES is the Lamp Matrix Test's (self-test 3) text for the public lamp that blinks.
ROM_LAMP_NAMES = {address: "(NOT USED)" for address in MATRIX_ADDRESSES} | {
	0: "SHOOT AGAIN", 1: "CREDIT BUTTON", 3: "ASLEEP (RED LED)", **{n: f"AWAKE {n - 3} (GREEN LED)" for n in range(4, 8)}, 10: "TOP POP BUMPER",
	11: "BOTTOM POP BUMPER", 13: "GLOVE FLIPPER", 14: "COMBO", 15: "COFFEE", 16: "JACKPOT", 17: "FREDDY", 23: "\"OPEN\" BOILER", 24: "FALL ASLEEP",
	25: "JACKPOT", 26: "GRAB FREDDY", 27: "FREDDY", 30: "SOUL TARGET 1", 31: "SOUL TARGET 2", 32: "SOUL TARGET 3", 33: "SOUL TARGET 4",
	34: "ADD KRUEGERANDS", 35: "JACKPOT", 36: "FREDDY", 37: "TRADE KRUEGERANDS", 40: "\"C\"", 41: "\"L\"", 42: "\"A\"", 43: "\"W\"", 45: "GLOVE FLIPPER",
	46: "\"1... 2...\"", 47: "DREAM WARRIORS", 50: "AWAKE", 51: "R. OUTLANE \"SPECIAL\"", 52: "TRADE KRUEGERANDS", 53: "TELEVISION", 54: "FREDDY'S EYES",
	55: "MORE POWER", 56: "SET ALARM", 57: "BIG POINTS", 60: "ASLEEP", 61: "KICK SAVE", 62: "BEGIN COMBO", 63: "MULTIBALL", 65: "EXTRA BALL",
	66: "JACKPOT", 67: "FREDDY", 70: "SPELL CLAW", 71: "SAVE SOULS", 72: "\"COFFEE\" TARGET", 73: "JACKPOT", 74: "FREDDY", 75: "COMBO JACKPOT",
	76: "FREDDY JACKPOT", 77: "MULTIBALL JACKPOT", 85: "MORE POWER", 86: "ALARM CLOCK", 87: "MULTIBALL", **{90 + n: f"NIGHTMARE {n}" for n in range(1, 7)},
	97: "FINAL NIGHTMARE", **{102 + n: f"POWER METER {n}" for n in range(1, 6)}, **{107 + n: f"POWER METER {n}" for n in range(6, 11)},
}
LAMP_LABELS = {
	0: "Shoot Again", 1: "Credit Button Lamp", 3: "Asleep LED (Red)", **{n: f"Awake LED #{n - 3} (Green)" for n in range(4, 8)}, 10: "Top Pop Bumper Lamp",
	11: "Bottom Pop Bumper Lamp", 13: "Glove Flipper (Right Row)", 14: "Combo", 15: "Coffee (Right Row)", 16: "Jackpot (Right Row)", 17: "Freddy (Right Row)",
	23: "\"Open\" Boiler", 24: "Fall Asleep", 25: "Jackpot (Boiler Row)", 26: "Grab Freddy", 27: "Freddy (Boiler Row)",
	**{n: f"Soul Target Lamp #{n - 29}" for n in range(30, 34)}, 34: "Add KRUEGERands", 35: "Jackpot (Left Row)", 36: "Freddy (Left Row)",
	37: "Trade KRUEGERands (Left Row)", 40: "CLAW \"C\"", 41: "CLAW \"L\"", 42: "CLAW \"A\"", 43: "CLAW \"W\"", 45: "Glove Flipper (Left Side)", 46: "\"1... 2...\"",
	47: "Dream Warriors", 50: "Awake", 51: "Right Outlane Special", 52: "Trade KRUEGERands (Right Side)", 53: "Television", 54: "Freddy's Eyes",
	55: "More Power (Drop Targets)", 56: "Set Alarm", 57: "Big Points", 60: "Asleep", 61: "Kick Save Lamp", 62: "Begin Combo", 63: "Multiball (Left Side)",
	65: "Extra Ball", 66: "Jackpot (Head Row)", 67: "Freddy (Head Row)", 70: "Spell Claw", 71: "Save Souls", 72: "\"Coffee\" Target", 73: "Jackpot (Rear)",
	74: "Freddy (Rear)", 75: "Combo Jackpot", 76: "Freddy Jackpot", 77: "Multiball Jackpot", 85: "More Power (Center)", 86: "Alarm Clock", 87: "Multiball (Center)",
	**{90 + n: f"Nightmare {n}" for n in range(1, 7)}, 97: "Final Nightmare", **{102 + n: f"Power Meter #{n}" for n in range(1, 6)},
	**{107 + n: f"Power Meter #{n}" for n in range(6, 11)},
}
LAMP_ADDRESSES = MATRIX_ADDRESSES
SPARE_LAMPS = frozenset(address for address, name in ROM_LAMP_NAMES.items() if name == "(NOT USED)")
METER_LAMPS, LEDS, CLAW_LAMPS = frozenset((*range(103, 108), *range(113, 118))), frozenset(range(3, 8)), frozenset(range(40, 44))
LAMP_OBJECTS = {n: f"Amp{n - 2}" for n in LEDS}
# Lamps whose placement is withheld; see SPATIAL_BLOCKERS.
WITHHELD_LAMPS = METER_LAMPS

# --- Placements. Retained-table objects as (item type, x, y) in VPX units: a Wall's drag-point mean, a Primitive's
# stored position, otherwise the stored centre. verify_retained_table re-derives every value.
TABLE_POINTS: dict[str, tuple[str, float, float]] = {
	"Bumper1": ("Bumper", 202.20917, 485.3188), "Bumper2": ("Bumper", 255.41078, 696.0193), "glove": ("Flipper", 93.41122, 1120.6311),
	"BallRelease": ("Kicker", 805.0, 1832.1614), "Drain": ("Kicker", 411.53125, 2070.5), "SubwayEnter": ("Kicker", 777.7377, 122.16253),
	"subwayExit": ("Kicker", 310.25, 280.375), "sw20": ("Kicker", 105.15511, 920.7546), "sw21": ("Kicker", 107.0, 169.8125),
	"Amp1": ("Light", 646.6937, 152.20303), "Amp2": ("Light", 646.6937, 151.98651), "Amp3": ("Light", 646.6937, 151.73018),
	"Amp4": ("Light", 646.6937, 151.47385), "Amp5": ("Light", 646.6937, 151.23889), "F18L": ("Light", 131.42404, 610.5475),
	"F25L": ("Light", 878.142, 973.0613), "FLaneL": ("Light", 141.02289, 1700.4458),
	"FLaneL1": ("Light", 708.1868, 1699.0566), "Flash21a": ("Light", 326.74194, 347.78723),
	"Flash21b": ("Light", 415.58298, 292.55817), "Flash22": ("Light", 786.9587, 92.611), "GILeft001": ("Light", 39.710056, 1323.6146),
	"GILeft1": ("Light", 285.5828, 452.55353), "GILeft10": ("Light", 620.376, 216.89095), "GILeft2": ("Light", 50.667233, 1027.9874),
	"GILeft3": ("Light", 68.81556, 822.7949), "GILeft4": ("Light", 81.041245, 98.207924), "GILeft5": ("Light", 450.77362, 41.848427),
	"GIRight1": ("Light", 895.41895, 147.7983), "GIRight2": ("Light", 905.8005, 806.44403), "GIRight3GIB": ("Light", 806.5999, 1000.2314),
	"GIRight4": ("Light", 880.0393, 307.74966), "GISlingL01": ("Light", 193.9539, 1555.979),
	"GISlingL02": ("Light", 185.09933, 1480.9691), "GISlingL03": ("Light", 192.09697, 1738.6061), "GISlingR01": ("Light", 666.2716, 1566.5557),
	"GISlingR02": ("Light", 662.3337, 1485.6224), "GISlingR03": ("Light", 652.03265, 1738.0443), "l0": ("Light", 415.99615, 1581.5232),
	"l10": ("Light", 202.39702, 487.49673), "l11": ("Light", 256.81885, 697.8013), "l13": ("Light", 718.9248, 802.9502),
	"l14": ("Light", 753.73193, 730.9824), "l15": ("Light", 785.16406, 656.91455), "l16": ("Light", 818.1533, 589.13965),
	"l17": ("Light", 848.3247, 512.3433), "l23": ("Light", 598.7427, 831.3003), "l24": ("Light", 620.0034, 752.16455),
	"l25": ("Light", 637.5498, 681.51465), "l26": ("Light", 655.08545, 608.69336), "l27": ("Light", 678.2998, 519.9004),
	"l30": ("Light", 409.125, 576.25), "l31": ("Light", 464.5, 553.375), "l32": ("Light", 511.5, 519.25), "l33": ("Light", 553.125, 481.125),
	"l34": ("Light", 232.51538, 936.01953), "l35": ("Light", 214.51538, 867.01953), "l36": ("Light", 189.51538, 785.76953),
	"l37": ("Light", 165.26538, 704.26953), "l40": ("Light", 344.7969, 1667.4832), "l41": ("Light", 390.17212, 1656.0),
	"l42": ("Light", 442.3145, 1655.531), "l43": ("Light", 486.06943, 1669.4641), "l45": ("Light", 223.38654, 1201.2695),
	"l46": ("Light", 191.38654, 1125.2695), "l47": ("Light", 165.38654, 1046.7695), "l50": ("Light", 512.8711, 1598.7732),
	"l51": ("Light", 801.99023, 1481.1406), "l52": ("Light", 738.61523, 1433.6406), "l53": ("Light", 654.5597, 1231.6598),
	"l54": ("Light", 898.0338, 1113.1709), "l55": ("Light", 426.13574, 989.7466), "l56": ("Light", 472.7964, 925.89307),
	"l57": ("Light", 516.2285, 872.0288), "l60": ("Light", 322.74615, 1600.7732), "l61": ("Light", 40.00627, 1517.3383),
	"l62": ("Light", 106.25577, 1458.2695), "l63": ("Light", 194.63654, 1337.0195), "l65": ("Light", 462.625, 732.8755),
	"l66": ("Light", 408.7251, 666.8218), "l67": ("Light", 354.05368, 605.3755), "l70": ("Light", 496.70703, 648.0255),
	"l71": ("Light", 557.1284, 600.74316), "l72": ("Light", 631.1035, 403.16464), "l73": ("Light", 519.4214, 283.7184),
	"l74": ("Light", 470.25, 169.92981), "l75": ("Light", 613.5, 1125.125), "l76": ("Light", 650.875, 1060.875), "l77": ("Light", 695.25, 994.625),
	"l85": ("Light", 487.25, 1387.5), "l86": ("Light", 565.74805, 1391.6406), "l87": ("Light", 640.87305, 1386.6406),
	"l91": ("Light", 417.625, 1508.25), "l92": ("Light", 417.625, 1446.539), "l93": ("Light", 417.625, 1380.9668), "l94": ("Light", 417.625, 1314.0269),
	"l95": ("Light", 417.625, 1250.223), "l96": ("Light", 417.625, 1178.8492), "l97": ("Light", 419.6874, 1111.0),
	"kickback": ("Plunger", 36.0, 1780.0), "claw": ("Primitive", 421.11658, 1854.6709), "Door01": ("Primitive", 834.6557, 1098.6874),
	"Door02": ("Primitive", 200.79187, 118.12759), "Flasherbase1": ("Primitive", 50.79856, 100.1582),
	"Flasherbase2": ("Primitive", 44.55559, 806.44336), "JawP": ("Primitive", 297.50345, 190.82649), "sw102": ("Trigger", 35.368717, 1661.1345),
	"sw103": ("Trigger", 801.3243, 1588.4749), "sw25": ("Trigger", 911.44916, 1886.5), "sw90": ("Trigger", 108.0, 366.5625),
	"sw92": ("Trigger", 132.35814, 1547.3938), "sw93": ("Trigger", 715.896, 1547.0499), "LeftSlingShot": ("Wall", 214.14646, 1507.43955),
	"RightSlingShot": ("Wall", 633.0693275, 1523.311875), "SW104": ("Wall", 302.9339, 504.3506125), "SW105": ("Wall", 903.4706, 209.6751225),
	"sw106": ("Wall", 416.6908, 462.01483333333334), "sw107": ("Wall", 481.3051233333333, 410.3941333333333), "sw1100": ("Wall", 754.222, 237.95256),
	"sw14": ("Wall", 67.23422275, 742.5699875), "sw15": ("Wall", 841.8151399999999, 347.097415), "sw16": ("Wall", 719.111015, 1186.923375),
	"sw17": ("Wall", 291.21417499999995, 827.7786), "sw27": ("Wall", 324.3186725, 788.0055), "sw37": ("Wall", 357.2741175, 747.905725),
	"SW94": ("Wall", 151.8366675, 1255.0019499999999), "SW95": ("Wall", 652.58768, 305.91274), "sw96": ("Wall", 376.77119999999996, 476.02470999999997),
	"sw97": ("Wall", 450.89285333333333, 439.29654),
}
# The object at each playfield switch.
SWITCH_OBJECTS = {address: (f"sw{address}",) for address in (14, 15, 16, 17, 20, 21, 25, 27, 37, 90, 92, 93, 96, 97, 102, 103, 106, 107)} | {
	10: ("Bumper1",), 11: ("Bumper2",), 12: ("LeftSlingShot",), 13: ("RightSlingShot",), 22: ("BallRelease",), 23: ("Drain",), 24: ("sw1100",), 26: ("sw16",),
	34: ("sw1100",), 80: ("subwayExit",), 94: ("SW94",), 95: ("SW95",), 100: ("SubwayEnter",), 104: ("SW104",), 105: ("SW105",), 110: ("sw1100",),
}
SOLENOID_OBJECTS = {
	1: ("Bumper1",), 2: ("Bumper2",), 3: ("LeftSlingShot",), 4: ("RightSlingShot",), 5: ("sw14",), 6: ("sw15",), 7: ("kickback",), 8: ("claw",), 9: ("sw25",),
	10: ("Door02",), 11: ("Door01",), 12: ("sw21",), 13: ("subwayExit",), 14: ("sw20",), 15: ("JawP",), 16: ("sw27",), 17: ("FLaneL", "FLaneL1"),
	18: ("Flasherbase2",), 19: ("F18L",), 20: ("Flasherbase1",), 21: ("Flash21a", "Flash21b"), 22: ("Flash22",), 23: ("F25L",), 24: ("sw1100",), 25: ("glove",),
	28: ("BallRelease",), 29: ("Drain",),
}
SWITCH_PROJECTED = {
	22: "the kicker the script releases balls from; the trough and its switch have no object of their own",
	24: "the front of the boiler door whose closed end it reports; the switch stands at the door's motor under the playfield and has no object of its own",
	26: "the one target whose outer plate it is; the table's own wall for it stands beside that target",
	34: "the front of the boiler door whose open end it reports; the switch stands at the door's motor under the playfield and has no object of its own",
	80: "the kicker at the end of the subway from the boiler, at the head upkicker's hole; the script's ball stack has no object of its own",
}
SOLENOID_PROJECTED = {
	3: "the left kicking rubber it drives; the coil has no object of its own", 4: "the right kicking rubber it drives; the coil has no object of its own",
	5: "the kicking target it drives; the coil has no object of its own", 6: "the kicking target it drives; the coil has no object of its own",
	9: "the shooter lane rollover, where the ball it kicks lies; the table's impulse plunger is at the same place",
	12: "the hole the script kicks the ball out of; the coil has no object of its own",
	13: "the kicker at the end of the subway from the boiler, at the head upkicker's hole; the coil has no object of its own",
	14: "the hole the script kicks the ball out of; the coil has no object of its own",
	16: "the middle one of the three drop targets it raises; the coil has no object of its own",
	24: "the front of the boiler door it moves; the motor stands under the playfield and has no object of its own",
	25: "the pivot of the glove flipper it enables; the relay has no object of its own",
	28: "the kicker the script releases balls from; the coil has no object of its own",
	29: "the outhole kicker the script receives drained balls on; the coil has no object of its own",
}
# Playfield G.I.: lights of the table's collection GI, in the order of the placement ids. GISlingR02 is the mirror of GISlingL02 and, unlike the others, has no modelled bulb.
GI_BULBS = (
	"GILeft4", "GILeft5", "GILeft10", "GIRight1", "GILeft1", "GILeft3", "GIRight2", "GIRight3GIB", "GILeft2", "GILeft001", "GIRight4",
	"GISlingL02", "GISlingR02", "GISlingL01", "GISlingR01", "GISlingL03", "GISlingR03",
)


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
		raise RuntimeError(f"Freddy retained extraction is missing: {extraction_root}")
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
		raise RuntimeError(f"Freddy retained table has no {kind} {name}: {path}")
	item = load_json(path)[kind]
	if kind == "Wall":
		points = item["drag_points"]
		return (sum(point["x"] for point in points) / len(points), sum(point["y"] for point in points) / len(points))
	if kind == "Primitive":
		return (item["position"]["x"], item["position"]["y"])
	return (item["center"]["x"], item["center"]["y"])


def verify_retained_table(source_root: Path) -> None:
	"""Re-derive every placement literal from the retained table; raise on any difference."""
	table = source_root / TABLE_RELATIVE_PATH
	if not table.is_file() or table.stat().st_size != TABLE_BYTES or _file_sha256(table) != TABLE_SHA256:
		raise RuntimeError(f"Freddy retained table is missing or not the pinned one: {table}")
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file() or _file_sha256(manifest_path) != EXTRACTION_MANIFEST_SHA256:
		raise RuntimeError(f"Freddy retained extraction manifest is missing or not the pinned one: {manifest_path}")
	extraction = source_root / EXTRACTION_RELATIVE_PATH
	manifest = load_json(manifest_path)
	if canonical_bytes(manifest) != canonical_bytes(build_extraction_manifest(extraction)):
		raise RuntimeError("Freddy retained extraction does not match its manifest")
	if len(manifest["files"]) != EXTRACTION_FILE_COUNT or sum(item["size"] for item in manifest["files"]) != EXTRACTION_TOTAL_BYTES:
		raise RuntimeError("Freddy retained extraction file count or byte total is not the pinned one")
	if _file_sha256(extraction / "script.vbs") != EMBEDDED_SCRIPT_SHA256:
		raise RuntimeError("Freddy retained table's embedded script is not the pinned one")
	for name, (kind, x, y) in TABLE_POINTS.items():
		if _table_object_point(extraction, kind, name) != (x, y):
			raise RuntimeError(f"Freddy table point {name} does not match the retained {kind}")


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
			"revision": PINMAME_REVISION, "locator": "Pinned PinmameGetGames catalog records for freddy and its clone freddy4",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/gts3games.c lines 9 (DMD = GTS3_dispDMD), 17 (FLIP8182 = FLIP_SWNO(81,82)), 21 (GTS3_dispDMD, one 32x128 "
				"CORE_DMD), 56-61 (INITGAME2: core_tGameData {GEN_GTS3, disptype, {flippers, 4, lamps, 0, sb, 0}} and "
				"GTS32_INPUT_PORTS_START) and 556-577 (the Freddy #744 block: two INITGAME2 declarations, ROM sets and "
				"CORE_GAMEDEFNV/CORE_CLONEDEFNV on mGTS3DMDS); src/wpc/gts3.h line 55 GTS32_COMPORTS (coins 0-3, Start 4, Tournament 5 "
				"and Coin Door 6 toggles, flag 0x8000), lines 101 (GTS3_SOLSMOOTH 4) and 108-111 (GTS3_SWDIAG -8, GTS3_SWTILT -7, "
				"GTS3_SWSLAM -6, GTS3_SWPRIN -5); src/wpc/gts3.c xvia_0_a_r (the matrix returns read as ~core_getSwCol), dmd_u4_pb_r "
				"(test and tilt, not inverted), xvia_0_b_w (twelve-column lamp and switch strobe), line 467 (GTS3_interface_update calls core_updateSw with "
				"solenoid 32 as the flipper enable), lines 470-490 (SWITCH_UPDATE, which writes public 0-6 only with PinMAME's keyboard handling on), lines "
				"493-500 (gts3_sw2m/gts3_m2sw), lines 665-672 (gts3dmd_init: nGI = 0, nLamps = 64 + lampCol * 8, outputs 26/31/32 typed as the A "
				"and T relays and Q game-on) and 704-707 (the freddy block: outputs 17-23 typed as #89 'Playfield & Backbox flashers', "
				"lamps 2-7 as strobed ''AWAKE' LEDs'); src/wpc/core.c core_updateSw (flipSwCol 15 for "
				"GEN_GTS3, the FLIP_SWNO copy and synthetic 45-48) and core_getAllSol; src/wpc/gen.h GEN_GTS3 0x0020000000000"
			),
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts3.json", "revision": "repository",
			"locator": "Gottlieb System 3 decimal switch and lamp numbering, cabinet test inputs -8 to -5, the cabinet port on 0-6, the 140-147 flipper column, and solenoids 1-32 with synthetic 45-48",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": IDENTITY_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=948",
			"revision": "live page 2027-01-01", "sha256": IPDB_PAGE_SHA256, "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				"IPDB machine 948 'Freddy: A Nightmare on Elm Street' (Premier Technology, trade name Gottlieb, October 1994, model 744, Gottlieb System 3, 2,800 "
				f"units), saved as rendered in a browser (retained as manuals/by-machine/{MACHINE_ID}/ipdb/ipdb-948.html). It "
				"lists the English manual and the ROMs as 'Availability limited by copyright' without a link. The title, manufacturer, model number "
				"744 (which the ROM's power-up screen prints as Game #744/3) and the System 3 MPU match the machine being curated."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"excerpts": [
				_excerpt("excerpt.freddy.ipdb-page", "IPDB machine 948 page, saved 2027-01-01", "ipdb-page.md", "manual", "curator, read from the retained HTML"),
			],
		},
		{
			"id": RULES_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/rulesheets/948/freddy.htm",
			"revision": "live page 2027-01-01", "sha256": RULE_SHEET_SHA256, "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				"The rule sheet IPDB hosts, by Steve Baumgarten, who says that he transcribed it from the game's manual "
				f"(retained as manuals/by-machine/{MACHINE_ID}/ipdb/ipdb-948-rulesheet.html)."
			),
			"license": "NOASSERTION", "attribution": "Steve Baumgarten; hosted by the Internet Pinball Database",
			"excerpts": [
				_excerpt("excerpt.freddy.rule-sheet", "The rules a recreation needs, condensed", "rule-sheet.md", "manual", "curator, condensed from the retained HTML"),
			],
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH.relative_to(ROOT).as_posix()}",
			"revision": PINMAME_REVISION, "sha256": _file_sha256(RUNTIME_EVIDENCE_PATH),
			"locator": (
				"Pinned LibPinMAME runs of freddy, each from a new state directory holding only the factory-settings NVRAM: the Lamp "
				"Matrix, Relay & Solenoid and Switch Matrix self-tests, each step paired with the public address it drove or the host held "
				"and with the text the DMD showed, read glyph by glyph by tools/gts3_dmd_text.py, plus the Front Door Test, a probe of the coin door "
				"and tournament switches, and seven scripted games: general play, the boiler door, the saves, the glove flipper, the ball gates, "
				"multiball and a tilt. The three tests that name every address were also run on freddy4. "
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
				"The script of the Freddy VPX table by JPJ and Team PP with HauntFreaks' changes, version 1.1b, in the pinned known-working corpus. "
				"Runtime authority: cGameName = \"freddy\", LoadVPM GTS3.VBS 3.10, the trough, the key handlers, the switch writers, the solenoid "
				"callbacks and the lamp timer, which binds each light to its lamp number. The retained "
				"table embeds the script with other white space and sound functions; every controller binding is the same in both."
			),
			"license": "NOASSERTION", "attribution": "unclewilly, grizz, hassenchop, JPJ, Team PP and HauntFreaks; pinned copy in sverrewl/vpxtable_scripts", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.freddy.script-bindings", f"{SCRIPT_FILENAME}, controller bindings", "script-bindings.md", "manual", "curator, read from the pinned script"),
			],
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/{_uri_path(TABLE_RELATIVE_PATH)}",
			"original_filename": TABLE_FILENAME, "sha256": TABLE_SHA256, "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				f"The Freddy VPX table by JPJ and Team PP with HauntFreaks' changes, version 1.1b ({TABLE_BYTES:,} bytes), copied on 2027-01-01 from the contributor's "
				f"table collection. Its embedded script (SHA-256 {EMBEDDED_SCRIPT_SHA256}) binds every controller address as the pinned script "
				f"does. Exact playfield bounds are {TABLE_BOUNDS}; normalized coordinates are x/952 and y/2150. Geometry authority for "
				"script-bound table objects."
			),
			"license": "NOASSERTION", "attribution": "JPJ, Team PP and HauntFreaks", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt(
					"excerpt.freddy.vpx-table-objects", "gameitems/*.json, placed objects and their bindings",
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
				"drag points, a Primitive at its stored position, every other object at its stored centre."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": PHOTOGRAPH_SOURCE, "kind": "human_review",
			"uri": f"external:pinmame-review-artifacts/{PHOTOGRAPH_DIRECTORY}/manifest.json", "sha256": PHOTOGRAPH_MANIFEST_SHA256,
			"acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				"A flat scan of a bare playfield and photographs from Pinside: three bare or stripped playfields, two complete machines, two undersides with a "
				"printed fuse list, the rear with Freddy's head and without it, the boiler, its motor and its opto board, the manual's playfield parts page (two "
				"copies), stills of a video of a two-ball multiball, and the table's own playfield picture. README.md beside them gives each "
				"source, reads.json the readings of two readers and the questions they were asked. "
				"tools/seeds/gottlieb/freddy-a-nightmare-on-elm-street-1994-photo-register.json holds the pixel reads used here, and tools/freddy_register.py measures the parts."
			),
			"license": "NOASSERTION", "attribution": "Krzysztof Rejzner (scan); Pinside members; Pinball Shenanigans (video)", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.freddy.machine-photographs", "What the cited pictures show", "machine-photographs.md", "manual", "curator, read from the retained pictures"),
			],
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "original_filename": "gts3.vbs", "sha256": VPM_GTS3_SHA256,
			"locator": (
				"The VPinMAME script library the known-working script loads (LoadVPM \"01560000\", \"gts3.VBS\", 3.10), retained with core.vbs "
				f"(SHA-256 {VPM_CORE_SHA256}). GTS3.VBS defines swLRFlip = 141, swLLFlip = 143, swTilt = -7 and GameOnSolenoid = 32 and writes "
				"the flipper addresses from the flipper keys in vpmKeyDown/vpmKeyUp; core.vbs defines sLRFlipper = 46 and sLLFlipper = 48 "
				"and the vpmNudge TiltSwitch pulse."
			),
			"license": "NOASSERTION", "attribution": "VPinMAME / Visual Pinball script-library maintainers", "rights": "NOASSERTION",
			"excerpts": [
				_excerpt("excerpt.freddy.vpm-script-library", "gts3.vbs lines 21-123 and core.vbs lines 1120-2865", "vpm-script-library.md", "manual", "curator, read from the library files"),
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
			"tilted the game: the ROM showed TILT, turned off the game-over relay (32) and left the bumper and kicking rubber coils dead until the "
			"next ball (run tilt), so the ROM reads it active at 1. GTS3.VBS names it "
			"swTilt = -7. The known-working script sets vpmNudge.TiltSwitch = 14, which is the left kicking target, so its nudge "
			"tilt scores that target instead of tilting: a defect in that table."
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
					f"Strobe {column}, return {row}." + MATRIX_TEST_NOTE.format(address=address, shown=shown(address), name="(NOT USED)")
					+ " The ROM scans the position and calls it not used; the known-working script never writes it."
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
				"NORMAL, SPECIAL/REPLAY = NORMAL, EXTRA BALL = NORMAL and CLOSE DOOR TO BEGIN PLAY (run tournament-door)."
			)
		if address == 6:
			notes += (
				" The ROM reads 1 as the closed door: with it at 0, closing the tournament button (5) brought up a menu that ends CLOSE DOOR "
				"TO BEGIN PLAY (run tournament-door). The known-working script never writes it."
			)
		if address == 7:
			notes += (
				" A button on the cabinet. The rule sheet, taken from the manual, says that completing C-L-A-W lets the player activate the claw between the flippers; the script reads it from "
				"the right MagnaSave key, and no retained source shows where on the cabinet the button sits."
			)
			refs += (RULES_SOURCE,)
		if address in (0, 1, 2, 3):
			notes += (
				f" GTS3.VBS names it swCoin{address + 1} = {address:02d}, and GTS32_COMPORTS rewrites it from a coin key only with PinMAME "
				"keyboard handling on. Whether a machine has this chute depends on the coin door it was built with, and no retained source "
				"shows one, so the input is optional."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		if address in FLIP_SWNO:
			side, button = ("left", 143) if address == FLIP_SWNO[0] else ("right", 141)
			notes += (
				f" The driver declares FLIP_SWNO(81,82) with no FLIP_SOL, so core_updateSw copies the {side} flipper button from PinMAME's "
				f"flipper column (public {button}) into this switch on every update; it cannot be driven directly, because a host write here "
				f"is overwritten on the next update. Drive {button}."
			)
			refs += (VPM_LIBRARY_SOURCE,)
		if address in (10, 11, 12, 13, 14, 15):
			notes += (
				" PinMAME smooths System 3 solenoids over four frames (GTS3_SOLSMOOTH), which can swallow a short coil pulse, so a pulse "
				"without a coil edge does not show that the ROM skipped it."
			)
		if address in (12, 13):
			notes += (
				" The one placement is the middle of the rubber's kicking wall. A real playfield has two leaf contacts behind each rubber, one on either side of the kicker's arm, and the underside of a machine "
				"prints the number beside them; the table has no object for either."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address in (14, 15):
			notes += " A target that kicks the ball away by itself, as a slingshot does; the manual's parts page calls it a kicking target."
			refs += (PHOTOGRAPH_SOURCE,)
		if address in (16, 26):
			notes += (
				" One round target on the television, with an inner and an outer plate on one target and switch assembly (manual parts page, items 41 and 42). "
				"The table has a wall sw16 at the target and a separate one, sw26, beside it."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 22:
			notes += (
				" The machine holds four balls: the power-up screen reads Install 4 Balls. Three lie in the trough, with this switch closed, and the fourth waits on the outhole switch (23). An underside "
				"prints SW 22 beside the trough's leaf switch."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 23:
			notes += " With four balls at rest the fourth one lies on it, so it is closed at power-up too. An underside prints SW 23 beside the outhole."
			refs += (PHOTOGRAPH_SOURCE,)
		if address in (24, 34):
			physical["switch_type"] = "microswitch"
			notes += (
				f" One of two micro switches at the boiler door's gear motor, at the two ends of its crank's travel; this one reports the {'closed' if address == 24 else 'open'} door. The pictures of the motor show both."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 90:
			notes += " It looks across the top left lane, between two oval openings of the playfield; the table has one trigger in the lane."
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 100:
			notes += " It sees a ball that has gone through the open boiler door and into the subway to Freddy's head."
		if address == 110:
			notes += " It sees a ball that hits the boiler's sliding door from the front."
		if address == 80:
			notes += " It sees the ball that waits under Freddy's head on its upkicker: from the boiler through the subway, and in the table also from the ramp's hole at the head (kicker sw80)."
		if address == 105:
			notes += " The captive ball in front of it hits it: a shot, or the glove flipper, knocks the captive ball against the target."
		if address in SWITCH_OBJECTS:
			names = SWITCH_OBJECTS[address]
			if address in SWITCH_PROJECTED:
				notes += f" Projected onto {SWITCH_PROJECTED[address]} ({object_label(names[0])})."
			else:
				notes += f" Placed at the retained table's {object_label(names[0])}, which the script binds to this address."
			extra["spatial"] = located(identifier, "sensor", names)
			refs += TABLE_REFS
		physical["notes"] = notes
		if address in CABINET_SWITCH_ROLES:
			extra["roles"] = [CABINET_SWITCH_ROLES[address]]
			physical["location"] = "matrix copy of the cabinet flipper button" if address in FLIP_SWNO else "cabinet" if address == 7 else "coin door and cabinet"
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
				f"{base} This is the {side} cabinet flipper button as the ROM receives it. The driver declares FLIP_SWNO(81,82) with no "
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
				"locals.flipMask carries this end-of-stroke bit only when hw.flippers sets FLIP_EOS, and FLIP_SWNO(81,82) does not, so "
				"core_updateSw neither synthesizes it nor copies it anywhere: PinMAME models no end-of-stroke switch on this machine."
			)
		else:
			reason = (
				"core_updateSw copies only the two lower button bits into the matrix and the synthetic outputs; this upper-button bit would "
				"join locals.flipMask only if hw.flippers set the matching upper FLIP_SW bit, which FLIP_SWNO(81,82) does not. In the known-working "
				"script the top right flipper moves with the right button and the glove flipper with the left one."
			)
		reason += (
			" A host write survives in the column, but the ROM cannot read it there: xvia_0_a_r reads the matrix only through "
			"core_getSwCol with the twelve-bit lamp/switch strobe, which reaches internal columns 1-12."
		)
		items.append({
			"id": f"switch.flipper-column-{address}",
			"label": f"Unused Flipper Column {position} {'End-of-Stroke' if kind == 'eos' else 'Button'} ({address})",
			"kind": "switch", "binding": {"group": "pinmame.input.switch", "device": address}, "availability": "unused",
			"provenance": provenance(*core, *((SCRIPT_SOURCE,) if kind == "button" else ())),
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
		if address in range(1, 7):
			notes += (
				" The CPU fires it from its switch: the ROM, not a separate special-solenoid circuit, closes the loop, so a consumer only "
				"drives the switch. The known-working script assigns no callback to it and kicks the ball with the table's own bumper and "
				"slingshot physics."
			)
		if address in FLASHER_SOLENOIDS:
			notes += " The ROM's name ends in 67, the flasher bulb; PinMAME's freddy block (gts3.c lines 704-707) models it as a #89 bulb."
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 7:
			notes += " It kicks a ball in the left outlane back into play; the kick save lamp (61) shows when it is armed."
		if address == 8:
			notes += (
				" One coil that lifts four claws together through four parallel slots between the front flippers and throws a draining ball back; an underside shows the four blades on one shaft. The slots of a "
				"real playfield are centred at about x .442, y .883, which is .02 in front of the table's claw."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 9:
			notes += " It serves the further balls of a multiball by itself. The first ball of each ball in play waits for the player's plunger."
		if address == 10:
			notes += " It opens a gate at the rear of the top left lane. The rules open it for the combo: the left return lane first, then the captive ball."
			refs += (RULES_SOURCE,)
		if address == 11:
			notes += " It opens a gate at the right edge above the shooter lane. IPDB mentions a curved metal diverter that shortens the plunger lane."
			refs += (IDENTITY_SOURCE,)
		if address == 13:
			notes += " In the Relay & Solenoid Test the jaw (15) rose with it, as in play, so that the mouth is open when the ball leaves it."
		if address == 15:
			notes += " It pulls the lower jaw of the moulded head down."
		if address == 17:
			notes += " Two flashers, one under the plastic of each front flipper lane. Both show in the video of a multiball as the last step of the flasher cycle."
		if address in (18, 19):
			notes += (
				" The known-working script has 18 and 19 the wrong way round: it lights the silver insert beside the lower bumper with 18 and the dome on the left wall with 19. The ROM's names, and a video of a real "
				"machine in multiball, where the dome lights directly before the lower lanes (17) and the insert directly before the dome, give "
				+ ("18 to the amber dome on the left wall (manual parts page, item 5)." if address == 18 else "19 to the silver insert left of the lower bumper.")
			)
		if address == 20:
			notes += " The red dome at the rear left (manual parts page, item 6)."
		if address == 21:
			notes += (
				" Two bulbs in the top rear edge of the head, behind its red lens (parts page, item 9A, two used). The table lights the head with three lights; the two outer ones stand for the bulbs."
			)
		if address == 22:
			notes += " Two bulbs on the boiler, behind an amber dome at its left and a red one at its right (parts page, items 5 and 6). The table has one light in the middle of the boiler."
		if address == 23:
			notes += " It lights the vacuum-formed house on the right side (parts page, item 29). The table lights it with F25L and a second light beside the playfield, F25L1, which is left out."
		if address == 24:
			notes += (
				" A gear motor under the playfield (24 rpm, 20 V dc on the parts page, item 13A) turns a crank that slides the boiler's door. It has one direction, so a full turn opens and closes the door. Two micro switches report the "
				"ends: 24 closed and 34 open. The ROM runs the motor until the switch it wants closes, and it stops within 80 ms of that."
			)
			refs += (PHOTOGRAPH_SOURCE,)
		if address == 25:
			notes += (
				" While it is on, the left flipper button also works the glove flipper, a flipper shaped as Freddy's glove at the left side above the bottom left upkicker. With it the player knocks the ball that comes up from the "
				"upkicker off the ramp, at the captive ball."
			)
			refs += (RULES_SOURCE,)
		if address == 26:
			notes += " PinMAME's System 3 init types it as the 'A' relay: lightbox insert (backbox) illumination. No game run energized it after Start."
		if address == 27:
			notes += " An optional cabinet accessory output: no game run fired it."
		if address == 30:
			notes += " No game run fired it. That the machine has a knocker rests on the ROM's name and the script."
		if address == 31:
			notes += (
				" PinMAME's System 3 init types it as the 'T' relay, general illumination, which goes out while it is energized. No game run energized it, not even the tilt (run tilt), so here the playfield G.I. is on "
				"all the time. The known-working script switches its lights with the game-over relay (32) instead, a defect of that table. The placements are the seventeen "
				"lights of its collection GI that stand for a bulb on the playfield. Without a manual no bulb count is known, and a real playfield has more sockets "
				"than that, so the output has no quantity."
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
				notes += f" Placed at the retained table's {' and '.join(object_label(name) for name in names)}."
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
				"relay 32 is energized, and core_getAllSol publishes the power and hold outputs of a pair together. Freddy's flippers are "
				"cabinet-wired (FLIP_SWNO(81,82), no FLIP_SOL), so no CPU driver stands behind it. A press in play raised the pair (run "
				"gameplay); after a tilt, with 32 off, a press raised nothing here (run tilt). core.vbs names the "
				f"hold output s{'LR' if button == 141 else 'LL'}Flipper = {46 if button == 141 else 48}, from which the known-working script turns its "
				f"{'front right and top right flippers' if button == 141 else 'front left flipper, and the glove flipper while its relay (25) is on'}."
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
		refs = core + (RUNTIME_SOURCE, SCRIPT_SOURCE)
		if address == 1:
			items.append(_device(
				identifier, LAMP_LABELS[address], "lamp", "pinmame.output.lamp", address, "used", refs,
				physical={"location": "cabinet", "notes": notes + " The lamp in the credit button (4). The known-working script leaves its line for it commented out."},
				spatial=not_applicable("cabinet_or_service", CORE_SOURCE, RUNTIME_SOURCE),
			))
			continue
		if address in METER_LAMPS:
			position = address - 102 if address < 110 else address - 107
			items.append(_device(
				identifier, LAMP_LABELS[address], "lamp", "pinmame.output.lamp", address, "used", refs + (PHOTOGRAPH_SOURCE, RULES_SOURCE),
				physical={"notes": notes + (
					f" One of the ten lights of the Freddy Meter, the billboard at the rear of the playfield, number {position} from the left: each FREDDY shot in a nightmare adds to it, and the full meter qualifies the boiler. The known-working "
					f"script binds the table's lights l{address} and l{address}d to it. They stand 12 units behind the table's rear edge, while photographs of two machines show the meter in front of it, so no "
					"position is published."
				)},
			))
			continue
		obj = LAMP_OBJECTS.get(address, f"l{address}")
		extra_refs: tuple[str, ...] = ()
		notes += f" The known-working script binds the table's light {obj} to it."
		if address in LEDS:
			notes += (
				" PinMAME's freddy block types it as a strobed LED, one of the ''AWAKE' LEDs' (gts3.c line 706). The five LEDs stand on one board, upright, one over the other, in the upper middle of the playfield (manual parts page, item 1): the red one is "
				"the bottom of the sleep/awake meter and the top green one is fully awake. On the parts drawing they lie at x .670 to .682, y .039 to .064, up to .03 from the table's light."
			)
			extra_refs = (PHOTOGRAPH_SOURCE, RULES_SOURCE)
		if address in (10, 11):
			notes += " The bulb in the pop bumper."
		if address in CLAW_LAMPS:
			notes += " One of the four letters between the front flippers. A hit on the top left target (104) lit all four (runs gameplay, saves)."
		if address in (13, 45):
			notes += " It lit with a hit on the top right target (105), which qualifies the glove flipper (run glove)."
		if address == 54:
			notes += " An insert under the eyes that are printed at the top of the brick wall reading Shoot the Boiler Room."
			extra_refs = (PHOTOGRAPH_SOURCE,)
		if address == 53:
			notes += " The screen of the television in front of the bullseye target. It blinked after a hit on the target (run gameplay)."
		if address in (14, 62):
			notes += " It lit with a ball in the left return lane (92) (run gates)."
		if address == 61:
			notes += " It shows that the kick save (7) in the left outlane is armed."
		if address in range(91, 98):
			notes += " One of the seven inserts of the nightmares, in a column in the middle of the playfield."
		notes += f" Placed at the retained table's {object_label(obj)}."
		extra = {"spatial": located(identifier, "emitter", (obj,))}
		refs += TABLE_REFS + extra_refs
		items.append(_device(identifier, LAMP_LABELS[address], "lamp", "pinmame.output.lamp", address, "used", refs, physical={"notes": notes}, **extra))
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
			"id": identifier, "label": label, "kind": kind, "actuators": [f"device.{slug(SOLENOID_LABELS[a])}" for a in actuators],
			"sensors": [f"switch.matrix-{s}" for s in sensors], "behavior": behavior, "provenance": provenance(*refs),
		}

	m = (RUNTIME_SOURCE, SCRIPT_SOURCE, CORE_SOURCE)
	return [
		mechanism(
			"mechanism.trough", "Outhole, trough and ball release", "kicker", [29, 28], [23, 22, 25],
			"Four balls (the power-up screen reads Install 4 Balls): three lie in the trough, which closes TROUGH (22), and the fourth waits on the OUTHOLE switch (23). At Start the ROM fires BALL RELEASE (28), which feeds the lead "
			"ball into the shooter lane; 22 opens, and the ROM fires OUTHOLE (29), which kicks the waiting ball into the trough, so that 22 closes again. The same happens after a drain: 28 first, then 29. The ball lies on the "
			"SHOOTER LANE ROLLOVER (25), and the player launches it with the plunger (runs gameplay, saves). The script runs three balls.",
			*m,
		),
		mechanism(
			"mechanism.shooter-lane-kicker", "Shooter lane kicker and lower right ball gate", "kicker", [9, 11], [25],
			"A second, electric way out of the shooter lane beside the player's plunger. For a multiball the ROM releases the second ball (28), opens the LOWER RIGHT BALL GATE (11) for 2.3 to 2.6 s and, as the ball "
			"closes 25, fires SHOOTER LANE KICKER (9) (runs gameplay, multiball). In the table the gate is a door at the right edge that turns by 24 degrees.",
			*m,
		),
		mechanism(
			"mechanism.boiler", "Boiler with a motor-driven door", "motorized", [24], [24, 34, 110, 100],
			"A vacuum-formed boiler at the rear right with a sliding door. The BOILER DOOR MOTOR (24) turns in one direction and slides the door open and shut; micro switches report MOTOR (BOILER CLOSED) 24 and MOTOR (BOILER OPEN) 34. In attract mode the ROM "
			"runs it until 24 closes. At Start it runs on, and after the first playfield switch of the ball it stops with 34 closed: the door is open in play. A ball that hits the "
			"shut door is seen by the BOILER DOOR opto (110), a ball that goes in by the BOILER TROUGH opto (100), from where a subway takes it to Freddy's head. 100 started the nightmare. Some 16 to 18 s after the "
			"nightmare's multiball began the ROM ran the motor again until the door was shut, and 1.6 s later, together with the coils of a ball search, until it was open (run boiler). The script's mechanism takes ten steps, with 24 at the first and 34 at the ninth.",
			*m, PHOTOGRAPH_SOURCE,
		),
		mechanism(
			"mechanism.freddys-head", "Freddy's head with a moving jaw and its upkicker", "toy", [15, 13], [80],
			"A moulded head at the rear, left of the middle, whose lower jaw FREDDY'S JAW (15) pulls down. The ROM pulses it 60 to 70 ms at a time, for example three times for a hit on the top center target (95). A ball from the boiler's subway comes to rest under the head on the HEAD "
			"UPKICKER opto (80); the ROM then fires FREDDYS HEAD UPKICKER (13) for 140 ms and the jaw for 403 ms together, so that Freddy spits the ball out. The flashers in the head (21) blink with the jaw (runs gameplay, gates).",
			*m, PHOTOGRAPH_SOURCE,
		),
		mechanism(
			"mechanism.top-left-gate", "Top left ball gate", "gate", [10], [90, 105],
			"A gate at the end of the top left lane. With the combo lit by the left return lane (92), a hit on the captive ball's target (105) opened it for 3.8 s (run gates), and it stayed open during a multiball (run multiball). The "
			"rules then light the centre jackpot shot. The TOP LEFT LANE opto (90) sees a ball in the lane. In the table the door turns between 245 and 285 degrees.",
			*m, RULES_SOURCE,
		),
		mechanism(
			"mechanism.left-upkickers", "Top left and bottom left upkicker", "kicker", [12, 14], [21, 20],
			"Two holes at the left that kick the ball up onto a ramp or wireform. The ROM shows the award first and then fires TOP LEFT UPKICKER (12) for 21 or BOTTOM LEFT UPKICKER (14) for 20; the switch opens as the ball leaves. 20 gives the mystery award "
			"(1... 2...) (runs gameplay, glove).",
			*m, RULES_SOURCE,
		),
		mechanism(
			"mechanism.glove-flipper", "Glove flipper and captive ball", "other", [25], [20, 105],
			"A flipper shaped as Freddy's glove at the left side. It works only while GLOVE FLIPPER RELAY (B, 25) is on, with the left flipper button. A hit on the captive ball's target (105) lights it; a ball in the bottom left "
			"upkicker then makes the ROM turn on 25 with the upkicker's coil (14), with the flasher 18 as the signal, for some 2 to 5 s (run glove). The player has that long to knock the ball off the ramp against the captive ball. The manual's parts page shows three balls behind the "
			"captive ball shield (item 18); the table has one.",
			*m, RULES_SOURCE, PHOTOGRAPH_SOURCE,
		),
		mechanism(
			"mechanism.kick-save", "Kick save in the left outlane", "kicker", [7], [102],
			"A kicker at the front end of the left outlane. While the KICK SAVE lamp (61) is lit, LEFT OUTLANE (102) makes the ROM fire KICK SAVE (7) and the ball goes back into play; the second time in a ball the ROM did not fire it (run saves). The TAKE THAT target "
			"(104) can light it again (rule sheet).",
			*m, RULES_SOURCE,
		),
		mechanism(
			"mechanism.claw-save", "Claw between the front flippers", "kicker", [8], [7],
			"Four claws on one shaft under the playfield that come up through four slots between the front flippers. With C-L-A-W complete (lamps 40-43), the CLAW SAVE BUTTON (7) makes the ROM fire CENTER CLAW KICKER (8) for 62 ms; a second press also worked (run saves). Nothing "
			"happens while the claw is not lit. The player has to time the press to the draining ball, and no switch reports whether it was caught.",
			*m, RULES_SOURCE, PHOTOGRAPH_SOURCE,
		),
		mechanism(
			"mechanism.drop-target-bank", "Three-target drop target bank", "drop_target_bank", [16], [17, 27, 37],
			"Three drop targets beside the lower bumper. With all three down the ROM fires BANK RESET (16); it does so too at power-up and before each ball (run gameplay). Each target holds its switch closed while it is down.",
			*m,
		),
		mechanism(
			"mechanism.cpu-fired-coils", "Pop bumpers, kicking rubbers and kicking targets", "other", [1, 2, 3, 4, 5, 6], [10, 11, 12, 13, 14, 15],
			"Two pop bumpers, the two slingshots over the front flippers and two single targets that kick the ball away, one at the left wall and one at the rear right. "
			"System 3 has no special-solenoid circuit: the CPU reads each switch and fires its coil (run gameplay), so a consumer drives only the switch. The script "
			"assigns no callbacks to these coils and kicks with its own physics.",
			*m, PHOTOGRAPH_SOURCE,
		),
		mechanism(
			"mechanism.flippers", "Three cabinet-wired flippers", "other", [32], [81, 82],
			"Of the four flippers (IPDB), three work whenever a ball is in play: two at the front and one higher on the right, which the script moves with the right button. The fuse list on an underside calls them BOTTOM LEFT, BOTTOM RIGHT and TOP RIGHT FLIPPER, and the fourth GLOVE FLIPPER. The cabinet "
			"buttons fire them while the GAME OVER RELAY (Q, 32) is energized, so no CPU "
			"driver appears for them in the solenoid test; PinMAME fabricates 45-48 from the buttons at 141 and 143 while 32 is on. The ROM reads the buttons at matrix switches 81 and 82, which core_updateSw copies from 143 and 141.",
			*m, VPM_LIBRARY_SOURCE, IDENTITY_SOURCE, PHOTOGRAPH_SOURCE,
		),
		mechanism(
			"mechanism.relays-and-cabinet", "Relays, knocker and coin meter", "other", [26, 31, 30, 27], [],
			"The LIGHTBOX RELAY (A, 26) switches the backbox lightbox illumination and the TILT RELAY (T, 31) the playfield G.I., which goes out "
			"while it is energized (PinMAME's System 3 init types them as the A and T relays). No game run energized 31. KNOCKER (30) is in the cabinet, and TICKET/COIN METER (27) drives an optional ticket dispenser or coin meter.",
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
	seed = freddy_register.load()
	if seed["machine_id"] != MACHINE_ID:
		raise RuntimeError("the Freddy photograph seed does not belong to this machine")
	return seed, freddy_register.measure(seed, normalized_points())


def apply_photographs(definition: dict[str, Any], result: dict[str, Any]) -> None:
	"""Validate every placement the photographs confirm. The coordinates stay the table's."""
	points = normalized_points()
	located_items = {
		item["id"]: (device, item) for collection in ("inputs", "outputs") for device in definition[collection]
		for item in (device.get("spatial") or {}).get("placements", [])
	}
	places = freddy_register.places(result)
	missing = sorted(set(places) - set(located_items))
	if missing:
		raise RuntimeError(f"Freddy photographs name unknown placements: {missing}")
	for name, place in places.items():
		device, item = located_items[name]
		(compared,) = [check["object"] for check in place["checks"] if "object" in check]
		if (item["x"], item["y"]) != points[compared]:
			raise RuntimeError(f"Freddy placement {name} is not at the object it was compared with")
		item["provenance"]["status"] = "validated"
		item["provenance"]["source_refs"].append(PHOTOGRAPH_SOURCE)
		if PHOTOGRAPH_SOURCE not in device["provenance"]["source_refs"]:
			device["provenance"]["source_refs"].append(PHOTOGRAPH_SOURCE)
		if all(other["provenance"]["status"] == "validated" for other in device["spatial"]["placements"]):
			device["spatial"]["status"] = "validated"
		subject = f"Placement {name.rsplit('.', 1)[1]} is confirmed" if len(device["spatial"]["placements"]) > 1 else "The position is confirmed"
		if "acts_on" in place:
			subject += f" as that of {place['acts_on']}, the part it acts on"
		table_offset = max(check["offset"] for check in place["checks"] if "object" in check)
		offsets = [check["offset"] for check in place["checks"] if "page" in check]
		device["physical"]["notes"] += (
			f" {subject}: a real playfield has its {place['opening']} there. The reads of {place['boards']} real playfield{'s' if place['boards'] > 1 else ''} and of the table's drawing agree within "
			f"{max(offsets):.4f}, and the table's object lies within {table_offset:.4f}."
		)


def build() -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Freddy: A Nightmare On Elm Street", "manufacturer": "Gottlieb", "year": 1994, "kind": "physical_pinball",
			"model_number": "744", "ipdb_id": 948, "opdb_id": "GRzB7-MD8ld",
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
	devices = definition["inputs"] + definition["outputs"]
	for field in ("id", "label"):
		values = [device[field] for device in devices if field == "id" or device["binding"]["group"] == "pinmame.output.lamp"]
		repeated = sorted({value for value in values if values.count(value) > 1})
		if repeated:
			raise RuntimeError(f"Freddy device {field}s are not unique: {repeated}")
	apply_photographs(definition, measured()[1])
	return definition


SPATIAL_BLOCKERS = [
	"Freddy Meter (lamps 103-107 and 113-117): no position is published. The table's ten lights stand 12 units behind its rear edge, while camera fits of two photographs put the meter in front of it, at x .49 to .91 and y .095 to .126, and differ "
	"from the table and from each other by up to .05. A second machine photographed from two heights with enough of the rear playfield in view would settle them.",
	"Sleep/awake LEDs (3-7): the board stands upright above the playfield. The manual's parts drawing places the five LEDs up to .03 from the table's lights, which all lie at one point. The original drawing, or a machine from two heights, would settle them.",
	"Flashers 18, 20, 21, 22 and 23: the two domes, the two bulbs in the head, the two on the boiler and the one in the house stand above the board, and the table's light for the boiler is one in its middle where the machine has two at its sides. "
	"Photographs of one machine's rear from two heights, with twelve or more known points each, would settle them.",
	"The front of the playfield: trough and outhole (22, 23, 28, 29), shooter lane rollover and kicker (25, coil 9), kick save (7) and claw (8). The scan ends before the apron, and the table's claw lies .02 behind the four slots of the real board. "
	"An underside taken square from below, with its harness tied back, would settle them.",
	"Kicking rubbers' contacts (12, 13): two leaf contacts stand behind each rubber, and the table has one wall for both.",
	"The outer two drop targets (17, 37), whose place in the bank's one slot the table has .02 to .03 off; the outer bullseye (26), which shares the inner target's object; the top left lane opto (90), a pair of openings "
	"of which the table has the middle; and the jaw (15).",
	"The boiler door's two micro switches (24, 34), which are placed at the door and not at the motor below it.",
	"Lamps 76 and 77, whose inserts are almost black on the scan, so that the two readers disagree about them. A lit machine photographed from above would settle them.",
	"Playfield G.I., emitters 3, 4, 5, 7, 8, 10, 11, 12, 13, 16 and 17 of the tilt relay (31): the table's light has no socket of the real board within .02, or only the scan's rim shows one. The real board has further sockets for which the table has no light, for example at "
	"(.063, .121), (.321, .205), (.174, .803) and (.706, .799).",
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
			"y": "y/2150; 0=rear/backglass, 1=apron/player",
		},
		"extraction": {"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "source_ref": VPX_EXTRACTION_SOURCE},
		"source_hashes": {"embedded_script_sha256": EMBEDDED_SCRIPT_SHA256, "table_sha256": TABLE_SHA256},
		"photograph_check": {"source_refs": [PHOTOGRAPH_SOURCE], **freddy_register.report(measured()[1])},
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
			"The second lights l<n>a of the inserts, l10In, l11In and l<n>d of the Freddy Meter, which follow the bound lights at the same places",
			"Further lights of the collection GI without a modelled bulb, or outside the playfield (cards, apron, glove and launch button lights), which only add to the picture",
			"GILeft6, which doubles GILeft10, and GIRight3GIB1 and GIRight3GIB2, which the script does not switch with the others or which double a neighbour",
			"Flasher objects, F17Lint, F19Lint, F17L, F19L, FLaneL12, FLaneL2, F25L1, Flash21 and Flash22b, which are render helpers beside the placed part",
			"Wall sw26, beside the target of which it is the outer plate",
		],
		"unresolved": sorted(unresolved),
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	check = report["photograph_check"]
	lines = [
		"# Freddy: A Nightmare on Elm Street (Gottlieb, 1994) spatial review",
		"",
		f"Status: {report['status']}. The machine record stays `partial` at `machines/partial/gottlieb/freddy-a-nightmare-on-elm-street-1994.json`; its spatial "
		f"dimension stays open because of the {len(report['blockers'])} blockers below.",
		"",
		f"The geometry source is the retained `{TABLE_FILENAME}`, SHA-256 `{TABLE_SHA256}`. Its embedded script (SHA-256 "
		f"`{EMBEDDED_SCRIPT_SHA256}`) binds every controller address as the pinned known-working script does. Bounds are `{TABLE_BOUNDS}`; "
		"every coordinate is x/952 and y/2150, rounded to at most six places. "
		"`evidence/excerpts/gottlieb.freddy-a-nightmare-on-elm-street.1994/vpx-table-objects.md` lists each placed object and its coordinate, and the curator's "
		"`verify_retained_table` re-derives every coordinate from the retained extraction.",
		"",
		"## Evidence decisions",
		"",
		"- Every published coordinate is that of a table object: the one the script binds to the address, or the one on which the part is projected. The script swaps the flashers 18 and 19; their notes say why "
		"the definition does not.",
		"- Coils, the trough switch, the boiler door's switches and the outer bullseye, which have no object of their own, are documented projections onto their mechanism's object.",
		f"- {len(check['measured']) + len(check['follow_a_measured_part'])} placements are validated by `tools/freddy_register.py`. The frame is the table's playfield picture, which its makers redrew and which is not made from the "
		"scan: the two differ in the printing and by up to .012 in place. Two readers marked the picture and a flat scan of a real bare playfield without table data. Four photographs show four other machines. Each real page is fitted "
		f"to the picture by inserts, holes, slots and printed details that both show. A placement counts if every mark and the table's object lie within {check['limit']} "
		"normalized of it, if the controls of at least one real page enclose it, and if two readers or two machines show it. A control closer than .02 to the placement takes no part in its check.",
		"- The pictures show where an insert, hole or slot is, not which lamp or switch belongs to it. For lamps that comes from the printed insert, the ROM's names and the script.",
		"- Controls dropped because they missed the fit: on `board-1.jpg` the right glove flipper insert, the right jackpot insert and the soul inserts 2 to 4; on `board-2.jpg` the two flipper bushings and the right jackpot insert; "
		"on `board-3.png` the final nightmare insert, which is cut off; on both readings of the scan the printed letter M of ROOM.",
		"",
		"## Measured on real playfields",
		"",
		"| Placement | x, y | Opening | Real playfields | Checks | Largest offset |",
		"| --- | --- | --- | --- | --- | --- |",
	]
	for name, item in check["measured"].items():
		lines.append(f"| `{name}` | {item['x']}, {item['y']} | {item['opening']} | {item['boards']} | {item['checks']} | {item['largest_offset']} |")
	lines += ["", "These take the place of the confirmed part they act on: " + ", ".join(f"`{coil}` ({part})" for coil, part in check["follow_a_measured_part"].items()) + ".", "", "## Explicit projections", ""]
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
		f"`author_ready` is refused because {len(report['unresolved'])} placements still rest on one community table's geometry, so "
		"`coverage.missing` is `[\"spatial_placement\"]`.",
		"",
	]
	return "\n".join(lines)


def generate(root: Path = ROOT) -> Path:
	stale = root / STALE_DEFINITION_PATH.relative_to(ROOT)
	if stale.exists():
		if STATUS != "author_ready":
			raise RuntimeError(f"refusing to replace the author-ready Freddy definition with a {STATUS} one: {stale}")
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
		raise RuntimeError(f"Freddy is recorded {STATUS} but a stale artifact exists at {STALE_DEFINITION_PATH}")
	definition = build()
	expected = canonical_bytes(definition)
	if not definition_path.is_file() or definition_path.read_bytes() != expected:
		raise RuntimeError(f"Freddy definition drifted from its deterministic curator: {definition_path}")
	if not seed_path.is_file() or seed_path.read_bytes() != expected:
		raise RuntimeError(f"Freddy seed is not byte-identical to the definition: {seed_path}")
	report = build_spatial_report(definition)
	report_path = root / SPATIAL_REPORT_PATH.relative_to(ROOT)
	markdown_path = root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT)
	if not report_path.is_file() or report_path.read_bytes() != canonical_bytes(report):
		raise RuntimeError(f"Freddy spatial report drifted from its deterministic curator: {report_path}")
	if not markdown_path.is_file() or markdown_path.read_text(encoding="utf-8") != render_spatial_report(report):
		raise RuntimeError(f"Freddy spatial review drifted from its deterministic curator: {markdown_path}")
	print("Freddy definition, seed, and spatial report match the deterministic curator.")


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
