"""Deterministic curation data of Williams Big Guns (1987, System 11A, model 557).

The tables are transcriptions of the manual that the excerpts under ``evidence/excerpts/williams.big-guns.1987/`` quote in full,
and ``ROM_*`` are the names the L-8 ROM displays in its own service tests, where the runtime evidence checks each of them.
``system11_record`` builds the definition from this module, ``system11_spatial`` the positions and
``system11_service_evidence`` the runtime evidence.

Big Guns is ``INITGAME(bguns, GEN_S11A, s11_dispS11a, 12, FLIP_SWNO(52,53), 0, 0)``: the A/C select relay is solenoid 12, no switch
reports it, and the cabinet flipper buttons are copied into the lane-change switches 52 and 53. The record stays partial: the
two bulbs behind the back panel, the general illumination above the board and a few raised parts have no settled position.
"""

from __future__ import annotations

from urllib.parse import quote

SLUG = "big-guns"
MACHINE_ID = "williams.big-guns.1987"
MACHINE = {"name": "Big Guns", "manufacturer": "Williams", "year": 1987, "model_number": "557", "ipdb_id": 250, "opdb_id": "G4d8k-MJ5Z8"}
GAME = "bguns_l8"
HARDWARE_GENERATION = "0x100"
CPU_BOARD = "System 11 CPU board (D-11392-557)"
AUX_BOARD = "D-11813-557 Aux Power Driver Board"
KNOWLEDGE = "knowledge/williams/big-guns-1987.md"
FLIP_SWNO = (52, 53)
FLIP_SWNO_TEXT = "FLIP_SWNO(52,53)"
MUXSW2 = False
INSERT_LETTER = "bb"
UPPER_FLIPPER_NOTE = "; the game's two upper flippers hang on the same cabinet buttons as the lower ones, so a consumer moves them with 45-48 as well."

REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG = f"pinmame.catalog.{REVISION[:12]}"
CORE = f"pinmame.core.{REVISION[:12]}"
MANUAL = "manual.williams.big-guns.1987"
NOTICE = "notice.williams.big-guns.revision-a"
DIAGRAMS = "schematics.williams.big-guns.owner-scan"
IPDB = "ipdb.250"
CARD = "instruction-card.williams.16-557-1"
FLYER = "flyer.williams.big-guns"
RUNTIME_SOURCE = "runtime.big-guns.l8-service-and-mechanisms"
SCRIPT = "vpx-script.big-guns.archive"
TABLE = "vpx-table.big-guns.archive"
EXTRACTION = "vpx-extraction.big-guns.archive"
PHOTOS = "photographs.big-guns.owners"

ROM_ARCHIVE_SHA256 = {
	"bguns_l7": "201c284869ebc8f59c264eb575d977ba62e3d45e0ce1abd12359456e89e1efaf",
	"bguns_l8": "81f600bfa7e6dbb0e0af414db0d910e8c7d631d8e3d625f2d13370bed2eeeaac",
	"bguns_la": "c462c75a36de718a98acac13dfea5fde156c993058c8913c7ca2a89fc8917e08",
	"bguns_p1": "75db7386f02377e3b58105816edfb642c0335b0c6b1c5af6851c9b59eb3435cc",
}

# ---------------------------------------------------------------- what the ROM displays

UNUSED_SWITCHES = frozenset({2, 14, 16, *range(46, 52), 62})
_GUARDS = {
	25: "L. GUARD BOTTOM1", 26: "L. GUARD BOTTOM2", 27: "L. GUARD MIDDLE", 28: "L. GUARD TOP2", 29: "L. GUARD TOP1", 30: "R. GUARD TOP1", 31: "R. GUARD TOP2", 32: "R. GUARD MIDDLE", 33: "R. GUARD BOTTOM2",
	34: "R. GUARD BOTTOM1",
}
_DROPS = {17: "L. DROP TOP", 18: "L. DROP MIDDLE", 19: "L. DROP BOTTOM", 20: "R. DROP TOP", 21: "R. DROP MIDDLE", 22: "R. DROP BOTTOM"}
_CHAMBER = {41: "B.B. PLAY LEFT 1", 42: "B.B. PLAY LEFT 2", 43: "B.B. PLAY CENTER", 44: "B.B. PLAY RIGHT 2", 45: "B.B. PLAY RIGHT 1"}
ROM_SWITCH_NAMES = {
	**{number: f"{number} NOT USED" for number in UNUSED_SWITCHES - {62}}, 1: "PLUMB TILT", 3: "CREDIT BUTTON", 4: "RIGHT COIN SW.", 5: "CENTER COIN SW.", 6: "LEFT COIN SW.", 7: "SLAM TILT", 8: "HISCORE RESET",
	9: "PLAYFLD TILT", 10: "OUTHOLE", 11: "TROUGH 1 BALL", 12: "TROUGH 2 BALLS", 13: "TROUGH 3 BALLS", 15: "POST DOWN", **_DROPS, 23: "LEFT RETURN", 24: "RIGHT RETURN", **_GUARDS, 35: "LEFT EJECT",
	36: "RIGHT EJECT", 37: "LEFT CANNON", 38: "RIGHT CANNON", 39: "LEFT TROLL", 40: "RIGHT TROLL", **_CHAMBER, 52: "L. LANE CHANGE", 53: "R. LANE CHANGE", 54: "SHOOTER SWITCH", 55: "LEFT ADV. 'X'",
	56: "RIGHT ADV. 'X'", 57: "BALL POPPER", 58: "FORCE FIELD", 59: "TOWER SWITCH", 60: "LEFT OUTLANE", 61: "RIGHT OUTLANE", 62: "G. SCORE BOARD", 63: "LEFT KICKER", 64: "RIGHT KICKER",
}
ROM_LAMP_NAMES = {
	**{number - 40: name for number, name in _CHAMBER.items()}, 6: "FLIPPER POST", 7: "SHOOT AGAIN", 8: "POPPER LOCK", 9: "BACKBOX EX. BALL", 10: "GUARDS 50K", 11: "GUARDS 100K", 12: "GUARDS 150K",
	13: "GUARDS 200K", 14: "GUARDS SPECIAL", 15: "LEFT OUTLANE", 16: "RIGHT OUTLANE", **_DROPS, 23: "LEFT RETURN", 24: "RIGHT RETURN", **_GUARDS, 35: "L. TOP LOCK", 36: "R. TOP LOCK", 37: "L. BOT. LOCK",
	38: "R. BOT. LOCK", 39: "LEFT SPECIAL", 40: "RIGHT SPECIAL", **{number: f"BONUS {number - 39} X" for number in range(41, 49)}, **{number: f"B.B. LEFT SEQ {number - 48}" for number in range(49, 54)},
	54: "DOUBLE SCORE", 55: "LEFT ADV. 'X'", 56: "RIGHT ADV. 'X'", **{number: f"B.B.RIGHT SEQ {number - 56}" for number in range(57, 62)}, 62: "FORCE FIELD", 63: "LEFT TROLL", 64: "RIGHT TROLL",
}
# step: (A side, C side); the C name belongs to the public address step + 24
ROM_COIL_NAMES = {
	1: ("OUTHOLE", "POPPERS F.L."), 2: ("BALL RELEASE", "BOT.L. F.L. B.B.QUEEN"), 3: ("BALL POPPER", "BOT.R. F.L. B.B. MAN"), 4: ("LEFT EJECT", "B.B. C. F.L."), 5: ("RIGHT EJECT", "L.CAN. F.L. B.B. L. F.L."),
	6: ("LEFT CANNON", "R.CAN. F.L. B.B. R. F.L."), 7: ("RIGHT CANNON", "L. TROLL B.B. BIG"), 8: ("KNOCKER", "R. TROLL B.B. GUNS"), 9: ("LEFT PLAY. G.I.",), 10: ("RIGHT PLAY. G.I.",), 11: ("BACKBOX G.I.",), 12: ("A/C SELECT",),
	13: ("R. DROP TARGET",), 14: ("FLIPPER POST",), 15: ("INVINCIBLE",), 16: ("B.B. TOP MID. F.L.",), 17: ("B.B. PLAY. KICKER",), 18: ("OUTLANE KICKER",), 19: ("RIGHT GATE",), 20: ("L. DROP TARGET",), 21: ("LEFT KICKER",),
	22: ("RIGHT KICKER",),
}
FLIPPER_COLUMN = {82: 53, 84: 52}

# ---------------------------------------------------------------- Switch-Matrix Table (PDF 33) and Switches list (PDF 53)

SWITCH_MATRIX = {
	**dict.fromkeys(UNUSED_SWITCHES, "Not Used"), 1: "Plumb Bob Tilt", 3: "Credit Button", 4: "Right Coin Chute", 5: "Center Coin Chute", 6: "Left Coin Chute", 7: "Slam Tilt", 8: "High-Score Reset", 9: "Playfield Tilt",
	10: "Outhole", 11: "Right Ball Trough (1st ball)", 12: "Center Ball Trough (2nd ball)", 13: "Left Ball Trough (3rd ball)", 15: "Flipper Post Down", 17: "Left Drop Target Top", 18: "Left Drop Target Middle",
	19: "Left Drop Target Bottom", 20: "Right Drop Target Top", 21: "Right Drop Target Middle", 22: "Right Drop Target Bottom", 23: "Left Return", 24: "Right Return", 25: "Left Guard Bottom 1", 26: "Left Guard Bottom 2",
	27: "Left Guard Middle", 28: "Left Guard Top 2", 29: "Left Guard Top 1", 30: "Right Guard Top 1", 31: "Right Guard Top 2", 32: "Right Guard Middle", 33: "Right Guard Bottom 2", 34: "Right Guard Bottom 1",
	35: "Left Eject", 36: "Right Eject", 37: "Left Cannon", 38: "Right Cannon", 39: "Left Troll", 40: "Right Troll", 41: "Backbox Playfield Left 1", 42: "Backbox Playfield Left 2", 43: "Backbox Playfield Center",
	44: "Backbox Playfield Right 2", 45: "Backbox Playfield Right 1", 52: "Left Flipper Lane Change", 53: "Right Flipper Lane Change", 54: "Ball Shooter Lane", 55: "Left Advance 'X'", 56: "Right Advance 'X'",
	57: "Ball Popper", 58: "Force Field", 59: "Tower", 60: "Left Outlane", 61: "Right Outlane", 62: "Not Used (German Score Board)", 63: "Left Kicker", 64: "Right Kicker",
}
_ROLLOVER, _COIN, _LANE = "5647-12073-10", "904845*", "5647-12133-05"
SWITCH_LIST = {
	**{number: ("Not Used", "") for number in UNUSED_SWITCHES}, 1: ("A-8630", "Plumb Bob Tilt"), 3: ("SW-1A-126", "Credit Button"), 4: (_COIN, "Right Coin Chute"), 5: (_COIN, "Center Coin Chute"), 6: (_COIN, "Left Coin Chute"),
	7: ("904704*", "Slam Tilt"), 8: ("5641-09369-00", "High Score Reset"), 9: ("B-8306-1", "Playfield Tilt"), 10: ("17-1067", "Outhole"), 11: ("5647-12073-08", "Right Ball Trough"), 12: ("5647-09957-00", "Rt. Center Trough"),
	13: ("5647-09957-00", "Left Center Trough"), 15: ("5647-12073-09", "\"Forcefield\" Down"), 17: ("p/o C-11318", "Upr L Drop Target"), 18: ("p/o C-11318", "Mid L Drop Target"), 19: ("p/o C-11318", "Lwr L Drop Target"),
	20: ("p/o C-11318", "Upr R Drop Target"), 21: ("p/o C-11318", "Mid R Drop Target"), 22: ("p/o C-11318", "Lwr R Drop Target"), 23: (_ROLLOVER, "Left Return Lane"), 24: (_ROLLOVER, "Right Return Lane"),
	25: ("B-11696-4", "L Guard Bot 1"), 26: ("B-11696-4", "L Guard Bot 2"), 27: ("B-11696-4", "L Guard Middle"), 28: ("B-11696-4", "L Guard Top 2"), 29: ("B-11696-4", "L Guard Top 1"), 30: ("B-11696-2", "R Guard Top 1"),
	31: ("B-11696-2", "R Guard Top 2"), 32: ("B-11696-2", "R Guard Middle"), 33: ("B-11696-2", "R Guard Bot 2"), 34: ("B-11696-2", "R Guard Bot 1"), 35: ("17-1012", "Left Eject Hole"), 36: ("17-1012", "Right Eject Hole"),
	37: ("17-1067", "Left Cannon"), 38: ("17-1067", "Right Cannon"), 39: ("B-11854-6", "Left Troll"), 40: ("B-11854-6", "Right Troll"), 41: (_LANE, "King Chmbr Left 1"), 42: (_LANE, "King Chmbr Left 2"),
	43: (_LANE, "King Chmbr Middle"), 44: (_LANE, "King Chmbr Right 2"), 45: (_LANE, "King Chmbr Right 1"), 52: ("B-9951-1", "L Flipper Lane Change"), 53: ("B-9951", "R Flipper Lane Change"), 54: ("5647-12073-04", "Ball Shooter Lane"),
	55: (_ROLLOVER, "Left Adv. \"X\""), 56: (_ROLLOVER, "Right Adv. \"X\""), 57: ("A-11658", "Ball Popper"), 58: ("B-11696-2", "Forcefield (top of P'fld)"), 59: ("5647-12073-04", "Tower"), 60: (_ROLLOVER, "Left Drain Lane"),
	61: (_ROLLOVER, "Right Drain Lane"), 62: ("Not Used (German Score Board)", ""), 63: ("B-8309-1", "Left Kicker**"), 64: ("B-8309-1", "Right Kicker**"),
}
OPTIONAL_SWITCHES: frozenset[int] = frozenset()
SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 3: "Credit Button", 4: "Right Coin Chute", 5: "Center Coin Chute", 6: "Left Coin Chute", 7: "Slam Tilt", 8: "High Score Reset", 9: "Playfield Tilt", 10: "Outhole", 11: "Right Ball Trough (1st Ball)",
	12: "Center Ball Trough (2nd Ball)", 13: "Left Ball Trough (3rd Ball)", 15: "Flipper Post Down", 17: "Left Drop Target (Top)", 18: "Left Drop Target (Middle)", 19: "Left Drop Target (Bottom)", 20: "Right Drop Target (Top)",
	21: "Right Drop Target (Middle)", 22: "Right Drop Target (Bottom)", 23: "Left Return Lane", 24: "Right Return Lane", 25: "Left Guard Bottom 1", 26: "Left Guard Bottom 2", 27: "Left Guard Middle", 28: "Left Guard Top 2",
	29: "Left Guard Top 1", 30: "Right Guard Top 1", 31: "Right Guard Top 2", 32: "Right Guard Middle", 33: "Right Guard Bottom 2", 34: "Right Guard Bottom 1", 35: "Left Eject", 36: "Right Eject", 37: "Left Cannon",
	38: "Right Cannon", 39: "Left Troll", 40: "Right Troll", 41: "King's Chamber Lane Left 1", 42: "King's Chamber Lane Left 2", 43: "King's Chamber Lane Center", 44: "King's Chamber Lane Right 2", 45: "King's Chamber Lane Right 1",
	52: "Left Flipper Lane Change", 53: "Right Flipper Lane Change", 54: "Ball Shooter Lane", 55: "Left Advance X Lane", 56: "Right Advance X Lane", 57: "Ball Popper", 58: "Force Field Target", 59: "Tower", 60: "Left Outlane",
	61: "Right Outlane", 63: "Left Kicker (Sling)", 64: "Right Kicker (Sling)",
}
SWITCH_TYPES = {1: "tilt", 3: "button", 7: "tilt", 8: "button", 9: "tilt", **dict.fromkeys(range(17, 23), "opto")}
SWITCH_ROLES = {52: "cabinet.flipper", 53: "cabinet.flipper"}
SWITCH_ELSEWHERE = {**dict.fromkeys(range(41, 46), "cabinet_or_service"), 52: "cabinet_or_service", 53: "cabinet_or_service"}

_DROP = (
	"One of the three switches of the bank's opto switch assembly C-11318 (drop target assembly C-11223-2, PDF page 50). The matrix sees the assembly's output, not the beam. It reads 1 while the target is down."
)
_TRAP = "With a ball held here from power-up (run boot-{side}-{what}-l8) the ROM repeated the coil ({coil}) every {every} s."
_GUARD = "One of the ten Guards standup targets. {where}. Each hit lights its lamp of the same number, and all ten light the Left Outlane Kickback and advance the Guards value (lamps 10-14; adjustment 34)."
_LOWER_L, _BANK_L, _LOWER_R, _BANK_R = (
	"It stands in the bank of two at the left edge", "It stands in the bank of three below the left upper flipper", "It stands in the bank of two at the right", "It stands in the bank of three below the right upper flipper",
)
SWITCH_NOTES = {
	1: "In the gameplay run the third closure tilted the game: the ROM dropped its game-on output (23).",
	5: "The list prints a part number for the centre chute as well as for the two outer ones.",
	9: "The Revision A tune-up sheet describes it as a tilt contact under the playfield that lifting and dropping the front of the game closes. It is not a ball sensor, so it takes no playfield placement.",
	10: "With 10 held from power-up (run boot-outhole-l8) the ROM kicked the outhole about every 2 s.",
	11: "The right-hand place of the trough, beside the shooter lane, where the next ball to be served lies.",
	12: "The middle place of the trough. It shares the plate B-8644 with switch 13. The list calls it \"Rt. Center Trough\" after the numbering of a four-ball trough.", 13: "The left-hand place of the trough, which the third ball closes. It shares the plate B-8644 with switch 12.",
	15: (
		"Closed while the Force Field post between the flippers is down, its rest position. With it open from power-up (run boot-post-up-l8) the ROM pulsed the post's coil (14) three times and gave up; the Revision A tune-up sheet speaks of five tries."
	),
	17: _DROP + " Advance X (55) or the Left Troll (39) behind the fallen bank scores and makes the ROM raise it.", 18: _DROP, 19: _DROP,
	20: _DROP + " Advance X (56) or the Right Troll (40) behind the fallen bank scores and makes the ROM raise it.", 21: _DROP, 22: _DROP,
	23: "In the gameplay run it lit the Force Field lamp (62) for the target 58. Killing the Trolls lights Extra Ball here (lamp 23).", 24: "In the gameplay run it lit the Force Field lamp (62) for the target 58. Killing the Trolls lights Extra Ball here (lamp 24).",
	25: _GUARD.format(where=_LOWER_L), 26: _GUARD.format(where=_LOWER_L), 27: _GUARD.format(where=_BANK_L), 28: _GUARD.format(where=_BANK_L), 29: _GUARD.format(where=_BANK_L),
	30: _GUARD.format(where=_BANK_R), 31: _GUARD.format(where=_BANK_R), 32: _GUARD.format(where=_BANK_R), 33: _GUARD.format(where=_LOWER_R), 34: _GUARD.format(where=_LOWER_R),
	35: "A ball here is Lock 1 or 2: the ROM threw it into the left cannon about 1.0 s later in the multi-ball run. " + _TRAP.format(side="left", what="eject", coil=4, every=3.8),
	36: "The other lock. In the multi-ball run the ROM threw the ball into the right cannon about 1.0 s later. " + _TRAP.format(side="right", what="eject", coil=5, every=3.8),
	37: "It stands below the ball cup at the free end of the cannon's arm and closes while a ball lies in the cup. " + _TRAP.format(side="left", what="cannon", coil=6, every=2.05),
	38: "It stands below the ball cup at the free end of the cannon's arm and closes while a ball lies in the cup. " + _TRAP.format(side="right", what="cannon", coil=7, every=2.05),
	39: "A yellow standup target behind the left drop targets. Hit behind the fallen bank in the gameplay run it scored and made the ROM raise the bank (20) 0.5 s later; it also released the Right Gate (19) and relit lamp 16.",
	40: "A yellow standup target behind the right drop targets. Hit behind the fallen bank it made the ROM raise the bank (13) 0.5 s later (run popper-and-drops-l8).",
	41: "One of the five lanes of the King's Chamber, the small playfield behind the backglass.", **{number: "One of the five lanes of the King's Chamber; see switch 41." for number in range(42, 46)},
	52: "A leaf switch on the left flipper assembly (B-9951-1) that follows the left cabinet button.", 53: "A leaf switch on the right flipper assembly (B-9951) that follows the right cabinet button; the apron says that the right flipper advances the King's Chamber.",
	55: "It lies in the loop behind the left drop targets. Advance X made behind the fallen bank in the gameplay run raised the bank (20) 0.1 s later.", 56: "It lies in the loop behind the right drop targets. Advance X made behind the fallen bank raised the bank (13) 0.1 s later (run popper-and-drops-l8).",
	57: "A ball here waits until the King's Chamber shot is over: 17 fires first and 3 pops the ball about 1.5 s later (run popper-and-drops-l8). With it held from power-up (run boot-popper-l8) the ROM repeated 3 every 3.8 s.",
	58: "The target at the rear between the two loops. Unlit it did nothing in the gameplay run; with lamp 62 lit it raised the post (14).",
	59: (
		"A wire switch on the raised rail of the plunger shot, in the middle one of its lanes (instruction card: \"Making Center Lane on Shooter Lane Elevated Ramp scores 100,000\"). In the gameplay run it showed \"TOWER BONUS 100,000\". The Switches list's "
		"drawing has no callout for it."
	),
	60: "In the gameplay run the kickback (18) fired 0.02 s after this switch closed while lamp 15 was lit.",
	61: "In the gameplay run the ROM energized the Right Gate (19) about 1.6 s after this switch closed, once lamp 16 had blinked out.",
	62: "The manual reserves the position for the German score board and the ROM calls it by that name.",
	63: "The list footnotes the separate kicker actuating switch (A-4834-H; B-8734 w/RC), a contact without a matrix address.", 64: "The list footnotes the separate kicker actuating switch (A-4834-H; B-8734 w/RC), a contact without a matrix address.",
}
SWITCH_SCRIPT = {
	1: "vpmNudge.TiltSwitch = swTilt (line 180), which S11.VBS defines as 1", **{number: "the ball stack bsTrough.InitSw 10,11,12,13 (line 186)" for number in range(10, 14)},
	15: "the callback of 14 opens it with the post up and closes it with the post down (lines 106-122), and the table starts with it closed (line 225)",
	**{number: "the drop target bank dtL (lines 209-211 and 279-281)" for number in (17, 18, 19)}, **{number: "the drop target bank dtR (lines 213-215 and 283-285)" for number in (20, 21, 22)},
	35: "the saucer bsLeftEject.InitSaucer Kicker3,35 (line 202)", 36: "the saucer bsRightEject.InitSaucer Kicker4,36 (line 206)", 37: "the ball stack bsLeftCannon.InitSw 0,37 (line 192)", 38: "the ball stack bsRightCannon.InitSw 0,38 (line 197)",
	**{number: f"sw{number}_Hit pulses {number} (lines 264-276)" for number in (*range(25, 35), 39, 40, 58)}, **{number: f"Trigger{number - 37}_Hit and _unHit (lines 327-336)" for number in range(41, 46)},
	**{number: f"sw{number}_Hit and sw{number}_unHit (lines 289-304)" for number in (23, 24, 54, 55, 56, 59, 60, 61)}, 52: "the left flipper key also writes 52 directly (lines 233 and 240)", 53: "the right flipper key also writes 53 directly (lines 234 and 241)",
	57: "the ball stack bsPopper.InitSw 0,57 (line 218)", 63: "the left slingshot pulses 63", 64: "the right slingshot pulses 64",
}
FLIPPER_KEYS = {
	"left": "The retained script passes the flipper keys to S11.VBS vpmKeyDown and vpmKeyUp (lines 235 and 242), which set Controller.Switch(swLLFlip) with swLLFlip = 84.",
	"right": "The retained script passes the flipper keys to S11.VBS vpmKeyDown and vpmKeyUp (lines 235 and 242), which set Controller.Switch(swLRFlip) with swLRFlip = 82.",
}
FLIPPER_BUTTON = "SW-1010A-13"
FLIPPER_COILS = "FL 11630-50VDC for the two lower flippers and FL 11753-50VDC for the two upper ones, which the same button fires with the lower one of its side"
FLIPPER_CALLBACKS = "The retained script binds SolCallback(sLRFlipper) and SolCallback(sLLFlipper), each to the lower and the upper flipper of its side (lines 33-50)."
DIP_NOTE = " The manual's ROM and Jumper Table (PDF 2) prints W7 among the jumpers fitted for BIG GUNS."
GAME_ON_NOTE = "In the gameplay run it rose 0.05 s after the Credit Button and fell at the third plumb-bob closure (1); the ROM also holds it during its diagnostic tests."

# ---------------------------------------------------------------- Lamp-Matrix Table (PDF 30) and Lamps list (PDF 56)

LAMP_MATRIX = {
	**{number: SWITCH_MATRIX[number + 40] for number in range(1, 6)}, 6: "Flipper Post", 7: "Shoot Again", 8: "Ball Popper Lock", 9: "Backbox Ex. Ball", 10: "Center Guards 50K", 11: "Center Guards 100K",
	12: "Center Guards 150K", 13: "Center Guards 200K", 14: "Center Guards Special", 15: "Left Outlane Kicker", 16: "Right Outlane Gate", **{number: SWITCH_MATRIX[number] for number in range(17, 23)},
	23: "Left Return (Ex. Ball)", 24: "Right Return (Ex. Ball)", **{number: SWITCH_MATRIX[number] for number in range(25, 35)}, 35: "Left Top Lock", 36: "Right Top Lock", 37: "Left Bottom Lock", 38: "Right Bottom Lock",
	39: "Left Outlane Special", 40: "Right Outlane Special", **{number: f"Bonus Mult. {number - 39}X" for number in range(41, 49)}, 49: "Left Backbox Seq. 1 (bottom)", 50: "2", 51: "3",
	52: "4", 53: "5 (top)", 54: "Playfield Double Score", 55: "Left Advance 'X'", 56: "Right Advance 'X'", 57: "Right Backbox Seq. 1 (bottom)", 58: "2",
	59: "3", 60: "4", 61: "5 (top)", 62: "Force Field W/L", 63: "Left Troll", 64: "Right Troll",
}
_LIST_GUARDS = ("bottom 1", "lower 2", "middle", "upper 2", "top 1")
LAMP_LIST = {
	1: "King's Chamber (b/box) left 1", 2: "King's Chamber (b/box) left 2", 3: "King's Chamber (b/box) center", 4: "King's Chamber (b/box) right 2", 5: "King's Chamber (b/box) right 1", 6: "\"Force Field\" (Pop-up Post)",
	8: "Ball Popper Lock Hole", 9: "Backbox EXTRA BALL", 10: "Center Guards - 50K", 11: "Center Guards - 100K", 12: "Center Guards - 150K", 13: "Center Guards - 200K", 14: "Center Guards - SPECIAL",
	17: "Left Drop Target - top", 18: "Left Drop Target - mid", 19: "Left Drop Target - bottom", 20: "Right Drop Target - top", 21: "Right Drop Target - mid", 22: "Right Drop Target - botom", 23: "EXTRA BALL - L Return Lane",
	24: "EXTRA BALL - R Return Lane", **{25 + index: f"Left Guard ({name})" for index, name in enumerate(_LIST_GUARDS)}, **{34 - index: f"Right Guard ({name})" for index, name in enumerate(_LIST_GUARDS)},
	39: "Left Outlane SPECIAL", 40: "Right Outlane SPECIAL", **{number: f"BONUS Mult. - {number - 39}X" for number in range(41, 49)}, 49: "Left B/box Seq. 1 (bottom)", 50: "Left B/box Seq. 2", 51: "Left B/box Seq. 3",
	52: "Left B/box Seq. 4", 53: "Left B/box Seq. 5 (top)", 54: "P/f Double Score", 55: "Left ADVANCE X", 56: "Right ADVANCE X", 57: "Right B/box Seq. 1 (bottom)", 58: "Right B/box Seq. 2", 59: "Right B/box Seq. 3",
	60: "Right B/box Seq. 4", 61: "Right B/box Seq. 5 (top)", 62: "\"Force Field\" W/L",
}
LAMP_LABELS = {
	**{number: SWITCH_LABELS[number + 40] for number in range(1, 6)}, 6: "Force Field Post", 7: "Shoot Again", 8: "Ball Popper Lock", 9: "Extra Ball (Backbox)", 10: "Guards 50K", 11: "Guards 100K", 12: "Guards 150K", 13: "Guards 200K",
	14: "Guards Special", 15: "Left Outlane Kicker", 16: "Right Outlane Gate", 17: "Left Drop Target Arrow (Top)", 18: "Left Drop Target Arrow (Middle)", 19: "Left Drop Target Arrow (Bottom)", 20: "Right Drop Target Arrow (Top)",
	21: "Right Drop Target Arrow (Middle)", 22: "Right Drop Target Arrow (Bottom)", 23: "Left Return Lane Extra Ball", 24: "Right Return Lane Extra Ball", **{number: SWITCH_LABELS[number] for number in range(25, 35)},
	35: "Left Top Lock", 36: "Right Top Lock", 37: "Left Bottom Lock", 38: "Right Bottom Lock", 39: "Left Outlane Special", 40: "Right Outlane Special", **{number: f"Bonus Multiplier {number - 39}X" for number in range(41, 49)},
	**{number: f"Left Backbox Sequence {number - 48}" for number in range(49, 54)}, 54: "Playfield Double Score", 55: "Left Advance X", 56: "Right Advance X", **{number: f"Right Backbox Sequence {number - 56}" for number in range(57, 62)},
	62: "Force Field When Lit", 63: "Left Troll", 64: "Right Troll",
}
_LADDER = (
	"One of the eight squares up the middle of the playfield, 2X nearest the flippers and 9X at the rear. The retained script binds lamp {number} to its light L{number}, which stands at the square of {other}: the table numbers the ladder from the rear, and the "
	"printed figures and the ROM number it from the front."
)
_TWO = "The Lamp-Matrix Table marks the cell with a 2, \"Two Lamps\"."
LAMP_NOTES = {
	**{number: "It lights one of the five lanes of the King's Chamber behind the backglass." for number in range(1, 6)},
	6: _TWO + " Both light the circle that the post rises through. In the gameplay run it blinked from the first pulse of the post's coil (14) until the post went down.",
	8: "Lit for the ball popper shot that completes the third lock.",
	9: "All five King's Chamber lanes light it (adjustment 35), and a shot on it gives an Extra Ball.",
	10: "All ten Guards targets advance this row of five (adjustment 34).",
	15: "Lit while the Left Outlane Kickback is armed. In the gameplay run it was lit from the start of the ball, blinked for 1.3 s after the kickback had fired and went out.",
	16: "Lit while the Right Gate is open. In the gameplay run it was lit from the start of the ball, blinked for about 1.5 s after the right outlane (61) and went out as the gate coil (19) was energized.",
	**{number: _LADDER.format(number=number, other=f"{50 - number}X") for number in range(41, 49)},
	55: "It blinks once the left bank is down. In the popper run it went out after 14.3 s (adjustment 37, Advance 'X' Timer, 15 s).", 56: "It blinks once the right bank is down, for the time of adjustment 37.",
	62: "Either return lane (23 or 24) lights it, and the target 58 then raises the post. In the gameplay run it blinked for 6.8 s after the lane and went out.", 63: _TWO + " They light the flame insert in front of the left bank. Lit from the fall of the bank until the Troll is hit (17.7 s in the popper run).", 64: _TWO + " They light the flame insert in front of the right bank. Lit from the fall of the bank until the Troll is hit or the bank is raised.",
}
LAMP_QUANTITY = {6: 2, 63: 2, 64: 2}
BACKGLASS_LAMPS = frozenset({*range(1, 6), 9, *range(49, 54), *range(57, 62)})
UNUSED_LAMPS: frozenset[int] = frozenset()

# ---------------------------------------------------------------- Solenoid Table (PDF 31), wiring diagrams and Solenoids/Flashers list (PDF 57)


def _pair(number, a, color, a_part, a_cpu, aux, driver, c, c_color, cpu_wire, a_wire=""):
	load = f"8P3-{number} (to J1-{aux} on Aux Pwr Drvr Bd.)"
	return {
		f"{number:02d}A": {"name": a, "type": "Switched", "wire": f"Vio-{color}", "cpu": a_cpu, "cpu_wire": "", "load": load, "driver": driver, "part": a_part},
		f"{number:02d}C": {"name": c, "type": "Switched", "wire": f"Blk-{c_color}", "cpu": "", "cpu_wire": cpu_wire, "load": load, "driver": driver, "part": "#89 flashlamps", "quantity": "2p"},
	}


def _single(number, name, kind, wire, cpu, load, driver, part, quantity=""):
	return {f"{number:02d}": {"name": name, "type": kind, "wire": wire, "cpu": cpu, "load": load, "driver": driver, "part": part, "quantity": quantity}}


_C, _S, _RELAY, _AC_RELAY = "Contrld", "Specl", "5580-12145-01", "5580-09555-01"
SOLENOID_TABLE = {
	**_pair(1, "Outhole Kicker", "Brn", "AE-23-800", "1P11-1", 9, "Q33", "Ball Popper Flasher", "Brn", "Gry-Brn"),
	**_pair(2, "Ball Shooter Lane Feeder", "Red", "AE-23-800", "1P11-3", 7, "Q25", "Lwr L (pf) & Queen (bb)Flashers", "Red", "Gry-Red"),
	**_pair(3, "Ball Popper", "Orn", "AE-24-900", "1P11-4", 6, "Q32", "Lwr R (pf) & Man (bb) Flashers", "Orn", "Gry-Orn"),
	**_pair(4, "Left Eject", "Yel", "AE-26-1500", "1P11-5", 5, "Q24", "Center B'box Flashers", "Yel", "Gry-Yel"),
	**_pair(5, "Right Eject", "Grn", "AE-23-800", "1P11-6", 4, "Q31", "L Cannon (pf) & L (bb) Flashers", "Grn", "Gry-Grn"),
	**_pair(6, "Left Cannon", "Blu", "AL-23-800", "1P11-7", 3, "Q23", "R Cannon (pf) & R (bb) Flashers", "Blu", "Gry-Blu"),
	**_pair(7, "Right Cannon", "Blk", "AL-23-800", "1P11-8", 2, "Q30", "L Troll (pf) & BIG (bb)Flashers", "Vio", "Gry-Vio"),
	**_pair(8, "Knocker (Ticket Dispenser)", "Gry", "AE-23-800", "1P11-9", 1, "Q22", "R Troll (pf) & GUNS (bb)Flashers", "Gry", "Gry-Blk"),
	**_single(9, "L Gen Illum (pf) Relay", _C, "Brn-Blk", "1P12-1", "8P3-9", "Q17", _RELAY),
	**_single(10, "R Gen Illum (pf) Relay", _C, "Brn-Red", "1P12-2", "8P3-10", "Q9", _RELAY),
	**_single(11, "B'box Gen Illum Relay", _C, "Brn-Orn", "1P12-4", "3P7-1", "Q16", _RELAY),
	**_single(12, "Solenoid A/C Select Relay", _C, "Brn-Yel", "1P12-5", "8P3-12", "Q8", _AC_RELAY),
	**_single(13, "Right Drop Target", _C, "Brn-Grn", "1P12-6", "8P3-13", "Q15", "AE-26-1000"),
	**_single(14, "\"Forcefield\" Flipper Post", _C, "Brn-Blu", "1P12-7", "8P3-14", "Q7", "AE-26-1200"),
	**_single(15, "Invincible", _C, "Brn-Vio", "1P12-8", "8P3-15", "Q14", "#1251 lamp", "1b"),
	**_single(16, "B'box Top Cntr Flashers", _C, "Brn-Gry", "1P12-9", "8P3-16", "Q6", "#89 flashlamps", "2b"),
	**_single(17, "King's Chamber Kicker (B'box P'field)", f"{_S} #1", "Blu-Brn", "1P19-7", "8P3-17", "Q75", "AE-24-900"),
	**_single(18, "Left Outlane Kickback", f"{_S} #2", "Blu-Red", "1P19-4", "8P3-18", "Q71", "AE-23-800"),
	**_single(19, "Right Gate", f"{_S} #3", "Blu-Orn", "1P19-3", "8P3-19", "Q73", "SZ-35-4000-DC"),
	**_single(20, "Left Drop Target", f"{_S} #4", "Blu-Yel", "1P19-6", "8P3-20", "Q69", "AE-25-1000"),
	**_single(21, "Left Kicker", f"{_S} #5", "Blu-Grn", "1P19-8", "8P3-21", "Q77", "AE-23-800"),
	**_single(22, "Right Kicker", f"{_S} #6", "Blu-Blk", "1P19-9", "8P3-22", "Q79", "AE-23-800"),
}
_FL = "#89 Flashlamp"
# row: (part number, description)
SOLENOID_LIST = {
	"01A": ("AE-23-800", "Outhole Kicker"), "01C": (_FL, "Playfield Back Panel"), "02A": ("AE-23-800", "Ball Shooter Lane Feeder"), "02C": (_FL, "Lwr L (p/f) & Queen (b/b)"), "03A": ("AE-24-900", "Ball Popper"),
	"03C": (_FL, "Lwr R (p/f) & Man (b/b)"), "04A": ("AE-23-800", "Left Eject"), "04C": (_FL, "Center B/box"), "05A": ("AE-23-800", "Right Eject"), "05C": (_FL, "L Cannon (p/f) & L B/box"), "06A": ("AE-23-800", "Left Cannon"),
	"06C": (_FL, "R Cannon (p/f) & R B/box"), "07A": ("AE-24-900", "Right Cannon"), "07C": (_FL, "L Troll (p/f) & \"BIG\" (b/b)"), "08A": ("AE-23-800", "Knocker (Ticket Dispenser)"), "08C": (_FL, "R Troll (p/f) & \"GUNS\" (b/b)"),
	"09": (_RELAY, "Left General Illumination (p/f)*"), "10": (_RELAY, "Right General Illumination (p/f)"), "11": (_RELAY, "Backbox Gen. Illumin. Relay *"), "12": (_AC_RELAY, "Solenoid A/C Select Relay**"), "13": ("AE-26-1000", "Right Drop Target"),
	"14": ("AE-26-1200", "Flipper \"Force Field\" Post"), "15": ("#1251 Flashlamp", "INVINCIBLE"), "16": (_FL, "B/box Top Center"), "17": ("AE-24-900", "King's Chamber (b/b) Kicker"), "18": ("AE-23-800", "Left Outlane Kickback"),
	"19": ("SZ-35-4000-DC", "Right Gate"), "20": ("AE-25-1000", "Left Drop Target"), "21": ("AE-23-800", "Left Kicker (\"Sling\")"), "22": ("AE-23-800", "Right Kicker (\"Sling\")"),
}
SOLENOID_LABELS = {
	1: "Outhole Kicker", 2: "Ball Shooter Lane Feeder", 3: "Ball Popper", 4: "Left Eject", 5: "Right Eject", 6: "Left Cannon", 7: "Right Cannon", 8: "Knocker", 9: "Left Playfield G.I. Relay", 10: "Right Playfield G.I. Relay",
	11: "Backbox G.I. Relay", 12: "Solenoid A/C Select Relay", 13: "Right Drop Target Reset", 14: "Force Field Flipper Post", 15: "Invincible Lamp", 16: "Backbox Top Center Flashers", 17: "King's Chamber Kicker", 18: "Left Outlane Kickback",
	19: "Right Gate", 20: "Left Drop Target Reset", 21: "Left Kicker", 22: "Right Kicker", 25: "Ball Popper Flashers", 26: "Lower Left and Queen Flashers", 27: "Lower Right and Man Flashers", 28: "Backbox Center Flashers",
	29: "Left Cannon and Left Flashers", 30: "Right Cannon and Right Flashers", 31: "Left Troll and BIG Flashers", 32: "Right Troll and GUNS Flashers",
}
SOLENOID_KIND = {
	**dict.fromkeys((*range(1, 9), 13, 14, *range(17, 23)), "coil"), **dict.fromkeys((15, 16, *range(25, 33)), "flasher"), 9: "gi", 10: "gi", 11: "gi", 12: "relay",
}
UNUSED_SOLENOIDS: dict[int, str] = {}
# address: (bulbs on the insert board, bulbs on the playfield)
FLASHLAMPS = {15: (0, 1), 16: (2, 0), 25: (0, 2), **dict.fromkeys((26, 27, 29, 30, 31, 32), (1, 1)), 28: (2, 0)}
SOLENOID_ELSEWHERE = frozenset({8, 11, 16, 17, 28})
SOLENOID_ROLES = {8: ["cabinet.knocker"], 9: ["gi.playfield"], 10: ["gi.playfield"], 11: ["cabinet.insert-panel"], 16: ["cabinet.insert-panel"], 28: ["cabinet.insert-panel"]}
_GI = (
	"The relay, on a C-11677-3 relay board {place}, switches the general illumination {what}; energized means G.I. off. Pinned PinMAME types the output as a reverse-acting #44 6.3 V AC bulb, so its modulated level is the brightness of "
	"the lamps. "
)
_RESET = (
	"One pulse raises all three targets of the bank ({bank}). Three fallen targets alone do not make the ROM fire it: it waits for the Troll ({troll}) or the Advance X lane ({lane}) behind the bank and then pulses the coil twice, about 1.3 s "
	"apart; in the popper run a bank stayed down for 15.7 s of play. The ball search of the gameplay run raised a fallen bank too. It also fires at the start of a game, except on the L-A ROM. With the bank held down from power-up it did not fire."
)
_COUNT = "The Solenoid Table prints \"2p\" for every C row; the Revision A tune-up sheet counts {what}."
_SPLIT = _COUNT.format(what="one bulb on the playfield ({board}) and one in the backbox ({back}), and so does the L-A ROM's Coil Test")
_CANNON = "The bulb stands above the board beside the cannon, under its plastic; no picture shows it, so its position is the retained table's."
SOLENOID_NOTES = {
	1: "In the gameplay run the ROM fired it 0.6 s after the ball closed the outhole switch (10); with 10 held from power-up it repeated about every 2 s.",
	2: "In the gameplay run it fed the first ball 0.66 s after the Credit Button; in the multi-ball run it fed the next ball about 1.4 s after a ball had reached a cannon.",
	3: (
		"It throws the ball in the popper hole up through the wire ramp into the left cannon. In the popper run it fired 1.5 s after the King's Chamber kicker (17). For Multi-Ball it fired 0.6 s after the two cannons."
	),
	4: "It throws the ball into the left cannon. The Solenoid Table prints AE-26-1500 and the Solenoids/Flashers list AE-23-800.", 5: "It throws the ball into the right cannon.",
	6: "It strikes the cannon's arm (assembly C-11641), which throws the ball through the air into a wire ramp towards the flippers. The table and the assembly page print AL-23-800, the list AE-23-800.",
	7: "It strikes the cannon's arm (assembly C-11641), which throws the ball through the air into a wire ramp towards the flippers. The table and the assembly page print AL-23-800, the list AE-24-900.",
	8: "The knocker assembly is in the cabinet; a ticket dispenser can take its place.",
	9: _GI.format(place="under the playfield", what="of the left half of the playfield (yellow and white-yellow wires)") + "In the gameplay run it blinked with the left kicker (21).",
	10: _GI.format(place="under the playfield", what="of the right half of the playfield (violet and white-violet wires)") + "In the gameplay run it blinked with the right kicker (22).",
	11: _GI.format(place="in the backbox", what="behind the backglass"),
	12: "The list's footnote puts it on the Aux Power Driver Board in the backbox. No switch reports the relay.",
	13: _RESET.format(bank="20-22", troll=40, lane=56), 20: _RESET.format(bank="17-19", troll=39, lane=55),
	14: (
		"One pulse raises the post between the flippers and the next one lowers it again (Forcefield Post Assembly C-11819 with a flat cam, PDF page 49, whose parts list prints the coil as AE-23-800-06); switch 15 alone tells where it stands. In the gameplay run the ROM raised it 0.1 s after the lit target (58) and lowered "
		"it 7.4 s later; it repeats the pulse when 15 does not answer."
	),
	15: "The bulb lights the bullseye insert above the flippers, YOU ARE INVINCIBLE. The Solenoid Table prints \"1b\", a misprint: callout 15 of the Solenoids/Flashers drawing and every photograph put it on the playfield.",
	16: "The tune-up sheet: \"Backbox top middle flasher (the center globe)\".",
	17: "It shoots the small ball of the King's Chamber, the playfield behind the backglass. In the popper run it fired 2.2 s after the ball reached the popper (57) and again when no lane had answered.",
	18: "A plunger below the left outlane. In the gameplay run it fired 0.02 s after the outlane switch (60) while lamp 15 was lit.",
	19: (
		"A gate between the right outlane and the right return lane. Released, its rest position, it leads the ball from the outlane back to the right flipper; energized it stands upright and lets the ball drain. The ROM holds it energized after the "
		"right outlane has been used (47.2 to 64.8 s in the gameplay run) until a Troll is hit behind its fallen bank. At the start of a ball it was released and lamp 16 lit."
	),
	21: "The left slingshot.", 22: "The right slingshot.",
	25: (
		_COUNT.format(what="\"Ball popper flasher, (behind playfield)\" twice") + " Both bulbs stand behind the back panel at the rear of the playfield, beside four general illumination bulbs, as an owner of the game describes it. No picture shows where "
		"along the panel they stand, so the device has no placement; the retained table's Flasher25 is a glow on its back wall, not a bulb."
	),
	26: "The playfield bulb lights the flame at the barrel of the left printed gun. " + _SPLIT.format(board="\"near left sling\"", back="the Queen"),
	27: "The playfield bulb lights the flame at the barrel of the right printed gun. " + _SPLIT.format(board="\"near right sling\"", back="the Man"),
	28: _COUNT.format(what="two bulbs in the King's Chamber"),
	29: _CANNON + " " + _SPLIT.format(board="the left cannon", back="the left cannon on the backglass"), 30: _CANNON + " " + _SPLIT.format(board="the right cannon", back="the right cannon on the backglass"),
	31: "The playfield bulb is under the round red insert that carries the Left Troll's face. " + _SPLIT.format(board="the Left Troll", back="BIG"), 32: "The playfield bulb is under the round red insert that carries the Right Troll's face. " + _SPLIT.format(board="the Right Troll", back="GUNS"),
}
SOLENOID_SCRIPT = {
	1: "SolCallback(1) = \"bsTrough.SolIn\"", 2: "SolCallback(2) = \"bsTrough.SolOut\"", 3: "SolCallback(3) = \"SolTowerPopper\" (lines 98-103)", 4: "SolCallback(4) = \"bsLeftEject.SolOut\"", 5: "SolCallback(5) = \"bsRightEject.SolOut\"",
	6: "SolCallback(6) = \"bsLeftCannon.SolOut\"", 7: "SolCallback(7) = \"bsRightCannon.SolOut\"", 8: "SolCallback(8) plays the knocker sound", 9: "SolCallback(9) = \"LGI\", which sets its left G.I. lights to 1 while it is on and to 2, blinking, while it is off (lines 124-132)",
	10: "SolCallback(10) = \"RGI\" (lines 134-142)", 13: "SolCallback(13) = \"dtr.SolDropUp\"", 14: "SolCallback(14) = \"FF\", which moves the post and switch 15 to the other state on every pulse (lines 106-122)", 15: "SolCallback(15) flashes Flasher15",
	17: "SolCallback(17) = \"KingChamber\" (lines 319-325)", 18: "SolCallback(18) = \"SolAPlunger\" (lines 89-96)", 19: "SolCallback(19) = \"SolFlipperDiverter\", which turns Flipper3 from its slanted rest position upright (lines 81-87)", 20: "SolCallback(20) = \"dtl.SolDropUp\"",
	25: "SolCallback(25) flashes solenoid25, \"Playfield Back Panel\"", 26: "SolCallback(26) flashes Flasher26 and Flasher26b", 27: "SolCallback(27) flashes Flasher27", 28: "SolCallback(28) flashes Flasher28b, \"Mini Playfield\"",
	**{address: f"SolCallback({address}) flashes Flasher{address}" for address in range(29, 33)},
}
SPECIAL_RESPONSES = {60: 18, 63: 21, 64: 22}
ATTRACT_OUTPUTS = (9, 10, 11, 26, 27, 29, 30)

# ---------------------------------------------------------------- displays, aliases, drivers

DISPLAYS = (
	(0, 1, "player-1", "Player 1 alphanumeric display", 7),
	(1, 9, "player-2", "Player 2 alphanumeric display", 7),
	(2, 21, "player-3", "Player 3 numeric display", 7),
	(3, 29, "player-4", "Player 4 numeric display", 7),
)
LEGACY_ALIASES: dict[str, dict[int, tuple[str, ...]]] = {"switch": {}, "solenoid": {}, "lamp": {}}
_TESTED = "Its Coil Test, Single Lamps and Switch Levels tests name every address like the L-8 ROM's, and the scripted shots of three runs fire the same coils in the same order (runtime evidence). Early in the scripted game it also searched for the ball, which L-8 did not."
DRIVERS = {
	"bguns_l8": (
		"Production L-8 game ROMs (guns_u26.l8, guns_u27.l8) of October 1987 and the retained script's cGameName. All drivers use the same game data and the same U21, U22, U4 and U19 sound ROMs. Every mechanism run was made on this ROM."
	),
	"bguns_l7": "Production L-7 game ROMs of October 1987: the L-8 U26 with another U27 (guns_u27.l7), on the same game data and sound ROMs. " + _TESTED,
	"bguns_p1": "Prototype P-1 game ROMs of October 1987 with their own U26 and U27, on the same game data and sound ROMs. " + _TESTED,
	"bguns_la": (
		"Revision A, the game ROMs that Williams offered on 9 June 1988 with a tune-up sheet, with their own U26 and U27 on the same game data and sound ROMs. Its tests name every switch and lamp like L-8 and print the number of bulbs in front of each flasher's name. "
		"Its rules differ: it does not pulse the drop target resets (20, 13) at the start of a game and keeps the Force Field post up longer, for an adjustable time (adjustment 34), and adjustments 47 and 52 set when the kickback and the gate are lit. Williams suggested to remove a post "
		"above the right gate with it."
	),
	"bguns_lac": "A competition modification of Revision A from 2019: the L-A U26 with a patched U27 (checksum 7472), on the same game data and sound ROMs. No archive of it was available, so it was not run.",
}

# ---------------------------------------------------------------- mechanisms

_R = (MANUAL, RUNTIME_SOURCE, SCRIPT, CORE)
_CARD = (*_R, CARD)
MECHANISMS = (
	{"id": "trough", "label": "Outhole, three-ball trough and shooter lane feeder", "kind": "kicker", "actuators": [1, 2], "sensors": [10, 11, 12, 13, 54], "refs": _R, "behavior": (
		"The game holds three balls. A drained ball rests on the outhole switch (10) until the Outhole Kicker (1) throws it into the trough, where the balls lie on 11 (right, next to be served), 12 and 13 (left). The feeder (2) puts the ball on 11 into the shooter "
		"lane, where it closes 54 until it is plunged, and the others roll down. With fewer than three balls in sight at power-up the ROM searches with 1, 7, 6, 5, 4 and 3 in turn; with the trough full no coil fires."
	)},
	{"id": "force-field-post", "label": "Force Field pop-up post between the flippers", "kind": "other", "actuators": [14], "sensors": [15, 23, 24, 58], "assembly": "C-11819", "refs": _CARD, "behavior": (
		"A post between the two lower flippers that is flush with the board at rest (15 closed). A return lane (23 or 24) lights the Force Field target (58, lamp 62) at the rear; a hit raises the post with one pulse of 14, its two lamps (6) blink, and after about 7.4 s a second pulse lowers it. "
		"The ROM expects 15 to open and to close again and repeats the pulse a few times when it does not. In Multi-Ball the post goes up each time a cannon fires, so that the ball from the wire ramp does not drain; with a short last ball it goes up as a consolation (adjustment 46)."
	)},
	{"id": "left-cannon", "label": "Left cannon (catapult)", "kind": "kicker", "actuators": [6], "sensors": [37], "assembly": "C-11641", "refs": _CARD, "behavior": (
		"An arm with a ball cup at its free end, pivoted at the other end and struck by a coil (6) from below. The ball comes from the left eject hole or from the ball popper's wire ramp and closes 37 in the cup. The coil throws it through the air into a wire ramp that leads down to the left return lane side of the "
		"flippers. It holds the first locked ball until Multi-Ball starts; a ball that lands there in Multi-Ball is fired about 1.3 s later."
	)},
	{"id": "right-cannon", "label": "Right cannon (catapult)", "kind": "kicker", "actuators": [7], "sensors": [38], "assembly": "C-11641", "refs": _CARD, "behavior": (
		"The mirror image of the left cannon at the right side: the right eject hole throws the ball into its cup (38), and 7 throws it into the right wire ramp."
	)},
	{"id": "left-eject", "label": "Left eject hole", "kind": "kicker", "actuators": [4], "sensors": [35], "refs": _R, "behavior": "A ball in the hole at the left edge beside the upper flipper closes 35, and 4 throws it into the left cannon about 1 s later."},
	{"id": "right-eject", "label": "Right eject hole", "kind": "kicker", "actuators": [5], "sensors": [36], "refs": _R, "behavior": "A ball in the hole at the right edge beside the upper flipper closes 36, and 5 throws it into the right cannon about 1 s later."},
	{"id": "ball-popper", "label": "Ball popper at the rear", "kind": "kicker", "actuators": [3], "sensors": [57], "assembly": "D-11335-1", "refs": _CARD, "behavior": (
		"The hole at the rear in the middle (57). Outside of Multi-Ball a ball here fires the small ball of the King's Chamber (17) and is then popped up by 3 into a wire ramp that leads to the left cannon. With a ball in each cannon it is the third lock and starts Multi-Ball."
	)},
	{"id": "kings-chamber", "label": "King's Chamber in the backbox", "kind": "other", "actuators": [17], "sensors": [41, 42, 43, 44, 45], "refs": (*_CARD, FLYER), "behavior": (
		"A small playfield behind the backglass with a captive ball, a kicker (17) and five lanes at the top (41-45) with a lamp each (1-5). The ball popper shot fires it; each lane lights its lamp and all five light the backbox Extra Ball (lamp 9). The flipper buttons move the lit lanes (52, 53). After the last "
		"ball one more shot at a lit lane can give an Extra Ball (adjustment 32). When no lane answers the ROM fires the kicker again."
	)},
	{"id": "left-drop-targets", "label": "Left three-bank drop targets with the Left Troll", "kind": "drop_target_bank", "actuators": [20], "sensors": [17, 18, 19, 39, 55], "assembly": "C-11223-2", "refs": _CARD, "behavior": (
		"Three drop targets with the opto switch assembly C-11318 that close 17, 18 and 19 as they fall. They stand in front of a loop with the Left Troll target (39) and the Advance X lane (55). With all three down lamp 63 lights and lamp 55 blinks for a limited time, and a hit on either shot "
		"scores and makes the ROM raise the bank with 20. Time alone does not raise it. A wire gate lets a ball enter the loop from its rear end only."
	)},
	{"id": "right-drop-targets", "label": "Right three-bank drop targets with the Right Troll", "kind": "drop_target_bank", "actuators": [13], "sensors": [20, 21, 22, 40, 56], "assembly": "C-11223-2", "refs": _CARD, "behavior": (
		"The mirror image of the left bank: targets 20, 21 and 22, the Right Troll (40) and Advance X (56) behind them, lamps 56 and 64, and the reset coil 13."
	)},
	{"id": "guards", "label": "Ten Guards standup targets", "kind": "other", "actuators": [], "sensors": list(range(25, 35)), "refs": _CARD, "behavior": (
		"Banks of three below the two upper flippers (27-29, 30-32) and banks of two at the edges (25, 26; 33, 34), each target with its lamp of the same number. All ten light the Left Outlane Kickback and advance the Guards value. While the player is invincible in Multi-Ball the flashing lower Guards score the Queen's Rescue (adjustment 41 sets how many)."
	)},
	{"id": "left-outlane-kickback", "label": "Left outlane kickback", "kind": "kicker", "actuators": [18], "sensors": [60], "assembly": "B-11873", "refs": _CARD, "behavior": (
		"A plunger below the left outlane. While lamp 15 is lit the ROM fires it 0.02 s after 60 closes and throws the ball back up the outlane; then the lamp blinks out. All ten Guards arm it again."
	)},
	{"id": "right-gate", "label": "Right outlane gate", "kind": "other", "actuators": [19], "sensors": [61], "refs": (*_CARD, IPDB), "behavior": (
		"A gate on a shaft between the right outlane and the right return lane. At rest (19 off) it stands across the outlane and leads the ball back to the right flipper, shown by lamp 16. About 1.6 s after a ball has passed 61 the ROM energizes 19: the gate stands upright and the "
		"next ball drains. A Troll hit behind its fallen bank releases it again. A recreation must start with the gate across the outlane, and read 19 as \"closed to the return lane\"."
	)},
	{"id": "slingshots", "label": "Left and right kickers (slingshots)", "kind": "other", "actuators": [21, 22], "sensors": [63, 64], "refs": _R, "behavior": (
		"Left (21, scoring switch 63) and Right (22, scoring switch 64) kickers, special solenoids 5 and 6 with AE-23-800 coils. Each has a second, actuating switch without a matrix address (the Switches list's footnote). In PinMAME the ROM "
		"fires each coil after reading its scoring switch, as the gameplay run showed."
	)},
	{"id": "flippers", "label": "Four flippers with lane change", "kind": "other", "actuators": [], "sensors": [52, 53], "refs": (*_R, DIAGRAMS), "behavior": (
		"Two lower flippers (FL 11630-50VDC) and two upper flippers (FL 11753-50VDC). Each cabinet button fires the lower and the upper flipper of its side through the flipper circuit, and each has its own end-of-stroke switch, so the manual prints no Sol. No. and PinMAME fabricates 45-48 from the buttons at "
		"public 82 and 84. Leaf switches report the buttons at 52 (left) and 53 (right); core_updateSw copies them from 84 and 82. They serve the lane change, and a held button shows the status report (apron)."
	)},
	{"id": "tower-ramp", "label": "Shooter lane with the Tower rail", "kind": "other", "actuators": [], "sensors": [54, 59], "refs": (*_CARD, PHOTOS), "behavior": (
		"The plunged ball climbs a raised ramp at the right edge that ends in lanes; the middle one leads over the wire switch 59 and scores the Tower bonus, 100,000 and rising, and leads on to a lock."
	)},
	{"id": "general-illumination", "label": "Left, right and backbox G.I. relays", "kind": "other", "actuators": [9, 10, 11], "sensors": [], "assembly": "C-11677-3", "refs": (*_R, DIAGRAMS), "behavior": (
		"Output 9 switches the left playfield string, 10 the right one and 11 the backbox, each through its own relay; energized, they turn the lamps off. The ROM blinks 9 and 10 in turn in the attract mode and with the slingshots."
	)},
	{"id": "ac-select", "label": "Solenoid A/C select relay", "kind": "other", "actuators": [12], "sensors": [], "assembly": "D-11813-557", "refs": _R, "behavior": (
		"The relay on the Aux Power Driver Board switches the eight switched drivers between their A loads (released) and C loads (energized). No switch reports it. Pinned PinMAME publishes the C loads at 25-32."
	)},
	{"id": "knocker", "label": "Knocker", "kind": "other", "actuators": [8], "sensors": [], "refs": _R, "behavior": "The A-side load of pair 08 (AE-23-800), which sounds for a credit award; a ticket dispenser can take its place."},
)

# ---------------------------------------------------------------- evidence

# Revision A prints the number of bulbs in front of each flasher's name
_LA_NAMES = {"coil": {
	1: ("OUTHOLE", "2POPPER F.L."), 2: ("BALL RELEASE", "1BOT.L.F.L. 1B.B.QUEN"), 3: ("BALL POPPER", "1BOT.R.F.L. 1B.B. MAN"), 4: ("LEFT EJECT", "2B.B.C. F.L."), 5: ("RIGHT EJECT", "1L.CAN.F.L. 1B.B.L. F.L."),
	6: ("LEFT CANNON", "1R.CAN.F.L. 1B.B.R. F.L."), 7: ("RIGHT CANNON", "1L.TROLL 1B.B. BIG"), 8: ("KNOCKER", "1R.TROLL 1B.B. GUN"), 16: ("2B.B. TOP MID. F.L.",),
}}
_SERVICE = ("coil-test", "single-lamps", "switch-levels", "gameplay", "popper-and-drops")
RUNTIME = {
	"folder": "williams.big-guns.1987/harness", "game": GAME, "prefix": "bguns", "init": "nvram-init", "display_rows": 4, "commas": True, "joined_rows": (0, 1),
	"frames": "tools/seeds/williams/big-guns-1987-display-frames.json", "manifest_sha256": "d679dff9f4f7b73d0fe2b41af858dee8875ef155217d8854d42b2e05f2694dd0",
	"games": {
		"bguns_l8": {"init": "init-l8", "evidence": "evidence/runtime/system-11/big-guns-l8-service-and-mechanisms.json", "runs": (
			"coil-test-l8", "single-lamps-l8", "switch-levels-l8", "gameplay-l8", "popper-and-drops-l8", "multi-ball-l8", "boot-baseline-l8", "boot-rest-l8", "boot-post-up-l8", "boot-outhole-l8", "boot-shooter-l8", "boot-left-eject-l8",
			"boot-right-eject-l8", "boot-left-cannon-l8", "boot-right-cannon-l8", "boot-popper-l8", "boot-drops-left-l8", "boot-drops-right-l8",
		)},
		**{f"bguns_{version}": {
			"init": f"init-{version}", "evidence": f"evidence/runtime/system-11/big-guns-{version}-service-tests.json",
			"runs": tuple(f"{name}-{version}" for name in (*_SERVICE, *(() if version == "la" else ("multi-ball",)))), **({"names": _LA_NAMES} if version == "la" else {}),
		} for version in ("l7", "la", "p1")},
	},
}
SPATIAL_SEED = "tools/seeds/williams/big-guns-1987-spatial.json"
SPATIAL_SEED_SHA256 = "6862ff658ab5aafbe6c9863367c5c715f560c3705a97fe8f848aff0eede27b77"
# public addresses without a placement, and placements that no measurement settles
UNPLACED = frozenset({25})
UNSETTLED = (
	"device.left-cannon-and-left-flashers.emitter", "device.right-cannon-and-right-flashers.emitter", "lamp.matrix-6.emitter.2", "switch.matrix-12.sensor", "switch.matrix-13.sensor", "switch.matrix-20.sensor", "switch.matrix-59.sensor",
)

_MANUALS = "by-machine/williams.big-guns.1987/ipdb-250"
_BOOK = "Williams_1987_Big_Guns_Manual.pdf"
_LETTER = "Williams_1987_Big_Guns_Notice_of_Big_Guns_ROMS_Revision_A_cover_letter_only_dated_June_9_1988.pdf"
RETAINED_MANUALS = {
	f"{_MANUALS}/{_BOOK}": "9601d2787afd09351ec2860aaa477488db4e344f0c01e08859126c8f1ae08104",
	f"{_MANUALS}/{_LETTER}": "6bd5acb95825da67707b7dabf7047a53c0ab994485a6e230daeb6ad7bf1cfc33",
	f"{_MANUALS}/ipdb-250-page.html": "83b5a0d5c70f3ed23e1076b93f55fd8db3c2a84414d61677baeb87df95c9f1b8",
}
_READ = "curator, read from the rendered pages"
_COPIED = "curator, copied from the pinned source"
_SCRIPT_NAME = "Big Guns (Williams 1987).vbs"
_TABLE_FOLDER = "williams/big-guns-1987/archive"
_ACQUIRED = "2027-01-01T17:30:00Z"
_NONE = {"license": "NOASSERTION", "rights": "NOASSERTION"}
_SCAN = "Williams Electronics Games, Inc.; scan hosted by the Internet Pinball Database"
_SCHEMATIC_DIGESTS = {
	"69": "728d193d9a1694dfa8f85523711d0f12fffe58589c0476a87cb8e42a42e50c2a", "70": "9a5d4e39d6afdc0ad3867b7e9125dd0ff49b433022e0468c89a631152b067dc9",
}
SOURCES = (
	{
		"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REVISION,
		"locator": "Pinned PinmameGetGames catalog records bguns_l8 (root), bguns_l7, bguns_la, bguns_lac and bguns_p1 (clones of bguns_l8)", "license": "BSD-3-Clause", "attribution": "PinMAME contributors",
	},
	{
		"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/tree/{REVISION}", "revision": REVISION,
		"locator": (
			"src/wpc/driver.c lines 2758-2762; src/wpc/s11games.c the Big Guns block (lines 436-484); src/wpc/s11.c the display layout s11_dispS11a, the special-solenoid loop, pia2a_r, setSSSol, updsol, pia0cb2_w, pia4a_r, output sizing and the "
			"bguns_ output types (937-943); s11.h; gen.h lines 19-20; core.h line 215; core.c core_updateSw"
		),
		"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		"excerpts": (("pinmame-contract", "driver.c 2758-2762; s11games.c 436-484; s11.c 66-69, 371-372, 537-584, 611-616, 800-801, 937-943; s11.h 89-99 and 222-225; gen.h 19-20; core.h 215", _COPIED),),
	},
	{
		"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/250/{_BOOK}", "original_filename": _BOOK, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_BOOK}"], "acquired_at": _ACQUIRED, "source_id": "ipdb.250",
		"locator": (
			"IPDB machine 250 (Williams Big Guns, model 557; https://www.ipdb.org/machine.cgi?id=250). The manual without its schematics section, 59 image-only pages. The printed folio \"BIG GUNS n\" is PDF page n + 3. PDF 2 ROM and Jumper Table; 18-20 "
			"adjustments 28-48; 30 and 55 Lamp-Matrix Table; 31 Solenoid Table; 33 Switch-Matrix Table; 44-52 boards and assemblies; 53, 56 and 57 the Switches, Lamps and Solenoids/Flashers lists with their location drawings. "
			f"Retained at external:pinmame-manuals/{_MANUALS}/."
		),
		**_NONE, "attribution": _SCAN,
		"excerpts": (
			("switch-matrix", "PDF page 33, Switch-Matrix Table", _READ), ("lamp-matrix", "PDF pages 30 and 55, Lamp-Matrix Table", _READ), ("solenoid-table", "PDF page 31, Solenoid Table and its notes; PDF page 2, ROM and Jumper Table", _READ),
			("parts-lists", "PDF pages 53, 56 and 57, Switches, Lamps and Solenoids/Flashers lists; pages 49-52 and 59, assemblies and relay boards", _READ), ("operation-and-tests", "PDF pages 18-20 and 30-33, adjustments 31-48 and tests", _READ),
		),
	},
	{
		"id": NOTICE, "kind": "manual", "uri": f"https://www.ipdb.org/files/250/{_LETTER}", "original_filename": _LETTER, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_LETTER}"], "acquired_at": _ACQUIRED, "source_id": "ipdb.250",
		"locator": f"IPDB machine 250: the Revision A software notice of 9 June 1988, five pages: letter, press release, corrections to the manual and a two-page tune-up sheet with a table of all flash bulbs. Retained at external:pinmame-manuals/{_MANUALS}/.",
		**_NONE, "attribution": _SCAN, "excerpts": (("revision-a-notice", "All five pages", _READ),),
	},
	{
		"id": DIAGRAMS, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/post/6236083", "sha256": _SCHEMATIC_DIGESTS["70"], "acquired_at": "2027-01-01T17:19:38Z",
		"locator": (
			"An owner's scans of the manual's schematics section, which the retained manual lacks: page BIG GUNS 70, the power wiring diagram (digest here), and page BIG GUNS 69, the solenoid and special switch diagram (SHA-256 "
			f"{_SCHEMATIC_DIGESTS['69']}, post 6236079). Retained under external:pinmame-review-artifacts/{MACHINE_ID}/photos/pinside/ as g214-6236083 and g213-6236079."
		),
		**_NONE, "attribution": "Williams Electronics Games, Inc.; scans by a Pinside member", "excerpts": (("solenoid-and-power-diagrams", "Pages 69 and 70", "curator, read from the scans"),),
	},
	{
		"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=250", "sha256": RETAINED_MANUALS[f"{_MANUALS}/ipdb-250-page.html"], "acquired_at": _ACQUIRED,
		"locator": (
			"IPDB machine 250: Big Guns, Williams, September 28, 1987, model number 557, Williams System 11B with the note that the game can have an 11A or an 11B board, 5,250 units; flippers (4), slingshots (2), 3-bank drop targets (2), standup targets (13), "
			"kick-out holes (3), centre up-post, left outlane kickback, right outlane detour gate that \"diverts the ball back to the right flipper\", two catapults, backbox bagatelle; design by Mark Ritchie and Python Anghelo, art by Python Anghelo, "
			"music by Chris Granner, sound by Chris Granner and Brian Schmidt, software by Bill Pfutzenreuter."
		),
		"license": "NOASSERTION", "attribution": "The Internet Pinball Database",
	},
	{
		"id": CARD, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=250", "sha256": "3e5bc6e456036790f1f0026bb81f3e4b8d5d55bffaac631f7d8a0c6dc3591bbe", "acquired_at": "2027-01-01T16:30:08Z",
		"locator": f"IPDB machine 250, image 41: the instruction card 16-557-1 on the apron. Retained at external:pinmame-review-artifacts/{MACHINE_ID}/photos/ipdb/ipdb-250-image-41.jpg.",
		**_NONE, "attribution": "Williams Electronics Games, Inc.; picture hosted by the Internet Pinball Database", "excerpts": (("instruction-card", "The whole card", "curator, read from the picture"),),
	},
	{
		"id": FLYER, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=250", "sha256": "dd0462748a593412ed6e77f7b30dc17be85bb58171184fd3e591f1a33ec66daf", "acquired_at": "2027-01-01T16:20:08Z",
		"locator": f"IPDB machine 250, flyer picture 2: the back of the Williams sales flyer. Retained at external:pinmame-review-artifacts/{MACHINE_ID}/photos/ipdb/ipdb-250-250f2.jpg.",
		**_NONE, "attribution": "Williams Electronics Games, Inc.; picture hosted by the Internet Pinball Database", "excerpts": (("flyer", "The text of the flyer's back side", "curator, read from the picture"),),
	},
	{
		"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games'][GAME]['evidence']}", "revision": REVISION,
		"locator": (
			"Compact evidence recomputed by tools/system11_service_evidence.py from 18 LibPinMAME harness runs of bguns_l8, each in a new state directory: the Coil Test, Single Lamps and Switch Levels tests, a scripted game, a run of the ball popper and "
			f"the drop targets, a Multi-Ball run and twelve power-up probes. Raw runs under external:pinmame-review-artifacts/{MACHINE_ID}/harness; every cited display frame is pinned in tools/seeds/williams/big-guns-1987-display-frames.json."
		),
		"license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	},
	*({
		"id": f"runtime.big-guns.{version}-service-tests", "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games'][f'bguns_{version}']['evidence']}", "revision": REVISION,
		"locator": f"The Coil Test, Single Lamps and Switch Levels runs and the scripted runs of bguns_{version}, retained beside the L-8 runs.", "license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	} for version in ("l7", "la", "p1")),
	{
		"id": SCRIPT, "kind": "vpx_script", "known_working": True, "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/{quote(_SCRIPT_NAME)}", "original_filename": _SCRIPT_NAME,
		"sha256": "b968fcd5816348c0ba13bab9d3dd015d3ec4b4fc0b8ebdd4cfe314d52244f5d8",
		"locator": (
			"The embedded script (696 lines) of the retained table: cGameName \"bguns_l8\" (line 9), LoadVPM \"00990300\", \"S11.VBS\", 3.36 (line 11), the solenoid callbacks (17-71), the post (106-122), G.I. (124-142), the ball stacks and drop target "
			"banks (185-227), the flipper keys (232-244), the switch handlers (248-336) and the lamp array (343-398). Runtime authority for the bindings in the excerpt."
		),
		**_NONE, "attribution": "The table's author, unnamed in the file", "excerpts": (("script-contract", "The lines named in the source's locator, with omissions marked", "curator, from the embedded script"),),
	},
	{
		"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/{quote('Big Guns (Williams 1987).vpx')}", "original_filename": "Big Guns (Williams 1987).vpx",
		"sha256": "8555c6f737e102ffc10cde805cfe16dbb45e3c6d94529efc0951f5a2f16e938d", "acquired_at": "2027-01-01T13:30:00Z",
		"locator": (
			"Retained copy of the table, which runs bguns_l8; playfield bounds 952 by 1974 units. Its playfield picture is a cleaned photograph of a bare board with every hole, slot and insert. Geometry authority for the objects that a measurement or a callout confirms."
		),
		**_NONE, "attribution": "The table's author, unnamed in the file",
	},
	{
		"id": EXTRACTION, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/extracted-vpxtool", "sha256": "c5311954eec120fa3352f2ef17593833ef2ac359ef6ff25da8b82a8e306031c9", "acquired_at": "2027-01-01T13:30:00Z",
		"locator": "Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under extracted-vpxtool/: 1053 files, 58577812 bytes, produced with vpxtool v0.33.3 (tools/build_external_evidence_manifest.py, game bguns_l8).",
		"license": "NOASSERTION", "attribution": "vpxtool extraction",
	},
	{
		"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/big-guns", "sha256": "3fc41ca6c6daabdd2afb0c52012f9329fe2621be7e248015afaca06397f15195", "acquired_at": "2027-01-01T17:30:00Z",
		"locator": (
			"185 pictures from Pinside classified ads and forum posts and from IPDB machine 250: a bare playfield from above and below, whole undersides of several machines, a machine with its upper left plastics removed and views of assembled machines. Retained "
			f"under external:pinmame-review-artifacts/{MACHINE_ID}/photos/ with sources.json, which gives every picture's address and digest, and forum-posts.json, the text of the cited posts; the digest here is that folder's manifest. The readings lie beside them in placement-reads/."
		),
		**_NONE, "attribution": "Pinside members and IPDB contributors; each ad, post or image number is in sources.json",
		"excerpts": (("placement-method", "The photo register, the callout check and what stays open", "curator, summarizing the spatial seed"),),
	},
)
EXCLUDED_OBJECTS = [
	"Flasher.Flasher25 and Light.solenoid25: a glow on the table's back wall, not the two bulbs of 01C",
	"Light.L41 to Light.L48: the table numbers the bonus ladder from the rear, so lamp n is placed at Light.L(89 - n)",
	"Light.Flasher26b and Light.Flasher28b: backglass effects that the table draws on the playfield",
	"Light.Light1 to Light.Light5, Light.Light9, Trigger.Trigger4 to Trigger.Trigger8 and Kicker.Kicker6: the King's Chamber, which the table builds into its playfield",
	"Lights of the collections GIL and GIR: they stand where the glow looks right, not at the sockets",
]
# excerpt name: SHA-256 of evidence/excerpts/williams.big-guns.1987/<name>.md
EXCERPTS = {
	"flyer": "1d8bcb0ee71b6b8a4201fa906a137285c710d3351cfd88adc61c1eb6d0ebc419",
	"instruction-card": "444b8b8d9077c30e20308d6555eed882b035275b6fe26e8a271eb915ad5ba933",
	"lamp-matrix": "d2135823a6e311d749663e2b6553e3ced8f355fe3fb3942f4e8e52c4429eceee",
	"operation-and-tests": "fcbb4670a1dc7d5f1afe383e09811408bc31e688f4e0b9893e1d5de5f5a9f5de",
	"parts-lists": "ff0cebb29e1eee5b7c4cd65e720a891fa8e4337a389737d435b4e529d4e85d5d",
	"pinmame-contract": "bee2b6af4f65f063bb524a41dcd68e2d52a6e7211421da69de8b13763083f16b",
	"placement-method": "e102a3a72f140556381f24e8b39a8c71c58d12992a3c65ef714795ff89388c33",
	"revision-a-notice": "7451a5c7600892f5c4e7a41a1b2e6344655f190b1ec5b60a2b30bb84d879f2b4",
	"script-contract": "7dcb8e1427f23a982bc409d50a4577e0fc2d9e1a8f9d7ff952ec2305135d169a",
	"solenoid-and-power-diagrams": "6c8f3b55f13a247f9036e01ded1211a7e829e99c5b9faf0576741873bc6c0447",
	"solenoid-table": "85eaabf9a5541de4d72ae2ab6423b4e8317a8297a467427674b32261757a891b",
	"switch-matrix": "6623c0f4a50550dfb88f152b280df8a5ecefbc9fb78d10f93647099a9b297f87",
}
