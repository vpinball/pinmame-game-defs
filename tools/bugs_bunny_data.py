"""Deterministic curation data of Bally Bugs Bunny's Birthday Ball (1990, System 11C, model 20009).

The tables are transcriptions of the manual that the excerpts under ``evidence/excerpts/bally.bugs-bunny-s-birthday-ball.1990/`` quote
in full, and ``ROM_*`` are the names the L-2 ROM displays in its own service tests, where the runtime evidence checks each of them.
``system11_record`` builds the definition from this module, ``system11_spatial`` the positions and
``system11_service_evidence`` the runtime evidence.

The game is ``INITGAME(bbnny,GEN_S11C,disp16oneline,12,FLIP_SWNO(58,57),S11_LOWALPHA|S11_DISPINV,S11_MUXSW2)``: the A/C select relay is
solenoid 12, its state is copied into switch 2, and the cabinet flipper buttons into the lane-change switches 58 and 57.
"""

from __future__ import annotations

from urllib.parse import quote

SLUG = "bugs-bunny-s-birthday-ball"
MACHINE_ID = "bally.bugs-bunny-s-birthday-ball.1990"
MACHINE = {"name": "Bugs Bunny's Birthday Ball", "manufacturer": "Bally", "year": 1990, "model_number": "20009", "ipdb_id": 396, "opdb_id": "GRozL-MDb46"}
GAME = "bbnny_l2"
HARDWARE_GENERATION = "0x400"
CPU_BOARD = "System 11C CPU board (D-11883-20009)"
AUX_BOARD = "D-12247 Aux Power Driver Board"
KNOWLEDGE = "knowledge/bally/bugs-bunny-s-birthday-ball-1990.md"
FLIP_SWNO = (58, 57)
FLIP_SWNO_TEXT = "FLIP_SWNO(58,57)"
MUXSW2 = True

REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG = f"pinmame.catalog.{REVISION[:12]}"
CORE = f"pinmame.core.{REVISION[:12]}"
MANUAL = "manual.bally.bugs-bunny-s-birthday-ball.1990"
OPERATOR = "manual.bally.bugs-bunny-s-birthday-ball.1990.operator"
IPDB = "ipdb.396"
FLYER = "flyer.bally.bugs-bunny-s-birthday-ball"
RUNTIME_SOURCE = "runtime.bugs-bunny.l2-service-and-mechanisms"
SCRIPT = "vpx-script.bugs-bunny.vr-2-9b"
TABLE = "vpx-table.bugs-bunny.vr-2-9b"
EXTRACTION = "vpx-extraction.bugs-bunny.vr-2-9b"
PHOTOS = "photographs.bugs-bunny.owners"

ROM_ARCHIVE_SHA256 = {
	"bbnny_l2": "84a06079e8746aa10424326748dbee7df60ecff84a59f015ad786fadfb124b26",
	"bbnny_lu": "bb9374438cbd87b4f2fc80dcba6e58ea56eea95163f0db6787a10b9edb994778",
}

# ---------------------------------------------------------------- what the ROM displays

_VACANT = (2, 9, 13, 43, 59, 63, 64)
ROM_SWITCH_NAMES = {
	**dict.fromkeys(_VACANT, "NOT USED"), 1: "PLUMB TILT", 3: "CREDIT BUTTON", 4: "RIGHT COIN SW.", 5: "CENTER COIN SW.", 6: "LEFT COIN SW.", 7: "SLAM TILT", 8: "HI. SCORE RESET", 10: "OUTHOLE",
	11: "TROUGH 1 RIGHT", 12: "TROUGH 2 LEFT", 14: "SHOOTER LANE", 15: "LEFT RAMP", 16: "EJECT HOLE", 17: "SKILL STAND UP", 18: "TOP LAUNCH", 19: "DROP STAND UP", 20: "RITE DROP LEFT", 21: "RITE DROP MID.",
	22: "RITE DROP RIGHT", 23: "RIGHT SPINNER", 24: "STAND UP BY L", 25: "LETTER - L", 26: "LETTER - O", 27: "LETTER - O", 28: "LETTER - N", 29: "LETTER - E", 30: "LETTER - Y", 31: "LETTER - T", 32: "LETTER - U",
	33: "LETTER - N", 34: "LETTER - E", 35: "LETTER - S", 36: "TOP LANE LEFT", 37: "TOP LANE MIDDLE", 38: "TOP LANE RIGHT", 39: "CAPTIVE BALL TOP", 40: "CAPTIVE BALL BOT", 41: "ENTER TAZZ", 42: "MADE TAZZ RAMP",
	44: "MINI LEFT TOP", 45: "MINI LEFT BOT.", 46: "RIGHT OUTLANE", 47: "LEFT RETURN", 48: "RIGHT RETURN", 49: "TOP SLING", 50: "TOP RIGHT 10PT", 51: "LEFT OUTLANE", 52: "LEFT JET", 53: "RIGHT JET", 54: "BOTTOM JET",
	55: "LEFT SLING", 56: "RIGHT SLING", 57: "RIGHT FLIPPER", 58: "LEFT FLIPPER", 60: "LEFT BANK RIGHT", 61: "LEFT BANK MIDDLE", 62: "LEFT BANK LEFT",
}
ROM_LAMP_NAMES = {
	1: "SHOOT AGAIN", 2: "JET LEFT", 3: "JET RIGHT", 4: "JET BOTTOM", 5: "SKILL SHOT 10K", 6: "SKILL SHOT 50K", 7: "SKILL SHOT 100K", 8: "SKILL SHOT 500K", 9: "SHOP SPREE 50K", 10: "SHOP SPREE 100K",
	11: "SHOP SPREE 250K", 12: "SHOP SPREE 500K", 13: "SHOP SPREE EXB", 14: "TOP LANE LEFT", 15: "TOP LANE MIDDLE", 16: "TOP LANE RIGHT", 17: "SUP BANK LEFT", 18: "SUP BANK MIDDLE", 19: "SUP BANK RIGHT",
	20: "RIGHT DROP LEFT", 21: "RIGHT DROP MID.", 22: "RIGHT DROP RIGHT", 23: "RIGHT SPINNER", 24: "KICK BACK", 25: "LETTER - T", 26: "LETTER - U", 27: "LETTER - N", 28: "LETTER - E", 29: "LETTER - S", 30: "LETTER - L",
	31: "LETTER - O", 32: "LETTER - O", 33: "LETTER - N", 34: "LETTER - E", 35: "LETTER - Y", 36: "PORKY PIG", 37: "LEFT OUT LANE", 38: "MIDDLE OUT LANE", 39: "LEFT RET LANE", 40: "RIGHT RET LANE", 41: "HONEY BUNNY",
	42: "SLYVESTER", **{number: f"CANDLE {number - 40}" for number in range(43, 52)}, 52: "DAFFY DUCK", 53: "LEFT TOP", 54: "LEFT BOTTOM", **{number: f"B.G. CANDLE{number - 54}" for number in range(55, 59)},
	**{number: f"B.G. PLAYER {number - 58}" for number in range(59, 63)}, 63: "CAPTIVE BALL", 64: "BIRTHDAY CAKE",
}
# step: (A side, C side); the C name belongs to the public address step + 24
ROM_COIL_NAMES = {
	1: ("OUTHOLE", "FLSH- LEFT RAMP"), 2: ("TROUGH", "FLSH- SUP BY L"), 3: ("NOT USED", "FLSH- 50 MILLION"), 4: ("NOT USED", "FLSH- TAZZ RAMP"), 5: ("EJECT", "FLSH- SUP BY DT"), 6: ("RIGHT DT BANK", "FLSH- BUGS FACE"),
	7: ("KNOCKER", "FLSH- TOP LEFT"), 8: ("NOT USED", "FLSH- B.P. RIGHT"), 9: ("LOONEY",), 10: ("PLAYFIELD G.I.",), 11: ("BACKBOX G.I.",), 12: ("A/C SELECT",), 13: ("BALL LAUNCHER",), 14: ("LEF. OUTLN KICKER",),
	15: ("TOP SLING",), 16: ("TUNES",), 17: ("LEFT JET",), 18: ("LEFT SLING",), 19: ("RIGHT JET",), 20: ("RIGHT SLING",), 21: ("BOTTOM JET",), 22: ("NOT USED",),
}
FLIPPER_COLUMN = {82: 57, 84: 58}
SPECIAL_RESPONSES = {52: 17, 53: 19, 54: 21, 55: 18, 56: 20}
ATTRACT_OUTPUTS = ()

_SERVICE = ("coil-test", "single-lamps", "switch-levels", "gameplay")
RUNTIME = {
	"folder": "bally.bugs-bunny-s-birthday-ball.1990/harness", "game": GAME, "prefix": "bbnny", "init": "nvram-init", "display_rows": 2,
	"frames": "tools/seeds/bally/bugs-bunny-s-birthday-ball-1990-display-frames.json", "manifest_sha256": "2651cc918a1c6da13a5c0c70e74d0c8493dbc1e2900dff225a478021a45fd742",
	"games": {
		"bbnny_l2": {"init": "init-l2", "evidence": "evidence/runtime/system-11/bugs-bunny-l2-service-and-mechanisms.json", "runs": (
			*(f"{name}-l2" for name in _SERVICE), "mini-bank-l2", "boot-baseline-l2", "boot-rest-l2", "boot-outhole-l2", "boot-shooter-l2", "boot-eject-l2", "boot-top-launch-l2", "boot-drops-down-l2",
		)},
		"bbnny_lu": {"init": "init-lu", "evidence": "evidence/runtime/system-11/bugs-bunny-lu-service-tests.json", "runs": tuple(f"{name}-lu" for name in _SERVICE)},
	},
}

# ---------------------------------------------------------------- Switch-Matrix Table (PDF 96) and Switches list (PDF 97)

SWITCH_MATRIX = {
	**dict.fromkeys(_VACANT, ""), 1: "Plumb Bob Tilt", 3: "Game Start", 4: "Right Coin Chute", 5: "Center Coin Chute", 6: "Left Coin Chute", 7: "Slam Tilt", 8: "High Score Reset", 10: "Outhole", 11: "Ball Trough #1 (right)",
	12: "Ball Trough #2 (left)", 14: "Shooter Lane", 15: "L Ramp", 16: "Eject Hole", 17: "Standup (Skill)", 18: "Top Launch", 19: "Standup (by Dr Tgt)", 20: "Right (R 3-Bk Dr Tgt)", 21: "Middle (R 3-Bk Dr Tgt)",
	22: "Left (R 3-Bk Dr Tgt)", 23: "Spinner", 24: "Standup (by \"L\")", 25: "L (in LOONEY)", 26: "O (in LOONEY)", 27: "O (in LOONEY)", 28: "N (in LOONEY)", 29: "E (in LOONEY)", 30: "Y (in LOONEY)", 31: "T (in TUNES)",
	32: "U (in TUNES)", 33: "N (in TUNES)", 34: "E (in TUNES)", 35: "S (in TUNES)", 36: "Top Lane Left", 37: "Top Lane Middle", 38: "Top Lane Right", 39: "Cptv Ball Top", 40: "Cptv Ball Bottom", 41: "Tazz Ramp Entry",
	42: "Tazz Ramp Score", 44: "Top (Mini Left)", 45: "Bottom (Mini Left)", 46: "Right Outlane", 47: "L Return Lane", 48: "R Return Lane", 49: "Top Sling", 50: "Top Right 10 pt", 51: "Left Outlane", 52: "Left Jet Bumper",
	53: "Right Jet Bumper", 54: "Lower Jet Bumper", 55: "BL Kicker (\"sling\")", 56: "BR Kicker (\"sling\")", 57: "Lane Change (R Flipper)", 58: "Lane Change (L Flipper)", 60: "Right (L 3-Bk Dr Tgt)", 61: "Middle (L 3-Bk Dr Tgt)",
	62: "Left (L 3-Bk Dr Tgt)",
}
UNUSED_SWITCHES = frozenset(_VACANT)
_LANE = "5647-12773-19"
SWITCH_LIST = {
	**{number: ("Not Used", "") for number in UNUSED_SWITCHES}, 1: ("(See Fig. 2, Sect. 1)", "Plum Bob Tilt"), 3: ("SW-1A-126", "Game Start"), 4: ("27-1092", "Right Coin Chute (USA)"), 5: ("", "Center Coin Chute"),
	6: ("27-1092", "Left Coin Chute (USA)"), 7: ("27-1066", "Slam Tilt"), 8: ("27-1008", "High Score Reset*"), 10: ("5647-12133-12", "Outhole"), 11: ("5647-09957-00", "Ball Trough #1 (Right)"),
	12: ("5647-09957-00", "Ball Trough #2 (Left)"), 14: ("5647-12073-04", "Shooter Lane"), 15: ("A-13487", "Left Ramp"), 16: ("A-9381-R", "Eject Hole"), 17: ("A-14229-9", "Standup (Skill)"), 18: ("A-9465-L", "Top Launch"),
	19: ("A-14229-13", "Standup (by Drop Target)"), 20: ("p/o C-11223-1", "Right (Rt. Bank Drop Target)"), 21: ("p/o C-11223-1", "Middle (Rt. Bank Drop Target)"), 22: ("p/o C-11223-1", "Left (Rt. Bank Drop Target)"),
	23: ("A-12010", "Spinner"), 24: ("A-14229-13", "Stanup (by \"L\")"), 25: ("B-11742-5", "L (in Tunes), White"), 26: ("A-14227-6", "O (in Tunes), Yellow"), 27: ("A-14227-15", "O (in Tunes), Orange"),
	28: ("A-14228-4", "N (in Tunes), Red"), 29: ("A-14228-2", "E (in Tunes), Green"), 30: ("A-14228-1", "Y (in Tunes), Blue"), 31: ("A-14227-2", "T (in Tunes), Green"), 32: ("A-14227-4", "U (in Tunes), Red"),
	33: ("A-14227-15", "N (in Tunes), Orange"), 34: ("A-14227-6", "E (in Tunes), Yellow"), 35: ("B-11742-5", "S (in Tunes), White"), 36: ("A-12687", "Top Lane Left"), 37: ("A-12687", "Top Lane Middle"), 38: ("A-12687", "Top Lane Right"),
	39: ("A-12687", "Captive Ball Top"), 40: ("A-12688-1", "Captive Ball Bottom"), 41: ("A-14158", "Tazz Ramp Entry"), 42: ("5647-12073-21", "Tazz Ramp Score"), 44: ("A-14227-2", "Top (Mini Left)"), 45: ("A-14227-2", "Bottom (Mini Left)"),
	46: (_LANE, "Right Outlane"), 47: (_LANE, "Left Return Lane"), 48: (_LANE, "Right Return Lane"), 49: ("", "Top Sling"), 50: ("B-4834-K", "Top Right 10Pt."), 51: (_LANE, "Left Outlane"), 52: ("B-13267", "Left Jet Bumper"),
	53: ("B-13267", "Right Jet Bumper"), 54: ("B-13267", "Lower Jet Bumper"), 55: ("", "B. L. Kicker (Sling)***"), 56: ("", "B. R. Kicker (Sling)***"), 57: ("", "Lane Change (R. Flipper)**"), 58: ("", "Lane Change (L. Flipper)**"),
	60: ("B-11742-9", "Right (Standup Target)"), 61: ("B-11742-9", "Middle (Standup Target)"), 62: ("B-11742-9", "Left (Standup Target)"),
}
OPTIONAL_SWITCHES = frozenset({5})
SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 3: "Game Start Button", 4: "Right Coin Chute", 5: "Center Coin Chute", 6: "Left Coin Chute", 7: "Slam Tilt", 8: "High Score Reset", 10: "Outhole", 11: "Ball Trough 1 (Right)", 12: "Ball Trough 2 (Left)",
	14: "Shooter Lane", 15: "Left Ramp", 16: "Eject Hole", 17: "Skill Shot Standup Target", 18: "Top Launch", 19: "Standup Target by the Drop Targets", 20: "Right Bank Drop Target (Left)", 21: "Right Bank Drop Target (Middle)",
	22: "Right Bank Drop Target (Right)", 23: "Spinner", 24: "Standup Target by the L", 25: "L Target (of LOONEY)", 26: "First O Target (of LOONEY)", 27: "Second O Target (of LOONEY)", 28: "N Target (of LOONEY)",
	29: "E Target (of LOONEY)", 30: "Y Target (of LOONEY)", 31: "T Target (of TUNES)", 32: "U Target (of TUNES)", 33: "N Target (of TUNES)", 34: "E Target (of TUNES)", 35: "S Target (of TUNES)", 36: "Top Lane Left (P)",
	37: "Top Lane Middle (O)", 38: "Top Lane Right (P)", 39: "Captive Ball Top", 40: "Captive Ball Bottom", 41: "Tazz Ramp Entry", 42: "Tazz Ramp Score", 44: "Mini Playfield Left Target (Top)", 45: "Mini Playfield Left Target (Bottom)",
	46: "Middle Lane Drain", 47: "Left Return Lane", 48: "Right Return Lane", 49: "Top Kicker (Sling)", 50: "Top Right 10-Point Switch", 51: "Left Outlane", 52: "Left Jet Bumper", 53: "Right Jet Bumper", 54: "Lower Jet Bumper",
	55: "Left Kicker (Sling)", 56: "Right Kicker (Sling)", 57: "Flipper Lane Change Right", 58: "Flipper Lane Change Left", 60: "Mini Playfield Bank Target (Right)", 61: "Mini Playfield Bank Target (Middle)",
	62: "Mini Playfield Bank Target (Left)",
}
SWITCH_TYPES = {1: "tilt", 3: "button", 7: "tilt", 8: "button", 57: "opto", 58: "opto", **dict.fromkeys((20, 21, 22), "opto")}
SWITCH_ROLES = {57: "cabinet.flipper", 58: "cabinet.flipper"}
SWITCH_ELSEWHERE = {57: "cabinet_or_service", 58: "cabinet_or_service"}

_DROPS = (
	"One of the three opto switches on the C-13205 opto board of the C-11223-1 drop target bank, whose schematic (PDF 104) gives each target an output transistor: the matrix sees that transistor, not the beam. It reads 1 while the target is down."
)
_DROP_NAMES = (
	" The manual's table and list call 20 the right and 22 the left target. Its location drawing, the ROM (\"RITE DROP LEFT\" for 20, \"RITE DROP RIGHT\" for 22) and the retained table put 20 at the left and 22 at the right."
)
_LETTER = "In the gameplay run each new letter lit its lamp ({lamp})."
_BANK = (
	"One of the three reversed targets of the mini playfield, which are hit from behind by a ball coming off the upper flipper. The rows of the manual name them as drop targets; the list and the parts pages have standup targets. In the bank run only the lit one counted: {target} with lamp {lamp}."
)
_SLING = (
	"The manual's tables and the ROM (\"{rom}\") call it the bottom {name} kicker, while the location drawings (PDF 97 and 99) print {number} and its coil ({coil}) at the {side} slingshot, where the retained script pulses it too. Photographed undersides do not settle it. Each "
	"kicker answers its own switch, so the game plays the same either way as long as switch and coil stay together. The list prints no part number and footnotes the paired kicker actuating switch (A-4834-H + B-8734-1), a separate contact without a matrix address."
)
SWITCH_NOTES = {
	2: (
		"INITGAME sets S11_MUXSW2, so pinned SWITCH_UPDATE(s11) overwrites this address with the state of solenoid 12 on every update. The game has no contact here, and its ROM calls the address NOT USED: a recreation neither drives nor reads it."
	),
	5: "A domestic game ships without a centre coin mechanism (the list prints \"Not Used\" as its part number), so the input is optional.",
	8: "The list's footnote: the part number is for the entire Diagnostic Switch Assembly, which includes the High Score Reset switch.",
	10: "With 10 held from power-up (run boot-outhole-l2) the ROM kicked the outhole about every 1.95 s.",
	11: "The switch of the trough's right-hand place, where the next ball to be served lies.",
	12: "The switch of the trough's left-hand place.",
	14: "While it stayed open in the gameplay run the ROM repeated the feeder (2) about every 2.2 s.",
	15: "A gate (A-13487) on the left ramp, the Tweety Cake Slide, which the ball passes on its way from the mini playfield toward the player.",
	16: "In the gameplay run the ROM fired the eject (5) 3.59 s after this switch closed.",
	17: "The target behind the plunger lane's end at the rear left. It scores the lit skill value, lamps 5 to 8.",
	18: "In the channel at the rear of the mini playfield, under the top lanes. A ball resting here waits for the Ball Launcher. In the gameplay run the ROM switched the playfield G.I. off 1.4 s after the closure and launched with 13 2.5 s after it, with the flippers off (23 low) from 1.4 to 3.2 s.",
	19: "One of the two lower square targets of the 1 Million shot; flasher 29 beside it shows when it is the lit one.",
	20: _DROPS + _DROP_NAMES, 21: _DROPS, 22: _DROPS + _DROP_NAMES,
	23: "The left return lane (47) lights it for a time at 50K a turn. A turn also moves the lit skill value, lamps 5 to 8, as the rules sheet says.",
	24: "One of the two lower square targets of the 1 Million shot; flasher 26 beside it shows when it is the lit one.",
	**{number: _LETTER.format(lamp=lamp) for number, lamp in {25: 30, 26: 31, 27: 32, 28: 33, 29: 34, 30: 35, 31: 25, 32: 26, 33: 27, 34: 28, 35: 29}.items()},
	39: "The rear end of the captive ball's lane, on the level of the mini playfield; the upper flipper hits the ball here.",
	40: "The front end of the captive ball's lane, on the main playfield; the lower flippers hit the ball here. In the gameplay run its closure showed \"YOU'RE DESPICABLE\" and \"CAPTURED BALL 50.000\".",
	41: "At the entrance of the centre ramp. In the gameplay run each closure flashed the Tazz Ramp Flasher (28).",
	42: "Near the top of the ramp. In the gameplay run it scored the \"SHOPPING SPREE\" package, with both illuminations switched off and the back panel flashers (31 and 32) firing.",
	44: "One of the two reversed round targets at the left edge of the mini playfield; flashing (lamps 53 and 54), they light the captive ball.",
	45: "See switch 44. In the gameplay run it showed \"BIG SCORE\".",
	46: "The inner of the two drain lanes at the left. The manual calls the switch \"Right Outlane\" and its lamp (38) \"Middle Outlane\".",
	47: "It lights the spinner for a time (rules sheet).", 49: "The contact of the sling beside the right drop targets, between the jet bumpers and the spinner.",
	50: "A contact behind a rubber at the rear right that scores ten points.",
	51: "The outer lane at the left edge, over the kickback. In the gameplay run its closure fired the kickback (14) within 0.02 s.",
	55: _SLING.format(rom="LEFT SLING", name="left", number=55, coil=18, side="right"), 56: _SLING.format(rom="RIGHT SLING", name="right", number=56, coil=20, side="left"),
	57: "An optotransistor on the Backbox Interconnect Board (the list's footnote) that follows the right flipper circuit.",
	58: "An optotransistor on the Backbox Interconnect Board (the list's footnote) that follows the left flipper circuit.",
	60: _BANK.format(target=60, lamp=19), 61: _BANK.format(target=61, lamp=18), 62: _BANK.format(target=62, lamp=17),
}
SWITCH_SCRIPT = {
	1: "vpmNudge.TiltSwitch = 1 (line 389)", 10: "the drain kicker's handlers set and clear 10 (lines 649-657)", 11: "sw11_Hit and sw11_UnHit (lines 632-633)", 12: "sw12_Hit and sw12_UnHit (lines 634-635)",
	14: "sw14_Hit and sw14_UnHit (lines 850-851)", 16: "sw16_Hit and sw16_Unhit (lines 691-698)", 18: "Sw18_Hit and Sw18_UnHit (lines 801-811)", 23: "Spinner1_Spin pulses 23 (line 960)",
	49: "UpperSlingShot_Slingshot pulses 49 (line 1775)", 50: "sw50_Hit pulses 50 (line 1798)", 51: "the impulse plunger of the kickback drives 51 (.switch 51, line 792)", 52: "Bumper3_Hit pulses 52 (line 838)",
	53: "Bumper2_Hit pulses 53 (line 837)", 54: "Bumper1_Hit pulses 54 (line 836)", 55: "the right slingshot pulses 55 (line 1730)", 56: "the left slingshot pulses 56 (line 1749)",
	**{address: f"sw{address}_hit drops the target through DTbank1, which drives 20, 21 and 22 (lines 405-406 and 878-880)" for address in (20, 21, 22)},
	**{address: f"sw{address}_Hit pulses {address} (lines 853-866 and 904)" for address in (15, 17, 19, 24)},
	**{address: f"sw{address}_Hit pulses {address} (lines 915-954)" for address in (*range(25, 43), 44, 45, 46, 47, 48, 60, 61, 62)},
}
FLIPPER_KEYS = {
	"left": "The retained script passes the keys to KeyDownHandler and KeyUpHandler of S11.VBS (lines 591 and 626), which set Controller.Switch(swLLFlip) with swLLFlip = 84.",
	"right": "The retained script passes the keys to KeyDownHandler and KeyUpHandler of S11.VBS (lines 591 and 626), which set Controller.Switch(swLRFlip) with swLRFlip = 82.",
}
FLIPPER_BUTTON = "the cabinet wiring diagram prints no part number"
FLIPPER_COILS = "FL11630/50VDC"
FLIPPER_CALLBACKS = (
	"The retained script binds SolCallback(sLRFlipper), SolCallback(sLLFlipper) and, for the upper flipper, SolCallback(sURFlipper) (lines 182-184)."
)
UPPER_FLIPPER_NOTE = (
	", so nothing is published here. The game does have a third flipper, the upper left one over the mini playfield (C-13174-L-2). It hangs on the right flipper circuit (Upper Right Flipper, Blk-Yel, in the Solenoid Table), so a recreation moves it with the lower "
	"right flipper, from 45/46 or the button at 82."
)
INSERT_LETTER = "g"
DIP_NOTE = " The manual's jumper table (PDF 2) prints W7 among the jumpers fitted for this game: \"W1, 2, 4, 5, 7, 11, 14, 16\"."
GAME_ON_NOTE = "In the gameplay run it rose 0.11 s after the Game Start Button, fell while a ball waited at Top Launch (18) and fell at the third plumb-bob closure (1)."

# ---------------------------------------------------------------- Lamp-Matrix Table (PDF 94) and Lamps list (PDF 95)

LAMP_MATRIX = {
	1: "Shoot Again", 2: "Left Jet Bumper", 3: "Right Jet Bumper", 4: "Bottom Jet Bumper", 5: "10K Skill Shot", 6: "50K Skill Shot", 7: "100K Skill Shot", 8: "500K Skill Shot", 9: "Shopping Spree (50K)", 10: "Shopping Spree (100K)",
	11: "Shopping Spree (200K)", 12: "Shopping Spree (500K)", 13: "Shopping Spree (Ex. Ball)", 14: "Top Lane Left", 15: "Top Lane Middle", 16: "Top Lane Right", 17: "Left (L Dr Tgt)", 18: "Middle (L Dr Tgt)", 19: "Right (L Dr Tgt)",
	20: "Left (R Dr Tgt)", 21: "Middle (R Dr Tgt)", 22: "Right (R Dr Tgt)", 23: "Spinner", 24: "Kick Back", 25: "T (in TUNES)", 26: "U (in TUNES)", 27: "N (in LOONEY)", 28: "E (in LOONEY)", 29: "S (in TUNES)", 30: "L (in LOONEY)",
	31: "O (in LOONEY)", 32: "O (in LOONEY)", 33: "N (in TUNES)", 34: "E (in TUNES)", 35: "Y (in LOONEY)", 36: "PORKY PIG", 37: "Left Outlane", 38: "Middle Outlane", 39: "L Return Lane", 40: "R Return Lane",
	**{number: f"Candle {number - 40}" for number in range(41, 53)}, 53: "Left Top", 54: "Left Bottom", **{number: f"Backglass CAN.{number - 54}" for number in range(55, 59)}, 59: "Backglass PLAYER1",
	**{number: f"Backglass PLAYER {number - 58}" for number in range(60, 63)}, 63: "Captive Ball", 64: "Cak e",
}
# where the Lamps list words an entry differently
LAMP_LIST = {
	5: "Skill Shot (10K)", 6: "Skill Shot (50K)", 7: "Skill Shot (100K)", 8: "Skill Shot (500K)", 9: "Shopping Spree (Ex. Ball)", 10: "Shopping Spree (500K)", 12: "Shopping Spree (100K)", 13: "Shopping Spree (50K)",
	17: "Left (Left Drop Target)", 18: "Middle (Left Drop Target)", 19: "Right (Left Drop Target)", 20: "Left (Right Drop Target)", 21: "Middle (Right Drop Target)", 22: "Right (Right Drop Target)", 24: "Kickback", 25: "T (in Tunes)",
	26: "U (in Tunes)", 27: "N (in Tunes)", 28: "E (in Tunes)", 29: "S (in Tunes)", 30: "L (in Tunes)", 31: "O (in Tunes)", 32: "O (in Tunes)", 33: "N (in Tunes)", 34: "E (in Tunes)", 35: "Y (in Tunes)", 36: "Porky Pig",
	39: "Left Return Lane", 40: "Right Return Lane", **{number: f"Backglass Candle {number - 54}" for number in range(55, 59)}, **{number: f"Backglass Player {number - 58}" for number in range(59, 63)}, 64: "Birthday Cake",
}
LAMP_LABELS = {
	1: "Shoot Again", 2: "Left Jet Bumper Cap", 3: "Right Jet Bumper Cap", 4: "Lower Jet Bumper Cap", 5: "Skill Shot 10K", 6: "Skill Shot 50K", 7: "Skill Shot 100K", 8: "Skill Shot 500K", 9: "Shopping Spree 50K", 10: "Shopping Spree 100K",
	11: "Shopping Spree 250K", 12: "Shopping Spree 500K", 13: "Shopping Spree Extra Ball", 14: "Top Lane Left (P)", 15: "Top Lane Middle (O)", 16: "Top Lane Right (P)", 17: "Mini Playfield Bank Arrow (Left)",
	18: "Mini Playfield Bank Arrow (Middle)", 19: "Mini Playfield Bank Arrow (Right)", 20: "Right Bank Drop Target Arrow (Left)", 21: "Right Bank Drop Target Arrow (Middle)", 22: "Right Bank Drop Target Arrow (Right)", 23: "Spinner",
	24: "Kickback", 25: "T (of TUNES)", 26: "U (of TUNES)", 27: "N (of TUNES)", 28: "E (of TUNES)", 29: "S (of TUNES)", 30: "L (of LOONEY)", 31: "First O (of LOONEY)", 32: "Second O (of LOONEY)", 33: "N (of LOONEY)",
	34: "E (of LOONEY)", 35: "Y (of LOONEY)", 36: "Porky Pig", 37: "Left Outlane", 38: "Middle Lane Drain", 39: "Left Return Lane", 40: "Right Return Lane", **{number: f"Candle {number - 40}" for number in range(41, 53)},
	53: "Mini Playfield Left Target (Top)", 54: "Mini Playfield Left Target (Bottom)", **{number: f"Candle {number - 54} (Backglass)" for number in range(55, 59)},
	**{number: f"Player {number - 58} (Backglass)" for number in range(59, 63)}, 63: "Captive Ball", 64: "Birthday Cake",
}
_CAP = "The #44 bulb in the bumper's cap."
_SKILL = "A #44 bulb behind a window of the back panel (A-14214). The lit one is the value of the skill shot target (17); the plunger shot and then the spinner move it."
_SPREE = (
	"A #44 bulb behind a window of the back panel (A-14214), one of the five packages of the centre ramp. The Lamps list prints the five in the reverse order of the matrix; the ROM's names agree with the matrix, except that lamp 11 is 250K, not 200K."
)
_TWEETY = (
	"A #555 bulb on the lower lamp board of the mini playfield (A-14211). One of 17 to 19 is lit and wanders 17-18-19-18-17, about 0.77 s each; in the bank run a hit counted only on {target} while {lamp} was lit, and raised the Tweety Slide by 50K."
)
_LETTERS = "A #555 bulb beside its target, {target}."
_MISPRINT = " The matrix table swaps the words: the ROM and the targets make 27 and 28 letters of TUNES, 33 and 34 letters of LOONEY."
_CANDLE = "One of the twelve candles round the birthday cake, #555 bulbs (A-14117 Candle Lamp Assembly). A ball in the eject hole (16) blows out a random number of them."
LAMP_NOTES = {
	**dict.fromkeys((2, 3, 4), _CAP), **dict.fromkeys((5, 6, 7, 8), _SKILL), **dict.fromkeys(range(9, 14), _SPREE), 17: _TWEETY.format(target=62, lamp=17), 18: _TWEETY.format(target=61, lamp=18), 19: _TWEETY.format(target=60, lamp=19),
	**{lamp: _LETTERS.format(target=target) + (_MISPRINT if lamp in (27, 28, 33, 34) else "") for lamp, target in {25: 31, 26: 32, 27: 33, 28: 34, 29: 35, 30: 25, 31: 26, 32: 27, 33: 28, 34: 29, 35: 30}.items()},
	24: "Lit while the kickback (14) is armed (rules sheet: the captive ball relights \"Speedy\").", **dict.fromkeys(range(41, 53), _CANDLE),
	53: "On the mini playfield, before the target 44. It flashes when that target lights the captive ball.",
	54: "On the mini playfield, before the target 45. It flashes when that target lights the captive ball.", 64: "On the mini playfield, at the birthday cake.",
}
LAMP_QUANTITY: dict[int, int] = {}
BACKGLASS_LAMPS = frozenset(range(55, 63))
UNUSED_LAMPS: frozenset[int] = frozenset()

# ---------------------------------------------------------------- Solenoid Table (PDF 2), diagram (PDF 120) and Solenoids/Flashers list (PDF 99)


def _pair(number, a, a_wire, cpu, cpu_wire, load_a, driver, a_part, c, c_wire, load_c, c_part, c_quantity):
	return {
		f"{number:02d}A": {"name": a, "type": "Switched", "wire": a_wire, "cpu": cpu, "cpu_wire": "", "load": load_a, "driver": driver, "part": a_part},
		f"{number:02d}C": {"name": c, "type": "Switched", "wire": c_wire, "cpu": "", "cpu_wire": cpu_wire, "load": load_c, "driver": driver, "part": c_part, "quantity": c_quantity},
	}


def _single(number, name, kind, wire, cpu, load, driver, part, quantity=""):
	return {f"{number:02d}": {"name": name, "type": kind, "wire": wire, "cpu": cpu, "load": load, "driver": driver, "part": part, "quantity": quantity}}


_C, _S, _RELAY = "Controlled", "Special", "5580-09555-01"
_LAMPS = "#89/906 flashlamps"
SOLENOID_TABLE = {
	**_pair(1, "Outhole Kicker", "Vio-Brn", "1P11-1", "Gry-Brn", "5J1-9:5J4-9", "Q33", "AE-23-800", "Left Ramp Flash", "Blk-Brn", "5J5-9", _LAMPS, "2p"),
	**_pair(2, "Shooter Lane Feeder", "Vio-Red", "1P11-3", "Gry-Red", "5J1-7:5J4-8", "Q25", "SM-26-600-DC", "Standup by \"L\" Flash", "Blk-Red", "5J5-8", _LAMPS, "1p,1g"),
	**_pair(3, "Not Used", "Vio-Orn", "1P11-4", "Gry-Orn", "5J1-6:5J4-7", "Q32", "AE-26-1200", "50 Million Flash", "Blk-Orn", "5J5-7", _LAMPS, "1p,1g"),
	**_pair(4, "Not Used", "Vio-Yel", "1P11-5", "Gry-Yel", "5J1-5:5J4-6", "Q24", "AE-23-800", "Tazz Ramp Flash", "Blk-Yel", "5J5-5", _LAMPS, "1p,1g"),
	**_pair(5, "Eject Hole", "Vio-Grn", "1P11-6", "Gry-Grn", "5J1-4:5J4-5", "Q31", "AE-23-800", "Standup by R Dr Tgt Flash", "Blk-Grn", "5J5-4", _LAMPS, "1p,1g"),
	**_pair(6, "R Dr Tgt Bank Reset", "Vio-Blu", "1P11-7", "Gry-Blu", "5J1-3:5J4-4", "Q23", "AE-23-800", "Bug's Face Flash", "Blk-Blu", "5J5-3", _LAMPS, "1p,1g"),
	**_pair(7, "Knocker (In Backbox)", "Vio-Blk", "1P11-8", "Gry-Vio", "5J1-2:5J4-2", "Q30", "AE-23-800", "Top Left Flash", "Blk-Vio", "5J5-2", _LAMPS, "1p,1g"),
	**_pair(8, "Not Used", "Vio-Gry", "1P11-9", "Gry-Blk", "5J1-1:5J4-1", "Q22", "", "Right Back Panel Flash", "Blk-Gry", "5J5-1", _LAMPS, "1p,1g"),
	**_single(9, "LOONEY Relay", _C, "Brn-Blk", "1P12-1", "5J2-9:5J6-9:2J4-10", "Q17", _RELAY),
	**_single(10, "Pl'fld Illum Relay", _C, "Brn-Red", "1P12-2", "5J2-8:5J6-8:2J4-11", "Q9", _RELAY),
	**_single(11, "Insert Illum Relay", _C, "Brn-Orn", "1P12-4", "5J2-6:5J6-7:2J4-12", "Q16", _RELAY),
	**_single(12, "A/C Select Relay", _C, "Brn-Yel", "1P12-5", "5J2-5", "Q8", _RELAY),
	**_single(13, "Ball Launcher", _C, "Brn-Grn", "1P12-6", "5J2-4:5J6-5:2J4-13", "Q15", "AE-23-800"),
	**_single(14, "L Outlane Kickback", _C, "Brn-Blu", "1P12-7", "5J2-3:5J6-3:2J4-14", "Q7", "AE-23-800"),
	**_single(15, "Top Sling", _C, "Brn-Vio", "1P12-8", "2J4-15:2J11-2", "Q14", "AE-26-1200"),
	**_single(16, "TUNES Relay", _C, "Brn-Gry", "1P12-9", "2J4-16:2J11-1", "Q6", _RELAY),
	**_single(17, "Left Jet Bumper", f"{_S} #1", "Blu-Brn", "1P19-7", "5J3-7:5J7-7", "Q75", "AE-23-800"),
	**_single(18, "Left Kicker (\"sling\")", f"{_S} #2", "Blu-Red", "1P19-4", "5J3-6:5J7-6", "Q71", "AE-26-1200"),
	**_single(19, "Right Jet Bumper", f"{_S} #3", "Blu-Orn", "1P19-3", "5J3-3:5J7-3", "Q73", "AE-23-800"),
	**_single(20, "Right Kicker (\"sling\")", f"{_S} #4", "Blu-Yel", "1P19-6", "5J3-4:5J7-5", "Q69", "AE-26-1200"),
	**_single(21, "Lower Jet Bumper", f"{_S} #5", "Blu-Grn", "1P19-8", "5J3-2:5J7-2", "Q77", "AE-23-800"),
	**_single(22, "Not Used", f"{_S} #6", "Blu-Blk", "1P19-9", "5J3-1:5J7-1", "Q79", "AE-23-800"),
}
# row: (part number, description)
SOLENOID_LIST = {
	"01A": ("AE-23-800", "Outhole Kicker"), "01C": ("#89 Flashlamp", "Left Ramp Flash"), "02A": ("AE-23-800", "Shooter Lane Feeder"), "02C": ("#89 Flashlamp", "Standup by \"L\" Flash"), "03A": ("", "Not Used"),
	"03C": ("#906 Flashlamp", "Million Flash (50)"), "04A": ("", "Not Used"), "04C": ("#89 Flashlamp", "Tazz Ramp Flash"), "05A": ("AE-23-800", "Eject Hole"), "05C": ("#89 Flashlamp", "Standup by Rt. Drop Tgt. Flash"),
	"06A": ("AE-26-1200", "Rt. Drop Target Bank Reset"), "06C": ("#906 Flashlamp", "Bug's Face Flash"), "07A": ("AE-23-800", "Knocker (Backbox)"), "07C": ("#906 Flashlamp", "Top Left Flash"), "08A": ("", "Not Used"),
	"08C": ("#906 Flashlamp", "Right Back Panel Flash"), "09": (_RELAY, "Looney Relay"), "10": (_RELAY, "Playfield G.I."), "11": (_RELAY, "Backbox G.I."), "12": (_RELAY, "A/C Select Relay"), "13": ("AE-23-800", "Ball Launcher"),
	"14": ("AE-23-800", "Left Outlane Kickback"), "15": ("AE-26-1500", "Top Sling"), "16": (_RELAY, "Tunes Relay"), "17": ("AE-23-800", "Left Jet Bumper"), "18": ("AE-26-1500", "Left Kicker (\"Sling\")"),
	"19": ("AE-23-800", "Right Jet Bumper"), "20": ("AE-26-1500", "Right Kicker (\"Sling\")"), "21": ("AE-23-800", "Lower Jet Bumper"), "22": ("", "Not Used"),
}
SOLENOID_LABELS = {
	1: "Outhole Kicker", 2: "Shooter Lane Feeder", 3: "Unused A-Side Driver 03", 4: "Unused A-Side Driver 04", 5: "Eject Hole", 6: "Right Drop Target Bank Reset", 7: "Knocker", 8: "Unused A-Side Driver 08", 9: "LOONEY Wheel Relay",
	10: "Playfield G.I. Relay", 11: "Backbox G.I. Relay", 12: "Solenoid A/C Select Relay", 13: "Ball Launcher", 14: "Left Outlane Kickback", 15: "Top Kicker (Sling)", 16: "TUNES Wheel Relay", 17: "Left Jet Bumper",
	18: "Left Kicker (Sling)", 19: "Right Jet Bumper", 20: "Right Kicker (Sling)", 21: "Lower Jet Bumper", 22: "Unused Special Solenoid 6", 25: "Left Ramp Flashers", 26: "L Standup Target Flashers", 27: "50 Million Flashers",
	28: "Tazz Ramp Flashers", 29: "Right Drop Bank Standup Flashers", 30: "Bugs Face Flashers", 31: "Top Left Flashers", 32: "Right Back Panel Flashers",
}
SOLENOID_KIND = {**dict.fromkeys((*range(1, 9), 13, 14, 15, *range(17, 23)), "coil"), **dict.fromkeys(range(25, 33), "flasher"), 9: "lamp", 16: "lamp", 10: "gi", 11: "gi", 12: "relay"}
_IDLE = "the manual prints \"Not Used\" in its table and its list, and the ROM's own name for the step is NOT USED."
UNUSED_SOLENOIDS: dict[int, str] = dict.fromkeys((3, 4, 8, 22), _IDLE)
# address: (bulbs on the insert board, bulbs on the playfield)
FLASHLAMPS = {25: (0, 2), **dict.fromkeys(range(26, 33), (1, 1)), 9: (0, 6), 16: (0, 5)}
SOLENOID_ELSEWHERE = frozenset({7, 11})
SOLENOID_ROLES = {7: ["cabinet.knocker"], 10: ["gi.playfield"], 11: ["cabinet.insert-panel"]}
_GI = (
	"The relay, on a C-11998-1 relay board, switches the general illumination {what}; energized means G.I. off. Pinned PinMAME types the output as a reverse-acting #44 6.3 V AC bulb, so its modulated level is the brightness of the lamps. "
)
_WHEEL = (
	"The relay on a C-11998-1 relay board under the playfield switches the {count} arrow bulbs (A-10094 sockets) of the word {word} around Bugs Bunny's head, all together. It is off most of the time and the ROM pulses it for effects: when {word} is complete it blinks the "
	"arrows. Pinned PinMAME does not type the output as a bulb, so a consumer reads a plain on/off state. Energized means lit, as the retained script has it."
)
_SLING_COIL = (
	"The manual's tables and the ROM (\"{rom}\") call it the {name} kicker, while the location drawing (PDF 99) prints it at the {side} slingshot; see switch {switch}."
)
_JET = "The jet bumper assembly C-12872 with an AE-23-800 coil."
SOLENOID_NOTES = {
	1: "In the gameplay run the ROM fired it 0.59 s after the ball closed the outhole switch (10); with 10 held from power-up it repeated about every 1.95 s.",
	2: "It feeds the ball on 11 from the trough to the shooter lane. In the gameplay run it repeated about every 2.2 s while 11 stayed closed and 14 open, and it did not fire at power-up in any probe.",
	5: "In the gameplay run it fired 3.59 s after the ball closed 16; with 16 held from power-up it fired at 1.6 and 2.1 s.",
	6: "One pulse raises all three targets of the bank (20-22). In the gameplay run it fired 1.1 s after the third target fell and once more 0.7 s later. With the bank held down from power-up it did not fire.",
	7: "The knocker assembly (B-10686-1) is in the backbox.", 9: _WHEEL.format(count="six", word="LOONEY"), 16: _WHEEL.format(count="five", word="TUNES"),
	10: _GI.format(what="of the playfield") + "The manual prints no bulb count, and its power wiring diagram (PDF 121) draws the strings straight from the interconnect board, without the relay.",
	11: _GI.format(what="behind the backglass") + "The coin door lamps share a fuse with a playfield string (PDF 121).",
	12: "The list's footnote puts it on the Aux Power Driver Board in the backbox.",
	13: (
		"The kicker coil assembly A-14210 (bottom arch kicker B-11873) at the rear of the mini playfield, which throws the ball waiting at Top Launch (18) toward the front. In the gameplay run it fired 2.5 s after 18 closed, for 0.09 s. Most power-ups fire it once, "
		"about 1.9 s after the start, to free a ball there; with 18 held it fired twice."
	),
	14: "A bottom arch kicker B-11873 under the left outlane. In the gameplay run it fired 0.01 s after the ball closed 51, and once more 1.7 s later.",
	15: "The ROM fires this controlled coil itself after switch 49 (0.01 s later in the gameplay run); unlike the two other slings it is no special solenoid.",
	17: _JET, 19: _JET, 21: _JET, 18: _SLING_COIL.format(rom="LEFT SLING", name="left", side="right", switch=55), 20: _SLING_COIL.format(rom="RIGHT SLING", name="right", side="left", switch=56),
	25: (
		"Both bulbs are #89 on the playfield: one under the left ramp, the other at the rear of the mini playfield. The retained script lights the one under the ramp (its f125b) with 26 instead; the location drawing prints 1C there."
	),
	26: "The playfield bulb stands at the target beside the L (24). It blinks while that target is the 1 Million shot.",
	27: "The playfield bulb lights the 50 MILLION insert before the eject hole.", 28: "The playfield bulb stands at the centre ramp, by the Tasmanian Devil.",
	29: "The playfield bulb stands at the target beside the drop targets (19). It blinks while that target is the 1 Million shot.",
	30: "The playfield bulb is the rear one of three wedge sockets under Bugs Bunny's face; the two others belong to the general illumination. The retained script has no playfield light for it.",
	31: "The playfield bulb is behind the back panel (A-14214), at the left by its name. The solenoid diagram (PDF 120) calls the circuit \"Top Right & T-Shirt Flshr\" instead; the ROM has \"FLSH- TOP LEFT\".",
	32: "The playfield bulb is behind the back panel (A-14214), at the right.",
}
SOLENOID_SCRIPT = {
	1: "SolCallback(1) = \"SolOuthole\" (line 175)", 2: "SolCallback(2) = \"ReleaseBall\", which kicks the ball out of its sw11 kicker (lines 176 and 666-673)", 5: "SolCallBack(5) = \"kickSaucer\" (line 177)", 6: "SolCallBack(6) = \"ResetDrops\" (line 178)",
	7: "SolCallBack(7) = \"SolKnocker\" (line 179)", 9: "SolCallBack(9) = \"Flashlooney\", which lights the lamps while the output is on (lines 200 and 1609-1611)", 10: "SolCallback(10) = \"SetGI\" (line 188)",
	11: "SolCallback(11) = \"SetBBGI\", which hides the backglass illumination while the output is on (lines 189 and 1587-1594)", 13: "SolCallBack(13) = \"TopKick\", which opens a kicker under Top Launch while it is on (lines 180 and 824-830)",
	14: "SolCallback(14) = \"Sol14_Solenoid\", which fires an impulse plunger (lines 181 and 783-787)", 16: "SolCallBack(16) = \"Flashtunes\" (lines 201 and 1613-1615)",
	**{address: f"SolCallback({address}) = \"SetLamp {address + 100},\" (line {address + 177})" for address in range(25, 33)},
}

# ---------------------------------------------------------------- displays, aliases, drivers

DISPLAYS = (
	(0, 0, "upper", "Upper sixteen-character alphanumeric display", 16),
	(1, 20, "lower", "Lower sixteen-character alphanumeric display", 16),
)
LEGACY_ALIASES: dict[str, dict[int, tuple[str, ...]]] = {"switch": {}, "solenoid": {}, "lamp": {}}
DRIVERS = {
	"bbnny_l2": "Production L-2 game ROMs (bugs_u26.l2, bugs_u27.l2) of December 1990 and the retained script's cGameName. All drivers use the same U26 and the same U4, U19 and U20 sound ROMs. Every mechanism run was made on this ROM.",
	"bbnny_lu": (
		"European LU-2 game ROMs: the L-2 U26 with another U27 (u27-lu2.rom). Its Coil Test, Single Lamps and Switch Levels tests name every address like the L-2 ROM's, and the scripted game fires the same coils and relays (runtime evidence)."
	),
	"bbnny_lg": "German LG-2 game ROMs: the L-2 U26 with another U27 (Bugs_Bunny_U27_LG-2_Nova_Apparate.bin), on the same game data and sound ROMs. No archive of it was available, so it was not run.",
}

# ---------------------------------------------------------------- mechanisms

_R = (MANUAL, RUNTIME_SOURCE, CORE)
_RS = (*_R, SCRIPT)
MECHANISMS = (
	{"id": "trough", "label": "Outhole, two-ball trough and shooter lane feeder", "kind": "kicker", "actuators": [1, 2], "sensors": [10, 11, 12, 14], "assembly": "B-8039-2 and C-9638", "refs": _RS, "behavior": (
		"The game holds two balls and plays one at a time. A drained ball closes the outhole switch (10); the Outhole Kicker (1) throws it into the trough, where the balls lie on 11 (right, next to be served) and 12 (left). The Shooter Lane Feeder (2) puts the ball on 11 into "
		"the shooter lane, where it closes 14 until it is plunged, and the ball on 12 rolls down to 11. While 11 stays closed and 14 open the ROM repeats the feeder about every 2.2 s. At power-up it fires 5, 13 and 1 once each, about 1.6 to 2.1 s after the start, to free balls."
	)},
	{"id": "skill-shot", "label": "Plunger skill shot", "kind": "other", "actuators": [], "sensors": [17, 23, 36, 37, 38], "refs": _R, "behavior": (
		"The plunged ball comes along the rear to the standup target at the rear left corner (17), which scores the lit value of 10K, 50K, 100K or 500K with a bonus multiplier step (lamps 5-8 in the back panel). The player times the shot. For the rest of the ball the spinner moves the lit value. Under the target "
		"are the three P-O-P rollover lanes (36-38, lamps 14-16), which together advance the bonus multiplier."
	)},
	{"id": "mini-playfield", "label": "Inverted mini playfield with the upper flipper", "kind": "other", "actuators": [], "sensors": [44, 45, 60, 61, 62], "assembly": "C-13174-L-2", "refs": (*_RS, FLYER), "behavior": (
		"A second, lower playfield in the rear left part of the board that slopes down to the rear. Its flipper, the upper left one, stands at the rear end and shoots toward the player. Two round targets stand at the left edge (44 and 45, lamps 53 and 54) and three square "
		"ones at the right front (62 left, 61 middle, 60 right, lamps 17, 18, 19). One of the three arrows is lit and wanders 17-18-19-18-17; only the lit target counts, and it lights and advances the Tweety Bonus. At the front left the left ramp (15) leads out of it, and at the front right the captive ball (39) closes it. The flashing round targets light the captive ball. The flipper hangs on the right "
		"flipper circuit, so it moves with the lower right one."
	)},
	{"id": "top-launch", "label": "Top launch kicker", "kind": "kicker", "actuators": [13], "sensors": [18], "assembly": "A-14210", "refs": _RS, "behavior": (
		"The three top lanes end above a channel at the rear of the mini playfield, where the ball closes 18. In the gameplay run the ROM switched the playfield G.I. off and the flippers off (23 low) 1.4 s later, fired the kicker coil (13) 2.5 s after the closure, and had the flippers on again at 3.2 s. The kicker throws the ball forward over the mini playfield. A ball there at power-up is launched too."
	)},
	{"id": "eject-hole", "label": "Eject hole, the birthday cake", "kind": "kicker", "actuators": [5], "sensors": [16], "assembly": "B-9361-R-1", "refs": _R, "behavior": (
		"A ball in the hole right of the mini playfield closes 16. The ROM blows out a random number of the twelve candles (lamps 41-52) at 10K each, with both illuminations blinking, and 5 throws the ball out, 3.59 s after the closure in the gameplay run. On the last ball, with all candles out, a timed second shot into the hole scores 50 Million."
	)},
	{"id": "drop-targets", "label": "Right three-bank drop targets", "kind": "drop_target_bank", "actuators": [6], "sensors": [20, 21, 22], "assembly": "C-11223-1", "refs": _RS, "behavior": (
		"Three drop targets with a C-13205 opto board that closes 20 (left), 21 (middle) and 22 (right) as they fall, each with an arrow lamp (20-22). All three down in time spot a letter of LOONEY TUNES, and the ROM raises the bank with one pulse of 6, 1.1 s after the third target in the gameplay run."
	)},
	{"id": "looney-tunes", "label": "LOONEY TUNES targets and wheel", "kind": "other", "actuators": [9, 16], "sensors": [19, 24, *range(25, 36)], "refs": _R, "behavior": (
		"Eleven round targets spell L-O-O-N-E-Y along the middle left (25-30) and T-U-N-E-S at the right edge (31-35), each with its lamp. A complete word makes the ROM blink its arrows on the wheel round Bugs Bunny's head, six over relay 9 and five over relay 16. With both words complete \"MILLION IS LIT\", and one of two square targets, "
		"by the L (24, flasher 26) or by the drop targets (19, flasher 29), blinks for 1 Million."
	)},
	{"id": "captive-ball", "label": "Captive ball", "kind": "other", "actuators": [], "sensors": [39, 40], "refs": (*_RS, FLYER), "behavior": (
		"A ball kept in a short lane that joins the front right corner of the mini playfield (39) to the main playfield (40). It can be hit from both sides, by the upper flipper at 39 and by the lower flippers at 40, and then runs to the other end; the flyer calls it the 2-sided Daffy Duck captive ball. It may lie at either end: the retained table picks one at random at the start. It scores 500K while flashing (lamp 63), and any hit relights the kickback (lamp 24)."
	)},
	{"id": "left-kickback", "label": "Left outlane kickback (Speedy)", "kind": "kicker", "actuators": [14], "sensors": [51], "assembly": "B-11873", "refs": _RS, "behavior": (
		"The outer of the two drain lanes at the left ends over a kicker. A ball over 51 while the kickback is armed (lamp 24) is thrown back up the lane by 14, 0.01 s later in the gameplay run, which pulsed the coil once more 1.7 s later. The inner lane (46) has no kicker and drains."
	)},
	{"id": "tazz-ramp", "label": "Centre ramp (Tasmanian Devil, Shopping Spree)", "kind": "other", "actuators": [], "sensors": [41, 42], "assembly": "A-14213", "refs": _R, "behavior": (
		"The ramp's entrance (41) is in the middle, right of the mini playfield; it climbs to the rear over 42 and runs round the jet bumpers. A complete shot collects the lit package of the Shopping Spree, 50K, 100K, 250K, 500K or an extra ball (lamps 9-13 in the back panel), and then the jet bumpers advance the playfield bonus until the ball leaves them."
	)},
	{"id": "left-ramp", "label": "Left ramp (Tweety Bonus)", "kind": "other", "actuators": [], "sensors": [15], "assembly": "A-14153", "refs": (*_RS, FLYER), "behavior": (
		"The Tweety Cake Slide: a shot of the upper flipper leaves the mini playfield at its front left corner, climbs the ramp along the left edge through the gate 15 toward the player and comes round to the left return lane (47). It scores the lit Tweety Bonus, 50K to 1 Million."
	)},
	{"id": "spinner", "label": "Right spinner", "kind": "other", "actuators": [], "sensors": [23], "assembly": "A-12010", "refs": _R, "behavior": "A spinner in the right lane. Each turn closes 23 once. The left return lane (47) lights it (lamp 23) for 50K a turn for a time."},
	{"id": "jet-bumpers", "label": "Three jet bumpers", "kind": "other", "actuators": [17, 19, 21], "sensors": [52, 53, 54], "assembly": "C-12872", "refs": _R, "behavior": (
		"Left (17, switch 52), Right (19, switch 53) and Lower (21, switch 54) jet bumpers, special solenoids 1, 3 and 5 with AE-23-800 coils. The driver maps no special-solenoid switch, so in PinMAME the ROM fires each coil after reading its switch; the gameplay run showed each pair. Lamps 2-4 light their caps."
	)},
	{"id": "slingshots", "label": "Left and right kickers and the top kicker (slingshots)", "kind": "other", "actuators": [15, 18, 20], "sensors": [49, 55, 56], "refs": _RS, "behavior": (
		"Three slingshots. The two above the flippers are special solenoids 2 (18, scoring switch 55) and 4 (20, scoring switch 56), each with a second, actuating switch without a matrix address. In PinMAME the ROM fires them after reading their scoring switches. The manual's tables call 18 and 55 left; its drawings and the retained script put them "
		"at the right slingshot. The top one beside the drop targets is the controlled coil 15, which the ROM fires itself after switch 49."
	)},
	{"id": "flippers", "label": "Three flippers with lane change", "kind": "other", "actuators": [], "sensors": [57, 58], "assembly": "C-13174-L, C-13174-R and C-13174-L-2", "refs": _RS, "behavior": (
		"Two lower flippers and the upper left one of the mini playfield, with FL11630/50VDC coils in the Solenoid Table; the parts page lists a green FL-11722 coil for the upper one. They are fired from the cabinet buttons through the flipper circuits, the lower right and the upper one together, so the manual prints no Sol. No. and "
		"PinMAME fabricates 45-48 from the buttons at public 82 and 84. Optotransistors on the Backbox Interconnect Board report each circuit at 57 (right) and 58 (left); core_updateSw copies them from 82 and 84. They serve the lane change and, at the end of the game, the Surprise Package: the left button keeps it, the right one passes it on."
	)},
	{"id": "general-illumination", "label": "Playfield and backbox G.I. relays", "kind": "other", "actuators": [10, 11], "sensors": [], "assembly": "C-11998-1", "refs": _R, "behavior": (
		"Output 10 switches the playfield G.I. and output 11 the backbox G.I., each through its own relay; energized, they turn the lamps off. The ROM pulses them during effects, and holds both on after a tilt."
	)},
	{"id": "ac-select", "label": "Solenoid A/C select relay", "kind": "other", "actuators": [12], "sensors": [], "assembly": "D-12247", "refs": _R, "behavior": (
		"The relay on the Aux Power Driver Board switches the eight switched drivers between their A loads (released) and C loads (energized). Pinned PinMAME publishes the C loads at 25-32 and copies the relay's state to switch 2, where this game has no contact."
	)},
	{"id": "knocker", "label": "Knocker", "kind": "other", "actuators": [7], "sensors": [], "assembly": "B-10686-1", "refs": _R, "behavior": "The A-side load of pair 07 (AE-23-800) in the backbox, which sounds for a credit award."},
)
CONFLICTS = (
	{
		"id": "conflict.slingshot-sides", "path": "outputs[binding.group=pinmame.output.solenoid,device=18,20]",
		"description": (
			"The Switch-Matrix Table, the Solenoid Table, both lists and the ROM's own names call switch 55 and coil 18 the left kicker and switch 56 and coil 20 the right one. The location drawings of the same manual (PDF 97 and 99) print 55 and 18 at the right slingshot and 56 and 20 at the left one, and the retained script "
			"pulses them that way. The photographed undersides do not show the ring colours of the wires clearly enough. Resolution path: step the Coil Test of a real machine to 18 and watch which slingshot fires."
		),
		"rationale": (
			"The sides cannot be told apart in play: each kicker answers its own switch, both scored the same 30 points in the gameplay run, and 55 always goes with 18 and 56 with 20. A recreation is right either way as long as it keeps the pairs. The positions stay observed."
		),
		"source_refs": [MANUAL, RUNTIME_SOURCE, SCRIPT, PHOTOS], "status": "ignored",
	},
)

# ---------------------------------------------------------------- evidence

SPATIAL_SEED = "tools/seeds/bally/bugs-bunny-s-birthday-ball-1990-spatial.json"
SPATIAL_SEED_SHA256 = "3195503e2c29e89d1f217db532fe5ca67648bbcd5a11741fe25d9bdac5673621"

_MANUALS = f"by-machine/{MACHINE_ID}"
_OPERATIONS = "Bugs_Bunny_s_Birthday_Ball_Operations_Manual.pdf"
_HANDBOOK = "Bally_1991_Bugs_Bunny_s_Birthday_Ball_Operator_Manual.pdf"
_PARTS = "Bally_1991_Bugs_Bunny_s_Birthday_Ball_Parts_List.txt"
RETAINED_MANUALS = {
	f"{_MANUALS}/{_OPERATIONS}": "9894828cedf22f16835506048a5fe72dcfa41b8f91098cc128181ab8fa837bb8",
	f"{_MANUALS}/{_HANDBOOK}": "39c9f6dfb2f3254fd9295ebaa8dcdafa25b914a076b9f38770ed81c55a3df48c",
	f"{_MANUALS}/{_PARTS}": "7661ded2b8147797ee0e206b467265a889270c5e239d61c57dad961513c1ccd3",
}
_READ = "curator, read from the rendered pages"
_COPIED = "curator, copied from the pinned source"
_TABLE_NAME = "Bugs Bunny's Birthday Ball - [VR] (Bally 1991) Wrd1972 2.9b.vpx"
_TABLE_FOLDER = "bally/bugs-bunny-s-birthday-ball-1990"
_ACQUIRED = "2027-01-01T15:20:00Z"
_NONE = {"license": "NOASSERTION", "rights": "NOASSERTION"}
_SCAN = "Midway Manufacturing Company; file hosted by the Internet Pinball Database"
SOURCES = (
	{
		"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REVISION,
		"locator": "Pinned PinmameGetGames catalog records bbnny_l2 (root), bbnny_lu and bbnny_lg (clones of bbnny_l2)", "license": "BSD-3-Clause", "attribution": "PinMAME contributors",
	},
	{
		"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/tree/{REVISION}", "revision": REVISION,
		"locator": (
			"src/wpc/driver.c lines 2890-2892; src/wpc/s11games.c disp16oneline (45-47) and the Bugs Bunny block (1615-1645); src/wpc/s11.c the special-solenoid loop, pia2a_r, setSSSol, updsol, pia0cb2_w, pia4a_r, the S11_MUXSW2 copy, output sizing and the "
			"bbnny_ output types (926-930); s11.h; gen.h lines 19-23; core.h; core.c core_updateSw"
		),
		"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		"excerpts": (("pinmame-contract", "driver.c 2890-2892; s11games.c 45-47 and 1615-1645; s11.c 371-372, 537-584, 611-616, 800-801, 926-930; s11.h 89-99 and 222-225; gen.h 19-23", _COPIED),),
	},
	{
		"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/396/{_OPERATIONS}", "original_filename": _OPERATIONS, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_OPERATIONS}"], "acquired_at": _ACQUIRED,
		"source_id": "ipdb.396",
		"locator": (
			"IPDB machine 396 (Bally Bugs Bunny's Birthday Ball, model 20009; https://www.ipdb.org/machine.cgi?id=396). The complete Operations Manual with schematics, image-only scans, 126 pages cited by PDF page. 2 Solenoid Table and jumper table; 4 rules; 7-16 shot maps; "
			"26 and 27 adjustments; 46-55 tests; 59 fuses; 72-92 boards and assemblies; 94-97 and 99 the matrix tables and the Lamps, Switches and Solenoids/Flashers lists with their location drawings; 103 cabinet wiring; 104 opto board; 120 and 121 solenoid and power wiring diagrams. "
			f"Retained at external:pinmame-manuals/{_MANUALS}/."
		),
		**_NONE, "attribution": _SCAN,
		"excerpts": (
			("switch-matrix", "PDF page 96, Switch-Matrix Table", _READ), ("lamp-matrix", "PDF page 94, Lamp-Matrix Table", _READ), ("solenoid-table", "PDF page 2, Solenoid Table, its notes and the jumper table", _READ),
			("parts-lists", "PDF pages 95, 97 and 99, Lamps, Switches and Solenoids/Flashers lists; pages 19, 72-91 and 104, boards and assemblies", _READ),
			("rules-and-tests", "PDF pages 4, 7-16, 27, 35-37 and 46-55, rules, shot maps, adjustments and tests", _READ),
			("power-and-solenoid-diagrams", "PDF pages 59, 103, 120 and 121, fuses, cabinet wiring, solenoid and power wiring diagrams", _READ),
		),
	},
	{
		"id": OPERATOR, "kind": "manual", "uri": f"https://www.ipdb.org/files/396/{_HANDBOOK}", "original_filename": _HANDBOOK, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_HANDBOOK}"], "acquired_at": _ACQUIRED, "source_id": "ipdb.396",
		"locator": (
			"IPDB machine 396: the Operator's Handbook 16-20009-103 of November 1990, 11 pages, with cleaner prints of the same tables and location drawings and a drawing of the playfield parts (pages 4 and 5). It agrees with the Operations Manual, "
			f"the 1C label without a leader and the reversed sling numbers included. Retained at external:pinmame-manuals/{_MANUALS}/ beside the factory's parts list ({_PARTS})."
		),
		**_NONE, "attribution": _SCAN,
	},
	{
		"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=396", "acquired_at": _ACQUIRED,
		"locator": (
			"IPDB machine 396: Bugs Bunny's Birthday Ball, Bally (Midway Manufacturing Company), made from 3 December 1990 to 15 February 1991, model number 20009, Williams System 11C, about 2,250 units; flippers (3), pop bumpers (3), slingshots (3), standup targets (19), 3-bank drop targets (1), kick-out hole, "
			"captive ball, spinner, left outlane kickback and an inverted mini playfield; concept and design by John Trudeau and Python Anghelo, art by Python Anghelo, mechanics by Jack Skalon, sound by Paul Heitsch, software by Dan Lee and Dwight Sullivan. Read on the live page."
		),
		"license": "NOASSERTION", "attribution": "The Internet Pinball Database",
	},
	{
		"id": FLYER, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=396", "sha256": "356b58b773992c6e132ff65bb5826142ba86941a5a3e1a4e2cceff0bb03aa16d", "acquired_at": "2027-01-01T15:30:00Z",
		"locator": "IPDB machine 396, flyer picture 2: the back of the sales flyer. Retained at external:pinmame-review-artifacts/bally.bugs-bunny-s-birthday-ball.1990/photos/ipdb/ipdb-396-396f2.jpg.",
		**_NONE, "attribution": "Midway Manufacturing Company; picture hosted by the Internet Pinball Database", "excerpts": (("flyer", "The text of the flyer's back side", "curator, read from the picture"),),
	},
	{
		"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games']['bbnny_l2']['evidence']}", "revision": REVISION,
		"locator": (
			"Compact evidence recomputed by tools/system11_service_evidence.py from 12 LibPinMAME harness runs of bbnny_l2, each in a new state directory: the Coil Test, Single Lamps and Switch Levels tests, a scripted game, a run on the three lit targets of the mini playfield and seven "
			"power-up probes. Raw runs under external:pinmame-review-artifacts/bally.bugs-bunny-s-birthday-ball.1990/harness; every cited display frame is pinned in tools/seeds/bally/bugs-bunny-s-birthday-ball-1990-display-frames.json."
		),
		"license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	},
	{
		"id": "runtime.bugs-bunny.lu-service-tests", "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games']['bbnny_lu']['evidence']}", "revision": REVISION,
		"locator": "The Coil Test, Single Lamps and Switch Levels runs and the scripted game of bbnny_lu, retained beside the L-2 runs.", "license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	},
	{
		"id": SCRIPT, "kind": "vpx_script", "known_working": True, "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/extracted/script.vbs", "original_filename": "script.vbs",
		"sha256": "549ac94d41d37cd049ed9b5d93fe798ac0373520d445afa7132c1970b3260280",
		"locator": (
			"The embedded script (4,338 lines) of the retained table: cGameName \"bbnny_l2\" (line 150), LoadVPM \"01560000\", \"S11.VBS\", 3.26 (line 156), the solenoid callbacks (175-209), the drop target bank (403-408), the keys (547-626), the trough and the eject hole (632-698), the kickback "
			"(784-799), the launch kicker (801-830), the switch handlers (836-960), the lamp assignments (1234-1412), G.I. (1583-1615) and the slingshots (1730-1775). Runtime authority for the bindings in the excerpt."
		),
		**_NONE, "attribution": "Wrd1972 and the authors named in the script's header", "excerpts": (("script-contract", "The lines named in the source's locator, with omissions marked", "curator, from the embedded script"),),
	},
	{
		"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/source/{quote(_TABLE_NAME)}", "original_filename": _TABLE_NAME,
		"sha256": "73cb2a9d5746f7a0404d488a74a940a811594f9e73cbfcdf228532da90158356", "acquired_at": "2027-01-01T14:30:00Z",
		"locator": (
			"Retained copy of version 2.9b of the table, which runs bbnny_l2; playfield bounds 952 by 2162 units. Its image BBBBPlayfield is a flat picture of the whole playfield with every hole, slot and insert. Geometry authority for the objects that a measurement or a callout confirms."
		),
		**_NONE, "attribution": "Wrd1972 and the authors named in the script's header",
	},
	{
		"id": EXTRACTION, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/extracted", "sha256": "49b589464e502e74b65421afbe886a42d039bbbc33bc91d59db164d4e056c20c", "acquired_at": "2027-01-01T14:30:00Z",
		"locator": "Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under extracted/: 2,876 files, 206,779,723 bytes, produced with vpxtool (tools/build_external_evidence_manifest.py, game bbnny_l2).",
		"license": "NOASSERTION", "attribution": "vpxtool extraction",
	},
	{
		"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/bugs-bunnys-birthday-ball", "sha256": "a3267c0d2c695270879818ca166d0ee787b5946bd48a0246c2b4f34f7662f84b", "acquired_at": "2027-01-01T16:00:00Z",
		"locator": (
			"96 pictures: owners' photographs from Pinside posts and classified ads and from IPDB machine 396, and a scan of a bare playfield. Among them a stripped playfield (post 5909916), the whole undersides of two machines (ads 167432 and 108836), two mini playfields (posts 5832734 and "
			"5701369) and assembled machines seen at an angle. Retained under external:pinmame-review-artifacts/bally.bugs-bunny-s-birthday-ball.1990/photos/; pinside/pinside-urls.json gives each picture's address, and the digest here is that folder's manifest. The readings lie beside it in placement-reads/."
		),
		**_NONE, "attribution": "Pinside members and IPDB contributors; each post, ad or image number is in the file's name",
		"excerpts": (("placement-method", "The photo register, the callout check, the cameras and what stays open", "curator, summarizing the spatial seed"),),
	},
)
EXCLUDED_OBJECTS = [
	"Trigger.sw10: 0.056 away from the outhole switch that both undersides show",
	"Light.f125b: the script lights the bulb under the left ramp with 26, where the drawing prints 1C; recorded as the first emitter of 25",
	"Lights L17 and L19, L50 and L51: the script's numbers are the wrong way round, the recorded objects are those of the right insert",
	"Lights and bulb meshes of the table's G.I. and insert layers that only carry glow or light maps",
]
# excerpt name: SHA-256 of evidence/excerpts/bally.bugs-bunny-s-birthday-ball.1990/<name>.md
EXCERPTS: dict[str, str] = {
	"flyer": "57a5969a601cd9822434c073e873ef19280ec01bd41d8eb8407e4cd5585acd42",
	"lamp-matrix": "ced585b6642668a8a863900b7a8ff69c43a6cdc971ab245a98c49166f1c47f80",
	"parts-lists": "20821137607f2d22b240d313c7ffc89c2e8869925761f00c5d6a658ff0d5faea",
	"pinmame-contract": "0c0086af3857b60f1dc6bc00285efdaccc1acfb64dfb84de73ca1c614208e2c4",
	"placement-method": "38f61b7253da092eb6e97d82e80b1494461ee05a7db4b08ed53aec470583e00e",
	"power-and-solenoid-diagrams": "d1fa95f708d3face4c1588322b394bb877f3b1d68a68ef18f616d8ba6c921ebd",
	"rules-and-tests": "19058619be8f839a7d9ff91168ad3d57e66bc9cbae1c52e2b9f5486a40f9d878",
	"script-contract": "ed09ac1f093f1ae4dfeb42c0e4f42702ce69302ce2138a96d4a51da9884ad8a7",
	"solenoid-table": "db8a34d471b3d39f0a00d7a1d8f55f10b4211f54481a459ac9f44fb23b7f9f3c",
	"switch-matrix": "a7e55a5fc0294ead9fc6d2aafc8001272a7214c31df02a672394fcf6bc8b5410",
}
