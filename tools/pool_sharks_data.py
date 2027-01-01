"""Deterministic curation data of Pool Sharks (Bally 1990, System 11C, model 2014).

The tables are transcriptions of the two manuals that the excerpts under ``evidence/excerpts/bally.pool-sharks.1990/`` quote in full, and ``ROM_*`` are the names the LA-7 ROM displays in its own service tests, where the
runtime evidence checks each of them. ``system11_record`` builds the definition from this module, ``system11_spatial`` the positions and ``system11_service_evidence`` the runtime evidence.

The game is ``INITGAME(pool,GEN_S11C,disp16oneline,12,FLIP_SWNO(58,57),S11_LOWALPHA|S11_DISPINV,S11_MUXSW2|S11_SNDDELAY)``: the A/C select relay is solenoid 12, its state is copied into switch 2, and the cabinet flipper
buttons into the lane-change switches 58 and 57.
"""

from __future__ import annotations

from urllib.parse import quote

SLUG = "pool-sharks"
MACHINE_ID = "bally.pool-sharks.1990"
MACHINE = {"name": "Pool Sharks", "manufacturer": "Bally", "year": 1990, "model_number": "2014", "ipdb_id": 1848, "opdb_id": "GR68o-M0o2O"}
GAME = "pool_l7"
HARDWARE_GENERATION = "0x400"
CPU_BOARD = "System 11 CPU board (D-11883-2014)"
AUX_BOARD = "D-12247 Aux Power Driver Board"
KNOWLEDGE = "knowledge/bally/pool-sharks-1990.md"
FLIP_SWNO = (58, 57)
FLIP_SWNO_TEXT = "FLIP_SWNO(58,57)"
MUXSW2 = True

REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG = f"pinmame.catalog.{REVISION[:12]}"
CORE = f"pinmame.core.{REVISION[:12]}"
MANUAL = "manual.bally.pool-sharks.schematics.1990"
OPERATIONS = "manual.bally.pool-sharks.operations.1990"
IPDB = "ipdb.1848"
FLYER = "flyer.bally.pool-sharks"
RUNTIME_SOURCE = "runtime.pool-sharks.l7-service-and-mechanisms"
SCRIPT = "vpx-script.pool-sharks.jpsalas-1-0-1"
TABLE = "vpx-table.pool-sharks.jpsalas-1-0-1"
EXTRACTION = "vpx-extraction.pool-sharks.jpsalas-1-0-1"
PHOTOS = "photographs.pool-sharks.owners"

ROM_ARCHIVE_SHA256 = {
	"pool_l7": "e278a082fcf8d5899743cc9b3278aa632a0f431f754d831f772051d59f6d0bc3",
	"pool_l6": "7c559575eee9df75b25fa00d4e493c653c4f666fdf3ec10b9aafb030be63e14b",
	"pool_l5": "dd7c8779428b7d14889bb0ccefccb5410f41607f2982f60cef1eb5e5e26010e2",
	"pool_le2": "fbc7796954018402969a360c4ae165280ebfbd7ac7154b9f932156c36eb18016",
	"pool_p7": "33c4b938a78cad70d7b1fa80c0ca63f78d6799837d5b97203dfb4270928ac4d6",
}

# ---------------------------------------------------------------- what the ROM displays

_VACANT = (9, *range(45, 57), *range(59, 65))
ROM_SWITCH_NAMES = {
	**dict.fromkeys(_VACANT, "NOT USED"), 1: "PLUMB TILT", 2: "A/C RELAY C-SIDE", 3: "CREDIT BUTTON", 4: "RIGHT COIN SW.", 5: "CENTER COIN SW.", 6: "LEFT COIN SW.", 7: "SLAM TILT", 8: "HI SCORE RESET", 10: "OUTHOLE",
	11: "TROUGH RIGHT", 12: "TROUGH LEFT", 13: "LEFT DRAIN", 14: "LEFT RETURN", 15: "RIGHT RETURN", 16: "RIGHT DRAIN", **{number: f"LEFT DROP -{letter}" for number, letter in zip(range(17, 20), "HOT")},
	**{number: f"RIGHT DROP -{letter}" for number, letter in zip(range(20, 24), "SHOT")}, 24: "ENTER RIGHT RAMP", 25: "TOP STANDUP", 26: "MIDDLE STANDUP", 27: "BOTTOM STANDUP", 28: "LEFT TOP LANE", 29: "MID TOP LANE",
	30: "RGT TOP LANE", 31: "SHARK EJECT HOLE", 32: "ENTER LEFT RAMP", 33: "DIVERTOR", 34: "TOP EJECT HOLE", 35: "RIGHT JET", 36: "LEFT JET", 37: "CENTER JET", 38: "CAPTIVE STANDUP", 39: "LEFT SLING", 40: "RIGHT SLING",
	41: "SHOOTER", 42: "RIGHT RETN RAMP", 43: "LEFT RETN RAMP", 44: "GAME SELECT", 57: "RIGHT FLIPPER", 58: "LEFT FLIPPER",
}
# The ROM calls lamp 62 BALL 15 and lamp 63 BALL 14; the manual prints them the other way round (see LAMP_NOTES).
ROM_LAMP_NAMES = {
	1: "CAPTIVE 2X", 2: "CAPTIVE 30K", 3: "CAPTIVE 50K", 4: "CAPTIVE 80K", 5: "CAPTIVE 100K", 6: "CAPTIVE 200K", 7: "CAPTIVE 300K", 8: "CAPTIVE 500K", 9: "CAPTIVE MILLION", 10: "RACK 1", 11: "RACK 2", 12: "RACK 3",
	13: "LEFT DRAIN LANE", 14: "LEFT RETURN LANE", 15: "RIGHT RET LANE", 16: "RIGHT DRAIN LANE", **{number: f"DROP TARGET {letter}" for number, letter in zip(range(17, 24), "HOTSHOT")}, 24: "LEFT BANK SHOT", 25: "TOP STAND UP",
	26: "MIDDLE STAND UP", 27: "BOTTOM STAND UP", 28: "LEFT LANE CHANGE", 29: "MID LANE CHANGE", 30: "RGT LANE CHANGE", 31: "RIGHT BANK SHOT", 32: "LEFT 9 BALL", 33: "RGHT 9 BALL", 34: "LEFT 8 BALL", 35: "RIGHT 8 BALL",
	36: "EXTRA BALL LIT", 37: "TRICK SHOT", 38: "SELECT 8 BALL", 39: "SELECT 9 BALL", 40: "POOL TABLE LAMP", 41: "BONUS 2X", 42: "BONUS 3X", 43: "BONUS 4X", 44: "BONUS 5X", 45: "JACKPOT", 46: "GREAT WHITEY",
	47: "TIGER SHARK", 48: "HAMMERHEAD", **{number: f"BALL {number - 48}" for number in range(49, 62)}, 62: "BALL 15", 63: "BALL 14", 64: "SHOOT AGAIN",
}
# step: (A side, C side); the C name belongs to the public address step + 24
ROM_COIL_NAMES = {
	1: ("OUTHOLE", "CAPTIVE FLASHER"), 2: ("TROUGH", "SHARK FLASHER"), 3: ("LEFT DROP TARGET", "RGT DROP FLASHER"), 4: ("RGT DROP TARGET", "LFT DROP FLASHER"), 5: ("EJECT HOLE", "STANDUPS FLASHER"), 6: ("DIVERTOR", "RGT FLIP FLASHER"),
	7: ("KNOCKER", "LFT FLIP FLASHER"), 8: ("SHARK EJECT HOLE", "MARQUEE FLASHER"), 9: ("BACK LFT FLASHER",), 10: ("PLAYFIELD G.I.",), 11: ("INSERT G.I.",), 12: ("A/C SELECT",), 13: ("TALKING SHARK",), 14: ("NOT USED",),
	15: ("BACK RGT FLASHER",), 16: ("BACK GLASS TIGER",), 17: ("LEFT JET",), 18: ("LEFT SLING",), 19: ("RIGHT JET",), 20: ("RIGHT SLING",), 21: ("CENTER JET",), 22: ("NOT USED",),
}
FLIPPER_COLUMN = {82: 57, 84: 58}
SPECIAL_RESPONSES = {35: 19, 36: 17, 37: 21, 39: 18, 40: 20}
ATTRACT_OUTPUTS = ()

_SERVICE = ("coil-test", "single-lamps", "switch-levels")
RUNTIME = {
	"folder": "bally.pool-sharks.1990/harness", "game": GAME, "prefix": "pool-sharks", "init": "nvram-init", "display_rows": 2, "commas": True,
	"frames": "tools/seeds/bally/pool-sharks-1990-display-frames.json", "manifest_sha256": "08afbb20271eca0577b0566eb37bd8b9a8e00a6c50a4ce759a3b9b999dcd1fbb",
	"games": {
		"pool_l7": {"init": "init-l7", "evidence": "evidence/runtime/system-11/pool-sharks-l7-service-and-mechanisms.json", "runs": (
			*(f"{name}-l7" for name in _SERVICE), "gameplay-l7", "nine-ball-l7", "boot-baseline-l7", "boot-rest-l7", "boot-one-ball-l7", "boot-outhole-l7", "boot-shooter-l7", "boot-shark-eject-l7", "boot-top-eject-l7",
			"boot-diverter-l7", "boot-targets-down-l7",
		)},
		**{f"pool_{name}": {"init": f"init-{name}", "evidence": f"evidence/runtime/system-11/pool-sharks-{name}-service-tests.json", "runs": tuple(f"{run}-{name}" for run in _SERVICE)} for name in ("l6", "l5", "le2", "p7")},
	},
}

# ---------------------------------------------------------------- Switch Matrix (PDF 79) and Switches list (PDF 80)

SWITCH_MATRIX = {
	**dict.fromkeys(_VACANT, "Not Used"), 1: "Plumb Bob Tilt", 2: "A/C Relay Position", 3: "Credit Button", 4: "Right Coin Slot", 5: "Center Coin Slot", 6: "Left Coin Slot", 7: "Slam Tilt", 8: "High Score Reset", 10: "Outhole",
	11: "Trough 1 Right", 12: "Trough 2 Left", 13: "Left Drain", 14: "Left Return", 15: "Right Return", 16: "Right Drain", **{number: f"Drop Target {letter}" for number, letter in zip(range(17, 24), "HOTSHOT")}, 24: "Enter Right Ramp",
	25: "Top Stand-up Target", 26: "Middle Stand-up Target", 27: "Bottom Stand-up Target", 28: "Left Shoot Lane", 29: "Middle Shoot Lane", 30: "Right Shoot Lane", 31: "Shark Eject Hole", 32: "Enter Left Ramp", 33: "Diverter",
	34: "Top Eject Hole", 35: "Right Bumper", 36: "Left Bumper", 37: "Center Bumper", 38: "Captive Stand-up Target", 39: "Left Sling", 40: "Right Sling", 41: "Ball Shooter", 42: "Right Return Ramp", 43: "Left Return Ramp",
	44: "Lock In Game", 57: "Right Flipper", 58: "Left Flipper",
}
UNUSED_SWITCHES = frozenset(_VACANT)
_LANE, _JET_SWITCH, _SLING_SWITCH = "A-12688", "B-13267", "SW-1A-114 (Kick), SW-1A-120 (Score)"
SWITCH_LIST = {
	**{number: ("", "Not Used") for number in UNUSED_SWITCHES}, 1: ("20-6502-A", "Plumb Bob Tilt"), 2: ("", "A/C Relay C-Side"), 3: ("SW-1A-126", "Credit Button"), 4: ("27-1092", "Right Coin Sw."), 5: ("", "Center Coin Sw."),
	6: ("27-1092", "Left Coin Sw."), 7: ("27-1066", "Slam Tilt"), 8: ("27-1008", "High Score Reset"), 10: ("A-10417", "Outhole"), 11: ("5647-12073-08", "Trough 1"), 12: ("5647-09957-00", "Trough 2"), 13: (_LANE, "Left Drain"),
	14: (_LANE, "Left Return"), 15: (_LANE, "Right Return"), 16: (_LANE, "Right Drain"), **{number: ("C-13205-1", f"{letter} (in Hot)") for number, letter in zip(range(17, 20), "HOT")},
	**{number: ("C-12499", f"{letter} (in Shot)") for number, letter in zip(range(20, 24), "SHOT")}, 24: ("B-13243", "Enter Rt. Ramp"), 25: ("B-11696-2", "Top Stand-up"), 26: ("B-11696-2", "Mid. Stand-up"),
	27: ("B-11696-2", "Bot. Stand-up"), 28: (_LANE, "Left Shoot Ln."), 29: (_LANE, "Mid. Shoot Ln."), 30: (_LANE, "Rt. Shoot Ln."), 31: ("5647-12133-11", "Shark Eject"), 32: ("B-13243", "Enter Left Ramp"),
	33: ("5647-12070-06", "Diverter"), 34: ("5647-12133-11", "Top Eject"), 35: (_JET_SWITCH, "Right Jet"), 36: (_JET_SWITCH, "Left Jet"), 37: (_JET_SWITCH, "Center Jet"), 38: (_JET_SWITCH, "Captive Stand-up"),
	39: (_SLING_SWITCH, "Left Sling"), 40: (_SLING_SWITCH, "Right Sling"), 41: ("A-11619", "Shooter"), 42: ("5647-12073-21", "Right Return Ln."), 43: ("5647-12073-21", "Left Return Ln."), 44: (_LANE, "Game Select"),
	57: ("A-9990", "Right Flipper"), 58: ("A-9990", "Left Flipper"),
}
OPTIONAL_SWITCHES = frozenset({5})
SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 2: "A/C Select Relay C-Side Contact", 3: "Credit Button", 4: "Right Coin Chute", 5: "Center Coin Chute", 6: "Left Coin Chute", 7: "Slam Tilt", 8: "High Score Reset", 10: "Outhole", 11: "Ball Trough 1 (Right)",
	12: "Ball Trough 2 (Left)", 13: "Left Drain Lane", 14: "Left Return Lane", 15: "Right Return Lane", 16: "Right Drain Lane", **{number: f"{letter} Drop Target (of HOT)" for number, letter in zip(range(17, 20), "HOT")},
	**{number: f"{letter} Drop Target (of SHOT)" for number, letter in zip(range(20, 24), "SHOT")}, 24: "Right Ramp Entry", 25: "Top Chalk Target", 26: "Middle Chalk Target", 27: "Bottom Chalk Target", 28: "Top Lane C (Left)",
	29: "Top Lane U (Middle)", 30: "Top Lane E (Right)", 31: "Shark Eject Hole", 32: "Left Ramp Entry", 33: "Ramp Diverter Closed", 34: "Top Eject Hole", 35: "Right Jet Bumper", 36: "Left Jet Bumper", 37: "Center Jet Bumper",
	38: "Captive Ball Target", 39: "Left Kicker (Sling)", 40: "Right Kicker (Sling)", 41: "Shooter Lane", 42: "Right Return Ramp", 43: "Left Return Ramp", 44: "Game Select Lane", 57: "Flipper Lane Change Right",
	58: "Flipper Lane Change Left",
}
SWITCH_TYPES = {1: "tilt", 3: "button", 7: "tilt", 8: "button", 57: "button", 58: "button", **dict.fromkeys(range(17, 24), "opto")}
SWITCH_ROLES = {57: "cabinet.flipper", 58: "cabinet.flipper"}
SWITCH_ELSEWHERE = {2: "internal_nonvisual", 57: "cabinet_or_service", 58: "cabinet_or_service"}

_BANK = (
	"An opto on the bank's {board} board (PDF 92 of the schematics book): the board's comparator drives the matrix, so the matrix sees its output, not the beam. It reads 1 while the target is down: in the gameplay run each closure "
	"scored and flashed {flash}, and the ROM raised the bank only when all {count} read 1."
)
_HOT = _BANK.format(board="C-13205-1", flash="the bank's flasher (28)", count="three")
_SHOT = _BANK.format(board="C-12944", flash="the bank's flasher (27)", count="four") + " The list prints C-12499 as its part number, the parts page (PDF 75) and the schematic C-12944."
_SLING = "The number is the scoring contact. The list prints a second part, the actuating contact (\"Kick\"), which has no matrix address."
_CHANGE = "The Lane Change Switch (B-8536) in the cabinet, a second contact that the flipper button moves (PDF 108). It changes the top lanes, and chooses between 8 ball and 9 ball while the ball waits in the shooter lane."
_RETURN = "A wire ramp {side}: its switch wire lies across the rails and closes as the ball rolls down toward the {lane} return lane."
_CUE = "One of the C-U-E top lanes under the three covered slots at the rear. In the gameplay run it lit its lamp ({lamp})."
_CHALK = "One of the three standup targets at the right edge, with a green chalk insert (CHALK OR HAMMER HEAD) before each. In the gameplay run each closure pulsed the standups flasher (29) and the tiger flasher of the backbox (16)."
SWITCH_NOTES = {
	2: (
		"poolGameData sets S11_MUXSW2, so pinned SWITCH_UPDATE(s11) overwrites this switch with the state of solenoid 12 on every update: a recreation reads it and never drives it. It is a contact of the "
		"A/C select relay that closes when the relay feeds the C side."
	),
	5: "A domestic game ships without a centre coin mechanism (the list prints \"Not Used\" as its part number), so the input is optional.",
	10: "In the gameplay run the ROM fired the kicker (1) 0.8 s after this switch closed. Held from power-up (run boot-outhole-l7) it made the ROM kick about every 1.4 s.",
	11: "The switch of the trough's right-hand place, where the next ball to be served lies.", 12: "The switch of the trough's left-hand place. The game plays one ball; the second one is a spare that stays in the trough (operations manual, PDF 11).",
	13: "The outer lane at the left edge, under the SELECT plastic.", 14: "The left inner lane, where the left wire ramp ends.", 15: "The right inner lane, where the right wire ramp ends.", 16: "The outer lane at the right edge.",
	**dict.fromkeys((17, 18, 19), _HOT), **dict.fromkeys((20, 21, 22, 23), _SHOT),
	24: "A ball gate with a switch across the entrance of the right arm of the U-shaped plastic ramp.",
	**dict.fromkeys((25, 26, 27), _CHALK),
	**{number: _CUE.format(lamp=number) for number in (28, 29, 30)},
	31: "The saucer under the talking shark, at the rear end of the HOT SHOT ALLEY. In the gameplay run the ROM fired its kicker (8) 3.7 s after this switch closed, while the jackpot was paid. Held from power-up it made the ROM kick about every 2 s.",
	32: "A ball gate with a switch across the entrance of the left arm of the U-shaped plastic ramp. Plunged as the first shot of a 9 ball game it scored SINK 1 BALL (run nine-ball-l7).",
	33: (
		"A roller switch on the cam of the diverter C-13430. It reads 1 while the gate stands across the ramp. The ROM pulses the coil (6) and repeats the pulse about every 1.75 s until this switch has changed, "
		"so a recreation has to toggle it with each pulse. Held closed from power-up, with both balls at home, it made the ROM do nothing."
	),
	34: (
		"The saucer at the rear right, under the SINK 3 BALLS sign, which a full plunge reaches. In the gameplay run the ROM fired its kicker (5) 2.9 s after this switch closed for the skill shot and 6.6 s after it for the trick shot. Held from power-up it made the ROM kick four times in the first 13 s."
	),
	38: "The captive ball drives it: a ball that hits the captive ball in its short alley at the rear left throws it against this target. It pays the lit value of the cue stick (lamps 2 to 9).",
	39: _SLING, 40: _SLING, 41: "The ball rests on it before the plunger. While it stayed open after the start the ROM repeated the feeder (2) after 2 s.",
	42: _RETURN.format(side="at the right edge", lane="right"), 43: _RETURN.format(side="at the left edge", lane="left"),
	44: (
		"The rollover the plunged ball passes on its way up the right edge: it locks the game the player has chosen. Two photographed playfields have its slot 0.05 nearer to the rear than the retained table."
	),
	57: _CHANGE, 58: _CHANGE,
}
SWITCH_SCRIPT = {
	1: "vpmNudge.TiltSwitch = swTilt (line 77)", **{number: "the ball stack bsTrough drives it: InitSw with 10, 11 and 12 and two balls (lines 82-88)" for number in (10, 11, 12)}, 31: "the saucer stack bsSharkEject (lines 90-98 and 203)",
	34: "the saucer stack bsTopEject (lines 90-98 and 204)", 33: "SolDivert writes 33 each time the diverter's wall changes (lines 296-306)", **{number: "the drop target bank dtHOT (lines 100-110)" for number in (17, 18, 19)},
	**{number: "the drop target bank dtSHOT (lines 100-110)" for number in (20, 21, 22, 23)}, 39: "LeftSlingShot_Slingshot pulses 39 (line 165)", 40: "RightSlingShot_Slingshot pulses 40 (line 183)",
	35: "Bumper2_Hit pulses 35 (line 198)", 36: "Bumper1_Hit pulses 36 (line 197)", 37: "Bumper3_Hit pulses 37 (line 199)",
	**{address: f"sw{address}_Hit and sw{address}_Unhit (lines 207-247)" for address in (13, 14, 15, 16, 24, 28, 29, 30, 32, 41, 42, 43, 44)}, **{address: f"sw{address}_Hit pulses {address} (lines 250-253)" for address in (25, 26, 27, 38)},
}
FLIPPER_KEYS = {
	"left": "The retained script passes the keys to vpmKeyDown and vpmKeyUp of s11.vbs (lines 145 and 149), which set Controller.Switch(swLLFlip) with swLLFlip = 84.",
	"right": "The retained script passes the keys to vpmKeyDown and vpmKeyUp of s11.vbs (lines 145 and 149), which set Controller.Switch(swLRFlip) with swLRFlip = 82.",
}
FLIPPER_BUTTON = "A-9990 with the Lane Change Switch B-8536"
FLIPPER_COILS = "FL11630/50VDC"
FLIPPER_CALLBACKS = "The retained script binds SolCallback(sLRFlipper) and SolCallback(sLLFlipper) (lines 340-341)."
INSERT_LETTER = "b"
DIP_NOTE = " The manual's jumper chart (operations manual, PDF 2) prints W7 among the jumpers fitted for this game: \"W1, 2, 4, 5, 7, 11, 14, 16,\"."
GAME_ON_NOTE = "In the gameplay run it rose 0.07 s after the Credit Button."

# ---------------------------------------------------------------- Lamp Matrix (PDF 77) and Lamps list (PDF 78)

LAMP_MATRIX = {
	1: "Captive Chalk", **{number: f"Captive {value}" for number, value in zip(range(2, 9), ("30K", "50K", "80K", "100K", "200K", "300K", "500K"))}, 9: "Captive Million", 10: "Rack 1", 11: "Rack 2", 12: "Rack 3", 13: "Left Drain",
	14: "Left Return", 15: "Right Return", 16: "Right Drain", **{number: f"Drop Target {letter}" for number, letter in zip(range(17, 24), "HOTSHOT")}, 24: "Left Bank Shot", 25: "Top Stand-up Target", 26: "Middle Stand-up Target",
	27: "Bottom Stand-up Target", 28: "Left Lane", 29: "Middle Lane", 30: "Right Lane", 31: "Right Bank Shot", 32: "Left 9 Ball Shot", 33: "Right 9 Ball Shot", 34: "Left 8 Ball", 35: "Right 8 Ball", 36: "Extra Ball Lit",
	37: "Trick Shot", 38: "Select 8 Ball", 39: "Select 9 Ball", 40: "Pool Table Lamp", 41: "Bonus 2X", 42: "Bonus 3X", 43: "Bonus 4X", 44: "Bonus 5X", 45: "Jackpot", 46: "Shark 1", 47: "Shark 2", 48: "Shark 3",
	**{number: f"Ball {number - 48}" for number in range(49, 64)}, 64: "Shoot Again",
}
# where the Lamps list words an entry differently
LAMP_LIST = {
	13: "Left Drain Lane", 14: "Left Return Lane", 15: "Right Return Lane", 16: "Right Drain Lane", 26: "Mid. Stand-up Target", 27: "Bot. Stand-up Target", 32: "Left 9 Ball Spot", 33: "Right 9 Ball Spot", 34: "Left 8 Ball Spot",
	35: "Right 8 Ball Spot",
}
LAMP_LABELS = {
	1: "Captive Ball Chalk 2X", **{number: f"Cue Stick {value}" for number, value in zip(range(2, 9), ("30K", "50K", "80K", "100K", "200K", "300K", "500K"))}, 9: "Cue Stick Million", 10: "Rack 1", 11: "Rack 2", 12: "Rack 3",
	13: "Left Drain Lane", 14: "Left Return Lane", 15: "Right Return Lane", 16: "Right Drain Lane", **{number: f"{letter} (of HOT)" for number, letter in zip(range(17, 20), "HOT")},
	**{number: f"{letter} (of SHOT)" for number, letter in zip(range(20, 24), "SHOT")}, 24: "Left Bank Shot", 25: "Top Chalk Target", 26: "Middle Chalk Target", 27: "Bottom Chalk Target", 28: "Top Lane C (Left)", 29: "Top Lane U (Middle)",
	30: "Top Lane E (Right)", 31: "Right Bank Shot", 32: "Left 9 Ball", 33: "Right 9 Ball", 34: "Left 8 Ball", 35: "Right 8 Ball", 36: "Extra Ball Lit", 37: "Trick Shot", 38: "Select 8 Ball", 39: "Select 9 Ball",
	40: "Pool Table Lamp", 41: "Bonus 2X", 42: "Bonus 3X", 43: "Bonus 4X", 44: "Bonus 5X", 45: "Jackpot", 46: "Great Whitey (Shark 1)", 47: "Tiger Shark (Shark 2)", 48: "Hammerhead (Shark 3)",
	**{number: f"Ball {number - 48}" for number in range(49, 62)}, 62: "Ball 15", 63: "Ball 14", 64: "Shoot Again",
}
_CUE_BOARD = "A #555 bulb on the Pool Cue Lamp Assembly C-13501, in the row of values along the cue stick before the captive ball."
_RACK = "A #555 bulb on the 15 Lamp Rack Assembly C-13414."
_SWAP = (
	"{rack} The manual's matrix, its list and its location drawing print this number as {printed}; the insert it lights reads {real}. Every one of the five ROM sets names it BALL {real} in its Single Lamps test, the scripted 8 ball game lit it "
	"as ball {real} of the rack, and the copper traces on the back of a photographed rack board lead its row to the insert {real}. The retained script's light li{number} stands in the other insert."
)
_MULTIPLIER = "A #555 bulb on the 7 Lamp Multiplier Assembly C-13433, which carries the bonus multiplier and the three rack inserts."
_JACKPOT = "On the 5 Lamp Jackpot Assembly C-13444, in the HOT SHOT ALLEY before the shark eject hole."
_TARGET = "The red insert with its letter before the drop target. The Lamps list gives {bulb}."
_LANES = "The EXTRA BALL insert of the lane. The rules sheet: \"EXTRA BALL IS MADE BY ALTERNATING BOTTOM LANES\"."
_SELECT = "A #44 bulb on the insert panel in the backbox. The back of a photographed panel shows two #44 sockets with diodes and the red row wires of the lamp matrix. It shows the chosen game."
LAMP_NOTES = {
	1: "The chalk insert before the captive ball. In the gameplay run the third chalk target lit it: the next captive ball shot pays double (the ROM's name is CAPTIVE 2X).",
	**dict.fromkeys(range(2, 10), _CUE_BOARD), **dict.fromkeys(range(10, 13), _MULTIPLIER), **dict.fromkeys(range(41, 45), _MULTIPLIER),
	**dict.fromkeys(range(13, 17), _LANES), **dict.fromkeys((17, 18, 19), _TARGET.format(bulb="17 to 19 a #44 bulb")), **dict.fromkeys((20, 21, 22, 23), _TARGET.format(bulb="20 to 23 a #555 bulb")),
	24: "The LEFT BANK insert before the left ramp entrance.", 31: "The RIGHT BANK insert before the right ramp entrance.", 36: "The EXTRA BALL insert (LIGHTS EXTRA BALL LANES) of the left lane, whose track leads round the rear to the top eject hole.",
	37: "The 3 MILLION insert (MAXIMUM TRICK SHOT) of the left lane, whose track leads round the rear to the top eject hole.", 38: _SELECT, 39: _SELECT,
	**dict.fromkeys((34, 35), "It blinks with the bank shot insert beside it when the 8 ball is due: a half bank shot sinks it."), **dict.fromkeys((32, 33), "It blinks in a 9 ball game when the 9 ball is due: a half bank shot sinks it."),
	40: "A bulb under the billiard lampshade that hangs over the miniature pool table between the bumpers. The shade is on an arm that is fixed to the cap of the right jet bumper.",
	**dict.fromkeys(range(45, 49), _JACKPOT), **dict.fromkeys(range(49, 62), _RACK), 62: _SWAP.format(rack=_RACK, printed="Ball 14", real=15, number=62), 63: _SWAP.format(rack=_RACK, printed="Ball 15", real=14, number=63),
}
LAMP_QUANTITY: dict[int, int] = {}
BACKGLASS_LAMPS: frozenset[int] = frozenset({38, 39})
UNUSED_LAMPS: frozenset[int] = frozenset()

# ---------------------------------------------------------------- Solenoid Table (PDF 81), diagram (PDF 107) and Solenoids list (PDF 82)


def _pair(number, a, a_wire, cpu, cpu_wire, load_a, driver, a_part, c, c_wire, load_c, c_part, c_quantity):
	return {
		f"{number:02d}A": {"name": a, "type": "Switched", "wire": a_wire, "cpu": cpu, "cpu_wire": "", "load": load_a, "driver": driver, "part": a_part},
		f"{number:02d}C": {"name": c, "type": "Switched", "wire": c_wire, "cpu": "", "cpu_wire": cpu_wire, "load": load_c, "driver": driver, "part": c_part, "quantity": c_quantity},
	}


def _single(number, name, kind, wire, cpu, load, driver, part, quantity=""):
	return {f"{number:02d}": {"name": name, "type": kind, "wire": wire, "cpu": cpu, "load": load, "driver": driver, "part": part, "quantity": quantity}}


_C, _S, _RELAY, _KICK = "Controlled", "Special", "5580-09555-01", "AE-23-800"
_89, _906 = "#89 flashlamp", "#906 flashlamp"
SOLENOID_TABLE = {
	**_pair(1, "Outhole", "Vio-Brn", "1P11-1", "Gry-Brn", "5J1-9:5J4-9", "Q33", _KICK, "Captive Ball Flasher", "Blk-Brn", "5J5-9", _906, "1p"),
	**_pair(2, "Ball Shooter Lane Feeder", "Vio-Red", "1P11-3", "Gry-Red", "5J1-7:5J4-8", "Q25", _KICK, "Shark Flasher", "Blk-Red", "5J5-8", _89, "1p"),
	**_pair(3, "Left Drop Target", "Vio-Orn", "1P11-4", "Gry-Orn", "5J1-6:5J4-7", "Q32", "AE-26-1200", "Right Drop Target Flasher", "Blk-Orn", "5J5-7", _89, "1p"),
	**_pair(4, "Right Drop Target", "Vio-Yel", "1P11-5", "Gry-Yel", "5J1-5:5J4-6", "Q24", _KICK, "Left Drop Target Flasher", "Blk-Yel", "5J5-5", _89, "1p"),
	**_pair(5, "Eject Hole", "Vio-Grn", "1P11-6", "Gry-Grn", "5J1-4:5J4-5", "Q31", _KICK, "Standups Flasher", "Blk-Grn", "5J5-4", _89, "1p"),
	**_pair(6, "Diverter", "Vio-Blu", "1P11-7", "Gry-Blu", "5J1-3:5J4-4", "Q23", _KICK, "Right Flipper Flasher", "Blk-Blu", "5J5-3", _89, "1p"),
	**_pair(7, "Knocker", "Vio-Blk", "1P11-8", "Gry-Vio", "5J1-2:5J4-2", "Q30", _KICK, "Left Flipper Flasher", "Blk-Vio", "5J5-2", _89, "1p"),
	**_pair(8, "Shark Eject Hole", "Vio-Gry", "1P11-9", "Gry-Blk", "5J1-1:5J4-1", "Q22", _KICK, "Marquee Flasher", "Blk-Gry", "5J5-1", "#89 flashlamps", "1b"),
	**_single(9, "Back Left Flasher", _C, "Brn-Blk", "1P12-1", "5J2-9:5J6-9:2J4-3", "Q17", _89, "1p"),
	**_single(10, "Playfield Gnl Illum Relay", _C, "Brn-Red", "1P12-2", "5J2-8:5J6-8:2J4-5", "Q9", _RELAY),
	**_single(11, "Insert Illum Relay", _C, "Brn-Orn", "1P12-4", "5J2-6:5J6-7:2J4-6", "Q16", _RELAY),
	**_single(12, "A/C Select Relay", _C, "Brn-Yel", "1P12-5", "5J2-5", "Q8", _RELAY),
	**_single(13, "Right Shark", _C, "Brn-Grn", "1P12-6", "5J2-4:5J6-5", "Q15", "SM2-35-4000"),
	**_single(14, "Not Used", _C, "Brn-Blu", "1P12-7", "5J2-4:5J6-3", "Q7", ""),
	**_single(15, "Back Right Flasher", _C, "Brn-Vio", "1P12-8", "5J2-2:5J6-2", "Q14", "# 89 flashlamp"),
	**_single(16, "Backglass Tiger", _C, "Brn-Gry", "1P12-9", "5J2-1:5J6-1", "Q6", _89),
	**_single(17, "Left Jet Bumper", f"{_S} #1", "Blu-Brn", "1P19-7", "5J3-7:5J7-7", "Q75", _KICK),
	**_single(18, "Left Kicker (sling)", f"{_S} #2", "Blu-Red", "1P19-4", "5J3-6:5J7-6", "Q71", "AE-26-1500"),
	**_single(19, "Right Jet Bumper", f"{_S} #3", "Blu-Orn", "1P19-3", "5J3-3:5J7-3", "Q73", _KICK),
	**_single(20, "Right Kicker (sling)", f"{_S} #4", "Blu-Yel", "1P19-6", "5J3-4:5J7-5", "Q69", "AE-26-1500"),
	**_single(21, "Center Jet Bumper", f"{_S} #5", "Blu-Grn", "1P19-8", "5J3-2:5J7-2", "Q77", _KICK),
	**_single(22, "Not Used", f"{_S} #6", "Blu-Blk", "1P19-9", "5J3-1:5J7-1", "Q79", ""),
}
# row: (part number, description)
SOLENOID_LIST = {
	"01A": (_KICK, "Outhole"), "01C": (_906, "Captive Flasher"), "02A": (_KICK, "Ball Shooter Lane Feeder"), "02C": (_89, "Shark Flasher"), "03A": ("AE-26-1200", "Left Drop Target"), "03C": (_89, "Right Drop Target Flasher"),
	"04A": (_KICK, "Right Drop Target"), "04C": (_89, "Left Drop Target Flasher"), "05A": (_KICK, "Top Eject Hole"), "05C": (_89, "Stand-up Flashers"), "06A": (_KICK, "Diverter"), "06C": (_89, "Right Flipper Flasher"),
	"07A": (_KICK, "Knocker"), "07C": (_89, "Left Flipper Flasher"), "08A": (_KICK, "Shark Eject Hole"), "08C": (_906, "Marquee Flasher"), "09": ("#89 flashelamp", "Back Left Flasher"), "10": (_RELAY, "Playfield G.I."),
	"11": (_RELAY, "Insert G.I."), "12": (_RELAY, "A/C Select Relay"), "13": ("SM2-35-4000", "Right Shark"), "14": ("", "Not Used"), "15": (_89, "Back Right Flasher"), "16": ("", "Not Used"), "17": (_KICK, "Left Jet Bumper"),
	"18": ("AE-26-1500", "Left Sling"), "19": (_KICK, "Right Jet Bumper"), "20": ("AE-26-1500", "Right Sling"), "21": (_KICK, "Center Jet Bumper"), "22": ("", "Not Used"),
}
SOLENOID_LABELS = {
	1: "Outhole Kicker", 2: "Ball Shooter Lane Feeder", 3: "Left Drop Target Reset", 4: "Right Drop Target Reset", 5: "Top Eject", 6: "Diverter", 7: "Knocker", 8: "Shark Eject Hole", 9: "Back Left Flasher", 10: "Playfield G.I. Relay",
	11: "Insert G.I. Relay", 12: "Solenoid A/C Select Relay", 13: "Talking Shark", 14: "Unused Controlled Driver 14", 15: "Back Right Flasher", 16: "Backglass Tiger Flasher", 17: "Left Jet Bumper", 18: "Left Kicker",
	19: "Right Jet Bumper", 20: "Right Kicker", 21: "Center Jet Bumper", 22: "Unused Special Solenoid 6", 25: "Captive Ball Flasher", 26: "Shark Flasher", 27: "Right Drop Target Flasher", 28: "Left Drop Target Flasher",
	29: "Standups Flasher", 30: "Right Flipper Flasher", 31: "Left Flipper Flasher", 32: "Marquee Flasher",
}
SOLENOID_KIND = {**dict.fromkeys((*range(1, 9), 13, 14, *range(17, 23)), "coil"), **dict.fromkeys((9, 15, 16, *range(25, 33)), "flasher"), 10: "gi", 11: "gi", 12: "relay"}
UNUSED_SOLENOIDS: dict[int, str] = dict.fromkeys((14, 22), "the manual prints \"Not Used\" in its table, its list and its solenoid diagram, and the ROM's own name for the step is NOT USED.")
# address: (bulbs on the insert panel, bulbs on the playfield)
FLASHLAMPS = {9: (0, 2), 15: (0, 2), 16: (1, 0), **dict.fromkeys(range(25, 32), (0, 1)), 32: (1, 0)}
SOLENOID_ELSEWHERE = frozenset({7, 11, 16, 32})
SOLENOID_ROLES = {7: ["cabinet.knocker"], 10: ["gi.playfield"], 11: ["cabinet.insert-panel"], 16: ["cabinet.insert-panel"], 32: ["cabinet.insert-panel"]}
_GI = (
	"The relay, on a C-11998-1 relay board, switches the general illumination {what}; energized means G.I. off. Pinned PinMAME types the output as a reverse-acting #44 6.3 V AC bulb, so its modulated level is the brightness of the lamps. "
)
_JET = "The jet bumper's coil."
_BACK = (
	"Two sockets on brackets at the rear wood strip, {side} of the diverter. The table counts \"1p\" for the left flasher and nothing for the right one; the location drawing leads each number to two places and photographed machines carry two bulbs each."
)
_PANEL = (
	" The back of a photographed insert panel carries seven flasher sockets with the orange supply of the C circuits, each with its own black driver wire, where the manual counts only the one of 08C. The interboard signal list (PDF 110 of the schematics book) leads 02C, 03C, 04C, 06C, 07C and 08C to the panel, so they are most likely second bulbs of those circuits; "
	"the tracers on the wires are not legible, so they are not assigned or counted here."
)
_DROP = "One pulse raises the {count} targets of the bank ({switches}). In the gameplay run it fired {when} after the last target fell. With both banks held down from power-up and the balls at home it did not fire."
SOLENOID_NOTES = {
	1: "In the gameplay run the ROM fired it 0.8 s after the ball closed the outhole switch (10); with 10 held from power-up it repeated about every 1.4 s.",
	2: "It feeds the ball on 11 from the trough to the shooter lane. In the gameplay run it fired as the game started and again 2 s later, while 11 was still closed and 41 open.",
	3: _DROP.format(count="three", switches="H-O-T, 17 to 19", when="1 s"), 4: _DROP.format(count="four", switches="S-H-O-T, 20 to 23", when="1 s the first time and 3 s the second time, when the whole rack was sunk,"),
	5: "In the gameplay run it fired 2.9 s after the ball closed 34 for the skill shot and 6.6 s after it for the trick shot.",
	6: (
		"The diverter C-13430 (PDF 69 of the schematics book) is a flip mechanism with one coil: each pulse turns a flat cam and throws the gate to its other side, and the roller switch 33 reports the cam. The ROM closes the gate when only the 8 ball (or the 8 and the 9) is left on the rack, which a half bank shot sinks, and opens it after the trick shot, "
		"and repeats the pulse about every 1.75 s until 33 has changed."
	),
	7: "The knocker assembly (B-10686-1) is in the backbox.",
	8: "It throws the ball out of the saucer under the talking shark and back down the HOT SHOT ALLEY. In the gameplay run it fired 3.7 s after the ball closed 31.",
	9: _BACK.format(side="left"), 10: _GI.format(what="of the playfield") + "The manual prints no bulb count; bare boards, their undersides and assembled machines show 26 bulbs, four of them in the rear wood strip and three in the jet bumpers.",
	11: _GI.format(what="behind the backglass") + "The relay board sits on the insert panel.",
	12: "The table's note 5 puts it on the Aux Power Driver Board in the backbox.",
	13: (
		"It moves the jaw of the plastic shark over the shark eject hole: a small coil on the gate and coil mounting B-12847 pulls an actuator wire (PDF 69 of the schematics book). The ROM pulses it in short, uneven strokes while the game speaks. "
		"The table prints 5J2-4 for its board pin and for the unused 14 as well; the solenoid diagram (PDF 107) prints 5J2-3 for 14."
	),
	15: _BACK.format(side="right"),
	16: (
		"The manual contradicts itself: both copies of the Solenoid Table give the circuit the function \"Backglass Tiger\" and a #89 bulb, the Solenoids list and the solenoid diagram print \"Not Used\". All five ROM sets call it BACK GLASS TIGER and the gameplay run drove it, once for the skill shot and "
		"once with each chalk target. The back of a photographed insert panel carries one large flasher socket with the red supply of the controlled solenoids, and the other two controlled flashers (9 and 15) have their bulbs on the playfield. It is therefore recorded as fitted."
	),
	17: _JET, 19: _JET, 21: _JET, 18: "The slingshot's coil.", 20: "The slingshot's coil.",
	25: "A bulb under the plastic behind the captive ball.", 26: "A bulb beside the shark eject hole that lights the talking shark.", 27: "A bulb in the plastic behind the S-H-O-T bank. In the gameplay run each of its targets pulsed it.",
	28: "A bulb in the plastic behind the H-O-T bank. In the gameplay run each of its targets pulsed it.", 29: "A bulb beside the chalk targets. In the gameplay run each of them pulsed it.",
	30: "A bulb in a hole beside the right flipper, under the SELECT plastic.", 31: "A bulb in a hole beside the left flipper, under the SELECT plastic.",
	32: "The manual gives it a bulb in the backbox (\"1b\"), of type #89 in the table and #906 in the list. In the gameplay run it blinked during the jackpot countdown." + _PANEL,
}
SOLENOID_SCRIPT = {
	1: "SolCallback(1) = \"bsTrough.SolIn\" (line 269)", 2: "SolCallback(2) = \"bsTrough.SolOut\" (line 270)", 3: "SolCallback(3) = \"dtHOT.SolDropUp\" (line 271)", 4: "SolCallback(4) = \"dtSHOT.SolDropUp\" (line 272)",
	5: "SolCallback(5) = \"bsTopEject.SolOut\" (line 273)", 6: "SolCallback(6) = \"SolDivert\", which swaps the diverter's wall and switch 33 with each pulse (lines 274 and 296-306)", 7: "SolCallback(7) plays the knocker (line 275)",
	8: "SolCallback(8) = \"bsSharkEject.SolOut\" (line 276)", 10: "SolCallback(10) = \"SolGi\", which puts the illumination out while the output is on (lines 277 and 316-322)",
	13: "SolCallback(13) = \"SharkMouth\", which moves the shark's teeth (lines 278 and 308-314)", 9: "SolCallback(9) lights flasher 100 (lines 283-292)", 15: "SolCallback(15) lights flasher 115 (lines 283-292)",
	**{address: f"SolCallback({address}) lights flasher {address + 100} (lines 283-292)" for address in range(25, 33)},
}

# ---------------------------------------------------------------- displays, aliases, drivers

DISPLAYS = (
	(0, 0, "upper", "Upper sixteen-character alphanumeric display", 16),
	(1, 20, "lower", "Lower sixteen-character alphanumeric display", 16),
)
LEGACY_ALIASES: dict[str, dict[int, tuple[str, ...]]] = {"switch": {}, "solenoid": {}, "lamp": {}}
_TESTED = "Its Coil Test, Single Lamps and Switch Levels tests name every address like the LA-7 ROM's (runtime evidence)."
DRIVERS = {
	"pool_l7": "American LA-7 game ROMs: pool_u26.l7 and pool_u27.l7. Every mechanism run was made on this ROM, which the retained script runs too.",
	"pool_l6": "American LA-6 game ROMs, with the same sound ROMs. " + _TESTED, "pool_l5": "American LA-5 game ROMs, with the same sound ROMs. " + _TESTED, "pool_le2": "European LE-2 game ROMs, with the same sound ROMs. " + _TESTED,
	"pool_p7": "Prototype PA-7 game ROMs, with the same sound ROMs. " + _TESTED,
	"pool_l7c": "A 2019 competition modification of the LA-7 game ROMs, for the same machine. No archive of it was available, so it was not run.",
}

# ---------------------------------------------------------------- mechanisms

_R = (MANUAL, RUNTIME_SOURCE, CORE)
_RS = (*_R, SCRIPT)
_RO = (*_RS, OPERATIONS)
MECHANISMS = (
	{"id": "trough", "label": "Outhole, two-ball trough and shooter lane feeder", "kind": "kicker", "actuators": [1, 2], "sensors": [10, 11, 12, 41], "assembly": "B-8039-2 and C-9638", "refs": _RO, "behavior": (
		"The trough holds two balls, and the game plays one: the second is a spare. A drained ball closes the outhole switch (10); the Outhole Kicker (1) throws it into the trough, where the balls lie on 11 (right, next to be served) and 12 (left). The Ball Shooter Lane Feeder (2) puts the ball on 11 into "
		"the shooter lane, where it rests on 41 until it is plunged, and the ball on 12 rolls down to 11. While 41 stays open after the start the ROM fires the feeder again after 2 s. At power-up with a ball missing from the trough the ROM fires 6, 3, 4, 1, 5 and 8 once each, about 2.2 to 3.3 s after the start, to "
		"free it; with no ball in the trough it fires 2 first."
	)},
	{"id": "game-select", "label": "Choice between 8 ball and 9 ball, and the skill shot", "kind": "other", "actuators": [], "sensors": [44, 57, 58, 32, 34], "refs": _RO, "behavior": (
		"While the ball waits in the shooter lane a flipper button switches between 8 ball and 9 ball, which lamps 38 and 39 in the backbox and the display show. The plunged ball climbs the lane at the right edge, and the rollover 44 locks the choice. The strength of the plunge decides the break shot: signs at the rear read "
		"SINK 1 BALL for the left arm of the ramp, SINK 2 BALLS for its middle and SINK 3 BALLS for the top eject hole. In the gameplay run 34 as the first switch showed \"YOU SANK 3 BALLS\" and in the nine-ball run 32 showed \"YOU SANK 1 BALL\"."
	)},
	{"id": "ramp-diverter", "label": "U-shaped bank ramp with its diverter", "kind": "other", "actuators": [6], "sensors": [33, 24, 32, 42, 43], "assembly": "D-13242, C-13430, C-13428 and C-13429", "refs": _RS, "behavior": (
		"One plastic ramp joins two entrances, left (32) and right (24), across the rear of the playfield, and the diverter gate stands at its rear middle. With the gate open (33 reads 0) the ball runs all the way round and leaves through the other entrance: a full bank shot, two entry switches in turn. "
		"With the gate closed (33 reads 1) it stops in the middle and falls onto the wire ramp of its own side, over 43 to the left or 42 to the right return lane: a half bank shot. The coil (6) works a flip mechanism, so each pulse changes the gate's side; the ROM pulses it until 33 agrees. "
		"In both runs it closed the gate when only the 8 ball (in 9 ball the 8 and the 9) was left on the rack, which the half bank shots then sank, and opened it after the trick shot was made. It did not move the gate at power-up with 33 closed and both balls at home."
	)},
	{"id": "top-eject", "label": "Left lane and top eject hole (extra ball and trick shot)", "kind": "kicker", "actuators": [5], "sensors": [34], "refs": _RO, "behavior": (
		"The lane at the left edge leads round the rear to the saucer at the rear right (34); a full plunge reaches it as well. It pays what the lane's two inserts show: lit Extra Ball (36) lights the extra ball lanes, lit Trick Shot (37) is worth up to 3 million. The ROM holds the ball while it pays and "
		"then fires the kicker (5)."
	)},
	{"id": "shark-eject", "label": "Hot Shot Alley, shark eject hole and talking shark", "kind": "kicker", "actuators": [8, 13], "sensors": [31], "assembly": "B-13466 (shark)", "refs": _RO, "behavior": (
		"The alley right of the bumpers leads past the three shark inserts (48, 47, 46, from the front: 250K, 500K and 750K) and the Jackpot insert (45) to the saucer 31 at its rear end; the kicker 8 throws the ball back down. Above it stands a plastic shark whose jaw the coil 13 moves while the game speaks. "
		"Beating the three sharks, by the C-U-E lanes, the chalk targets and the drop target balls of the rack, lights the alley for the jackpot."
	)},
	{"id": "captive-ball", "label": "Captive ball and cue stick", "kind": "other", "actuators": [], "sensors": [38], "refs": _RO, "behavior": (
		"A ball in a short alley at the rear left, in line with the cue stick drawn on the playfield. A ball that hits it throws it against the target 38, which pays the lit value of the cue stick, 30K to 1 million (lamps 2 to 9). The drop target banks raise the value, and the chalk insert (1) doubles it."
	)},
	{"id": "drop-targets", "label": "H-O-T and S-H-O-T drop target banks", "kind": "drop_target_bank", "actuators": [3, 4], "sensors": list(range(17, 24)), "assembly": "C-13205-1 and C-12944", "refs": _RO, "behavior": (
		"The left bank has three targets (17-19, H at the front, reset 3), the one before the center bumper four (20-23, S at the left, reset 4). Each has an opto board whose output reads 1 while the target is down. A target sinks a ball of the rack, and a complete bank advances the cue stick value. "
		"Once all targets of a bank read 1 the ROM raises it with one pulse, 1 s later in the gameplay run. A bank that is down at power-up, with both balls at home, stays down until a game starts."
	)},
	{"id": "chalk-targets", "label": "Three chalk standup targets", "kind": "other", "actuators": [], "sensors": [25, 26, 27], "assembly": "B-11696-2", "refs": _R, "behavior": (
		"Three standup targets at the right edge with a green chalk insert before each (25-27). In the gameplay run all three defeated the Hammerhead Shark, which lit the Jackpot insert (45) and the chalk of the captive ball (1)."
	)},
	{"id": "top-lanes", "label": "C-U-E top lanes", "kind": "other", "actuators": [], "sensors": [28, 29, 30], "refs": _RO, "behavior": (
		"Three lanes over the bumpers, with their inserts behind them (28-30). All three lit defeat the Tiger Shark, advance the bonus multiplier (41-44) and light the extra ball at the left lane (36). The flipper buttons change the lit lanes."
	)},
	{"id": "rack", "label": "The rack of fifteen balls", "kind": "other", "actuators": [], "sensors": [], "assembly": "C-13414", "refs": _RO, "behavior": (
		"Fifteen numbered inserts in a triangle. Each drop target sinks the next ball. In 8 ball that are 1 to 7 and then 9 to 15, in 9 ball 1 to 7. With them the Great Whitey is beaten, the bank shot and 8 ball inserts (24, 31, 34, 35) blink and the diverter closes: a half bank shot sinks the 8, and in 9 ball a second one the 9, while 32 and 33 blink. Then the trick shot (37) is lit at the left lane, and the top eject hole pays it and starts a new rack. Seen from the player, the rear row reads 11, 12, 8, 15, 14 from the left: public lamp 62 lights the ball 15 and 63 the ball 14, "
		"the reverse of what the manual prints."
	)},
	{"id": "jet-bumpers", "label": "Three jet bumpers", "kind": "other", "actuators": [17, 19, 21], "sensors": [35, 36, 37], "refs": _R, "behavior": (
		"Left (17, switch 36), Right (19, switch 35) and Center (21, switch 37) jet bumpers, special solenoids 1, 3 and 5 with AE-23-800 coils. The driver maps no special-solenoid switch, so in PinMAME the ROM fires each coil after reading its switch; the gameplay run showed each pair. The lamps in them belong to the general "
		"illumination. A miniature pool table stands over them, lit by the billiard lamp (40) on an arm from the right bumper's cap."
	)},
	{"id": "slingshots", "label": "Left and right kickers (slingshots)", "kind": "other", "actuators": [18, 20], "sensors": [39, 40], "refs": _RS, "behavior": (
		"Special solenoids 2 (18, scoring switch 39) and 4 (20, scoring switch 40), each with a second, actuating switch without a matrix address. In PinMAME the ROM fires them after reading their scoring switches."
	)},
	{"id": "flippers", "label": "Two flippers with lane change", "kind": "other", "actuators": [], "sensors": [57, 58], "refs": _RS, "behavior": (
		"Two flippers with FL11630/50VDC coils, fired from the cabinet buttons through the flipper circuits, so the manual prints no Sol. No. and PinMAME fabricates 45-48 from the buttons at public 82 and 84. A second contact of each button reports it at 57 (right) and 58 (left); core_updateSw copies them from 82 and 84. "
		"They serve the lane change and the choice of the game."
	)},
	{"id": "general-illumination", "label": "Playfield and insert G.I. relays", "kind": "other", "actuators": [10, 11], "sensors": [], "assembly": "C-11998-1", "refs": _R, "behavior": (
		"Output 10 switches the playfield G.I. and output 11 the one of the insert panel, each through its own relay; energized, they turn the lamps off. The ROM pulses them together during effects, for example when the ball passes 44."
	)},
	{"id": "ac-select", "label": "Solenoid A/C select relay", "kind": "other", "actuators": [12], "sensors": [2], "assembly": "D-12247", "refs": _R, "behavior": (
		"The relay on the Aux Power Driver Board switches the eight switched drivers between their A loads (released) and C loads (energized). Its contact is switch 2, which closes on the C side. Pinned PinMAME publishes the C loads at 25-32 and copies the relay's state to switch 2."
	)},
	{"id": "knocker", "label": "Knocker", "kind": "other", "actuators": [7], "sensors": [], "assembly": "B-10686-1", "refs": _R, "behavior": "The knocker (7, AE-23-800) in the backbox sounds for a credit award."},
)

# ---------------------------------------------------------------- evidence

SPATIAL_SEED = "tools/seeds/bally/pool-sharks-1990-spatial.json"
SPATIAL_SEED_SHA256 = "893ddfdb06f853ca0f11d19594421005cf590071686a6c2c3d859a8dbfc77376"

_MANUALS = f"by-machine/{MACHINE_ID}"
_BOOK = "Bally_1990_Pool_Sharks_Schematics.pdf"
_OPERATIONS = "Bally_1990_Pool_Sharks_Manual.pdf"
RETAINED_MANUALS = {
	f"{_MANUALS}/{_BOOK}": "47fb88cf9d0f669fb245123542b690f22f12c1bf35e078641ad0a00b6d747f81",
	f"{_MANUALS}/{_OPERATIONS}": "f7b66b792b95509aec2b8bfcfb354444593abe643bbd04a3ce0cc6bf29344932",
}
_READ = "curator, read from the rendered pages"
_COPIED = "curator, copied from the pinned source"
_TABLE_NAME = "Pool Sharks (Bally 1990).vpx"
_TABLE_FOLDER = "bally/pool-sharks-1990"
_ACQUIRED = "2027-01-01T19:00:00Z"
_NONE = {"license": "NOASSERTION", "rights": "NOASSERTION"}
SOURCES = (
	{
		"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REVISION,
		"locator": "Pinned PinmameGetGames catalog records pool_l7 (root), pool_l6, pool_l5, pool_le2, pool_p7 and pool_l7c (clones of pool_l7)", "license": "BSD-3-Clause", "attribution": "PinMAME contributors",
	},
	{
		"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/tree/{REVISION}", "revision": REVISION,
		"locator": (
			"src/wpc/driver.c lines 2866-2871; src/wpc/s11games.c disp16oneline (45-47) and the Pool Sharks block (1402-1455); src/wpc/s11.c the special-solenoid loop, pia2a_r, setSSSol, updsol, pia0cb2_w, pia4a_r, the S11_MUXSW2 copy, output sizing and the pool_ output types (1058-1064); s11.h; "
			"gen.h lines 19-23; core.h; core.c core_updateSw"
		),
		"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		"excerpts": (("pinmame-contract", "driver.c 2866-2871; s11games.c 45-47 and 1402-1455; s11.c 371-372, 537-584, 611-616, 800-801, 1058-1064; s11.h 89-99 and 222-226; gen.h 19-23", _COPIED),),
	},
	{
		"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/1848/{_BOOK}", "original_filename": _BOOK, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_BOOK}"], "acquired_at": _ACQUIRED, "source_id": "ipdb.1848",
		"locator": (
			"IPDB machine 1848 (Bally Pool Sharks, model 2014; https://www.ipdb.org/machine.cgi?id=1848). The parts and schematics book, image-only scans, 112 pages cited by PDF page. 66-76 assemblies, among them 69 diverter and shark and 73-76 the drop target banks; 77-82 the lamp and switch matrices, the Solenoid "
			"Table and the Lamps, Switches and Solenoids lists with their location drawings; 83 and 84 playfield parts; 85 ramps; 86 lamp boards; 87 and 88 parts lists; 91 and 92 opto boards; 107 and 108 solenoid and power wiring diagrams; 110 interboard signals. Retained at "
			f"external:pinmame-manuals/{_MANUALS}/."
		),
		**_NONE, "attribution": "Midway Manufacturing Company; file hosted by the Internet Pinball Database",
		"excerpts": (
			("switch-matrix", "PDF page 79, Switch Matrix", _READ), ("lamp-matrix", "PDF page 77, Lamp Matrix", _READ), ("solenoid-table", "PDF page 81, Solenoid Table and its notes", _READ),
			("parts-lists", "PDF pages 78, 80 and 82, Lamps, Switches and Solenoids lists; pages 66-69, 73-76 and 85-88, assemblies, ramps and boards", _READ),
			("power-and-solenoid-diagrams", "PDF pages 91, 92, 107, 108 and 110, opto boards, solenoid and power wiring diagrams and interboard signals", _READ),
		),
	},
	{
		"id": OPERATIONS, "kind": "manual", "uri": f"https://www.ipdb.org/files/1848/{_OPERATIONS}", "original_filename": _OPERATIONS, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_OPERATIONS}"], "acquired_at": _ACQUIRED, "source_id": "ipdb.1848",
		"locator": (
			f"IPDB machine 1848. The operations manual, image-only scans, 89 pages cited by PDF page. 2 jumper chart and the Solenoid Table; 3 rules; 11 the spare ball; 40, 41 and 43 the tests' copies of the lamp matrix, the Solenoid Table and the switch matrix. Retained at external:pinmame-manuals/{_MANUALS}/."
		),
		**_NONE, "attribution": "Midway Manufacturing Company; file hosted by the Internet Pinball Database",
		"excerpts": (("rules", "PDF pages 2, 3 and 11, jumper chart, rules and the spare ball", _READ),),
	},
	{
		"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1848", "acquired_at": _ACQUIRED,
		"locator": "IPDB machine 1848: Pool Sharks, Bally (Midway Manufacturing Company), made from 14 March to 13 June 1990, model number 2014, 2,250 units. Read on the live page.",
		"license": "NOASSERTION", "attribution": "The Internet Pinball Database",
	},
	{
		"id": FLYER, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1848", "sha256": "646f91d2039f2c43bb6572eda88a22080fca0e9df2ea81c356f9f6cf250cb19a", "acquired_at": _ACQUIRED,
		"locator": "IPDB machine 1848, flyer picture 2: the back of the sales flyer. Retained at external:pinmame-review-artifacts/bally.pool-sharks.1990/photos/ipdb/ipdb-1848-1848f2.jpg.",
		**_NONE, "attribution": "Midway Manufacturing Company; picture hosted by the Internet Pinball Database", "excerpts": (("flyer", "The text of the flyer's back side", "curator, read from the picture"),),
	},
	{
		"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games']['pool_l7']['evidence']}", "revision": REVISION,
		"locator": (
			"Compact evidence recomputed by tools/system11_service_evidence.py from 15 LibPinMAME harness runs of pool_l7, each in a new state directory: the Coil Test, Single Lamps and Switch Levels tests, a scripted 8 ball game, a scripted 9 ball game and nine power-up probes, on a battery memory that one more run "
			"initialized. Raw runs under external:pinmame-review-artifacts/bally.pool-sharks.1990/harness; every cited display frame is pinned in tools/seeds/bally/pool-sharks-1990-display-frames.json."
		),
		"license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	},
	*({
		"id": f"runtime.pool-sharks.{name}-service-tests", "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games'][f'pool_{name}']['evidence']}", "revision": REVISION,
		"locator": f"The Coil Test, Single Lamps and Switch Levels runs of pool_{name}, retained beside the LA-7 runs.", "license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	} for name in ("l6", "l5", "le2", "p7")),
	{
		"id": SCRIPT, "kind": "vpx_script", "known_working": True, "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/extracted/script.vbs", "original_filename": "script.vbs", "sha256": "abd5f8b9e3ef2e1978fcb3ab7ccbe817265b05a1851ce7b92c1c996e2ce526e6",
		"locator": (
			"The embedded script (711 lines) of the retained table: cGameName \"pool_l7\" (line 17), LoadVPM \"01550000\", \"S11.vbs\", 3.26 (line 44), the ball stacks, drop targets and captive ball (77-122), the keys (145-149), the switch handlers (165-263), the solenoid callbacks (269-292), the diverter, the shark "
			"and the G.I. (296-334), the flippers (340-341) and the lamp assignments (382-486). Runtime authority for the bindings in the excerpt."
		),
		**_NONE, "attribution": "JPSalas and the authors named in the script's comments", "excerpts": (("script-contract", "The lines named in the source's locator, with omissions marked", "curator, from the embedded script"),),
	},
	{
		"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/source/{quote(_TABLE_NAME)}", "original_filename": _TABLE_NAME,
		"sha256": "0a25c6336e59a3586e42e91cbcb2afb096be8da7adc92edbb4781671797d6b46", "acquired_at": _ACQUIRED,
		"locator": "Retained copy of version 1.0.1 of the table, which runs the LA-7 ROM; playfield bounds 952 by 2150 units. Its playfield picture is redrawn artwork with every hole, slot and insert. Geometry authority for the objects that a measurement or a callout confirms.",
		**_NONE, "attribution": "JPSalas",
	},
	{
		"id": EXTRACTION, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/extracted", "sha256": "d7a250c9ea9f46c679ac23878b18721c6cbb472bd2491cde4b6b4547e548f4a0", "acquired_at": _ACQUIRED,
		"locator": "Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under extracted/: 1,259 files, 20,990,940 bytes, produced with vpxtool (tools/build_external_evidence_manifest.py, game pool_l7).",
		"license": "NOASSERTION", "attribution": "vpxtool extraction",
	},
	{
		"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/pool-sharks", "sha256": "75eb3dcac7d738e04a6a7fc5f7e10eae03a15e27255a29c741f6b63cf9a17027", "acquired_at": "2027-01-01T20:00:00Z",
		"locator": (
			"188 pictures: owners' photographs from Pinside posts, galleries and classified ads and from IPDB machine 1848. Among them both sides of bare playfields, the wired undersides of three machines, a strip-down series of the rear, the back of an insert panel (ad 226292) and assembled machines seen at an angle. "
			"Retained under external:pinmame-review-artifacts/bally.pool-sharks.1990/photos/; pinside/pinside-urls.json and pinside-urls-2.json give each picture's address, and the digest here is that of the manifest of photos/. The readings lie beside it in placement-reads/."
		),
		**_NONE, "attribution": "Pinside members and IPDB contributors; each post, ad or image number is in the file's name",
		"excerpts": (("placement-method", "The photo register, the callout check, the cameras and the exchanged lamps 62 and 63", "curator, summarizing the spatial seed"),),
	},
)
EXCLUDED_OBJECTS = [
	"Light.li62 and Light.li63: the table lights the two inserts the other way round, as the manual prints them; each public lamp is recorded at the insert that the ROM and the lamp board give it",
	"Trigger.sw44: the slot is 0.05 nearer to the rear on two photographed playfields, so the measured slot is recorded",
	"Flashers f9, f9a, f9b and f15 to f32 and their companions: light effects; each flasher is recorded at its socket",
]
# excerpt name: SHA-256 of evidence/excerpts/bally.pool-sharks.1990/<name>.md
EXCERPTS: dict[str, str] = {
	"flyer": "2ee931734f1b3faf24173f118789be159d08ce68fcefc52a94d2f66d114a3535",
	"lamp-matrix": "09574e21a3c703aaa93b0e7f96995cf874ff6acc4df7753cd561349032e1ed62",
	"parts-lists": "8f8deb73e4aa4271c2a02be6654ff9b60345273370f340dcb2ea2e8169454005",
	"pinmame-contract": "54953dda57956ebcc9b64d476fa92bc041acd5f6f335c019102cbf3a36846667",
	"placement-method": "b59c85c7cab8b8ace7559eae580da25c19a8717c5ea04c66a2fc0a328090f437",
	"power-and-solenoid-diagrams": "be2e270f6d1d76c84b0700debe81b1ccfe97f956edc41b72d53f85273b0fc2b6",
	"rules": "6c384b7ac762d9941ef2d945eb4c924cc97131d4f7adec605e135de9081d8323",
	"script-contract": "cbacbed53095fb919cb18af056da10b50951205de4a74f035f21bcdfbdfd75c2",
	"solenoid-table": "500236c512a0ad0aabe35a78f7c3d030f8efb12d7f0f51a79c4952a09405eb94",
	"switch-matrix": "3495bf6911ccb2c4458a774b4b80b527d9bd39cf6602908a16415e7a60e16a72",
}
