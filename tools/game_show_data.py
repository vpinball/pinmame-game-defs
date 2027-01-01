"""Deterministic curation data of The Bally Game Show (1990, System 11C, model 2003).

The tables are transcriptions of the manual that the excerpts under ``evidence/excerpts/bally.the-bally-game-show.1990/`` quote
in full, and ``ROM_*`` are the names the LU-4 ROM displays in its own service tests, where the runtime evidence checks each of them.
``system11_record`` builds the definition from this module, ``system11_spatial`` the positions and
``system11_service_evidence`` the runtime evidence.

The game is ``INITGAME(gs,GEN_S11C,disp16oneline,12,FLIP_SWNO(58,57),S11_LOWALPHA|S11_DISPINV,S11_MUXSW2)``: the A/C select relay is
solenoid 12, its state is copied into switch 2, and the cabinet flipper buttons into the lane-change switches 58 and 57.
"""

from __future__ import annotations

from urllib.parse import quote

SLUG = "the-bally-game-show"
MACHINE_ID = "bally.the-bally-game-show.1990"
MACHINE = {"name": "The Bally Game Show", "manufacturer": "Bally", "year": 1990, "model_number": "2003", "ipdb_id": 985, "opdb_id": "G5V92-MJ9XO"}
GAME = "gs_lu4"
HARDWARE_GENERATION = "0x400"
CPU_BOARD = "System 11 CPU board (D-11883-2003)"
AUX_BOARD = "D-12247 Aux Power Driver Board"
KNOWLEDGE = "knowledge/bally/the-bally-game-show-1990.md"
FLIP_SWNO = (58, 57)
FLIP_SWNO_TEXT = "FLIP_SWNO(58,57)"
MUXSW2 = True

REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG = f"pinmame.catalog.{REVISION[:12]}"
CORE = f"pinmame.core.{REVISION[:12]}"
MANUAL = "manual.bally.the-bally-game-show.1990"
IPDB = "ipdb.985"
FLYER = "flyer.bally.the-bally-game-show"
RUNTIME_SOURCE = "runtime.game-show.lu4-service-and-mechanisms"
SCRIPT = "vpx-script.game-show.32assassin-0-9"
TABLE = "vpx-table.game-show.32assassin-0-9"
EXTRACTION = "vpx-extraction.game-show.32assassin-0-9"
PHOTOS = "photographs.game-show.owners"

ROM_ARCHIVE_SHA256 = {
	"gs_lu4": "0e2c75e2c31691427bf160dbd78688e0bdde87d4efefc0b5d8e6f828a933ea25",
	"gs_la3": "6d61d92057005e4bfa5cc8e6670469e759fd3349d8f5656cbd6927438e9efc6d",
}

# ---------------------------------------------------------------- what the ROM displays

_VACANT = (2, 9, 13, 15, 22, 24, 38, 40, 44, *range(49, 57), 59)
ROM_SWITCH_NAMES = {
	**dict.fromkeys(_VACANT, "NOT USED"), 1: "PLUMB TILT", 3: "CREDIT BUTTON", 4: "RIGHT COIN SW.", 5: "CENTER COIN SW.", 6: "LEFT COIN SW.", 7: "SLAM TILT", 8: "HI. SCORE RESET", 10: "OUTHOLE", 11: "TROUGH 1 RIGHT",
	12: "TROUGH 2 LEFT", 14: "SHOOTER LANE", 16: "BIG BUCKS", 17: "TOP LANE LEFT", 18: "TOP LANE MID.", 19: "TOP LANE RITE", 20: "RIGHT RAMP", 21: "BALL POPPER", 23: "LEFT LOCKUP", 25: "EASY SPIN", 26: "CENTER RAMP",
	**{number: f"PRIZE LETTER-{letter}" for number, letter in zip(range(27, 38), "TVTRIPTRUCK")}, 39: "DROP TARGET-CAR", 41: "SPIN WHEEL", 42: "RIGHT SPINNER", 43: "SPOT LETTER", 45: "LEFT OUTLANE", 46: "LEFT RETURN",
	47: "RIGHT RETURN", 48: "RIGHT OUTLANE", 57: "RIGHT FLIPPER", 58: "LEFT FLIPPER", 60: "LEFT JET", 61: "RIGHT JET", 62: "BOTTOM JET", 63: "LEFT SLING", 64: "RIGHT SLING",
}
ROM_LAMP_NAMES = {
	1: "SHOOT AGAIN", 2: "WHEEL 5X **", 3: "BONUS MULT 1X", 4: "BONUS MULT 2X", 5: "BONUS MULT 4X", 6: "BONUS MULT 8X", 7: "CENTER SPIN", 8: "CENTER NUDGE", **{number: f"BONUS {2 ** (number - 9)}K" for number in range(9, 17)},
	**{number: f"WHEEL {5 * (number - 16)}K" for number in range(17, 27)}, 27: "TV LETTER- T", 28: "TV LETTER- V", **{number: f"TRIP LETTER- {letter}" for number, letter in zip(range(29, 33), "TRIP")},
	**{number: f"TRUCK LETTER- {letter}" for number, letter in zip(range(33, 38), "TRUCK")}, 38: "WHEEL 250000", 39: "WHEEL HOLD BONUS", 40: "WHEEL 1 MILLION", 41: "BIG BUCKS **", 42: "TOP LANE RED", 43: "TOP LANE RED",
	44: "BK PANEL CAR **", 45: "LEFT EXTRA BALL", 46: "WHEEL 4 MILLION", 47: "WHEEL EXTRA BALL", 48: "RIGHT EXTRA BALL", 49: "2 MILL LEFT", 50: "L. SPOT LETTER", 51: "LEFT EXTRA BALL", 52: "2 MILL RIGHT",
	53: "R. SPOT LETTER", 54: "RIGHT SPINNER", 55: "TOP LN LEFT **", 56: "TOP LN MIDDLE **", 57: "TOP LN RIGHT **", 58: "GRAND PRIZE **", 59: "COLLECT TV", 60: "COLLECT TRIP", 61: "COLLECT TRUCK", 62: "COLLECT CAR",
	63: "COLLECT PRIZES", 64: "RIGHT LOCK",
}
# step: (A side, C side); the C name belongs to the public address step + 24
ROM_COIL_NAMES = {
	1: ("OUTHOLE", "TOP CENTER LANE"), 2: ("TROUGH", "BP + INS. FLSH 2"), 3: ("NOT USED", "LEFT FLSH 2"), 4: ("NOT USED", "RIGHT FLSH 2"), 5: ("BALL LOCKER", "UPPER LEFT FLSH"),
	6: ("NOT USED", "BP + INS. FLSH 2"), 7: ("KNOCKER", "APPLAUSE FLSH 2"), 8: ("CAR DROP TARGET", "APPLAUSE FLSH 2"), 9: ("PLAYFIELD G.I.",), 10: ("TOP RAMP GATE",), 11: ("CEN. RAMP FLSH",),
	12: ("A/C SELECT",), 13: ("BELL",), 14: ("BALL POPPER",), 15: ("BACKBOX G.I.",), 16: ("I. TEETH FLSH 4",), 17: ("LEFT JET",), 18: ("LEFT SLING",), 19: ("RIGHT JET",), 20: ("RIGHT SLING",),
	21: ("BOTTOM JET",), 22: ("NOT USED",),
}
FLIPPER_COLUMN = {82: 57, 84: 58}
SPECIAL_RESPONSES = {60: 17, 61: 19, 62: 21, 63: 18, 64: 20}
ATTRACT_OUTPUTS = ()

_SERVICE = ("coil-test", "single-lamps", "switch-levels", "gameplay")
RUNTIME = {
	"folder": "bally.the-bally-game-show.1990/harness", "game": GAME, "prefix": "gshow", "init": "nvram-init", "display_rows": 2, "commas": True, "test_numbers": {"coils": "04", "lamps": "03", "switches": "05"},
	"frames": "tools/seeds/bally/the-bally-game-show-1990-display-frames.json", "manifest_sha256": "00a7073161219c4d3d0a5bb904c6dd4ac8d37838281730706fa68d434e33f098",
	"games": {
		"gs_lu4": {"init": "init-lu4", "evidence": "evidence/runtime/system-11/game-show-lu4-service-and-mechanisms.json", "runs": (
			*(f"{name}-lu4" for name in _SERVICE), "multiball-lu4", "boot-baseline-lu4", "boot-rest-lu4", "boot-outhole-lu4", "boot-shooter-lu4", "boot-popper-lu4", "boot-lockup-lu4", "boot-car-down-lu4",
		)},
		"gs_la3": {"init": "init-la3", "evidence": "evidence/runtime/system-11/game-show-la3-service-tests.json", "runs": tuple(f"{name}-la3" for name in _SERVICE)},
	},
}

# ---------------------------------------------------------------- Switch Matrix (PDF 80) and Switches list (PDF 81)

SWITCH_MATRIX = {
	**dict.fromkeys(_VACANT, "Not Used"), 1: "Plumb Bob Tilt", 3: "Credit Button", 4: "Right Coin", 5: "Center Coin", 6: "Left Coin", 7: "Slam Tilt", 8: "High Score Reset", 10: "Outhole", 11: "Trough 1, Right",
	12: "Trough 2, Left", 14: "Shooter Lane", 16: "Big Bucks", 17: "Top Lane, Left", 18: "Top Lane, Middle", 19: "Top Lane, Right", 20: "Right Ramp", 21: "Ball Popper", 23: "Left Lockup", 25: "Easy Spin", 26: "Center Ramp",
	27: "Prize Letter T in TV", 28: "Prize Letter V in TV", **{number: f"Prize Letter {letter} in TRIP" for number, letter in zip(range(29, 33), "TRIP")},
	**{number: f"Prize Letter {letter} in TRUCK" for number, letter in zip(range(33, 38), "TRUCK")}, 39: "Drop Target Car", 41: "Spin Wheel", 42: "Right Spinner", 43: "Spot Letter", 45: "Left Outlane", 46: "Left Return",
	47: "Right Return", 48: "Right Outlane", 57: "Right Flipper", 58: "Left Flipper", 60: "Left Jet", 61: "Right Jet", 62: "Bottom Jet", 63: "Left Slingshot", 64: "Right Slingshot",
}
UNUSED_SWITCHES = frozenset(_VACANT)
_LANE = "A-12688"
SWITCH_LIST = {
	**{number: ("", "Not Used") for number in UNUSED_SWITCHES}, 1: ("20-6502-A", "Plumb Bob Tilt"), 3: ("SW-1A-126", "Credit Button"), 4: ("27-1092", "Right Coin Sw."), 5: ("", "Center Coin Sw."), 6: ("27-1092", "Left Coin Sw."),
	7: ("27-1066", "Slam Tilt"), 8: ("27-1008", "High Score Reset"), 10: ("A-10417", "Outhole"), 11: ("5647-12073-00", "Trough 1, Right"), 12: ("5647-9957-00", "Trough 2, Left"), 14: ("A-11619", "Shooter Lane"),
	16: ("A-12238", "Big Bucks"), 17: (_LANE, "Top Lanes Left"), 18: (_LANE, "Top Lanes Mid."), 19: (_LANE, "Top Lanes Right"), 20: ("A-12010", "Right Ramp"), 21: ("A-12792", "Ball Popper"), 23: (_LANE, "Left Lockup"),
	25: ("A-12239", "Easy Spin"), 26: ("A-12239", "Center Ramp"), 27: ("B-11696-4", "T (in TV)"), 28: ("B-11696-4", "V (in TV)"), **{number: ("B-11696-1", f"{letter} (in Trip)") for number, letter in zip(range(29, 33), "TRIP")},
	**{number: ("B-11696-2", f"{letter} (in Truck)") for number, letter in zip(range(33, 38), "TRUCK")}, 39: ("p/o C-13312-4", "Car Target"), 41: ("A-13401", "Spin Wheel"), 42: ("A-12010", "Right Spinner"),
	43: ("A-13304", "Spot Letter"), 45: (_LANE, "Left Outlane"), 46: (_LANE, "Left Return Lane"), 47: (_LANE, "Right Return Lane"), 48: (_LANE, "Right Outlane"), 57: ("03-7811 (E.O.S.), A-9990 (Cabinet)", "Right Flipper"),
	58: ("03-7811 (E.O.S.), A-9990 (Cabinet)", "Left Flipper"), 60: ("SW-11A-37", "Left Jet Bumper"), 61: ("SW-11A-37", "Right Jet Bumper"), 62: ("SW-11A-37", "Bottom Jet Bumper"),
	63: ("SW-1A-114 (Kick), SW-1A-120 (Score)", "Left Slingshot"), 64: ("SW-1A-114 (Kick), SW-1A-129 (Score)", "Right Slingshot"),
}
OPTIONAL_SWITCHES = frozenset({5})
SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 3: "Credit Button", 4: "Right Coin Chute", 5: "Center Coin Chute", 6: "Left Coin Chute", 7: "Slam Tilt", 8: "High Score Reset", 10: "Outhole", 11: "Ball Trough 1 (Right)", 12: "Ball Trough 2 (Left)",
	14: "Shooter Lane", 16: "Big Bucks", 17: "Top Lane Left", 18: "Top Lane Middle", 19: "Top Lane Right", 20: "Right Ramp Entry", 21: "Ball Popper", 23: "Left Lockup", 25: "Easy Spin", 26: "Center Ramp Entry",
	27: "T Target (of TV)", 28: "V Target (of TV)", **{number: f"{letter} Target (of TRIP)" for number, letter in zip(range(29, 33), "TRIP")}, **{number: f"{letter} Target (of TRUCK)" for number, letter in zip(range(33, 38), "TRUCK")},
	39: "Car Drop Target", 41: "Spin Wheel Gate", 42: "Right Spinner", 43: "Spot Letter Gate", 45: "Left Outlane", 46: "Left Return Lane", 47: "Right Return Lane", 48: "Right Outlane", 57: "Flipper Lane Change Right",
	58: "Flipper Lane Change Left", 60: "Left Jet Bumper", 61: "Right Jet Bumper", 62: "Bottom Jet Bumper", 63: "Left Kicker (Sling)", 64: "Right Kicker (Sling)",
}
SWITCH_TYPES = {1: "tilt", 3: "button", 7: "tilt", 8: "button", 57: "button", 58: "button"}
SWITCH_ROLES = {57: "cabinet.flipper", 58: "cabinet.flipper"}
SWITCH_ELSEWHERE = {57: "cabinet_or_service", 58: "cabinet_or_service"}

_LETTER = "A standup target with its lamp ({lamp}) before it. In the gameplay run its closure lit that lamp."
_SLING = "The number is the scoring contact. The list prints a second part, the actuating contact (\"Kick\"), which has no matrix address."
_CHANGE = (
	"The Lane Change Switch (B-8536) in the cabinet, a second contact that the flipper button moves (PDF 56 and 110). The list names the button's power contact and the end-of-stroke switch instead, neither of which the matrix sees."
)
SWITCH_NOTES = {
	2: (
		"INITGAME sets S11_MUXSW2, so pinned SWITCH_UPDATE(s11) overwrites this address with the state of solenoid 12 on every update. The game has no contact here, and its ROM calls the address NOT USED: a recreation neither drives nor reads it."
	),
	5: "A domestic game ships without a centre coin mechanism (the list prints \"Not used\" as its part number), so the input is optional.",
	10: "In the gameplay run the ROM fired the kicker (1) 0.57 s after this switch closed; held from power-up (run boot-outhole-lu4) it made the ROM kick about every 1.95 s.",
	11: "The switch of the trough's right-hand place, where the next ball to be served lies.", 12: "The switch of the trough's left-hand place.",
	14: "The ball rests on it before the plunger. While it stayed open in the gameplay run the ROM repeated the feeder (2) about every 2.2 s.",
	16: "On the Bottom Ramp under the playfield (the list's note). A ball that falls into the hole behind the car target rolls over it on its way to the ball popper. In the gameplay run it showed \"BIG $ BUCKS\" with the amount, and the bell (13) rang.",
	18: "The lane of the plunger skill shot: while its light flashes it advances the bonus multiplier (rules sheet).",
	20: "At the entrance of the right ramp. A closure alone scored nothing in the runs, with the locks lit or during multiball: the lockup switch (23) at the end of the way pays.",
	21: "In the gameplay run the ROM fired the popper (14) 1.16 s after this switch closed.",
	23: "A ball that comes over the open top ramp gate rests here, in the lane at the left edge, until the ball locker (5) frees it. Its closure pays: in the multiball run the lit prizes with \"SHOWCASE BONANZA\" the first time, the Grand Prize of 3,000,000 the second.",
	25: "A gate switch on the left ramp, which brings the ball from the centre ramp to the left return lane. In the gameplay run a closure alone scored 10,000.",
	26: "At the entrance of the centre ramp. In the gameplay run each closure pulsed the Center Ramp Flasher (11).",
	**{number: _LETTER.format(lamp=number) for number in range(27, 38)},
	39: "A single drop target in the rear left lane. It reads 1 while the target is down; it uncovers the Big Bucks hole behind it. In the gameplay run it lit the CAR lamps 44 and 62, and the reset coil (8) fired when the next ball was served.",
	41: "A gate near the top of the centre ramp, by the SPIN THE WHEEL plastic. The closure spins the wheel lamps, or moves them one place while Nudge (lamp 8) flashes.",
	42: "A spinner in the right lane. Each turn closes it once; the return lanes light it for 3,000 points.",
	43: "A gate in the rear left corner that the ball passes when it travels round the rear through the left or the right lane. In the gameplay run it spotted a letter.",
	45: "The lane at the left edge.", 46: "It stops the wheel, lights Nudge and the 3,000-point spinner (rules sheet). In the gameplay run it lit lamps 8 and 54.",
	47: "It lights 5X for the next spin and the 3,000-point spinner (rules sheet). In the gameplay run it lit lamps 2 and 54.", 48: "The lane at the right edge.",
	57: _CHANGE, 58: _CHANGE, 63: _SLING, 64: _SLING,
}
SWITCH_SCRIPT = {
	1: "vpmNudge.TiltSwitch = swTilt (line 146)", **{number: "the ball stack bsTrough drives it: InitSw 10, 11, 12 (lines 150-154)" for number in (10, 11, 12)}, 16: "sw16_Hit and sw16_Unhit on the subway (lines 258-259)",
	21: "TopVUK_Hit closes it and VukTopPop opens it (lines 201-217)", 23: "the saucer stack bsL (lines 156-159 and 195)", 39: "the drop target dtCar (lines 161-163 and 237)", 42: "sw42_Spin pulses 42 (line 282)",
	57: "the keys also write 57 directly (lines 178 and 186)", 58: "the keys also write 58 directly (lines 177 and 185)", 63: "LeftSlingShot_Slingshot pulses 63 (lines 648-649)", 64: "RightSlingShot_Slingshot pulses 64 (lines 630-631)",
	**{address: f"sw{address}_Hit and sw{address}_Unhit (lines 240-255)" for address in (14, 17, 18, 19, 45, 46, 47, 48)}, **{address: f"sw{address}_Hit pulses {address} (lines 262-266)" for address in (20, 25, 26, 41, 43)},
	**{address: f"sw{address}_Hit pulses {address} (lines 269-279)" for address in range(27, 38)}, **{address: f"Bumper{address - 59}_Hit pulses {address} (lines 285-287)" for address in (60, 61, 62)},
}
FLIPPER_KEYS = {
	"left": "The retained script passes the keys to KeyDownHandler and KeyUpHandler of s11.vbs (lines 180 and 188), which set Controller.Switch(swLLFlip) with swLLFlip = 84.",
	"right": "The retained script passes the keys to KeyDownHandler and KeyUpHandler of s11.vbs (lines 180 and 188), which set Controller.Switch(swLRFlip) with swLRFlip = 82.",
}
FLIPPER_BUTTON = "A-9990 with the Lane Change Switch B-8536"
FLIPPER_COILS = "FL11630/50VDC"
FLIPPER_CALLBACKS = "The retained script binds SolCallback(sLRFlipper) and SolCallback(sLLFlipper) (lines 44-45)."
INSERT_LETTER = "b"
DIP_NOTE = " The manual's jumper table (PDF 2) prints W7 among the jumpers fitted for this game: \"W1, 2, 4, 5, 7, 11, 14, 16\"."
GAME_ON_NOTE = "In the gameplay run it rose 0.1 s after the Credit Button and fell at the third plumb-bob closure (1)."

# ---------------------------------------------------------------- Lamp Matrix (PDF 78) and Lamps list (PDF 79)

LAMP_MATRIX = {
	1: "Shoot Again", 2: "Wheel 5X", 3: "Bonus Multiplier 1X", 4: "Bonus Multiplier 2X", 5: "Bonus Multiplier 4X", 6: "Bonus Multiplier 8X", 7: "Center Spinner", 8: "Center Nudge",
	**{number: f"Bonus {2 ** (number - 9)}K" for number in range(9, 17)}, **{number: f"Wheel {5 * (number - 16)}K" for number in range(17, 27)}, 27: "TV Letter-T", 28: "TV Letter-V",
	**{number: f"TRIP Letter-{letter}" for number, letter in zip(range(29, 33), "TRIP")}, **{number: f"TRUCK Letter-{letter}" for number, letter in zip(range(33, 38), "TRUCK")}, 38: "Wheel 250,000", 39: "Wheel Hold Bonus",
	40: "Wheel 1 Million", 41: "Big Bucks", 42: "Top Lane Red", 43: "Top Lane Red", 44: "Back Panel Car", 45: "Left Extra Ball", 46: "Wheel 4 Million", 47: "Wheel Extra Ball", 48: "Right Extra Ball", 49: "2 Million Left",
	50: "Left Spot Letter", 51: "Left Extra Ball", 52: "2 Million Right", 53: "Right Spot Letter", 54: "Right Spinner", 55: "Top Lane Left", 56: "Top Lane Middle", 57: "Top Lane Right", 58: "Grand Prize", 59: "Collect TV",
	60: "Collect Trip", 61: "Collect Truck", 62: "Collect Car", 63: "Collect Prizes", 64: "Right Lock",
}
# where the Lamps list words an entry differently
LAMP_LIST = {
	5: "Bonus Multiplier 5X", 27: "T (in TV)", 28: "V (in TV)", **{number: f"{letter} (in TRIP)" for number, letter in zip(range(29, 33), "TRIP")}, **{number: f"{letter} (in TRUCK)" for number, letter in zip(range(33, 38), "TRUCK")},
}
LAMP_LABELS = {
	1: "Shoot Again", 2: "Wheel 5X", 3: "Bonus Multiplier 1X", 4: "Bonus Multiplier 2X", 5: "Bonus Multiplier 4X", 6: "Bonus Multiplier 8X", 7: "Center Ramp Spin Arrow", 8: "Center Ramp Nudge Arrow",
	**{number: f"Bonus {2 ** (number - 9)}K" for number in range(9, 17)}, **{number: f"Wheel {5 * (number - 16)}K" for number in range(17, 27)}, 27: "T (of TV)", 28: "V (of TV)",
	**{number: f"{letter} (of TRIP)" for number, letter in zip(range(29, 33), "TRIP")}, **{number: f"{letter} (of TRUCK)" for number, letter in zip(range(33, 38), "TRUCK")}, 38: "Wheel 250,000", 39: "Wheel Hold Bonus", 40: "Wheel 1 Million",
	41: "Big Bucks", 42: "Top Lane Red (Left)", 43: "Top Lane Red (Right)", 44: "Back Panel Car", 45: "Left Outlane Extra Ball", 46: "Wheel 4 Million", 47: "Wheel Extra Ball", 48: "Right Outlane Extra Ball", 49: "2 Million Left",
	50: "Left Spot Letter", 51: "Left Lane Extra Ball", 52: "2 Million Right", 53: "Right Spot Letter", 54: "Right Spinner", 55: "Top Lane Left", 56: "Top Lane Middle", 57: "Top Lane Right", 58: "Grand Prize", 59: "Collect TV",
	60: "Collect Trip", 61: "Collect Truck", 62: "Collect Car", 63: "Collect Prizes", 64: "Right Lock",
}
_WHEEL = "A #555 bulb on the Wheel Lamp Assembly D-13367."
_BONUS = "A #555 bulb on the Bonus Lamp Assembly C-13352."
_PRIZE = "A #555 bulb on the Grand Prize Lamp Assembly C-13364, in the row of inserts before the right ramp."
_LANES = "A #555 bulb on a C-13366 lamp board, which carries an extra ball, a 2 million and a spot letter light."
_TOP = "The round $ insert before its top lane. The retained script also lights a window of the back panel with it; the back of the panel has no matrix lamp there (see the playfield G.I. and flasher 25)."
LAMP_NOTES = {
	2: _WHEEL + " The insert reads NEXT 5X SPIN.", **dict.fromkeys(range(3, 7), _BONUS), **dict.fromkeys(range(9, 17), _BONUS), **dict.fromkeys(range(17, 27), _WHEEL), **dict.fromkeys((38, 39, 40, 46, 47), _WHEEL),
	7: "It shows that the next pass of the centre ramp spins the wheel.", 8: "It flashes when the next pass of the centre ramp moves the wheel by one place.",
	**dict.fromkeys(range(29, 33), "A #555 bulb on the Trip Lamp Assembly C-13368."), **dict.fromkeys(range(33, 38), "A #555 bulb on the Truck Lamp Assembly C-13365."), **dict.fromkeys((49, 50, 51), _LANES), **dict.fromkeys((52, 53), _LANES),
	42: "A bulb in a hole between the left and the middle top lane, under the red post there.", 43: "A bulb in a hole between the middle and the right top lane, under the red post there.",
	44: "Two wedge bulbs in parallel behind the CAR window of the back panel.", 45: "Lit by the bonus multiplier that adjustment 44 sets (rules sheet: 3X, 4X or 8X).", 48: "Lit by the bonus multiplier that adjustment 44 sets (rules sheet: 3X, 4X or 8X).",
	54: "The insert reads 3,000.", **dict.fromkeys((55, 56, 57), _TOP), 58: _PRIZE + " The insert reads JACKPOT, between the words GRAND and PRIZE.", **dict.fromkeys(range(59, 64), _PRIZE),
	64: "The arrow on the right ramp's entrance.",
}
LAMP_QUANTITY: dict[int, int] = {44: 2}
BACKGLASS_LAMPS: frozenset[int] = frozenset()
UNUSED_LAMPS: frozenset[int] = frozenset()

# ---------------------------------------------------------------- Solenoid Table (PDF 2 and 82), diagram (PDF 109) and Solenoids list (PDF 83)


def _pair(number, a, a_wire, cpu, cpu_wire, load_a, driver, a_part, c, c_wire, load_c, c_part, c_quantity):
	return {
		f"{number:02d}A": {"name": a, "type": "Switched", "wire": a_wire, "cpu": cpu, "cpu_wire": "", "load": load_a, "driver": driver, "part": a_part},
		f"{number:02d}C": {"name": c, "type": "Switched", "wire": c_wire, "cpu": "", "cpu_wire": cpu_wire, "load": load_c, "driver": driver, "part": c_part, "quantity": c_quantity},
	}


def _single(number, name, kind, wire, cpu, load, driver, part, quantity=""):
	return {f"{number:02d}": {"name": name, "type": kind, "wire": wire, "cpu": cpu, "load": load, "driver": driver, "part": part, "quantity": quantity}}


_C, _S, _RELAY, _KICK = "Controlled", "Special", "5580-09555-01", "AE-23-800"
_89, _906 = "#89 Flashlamps", "#906 Flashlamps"
SOLENOID_TABLE = {
	**_pair(1, "Outhole Kicker", "Vio-Brn", "1P11-1", "Gry-Brn", "5J1-9:5J4-9", "Q33", _KICK, "Top Cntr Ln/ Insert Teeth Flasher", "Blk-Brn", "5J5-9", _89, "1b/1p"),
	**_pair(2, "Ball Shooter Ln Feeder", "Vio-Red", "1P11-3", "Gry-Red", "5J1-7:5J4-8", "Q25", _KICK, "Rt Back Pnl/Insert 3 Mil Flasher", "Blk-Red", "5J5-8", _89, "1b/1p"),
	**_pair(3, "Not Used", "Vio-Orn", "1P11-4", "Gry-Orn", "5J1-6:5J4-7", "Q32", "Not Used", "Left Plyfld/Insert Title Flasher", "Blk-Orn", "5J5-7", _89, "1b/1p"),
	**_pair(4, "Not Used", "Vio-Yel", "1P11-5", "Gry-Yel", "5J1-5:5J4-6", "Q24", "Not Used", "Rt Plyfld/Insert Title Flasher", "Blk-Yel", "5J5-5", _89, "1b/1p"),
	**_pair(5, "Ball Locker", "Vio-Grn", "1P11-6", "Gry-Grn", "5J1-4:5J4-5", "Q31", _KICK, "Upper Left Flasher", "Blk-Grn", "5J5-4", "#89 Flashlamp", "1p"),
	**_pair(6, "Not Used", "Vio-Blu", "1P11-7", "Gry-Blu", "5J1-3:5J4-4", "Q23", "Not Used", "Rt Back Pnl/Insert Wheel Flasher", "Blk-Blu", "5J5-3", _89, "1b/1p"),
	**_pair(7, "Knocker", "Vio-Blk", "1P11-8", "Gry-Vio", "5J1-2:5J4-2", "Q30", _KICK, "Applause Flasher", "Blk-Vio", "5J5-2", _906, "2b"),
	**_pair(8, "Car Drop Target", "Vio-Gry", "1P11-9", "Gry-Blk", "5J1-1:5J4-1", "Q22", _KICK, "Applause Flasher", "Blk-Gry", "5J5-1", _906, "2b"),
	**_single(9, "Plyfld G.I. Relay", _C, "Brn-Blk", "1P12-1", "5J2-9:5J6-9:2J4-3", "Q17", _RELAY),
	**_single(10, "Top Ramp Gate", _C, "Brn-Red", "1P12-2", "5J2-8:5J6-8:2J4-5", "Q9", "SM2-35-4000"),
	**_single(11, "Center Ramp Flasher", _C, "Brn-Orn", "1P12-4", "5J2-6:5J6-7:2J4-6", "Q16", "#89 Flashlamp", "1p"),
	**_single(12, "A/C Select Relay", _C, "Brn-Yel", "1P12-5", "5J2-5", "Q8", _RELAY),
	**_single(13, "Bell", _C, "Brn-Grn", "1P12-6", "5J2-4:5J6-5", "Q15", "SM-26-600"),
	**_single(14, "Ball Popper", _C, "Brn-Blu", "1P12-7", "5J2-4:5J6-3", "Q7", _KICK),
	**_single(15, "Backbox G.I. Relay", _C, "Brn-Vio", "1P12-8", "5J2-2:5J6-2", "Q14", _RELAY),
	**_single(16, "Insert Teeth/Title Flasher", _C, "Brn-Gry", "1P12-9", "5J2-1:5J6-1", "Q6", _89, "4b"),
	**_single(17, "Left Jet Bumper", f"{_S} #1", "Blu-Brn", "1P19-7", "5J3-7:5J7-7", "Q75", _KICK),
	**_single(18, "Left Kicker", f"{_S} #2", "Blu-Red", "1P19-4", "5J3-6:5J7-6", "Q71", "AE-26-1500"),
	**_single(19, "Right Jet Bumper", f"{_S} #3", "Blu-Orn", "1P19-3", "5J3-3:5J7-3", "Q73", _KICK),
	**_single(20, "Right Kicker", f"{_S} #4", "Blu-Yel", "1P19-6", "5J3-4:5J7-5", "Q69", "AE-23-1500"),
	**_single(21, "Bottom Jet Bumper", f"{_S} #5", "Blu-Grn", "1P19-8", "5J3-2:5J7-2", "Q77", _KICK),
	**_single(22, "Not Used", f"{_S} #6", "Blu-Blk", "1P19-9", "5J3-1:5J7-1", "Q79", "Not Used"),
}
# row: (part number, description)
SOLENOID_LIST = {
	"01A": (_KICK, "Outhole"), "01C": ("#89 Flashlamp", "Top Cntr Ln/Teeth Flasher"), "02A": (_KICK, "Ball Shooter Lane Feeder"), "02C": ("#89 Flashlamp", "Rt. Back Pnl/3 Mil. Flasher"), "03A": ("", "Not Used"),
	"03C": ("#89 Flashlamp", "Left Plyfld/Title Flasher"), "04A": ("", "Not Used"), "04C": ("#89 Flashlamp", "Rt. Plyfld/ Title Flasher"), "05A": (_KICK, "Ball Locker"), "05C": ("#89 Flashlamp", "Upper Left Flasher"), "06A": ("", "Not Used"),
	"06C": ("#89 Flashlamp", "Rt. Back Pnl/ Wheel Flasher"), "07A": (_KICK, "Knocker"), "07C": ("#906 Flashlamp", "Applause Flasher"), "08A": (_KICK, "Car Drop Target"), "08C": ("#906 Flashlamp", "Applause Flasher"),
	"09": (_RELAY, "Playfield G.I. Relay"), "10": ("SM2-35-4000", "Top Ramp Gate"), "11": ("#89 Flashlamp", "Center Ramp Flasher"), "12": (_RELAY, "A/C Select Relay"), "13": ("SM-26-600", "Bell"), "14": (_KICK, "Ball Popper"),
	"15": (_RELAY, "Backbox G.I. Relay"), "16": ("#89 Flashlamp", "Teeth Flasher"), "17": (_KICK, "Left Jet Bumper"), "18": ("AE-26-1500", "Left Slingshot"), "19": (_KICK, "Right Jet Bumper"), "20": ("AE-26-1500", "Right Slingshot"),
	"21": (_KICK, "Bottom Jet Bumper"), "22": ("", "Not Used"),
}
SOLENOID_LABELS = {
	1: "Outhole Kicker", 2: "Shooter Lane Feeder", 3: "Unused A-Side Driver 03", 4: "Unused A-Side Driver 04", 5: "Ball Locker", 6: "Unused A-Side Driver 06", 7: "Knocker", 8: "Car Drop Target Reset", 9: "Playfield G.I. Relay",
	10: "Top Ramp Gate", 11: "Center Ramp Flasher", 12: "Solenoid A/C Select Relay", 13: "Bell", 14: "Ball Popper", 15: "Backbox G.I. Relay", 16: "Insert Panel Teeth and Title Flashers", 17: "Left Jet Bumper", 18: "Left Kicker (Sling)",
	19: "Right Jet Bumper", 20: "Right Kicker (Sling)", 21: "Bottom Jet Bumper", 22: "Unused Special Solenoid 6", 25: "Top Center Lane Flashers", 26: "3 Million Flashers", 27: "Left Playfield Flashers", 28: "Right Playfield Flashers",
	29: "Upper Left Flasher", 30: "Wheel Flashers", 31: "Applause Sign Flashers 1", 32: "Applause Sign Flashers 2",
}
SOLENOID_KIND = {**dict.fromkeys((*range(1, 9), 10, 13, 14, *range(17, 23)), "coil"), **dict.fromkeys((11, 16, *range(25, 33)), "flasher"), 9: "gi", 15: "gi", 12: "relay"}
_IDLE = "the manual prints \"Not Used\" in its table and its list, and the ROM's own name for the step is NOT USED."
UNUSED_SOLENOIDS: dict[int, str] = dict.fromkeys((3, 4, 6, 22), _IDLE)
# address: (bulbs on the insert board, bulbs on the playfield)
FLASHLAMPS = {11: (0, 1), 16: (4, 0), **dict.fromkeys((25, 26, 27, 28, 30), (1, 1)), 29: (0, 1)}
SOLENOID_ELSEWHERE = frozenset({7, 13, 15, 16, 31, 32})
SOLENOID_ROLES = {7: ["cabinet.knocker"], 9: ["gi.playfield"], 15: ["cabinet.insert-panel"], 16: ["cabinet.insert-panel"]}
_GI = (
	"The relay, on a C-11998-1 relay board, switches the general illumination {what}; energized means G.I. off. Pinned PinMAME types the output as a reverse-acting #44 6.3 V AC bulb, so its modulated level is the brightness of the lamps. "
)
_JET = "The jet bumper assembly B-9414 with an AE-23-800 coil."
_APPLAUSE = (
	"Two #906 bulbs of the Applause Lamp Assembly C-13354, which lights the APPLAUSE sign in the speaker panel over the backglass. The ROM alternates 31 and 32 while it asks for applause."
)
SOLENOID_NOTES = {
	1: "In the gameplay run the ROM fired it 0.57 s after the ball closed the outhole switch (10); with 10 held from power-up it repeated about every 1.95 s.",
	2: "It feeds the ball on 11 from the trough to the shooter lane. In the gameplay run it repeated about every 2.2 s while 11 stayed closed and 14 open, and it did not fire at power-up in any probe.",
	5: (
		"The Multi-ball Kicker Assembly C-13386 in the lane at the left edge, which throws the locked ball back toward the rear into the left lane. In the multiball run it fired 0.1 s after the second ball closed its first switch, a top lane, repeated about every 2 s while 23 stayed closed, "
		"and fired again 9.3 s after the next ball had closed 23. Most power-ups fire it once, 1.5 s after the start, to free a ball there."
	),
	7: "The knocker assembly (B-10686-1) is in the backbox.",
	8: "One pulse raises the car drop target (39). In the gameplay run the ROM fired it before each ball was served, and about 15 s after a ball was locked, before the second ball.",
	9: _GI.format(what="of the playfield") + "The manual prints no bulb count; the holes, the undersides and the lit plastics of photographed machines show 22 bulbs, three of them in the jet bumpers and three behind the $ windows of the back panel.",
	10: (
		"The Top Ramp Gate B-13380, a long-stroke coil that holds a gate in the channel along the rear. Released, the gate stops the ball over the top lanes. Energized, it lets the ball pass to the lockup at the left edge. In the gameplay run the ROM energized it as "
		"soon as the first prize could be collected and released it 0.5 s after the ball closed the lockup switch (23)."
	),
	11: "The bulb under the centre ramp. In the gameplay run each closure of 26 pulsed it.",
	12: "The table's note 5 puts it on the Aux Power Driver Board in the backbox.",
	13: "A bell with its coil on a bracket inside the cabinet, beside the plumb bob tilt (IPDB picture 12). In the gameplay run it rang for Big Bucks (16).",
	14: (
		"The Ball Popper D-13306 at the rear right, which lifts the ball from the Bottom Ramp to the wire ramps toward the right return lane. In the gameplay run it fired 1.16 s after 21 closed. Most power-ups fire it once, 1.6 s after the start. The table prints its load as \"5J2-4: 5J6-3\", "
		"and 5J2-4 for the bell as well; the solenoid diagram (PDF 109) prints 5J2-3."
	),
	15: _GI.format(what="behind the backglass"), 16: "Four #89 bulbs behind the showman's teeth and the title on the insert panel.", 17: _JET, 19: _JET, 21: _JET, 18: "The slingshot assembly B-11203-L-1.",
	20: "The slingshot assembly B-11203-R-1.",
	25: "The playfield bulb stands on a bracket behind the middle $ window of the back panel; the insert bulb is behind the teeth.",
	26: "The playfield bulb is one of two behind yellow domes at the right end of the back panel; the insert bulb is behind the 3 MILLION.",
	27: "The playfield bulb stands at the left edge; the insert bulb is behind the title.", 28: "The playfield bulb stands at the right edge; the insert bulb is behind the title.",
	29: "The bulb is under the red dome over the left end of the rear channel.",
	30: (
		"The playfield bulb is one of two behind yellow domes at the right end of the back panel, the upper one: the wires on the back of the panel carry the colours of circuit 06C. The insert bulb is behind the wheel. The retained script has no light for 30 and lights its only yellow dome with 26 instead."
	),
	31: _APPLAUSE, 32: _APPLAUSE,
}
SOLENOID_SCRIPT = {
	1: "SolCallback(1) = \"bsTrough.SolIn\" (line 28)", 2: "SolCallback(2) = \"bsTrough.SolOut\" (line 29)", 5: "SolCallback(5) = \"bsL.SolOut\" (line 30)", 7: "SolCallback(7) plays the knocker (line 31)", 8: "SolCallback(8) = \"dtCar.SolDropUp\" (line 32)",
	9: "SolCallback(9) = \"PFGI\", which puts the illumination and the chase lights out while the output is on (lines 33 and 68-82)", 10: "SolCallback(10) = \"SolDIV\", which opens the LockGate while the output is on (lines 34 and 84-92)",
	11: "SolCallback(11) = \"SetLamp 111,\" (line 35)", 13: "SolCallback(13) plays the bell (line 36)", 14: "SolCallback(14) = \"VukTopPop\" (lines 37 and 209-220)",
	**{address: f"SolCallback({address}) = \"SetLamp {address + 100},\" (line {address + 13})" for address in range(26, 30)},
}

# ---------------------------------------------------------------- displays, aliases, drivers

DISPLAYS = (
	(0, 0, "upper", "Upper sixteen-character alphanumeric display", 16),
	(1, 20, "lower", "Lower sixteen-character alphanumeric display", 16),
)
LEGACY_ALIASES: dict[str, dict[int, tuple[str, ...]]] = {"switch": {}, "solenoid": {}, "lamp": {}}
DRIVERS = {
	"gs_lu4": "European LU-4 game ROMs: the L-3 U26 (gshw_u26.l3) with u27-lu4.rom. Every mechanism run was made on this ROM. The same files circulate as gs_l4, the retained script's cGameName, a set name that pinned PinMAME no longer has.",
	"gs_la3": (
		"American LA-3 game ROMs: gshw_u26.l3 and gshw_u27.l3, with the same sound ROMs. Its Coil Test, Single Lamps and Switch Levels tests name every address like the LU-4 ROM's, and the scripted game fires the same coils up to the plunge of the second ball (runtime evidence). "
		"When no switch closed after it, LA-3 started the multiball 0.7 s after its first ball search, and LU-4 searched a second time 12 s later instead."
	),
	"gs_lu3": "European LU-3 game ROMs with their own U26 and U27 on the same game data and sound ROMs. No archive of it was available, so it was not run.",
	"gs_lg6": "German LG-6 game ROMs: the L-3 U26 with u27-lg6.bin on the same game data and sound ROMs. No archive of it was available, so it was not run.",
}

# ---------------------------------------------------------------- mechanisms

_R = (MANUAL, RUNTIME_SOURCE, CORE)
_RS = (*_R, SCRIPT)
MECHANISMS = (
	{"id": "trough", "label": "Outhole, two-ball trough and shooter lane feeder", "kind": "kicker", "actuators": [1, 2], "sensors": [10, 11, 12, 14], "assembly": "B-8039-2", "refs": _RS, "behavior": (
		"The game holds two balls. A drained ball closes the outhole switch (10); the Outhole Kicker (1) throws it into the trough, where the balls lie on 11 (right, next to be served) and 12 (left). The Shooter Lane Feeder (2) puts the ball on 11 into the shooter lane, where it closes "
		"14 until it is plunged, and the ball on 12 rolls down to 11. While 11 stays closed and 14 open the ROM repeats the feeder about every 2.2 s. At power-up it fires 5, 14 and 1 once each, about 1.5 to 1.9 s after the start, to free balls, unless both trough switches are closed."
	)},
	{"id": "top-lanes", "label": "Plunge into the three top lanes (skill shot)", "kind": "other", "actuators": [], "sensors": [17, 18, 19], "refs": _RS, "behavior": (
		"The plunged ball climbs the plastic ramp at the right edge and runs along a channel over the rear of the playfield. The closed top ramp gate (10) ends the channel, and the ball drops through one of three cut-outs into the left, middle or right top lane (17-19, lamps 55-57). The middle lane "
		"advances the bonus multiplier while its light flashes, which is the skill shot. All three lanes lit advance it too, up to 8X."
	)},
	{"id": "top-ramp-gate", "label": "Top ramp gate", "kind": "gate", "actuators": [10], "sensors": [], "assembly": "B-13380", "refs": _RS, "behavior": (
		"A coil-operated gate at the left end of the rear channel. Closed (released) it drops plunged balls and right ramp shots into the top lanes. In the gameplay run the ROM opened it (10 on) as soon as the TV could be collected and held it open until 0.5 s after a ball closed the lockup switch (23). "
		"In the multiball run it opened the gate again as the multiball started."
	)},
	{"id": "right-ramp-lock", "label": "Right ramp, left lockup and ball locker", "kind": "kicker", "actuators": [5], "sensors": [20, 23], "assembly": "D-13260 and C-13386", "refs": _RS, "behavior": (
		"A shot up the right ramp passes 20 and joins the channel over the rear. With the gate open it runs on round the rear left corner, under the red dome, and down the left edge to the lockup, where it closes 23. "
		"In the runs the car, the truck, the trip and the TV were all lit by then: the ROM paid them as the \"SHOWCASE BONANZA\", held the ball and served the second one with 8 and 2 about 15 s later. When that ball closed its first switch on the playfield, the gate opened again, the ball "
		"locker (5) threw the first ball back into the left lane, and multiball started: the Grand Prize (lamp 58) starts at 3 Million and counts down. The next ball that reached 23 collected it, with the bell (13), and was thrown back as well. Should no switch close after the plunge, the ROM "
		"searches for a ball about 14 s later with 1 and 14. LU-4 searches again 12 s after that, with 5, 1 and 14; LA-3 starts the multiball 0.7 s after the first search."
	)},
	{"id": "centre-ramp-wheel", "label": "Centre ramp and prize wheel", "kind": "other", "actuators": [], "sensors": [26, 41, 25, 46], "assembly": "D-13261 and D-13264", "refs": _RS, "behavior": (
		"The ramp starts in the middle over 26, climbs to the rear right and loops through the gate 41, which spins the wheel; the left ramp brings the ball through the gate 25 to the left return lane (46). The wheel is ten lamps round the NEXT 5X SPIN insert (17-26, 5K to 50K) with five more prizes outside it (38, 39, 40, 46, 47). It has no "
		"moving part: the ROM runs the light round. While Spin is lit (lamp 7) a pass spins it fast; the left return lane changes it to Nudge (lamp 8), with which a pass moves it by one place clockwise. The right return lane multiplies the next spin by five (lamp 2)."
	)},
	{"id": "car-target", "label": "Car drop target", "kind": "drop_target_bank", "actuators": [8], "sensors": [39], "assembly": "C-13312-4", "refs": _RS, "behavior": (
		"A single drop target in the lane at the rear left. Knocked down it closes 39, scores the car at once and uncovers the Big Bucks hole behind it. One pulse of 8 raises it: in the gameplay run before each ball and before the second ball of the multiball. A target that is down at power-up stays down until a game starts."
	)},
	{"id": "big-bucks", "label": "Big Bucks hole, bottom ramp and ball popper", "kind": "kicker", "actuators": [14], "sensors": [16, 21], "assembly": "D-13285 and D-13306", "refs": (*_RS, FLYER), "behavior": (
		"Behind the car target the ball falls through a hole onto the Bottom Ramp, which crosses under the rear of the playfield to the right. It closes 16 on the way, which scores the Big Bucks, 100K to 1 Million and remembered from ball to ball, with the bell (13). At the right end it rests in the ball popper and closes 21; 14 lifts it, "
		"1.16 s later in the gameplay run, onto the wire ramps that lead down the right edge to the right return lane (47)."
	)},
	{"id": "prize-letters", "label": "Prize letter targets", "kind": "other", "actuators": [], "sensors": list(range(27, 38)), "refs": _R, "behavior": (
		"Eleven standup targets, each with its lamp: T-V at the left of the centre ramp (27, 28), T-R-I-P at the right (29-32, from the rear) and T-R-U-C-K at the left (33-37, from the rear). A complete word lights its Collect insert (59-61); the car target lights 62. Three letters within 18 s light the 4 Million of the wheel (rules sheet)."
	)},
	{"id": "spot-letter", "label": "Left and right lanes with the spinner and the spot letter gate", "kind": "other", "actuators": [], "sensors": [42, 43], "assembly": "A-12010 and A-13304", "refs": _RS, "behavior": (
		"The left lane and the right lane are the two ends of one way round the rear, under the ramp channel. The ball passes the gate 43 in the rear left corner, which spots a letter when lit (lamps 50 and 53), and the spinner 42 in the right lane. Each of the two lanes also has a 2 Million insert (49 and 52), the left one an Extra Ball insert (51)."
	)},
	{"id": "jet-bumpers", "label": "Three jet bumpers", "kind": "other", "actuators": [17, 19, 21], "sensors": [60, 61, 62], "assembly": "B-9414", "refs": _R, "behavior": (
		"Left (17, switch 60), Right (19, switch 61) and Bottom (21, switch 62) jet bumpers, special solenoids 1, 3 and 5 with AE-23-800 coils. The driver maps no special-solenoid switch, so in PinMAME the ROM fires each coil after reading its switch; the gameplay run showed each pair. The lamps in them belong to the general illumination."
	)},
	{"id": "slingshots", "label": "Left and right kickers (slingshots)", "kind": "other", "actuators": [18, 20], "sensors": [63, 64], "assembly": "B-11203-L-1 and B-11203-R-1", "refs": _RS, "behavior": (
		"Special solenoids 2 (18, scoring switch 63) and 4 (20, scoring switch 64), each with a second, actuating switch without a matrix address. In PinMAME the ROM fires them after reading their scoring switches."
	)},
	{"id": "flippers", "label": "Two flippers with lane change", "kind": "other", "actuators": [], "sensors": [57, 58], "assembly": "C-11626-L-3 and C-11626-R-3", "refs": _RS, "behavior": (
		"Two flippers with FL11630/50VDC coils, fired from the cabinet buttons through the flipper circuits, so the manual prints no Sol. No. and PinMAME fabricates 45-48 from the buttons at public 82 and 84. A second contact of each button reports it at 57 (right) and 58 (left); core_updateSw copies them from 82 and 84. They serve the lane change."
	)},
	{"id": "general-illumination", "label": "Playfield and backbox G.I. relays", "kind": "other", "actuators": [9, 15], "sensors": [], "assembly": "C-11998-1", "refs": _R, "behavior": (
		"Output 9 switches the playfield G.I. and output 15 the backbox G.I., each through its own relay; energized, they turn the lamps off. The ROM pulses them during effects, and turns both on after a tilt."
	)},
	{"id": "ac-select", "label": "Solenoid A/C select relay", "kind": "other", "actuators": [12], "sensors": [], "assembly": "D-12247", "refs": _R, "behavior": (
		"The relay on the Aux Power Driver Board switches the eight switched drivers between their A loads (released) and C loads (energized). Pinned PinMAME publishes the C loads at 25-32 and copies the relay's state to switch 2, where this game has no contact."
	)},
	{"id": "knocker-and-bell", "label": "Knocker and bell", "kind": "other", "actuators": [7, 13], "sensors": [], "assembly": "B-10686-1", "refs": _R, "behavior": "The knocker (7, AE-23-800) in the backbox sounds for a credit award. The bell (13, SM-26-600) in the cabinet rings for Big Bucks."},
)

# ---------------------------------------------------------------- evidence

SPATIAL_SEED = "tools/seeds/bally/the-bally-game-show-1990-spatial.json"
SPATIAL_SEED_SHA256 = "c43bc7ae227584e32f92bf93d6a7319c7c97c7d5471c8cc8c7ab73f9ee3e6a71"

_MANUALS = f"by-machine/{MACHINE_ID}"
_OPERATIONS = "Bally_1990_Game_Show_Operations_Manual.pdf"
RETAINED_MANUALS = {f"{_MANUALS}/{_OPERATIONS}": "69aa69b7651a2cdce79a489d2bac380d8d57f0a342dfea8d8d923e50026288a1"}
_READ = "curator, read from the rendered pages"
_COPIED = "curator, copied from the pinned source"
_TABLE_NAME = "The Bally Game Show (Bally 1990).vpx"
_TABLE_FOLDER = "bally/the-bally-game-show-1990"
_ACQUIRED = "2027-01-01T17:20:00Z"
_NONE = {"license": "NOASSERTION", "rights": "NOASSERTION"}
SOURCES = (
	{
		"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REVISION,
		"locator": "Pinned PinmameGetGames catalog records gs_lu4 (root), gs_la3, gs_lu3 and gs_lg6 (clones of gs_lu4)", "license": "BSD-3-Clause", "attribution": "PinMAME contributors",
	},
	{
		"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/tree/{REVISION}", "revision": REVISION,
		"locator": (
			"src/wpc/driver.c lines 2850-2853; src/wpc/s11games.c disp16oneline (45-47) and the Game Show block (1245-1281); src/wpc/s11.c the special-solenoid loop, pia2a_r, setSSSol, updsol, pia0cb2_w, pia4a_r, the S11_MUXSW2 copy, output sizing, the gs_ output types (1010-1016) "
			"and the sound overlay (657-677); s11.h; gen.h lines 19-23; core.h; core.c core_updateSw"
		),
		"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		"excerpts": (("pinmame-contract", "driver.c 2850-2853; s11games.c 45-47 and 1245-1281; s11.c 371-372, 537-584, 611-616, 657-677, 800-801, 1010-1016; s11.h 89-99 and 222-226; gen.h 19-23", _COPIED),),
	},
	{
		"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/985/{_OPERATIONS}", "original_filename": _OPERATIONS, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_OPERATIONS}"], "acquired_at": _ACQUIRED,
		"source_id": "ipdb.985",
		"locator": (
			"IPDB machine 985 (Bally The Bally Game Show, model 2003; https://www.ipdb.org/machine.cgi?id=985). The complete Operations Manual with schematics, image-only scans, 116 pages cited by PDF page. 2 jumper chart and Solenoid Table; 4 rules; 29 adjustments; 41-47 tests; 56 cabinet parts; 57 "
			"mechanism locations; 66 and 94 sound overlay lamp board; 72 top ramp gate and ball locker; 78-83 the lamp and switch matrices, the Solenoid Table and the Lamps, Switches and Solenoids lists with their location drawings; 84 and 85 playfield parts; 86 lamp boards; 87 ramps; 88 and 89 parts "
			f"lists; 109 and 110 solenoid and power wiring diagrams. Retained at external:pinmame-manuals/{_MANUALS}/."
		),
		**_NONE, "attribution": "Midway Manufacturing Company; file hosted by the Internet Pinball Database",
		"excerpts": (
			("switch-matrix", "PDF page 80, Switch Matrix", _READ), ("lamp-matrix", "PDF page 78, Lamp Matrix", _READ), ("solenoid-table", "PDF page 2, jumper chart, Solenoid Table and its notes, repeated on page 82", _READ),
			("parts-lists", "PDF pages 79, 81 and 83, Lamps, Switches and Solenoids lists; pages 56, 66, 72 and 84-89, boards and assemblies", _READ),
			("rules-and-tests", "PDF pages 4, 29 and 41-47, rules, adjustments and tests", _READ),
			("power-and-solenoid-diagrams", "PDF pages 109 and 110, solenoid and power wiring diagrams", _READ),
		),
	},
	{
		"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=985", "acquired_at": _ACQUIRED,
		"locator": "IPDB machine 985: The Bally Game Show, Bally (Midway Manufacturing Company), made from 26 January to 5 April 1990, model number 2003, 2,500 units. Read on the live page.",
		"license": "NOASSERTION", "attribution": "The Internet Pinball Database",
	},
	{
		"id": FLYER, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=985", "sha256": "b969fdd668eb8ef314dfb48dbb378fb1a9aeb42a78899bc7df5c111b7e20c9a5", "acquired_at": _ACQUIRED,
		"locator": "IPDB machine 985, flyer picture 2: the back of the sales flyer. Retained at external:pinmame-review-artifacts/bally.the-bally-game-show.1990/photos/ipdb/ipdb-985-985f2.jpg.",
		**_NONE, "attribution": "Midway Manufacturing Company; picture hosted by the Internet Pinball Database", "excerpts": (("flyer", "The text of the flyer's back side", "curator, read from the picture"),),
	},
	{
		"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games']['gs_lu4']['evidence']}", "revision": REVISION,
		"locator": (
			"Compact evidence recomputed by tools/system11_service_evidence.py from 12 LibPinMAME harness runs of gs_lu4, each in a new state directory: the Coil Test, Single Lamps and Switch Levels tests, a scripted game, a multiball and seven power-up probes. Raw runs under "
			"external:pinmame-review-artifacts/bally.the-bally-game-show.1990/harness; every cited display frame is pinned in tools/seeds/bally/the-bally-game-show-1990-display-frames.json."
		),
		"license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	},
	{
		"id": "runtime.game-show.la3-service-tests", "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games']['gs_la3']['evidence']}", "revision": REVISION,
		"locator": "The Coil Test, Single Lamps and Switch Levels runs and the scripted game of gs_la3, retained beside the LU-4 runs.", "license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	},
	{
		"id": SCRIPT, "kind": "vpx_script", "known_working": True, "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/extracted/script.vbs", "original_filename": "script.vbs",
		"sha256": "afd6599e1c4b04ddb5e7323b7378742a0338be599dc2ec38d23d151ee66a22eb",
		"locator": (
			"The embedded script (936 lines) of the retained table: cGameName \"gs_l4\" (line 9), LoadVPM \"01550000\", \"s11.vbs\", 3.26 (line 11), the solenoid callbacks (28-45), G.I. (68-82), the top ramp gate (84-92), the chase timer (94-114), the ball stacks and the drop target (146-163), the keys "
			"(173-189), the ball popper (194-234), the switch handlers (237-287), the lamp assignments (329-412) and the slingshots (630-649). Runtime authority for the bindings in the excerpt."
		),
		**_NONE, "attribution": "32assassin and the authors named in the script's comments", "excerpts": (("script-contract", "The lines named in the source's locator, with omissions marked", "curator, from the embedded script"),),
	},
	{
		"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/source/{quote(_TABLE_NAME)}", "original_filename": _TABLE_NAME,
		"sha256": "8f2c523fa187e3128200e2097ac8db767230579a9a00e0b9544eb7531caf6b41", "acquired_at": "2027-01-01T17:35:00Z",
		"locator": (
			"Retained copy of version 0.9 of the table, which runs the LU-4 ROM under its old set name gs_l4; playfield bounds 952 by 1964 units. Its image Playfield is a flat picture of a bare playfield with every hole, slot and insert. Geometry authority for the objects that a measurement or a callout confirms."
		),
		**_NONE, "attribution": "32assassin; playfield scan by wtiger",
	},
	{
		"id": EXTRACTION, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/extracted", "sha256": "759a2eda15b1701f3977d8926d0a72a67611d696f4c1e2758e96e66fc447e84c", "acquired_at": "2027-01-01T17:35:00Z",
		"locator": "Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under extracted/: 1,256 files, 59,649,440 bytes, produced with vpxtool (tools/build_external_evidence_manifest.py, game gs_lu4).",
		"license": "NOASSERTION", "attribution": "vpxtool extraction",
	},
	{
		"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/bally-game-show", "sha256": "8375cc6b3875c9acb49ab27c294648053ed906d6988ff5f80d4f7081eaed5985", "acquired_at": "2027-01-01T18:00:00Z",
		"locator": (
			"128 pictures: owners' photographs from Pinside posts and classified ads and from IPDB machine 985. Among them both sides of a bare playfield (post 5443650), the wired undersides of two machines (ad 179111 and IPDB picture 25), the back panel from behind (IPDB picture 5) and assembled machines "
			"seen at an angle. Retained under external:pinmame-review-artifacts/bally.the-bally-game-show.1990/photos/; pinside/pinside-urls.json gives each picture's address, and the digest here is that of the manifest of photos/. The readings lie beside it in placement-reads/."
		),
		**_NONE, "attribution": "Pinside members and IPDB contributors; each post, ad or image number is in the file's name",
		"excerpts": (("placement-method", "The photo register, the callout check, the cameras and what stays open", "curator, summarizing the spatial seed"),),
	},
)
EXCLUDED_OBJECTS = [
	"Trigger.sw16 and Kicker.Drain: the sources do not settle the two switches; the objects' positions are recorded as observed",
	"Gate.LockGate: 0.04 away from the gate bracket on photographs of four machines",
	"Flashers F55, F56 and F57: the table lights the three $ windows of the back panel with lamps 55 to 57; the back of the panel shows general illumination and the flasher 25 there",
	"Primitive P126 is bound to 26 by the script; the wire colours on the back of the panel make the upper dome circuit 06C, so it is recorded for 30",
	"Flashers 131 to 146: the chase lights of the back panel, which the table runs from a timer",
]
# excerpt name: SHA-256 of evidence/excerpts/bally.the-bally-game-show.1990/<name>.md
EXCERPTS: dict[str, str] = {
	"flyer": "b65048591327a586c830e9f08ad3386e435cc8ddadaca1ed845b9ca0eaf83c32",
	"lamp-matrix": "714ce773cc6af0ae3181e31491de4479d18a8624af9c293678257259349d12c4",
	"parts-lists": "e9ff6a47a606d496df08637c76d525a8b624896691cbbbcffcfacb807a80a8c4",
	"pinmame-contract": "dcd3c426dbc5c77c9100a3ee4701545c12d8c41adfed7d4efb5ea264aadcc718",
	"placement-method": "c354de6e0a3f6cd4656dc7dd66b91e5776134627b7a5eb196e73fb2c13dead45",
	"power-and-solenoid-diagrams": "109e85f4d289585fd314afd0a19dde2d98ac1a989fbec51f76a2df9a84c0fc49",
	"rules-and-tests": "e151c73f35acd6298ee54990b6d7bedc3494c9279c8d03f4f942bd838b1d64b3",
	"script-contract": "684e1e34e97b619ca17aabc79dbfde2b8f070186beb7a258e565e61f7950932d",
	"solenoid-table": "a7414e3e2666559eb976d4761236db59a98baea8fa910b5caff0f6c2fdab51f8",
	"switch-matrix": "6e670fc03f74752393d7216fe35d693ce61c8683f1c5f14842c6695ba495898a",
}
