#!/usr/bin/env python3
"""Regenerate the retained-table geometry seed for the Sega Apollo 13 (1995) curator.

The curator must reproduce byte for byte without the retained table, so the objects it places are frozen in
``tools/seeds/sega/apollo-13-1995-spatial.json``. This tool rebuilds that seed from the retained vpxtool extraction of
UnclePaulie's "Apollo 13 (Sega 1995) w VR Room v2.1.4" table with the repository's own normalizing helper. It reads no
coordinate until the extraction matches the file count, byte count and manifest digest pinned here (the curator imports
these constants), and it refuses to write when the table hash, its bounds or the world-space OBJ export differ.

Every placement is chosen through the table's embedded script binding, which the builder checks against script.vbs
before it reads a coordinate: a switch handler or ``vpmTimer.PulseSw`` call, a ``SolCallback`` target, the kicker or
object a solenoid handler fires, a ``Lampz.MassAssign`` light or ``DisableLighting`` primitive of ``InitLampsNF``, or a
member of the ``GI`` collection ``UpdateGI`` drives. A ``projection`` text marks a device whose sensor or actuator the
table does not model, or models as an object other than the one the manual places, and names the object it is projected
onto. A ``drawing`` text names the manual drawing a placement was checked against.

Some objects are not stored at their playfield position: the moon, the rocket, the up/down ramp, the trap door and the
two lamp primitives on the right ramp (P49 and P64) are placed at the centre of their world-space bounds in the retained
``vpxtool export obj --units vpu`` export (the export's z is the negated height), and the turbo bumper lamps at the bulb
piece the table models under each cap. The export's frame is checked against Bumper1, whose base mesh must centre within
1 VPU of the bumper's stored centre.

A lamp or flasher whose only object stands off the playfield plane (the backpanel BLASTOFF letters, the raised 13 BALL
BLASTOFF sign and the flasher domes at the back edge) is not placed; its object and raw point are listed for the curator.

    python tools/apollo_13_spatial_seed.py --extracted <extracted-vpxtool> --vpx <table.vpx> --obj <export.obj> [--check]
    python tools/apollo_13_spatial_seed.py --write-extraction-manifest <manifest.json> --extracted <extracted-vpxtool>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402
from pinmame_game_defs.spatial import _round_point, extract_spatial_candidates  # noqa: E402

SEED_PATH = ROOT / "tools" / "seeds" / "sega" / "apollo-13-1995-spatial.json"
TABLE_NAME = "Apollo 13 (Sega 1995) w VR Room v2.1.4.vpx"
TABLE_SHA256 = "c1b4a2343a4b1c0c92980c5b75b86bc25ef8191358d67de0ae4e6f2ff0814138"
TABLE_BYTES = 140562432
BOUNDS = {"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 2115.0}
OBJ_SHA256 = "bdccf2174327227c8d9af747110e91263c7bdb9d15250185f366f5495285e0b0"
VPXTOOL_VERSION = "0.33.3"
# The retained `vpxtool extract` output this seed was built from (tools/apollo_13_spatial_seed.py build_extraction_manifest).
EXTRACTION_FILE_COUNT = 2057
EXTRACTION_TOTAL_BYTES = 161358707
EXTRACTION_MANIFEST_SHA256 = "bf5074495482317586c01adb5a3afee154461da772cd12f0183cac55ac1f0004"

STACK_DISTANCE = 0.010  # normalized: lights closer than this are render doubles of one socket
OBJ_CONTROL = ("Bumper1", "bumperbase1")

# --- Projection and drawing texts ------------------------------------------------------------------------
SWITCH_DRAWING = "PDF page 31, the switch location drawing"
COIL_DRAWING = "PDF page 33, the Playfield Coil Locations drawing (a bottom view, so its left and right are mirrored)"
FLASH_DRAWING = "PDF page 33, the Playfield Flash Lamp Locations drawing"
TROUGH_OPTO = (
	"the #5-ball trough VUK opto sits at the trough up-kicker position the switch location drawing draws at the right-hand end "
	"of the trough; the table models the position as the kicker sw15 its sw15_Hit handler binds, not the opto pair"
)
MOON_HOME = (
	"the switch location drawing draws 36 and 37 on the moon assembly at the upper right; the table has no switch object for "
	"them: InitMoon and MoonTimer set 36 and 37 from the moon primitive's rotation, so both are projected onto the centre of "
	"the moon primitive's world-space bounds"
)
ROCKET_HOME = (
	"the rocket's home and up switches are mounted on the rocket assembly; the table has no switch object for them: InitRocket "
	"and RocketTimer set 50 and 51 from the rocket primitive's rotation, so both are projected onto the centre of the rocket "
	"primitive's world-space bounds"
)
MAGNET = (
	"the Aux. Data Line's Magnet Grab (D5) and Magnet Hold (D4) are mode bits of the one moon magnet the Magnet Driver powers; "
	"the table's cvpmMagnet mmoon (InitMagnet mMoonLock) is the magnet both drive, so each is placed on mMoonLock"
)
AUTO_LAUNCH = "SolAPlunger fires the kicker AutoPlunger at the foot of the shooter lane, where the coil drawing puts coil 2"
RAMP_LIFT = (
	"SolRampLift raises and lowers the ramp RampLiftVisual (and swaps RampLiftDown/RampLiftUp); the table models no coil, so the "
	"up/down ramp coil is projected onto the centre of that ramp's world-space bounds"
)
TRAP_DOOR = (
	"SolTrapDoor swings the trap door trapDoorPrim and its ramp; the table models no coil, so the trap door coil is projected "
	"onto the centre of the door's world-space bounds, where the coil drawing puts 21 at the top centre edge"
)
LOCK_PLUNGER = (
	"Sol8BLockPlunger drops the post MultiBallPost that holds the 8-ball lock and kicks sw17b-sw24b; the table models no "
	"plunger coil, so it is projected onto that post at the lock's lower end, where the coil drawing puts 22"
)
INSERT = (
	"the lamp lights a playfield insert; the table models no bulb or socket under the playfield and lights the insert with a "
	"bulb light that draws no bulb mesh, so the lamp is projected onto that light: the point is the insert's position, not a "
	"measured socket"
)
INSERT_PRIMITIVE = (
	"InitLampsNF gives this lamp no light, only a DisableLighting callback on the insert primitive it brightens; the table "
	"models no bulb, so the lamp is projected onto that insert primitive"
)
RAMP_PRIMITIVE = (
	"InitLampsNF gives this lamp no light, only a DisableLighting callback on a primitive the table bakes on the right ramp; "
	"the lamp is projected onto the centre of that primitive's world-space bounds, the lit panel rather than a measured socket"
)
POST_LAMP = (
	"L61 is the bulb light InitLampsNF assigns to lamp 61 at the top of the up/down post; it draws no bulb mesh, so the lamp is "
	"projected onto it"
)
BUMPER_LAMP = (
	"InitLampsNF assigns this lamp the bumper's cap lights and its bulb callback; the point is the centre of the bulb piece the "
	"table models under the cap, which holds the cap's light"
)
UNDER_RAMP = (
	"the flash lamp drawing draws three of each of flashers 1-3 below the playfield down the long right-hand ramp; the table "
	"lights each with a bulb light that draws no bulb mesh, so each is projected onto that light"
)
POPS = (
	"the flash lamp drawing draws this flasher's pop-bumper-area bulbs in black boxes (below the playfield) in the upper middle; "
	"the table lights each with a bulb light below the playfield that draws no bulb mesh, so it is projected onto that light"
)
ROCKET_FLASH = (
	"the flash lamp drawing draws two white boxes (above the playfield) for flasher 8 in the rocket area; the table drives three "
	"lights, lf8a and lf8b raised 28 VPU on the rocket and lf8c at playfield level, so the two raised lights are placed, each "
	"projected onto its light because the table models no bulb, and lf8c is left as a playfield glow"
)
DOME = (
	"FlashFlasher drives this dome (InitFlasher); the point is the stored centre of the dome's base primitive, whose world-space "
	"bounds centre on it"
)
BELOW_PLAYFIELD_DOME = (
	"the flash lamp drawing draws this bulb in a black box, below the playfield, and the table models an above-playfield dome at "
	"that box, so the point is the dome's centre standing for the bulb under the playfield, not the bulb's own socket"
)
LED = (
	"pUpdateLED reads digit 0 of Controller.ChangedLEDs through the helper lights led0-led6 parked below the apron and paints "
	"the digit it decodes on the light mb, the only object that shows the playfield 7-segment display; the key is that "
	"ChangedLEDs digit number, not a PinMAME display index"
)

# --- Bindings ----------------------------------------------------------------------------------------------
# Public switch -> [(kind, object, projection or None)]. "mesh" is the centre of the object's world-space OBJ bounds.
SWITCHES: dict[int, list[tuple[str, str, str | None]]] = {
	10: [("Kicker", "Drain", None)], 11: [("Kicker", "sw11", None)], 12: [("Kicker", "sw12", None)], 13: [("Kicker", "sw13", None)],
	14: [("Kicker", "sw14", None)], 15: [("Kicker", "sw15", TROUGH_OPTO)], 16: [("Trigger", "sw16", None)],
	**{address: [("Kicker", f"sw{address}b", None)] for address in range(17, 25)},
	**{address: [("HitTarget", f"sw{address}", None)] for address in (25, 26, 27, 28, 29, 30, 31, 32, 38, 40)},
	33: [("Bumper", "Bumper2", None)], 34: [("Bumper", "Bumper3", None)], 35: [("Bumper", "Bumper1", None)],
	36: [("mesh", "Moon", MOON_HOME)], 37: [("mesh", "Moon", MOON_HOME)],
	41: [("Spinner", "sw41", None)], 43: [("Kicker", "sw43k", None)], 44: [("Trigger", "sw44", None)],
	45: [("Trigger", "sw45", None)], 46: [("Trigger", "sw46", None)], 47: [("Kicker", "sw47k", None)],
	48: [("Kicker", "SubwayBallReleaseSuperVUK", None)],
	49: [("HitTarget", "sw49a", None), ("HitTarget", "sw49b", None), ("HitTarget", "sw49c", None)],
	50: [("mesh", "Rocket", ROCKET_HOME)], 51: [("mesh", "Rocket", ROCKET_HOME)],
	52: [("Trigger", "sw52", None)], 53: [("Trigger", "sw53", None)], 54: [("Kicker", "sw54k", None)],
	55: [("Gate", "sw55", None)], 56: [("Trigger", "sw56", None)],
	57: [("Trigger", "sw57", None)], 58: [("Trigger", "sw58", None)], 59: [("Trigger", "sw59", None)], 60: [("Trigger", "sw60", None)],
	61: [("Wall", "LeftSlingshot", None)], 62: [("Wall", "RightSlingshot", None)],
}
# The script text that binds each switch object, checked before any coordinate is read.
SWITCH_BINDINGS: dict[int, list[str]] = {
	10: [r"Sub Drain_Hit\(\):Controller\.Switch\(10\) = 1"],
	**{address: [rf"Sub sw{address}_Hit\(\):Controller\.Switch\({address}\) = 1"] for address in range(11, 16)},
	16: [r"Sub sw16_Hit\s+Controller\.Switch\(16\) = 1"],
	**{address: [rf"Sub sw{address}b_Hit\(\)\s+Controller\.Switch\({address}\)\s*= True"] for address in range(17, 25)},
	**{address: [rf"Sub sw{address}_Hit\s+STHit {address}", rf"\(new StandupTarget\)\(sw{address}, psw{address},{address}, 0\)"] for address in (25, 26, 27, 28, 29, 30, 31, 32, 38, 40)},
	33: [r"Sub Bumper2_Hit\(\)\s+vpmTimer\.PulseSw 33"], 34: [r"Sub Bumper3_Hit\(\)\s+vpmTimer\.PulseSw 34"],
	35: [r"Sub Bumper1_Hit\(\)\s+vpmTimer\.PulseSw 35"],
	36: [r"Controller\.Switch\(36\)\s*= True", r"Moon\.RotX"], 37: [r"Controller\.Switch\(37\)\s*= True", r"Moon\.RotX"],
	41: [r"Sub sw41_Spin\(\)\s+vpmTimer\.PulseSw 41"], 43: [r"Sub sw43k_Hit\(\)\s+Controller\.Switch\(43\)\s*= True"],
	44: [r"Sub sw44_Hit\(\)\s+controller\.Switch\(44\)=1"], 45: [r"Sub sw45_Hit\(\)\s+controller\.Switch\(45\)=1"],
	46: [r"Sub sw46_Hit\(\)\s+controller\.Switch\(46\)=1"], 47: [r"Sub sw47k_Hit\(\)\s+Controller\.Switch\(47\)\s*= True"],
	48: [r"Sub SubwayBallReleaseSuperVUK_Hit\(\)\s+Controller\.Switch\(48\) = 1"],
	49: [r"Sub sw49a_Hit\s+STHit 491", r"Sub sw49b_Hit\s+STHit 492", r"Sub sw49c_Hit\s+STHit 493", r"\(new StandupTarget\)\(sw49a, psw49a,49, 0\)", r"\(new StandupTarget\)\(sw49b, psw49b,49, 0\)", r"\(new StandupTarget\)\(sw49c, psw49c,49, 0\)"],
	50: [r"Controller\.Switch\(50\)\s*= True", r"Rocket\.RotX"], 51: [r"Controller\.Switch\(51\)\s*= True", r"Rocket\.RotX"],
	52: [r"Sub sw52_Hit\(\)\s+controller\.Switch\(52\)=1"], 53: [r"Sub sw53_Hit\(\)\s+controller\.Switch\(53\)=1"],
	54: [r"Sub sw54k_Hit\(\)\s+Controller\.Switch\(54\)\s*= True"], 55: [r"Sub sw55_Hit\(\)\s+vpmTimer\.PulseSw 55"],
	56: [r"Sub sw56_Hit\(\)\s+controller\.Switch\(56\)=1"],
	**{address: [rf"Sub sw{address}_Hit\(\)\s+controller\.Switch\({address}\)=1"] for address in (57, 58, 59, 60)},
	61: [r"Sub LeftSlingShot_Slingshot\s+(?:.*\n){0,2}?\s*vpmTimer\.PulseSw 61"],
	62: [r"Sub RightSlingShot_Slingshot\s+(?:.*\n){0,2}?\s*vpmTimer\.PulseSw 62"],
}
SWITCH_DRAWINGS = {
	33: "the switch matrix names 33 LEFT TURBO BUMPER; Bumper2 is the leftmost of the three",
	34: "the switch matrix names 34 BOTTOM TURBO BUMPER; Bumper3 is the lowest of the three",
	35: "the switch matrix names 35 RIGHT TURBO BUMPER; Bumper1 is the upper right one of the three",
	**{address: f"{SWITCH_DRAWING} runs 10-16 along the trough at the lower right; the kickers sit in that order from left to right" for address in range(10, 17)},
	**{address: f"{SWITCH_DRAWING} puts 17-20 along the top left edge and 21-24 down the left edge beneath; the lock kickers run that way from sw17b to sw24b" for address in range(17, 25)},
}

# Public solenoid -> [(kind, object, projection or None)].
SOLENOIDS: dict[int, list[tuple[str, str, str | None]]] = {
	1: [("Kicker", "sw15", None)], 2: [("Kicker", "AutoPlunger", AUTO_LAUNCH)], 3: [("Kicker", "sw47k", None)],
	4: [("Kicker", "sw54k", None)], 5: [("Kicker", "sw43k", None)],
	9: [("Bumper", "Bumper2", None)], 10: [("Bumper", "Bumper3", None)], 11: [("Bumper", "Bumper1", None)],
	12: [("Wall", "LeftSlingshot", None)], 13: [("Wall", "RightSlingshot", None)],
	14: [("Kicker", "SubwayBallReleaseSuperVUK", None)], 17: [("Kicker", "sw14", None)],
	18: [("mesh", "RampLiftVisual", RAMP_LIFT)],
	21: [("mesh", "trapDoorPrim", TRAP_DOOR)], 22: [("Wall", "MultiBallPost", LOCK_PLUNGER)], 23: [("Primitive", "DrainPost", None)],
	25: [("flash", "lf1a", UNDER_RAMP), ("flash", "lf1b", UNDER_RAMP), ("flash", "lf1c", UNDER_RAMP)],
	26: [("flash", "lf2a", UNDER_RAMP), ("flash", "lf2b", UNDER_RAMP), ("flash", "lf2c", UNDER_RAMP)],
	27: [("flash", "lf3a", UNDER_RAMP), ("flash", "lf3b", UNDER_RAMP), ("flash", "lf3c", UNDER_RAMP)],
	28: [("flash", "l4a", POPS), ("flash", "l4b", POPS)],
	29: [("dome", "Flasherbase1", BELOW_PLAYFIELD_DOME), ("dome", "Flasherbase2", BELOW_PLAYFIELD_DOME)],
	30: [("dome", "Flasherbase4", BELOW_PLAYFIELD_DOME), ("dome", "Flasherbase3", BELOW_PLAYFIELD_DOME)],
	31: [("flash", "l7f", POPS)],
	32: [("flash", "lf8a", ROCKET_FLASH), ("flash", "lf8b", ROCKET_FLASH)],
	33: [("Trigger", "mmoonlock", MAGNET)], 34: [("Trigger", "mmoonlock", MAGNET)],
}
SOLENOID_BINDINGS: dict[int, list[str]] = {
	1: [r'SolCallBack\(1\) \s*= "SolBallRelease"', r"Sub SolBallRelease\(Enabled\)\s+If Enabled Then\s+RandomSoundBallRelease sw15\s+sw15\.Kick"],
	2: [r'SolCallback\(2\) \s*= "SolAPlunger"', r"AutoPlunger\.Kick"],
	3: [r'SolCallback\(3\) \s*= "SolRightEject"', r"sw47k\.Kick"], 4: [r'SolCallback\(4\) \s*= "SolTopEject"', r"sw54k\.Kick"],
	5: [r'SolCallback\(5\) \s*= "SolRocketEject"', r"Sub SolRocketEject\(Enabled\)\s+If Enabled Then\s+sw43k\.kick"],
	9: [r"vpmNudge\.TiltObj \s*= Array\(Bumper1,Bumper2,Bumper3,LeftSlingshot,RightSlingshot\)"],
	10: [r"vpmNudge\.TiltObj"], 11: [r"vpmNudge\.TiltObj"], 12: [r"vpmNudge\.TiltObj"], 13: [r"vpmNudge\.TiltObj"],
	14: [r'SolCallback\(14\)\s*= "SolTroughSuperVUKOut"', r"SubwayBallReleaseSuperVUK\.kick"],
	17: [r'SolCallback\(17\) \s*= "SolTroughLock"', r"Sub SolTroughLock\(Enabled\)\s+If Enabled Then\s+sw14\.Kick"],
	18: [r'SolCallback\(18\)\s*= "SolRampLift"', r"RampLiftVisual\.HeightBottom"],
	21: [r'SolCallback\(21\) \s*= "SolTrapDoor"', r"trapDoorPrim\.RotZ"],
	22: [r'SolCallback\(22\)\s*= "Sol8BLockPlunger"', r"MultiBallPost\.IsDropped = 1"],
	23: [r'SolCallback\(23\)\s*= "SolDrainPost"', r"DrainPost\.TransZ = 30"],
	25: [r'SolCallback\(25\)\s*= "SolFLamp1"', r"Lampz\.state\(101\) = Enabled", r"Lampz\.MassAssign\(101\)= lf1a", r"Lampz\.MassAssign\(101\)= lf1b", r"Lampz\.MassAssign\(101\)= lf1c"],
	26: [r'SolCallback\(26\)\s*= "SolFLamp2"', r"Lampz\.state\(102\) = Enabled", r"Lampz\.MassAssign\(102\)= lf2a", r"Lampz\.MassAssign\(102\)= lf2b", r"Lampz\.MassAssign\(102\)= lf2c"],
	27: [r'SolCallback\(27\)\s*= "SolFLamp3"', r"Lampz\.state\(103\) = Enabled", r"Lampz\.MassAssign\(103\)= lf3a", r"Lampz\.MassAssign\(103\)= lf3b", r"Lampz\.MassAssign\(103\)= lf3c"],
	28: [r'SolCallback\(28\)\s*= "SolFLamp4"', r"Lampz\.state\(104\) = Enabled", r"Lampz\.MassAssign\(104\)= l4a\b", r"Lampz\.MassAssign\(104\)= l4b\b", r"Sub SolFLamp4\(Enabled\)\s+Lampz\.state\(104\) = Enabled\s+Objlevel\(6\) = 1"],
	29: [r'SolCallback\(29\)\s*= "SolFLamp5"', r"Sub SolFLamp5\(Enabled\)\s+If enabled Then\s+Objlevel\(1\) = 1 : FlasherFlash1_Timer\s+Objlevel\(2\) = 1 : FlasherFlash2_Timer\s+Objlevel\(5\) = 1"],
	30: [r'SolCallback\(30\)\s*= "SolFLamp6"', r"Sub SolFLamp6\(Enabled\)\s+If enabled Then\s+Objlevel\(3\) = 1 : FlasherFlash3_Timer\s+Objlevel\(4\) = 1"],
	31: [r'SolCallback\(31\)\s*= "SolFLamp7"', r"Lampz\.state\(107\) = Enabled", r"Lampz\.MassAssign\(107\)= l7f\b", r"Objlevel\(7\) = 1"],
	32: [r'SolCallback\(32\)\s*= "SolFLamp8"', r"lf8a\.state= Enabled", r"lf8b\.state= Enabled", r"lf8c\.state= Enabled"],
	33: [r"\.InitMagnet mMoonLock, 90"], 34: [r'SolCallback\(34\)\s*= "SolMoon"', r"mmoon\.MagnetOn = 1", r"\.InitMagnet mMoonLock, 90"],
}
SOLENOID_DRAWINGS = {
	1: f"{COIL_DRAWING} draws 1 at the top of the trough assembly", 2: f"{COIL_DRAWING} draws 2 at the extreme lower corner below 1",
	3: f"{COIL_DRAWING} draws 3 at the edge at middle height", 4: f"{COIL_DRAWING} draws 4 beside the moon circle, upper middle",
	5: f"{COIL_DRAWING} draws 5 at the top of the long rocket assembly",
	9: "the coil chart names Q9 LEFT TURBO BUMPER; Bumper2 is the leftmost bumper",
	10: "the coil chart names Q10 BOTTOM TURBO BUMPER; Bumper3 is the lowest bumper",
	11: "the coil chart names Q11 RIGHT TURBO BUMPER; Bumper1 is the upper right bumper",
	14: f"{COIL_DRAWING} draws 14 at the lower corner opposite the trough", 17: f"{COIL_DRAWING} draws 17 beside 1 on the trough assembly",
	23: f"{COIL_DRAWING} draws 23 at the bottom centre between the two lower assemblies",
}
DOME_DRAWINGS = {
	"Flasherbase1": f"{FLASH_DRAWING} draws two black boxes for flasher 5 (LWR-RT X2) down the right side; the table models them as domes above the playfield",
	"Flasherbase2": f"{FLASH_DRAWING} draws two black boxes for flasher 5 (LWR-RT X2) down the right side; the table models them as domes above the playfield",
	"Flasherbase4": f"{FLASH_DRAWING} draws a black box for flasher 6 left of the rocket, beside a white 8 box (the I/O board diagram's ROCKET X1; the coil chart prints a backpanel bulb instead); the table models it as a dome above the playfield",
	"Flasherbase3": f"{FLASH_DRAWING} draws a black box for flasher 6 (LWR-LT X1) at the lower left edge; the table models it as a dome above the playfield",
}
# Script-driven flasher objects that stand off the playfield plane or light nothing a drawing places on the playfield.
UNPLACED_SOLENOID_OBJECTS: dict[int, list[tuple[str, str, str]]] = {
	28: [("dome", "Flasherbase6", "the dome stands on the back edge of the playfield (y near 0), the flasher's BP (Backpanel) X1 bulb")],
	29: [("dome", "Flasherbase5", "the dome stands upright on the back edge of the playfield (y near 0) in the same mounting as Flasherbase6 and Flasherbase7, the flasher's BP (Backpanel) X1 bulb; the drawing's white UPR-RT X1 box at the top right corner has no object of its own")],
	31: [("dome", "Flasherbase7", "the dome stands on the back edge of the playfield (y near 0), the flasher's BP (Backpanel) X1 bulb")],
	32: [("Light", "lf8c", "a playfield-level light (0.01 VPU) beside the rocket; the drawing counts two rocket-area bulbs, both raised, which lf8a and lf8b are")],
}

# Lamps -------------------------------------------------------------------------------------------------
# Lamps InitLampsNF drives through a light (lN, with its render double lNa) that lights an insert.
INSERT_LIGHT_LAMPS = (1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 25, 26, 27, 41, 42, 43, 44, 45, 46, 47, 48, 50, 51, 53, 60, 62)
# Lamps InitLampsNF drives only through lNa.
INSERT_A_LAMPS = (33, 34, 35, 36, 37, 38, 39, 40)
# Lamps InitLampsNF gives only a DisableLighting callback on an insert primitive.
PRIMITIVE_LAMPS = (4, 17, 18, 19, 20, 21, 22, 23, 24, 29, 30, 31, 32, 52)
RAMP_PRIMITIVE_LAMPS = {49: "P49", 64: "P64"}
BUMPER_LAMPS = {54: ("bumpersmalllight1", "bumperbulb1", "Bumper1"), 55: ("bumpersmalllight3", "bumperbulb3", "Bumper3"), 56: ("bumpersmalllight2", "bumperbulb2", "Bumper2")}
BUMPER_LAMP_NAMES = {54: "Right Turbo Bumper", 55: "Bottom Turbo Bumper", 56: "Left Turbo Bumper"}
# Lamps whose only objects stand off the playfield plane: [(type, object)].
OFF_PLAYFIELD_LAMPS: dict[int, tuple[list[tuple[str, str]], str]] = {
	63: ([("Light", "l63"), ("Flasher", "F63")], "the light stands 250 VPU above the back edge of the playfield and the Flasher F63 is an upright quad there (rot_x -90): a sign at the back, off the playfield plane"),
	**{address: ([("Flasher", f"F{address}")], "the Flasher is an upright letter on the backpanel, behind the playfield's back edge (y < 0) and 454 VPU up: off the playfield plane") for address in range(65, 73)},
}
# Lamps that are mounted in the cabinet: the start button 57 (F57 sits below the playfield's front edge).
CABINET_LAMPS = (57,)
UNUSED_LAMPS = (14, 58, 59, *range(73, 81))


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Apollo 13 retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest", "version": 1,
		"files": [{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()} for path in paths],
	}


def extraction_identity(manifest: dict[str, Any]) -> tuple[int, int, str]:
	files = manifest["files"]
	return len(files), sum(int(item["size"]) for item in files), hashlib.sha256(canonical_bytes(manifest)).hexdigest()


def _verify_extraction(extracted: Path) -> None:
	"""Refuse an extraction that is not, file for file, the retained one this seed pins."""
	try:
		identity = extraction_identity(build_extraction_manifest(extracted))
	except RuntimeError as error:
		raise SystemExit(str(error)) from error
	if identity != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise SystemExit(f"the extraction is not the pinned retained extraction: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")


def _candidates(extracted: Path, vpx: Path) -> dict[tuple[str, str], dict]:
	_verify_extraction(extracted)
	candidates = extract_spatial_candidates(extracted, vpx)
	if candidates["source"]["vpx_sha256"] != TABLE_SHA256:
		raise SystemExit("the retained table is not the pinned Apollo 13 w VR Room v2.1.4 table")
	if candidates["bounds"] != BOUNDS:
		raise SystemExit(f"unexpected table bounds {candidates['bounds']}")
	return {(item["type"].casefold(), item["name"].casefold()): item for item in candidates["objects"]}


def _normal(x: float, y: float) -> tuple[float, float]:
	"""A VPU point in the normalized playfield space, rounded as the repository's candidate extraction rounds."""
	return (
		_round_point((x - BOUNDS["left"]) / (BOUNDS["right"] - BOUNDS["left"])),
		_round_point((y - BOUNDS["top"]) / (BOUNDS["bottom"] - BOUNDS["top"])),
	)


def _item(extracted: Path, kind: str, name: str) -> dict[str, Any]:
	matches = [path for path in (extracted / "gameitems").glob(f"{kind}.*.json") if path.stem.split(".", 1)[1].casefold() == name.casefold()]
	if len(matches) != 1:
		raise SystemExit(f"table object {kind} {name} matches {len(matches)} files")
	return json.loads(matches[0].read_text(encoding="utf-8"))[kind]


def _point(by_key: dict, kind: str, name: str) -> tuple[float, float]:
	found = by_key.get((kind.casefold(), name.casefold()))
	if found is None:
		raise SystemExit(f"missing in-range table object {kind} {name}")
	return found["x"], found["y"]


def _check_bindings(script: str, bindings: dict[int, list[str]], category: str) -> None:
	for address, patterns in bindings.items():
		for pattern in patterns:
			if not re.search(pattern, script):
				raise SystemExit(f"{category} {address}: the retained script does not bind it as expected ({pattern})")


# --- OBJ export --------------------------------------------------------------------------------------------
def _mesh_pieces(obj: Path, names: set[str]) -> dict[str, list[tuple[int, tuple[float, float, float, float], tuple[float, float]]]]:
	"""Connected pieces of the named objects of a world-space OBJ export: vertex count, x/y bounds and z range in VPU."""
	vertices: dict[str, dict[int, tuple[float, float, float]]] = {name: {} for name in names}
	faces: dict[str, list[list[int]]] = {name: [] for name in names}
	count = 0
	current = None
	with obj.open("rb") as stream:
		for line in stream:
			head = line[:2]
			if head == b"o ":
				current = line[2:].strip().decode("utf-8")
			elif head == b"v ":
				if current in names:
					vertices[current][count] = tuple(float(value) for value in line.split()[1:4])
				count += 1
			elif head == b"f " and current in names:
				faces[current].append([int(token.split(b"/")[0]) - 1 for token in line.split()[1:]])
	result = {}
	for name in sorted(names):
		if not vertices[name]:
			raise SystemExit(f"missing mesh object {name} in the OBJ export")
		first_at: dict[tuple[float, ...], int] = {}
		parent = {index: first_at.setdefault(tuple(round(c, 1) for c in point), index) for index, point in vertices[name].items()}

		def find(index: int) -> int:
			while parent[index] != index:
				parent[index] = parent[parent[index]]
				index = parent[index]
			return index

		for face in faces[name]:
			root = find(face[0])
			for index in face[1:]:
				other = find(index)
				if other != root:
					parent[other] = root
		groups: dict[int, list[tuple[float, float, float]]] = {}
		for index, point in vertices[name].items():
			groups.setdefault(find(index), []).append(point)
		pieces = []
		for points in groups.values():
			xs = [point[0] for point in points]
			ys = [point[1] for point in points]
			zs = [point[2] for point in points]
			pieces.append((len(points), (min(xs), min(ys), max(xs), max(ys)), (min(zs), max(zs))))
		result[name] = sorted(pieces, key=lambda piece: (-piece[0], piece[1]))
	return result


def _bounds(pieces: list) -> tuple[tuple[float, float, float, float], tuple[float, float]]:
	return (
		(min(p[1][0] for p in pieces), min(p[1][1] for p in pieces), max(p[1][2] for p in pieces), max(p[1][3] for p in pieces)),
		(min(p[2][0] for p in pieces), max(p[2][1] for p in pieces)),
	)


def _mesh_entry(name: str, pieces: list, note: str | None) -> dict[str, Any]:
	(x0, y0, x1, y1), (z0, z1) = _bounds(pieces)
	x, y = _normal((x0 + x1) / 2, (y0 + y1) / 2)
	entry: dict[str, Any] = {
		"object": name, "type": "Primitive", "x": x, "y": y,
		"mesh": {"centre": [round((x0 + x1) / 2, 1), round((y0 + y1) / 2, 1)], "height": [round(-z1, 1) + 0.0, round(-z0, 1) + 0.0], "pieces": len(pieces)},
	}
	if note:
		entry["projection"] = note
	return entry


MESH_OBJECTS = {"Moon", "Rocket", "RampLiftVisual", "trapDoorPrim", "P49", "P64", "bumperbulb1", "bumperbulb2", "bumperbulb3", OBJ_CONTROL[1]}


def _obj_pieces(extracted: Path, obj: Path) -> tuple[dict, dict]:
	if hashlib.sha256(obj.read_bytes()).hexdigest() != OBJ_SHA256:
		raise SystemExit("the OBJ export is not the pinned world-space export of the retained table")
	pieces = _mesh_pieces(obj, MESH_OBJECTS)
	bumper = _item(extracted, "Bumper", OBJ_CONTROL[0])["center"]
	(x0, y0, x1, y1), _ = _bounds(pieces[OBJ_CONTROL[1]])
	offset = round(math.dist(((x0 + x1) / 2, (y0 + y1) / 2), (bumper["x"], bumper["y"])), 2)
	if offset > 1.0:
		raise SystemExit(f"the OBJ export's {OBJ_CONTROL[1]} lies {offset} VPU from the stored bumper centre")
	return pieces, {"table_object": f"Bumper {OBJ_CONTROL[0]}", "mesh_object": OBJ_CONTROL[1], "offset": offset}


# --- Entries -----------------------------------------------------------------------------------------------
def _light(extracted: Path, name: str) -> dict[str, Any]:
	return _item(extracted, "Light", name)


def _insert_light(extracted: Path, by_key: dict, name: str, note: str) -> dict[str, Any]:
	light = _light(extracted, name)
	if not light["is_bulb_light"] or light["show_bulb_mesh"]:
		raise SystemExit(f"insert light {name} is not a bulb light without a bulb mesh")
	x, y = _point(by_key, "Light", name)
	return {"object": name, "type": "Light", "x": x, "y": y, "projection": note}


def _double(extracted: Path, by_key: dict, entry: dict[str, Any], name: str) -> None:
	"""Record a render double of an entry's light, refusing one that does not stack on the same insert."""
	x, y = _point(by_key, "Light", name)
	if math.dist((x, y), (entry["x"], entry["y"])) >= STACK_DISTANCE:
		raise SystemExit(f"light {name} does not stack on {entry['object']}")
	light = _light(extracted, name)
	if light["show_bulb_mesh"]:
		raise SystemExit(f"render double {name} draws a bulb")
	entry.setdefault("doubles", []).append(name)


def _entries(extracted: Path, by_key: dict, pieces: dict, rows: list[tuple[str, str, str | None]]) -> list[dict]:
	entries = []
	for kind, name, note in rows:
		if kind == "mesh":
			entries.append(_mesh_entry(name, pieces[name], note))
			continue
		if kind == "flash":
			entries.append(_insert_light(extracted, by_key, name, note or ""))
			continue
		if kind == "dome":
			base = _item(extracted, "Primitive", name)
			if tuple(base["size"].values()) != (22.0, 18.0, 22.0):
				raise SystemExit(f"flasher dome {name} is not a stored-position dome primitive")
			x, y = _point(by_key, "Primitive", name)
			entry = {"object": name, "type": "Primitive", "x": x, "y": y, "note": DOME, "drawing": DOME_DRAWINGS[name], "height": base["position"]["z"]}
			if note:
				entry["projection"] = note
			entries.append(entry)
			continue
		x, y = _point(by_key, kind, name)
		entry = {"object": name, "type": kind, "x": x, "y": y}
		if note:
			entry["projection"] = note
		entries.append(entry)
	return entries


def _lamps(extracted: Path, by_key: dict, pieces: dict, script: str) -> dict[str, list[dict]]:
	assigned: dict[int, list[str]] = {}
	for number, name in re.findall(r"^\s*Lampz\.MassAssign\((\d+)\)\s*=\s*(\w+)", script, re.M):
		assigned.setdefault(int(number), []).append(name)
	primitives: dict[int, list[str]] = {}
	for number, name in re.findall(r'^\s*Lampz\.Callback\((\d+)\)\s*=\s*"DisableLighting (\w+),', script, re.M):
		primitives.setdefault(int(number), []).append(name)
	lamps: dict[str, list[dict]] = {}
	for address in INSERT_LIGHT_LAMPS:
		if assigned.get(address) != [f"l{address}", f"l{address}a"]:
			raise SystemExit(f"lamp {address}: InitLampsNF assigns {assigned.get(address)}")
		entry = _insert_light(extracted, by_key, f"l{address}", INSERT)
		_double(extracted, by_key, entry, f"l{address}a")
		lamps[str(address)] = [entry]
	for address in INSERT_A_LAMPS:
		if assigned.get(address) != [f"l{address}a"]:
			raise SystemExit(f"lamp {address}: InitLampsNF assigns {assigned.get(address)}")
		lamps[str(address)] = [_insert_light(extracted, by_key, f"l{address}a", INSERT)]
	if assigned.get(28) != ["L28"]:
		raise SystemExit(f"lamp 28: InitLampsNF assigns {assigned.get(28)}")
	lamps["28"] = [_insert_light(extracted, by_key, "l28", INSERT)]
	for address in PRIMITIVE_LAMPS:
		if address in assigned or primitives.get(address) != [f"p{address}"]:
			raise SystemExit(f"lamp {address}: InitLampsNF assigns {assigned.get(address)} and callbacks {primitives.get(address)}")
		x, y = _point(by_key, "Primitive", f"p{address}")
		lamps[str(address)] = [{"object": f"p{address}", "type": "Primitive", "x": x, "y": y, "projection": INSERT_PRIMITIVE}]
	for address, name in RAMP_PRIMITIVE_LAMPS.items():
		if address in assigned or [item.casefold() for item in primitives.get(address, [])] != [name.casefold()]:
			raise SystemExit(f"lamp {address}: InitLampsNF assigns {assigned.get(address)} and callbacks {primitives.get(address)}")
		lamps[str(address)] = [_mesh_entry(name, pieces[name], RAMP_PRIMITIVE)]
	for address, (light_name, bulb, bumper) in BUMPER_LAMPS.items():
		number = bumper[-1]
		if assigned.get(address) != [f"bumpersmalllight{number}", f"bumperbiglight{number}", f"bumpershadow{number}", f"bumperhighlight{number}"]:
			raise SystemExit(f"lamp {address}: InitLampsNF assigns {assigned.get(address)}")
		if not re.search(rf'Lampz\.Callback\({address}\) = "bumperbulb{number}flash"', script):
			raise SystemExit(f"lamp {address}: no bumper bulb callback")
		centre = _light(extracted, light_name)["center"]
		holding = [piece for piece in pieces[bulb] if piece[1][0] <= centre["x"] <= piece[1][2] and piece[1][1] <= centre["y"] <= piece[1][3]]
		largest = max(holding, key=lambda piece: piece[0]) if holding else None
		if largest is None or largest is not pieces[bulb][0]:
			raise SystemExit(f"lamp {address}: {light_name} does not sit on the main piece of {bulb}")
		(x0, y0, x1, y1), (z0, z1) = largest[1], largest[2]
		x, y = _normal((x0 + x1) / 2, (y0 + y1) / 2)
		bumper_point = _point(by_key, "Bumper", bumper)
		if math.dist((x, y), bumper_point) > 0.01:
			raise SystemExit(f"lamp {address}: bulb {bulb} is not at {bumper}")
		lamps[str(address)] = [{
			"object": bulb, "type": "Primitive", "x": x, "y": y, "light": light_name, "bumper": bumper,
			"mesh": {"centre": [round((x0 + x1) / 2, 1), round((y0 + y1) / 2, 1)], "height": [round(-z1, 1) + 0.0, round(-z0, 1) + 0.0]},
			"note": BUMPER_LAMP, "drawing": f"the lamp matrix names {address} {BUMPER_LAMP_NAMES[address]}, the lamp of {bumper}",
		}]
	if assigned.get(61) != ["L61"]:
		raise SystemExit(f"lamp 61: InitLampsNF assigns {assigned.get(61)}")
	lamps["61"] = [_insert_light(extracted, by_key, "l61", POST_LAMP)]
	placed = {int(address) for address in lamps}
	expected = set(range(1, 81)) - set(UNUSED_LAMPS) - set(CABINET_LAMPS) - set(OFF_PLAYFIELD_LAMPS)
	if placed != expected:
		raise SystemExit(f"placed lamps {sorted(placed ^ expected)} differ from the expected set")
	return dict(sorted(lamps.items(), key=lambda item: int(item[0])))


def _off_playfield(extracted: Path, script: str) -> tuple[dict, dict]:
	lamps = {}
	for address, (objects, reason) in OFF_PLAYFIELD_LAMPS.items():
		if not re.search(rf"Lampz\.MassAssign\({address}\)\s*=\s*{objects[0][1]}\b", script, re.IGNORECASE):
			raise SystemExit(f"lamp {address}: InitLampsNF does not assign {objects[0][1]}")
		rows = []
		for kind, name in objects:
			item = _item(extracted, kind, name)
			if kind == "Light":
				x, y, height = item["center"]["x"], item["center"]["y"], item["height"]
			else:
				xs = [point["x"] for point in item["drag_points"]]
				ys = [point["y"] for point in item["drag_points"]]
				x, y, height = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, item["height"]
			rows.append({"object": name, "type": kind, "vpu": [round(x, 1), round(y, 1)], "height": height})
		lamps[str(address)] = {"objects": rows, "reason": reason}
	solenoids = {}
	for address, rows in UNPLACED_SOLENOID_OBJECTS.items():
		listed = []
		for kind, name, reason in rows:
			if kind == "dome":
				item = _item(extracted, "Primitive", name)
				listed.append({"object": name, "type": "Primitive", "vpu": [round(item["position"]["x"], 1), round(item["position"]["y"], 1)], "height": item["position"]["z"], "reason": reason})
			else:
				item = _item(extracted, kind, name)
				listed.append({"object": name, "type": kind, "vpu": [round(item["center"]["x"], 1), round(item["center"]["y"], 1)], "height": item["height"], "reason": reason})
		solenoids[str(address)] = listed
	return lamps, solenoids


def _gi(extracted: Path, by_key: dict, script: str) -> tuple[list[dict], list[dict]]:
	"""One socket per stack of GI-collection lights that holds a drawn bulb; the stacks without one are listed apart."""
	if not re.search(r"For each xx in GI:xx\.State = 1", script) or not re.search(r'set GICallback = GetRef\("UpdateGI"\)', script):
		raise SystemExit("UpdateGI does not drive the GI collection")
	collections = {item["name"]: item["items"] for item in json.loads((extracted / "collections.json").read_text(encoding="utf-8"))}
	lights = []
	for name in sorted(collections["GI"], key=str.casefold):
		light = _light(extracted, name)
		x, y = _point(by_key, "Light", name)
		lights.append({"object": name, "x": x, "y": y, "bulb": bool(light["show_bulb_mesh"]), "falloff": light["falloff_radius"], "height": light["height"]})
	stacks: list[list[dict]] = []
	for light in lights:
		joined = [stack for stack in stacks if any(math.dist((light["x"], light["y"]), (other["x"], other["y"])) < STACK_DISTANCE for other in stack)]
		merged = [light] + [member for stack in joined for member in stack]
		stacks = [stack for stack in stacks if stack not in joined] + [merged]
	sockets, unplaced = [], []
	for stack in sorted(stacks, key=lambda members: min(member["object"].casefold() for member in members)):
		members = sorted(stack, key=lambda member: member["object"].casefold())
		bulbs = sorted((member for member in members if member["bulb"]), key=lambda member: (member["falloff"], member["object"].casefold()))
		names = [member["object"] for member in members]
		if not bulbs:
			unplaced.append({"objects": names, "x": members[0]["x"], "y": members[0]["y"], "reason": "no light of this stack draws a bulb, so it marks no socket"})
			continue
		if len(bulbs) > 1:
			raise SystemExit(f"G.I. stack {names} draws {len(bulbs)} bulbs")
		chosen = bulbs[0]
		sockets.append({"object": chosen["object"], "x": chosen["x"], "y": chosen["y"], "height": chosen["height"], "doubles": [name for name in names if name != chosen["object"]]})
	return sockets, unplaced


def _display(extracted: Path, by_key: dict, script: str) -> dict[str, Any]:
	if not re.search(r"Digits\(0\) \s*= Array\(led0,led1,led2,led3,led4,led5,led6\)", script) or not re.search(r"mb\.state=mbl", script):
		raise SystemExit("pUpdateLED does not paint display 0 on mb")
	x, y = _point(by_key, "Light", "mb")
	return {"0": [{"object": "mb", "type": "Light", "x": x, "y": y, "note": LED}]}


def build(extracted: Path, vpx: Path, obj: Path) -> dict:
	by_key = _candidates(extracted, vpx)
	script = (extracted / "script.vbs").read_text(encoding="latin-1").replace("\r\n", "\n")
	_check_bindings(script, SWITCH_BINDINGS, "switch")
	_check_bindings(script, SOLENOID_BINDINGS, "solenoid")
	if set(SWITCH_BINDINGS) != set(SWITCHES) or set(SOLENOID_BINDINGS) != set(SOLENOIDS):
		raise SystemExit("every placed device needs a checked script binding")
	pieces, control = _obj_pieces(extracted, obj)
	switches = {str(address): _entries(extracted, by_key, pieces, rows) for address, rows in sorted(SWITCHES.items())}
	for address, text in SWITCH_DRAWINGS.items():
		for entry in switches[str(address)]:
			entry["drawing"] = text
	solenoids = {str(address): _entries(extracted, by_key, pieces, rows) for address, rows in sorted(SOLENOIDS.items())}
	for address, text in SOLENOID_DRAWINGS.items():
		for entry in solenoids[str(address)]:
			entry["drawing"] = text
	lamps = _lamps(extracted, by_key, pieces, script)
	off_lamps, unplaced_solenoids = _off_playfield(extracted, script)
	sockets, unplaced_gi = _gi(extracted, by_key, script)
	return {
		"format": "pinmame-apollo-13-spatial-seed",
		"version": 1,
		"machine_id": "sega.apollo-13.1995",
		"table": {
			"name": TABLE_NAME, "sha256": TABLE_SHA256, "bytes": TABLE_BYTES, "width": BOUNDS["right"], "height": BOUNDS["bottom"], "units": "vpx",
			"obj_sha256": OBJ_SHA256, "obj_control": control, "vpxtool_version": VPXTOOL_VERSION,
			"extraction": {"files": EXTRACTION_FILE_COUNT, "bytes": EXTRACTION_TOTAL_BYTES, "manifest_sha256": EXTRACTION_MANIFEST_SHA256},
		},
		"switch": switches,
		"solenoid": solenoids,
		"unplaced_solenoid_objects": unplaced_solenoids,
		"lamp": lamps,
		"off_playfield_lamps": off_lamps,
		"gi": {"0": sockets},
		"unplaced_gi_lights": unplaced_gi,
		"display": _display(extracted, by_key, script),
	}


def canonical(value: dict) -> str:
	return json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--extracted", type=Path, required=True)
	parser.add_argument("--vpx", type=Path)
	parser.add_argument("--obj", type=Path, help="the retained vpxtool export obj --units vpu export of the table")
	mode = parser.add_mutually_exclusive_group()
	mode.add_argument("--write-extraction-manifest", type=Path, help="write the retained extraction manifest here and print its identity")
	mode.add_argument("--check", action="store_true")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		manifest = build_extraction_manifest(args.extracted)
		args.write_extraction_manifest.write_bytes(canonical_bytes(manifest))
		print("files={} bytes={} manifest_sha256={}".format(*extraction_identity(manifest)))
		return
	if args.vpx is None or args.obj is None:
		parser.error("--vpx and --obj are required to build the seed")
	text = canonical(build(args.extracted, args.vpx, args.obj))
	if args.check:
		if not SEED_PATH.is_file() or SEED_PATH.read_bytes() != text.encode("utf-8"):
			raise SystemExit(f"Apollo 13 spatial seed drift: {SEED_PATH}")
		print("Apollo 13 spatial seed matches the retained extraction.")
		return
	SEED_PATH.parent.mkdir(parents=True, exist_ok=True)
	SEED_PATH.write_bytes(text.encode("utf-8"))
	print(f"Wrote {SEED_PATH}")


if __name__ == "__main__":
	main()
