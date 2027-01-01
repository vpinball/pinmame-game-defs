"""Curate Capcom's Pinball Magic (1995).

The record is built from committed inputs only: the manual tables transcribed under ``evidence/excerpts/capcom.pinball-magic.1995``,
the ROM's own test readings in ``tools/seeds/capcom/pinball-magic-1995-service-readings.json``, and the five spatial seeds that
``pinball_magic_spatial`` resolves. Names, part numbers and wiring are parsed from those files, so a transcription and the
record cannot drift apart.

Everything is written only when every placement is settled; ``--check`` refuses any drift.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
from functools import lru_cache
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
for path in (ROOT / "src", TOOLS):
	if str(path) not in sys.path:
		sys.path.insert(0, str(path))

import build_pinball_magic_runtime_evidence as runtime  # noqa: E402
import pinball_magic_spatial as spatial  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text  # noqa: E402

MACHINE_ID = "capcom.pinball-magic.1995"
DEFINITION_PATH = ROOT / "machines/author-ready/capcom/pinball-magic-1995.json"
PARTIAL_PATH = ROOT / "machines/partial/capcom/pinball-magic-1995.json"
SEED_PATH = ROOT / "tools/seeds/capcom/pinball-magic-1995.json"
KNOWLEDGE_PATH = ROOT / "knowledge/capcom/pinball-magic-1995.md"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/capcom/pinball-magic-1995.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/capcom/pinball-magic-1995.md"
EXCERPT_DIR = ROOT / "evidence/excerpts" / MACHINE_ID

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER = "controller-profile.pinmame-capcom"
IPDB = "ipdb.capcom.pinball-magic.1995"
MANUAL = spatial.MANUAL
BULLETINS = "service-bulletins.capcom.pinball-magic.1995"
TABLE = spatial.TABLE
SCRIPT = spatial.SCRIPT
EXTRACTION = "vpx-extraction.pinball-magic-208"
LIBRARY = "vpm-script-library.capcom-vbs-3-61"
SERVICE = "service-diagnostic.pinball-magic.pmv112"
GAMEPLAY = "runtime.pinball-magic.pmv112-games"
CALLOUTS = "drawing-callouts.pinball-magic-1995"
PHOTOS = spatial.PHOTOS
LAMP_VIDEO = spatial.LAMP_VIDEO
SOLENOID_VIDEO = spatial.SOLENOID_VIDEO
RESTORATION_VIDEO = "video.pinball-magic.restoration"
REPAIR_PAGE = "photos.pinball-magic.aaarpinball"

MANUAL_SHA256 = "f683913f04a835c911849c814af67f4f5c30575c2c260ae6443342b0ea46e328"
IPDB_PAGE_SHA256 = "55403a71e661ce8854eb984f0da17693c4ee1255800964413ddff40a855a05b0"
EXTERNAL_MANIFESTS = {
	"ipdb": "81ebfaadadd7c7b3090a791d2c7fcc64ddc2cee97e3b60049432e21f0b23b733",
	"bulletins": "6ce2cc650b8e1d91a1d02605107791e02278b1edd8ac364651b6f8169ca0c025",
	"pinside": "fc3196ddd6591848ab23bc56fafe0067c2fbb9b51beeb05bf267ce9c3dc41537",
	"aaarpinball": "ce1cf4a30989740d6252c00b6fd27a63de4d1466f32a0c302a644ff5c5bdc5cf",
	"video-lamp-test": "a73d758a1d1dc89798960aaa7ad9e8911c97c61d966864c5d9ff4898bbc06360",
	"video-solenoid-test": "a03182c89a7fc95286ae97018de930eed9f6fd60321c49c08fa6184c4ac420cb",
	"video-restoration-1": "bb587bcecae6a5f86f844331667be0cbd10957a02a56d8bd9ea17310d56a30e9",
}
VPM_CAPCOM_SHA256 = "03323ded224c5e67b0f7703978529889339e1fd7f73ebdd15002a4a6b794a95e"
TABLE_FILE = "Pinball Magic (Capcom 1995).vpx"
TABLE_SHA256 = "a664ed00b79508118c23dbd500e31c9b028edae34b07aeac8bce51c4799cb5d5"
SCRIPT_SHA256 = "a972c985dc3d8c0a231d2d1ac5db2c4e34a2c004c672613134bffbd2c920314e"
EXTRACTION_RELATIVE_PATH = spatial.EXTRACTION
EXTRACTION_MANIFEST_RELATIVE_PATH = Path("capcom/pinball-magic-1995/extracted-vpxtool.manifest.json")
EXTRACTION_MANIFEST_SHA256 = "c7f245d797430fc18e15aeba65be1632fe596f4be4f5aa69b0ce473940cef906"
EXTRACTION_FILE_COUNT = 1120
EXTRACTION_TOTAL_BYTES = 137082448
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2096"

INPUT, SOLENOID, LAMP = "pinmame.input.switch", "pinmame.output.solenoid", "pinmame.output.lamp"

DRIVERS = {
	"pmv112": (
		"identical",
		"Pinball Magic 1.0.12, the catalog's root driver: INITGAMEFF(pmv112, 1, ..., 0x9f3e), so it publishes the ROM's flipper-enable byte as solenoid 51. "
		"The retained table and every harness run used it.",
	),
	"pmv112r": (
		"compatible",
		"Pinball Magic Redemption 1.0.12 (source comment 'Redemption Version 1.0.12I'): INITGAMEFF with game number 2, whose switch mask and flippers equal game 1's, "
		"and the same solenoid 51. It has its own first program ROM pair and a fifth sound ROM, u31_v19i.bin. It is firmware for the same machine set up to give tickets: "
		"the manual describes one playfield and one set of parts, service bulletin 95-013a adds ticket dispenser support to the standard software too, and the standard ROM names "
		"switch 16 DISPENSER NOTCH. PinMAME publishes no dispenser output. Not run here.",
	),
}

# --- Switches ----------------------------------------------------------------------------------------------------------
# address: (label, construction, roles)
SWITCHES: dict[int, tuple[str, str, list[str]]] = {
	1: ("Coin Chute 1", "other", ["cabinet.coin.1"]), 2: ("Coin Chute 2", "other", ["cabinet.coin.2"]),
	3: ("Coin Chute 3", "other", ["cabinet.coin.3"]), 4: ("Coin Chute 4", "other", ["cabinet.coin.4"]),
	5: ("Left Flipper Button", "button", ["flipper.lower.left.button"]), 6: ("Right Flipper Button", "button", ["flipper.lower.right.button"]),
	7: ("Start Button", "button", ["cabinet.start"]), 8: ("Coin Door Open", "other", ["cabinet.coin-door"]),
	9: ("Coin Door Slam Tilt", "tilt", ["cabinet.slam-tilt"]), 10: ("Tilt Bob", "tilt", ["cabinet.tilt"]),
	11: ("Continue Button", "button", ["cabinet.buy-in"]),
	17: ("Miraculous Save (Left Outlane)", "other", []), 18: ("Left Inlane", "other", []), 19: ("Left Slingshot", "leaf", []),
	20: ("Left Flipper EOS", "leaf", []), 21: ("Right Flipper EOS", "leaf", []), 22: ("Right Slingshot", "leaf", []),
	23: ("Right Inlane", "other", []), 24: ("Right Outlane", "other", []),
	25: ("Lock Trunk Bottom", "opto", []), 26: ("Lock Trunk Center", "opto", []), 27: ("Lock Trunk Top", "opto", []),
	28: ("Genie Bottle Bottom", "opto", []), 29: ("Genie Bottle Center", "opto", []), 30: ("Genie Bottle Top", "opto", []),
	31: ("Extra Ball Target", "leaf", []), 33: ("Shooter Groove", "other", []), 34: ("Presto Changeo Target", "leaf", []),
	35: ("Vanishing Act (Under the Hat)", "opto", []), 36: ("Critic's Triangle Top", "other", []), 37: ("Critic's Triangle Bottom", "other", []),
	38: ("Right Orbit", "other", []), 40: ("Center Orbit", "other", []),
	41: ("Drop Target C", "microswitch", []), 42: ("Drop Target I", "microswitch", []), 43: ("Drop Target G", "microswitch", []),
	44: ("Drop Target A", "microswitch", []), 45: ("Drop Target M", "microswitch", []), 46: ("Upper Slingshot", "leaf", []),
	49: ("Left Ramp Entry", "microswitch", []), 51: ("Wand Entry", "microswitch", []), 52: ("Long Wireform Entry", "microswitch", []),
	57: ("Stage Elevator Bucket", "microswitch", []), 58: ("Stage Elevator Up", "microswitch", []), 59: ("Stage Elevator Down", "microswitch", []),
	60: ("Stage", "opto", []), 61: ("Stage Door Left", "opto", []), 62: ("Stage Door Right", "opto", []),
	65: ("Captive Ball Target", "leaf", []), 66: ("Spinner", "microswitch", []), 67: ("Wand Left", "microswitch", []), 68: ("Wand Right", "microswitch", []),
	69: ("Star Bumper", "leaf", []), 70: ("Standup Target Top", "other", []), 71: ("Standup Target Center", "other", []), 72: ("Standup Target Bottom", "other", []),
	73: ("Outhole", "microswitch", []), 74: ("Ball Trough Last to Fill", "opto", []), 75: ("Ball Trough Center", "opto", []), 76: ("Ball Trough Exit", "opto", []),
}
OPTOS = {25, 26, 27, 28, 29, 30, 35, 60, 61, 62, 74, 75, 76}
# The optos PinMAME's mask inverts. The two door optos are fitted, but this ROM does not use them and the mask leaves them out.
INVERTED = OPTOS - {61, 62}
PULSED = {1, 2, 3, 4, 19, 22, 31, 34, 46, 65, 66, 69, 70, 71, 72}
SWITCH_NOTES = {
	5: (
		"Under PinMAME a host presses this button through public 84: with keyboard handling off, core_updateSw copies the flipper column's left button bit into this switch every frame, "
		"so a direct write lasts at most one frame. Holding 84 fired 9 with 47 and 48."
	),
	6: (
		"Under PinMAME a host presses this button through public 82: with keyboard handling off, core_updateSw copies the flipper column's right button bit into this switch every frame, "
		"so a direct write lasts at most one frame. Holding 82 fired 10 with 45 and 46."
	),
	7: "With a credit and a full trough it starts the game: solenoids 6 and 19 fire.",
	8: "Closed while the door is open. Capcom.vbs toggles it from the self-test key; the service menu opens with it.",
	9: "After a tilt it returned the ROM to its attract mode.",
	10: "The third touch tilted the game ('TILT').",
	11: "The buy-in button: bulletin 95-016a names the adjustment ALLOW BUY IN. The retained table writes it from key 2.",
	17: "With the save lit the ROM fires 5, which kicks the ball back up; otherwise the ball drains.",
	19: "Two leaf contacts in parallel, one behind each end of the sling's rubber: the slingshot's parts list has two and photographs of two undersides show both.",
	22: "Two leaf contacts in parallel, one behind each end of the sling's rubber: the slingshot's parts list has two and photographs of two undersides show both.",
	25: "The manual counts LOCK TRUNK 1 to 3 from here. The first locked ball rests at it; the ROM then serves the next ball.",
	26: "The second locked ball rests here.", 27: "The third locked ball rests here; the ROM then opens the trunk with 1.",
	28: "The manual counts GENIE 1 to 3 from here. The lowest place of the trough under the bottle: a ball resting here is kicked out with 2.",
	29: "A ball passes it on its way down to 28; a second ball would wait here.", 30: "The upper end of the trough under the bottle; a ball from the hidden tunnel passes it first.",
	31: "Under the trunk, next to the bottle.", 33: "Closed while the ball rests in front of the plunger.",
	35: "A ball that runs under the magic hat blocks it and then falls into the hidden tunnel to the bottle, past 30, 29 and 28.",
	36: "In the critic's triangle, where the wand drops the ball.", 37: "In the critic's triangle, where the wand drops the ball.",
	38: "Where the orbit behind the stage comes back down at the right.", 40: "In the orbit behind the stage, at the right rear corner.",
	41: "Completing M-A-G-I-C fires 19.", 45: "Completing M-A-G-I-C fires 19.",
	46: "One leaf switch of the star bumper's kind: the manual prints STAR S, the ROM UPPER SLING.",
	49: "At the entrance of the left ramp. The ROM answers with the wand diverter (14).",
	51: "Where the ball comes under the hand. The ROM switches the magnets (20) on for about two seconds.",
	52: "Where the long wireform to the flippers begins, behind the stage. It completes the Magic Carpet Ride and the floating ball.",
	57: "Closed while a ball lies in the elevator's bucket.",
	58: (
		"A cam switch that the lift opens at the top of its travel and closes everywhere else: the ROM's Floating Ball test lights UP while it reads 0, and in a game the motor stops about "
		"a quarter of a second after the switch has closed again (adjustment B2-07, 265 ms of travel after the switch)."
	),
	59: "A cam switch that the lift opens at the bottom of its travel and closes everywhere else: the ROM's Floating Ball test lights DOWN while it reads 0. The motor stops as soon as the switch closes again (adjustment B2-08, 0 ms).",
	60: "The ball on the stage. The ROM opens the doors with 11 and kicks the ball out with 12.",
	61: "On the stage's opto board with the ball opto 60. ROM 1.0.12 calls the address UNUSED and PinMAME's mask leaves it out, so nothing acts on it; a host need not write it.",
	62: "On the stage's opto board with the ball opto 60. ROM 1.0.12 calls the address UNUSED and PinMAME's mask leaves it out, so nothing acts on it; a host need not write it.",
	65: "Behind the captive ball; each hit moves the row of six lamps on.", 66: "In the orbit behind the stage.",
	67: "One of the wand positioner's two limit switches, closed while the hand points at the trunk; the ROM's Magic Wand test lights LEFT with it. This is the wand's home position.",
	68: "One of the wand positioner's two limit switches, closed while the hand points at the critic's triangle; the ROM's Magic Wand test lights RIGHT with it.",
	70: "The manual counts the three as 3, 2, 1 from the rear. All three light the trunk lock and the miraculous save.", 71: "All three standups light the trunk lock and the miraculous save.",
	72: "All three standups light the trunk lock and the miraculous save.",
	73: "Closed by the ball in the outhole; the ROM answers with solenoid 7.",
	74: (
		"The manual names it BALL TROUGH 3, the ROM TROUGH LEFT. The third ball back closes it last, and the ROM repeats the eject pulse until it clears, so it is the place farthest from the exit; "
		"the next ball is served from 76."
	),
	75: "The place between the two others.",
	76: "The manual names it BALL TROUGH 1, the ROM TROUGH RIGHT. The place next to the trough's exit, where the ball waits for solenoid 6.",
}
SWITCH_EVENTS = {
	19: "LeftSlingShot, with vpmTimer.PulseSw", 22: "RightSlingShot, with vpmTimer.PulseSw", 46: "RightSlingShot1, with vpmTimer.PulseSw", 49: "the gate sw49", 51: "sw51a, where the ball drops under the hand",
	57: "the kicker Elevator", 58: "the elevator's timer, as 0 at the top", 59: "the elevator's timer, as 0 at the bottom", 60: "the kicker Stagein", 66: "Spinner", 67: "the wand's timer", 68: "the wand's timer",
	69: "Bumper1b", 73: "the kicker Drain", 74: "the kicker Slot3", 75: "the kicker Slot2", 76: "the kicker Slot1",
}
UNBOUND_SWITCHES = {20, 21, 61, 62}
FLIPPER_COLUMN = {
	81: ("Lower Right Flipper EOS Bit", "CORE_SWLREOSBIT, rewritten every frame by core_updateSw's end-of-stroke model."),
	83: ("Lower Left Flipper EOS Bit", "CORE_SWLLEOSBIT, rewritten every frame by core_updateSw's end-of-stroke model."),
	85: ("Upper Right Flipper EOS Bit", "Pinball Magic declares no upper flipper; nothing acts on it."),
	86: ("Upper Right Flipper Button Bit", "Pinball Magic declares no upper flipper; nothing acts on it."),
	87: ("Upper Left Flipper EOS Bit", "Pinball Magic declares no upper flipper; nothing acts on it."),
	88: ("Upper Left Flipper Button Bit", "Pinball Magic declares no upper flipper; nothing acts on it."),
}

# --- Solenoids ---------------------------------------------------------------------------------------------------------
SOLENOIDS: dict[int, tuple[str, str]] = {
	1: ("Lock Trunk Release", "coil"), 2: ("Genie Bottle Kicker", "coil"), 3: ("Left Slingshot", "coil"), 4: ("Right Slingshot", "coil"), 5: ("Miraculous Save Kicker", "coil"),
	6: ("Ball Trough Kicker", "coil"), 7: ("Outhole Kicker", "coil"), 8: ("Knocker", "coil"), 9: ("Left Flipper", "coil"), 10: ("Right Flipper", "coil"),
	11: ("Stage Doors", "coil"), 12: ("Stage Kicker", "coil"), 13: ("Stage Diverter", "coil"), 14: ("Wand Diverter", "coil"), 15: ("Star Bumper", "coil"),
	16: ("Upper Slingshot", "coil"), 17: ("Wand Motor", "motor"), 18: ("Stage Elevator Motor", "motor"), 19: ("MAGIC Drop Target Reset", "coil"), 20: ("Wand Magnets", "magnet"),
	21: ("Backbox Flasher 2", "flasher"), 22: ("Backbox Flasher 1", "flasher"), 23: ("Backbox Pinball Flasher", "flasher"), 24: ("Wand Flashers", "flasher"),
	25: ("Backbox Flasher 3", "flasher"), 26: ("Genie Flasher", "flasher"), 27: ("Matra Magna and Hand Flashers", "flasher"), 28: ("Packing Box and Magic Flashers", "flasher"),
	29: ("Spinner Flashers", "flasher"), 30: ("Stage Flasher", "flasher"), 31: ("Star Bumper Flasher", "flasher"), 32: ("Skill Shot and Cham Flashers", "flasher"),
}
BACKBOX_ONLY = {21, 22, 23, 25}
BOTH_PLACES = {24, 27, 28, 32}
SOLENOID_NOTES = {
	1: "Opens the sliding door at the lower end of the locked trunk. The ROM fired it in 0.2 second pulses, about every 1.4 seconds, once the third ball rested at 27. The manual's table prints PACKING BOX.",
	2: "Kicks a ball out of the trough under the bottle, back onto the playfield. Fires on 28.", 3: "Fires on 19.", 4: "Fires on 22.",
	5: "The kickback at the foot of the left outlane. Fires on 17 while the save is lit.",
	6: "Serves the ball at 76 into the shooter groove. The ROM repeats the pulse about once a second until 74 clears.", 7: "Fires when a ball reaches the outhole (73).",
	8: "In the backbox. The ROM fired it on the fifth hit of the captive ball.",
	9: "One coil with one driver: power stroke and hold are pulse widths of the same output. PinMAME repeats it at 47 and 48.", 10: "One coil with one driver: power stroke and hold are pulse widths of the same output. PinMAME repeats it at 45 and 46.",
	11: "Opens both doors of the stage and holds them open.", 12: "Kicks the ball on the stage out through the open doors, towards the star bumper. In the run the ROM fired it a third of a second after 11.",
	13: "The diverter at the top of the center ramp. At rest the ball runs onto the stage; fired, it turns the ball behind the stage into the elevator's bucket. The ROM switches it on while the floating ball is the next trick and off when the lift has raised the ball.",
	14: "The diverter at the rear where the left ramp ends. At rest the ball runs on behind the stage to the long wireform; fired, it turns the ball under the hand. In the runs the ROM fired it on 49 except for the third ball locked in a row, and let go when 51 closed. With hot wand coils it does not fire it (bulletin 95-007a).",
	15: "Fires on 69.", 16: "Fires on 46.",
	17: "A DC gear motor that swings the hand from one side to the other. The ROM stops it a few hundredths of a second after a limit switch (67 or 68) closes.",
	18: "A DC gear motor whose crank lifts and lowers the elevator's rod with the bucket and the floating ball. The ROM stops it by 58 and 59.",
	19: "Raises M, A, G, I and C. Fires when the bank is complete and at the start of every ball.",
	20: "Two coils in the hand, both on this one driver: the wand's parts list has two CL00100 1200T coils and wiring sheet 7 draws two. The solenoid table prints CL00109. They hold the ball under the hand.",
	21: "Backbox only.", 22: "Backbox only.", 23: "Backbox only.", 25: "Backbox only.",
	24: (
		"One lamp under the red dome behind the ramp at the left rear, one in the backbox. The solenoid table marks it as backbox only, but wiring sheet 7 draws a lamp on the playfield as well, the solenoid drawing has the "
		"dome, and in the solenoid test video the red dome lights with this step."
	),
	26: "One lamp in the left wall beside the bottle.", 27: "One lamp behind Matra Magna's round window, one in the backbox behind the hand.",
	28: "One lamp under the green dome beside the trunk, one in the backbox. In the solenoid test video the red dome stays dark with this step; the retained table lights both domes from it.",
	29: "Two lamps at the rear behind the spinner. In the solenoid test video two places light with this step.",
	30: "One #921 lamp with a blue filter in the stage's light panel, behind the same sign as lamp 115 (10 MILLION).", 31: "One lamp under the star bumper's dome.",
	32: "One lamp at the right edge below the skill shot's hat, one in the backbox.",
}
SOLENOID_ROLES = {8: ["cabinet.knocker"]}
SOLENOID_CALLBACKS = {
	1: "SolTrunk", 2: "SolGenie", 5: "SolKB", 6: "SolTroughOut", 7: "SolTroughIn", 8: "a knocker sound", 11: "SolStageDoors", 12: "SolStageKicker", 13: "SolStageDiverter", 14: "SolWandDiverter", 17: "SolWand", 18: "SolElevator",
	19: "DropReset", 20: "SolMag", 26: "SetLamp 176", 27: "SetLamp 177", 28: "SetLamp 178", 29: "SetLamp 179", 30: "SetLamp 180", 31: "SetLamp 181", 32: "SetLamp 182",
}
# Bulbs or coils on one address at the playfield, where more than one.
PLAYFIELD_QUANTITY = {20: 2, 29: 2}
VIRTUAL_SOLENOIDS: dict[int, tuple[str, str, list[str], str]] = {
	**{address: (f"Upper {side} Flipper {part} Mirror", "unused", ["internal.unused"], "Pinball Magic declares no upper flipper, so capcom.c clears this mirror; solenoids 11 and 12 drive other devices.")
	   for address, side, part in ((33, "Right", "Power"), (34, "Right", "Hold"), (35, "Left", "Power"), (36, "Left", "Hold"))},
	**{address: (f"Unused Platform Solenoid {address}", "unused", ["internal.unused"], "capcom.c never writes this address.") for address in (*range(37, 45), 49, 50)},
	45: ("Right Flipper Power Mirror", "used", ["internal.duplicate.mirror"], "A copy of solenoid 10, the right flipper."),
	46: ("Right Flipper Hold Mirror", "used", ["internal.duplicate.mirror"], "A copy of solenoid 10, the right flipper. core.vbs's sLRFlipper is 46; the retained table moves its flippers from the keys and has the callback commented out."),
	47: ("Left Flipper Power Mirror", "used", ["internal.duplicate.mirror"], "A copy of solenoid 9, the left flipper."),
	48: ("Left Flipper Hold Mirror", "used", ["internal.duplicate.mirror"], "A copy of solenoid 9, the left flipper. core.vbs's sLLFlipper is 48; the retained table moves its flippers from the keys and has the callback commented out."),
	51: ("Game On (Fast Flips)", "used", ["internal.diagnostic"], "The ROM's flipper-enable byte at 0x9f3e, published for both drivers (Capcom.vbs's GameOnSolenoid)."),
}

# --- Lamps -------------------------------------------------------------------------------------------------------------
LAMP_LABELS = {
	1: "Coin Door Lamps 1 and 2", 2: "Coin Door Lamps 3 and 4", 3: "Start Button", 4: "Continue Button", 5: "Left Inlane", 6: "Miraculous Save", 7: "Genie Bottle", 8: "Extra Ball", 9: "Right Outlane Jinx",
	12: "Right Inlane", 13: "Matra Magna Face", 14: "Matra Magna: Defeat the Magic Wand", 15: "Matra Magna: Triple Power Play", 16: "Matra Magna: Silence the Critics",
	17: "Captive Ball Lite Extra Ball", 18: "Captive Ball Advance Trick", 21: "Captive Ball Lite Showtime", 22: "Captive Ball Lite Spinner", 23: "Captive Ball Lite Loops", 24: "Captive Ball Red",
	25: "Color Ball Blue", 26: "Color Ball Green", 27: "Color Ball White", 30: "Color Ball Orange", 31: "Color Ball Yellow", 32: "Color Ball Red",
	33: "Hansen 3: Locked Ball Trick", 34: "Hansen 2: Sword Trick", 35: "Hansen 1: Float the Ball", 36: "The Great Hansen Face", 39: "Nostradamus 3: Vanish the World", 40: "Nostradamus Face",
	41: "Shaman 1: Swallow the Sword", 42: "Shaman 2: Disappearing Snakes", 43: "Shaman 3: Spell the Secret Word", 44: "Shaman Face", 45: "Encore (Shoot Again)", 47: "Nostradamus 1: Bend the Spoon", 48: "Nostradamus 2: Transform the Beasts",
	49: "Jadugar 3: Presto Changeo", 50: "Jadugar 2: Make Three Wishes", 51: "Jadugar 1: Magic Carpet Ride", 52: "Jadugar Face", 53: "Mystique 3: Levitate the Ball", 54: "Mister Mystique Face",
	57: "Kenzo 1: Linking Rings", 58: "Kenzo 2: Vanishing Elephant", 59: "Kenzo 3: Magic Eight", 60: "Kenzo Face", 61: "Mystique 1: Trunk Escape", 62: "Mystique 2: Nothing Up My Sleeve", 63: "Reappearing Ball",
	76: "Drop Target M", 77: "Drop Target A", 78: "Drop Target G", 79: "Drop Target I", 80: "Drop Target C", 81: "Magic Mayhem", 82: "Vanishing Act", 85: "Build Jackpot", 86: "Loop 2: Nothing Up My Sleeve",
	87: "Critic Rear", 88: "Critic Front", 89: "Magic Carpet Ride", 90: "Collect Jackpot", 91: "Silence the Critics", 94: "Morph Chamber Rear", 95: "Morph Chamber Center", 96: "Morph Chamber Front",
	97: "Ramp Sign Lock 2", 98: "Ramp Sign Trunk Escape", 99: "Ramp Sign Lock 1", 100: "Sword Trick", 103: "Super Spinner", 104: "Loop 1: Linking Rings", 108: "Unused Lamp Position 64B", 109: "Showtime", 112: "Bend the Spoon",
	113: "Stage Sign 1 Million", 114: "Stage Sign 3 Million", 115: "Stage Sign 10 Million", 116: "Stage Sign 4 Million", 117: "Stage Sign 2 Million", 118: "Wand Ring", 121: "Presto Changeo",
}
CABINET_LAMPS = {1, 2, 3, 4}
LAMP_ROLES = {1: ["cabinet.coin-door"], 2: ["cabinet.coin-door"], 3: ["cabinet.start-lamp"], 4: ["cabinet.buy-in-lamp"]}
UNUSED_LAMPS = {108}
DOUBLE_LAMPS = {1, 2, 10, 11, 13, 19, 20, 37, 38, 46, 55, 56, 64, 65, 66, 74, 83}
# Cells where the manual's printed matrix names another lamp than the ROM's Lamp Test, wiring sheets 9 and 10 and the lamp test video.
MATRIX_DIFFERS = {17, 18, 21, 22, 23, 24, 33, 34, 35, 36, 41, 42, 43, 44, 49, 50, 51, 52, 57, 58, 59, 60, 97, 99, 105, 106, 107, 114, 115, 117}
LAMP_NOTES = {
	1: "Two lamps on one address.", 2: "Two lamps on one address.",
	13: "Two lamps behind the round window, left and right.", 28: "Wiring sheet 9 prints two lamps (A&B) here; the ROM's name has no AB, and the lamp test video and both undersides show one.",
	29: "Wiring sheet 9 prints two lamps (A&B) here; the ROM's name has no AB, and the lamp test video shows one.",
	105: "Wiring sheet 10 names it MAIN RAMP GI 1.", 106: "Wiring sheet 10 names it MAIN RAMP GI 2.", 107: "Wiring sheet 10 names it PRESTO CHANGEO GI.",
	45: "Wiring sheet 9 names it SHOOT AGAIN.", 63: "Wiring sheet 9 names it BALL SAVER.",
	115: "The large white dome in the middle of the sign. The stage flasher (solenoid 30) sits behind the same dome.",
	118: "A #44 mini bayonet lamp with a green filter in the ring on the hand; it turns with the hand.",
}
for _address in (25, 26, 27, 30, 31, 32):
	LAMP_NOTES[_address] = "One of six #555 lamps with colour filters under the clear colour ball."
for _address in (94, 95, 96):
	LAMP_NOTES[_address] = "In front of the three standup targets, one lamp for each."
# Lamp types the manual's own pages name: address -> (part, bulb, where the manual lists it).
LAMP_PARTS: dict[int, tuple[str, str, str]] = {
	13: ("LP00100", "555", "the Matra Magna lamp assembly A0011400, PDF page 67"),
	**{address: ("LP00100", "555", "the captive ball lamp board A0016800, PDF page 69") for address in (17, 18, 21, 22, 23, 24)},
	**{address: ("LP00100", "555", "the color ball assembly A0010600, PDF page 66") for address in (25, 26, 27, 30, 31, 32)},
	**{address: ("LP00100", "555", "the drop target lamp board A0011600, PDF page 67") for address in range(76, 81)},
	**{address: ("LP00100", "555", "the morph chamber lamp board A0011700, PDF page 68") for address in (94, 95, 96)},
	**{address: ("LP00100", "555", "the trunk escape lamp assembly A0010300, PDF page 68") for address in (97, 98, 99)},
	**{address: ("LP00106", "555", "the stage assembly A-00156, PDF page 85") for address in range(113, 118)},
	118: ("LP00104", "44", "the wand assembly A-00210, PDF page 95"),
}


def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Pinball Magic retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest",
		"version": 1,
		"files": [{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)} for path in paths],
	}


def configured_vpx_sources_root() -> Path:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained Pinball Magic extraction")
	return Path(value).expanduser().resolve()


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"Pinball Magic retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)):
		raise RuntimeError(f"Pinball Magic retained extraction manifest does not match the files under {source_root / EXTRACTION_RELATIVE_PATH}")
	identity = (len(actual["files"]), sum(int(item["size"]) for item in actual["files"]), hashlib.sha256(canonical_bytes(actual)).hexdigest())
	if identity != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise RuntimeError(f"Pinball Magic retained extraction identity mismatch: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")
	return actual


def write_extraction_manifest(source_root: Path) -> Path:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	write_json(manifest_path, build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH))
	return manifest_path


# --- Parsed inputs -----------------------------------------------------------------------------------------------------
def _rows(stem: str) -> list[list[str]]:
	"""The body rows of every table in an excerpt."""
	rows, body = [], False
	for line in (EXCERPT_DIR / f"{stem}.md").read_text(encoding="utf-8").splitlines():
		if not line.startswith("|"):
			body = False
		elif set(line) <= set("|-: "):
			body = True
		elif body:
			rows.append([cell.strip() for cell in line.strip("|").split("|")])
	return rows


@lru_cache(maxsize=None)
def manual_switches() -> dict[int, list[str]]:
	"""Public switch -> the manual table's row for it; a printed range is repeated for each number in it."""
	result: dict[int, list[str]] = {}
	for row in _rows("switch-locations"):
		match = re.fullmatch(r"\*?(\d+)(?:-(\d+))?", row[0])
		if not match:
			raise RuntimeError(f"unexpected Pinball Magic switch reference {row[0]!r}")
		first, last = match.groups()
		for address in range(int(first), int(last or first) + 1):
			if address in result:
				raise RuntimeError(f"the manual's switch table names {address} twice")
			result[address] = row
	return result


@lru_cache(maxsize=None)
def manual_solenoids() -> dict[int, list[str]]:
	return {int(row[0]): row for row in _rows("solenoid-locations")}


@lru_cache(maxsize=None)
def manual_lamps() -> dict[int, str]:
	"""Public lamp -> the name printed in its cell of the manual's lamp matrix tables."""
	return {("AB".index(row[0]) * 8 + int(row[1]) - 1) * 8 + int(row[2]): row[3] for row in _rows("lamp-table")}


@lru_cache(maxsize=None)
def backbox_lamps() -> dict[str, list[tuple[str, str, str]]]:
	"""The ROM's backbox lamp name -> (location, designator, part) of each of its bulbs on the backbox lamp board."""
	result: dict[str, list[tuple[str, str, str]]] = {}
	for location, designator, _, board_part, _, _, _ in _rows("backbox-lamps"):
		if match := re.fullmatch(r"L(\d+)", designator):
			result.setdefault(f"BB {match[1]}", []).append((location, designator, board_part))
		elif match := re.fullmatch(r"L(?:BD|D[AB])(\d)", designator):
			result.setdefault(f"BB {match[1]}AB", []).append((location, designator, board_part))
	return result


@lru_cache(maxsize=None)
def rom_readings() -> dict[str, dict[int, str]]:
	seed = runtime.load_seed()
	return {test: {item["public"]: item["reading"] for item in seed[test]} for test in ("switch_test", "solenoid_test", "lamp_test")}


def switch_wiring(address: int) -> dict[str, Any]:
	match = re.fullmatch(r".+ / (\d+)\) (\S+)", rom_readings()["switch_test"][address])
	if not match or int(match[1]) != address:
		raise RuntimeError(f"unexpected Pinball Magic switch reading for {address}")
	return {"drive_wire": match[2]}


def solenoid_wiring(address: int) -> dict[str, Any]:
	match = re.fullmatch(r"S(\d\d) - .+? / (\S+) (J\S+) / (\S+) PWR (\d+)V", rom_readings()["solenoid_test"][address])
	if not match or int(match[1]) != address:
		raise RuntimeError(f"unexpected Pinball Magic solenoid reading for {address}")
	return {"control_wire": match[2], "control_connection": match[3], "power_wire": match[4], "nominal_voltage_v": int(match[5]), "voltage_type": "dc"}


def lamp_reading(address: int) -> tuple[str, dict[str, Any]]:
	match = re.fullmatch(r"(\d\d[AB]) - (.+?) / COL-SM\d[AB] (\S+) (\S+) / ROW-M\d[AB] (\S+) (\S+)", rom_readings()["lamp_test"][address])
	if not match:
		raise RuntimeError(f"unexpected Pinball Magic lamp reading for {address}")
	return match[2], {"drive_connection": match[3], "drive_wire": match[4], "return_connection": match[5], "return_wire": match[6]}


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-")


def provenance(*source_refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(source_refs))}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*source_refs)}


def switch_id(address: int) -> str:
	if address <= 16:
		return f"switch.cabinet-{address}"
	if address <= 80:
		return f"switch.matrix-{address}"
	return f"switch.flipper-column-{address}" if address <= 88 else f"switch.unused-column-10-{address}"


def solenoid_id(address: int) -> str:
	return f"device.{slug((SOLENOIDS.get(address) or VIRTUAL_SOLENOIDS[address])[0])}"


def lamp_id(address: int) -> str:
	return f"lamp.matrix-{address}" if address <= 128 else f"lamp.diag-{address}" if address <= 130 else f"lamp.unused-{address}"


def device_ids() -> dict[tuple[str, int], str]:
	"""(kind, public address) -> device identifier."""
	return {
		**{("switch", address): switch_id(address) for address in range(1, 97)},
		**{("solenoid", address): solenoid_id(address) for address in range(1, 52)},
		**{("lamp", address): lamp_id(address) for address in range(1, 137)},
	}


@lru_cache(maxsize=1)
def placements() -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	rows, results = spatial.resolve(device_ids())
	weak = sorted(name for name, row in rows.items() if row["status"] != "validated")
	if weak:
		raise RuntimeError(f"Pinball Magic placements without a settled position: {weak}")
	return rows, results


def located(kind: str, address: int) -> tuple[dict[str, Any], str, tuple[str, ...]]:
	"""The spatial record of one device, the sentence that says how it was settled, and its sources."""
	rows = [(name, row) for name, row in placements()[0].items() if row["device"] == (kind, address)]
	items = [
		{"id": name, "role": name.removeprefix(device_ids()[(kind, address)] + ".").split(".")[0], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": provenance(*row["refs"])}
		for name, row in rows
	]
	sentences = list(dict.fromkeys(spatial.sentence(row) for _, row in rows))
	note = f"Placement: {sentences[0]}." if len(sentences) == 1 else "Placements: " + " ".join(f"({index}) {text}." for index, text in enumerate(sentences, start=1))
	return {"status": "validated", "placements": items}, note, tuple(ref for _, row in rows for ref in row["refs"])


def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], notes: str, **extra: Any) -> dict[str, Any]:
	physical = {**extra.pop("physical", {}), "notes": notes}
	namespace = {INPUT: "pinmame.switch", SOLENOID: "pinmame.solenoid", LAMP: "pinmame.lamp"}[group]
	return {
		"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": [{"namespace": namespace, "value": str(address)}],
		"availability": availability, "provenance": provenance(*refs), "physical": physical, **extra,
	}


# The playfield and cabinet switches whose effect the retained games show, beside the tests.
PLAYED_SWITCHES = {1, 5, 6, 7, 9, 10, *range(17, 20), *range(22, 32), *range(33, 39), *range(40, 47), 49, 51, 52, *range(57, 61), *range(65, 77)}


def input_devices() -> list[dict[str, Any]]:
	items = []
	for address in range(1, 81):
		rom = rom_readings()["switch_test"][address]
		identifier, cabinet, row = switch_id(address), address <= 16, manual_switches()[address]
		if address not in SWITCHES:
			notes = f"No switch is fitted: the manual's table prints '{row[0]} {row[1]}', and the ROM's Switch Test names it '{rom}'."
			refs = (MANUAL, SERVICE)
			if address == 16:
				notes = (
					f"Not fitted to the standard machine: the manual's table prints '{row[0]} {row[1]}'; the ROM's Switch Test names it '{rom}', for the notch of an optional ticket dispenser, "
					"which software from version 1.03 on supports (bulletin 95-013a). No source says whether the notch contact rests open."
				)
				refs += (BULLETINS,)
			items.append(_device(
				identifier, "Dispenser Notch (Not Fitted)" if address == 16 else f"Unused {'Cabinet' if cabinet else 'Matrix'} Position {address}", "switch", INPUT, address, "unused", refs, notes,
				spatial=not_applicable("unused", MANUAL),
			))
			continue
		label, construction, roles = SWITCHES[address]
		refs = (MANUAL, SERVICE, CORE)
		physical: dict[str, Any] = {"switch_type": construction}
		if cabinet:
			physical["location"] = "cabinet"
		if row[2] != "**":
			physical["part_number"] = row[2]
		if address in (19, 22):
			physical["quantity"] = 2
			refs += (PHOTOS, REPAIR_PAGE)
		notes = f"Manual switch table: '{row[0]} {row[1]}'" + (f", {row[2]}" if row[2] != "**" else "") + f". ROM Switch Test: '{rom}'."
		if address in INVERTED:
			notes += " Opto: the receiver conducts while the beam is clear. PinMAME's mask inverts the address, so a public 1 means a blocked beam, which is the state to write while a ball is there."
		if address <= 4:
			notes += " It belongs to the coin mechanism ('not serviced separately'). Capcom.vbs pulses it from the coin key."
			refs += (LIBRARY,)
		if SWITCH_NOTES.get(address):
			notes += " " + SWITCH_NOTES[address]
		if address in PLAYED_SWITCHES:
			refs += (GAMEPLAY,)
		if address == 8:
			refs += (LIBRARY,)
		if address == 11:
			refs += (BULLETINS,)
		extra: dict[str, Any] = {"wiring": switch_wiring(address), "normally_closed": address in OPTOS, "pulse": address in PULSED}
		if roles:
			extra["roles"] = roles
		if cabinet:
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		else:
			if address in (20, 21):
				notes += " The retained table does not set it. The end-of-stroke contact tells the CPU that the flipper is up; a recreation needs no more than that."
			elif address in SWITCH_EVENTS:
				notes += f" The retained table sets it from {SWITCH_EVENTS[address]}."
			extra["spatial"], sentence, placement_refs = located("switch", address)
			notes += " " + sentence
			refs += placement_refs + (() if address in UNBOUND_SWITCHES else (SCRIPT,))
		items.append(_device(identifier, label, "switch", INPUT, address, "optional" if address in (61, 62) else "used", refs, notes, physical=physical, **extra))
	for address in range(81, 89):
		if address in (82, 84):
			side, button, coils = ("Right", 6, "10 with 45 and 46") if address == 82 else ("Left", 5, "9 with 47 and 48")
			items.append(_device(
				switch_id(address), f"{side} Flipper Button Host Input", "virtual", INPUT, address, "used", (CORE, GAMEPLAY, LIBRARY),
				f"A host presses the {side.lower()} flipper button here: core_updateSw copies this bit of PinMAME's flipper column into matrix switch {button} (switch.cabinet-{button}) every frame. "
				f"Capcom.vbs writes it from the flipper key; holding it fired solenoid {coils}. No ROM reads the column itself.",
				spatial=not_applicable("virtual", CORE),
			))
			continue
		label, note = FLIPPER_COLUMN[address]
		items.append(_device(
			switch_id(address), label, "virtual", INPUT, address, "unused", (CORE,), f"PinMAME's flipper column. {note} No Capcom circuit is behind it and no ROM reads the column.", spatial=not_applicable("virtual", CORE),
		))
	for address in range(89, 97):
		items.append(_device(
			switch_id(address), f"Unused Platform Switch Column 10 Position {address}", "virtual", INPUT, address, "unused", (CORE,),
			"Internal column 10 exists only because PinMAME reserves 12 columns; no Capcom driver reads or writes it.", spatial=not_applicable("virtual", CORE),
		))
	return items


def solenoid_outputs() -> list[dict[str, Any]]:
	items = []
	for address in range(1, 33):
		rom, row = rom_readings()["solenoid_test"][address], manual_solenoids()[address]
		label, kind = SOLENOIDS[address]
		physical: dict[str, Any] = {}
		if row[2] != "**":
			physical["part_number"] = row[2] if address != 20 else "CL00100"
		elif address not in BACKBOX_ONLY:
			physical["part_number"] = "LP00106" if address == 30 else "LP00101"
		if address in PLAYFIELD_QUANTITY:
			physical["quantity"] = PLAYFIELD_QUANTITY[address]
		mirrors = {9: ", with its mirrors 47 and 48", 10: ", with its mirrors 45 and 46"}.get(address, "")
		notes = f"Manual solenoid table: '{row[1]}'" + (f", {row[2]}" if row[2] != "**" else "") + f". ROM Solenoid Test: '{rom}'; it fired exactly this address{mirrors}. {SOLENOID_NOTES[address]}"
		refs: tuple[str, ...] = (MANUAL, SERVICE, CORE)
		if kind == "flasher":
			notes += " PinMAME types 21-32 as #89 bulbs; the manual's lamps on circuit boards are #906, the hardwired ones #89."
			refs += (SOLENOID_VIDEO,)
		if address in SOLENOID_CALLBACKS:
			notes += f" Retained script: {SOLENOID_CALLBACKS[address]}."
		elif address in (9, 10):
			notes += " The retained script moves its flipper from the key, not from this output."
		else:
			notes += " The retained script binds nothing to it" + ("; its slingshots and bumper kick on their own." if kind == "coil" else ".")
		refs += (SCRIPT,)
		if kind != "flasher":
			refs += (GAMEPLAY,)
		if address == 14:
			refs += (BULLETINS,)
		extra: dict[str, Any] = {"wiring": solenoid_wiring(address)}
		if address == 8 or address in BACKBOX_ONLY:
			physical["location"] = "backbox"
			extra["roles"] = SOLENOID_ROLES.get(address, ["cabinet.backbox-flasher"])
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		else:
			extra["spatial"], sentence, placement_refs = located("solenoid", address)
			notes += " " + sentence
			refs += placement_refs
		items.append(_device(solenoid_id(address), label, kind, SOLENOID, address, "used", refs, notes, physical=physical, **extra))
	for address in range(33, 52):
		label, availability, roles, note = VIRTUAL_SOLENOIDS[address]
		refs = (CORE,) + ((GAMEPLAY, SERVICE) if 45 <= address <= 48 else ()) + ((SCRIPT, LIBRARY) if address in (46, 48, 51) else ())
		items.append(_device(solenoid_id(address), label, "virtual", SOLENOID, address, availability, refs, note, roles=roles, spatial=not_applicable("virtual", CORE)))
	return items


def lamp_label(address: int) -> str:
	if address in LAMP_LABELS:
		return LAMP_LABELS[address]
	name = lamp_reading(address)[0]
	if match := re.fullmatch(r"BB (\d+)(AB)?", name):
		return f"Backbox Lamps {match[1]}A and {match[1]}B" if match[2] else f"Backbox Lamp {match[1]}"
	if match := re.fullmatch(r"GI (\d+)(AB)?", name):
		return f"G.I. {match[1]}" + (" A and B" if match[2] else "")
	raise RuntimeError(f"no label for lamp {address}, {name!r}")


def lamp_outputs() -> list[dict[str, Any]]:
	items = []
	for address in range(1, 129):
		name, wiring = lamp_reading(address)
		matrix = f"{(address - 1) % 64 // 8 + 1}{(address - 1) % 8 + 1}{'A' if address <= 64 else 'B'}"
		backbox, physical = name.startswith("BB "), {}
		if address in DOUBLE_LAMPS:
			physical["quantity"] = 2
		notes = f"ROM Lamp Test: '{matrix} - {name}'. Manual lamp matrix {matrix[2]}, column {matrix[0]}, row {matrix[1]}: '{manual_lamps()[address]}'."
		if address in MATRIX_DIFFERS:
			notes += " That table orders this column differently; the ROM's Lamp Test, the wiring sheets and the lamp test video agree on the name used here."
		if address in LAMP_PARTS:
			part, bulb, where = LAMP_PARTS[address]
			physical["part_number"] = part
			notes += f" A #{bulb} lamp in {where}."
		if address in LAMP_NOTES:
			notes += " " + LAMP_NOTES[address]
		refs: tuple[str, ...] = (MANUAL, SERVICE)
		extra: dict[str, Any] = {"wiring": wiring}
		if address in UNUSED_LAMPS:
			items.append(_device(lamp_id(address), lamp_label(address), "lamp", LAMP, address, "unused", refs, notes + " No lamp is fitted: the ROM, the manual and wiring sheet 10 all leave the position empty.", spatial=not_applicable("unused", MANUAL), **extra))
			continue
		if address in CABINET_LAMPS or backbox:
			physical["location"] = "backbox" if backbox else "cabinet"
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL)
			extra["roles"] = ["cabinet.backbox-lamp"] if backbox else LAMP_ROLES[address]
			if backbox:
				bulbs = backbox_lamps()[name]
				physical["part_number"] = bulbs[0][2]
				notes += " On the backbox lamp board: " + " and ".join(f"{designator} at location {location}" for location, designator, _ in bulbs) + "."
		else:
			extra["spatial"], sentence, placement_refs = located("lamp", address)
			notes += " " + sentence
			refs += placement_refs + (SCRIPT,)
			if address == 29:
				refs += (RESTORATION_VIDEO,)
		items.append(_device(lamp_id(address), lamp_label(address), "lamp", LAMP, address, "used", refs, notes, physical=physical, **extra))
	for address, board in ((129, "CPU"), (130, "Sound")):
		items.append(_device(
			lamp_id(address), f"{board} Board Diagnostic LED", "lamp", LAMP, address, "used", (CORE,), f"The {board.lower() if board == 'Sound' else board} board's diagnostic LED, which PinMAME publishes in the column after the two lamp matrices.",
			physical={"location": "backbox"}, roles=[f"service.{board.lower()}-diagnostic"], spatial=not_applicable("cabinet_or_service", CORE),
		))
	for address in range(131, 137):
		items.append(_device(
			lamp_id(address), f"Unused Diagnostic Column Position {address}", "virtual", LAMP, address, "unused", (CORE,), "The rest of the diagnostic LED column; PinMAME gives it no output type and never writes it.", spatial=not_applicable("virtual", CORE),
		))
	return items


def displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd", "label": "128x32 dot-matrix display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32,
		"spatial": not_applicable("cabinet_or_service", CORE, MANUAL), "provenance": provenance(CORE, MANUAL, SERVICE),
	}]


def mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, actuators: list[int], sensors: list[int], behavior: str, *refs: str) -> dict[str, Any]:
		return {
			"id": f"mechanism.{identifier}", "label": label, "kind": kind, "actuators": [solenoid_id(item) for item in actuators],
			"sensors": [switch_id(item) for item in sensors], "behavior": behavior, "provenance": provenance(*refs),
		}

	return [
		mechanism("outhole-and-trough", "Outhole and Ball Trough", "kicker", [7, 6], [73, 74, 75, 76, 33], (
			"A drained ball closes the outhole's micro switch (73) and the outhole coil (7) kicks it into a three-ball trough. Three optos sense the trough, 76 at the exit, then 75 and 74. The trough coil (6) serves the ball at 76 into the "
			"shooter groove (33), where the player plunges it. Start with a credit and a full trough fires 6 and 19. The ROM repeats the pulse of 6 about once a second until 74 clears."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("miraculous-save", "Miraculous Save Kickback", "kicker", [5], [17], (
			"A kickback at the foot of the left outlane. All three standups (70 to 72) light the save; the ROM then fires 5 when 17 closes, and the ball goes back up. Without the save the ball drains."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("locked-trunk", "Locked Trunk", "kicker", [1], [25, 26, 27], (
			"The trunk holds up to three balls in a row behind a sliding door at its lower end. They come from the magic wand in its left position, roll past 27 and 26 and rest at 25, 26 and 27 in turn. After the first and the second the ROM serves the next ball with 6; when the third "
			"rests at 27 it pulses 1, which opens the door, until the balls have left. The three standups or the five MAGIC targets light the lock. The door closes by its spring."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("genie-bottle", "Genie Bottle and Hidden Tunnel", "kicker", [2], [35, 30, 29, 28], (
			"A short trough under the bottle with three optos, 30 at the upper end, 29, and 28 at the lower one, where the ball rests. Coil 2 kicks it back onto the playfield; the ROM fires it when 28 is blocked and repeats it until the ball has left. A ball can enter the bottle from the playfield. "
			"A ball that drops into the magic hat, as the skill shot, or runs under the hat and blocks 35, falls below the playfield and rolls through the hidden tunnel into the same trough. It can hold more than one ball."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("stage-diverter-and-elevator", "Stage Diverter, Elevator and Floating Ball", "motorized", [13, 18], [57, 58, 59, 52], (
			"The center ramp leads to a diverter in front of the stage. With 13 off the ball runs onto the stage. With 13 on it goes behind the stage into the bucket of an elevator and closes 57. A gear motor (18) turns a crank that lifts and lowers a rod; the rod carries the bucket, and with it the floating "
			"ball, a dummy that seems to rise over the stage. The motor runs one way only. Two cam switches report the ends: 58 opens at the top, 59 at the bottom, both are closed in between. While Float the Ball is the next trick the ROM holds 13 and lowers the lift. Two seconds after 57 closes it opens the doors (11), "
			"another two seconds later it runs 18 until just after the top, and then lets 13 and 11 go. The bucket tips the ball onto the long wireform (52), which completes the trick. At power-up the ROM runs the motor to the top, so a recreation has to write 58 and 59. "
			"The adjustments B2-07 and B2-08 set the travel after the switches."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT, BULLETINS),
		mechanism("stage", "Stage Doors and Kicker", "kicker", [11, 12], [60, 61, 62], (
			"A ball on the stage blocks the opto 60. One coil (11) opens both doors and holds them, and a third of a second later the kicker (12) throws the ball out towards the star bumper. The doors close by themselves. The manual fits two door optos as well, 61 and 62, but ROM 1.0.12 does not read them."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT, REPAIR_PAGE),
		mechanism("wand-diverter", "Wand Diverter", "diverter", [14], [49, 51], (
			"A paddle at the rear where the left ramp ends. At rest it lets the ball run on behind the stage to the long wireform and the flippers. Coil 14 turns it, and the ball runs under the hand past 51. The ROM fires 14 when 49, the ramp's entrance, closes, and lets go when 51 does; in the run it did not for the third ball locked in a row. It stops doing so for some "
			"minutes when the wand's magnets have run hot; the long wireform (52) then completes Silence the Critics and the locks are not allowed."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT, BULLETINS),
		mechanism("magic-wand", "Magic Wand", "motorized", [17, 20], [51, 67, 68], (
			"A hand with a wand on a pivot at the rear, beside the end of the left ramp. Two magnet coils (20, one driver) hold the ball under it, and a gear motor (17) swings it. 67 closes with the hand over the trunk, its home position, 68 over the critic's triangle. The ROM runs 17 until the wanted switch closes and a little longer. "
			"When a ball passes 51 it switches 20 on for about two seconds: the ball crosses the gap along the wand and drops into the trunk (hand left) or the critic's triangle (hand right). In the second case the manual has the right flipper button drop the ball. Lamp 118 in the hand's ring was lit, at the latest, when the magnets came on, "
			"and went dark with them. At power-up the ROM drives the wand once to and fro. The retained table turns HandP between 42 and -22 degrees, with the switches beyond 38 and -18 degrees, and carries the ball on a ramp instead of by magnetism."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT, BULLETINS),
		mechanism("magic-drop-bank", "M-A-G-I-C Drop Target Bank", "drop_target_bank", [19], [45, 44, 43, 42, 41], (
			"Five drop targets, M (45), A (44), G (43), I (42) and C (41), each with a micro switch that is closed while the target is down. One coil (19) raises all five. The ROM fires it when the last target falls and at the start of every ball."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("critics-triangle", "Critic's Triangle", "other", [], [36, 37], (
			"A raised triangular lane right of the middle where the wand drops the ball from its right position. Two rollovers, 36 towards the rear and 37 towards the front, each with a critic's lamp (87 and 88). Nothing drives it; the ball leaves it by gravity."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("captive-ball", "Captive Ball", "other", [], [65], (
			"A ball in a short lane in front of a leaf target (65). Each hit moves a row of six lamps on: loops, spinner, showtime, advance trick and extra ball. Nothing drives it."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("orbit-and-spinner", "Orbit and Spinner", "other", [], [40, 66, 38], (
			"The orbit behind the stage has the spinner (66) at the left, a rollover in the right rear corner (40) and another where it comes back down at the right (38). Nothing drives it."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
	]


def drivers() -> list[dict[str, Any]]:
	by_id = {record["id"]: record for record in load_json(ROOT / "catalog/pinmame.json")["drivers"]}
	items = []
	for driver_id, (compatibility, notes) in DRIVERS.items():
		record = by_id[driver_id]
		item = {key: record[key] for key in ("id", "description", "year", "manufacturer", "flags", "clone_of") if record.get(key) is not None}
		items.append({**item, "physical_compatibility": compatibility, "variant_notes": notes})
	return items


# --- Sources -----------------------------------------------------------------------------------------------------------
MANUAL_PDF = "Capcom_1995_Pinball_Magic_Manual.pdf"
EXCERPT_IMAGES = {
	"switch-locations": f"{MANUAL_PDF} page 77, the page's own 2544x3495 image cropped to (380, 1120, 1230, 2975)",
	"solenoid-locations": f"{MANUAL_PDF} page 78, the page's own 2544x3495 image cropped to (1590, 690, 2420, 3010)",
}


def excerpt(stem: str, locator: str, transcribed_by: str = "curator, read from the page's own image", method: str = "manual") -> dict[str, Any]:
	path = EXCERPT_DIR / f"{stem}.md"
	record: dict[str, Any] = {
		"id": f"excerpt.pinball-magic.{stem}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path), "method": method, "transcribed_by": transcribed_by, "reviewed": True,
	}
	if stem in EXCERPT_IMAGES:
		image = EXCERPT_DIR / f"{stem}.webp"
		record.update(image=image.relative_to(ROOT).as_posix(), image_sha256=_file_sha256(image), image_derivation=EXCERPT_IMAGES[stem])
	return record


def source_records() -> list[dict[str, Any]]:
	manuals = f"external:pinmame-manuals/by-machine/{MACHINE_ID}"
	evidence = {"uri": "internal:" + runtime.EVIDENCE_PATH.relative_to(ROOT).as_posix(), "sha256": _file_sha256(runtime.EVIDENCE_PATH), "revision": PINMAME_REVISION}
	harness = (
		f"LibPinMAME pinmame64.dll SHA-256 {runtime.LIBRARY_SHA256} built from vpinball/pinmame {PINMAME_REVISION}; pmv112.zip SHA-256 {runtime.ROM_ARCHIVE_SHA256}; a new state directory per run; raw runs and every display frame "
		"under external:pinmame-review-artifacts/pinball-magic-1995/harness-runs"
	)
	bsd = {"license": "BSD-3-Clause", "attribution": "PinMAME contributors"}
	capcom = {"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Capcom Coin-Op, Inc."}
	table = {"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "unclewilly and rothbauerw"}
	seed = lambda name: "internal:" + spatial.SEEDS[name].as_posix()

	def pictures(identifier: str, folder: str, url: str, locator: str, attribution: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return {
			"id": identifier, "kind": "human_review", "uri": url, "sha256": EXTERNAL_MANIFESTS[folder], "acquired_at": "2027-01-01T00:00:00Z",
			"locator": f"{locator} Retained under {manuals}/{folder}, whose manifest.json the SHA-256 names; addresses in its sources.json",
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": attribution, **({"excerpts": list(excerpts)} if excerpts else {}),
		}

	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "PinmameGetGames driver records pmv112 (root) and pmv112r", **bsd},
		{
			"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "src/wpc/capgames.c (the Pinball Magic drivers, their switch masks and flippers), src/wpc/capcom.c (switch board read, solenoid and flipper-mirror writes, output types, switch numbering) and src/wpc/core.c (the flipper column)",
			**bsd, "excerpts": [excerpt("pinmame-source", "The quoted source lines and what this record derives from them", "curator, quoted from the pinned source checkout")],
		},
		{"id": CONTROLLER, "kind": "human_review", "uri": "internal:controllers/pinmame/capcom.json", "revision": "repository", "locator": "Capcom switch, solenoid and lamp address ranges and the flipper mirrors", **bsd},
		{
			"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=3596", "sha256": IPDB_PAGE_SHA256, "acquired_at": "2027-01-01T12:26:00Z",
			"locator": f"IPDB machine 3596 in the Internet Archive's copy of 2023-05-11, retained as {manuals}/ipdb/ipdb-machine-3596.html; the folder's manifest SHA-256 is {EXTERNAL_MANIFESTS['ipdb']}",
			"license": "NOASSERTION", "attribution": "Internet Pinball Machine Database", "excerpts": [excerpt("identity", "The page's factual fields", "curator, read from the retained page")],
		},
		{
			"id": MANUAL, "kind": "manual", "uri": f"{manuals}/ipdb/{MANUAL_PDF}", "original_filename": MANUAL_PDF, "sha256": MANUAL_SHA256, "acquired_at": "2027-01-01T12:26:00Z",
			"locator": f"https://www.ipdb.org/files/3596/{MANUAL_PDF}, from the Internet Archive's copy of 2018-08-14. Operators manual, 199 PDF pages: 9-24 rules, 31-32 adjustments, 66-73 lamps, 77 switches, 78 solenoids, 80-109 assemblies, 190-197 wiring diagrams PB-1, 199 lamp matrices",
			**capcom,
			"excerpts": [
				excerpt("switch-locations", "PDF page 77, printed 75: the switch and opto table, with the drawing P1E3600"),
				excerpt("solenoid-locations", "PDF page 78, printed 76: the solenoid, motor and flasher table, with the drawing P1E3700"),
				excerpt("lamp-table", "PDF page 199: both lamp matrix tables"),
				excerpt("backbox-lamps", "PDF page 73, printed 71: the backbox lamp board's list"),
				excerpt("wiring", "PDF pages 190-197: wiring sheets 7 to 10"),
				excerpt("assemblies", "PDF pages 66-109: the parts lists of the playfield assemblies"),
				excerpt("rules", "PDF pages 9-24, 31 and 32: the game rules and the adjustments of the mechanisms"),
				excerpt("redemption", "PDF page 77 and the bulletins: the redemption and dispenser options", "curator, from the sources it names"),
			],
		},
		{
			"id": BULLETINS, "kind": "service_bulletin", "uri": f"{manuals}/bulletins/manifest.json", "sha256": EXTERNAL_MANIFESTS["bulletins"], "acquired_at": "2027-01-01T00:00:00Z",
			"locator": "Capcom service bulletins 95-006a to 95-022a from gamearchive.com through the Wayback Machine; addresses in the folder's sources.json", **capcom,
			"excerpts": [excerpt("bulletins", "The Pinball Magic bulletins, in part", "curator, quoted from the retained pages")],
		},
		{
			"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/capcom/pinball-magic-1995/source/{TABLE_FILE.replace(' ', '%20').replace('(', '%28').replace(')', '%29')}", "original_filename": TABLE_FILE, "sha256": TABLE_SHA256,
			"locator": f"The contributor's copy of version 2.0.8. Playfield bounds {TABLE_BOUNDS}; normalized coordinates are x/952 and y/2096. Geometry of named objects, and the playfield picture Playfield.png", **table,
		},
		{
			"id": SCRIPT, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/capcom/pinball-magic-1995/extracted-vpxtool/script.vbs", "original_filename": "script.vbs", "sha256": SCRIPT_SHA256, "known_working": True,
			"locator": "The table's script, which runs pmv112: solenoid callbacks, switch events, mechanisms and lamp bindings", **table,
			"excerpts": [excerpt("script-and-libraries", "The lines of the script and of Capcom.vbs that this record relies on", "curator, quoted from the retained files")],
		},
		{
			"id": EXTRACTION, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/" + EXTRACTION_MANIFEST_RELATIVE_PATH.as_posix(),
			"locator": f"Manifest of every file under extracted-vpxtool (path, size, SHA-256); manifest SHA-256 {EXTRACTION_MANIFEST_SHA256}; {EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes, extracted with vpxtool 0.33.3",
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": LIBRARY, "kind": "vpx_script", "uri": "external:pinmame-review-artifacts/big-bang-bar/vpm-script-libs/capcom.vbs", "original_filename": "Capcom.vbs", "sha256": VPM_CAPCOM_SHA256,
			"locator": "The VPinMAME system script the table loads: coin, start, tilt, slam, buy-in and flipper-column constants and GameOnSolenoid. Quoted in the script excerpt",
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "VPinMAME script-library maintainers",
		},
		{
			"id": SERVICE, "kind": "service_diagnostic", **evidence, "locator": f"pmv112's own Switch, Solenoid and Lamp Tests, every position read from the display, and its feature tests for the hidden balls, the floating ball and the magic wand; {harness}",
			"license": "NOASSERTION", "attribution": "Capcom Coin-Op pmv112 service menu, run locally with LibPinMAME; ROM bytes remain external",
			"excerpts": [excerpt("service-tests", "The readings of the tests and the three games, one row per cited frame", "tools/build_pinball_magic_runtime_evidence.py from the curator's frame readings in tools/seeds/capcom/pinball-magic-1995-service-readings.json", "mixed")],
		},
		{
			"id": GAMEPLAY, "kind": "runtime_scenario", **evidence, "locator": f"Three short pmv112 games: one ball past every switch, three balls locked in the trunk, and the stage with its elevator; {harness}",
			"license": "NOASSERTION", "attribution": "Generated locally with LibPinMAME; ROM bytes remain external",
		},
		{
			"id": CALLOUTS, "kind": "human_review", "uri": seed("callouts"), "sha256": _file_sha256(ROOT / spatial.SEEDS["callouts"]), "revision": "2027-01-01",
			"locator": "The numbered discs of the two location drawings, read by independent readers without table data and compared with every placement by tools/drawing_callouts.py; reads under external:pinmame-review-artifacts/pinball-magic-1995/callout-check",
			"license": "NOASSERTION", "attribution": "pinmame-game-defs curation",
		},
		pictures(
			PHOTOS, "pinside", "https://pinside.com/pinball/forum/topic/pinball-magic-club",
			"Owners' pictures of bare boards, wired undersides and assembled machines; the fourteen that were measured are named in the seeds pinball-magic-1995-photo-register.json, -cameras.json and -undersides.json under tools/seeds/capcom, "
			"with the reads under external:pinmame-review-artifacts/pinball-magic-1995/photo-reads.",
			"Photographs: their posters, on Pinside", excerpt("playfield-photographs", "The pictures and videos, and what was read from each", "curator"),
		),
		pictures(LAMP_VIDEO, "video-lamp-test", "https://www.youtube.com/watch?v=d5RxXmlwQMM", "An owner's video of the ROM's Single Lamp Test through all 128 positions, with the display and the playfield in view.", "Pinballmania LLC, on YouTube, 2018-06-03"),
		pictures(SOLENOID_VIDEO, "video-solenoid-test", "https://www.youtube.com/watch?v=T9HqPkLKx9s", "An owner's video of the ROM's Solenoid Test.", "Pinballmania LLC, on YouTube, 2018-06-03"),
		pictures(RESTORATION_VIDEO, "video-restoration-1", "https://www.youtube.com/watch?v=Ayxt_kB_Im0", "Pinball Magic Restoration Part 1: a playfield stripped to the board with its lamps in place.", "ronsplooter, on YouTube"),
		pictures(REPAIR_PAGE, "aaarpinball", "https://www.aaarpinball.com/PinballMagic/PinballMagic.html", "A repairer's pictures of the slingshot switches and the stage assembly.", "aaarpinball.com"),
	]


def coverage() -> dict[str, Any]:
	"""Author ready: `placements` refuses any position that is not settled."""
	dimensions = (
		"catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "display_inventory", "mechanisms", "variant_coverage", "recreation_knowledge", "spatial_placement",
	)
	return {"status": "author_ready", "missing": [], "dimensions": {name: "validated" for name in dimensions}}


def build() -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Pinball Magic", "manufacturer": "Capcom", "year": 1995, "kind": "physical_pinball", "ipdb_id": 3596, "opdb_id": "GrZnn-MJj46",
			"playfield": {"width": 952.0, "height": 2096.0, "units": "vpx", "provenance": provenance(TABLE)},
		},
		"coverage": coverage(),
		"controller": {"platform": "pinmame.capcom", "hardware_generation": "0x20000000000000", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": input_devices(),
		"outputs": solenoid_outputs() + lamp_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": [],
		"sources": source_records(),
		"knowledge": {"path": KNOWLEDGE_PATH.relative_to(ROOT).as_posix(), "status": "complete"},
		"conflicts": [],
	}
	identifiers = [device["id"] for device in definition["inputs"] + definition["outputs"]]
	if len(identifiers) != len(set(identifiers)):
		raise RuntimeError("Pinball Magic device identifiers are not unique")
	return definition


# --- Spatial report ----------------------------------------------------------------------------------------------------
def spatial_summary() -> dict[str, Any]:
	"""The part of the report that shows the measurements behind the placements."""
	_, results = placements()
	seeds = {name: load_json(ROOT / path) for name, path in spatial.SEEDS.items()}
	entry = lambda name: {"seed": spatial.SEEDS[name].as_posix(), "sha256": _file_sha256(ROOT / spatial.SEEDS[name])}

	def pages(name: str, items: dict[str, Any]) -> dict[str, Any]:
		sources = seeds[name].get("pages") or seeds[name]["photos"]
		return {
			key: {**{field: value for field, value in items[key].items() if not field.endswith("_fit")}, "locator": page["locator"], "image_sha256": page["image"]["sha256"]}
			for key, page in sources.items()
		}

	views = lambda name: {
		**entry(name), "limit": seeds[name]["limit"], "pixel_limit": seeds[name]["pixel_limit"], "photos": pages(name, results[name]["photos"]), "parts": results[name]["parts"],
	}
	return {
		"table_objects": entry("objects"),
		"photo_register": {
			**entry("register"), "limit": seeds["register"]["limit"], "read_by": seeds["register"]["read_by"], "pages": pages("register", results["register"]["pages"]),
			"positions": results["register"]["positions"],
		},
		"drawing_callouts": {
			**entry("callouts"), "limit": seeds["callouts"]["limit"], "read_by": seeds["callouts"]["read_by"], "pages": pages("callouts", results["callouts"]["pages"]),
			"placements": {
				name: {key: item[key] for key in ("page", "label", "control_offset", "callout_offset", "agrees")} for name, item in results["callouts"]["placements"].items()
			},
			"excluded": seeds["callouts"]["excluded_checks"],
		},
		"photo_cameras": views("cameras"),
		"underside_cameras": views("undersides"),
		"retained_folders": {seeds[name]["retained_artifacts"]["directory"]: seeds[name]["retained_artifacts"]["manifest_sha256"] for name in ("callouts", "register")},
	}


def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	located_inputs, located_outputs = [], []
	na_inputs: dict[str, list[int]] = {}
	na_outputs: dict[str, list[dict[str, Any]]] = {}
	statuses: dict[str, int] = {}
	for device in definition["inputs"] + definition["outputs"]:
		output = device["binding"]["group"] != INPUT
		address = {"group": device["binding"]["group"], "address": device["binding"]["device"]} if output else device["binding"]["device"]
		record = device["spatial"]
		if record["status"] == "not_applicable":
			(na_outputs if output else na_inputs).setdefault(record["reason"], []).append(address)
			continue
		(located_outputs if output else located_inputs).append(address)
		for item in record["placements"]:
			statuses[item["provenance"]["status"]] = statuses.get(item["provenance"]["status"], 0) + 1
	groups = {"switch": INPUT, "solenoid": SOLENOID, "lamp": LAMP}
	order = lambda item: (item["group"], item["address"])
	return {
		"format": "pinmame-spatial-audit",
		"version": 1,
		"machine_id": MACHINE_ID,
		"status": "validated",
		"coordinate_convention": {
			"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 2096.0},
			"x": "x/952; 0=left, 1=right", "y": "y/2096; 0=rear/backglass, 1=apron/player",
		},
		"extraction": {"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "total_bytes": EXTRACTION_TOTAL_BYTES, "manifest_sha256": EXTRACTION_MANIFEST_SHA256, "source_ref": EXTRACTION},
		"source_hashes": {"embedded_script_sha256": SCRIPT_SHA256, "table_sha256": TABLE_SHA256, "manual_sha256": MANUAL_SHA256},
		"placement_count": sum(statuses.values()),
		"placement_status_counts": dict(sorted(statuses.items())),
		"resolved_input_addresses": sorted(located_inputs),
		"resolved_output_bindings": sorted(located_outputs, key=order),
		"not_applicable_inputs": {reason: sorted(values) for reason, values in sorted(na_inputs.items())},
		"not_applicable_outputs": {reason: sorted(values, key=order) for reason, values in sorted(na_outputs.items())},
		"omitted_outputs": [],
		"projections": [{"group": groups[kind], "address": address, "reason": reason} for (kind, address), reason in sorted(spatial.PROJECTED.items())],
		"excluded_object_classes": [
			"The table's general illumination lights: they light its picture and do not stand at the machine's sockets, which were measured on two bare boards",
			"The table's insert lights and its flasher objects (l100F, l176f and others): the window or the bulb's hole was measured instead",
			"Primitive l179p, the table's red dome: the solenoid drawing and four photographs put the dome elsewhere",
			"Trigger sw35: it stands in the tunnel, 0.1 and more from the opening under the hat",
			"Ramps, walls and wires that only guide the ball, and triggers that only play sounds",
		],
		"unresolved": [],
		"evidence": spatial_summary(),
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	evidence = report["evidence"]
	photos, drawings = evidence["photo_register"], evidence["drawing_callouts"]
	checked, rows = drawings["placements"], placements()[0]
	if not all(item["agrees"] for item in checked.values()):
		raise RuntimeError("a Pinball Magic disc disagrees with its placement")
	red = evidence["photo_cameras"]["parts"]["red_dome"]
	lines = [
		"# Pinball Magic (Capcom, 1995) spatial review",
		"",
		f"Status: {report['status']}. The machine record is `author_ready` at `{DEFINITION_PATH.relative_to(ROOT).as_posix()}`.",
		"",
		f"The frame is the retained known-working table `{TABLE_FILE}`, SHA-256 `{TABLE_SHA256}`, whose embedded script (SHA-256 `{SCRIPT_SHA256}`) binds its objects to addresses. Bounds are `{TABLE_BOUNDS}`; a table "
		"coordinate is x/952 and y/2096. The manual has location drawings for switches and for solenoids, but none for lamps. So lamp windows and bulb holes were measured on photographs of two bare boards, and a video of the ROM's own lamp test shows "
		"which hole belongs to which address.",
		"",
		"## Evidence decisions",
		"",
		f"- All {len(checked)} numbered discs of the two location drawings that stand by a drawn part lie within {drawings['limit']} of their placement under both fits.",
		"- General illumination: every address lights one or two sockets in the lamp test video. GI 5 and GI 6 light one each; wiring sheet 9 draws two. The rest agree with the sheet. One restored machine has three sockets wired in other colours than the sheet; "
		"the machine in the video and a second restored machine agree with it, and the record follows them.",
		f"- **S24, the red dome.** The placement is measured on the solenoid drawing, which draws the dome itself. It rests on that one drawing. The photographs put the dome at ({red['x']}, {red['y']}), {red['offset']} away, but that place moves by {red['mixed']} "
		f"between two readers and the possible lenses (at worst {red['worst']}), more than the limit of {evidence['photo_cameras']['limit']}, so they only support it. The solenoid test video shows that S24, not S28, lights it.",
		"- **28, 29, 30 and S2, the trough under the bottle.** The opto pairs were measured on photographs of two undersides. The worst case of the camera spread is large there; the numbered discs of the drawings confirm 28, 29, 30 and S2 independently.",
		"- **13 and 14, the diverters.** The placement is the blade in its position with the coil on, which is where the drawing's discs are.",
		"- **S17, the wand's motor**, is recorded at the hand's pivot, as a projection: the drawing prints its number in open space.",
		"- **46** is one leaf switch of the star bumper's kind, recorded with S16 at the upper slingshot's wall. 19 and 22 have two leaf switches each, both placed.",
		"- Cabinet and backbox devices take controlled `not_applicable` records: cabinet switches, the lamps of the coin door and the buttons, the backbox lamps, the knocker, the backbox-only flashers, the diagnostic LEDs and the DMD. "
		"S24, S27, S28 and S32 also feed one lamp in the backbox, which their device notes name.",
		"",
		"## Location drawings",
		"",
		"| Drawing | Controls | Largest leave-one-out control error | Discs | Agree |",
		"| --- | --- | --- | --- | --- |",
	]
	for key, page in drawings["pages"].items():
		mine = [item for item in checked.values() if item["page"] == key]
		lines.append(f"| {page['locator']} | {page['controls']} | {page['control_loo_max']} | {len(mine)} | {sum(item['agrees'] for item in mine)} |")
	lines += ["", "Not checked by a disc:", ""]
	lines += [f"- `{name}`: {reason.rstrip('.')}." for name, reason in drawings["excluded"].items()]
	lines += ["", "## Windows and holes measured square on", "", "| Page | Picture | Controls | Largest leave-one-out error |", "| --- | --- | --- | --- |"]
	lines += [f"| {key} | {page['locator']} | {page['controls']} | {page.get('leave_one_out_max', 'frame')} |" for key, page in photos["pages"].items()]
	lines += ["", f"Two pictures must agree within {photos['limit']}. \"Beyond its controls\" marks three holes at the board's edge, which the register accepts only because both boards also predict held-out controls farther out than that.", "",
		"| Opening | x | y | Seen again | Recorded for |", "| --- | --- | --- | --- | --- |"]
	users: dict[str, list[str]] = {}
	for name, row in rows.items():
		if "register" in row["place"]:
			users.setdefault(row["place"]["register"], []).append("{} {}".format(*row["device"]))
	for name, item in photos["positions"].items():
		seen = ", ".join(f"{check['page']} {check['offset']}{'' if check['enclosed'] else ' (beyond its controls)'}" for check in item["checks"])
		lines.append(f"| {name} | {item['x']} | {item['y']} | {seen} | {', '.join(dict.fromkeys(users.get(name, [])))} |")
	for title, name, note in (
		("## Parts above the board", "photo_cameras", "Photographs of four assembled machines. The place of each part is compared with the table object it is recorded at; for the red dome, with the drawing."),
		("## Parts below the board", "underside_cameras", "Photographs of two machines' undersides, solved in the mirrored frame and written back. These places are recorded as measured; the captive ball's are compared with the table's lights."),
	):
		views = evidence[name]
		lines += ["", title, "", note, "", "| View | Picture | Controls | RMS error in pixels |", "| --- | --- | --- | --- |"]
		lines += [f"| {key} | {photo['locator']} | {photo['controls']} | {photo['rms_pixels']} |" for key, photo in views["photos"].items()]
		lines += ["", "| Part | x | y | Photographs | Compared with | Away | Spread, mixed and worst |", "| --- | --- | --- | --- | --- | --- | --- |"]
		lines += [
			f"| {part} | {item['x']} | {item['y']} | {item['photos']} | {item.get('object', '-')} | {item.get('offset', '-')} | {item['mixed']} and {item['worst']} |" for part, item in views["parts"].items()
		]
		beyond = [part for part, item in views["parts"].items() if item["mixed"] > views["limit"]]
		lines += ["", f"The mixed spread counts against the limit of {views['limit']}. Beyond it: {', '.join(beyond) or 'none'}." + (" See the decisions above." if beyond else "")]
	lines += ["", "## Explicit projections", ""]
	label = {INPUT: "Switch", SOLENOID: "Solenoid", LAMP: "Lamp"}
	lines += [f"- {label[entry['group']]} {entry['address']}: {entry['reason']}" for entry in report["projections"]]
	lines += [
		"", "## Counts", "",
		f"- Placements: {report['placement_count']} ({', '.join(f'{key} {value}' for key, value in report['placement_status_counts'].items())})",
		f"- Located input addresses: {len(report['resolved_input_addresses'])}",
		f"- Located output bindings: {len(report['resolved_output_bindings'])}",
	]
	lines += [f"- Inputs with a controlled `{reason}` record: {len(values)}" for reason, values in report["not_applicable_inputs"].items()]
	lines += [f"- Outputs with a controlled `{reason}` record: {len(values)}" for reason, values in report["not_applicable_outputs"].items()]
	lines += [
		"", "## Retained evidence", "",
		f"- Table extraction: {EXTRACTION_FILE_COUNT} files, manifest SHA-256 `{EXTRACTION_MANIFEST_SHA256}`.",
		f"- Manual SHA-256 `{MANUAL_SHA256}`; committed excerpts under `evidence/excerpts/{MACHINE_ID}/`.",
		*(f"- `external:pinmame-review-artifacts/{name}/`, manifest SHA-256 `{digest}`." for name, digest in evidence["retained_folders"].items()),
		*(f"- `external:pinmame-manuals/by-machine/{MACHINE_ID}/{name}/`, manifest SHA-256 `{digest}`." for name, digest in EXTERNAL_MANIFESTS.items()),
		"",
	]
	return "\n".join(lines)


# --- Knowledge note ----------------------------------------------------------------------------------------------------
KNOWLEDGE_NOTE = """# Pinball Magic (Capcom, 1995)

Pinball Magic is Capcom Coin-Op's first pinball machine, of October 1995 (IPDB 3596, model PBM3000, project PB-1, 1,200 built), designed by Bryan Hansen and Rob Hurtado. It has two flippers, a magician's hand that carries the ball under its wand with
magnets, a stage with doors and a floating ball, a locked trunk, a genie bottle fed by a tunnel below the playfield, and five M-A-G-I-C drop targets. This note collects what a table author needs beyond the structured definition
`machines/author-ready/capcom/pinball-magic-1995.json`.

## Identity and drivers

One physical machine, two drivers with the same switch mask, flippers and address map: `pmv112` (1.0.12, the root) and `pmv112r` (redemption 1.0.12). Both publish solenoid 51, the ROM's flipper-enable state. All runs for this record used `pmv112`.

`pmv112r` is recorded as compatible, not identical. The manual describes one playfield and one set of parts. Some machines came with a ticket dispenser in the cabinet, and the standard software supports one too; the ROM names switch 16 DISPENSER NOTCH. PinMAME
publishes no dispenser output, so a redemption build needs the dispenser modelled outside the emulator.

## Controller and addresses

- **Switches.** 1-8 are cabinet inputs on the CPU board, 9-16 the second cabinet group (slam 9, tilt 10, continue 11), 17-80 the matrix on the switch board. Write a closed contact or a blocked beam as 1: PinMAME's mask already inverts eleven optos (25-30, 35, 60, 74-76).
  `normally_closed` is true only for optos.
- **61 and 62**, the two door optos, are in the manual and on the wiring sheet. ROM 1.0.12 calls both UNUSED and PinMAME's mask leaves them out. Leave them alone.
- **Flipper buttons.** Press 84 (left) and 82 (right). PinMAME copies them into 5 and 6 every frame, so writing 5 or 6 does not last.
- **Solenoids.** 1-32 are the driver outputs, all fitted. 45/46 repeat 10, 47/48 repeat 9. 33-44, 49 and 50 never change.
- **Lamps.** 1-64 and 65-128 are two 8x8 matrices. Only 108 has no lamp. 129 and 130 are the board LEDs.
- **General illumination is controlled.** Fifteen addresses, GI 1 to GI 15, twelve in matrix A and three (105-107) in matrix B, light 25 sockets on the playfield; there is no uncontrolled string. The 28 backbox addresses (named BB) are lamps too.

The ROM's tests print every name and wire (`evidence/excerpts/capcom.pinball-magic.1995/service-tests.md`). Names here follow it.

## Ball path

1. The trough coil (6) serves the ball from 76 to the shooter groove (33). The ROM repeats the pulse about once a second until 74 clears.
2. The skill shot is the magic hat at the right. A ball that drops into it falls below the playfield, rolls through the hidden tunnel past 30 and 29 and rests at 28 under the genie bottle; coil 2 kicks it out. A ball that runs under the hat passes 35 and takes the same tunnel.
3. Left ramp (49): with the wand diverter (14) off, the ball runs behind the stage to the long wireform (52) and the flippers. With it on, it goes under the hand (51). The ROM fires 14 on 49 and lets go on 51. For the third ball locked in a row it did not fire, so let the coil, not the switch, decide the path.
4. Center ramp: no switch at its entrance. With the stage diverter (13) off the ball reaches the stage (60); with it on, the elevator's bucket (57), which lifts it to the long wireform (52).
5. The orbit behind the stage has the spinner (66) and the rollovers 40 and 38.
6. A drained ball closes 73; coil 7 returns it to the trough.

## The magic wand

The hand turns on a pivot at the rear. Its home position is left, over the trunk (67 closed); right is over the critic's triangle (68 closed). Motor 17 runs until the wanted switch closes and a few hundredths of a second longer. When a ball passes 51 the ROM switches both magnets
(20, one output) on for about two seconds, and the ball is carried along the wand. Left, it drops into the trunk. Right, it drops onto the critic's triangle (36, 37); by the manual the right flipper button drops it.

Two things a recreation must do:

- write 67 and 68 from the motor's travel, also at power-up, when the ROM drives the wand away and back;
- let go of the ball when 20 goes off, not after a fixed time.

With hot coils (many wand shots in a row) the ROM stops firing 14 for one to four minutes. The ball then takes the long wireform, 52 completes Silence the Critics, and the locks are not allowed.

## The stage, its elevator and the floating ball

Two mechanisms share the stage.

- **The stage** holds the ball on the opto 60. One coil (11) opens both doors; about a third of a second later the kicker (12) throws the ball out at the star bumper.
- **The elevator** behind it is a bucket on a rod, lifted by a crank on motor 18. The floating ball in front of the curtain is a dummy on the same rod. 58 reads 0 only at the top, 59 only at the bottom; in between both read 1.

While Float the Ball is the next trick, the ROM holds 13 and has the lift at the bottom. When the ball lies in the bucket (57), it opens the doors, runs the motor up, and stops a quarter of a second after 58 has closed again. The bucket gives the ball to the long wireform, and 52 awards the trick.
The ROM drives the lift at power-up as well. A table that never writes 58 and 59 leaves it waiting for them.

## Locks and Magic Mayhem

The three standups or the five MAGIC targets light the trunk. The first ball rests at 25, the second at 26, and after each the ROM serves another. When the third rests at 27 the ROM pulses 1, the door slides open and all three roll out. By the manual the mayhem also starts with one or two balls
through the hat; that was not observed.

Stored balls are not visible from above. The ROM's feature test HIDDEN BALL STATUS draws the trunk and the bottle with the balls it believes are there.

## Parts the sources disagree on

- **The printed lamp matrix** (the manual's last page) lists the captive ball, several magicians' tricks, the ramp signs and the stage sign in another order than the ROM, and calls 105-107 unused. Two owners' pictures of the same page show that it was widely copied. The ROM's Lamp Test, wiring sheets 9 and 10 and an
  owner's video of the test agree with each other, and this record follows them.
- **S24** is a backbox flasher in the solenoid table. The red dome at the left rear belongs to it: the wiring sheet draws a playfield lamp, and the dome lights with S24 in the solenoid test video.
- **S20** is printed with coil CL00109; the wand's parts list has two CL00100.
- **GI 5 and GI 6** have one bulb each, though the wiring sheet draws two.
- **46** is called STAR S in the switch table and UPPER SLINGSHOT by the ROM and the wiring sheet. It is the third slingshot, beside the star bumper.
- **B2-07**, the lift's extra travel, is 265 ms in the manual and 256 ms in two bulletins.

## Flashers

S26 and S27 to S32 stand on the playfield: beside the bottle (26), behind Matra Magna's window (27), the green dome beside the trunk (28), two bulbs behind the spinner (29), the stage sign's middle dome together with lamp 115 (30), the star bumper's dome (31), and the right edge below the hat (32). The red dome is 24.
S24, S27, S28 and S32 each light one more lamp in the backbox; S21, S22, S23 and S25 only the backbox.

## Retained table

Version 2.0.8 by unclewilly and rothbauerw runs `pmv112`. Its defects, so that nobody copies them:

- It lights the red dome with S28. S24, which belongs there, is not bound.
- Its red dome and its flasher for lamp 100 stand in the wrong place, and its trigger for 35 stands in the tunnel instead of under the hat.
- Lamps 28, 29, 38, 46 and 105-107 are not bound, and its general illumination lights do not stand at the sockets.
- The objects of the stage sign are numbered differently from their lamps: L114P shows 115, L115P shows 117, L117P shows 114. The bindings are right.
- It does not set 20 and 21, and its flippers follow the keys.

## Spatial evidence

The manual has no lamp drawing. `reports/spatial/capcom/pinball-magic-1995.md` has every measurement: windows and holes on two bare boards, sockets on two undersides, domes on four machines, and the two location drawings. Documented projections are the trough under the apron, the elevator's motor and limit switches, the stage's
coils, the wand's motor, magnets and ring lamp, and the six lamps under the colour ball.

## Sources

- Capcom's operators manual with the PB-1 wiring diagrams, from IPDB through the Internet Archive, and ten service bulletins. Excerpts are under `evidence/excerpts/capcom.pinball-magic.1995/`.
- The ROM's own Switch, Solenoid and Lamp Tests, its feature tests and three short games, run on LibPinMAME (`evidence/runtime/capcom/pinball-magic-service-diagnostics.json`).
- PinMAME `src/wpc/capgames.c`, `capcom.c` and `core.c` at the pinned revision.
- The table and its script, with the VPinMAME `Capcom.vbs` it loads.
- Owners' photographs on Pinside, a repairer's page, and three videos: the lamp test, the solenoid test and a restoration (`playfield-photographs.md` in the excerpts).
"""


def artifacts() -> dict[Path, bytes]:
	definition = build()
	report = build_spatial_report(definition)
	return {
		DEFINITION_PATH: canonical_bytes(definition), SEED_PATH: canonical_bytes(definition), KNOWLEDGE_PATH: KNOWLEDGE_NOTE.encode("utf-8"),
		SPATIAL_REPORT_PATH: canonical_bytes(report), SPATIAL_REPORT_MARKDOWN_PATH: render_spatial_report(report).encode("utf-8"),
	}


def generate() -> Path:
	if PARTIAL_PATH.exists():
		raise RuntimeError(f"refusing to write the author-ready record beside a partial one: {PARTIAL_PATH.relative_to(ROOT).as_posix()}")
	for path, data in artifacts().items():
		write_text(path, data.decode("utf-8"))
	return DEFINITION_PATH


def check() -> None:
	runtime.check_seed_against_evidence()
	runtime.check_service_excerpt()
	for path, data in artifacts().items():
		if not path.is_file() or path.read_bytes() != data:
			raise RuntimeError(f"Pinball Magic artifact drifted from its curator: {path.relative_to(ROOT).as_posix()}")
	if PARTIAL_PATH.exists():
		raise RuntimeError(f"a partial copy of the author-ready record exists: {PARTIAL_PATH.relative_to(ROOT).as_posix()}")
	print("Pinball Magic definition, seed, knowledge note and spatial review match their curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="refuse drift between the curator and every artifact it writes")
	mode.add_argument("--regenerate", action="store_true", help="write the definition, its seed, the knowledge note and the spatial review")
	mode.add_argument("--write-extraction-manifest", action="store_true", help="write the retained extraction's manifest")
	mode.add_argument("--verify-extraction", action="store_true", help="verify the retained extraction against its pinned manifest")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		print(f"Pinball Magic extraction manifest written: {write_extraction_manifest(configured_vpx_sources_root())}")
	elif args.verify_extraction:
		verify_extraction_manifest(configured_vpx_sources_root())
		print("Pinball Magic retained extraction matches its pinned manifest.")
	elif args.check:
		check()
	else:
		print(f"Wrote {generate().relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
	main()
