"""Deterministic curation data of Williams Jokerz! (1988, System 11B, model 567).

The tables are transcriptions of the manual that the excerpts under ``evidence/excerpts/williams.jokerz.1988/`` quote in full,
and ``ROM_*`` are the names the L-6 ROM displays in its own service tests, where the runtime evidence checks each of them.
``system11_record`` builds the definition from this module, ``system11_spatial`` the positions and
``system11_service_evidence`` the runtime evidence.

Jokerz! is ``INITGAME(jokrz, GEN_S11B2, s11_dispS11b2, 12, FLIP_SWNO(58,57), S11_LOWALPHA|S11_DISPINV, S11_MUXSW2)``: the A/C select
relay is solenoid 12, its state is copied into switch 2, and the cabinet flipper buttons into the lane-change switches 58 and 57.
"""

from __future__ import annotations

from urllib.parse import quote

SLUG = "jokerz"
MACHINE_ID = "williams.jokerz.1988"
MACHINE = {"name": "Jokerz!", "manufacturer": "Williams", "year": 1988, "model_number": "567", "ipdb_id": 1308, "opdb_id": "Gry3j-Mq1Oe"}
GAME = "jokrz_l6"
HARDWARE_GENERATION = "0x200"
CPU_BOARD = "System 11B CPU board (D-11883-567)"
AUX_BOARD = "D-12247-559 Aux Power Driver Board"
KNOWLEDGE = "knowledge/williams/jokerz-1988.md"
FLIP_SWNO = (58, 57)
FLIP_SWNO_TEXT = "FLIP_SWNO(58,57)"
MUXSW2 = True

REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG = f"pinmame.catalog.{REVISION[:12]}"
CORE = f"pinmame.core.{REVISION[:12]}"
MANUAL = "manual.williams.jokerz.1988"
SECTION_3 = "manual.williams.jokerz.1988.section-3"
IPDB = "ipdb.1308"
FLYER = "flyer.williams.jokerz.1988"
RUNTIME_SOURCE = "runtime.jokerz.l6-service-and-mechanisms"
RUNTIME_L3 = "runtime.jokerz.l3-service-tests"
SCRIPT = "vpx-script.jokerz.vpw-1-3-1"
TABLE = "vpx-table.jokerz.vpw-1-3-1"
EXTRACTION = "vpx-extraction.jokerz.vpw-1-3-1"
PHOTOS = "photographs.jokerz.owners"

ROM_ARCHIVE_SHA256 = {
	"jokrz_l6": "fbd20bf08f258b1fc858be06c92ad269e0a128507917419169c9c508c61536b5",
	"jokrz_l3": "ad812212e1cbdb113a6c17e25342d58d5605b6ebfb5b44a5f15360e80bcb6bbd",
}

# ---------------------------------------------------------------- what the ROM displays

ROM_SWITCH_NAMES = {
	1: "PLUMB TILT", 2: "A/C RELAY C-SIDE", 3: "CREDIT BUTTON", 4: "RIGHT COIN SW.", 5: "CENTER COIN SW.", 6: "LEFT COIN SW.", 7: "SLAM TILT", 8: "HI. SCORE RESET",
	9: "PLAYFIELD TILT", 10: "OUTHOLE", 11: "TROUGH 1 BALL", 12: "TROUGH 2 BALLS", 13: "TROUGH 3 BALLS", 14: "SHOOTER LANE", 15: "RAMP UP", 16: "RAMP DOWN",
	17: "LANE \"B\" OF BET", 18: "LANE \"E\" OF BET", 19: "LANE \"T\" OF BET", 20: "LEFT OUTLANE", 21: "LEFT RETURN", 22: "RIGHT RETURN", 23: "RIGHT OUTLANE", 24: "DOUBLE SCORES",
	25: "B.L. D.T. (TOP)", 26: "B.L. D.T. (MIDDLE)", 27: "B.L. D.T. (BOTTOM)", 28: "UPR. PLYFLD. ACE", 29: "UPR. PLYFLD. KING", 30: "UPR. PLYFLD. QUEEN", 31: "UPR. PLYFLD. JACK",
	32: "UPR. PLYFLD. 10", 33: "NOT USED", 34: "NOT USED", 35: "NOT USED", 36: "B.R. D.T. (TOP)", 37: "B.R. D.T. (MIDDLE)", 38: "B.R. D.T. (BOTTOM)", 39: "NOT USED", 40: "NOT USED",
	41: "T.L. D.T. (TOP)", 42: "T.L. D.T. (MIDDLE)", 43: "T.L. D.T. (BOTTOM)", 44: "T.L. KICKER", 45: "L. LOCK (1 BALL)", 46: "L. LOCK (2 BALLS)", 47: "T.R. EJECT", 48: "SPINNER",
	49: "LEFT RAMP", 50: "RIGHT RAMP", 51: "NOT USED", 52: "RAISE RAMP", 53: "10 POINTS (T.R.)", 54: "NOT USED", 55: "NOT USED", 56: "10 POINTS (B.R.)", 57: "RIGHT FLIPPER",
	58: "LEFT FLIPPER", 59: "BACKGLS. WHEEL H.", 60: "LEFT JET", 61: "RIGHT JET", 62: "BOTTOM JET", 63: "LEFT SLING", 64: "RIGHT SLING",
}
ROM_LAMP_NAMES = {
	1: "BONUS 1K (LEFT)", 2: "BONUS 1K", 3: "BONUS 1K", 4: "BONUS 1K (RIGHT)", 5: "BONUS 5K", 6: "BONUS 10K (B.L.)", 7: "BONUS 10K (B.R.)", 8: "BONUS 10K (T.L.)", 9: "BONUS 10K (T.R.)",
	10: "BONUS 50K", 11: "2X", 12: "3X", 13: "4X", 14: "5X", 15: "6X", 16: "7X", 17: "LANE \"B\" OF BET", 18: "LANE \"E\" OF BET", 19: "LANE \"T\" OF BET", 20: "LEFT OUTLANE",
	21: "LEFT RETURN", 22: "RIGHT RETURN", 23: "RIGHT OUTLANE", 24: "DOUBLE SCORES", 25: "B.L. DROP TARGET", 26: "B.R. DROP TARGET", 27: "T.L. DROP TARGET", 28: "UPR. PLYFLD. ACE",
	29: "UPR. PLYFLD. KING", 30: "UPR. PLYFLD. QUEEN", 31: "UPR. PLYFLD. JACK", 32: "UPR. PLYFLD. 10", 33: "SPINNER 3K", 34: "DRAW POKER", 35: "SPECIAL", 36: "1 BELL", 37: "2 BELLS",
	38: "3 BELLS", 39: "4 BELLS", 40: "5 BELLS", 41: "HEARTS", 42: "SPADES", 43: "CLUBS", 44: "DIAMONDS", 45: "LEFT RAMP", 46: "RIGHT RAMP", 47: "LEFT JET'S 10K", 48: "RIGHT JET'S 10K",
	49: "JACKPOT", 50: "DEAL AGAIN", 51: "UPR. PLYFLD. ILL. L", 52: "UPR. PLYFLD. ILL.", 53: "UPR. PLYFLD. ILL.", 54: "UPR. PLYFLD. ILL.", 55: "UPR. PLYFLD. ILL.", 56: "UPR. PLYFLD. ILL. R",
	**{56 + step: f"BACKGLS. {step / 2:.1f} MIL." for step in range(1, 9)},
}
# Coil Test step: (name of the A-side or only load, name of the C-side load)
ROM_COIL_NAMES = {
	1: ("OUTHOLE", "F.L. UPR. L. /JO"), 2: ("TROUGH", "F.L. UPR. L2./KE"), 3: ("B.L. DROP TARGET", "F.L. UPR. R2./R"), 4: ("B.R. DROP TARGET", "F.L. UPR. R. /Z"),
	5: ("T.L. KICKER", "F.L. DBL. YER SCR."), 6: ("T.L. DROP TARGET", "F.L. T.L. D.T./TOP JOK"), 7: ("B.L. KICKER", "F.L. B.L. D.T./MID JOK"), 8: ("KNOCKER", "F.L. B.R. D.T./BOT JOK"),
	9: ("F.L.ON CENTER RAMP", ""), 10: ("PLAYFIELD G.I.", ""), 11: ("F.L. WHEEL", ""), 12: ("A/C SELECT", ""), 13: ("WHEEL COIL B", ""), 14: ("WHEEL COIL A", ""), 15: ("CENTER RAMP", ""),
	16: ("T.R. EJECT", ""), 17: ("LEFT JET", ""), 18: ("LEFT SLING", ""), 19: ("RIGHT JET", ""), 20: ("RIGHT SLING", ""), 21: ("BOTTOM JET", ""), 22: ("F.L. RAMP/JACKPOT", ""),
}
FLIPPER_COLUMN = {82: 57, 84: 58}

# ---------------------------------------------------------------- Switch-Matrix Table (PDF 93) and Switches list (PDF 66)

SWITCH_MATRIX = {
	1: "Plumb Bob Tilt", 2: "C Side Power A/C Relay", 3: "Credit Button", 4: "Left Coin Chute", 5: "Center Coin Chute", 6: "Right Coin Chute", 7: "Slam Tilt", 8: "High Score Reset",
	9: "Playfield Tilt", 10: "Outhole", 11: "Ball Trough #1", 12: "Ball Trough #2", 13: "Ball Trough #3", 14: "Ball Shooter", 15: "Ramp UP", 16: "Ramp DOWN",
	17: "B of BET", 18: "E of BET", 19: "T of BET", 20: "Left Outlane", 21: "Left Return Lane", 22: "Right Return Lane", 23: "Right Outlane", 24: "Double Score Target",
	25: "BL 3-Bank DT (top)", 26: "BL 3-Bank DT (mid)", 27: "BL 3-Bank DT (bottom)", 28: "Ace UPF", 29: "King UPF", 30: "Queen UPF", 31: "Jack UPF", 32: "10 UPF",
	33: "", 34: "", 35: "", 36: "BR 3-Bank DT (top)", 37: "BR 3-Bank DT (mid)", 38: "BR 3-Bank DT (bottom)", 39: "", 40: "",
	41: "TL 3-Bank DT (top)", 42: "TL 3-Bank DT (mid)", 43: "TL 3-Bank DT (bottom)", 44: "TL Kicker", 45: "Left Lock 1 Ball", 46: "Left Lock 2 Balls", 47: "TR Eject", 48: "Spinner",
	49: "Left Ramp Score", 50: "Right Ramp Score", 51: "", 52: "Ramp RAISE", 53: "10 pt (TR)", 54: "", 55: "", 56: "10 pt (BR)",
	57: "Lane Change Right", 58: "Lane Change Left", 59: "Draw Poker Home Backglass", 60: "Left Jet Bumper", 61: "Right Jet Bumper", 62: "Lower Jet Bumper", 63: "BL Kicker (\"sling\")", 64: "BR Kicker (\"sling\")",
}
# address: (part number, description); a position the list marks Not Used has neither
SWITCH_LIST = {
	1: ("", "Plumb Bob Tilt"), 2: ("5580-09555-01", "C Side Power/A-C Relay"), 3: ("SW-1A-126", "Credit Button"), 4: ("27-1092", "R Coin Chute (USA)"), 5: ("", "Center Coin Chute"),
	6: ("27-1092", "L Coin Chute (USA)"), 7: ("27-1066", "Slam Tilt"), 8: ("27-1008", "High Score Reset*"), 9: ("B-8306-1", "Playfield Tilt"), 10: ("5647-12133-12", "Outhole"),
	11: ("5647-12073-08", "Ball Trough 1 (right)"), 12: ("5647-09957-00", "Ball Trough 2 (center)"), 13: ("5647-09957-00", "Ball Trough 3 (left)"), 14: ("5647-12073-04", "Ball Shooter Lane"),
	15: ("5647-12073-07", "Ramp UP"), 16: ("5647-12073-15", "Ramp DOWN"),
	**{address: ("5647-12073-19", name) for address, name in ((17, "B (of BET)"), (18, "E (of BET)"), (19, "T (of BET)"), (20, "Left Outlane (drain)"), (21, "Left Return Lane"), (22, "Right Return Lane"), (23, "Right Outlane (drain)"))},
	24: ("B-12001-4", "Double Score Tgt"), **{base + index: ("p/o C-11318-1", f"{bank} 3-Bank Dr Tgt ({place})") for base, bank in ((25, "BL"), (36, "BR"), (41, "TL")) for index, place in enumerate(("top", "mdl", "lwr"))},
	28: ("5647-12073-01", "Ace (UPF)"), 29: ("5647-12073-01", "King (UPF)"), 30: ("5647-12073-01", "Queen (UPF)"), 31: ("5647-12073-01", "Jack (UPF)"), 32: ("5647-12073-01", "10 (UPF)"),
	**{address: ("", "Not Used") for address in (33, 34, 35, 39, 40, 51, 54, 55)},
	44: ("5647-12133-01", "TL Kicker"), 45: ("5647-12133-01", "Left Lock 1 Ball"), 46: ("5647-12073-19", "Left Lock 2 Balls"), 47: ("5647-12133-11", "TR Eject"), 48: ("5647-12133-08", "Spinner"),
	49: ("5647-12073-13", "Left Ramp Score"), 50: ("5647-12073-13", "Right Ramp Score"), 52: ("B-11854-4", "Ramp RAISE"), 53: ("B-4834-K", "10 pt (TR)"), 56: ("B-4834-K", "10 pt (BR)"),
	57: ("", "R Flipper Lane Change**"), 58: ("", "L Flipper Lane Change**"), 59: ("", "Not Used"), 60: ("B-12030-2", "Left Jet Bumper"), 61: ("B-12030-2", "Right Jet Bumper"), 62: ("B-12030-2", "Lower Jet Bumper"),
	63: ("", "BL Kicker***"), 64: ("", "BR Kicker***"),
}
UNUSED_SWITCHES = frozenset({33, 34, 35, 39, 40, 51, 54, 55})
OPTIONAL_SWITCHES = frozenset({5})
SWITCH_LABELS = {
	**{address: name for address, name in SWITCH_MATRIX.items() if name}, 2: "A/C Relay C-Side Power", 4: "Right Coin Chute", 6: "Left Coin Chute", 11: "Ball Trough 1 (Right)", 12: "Ball Trough 2 (Center)",
	13: "Ball Trough 3 (Left)", 14: "Ball Shooter Lane", 15: "Center Ramp Up", 16: "Center Ramp Down", 17: "Top Lane B (of BET)", 18: "Top Lane E (of BET)", 19: "Top Lane T (of BET)",
	**{base + index: f"{bank} 3-Bank Drop Target ({place})" for base, bank in ((25, "Bottom Left"), (36, "Bottom Right"), (41, "Top Left")) for index, place in enumerate(("Top", "Middle", "Bottom"))},
	28: "Upper Playfield Ace Lane", 29: "Upper Playfield King Lane", 30: "Upper Playfield Queen Lane", 31: "Upper Playfield Jack Lane", 32: "Upper Playfield Ten Lane", 44: "Top Left Kicker", 45: "Left Lock, First Ball",
	46: "Left Lock, Second Ball", 47: "Top Right Eject", 52: "Raise Ramp Target", 53: "10 Points (Top Right)", 56: "10 Points (Bottom Right)", 57: "Right Flipper Lane Change", 58: "Left Flipper Lane Change",
	59: "Draw Poker Wheel Home", 63: "Left Kicker (Sling)", 64: "Right Kicker (Sling)",
}
SWITCH_TYPES = {1: "tilt", 2: "other", 3: "button", 7: "tilt", 8: "button", 9: "tilt", 57: "opto", 58: "opto", 59: "opto", **dict.fromkeys((25, 26, 27, 36, 37, 38, 41, 42, 43), "opto")}
SWITCH_ROLES = {57: "cabinet.flipper", 58: "cabinet.flipper", 59: "cabinet.backbox-toy"}
SWITCH_ELSEWHERE = {2: "internal_nonvisual", 57: "cabinet_or_service", 58: "cabinet_or_service", 59: "cabinet_or_service"}

_COINS = (
	"The matrix page prints 4 as the left chute and 6 as the right one, but the Switches list, the cabinet wiring diagram (PDF 72) and the ROM's own names all give 4 to the right and 6 to the "
	"left chute, so the label follows those three."
)
_DROPS = (
	"One of the three opto switches of the C-11318-1 3-Bank Drop Target Opto Board, whose schematic (PDF 73) gives each target an output transistor: the matrix sees that transistor, not the beam. "
	"The retained script closes the switch when the target drops and opens it when the bank is reset."
)
_LOCK = "The BL Locking Kickbig holds up to two balls for Multi-Ball: the first rests here on 45, the second behind it on 46."
SWITCH_NOTES = {
	2: (
		"jokrzGameData sets S11_MUXSW2, so pinned SWITCH_UPDATE(s11) overwrites this switch with the state of solenoid 12 on every update: a recreation reads it and never drives it. It is a contact of the "
		"A/C select relay that closes when the relay feeds the C side. The C-Side Test shows \"C-SIDE\" while it follows the relay."
	),
	4: _COINS, 6: _COINS,
	5: "A domestic game ships without a centre coin mechanism (the list prints \"Not Used (USA)\" as its part number), so the input is optional.",
	8: "The list's footnote: the part number is for the entire Diagnostic Switch Assembly, which includes the High Score Reset switch.",
	9: "The manual's Game Operation: its first closure loses the ball in play, like the third closure of the plumb bob. In the gameplay run it dropped the enable 23 and the display showed \"TILT\". It takes no playfield placement because it is a tilt contact, not a ball sensor.",
	10: "With 10 held from power-up (run boot-outhole-l6) the ROM kicked the outhole every 1.96-2.18 s.",
	11: "The trough holds the game's three balls; the right-hand ball, next to be served, rests on this switch. Ball Release (2) feeds it to the shooter lane.",
	12: "The middle one of the three trough switches. Its wire reaches over the ball slot from below.",
	13: "The left one of the three trough switches, where a third ball rests.",
	15: (
		"Closed while the centre ramp is raised. Callouts 15 and 16 of the manual's Switches drawing are the wrong way round: the wire colours on three photographed undersides put the WHT-VIO switch (15) at "
		"the front of the ramp opening, beside the hinge, and the WHT-GRY one (16) at its rear. The parts list of the Ramp Lifting Motor Assembly (PDF 56), which sits at the front, "
		"has a 5647-12073-07 switch, the part that the Switches list gives to 15. In the gameplay run its closure stopped the ramp motor (15) within 0.1 s."
	),
	16: (
		"Closed while the centre ramp is down. See switch 15 for the swapped callouts. The ROM drives the ramp motor at power-up, and with neither ramp switch changing it stopped only after about 22 s."
	),
	24: "The standup target to the rear and left of the jet bumpers, beside the B-E-T lanes. In the gameplay run it scored 10,000.",
	44: "With 44 held from power-up (run boot-top-left-kicker-l6) the ROM fired its kicker (5) every 1.86-2.02 s.",
	45: _LOCK, 46: _LOCK + " The second ball starts Multi-Ball.",
	47: "The Draw Poker eject hole. A ball here turns the backbox card wheel before the ROM kicks it out.",
	48: "In the gameplay run a turn scored 100; lamp 33 is printed \"Spinners 3,000\".",
	49: "Under a wire that hangs over the left ramp near the rear of the playfield.", 50: "Under a wire that hangs over the right ramp near the rear of the playfield.",
	52: "The target behind the centre drawbridge ramp, which a ball reaches over the lowered ramp; a hit raises the ramp.",
	53: "A leaf switch behind the rubber at the top right.", 56: "A leaf switch behind the rubber at the right, above the return lanes.",
	57: "An optotransistor on the Backbox Interconnect Board (the list's footnote; 2U3 on the power wiring diagram) that follows the right flipper circuit.",
	58: "An optotransistor on the Backbox Interconnect Board (the list's footnote; 2U2 on the power wiring diagram) that follows the left flipper circuit.",
	59: (
		"The home opto of the backbox Draw Poker wheel, on its D-12045 Wheel Opto Positioner board; the Switches list prints 59 \"Not Used\", while the matrix page names it and the board's schematic and the "
		"Wheel Test describe it. The Wheel Test shows \"H\" on the player 4 display while 59 is 0 and none while it is 1 (runs wheel-test-59-0-l6 and wheel-test-59-1-l6); the manual says that \"H\" means the home "
		"switch is open or the opto interrupted."
	),
	60: "", 61: "", 62: "",
	**dict.fromkeys((63, 64), "The Switches list prints no part number and footnotes the paired kicker actuating switch (A-4834-H; B-8734-1), a separate contact without a matrix address."),
	**dict.fromkeys((25, 26, 27, 36, 37, 38, 41, 42, 43), _DROPS),
}
SWITCH_NOTES = {address: text for address, text in SWITCH_NOTES.items() if text}
SWITCH_SCRIPT = {
	1: "vpmNudge.TiltSwitch = swTilt (line 179), which S11.VBS defines as 1",
	10: "Drain_Hit pulses 10 (line 627)", 15: "the ramp timer closes 15 at the raised stop and opens it when the ramp leaves it (lines 508 and 513)",
	16: "InitCenterRamp closes 16 (line 483); the ramp timer opens it when the ramp rises and closes it at the lowered stop (lines 503 and 520)",
	24: "sw24_Hit pulses 24 (line 829)", 44: "the cvpmSaucer bsLEject on the sw44 kicker", 45: "sw45_Hit closes 45 and enables the sw46 kicker (line 648); SolBLKicker opens it",
	46: "sw46_Hit closes 46 (line 651); SolBLKicker opens it", 47: "sw47_Hit (line 316) at the top right eject", 48: "sw48_Spin pulses 48 (line 834)", 52: "sw52_Hit pulses 52 (line 830)",
	53: "sw53_Hit pulses 53 (line 700)", 56: "sw56_Hit pulses 56 (line 701)", 59: "the card wheel's stepper model closes 59 over its home positions (lines 186-212)",
	60: "Bumper1_Hit pulses 60 (line 706)", 61: "Bumper2_Hit pulses 61 (line 716)", 62: "Bumper3_Hit pulses 62 (line 726)", 63: "LeftSlingShot_Slingshot pulses 63 (line 682)", 64: "RightSlingShot_Slingshot pulses 64 (line 662)",
	**{address: f"sw{address}_Hit and sw{address}_UnHit (lines 602-607)" for address in (11, 12, 13)},
	**{address: f"sw{address}_Hit and sw{address}_UnHit (lines 737-782)" for address in (14, 17, 18, 19, 20, 21, 22, 23, 28, 29, 30, 31, 32, 49, 50)},
	**{address: f"Sw{address}_Hit drops the target through DTHit {address} (lines 788-798)" for address in (25, 26, 27, 36, 37, 38, 41, 42, 43)},
}
FLIPPER_KEYS = {
	"left": "The retained script passes the flipper keys to S11.VBS vpmKeyDown and vpmKeyUp (lines 372 and 395), which set Controller.Switch(swLLFlip) with swLLFlip = 84.",
	"right": "The retained script passes the flipper keys to S11.VBS vpmKeyDown and vpmKeyUp (lines 372 and 395), which set Controller.Switch(swLRFlip) with swLRFlip = 82.",
}
FLIPPER_BUTTON = "SW-10A-48"
FLIPPER_COILS = "FL 11630/50VDC"
FLIPPER_CALLBACKS = "The retained script binds SolCallback(sLRFlipper) and SolCallback(sLLFlipper) (lines 557-558)."
DIP_NOTE = " The manual's ROM and Jumper Table (PDF 2) prints W7 among the jumpers fitted for JOKERZ."
GAME_ON_NOTE = "In the gameplay run it rose 0.08 s after the Credit Button and fell at the first playfield-tilt closure (9); the ROM also holds it during its diagnostic tests."

# ---------------------------------------------------------------- Lamp-Matrix Table (PDF 93) and Lamps list (PDF 69)

LAMP_MATRIX = {
	1: "BONUS (left) 1K", 2: "BONUS 1K", 3: "BONUS 1K", 4: "BONUS (right) 1K", 5: "BONUS 5K", 6: "BONUS 10K (BL)", 7: "BONUS 10K (BR)", 8: "BONUS 10K (TL)", 9: "BONUS 10K (TR)", 10: "BONUS 50K",
	11: "2X", 12: "3X", 13: "4X", 14: "5X", 15: "6X", 16: "7X", 17: "B of BET", 18: "E of BET", 19: "T of BET", 20: "Left Outlane", 21: "L Return Lane", 22: "R Return Lane", 23: "Right Outlane",
	24: "Double Scores (when Flashing)", 25: "Drop Target (BL)", 26: "Drop Target (BR)", 27: "Drop Target (TL)", 28: "Ace UPF", 29: "King UPF", 30: "Queen UPF", 31: "Jack UPF", 32: "10 UPF",
	33: "Spinners 3,000", 34: "Draw Poker", 35: "Special", 36: "1 Bell", 37: "2 Bells", 38: "3 Bells", 39: "4 Bells", 40: "5 Bells Lites Special", 41: "Hearts", 42: "Spades", 43: "Clubs", 44: "Diamonds",
	45: "Left Ramp", 46: "Right Ramp", 47: "Left Jet's 10K", 48: "Right Jet's 10K", 49: "JACKPOT **", 50: "DEAL AGAIN", 51: "UPF Illum (left)", 52: "UPF Illum", 53: "UPF Illum", 54: "UPF Illum", 55: "UPF Illum",
	56: "UPF Illum (right)", 57: "0.5 Million Jackpot (BG)", 58: "1.0 Million Jackpot (BG)", 59: "1.5 Million Jackpot (BG)", 60: "2.0 Million Jackpot (BG)", 61: "2.5 Million Jackpot (BG)",
	62: "3.0 Million Jackpot (BG)", 63: "3.5 Million Jackpot (BG)", 64: "4.0 Million Jackpot (BG)",
}
LAMP_LIST = {20: "L Outlane", 23: "R Outlane", 24: "Double Scores w/Flashing", 32: "Ten (UPF)"}
LAMP_LABELS = {
	1: "Bonus 1K (Left)", 2: "Bonus 1K (Second from Left)", 3: "Bonus 1K (Third from Left)", 4: "Bonus 1K (Right)", 5: "Bonus 5K", 6: "Bonus 10K (Bottom Left)", 7: "Bonus 10K (Bottom Right)", 8: "Bonus 10K (Top Left)",
	9: "Bonus 10K (Top Right)", 10: "Bonus 50K", **{number: f"Bonus {number - 9}X" for number in range(11, 17)}, 17: "Top Lane B (of BET)", 18: "Top Lane E (of BET)", 19: "Top Lane T (of BET)", 20: "Left Outlane",
	21: "Left Return Lane", 22: "Right Return Lane", 23: "Right Outlane", 24: "Double Scores", 25: "Bottom Left Drop Targets", 26: "Bottom Right Drop Targets", 27: "Top Left Drop Targets",
	28: "Upper Playfield Ace", 29: "Upper Playfield King", 30: "Upper Playfield Queen", 31: "Upper Playfield Jack", 32: "Upper Playfield Ten", 33: "Spinner 3,000", 34: "Draw Poker", 35: "Special",
	36: "1 Bell", 37: "2 Bells", 38: "3 Bells", 39: "4 Bells", 40: "5 Bells Lites Special", 41: "Hearts", 42: "Spades", 43: "Clubs", 44: "Diamonds", 45: "Left Ramp", 46: "Right Ramp", 47: "Left Jets 10K",
	48: "Right Jets 10K", 49: "Jackpot", 50: "Deal Again", 51: "Upper Playfield Illumination 1 (Left)", 52: "Upper Playfield Illumination 2", 53: "Upper Playfield Illumination 3", 54: "Upper Playfield Illumination 4",
	55: "Upper Playfield Illumination 5", 56: "Upper Playfield Illumination 6 (Right)", **{56 + step: f"Backglass Jackpot {step / 2:.1f} Million" for step in range(1, 9)},
}
_CARD = "Its window lies under the playing card on the clear upper playfield. "
LAMP_NOTES = {
	28: _CARD, 29: _CARD, 30: _CARD,
	31: _CARD + "Callouts 31 and 32 of the Lamps drawing are the wrong way round: the printed cards, the switch callouts and the ROM's names put the Jack fourth and the Ten fifth from the left.",
	32: _CARD + "See lamp 31 for the swapped callouts.",
	49: "The matrix page's two asterisks stand for two lamps: two sockets share the insert, as the photographed undersides show.",
	**dict.fromkeys(range(51, 57), "One of the six lamps of the 5768-12335-00 lamp board under the front edge of the upper playfield."),
}
LAMP_QUANTITY = {49: 2}
BACKGLASS_LAMPS = frozenset(range(57, 65))
UNUSED_LAMPS: frozenset[int] = frozenset()

# ---------------------------------------------------------------- Solenoid Table (PDF 2) and Solenoids/Flashers list (PDF 65)


def _pair(number, a, a_wire, cpu, cpu_wire, load_a, driver, a_part, c, c_wire, load_c, c_part, c_quantity):
	return {
		f"{number:02d}A": {"name": a, "type": "Switched", "wire": a_wire, "cpu": cpu, "cpu_wire": "", "load": load_a, "driver": driver, "part": a_part},
		f"{number:02d}C": {"name": c, "type": "Switched", "wire": c_wire, "cpu": "", "cpu_wire": cpu_wire, "load": load_c, "driver": driver, "part": c_part, "quantity": c_quantity},
	}


def _single(number, name, kind, wire, cpu, load, driver, part, quantity=""):
	return {f"{number:02d}": {"name": name, "type": kind, "wire": wire, "cpu": cpu, "load": load, "driver": driver, "part": part, "quantity": quantity}}


_C, _S = "Controlled", "Special"
SOLENOID_TABLE = {
	**_pair(1, "Outhole Kicker", "Vio-Brn", "1P11-1", "Gry-Brn", "5J1-9:5J4-9", "Q33", "AE-23-800", "Left UPF/\"JO\" (I) Flashers", "Blk-Brn", "5J5-9", "#906/#89 flashlamps", "1p,1i"),
	**_pair(2, "Ball Release (Shtr Lane Feeder)", "Vio-Red", "1P11-3", "Gry-Red", "5J1-7:5J4-8", "Q25", "AE-23-800", "UPF/\"KE\" (I) Flashers", "Blk-Red", "5J5-8", "#906/#89 flashlamps", "1p,1i"),
	**_pair(3, "Bottom Left 3-Bank Dr Tgt", "Vio-Orn", "1P11-4", "Gry-Orn", "5J1-6:5J4-7", "Q32", "AE-26-1200", "UPF/\"RZ\" (I) Flashers", "Blk-Orn", "5J5-7", "#906/#89 flashlamps", "1p,1i"),
	**_pair(4, "Bottom Right 3-Bank Dr Tgt", "Vio-Yel", "1P11-5", "Gry-Yel", "5J1-5:5J4-6", "Q24", "AE-26-1200", "Right UPF/\"!\" (I) Flashers", "Blk-Yel", "5J5-5", "#906/#89 flashlamps", "1p,1i"),
	**_pair(5, "Top Left Kicker", "Vio-Grn", "1P11-6", "Gry-Grn", "5J1-4:5J4-5", "Q31", "AE-23-800", "DOUBLE SCORE (I) Flashers", "Blk-Grn", "5J5-4", "#89 flashlamps", "3i"),
	**_pair(6, "Top Left 3-bank Dr Tgt", "Vio-Blu", "1P11-7", "Gry-Blu", "5J1-3:5J4-4", "Q23", "AE-26-1200", "TL Dr Tgt/Top Jokers (I) Flashers", "Blk-Blu", "5J5-3", "#906/#89 flashlamps", "1p,1i"),
	**_pair(7, "Bottom Left Locking Kicker", "Vio-Blk", "1P11-8", "Gry-Vio", "5J1-2:5J4-2", "Q30", "AE-26-1500", "BL Dr Tgt/Mid Jokers (I) Flashers", "Blk-Vio", "5J5-2", "#906/#89 flashlamps", "1p,1i"),
	**_pair(8, "Knocker", "Vio-Gry", "1P11-9", "Gry-Blk", "5J1-1:5J4-1", "Q22", "AE-26-1200", "BR Dr Tgt/Lwr Jokers (I) Flashers", "Blk-Gry", "5J5-1", "#906/#89 flashlamps", "1p,1i"),
	**_single(9, "On Cntr Ramp/Jackpot (I) Flasher", _C, "Brn-Blk", "1P12-1", "5J2-9:5J6-9:2J4-3", "Q17", "#906/#89 flashlamp", "2p,1i"),
	**_single(10, "Playfield/Insert Gnl Illum Relays", _C, "Brn-Red", "1P12-2", "5J2-8:5J6-8:2J4-5", "Q9", "5580-12145-01"),
	**_single(11, "Wheel (I) Flashers", _C, "Brn-Orn", "1P12-4", "5J2-6:5J6-7:2J4-6", "Q16", "#89 flashlamps", "4i"),
	**_single(12, "A/C Select Relay", _C, "Brn-Yel", "1P12-5", "5J2-5", "Q8", "5580-09555-01"),
	**_single(13, "Wheel Coil B (I)", _C, "Brn-Grn", "1P12-6", "5J2-4:5J6-5", "Q15", "14-7948"),
	**_single(14, "Wheel Coil A (I)", _C, "Brn-Blu", "1P12-7", "5J2-4:5J6-3", "Q7", "14-7948"),
	**_single(15, "Cntr Ramp Motor", _C, "Brn-Vio", "1P12-8", "5J2-2:5J6-2", "Q14", "14-7944"),
	**_single(16, "TR Eject", _C, "Brn-Gry", "1P12-9", "5J2-1:5J6-1", "Q6", "AE-23-800"),
	**_single(17, "Left Jet Bumper", f"{_S} #1", "Blu-Brn", "1P19-7", "5J3-7:5J7-7", "Q75", "AE-23-800"),
	**_single(18, "Left Kicker (\"sling\")", f"{_S} #2", "Blu-Red", "1P19-4", "5J3-6:5J7-6", "Q71", "AE-26-1500"),
	**_single(19, "Right Jet Bumper", f"{_S} #3", "Blu-Orn", "1P19-3", "5J3-3:5J7-3", "Q73", "AE-23-800"),
	**_single(20, "Right Kicker (\"sling\")", f"{_S} #4", "Blu-Yel", "1P19-6", "5J3-4:5J7-5", "Q69", "AE-26-1500"),
	**_single(21, "Lower Jet Bumper", f"{_S} #5", "Blu-Grn", "1P19-8", "5J3-2:5J7-2", "Q77", "AE-23-800"),
	**_single(22, "In Cntr Ramp Flasher", f"{_S} #6", "Blu-Blk", "1P19-9", "5J3-1:5J7-1", "Q79", "#906 flashlamp", "2p"),
}
# row: (part number, description)
SOLENOID_LIST = {
	"01A": ("AE-23-800", "Outhole Kicker"), "01C": ("#906/89 Flashlamps", "Left UPF/\"JO\" Flashers"), "02A": ("AE-23-800", "Ball Shooter Lane Feeder"), "02C": ("#906/89 Flashlamps", "UPF/\"KE\" Flashers"),
	"03A": ("AE-26-1200", "BL 3-Bank Drop Target"), "03C": ("#906/89 Flashlamps", "UPF/\"RZ\" Flashers"), "04A": ("AE-26-1200", "BR 3-Bank Drop Target"), "04C": ("#906/89 Flashlamps", "Rt UPF/\"!\" Flashers"),
	"05A": ("AE-23-800", "Top Left Kickbig"), "05C": ("#89 Flashlamps", "DOUBLE-SCORE Flashers"), "06A": ("AE-26-1200", "TL 3-Bank Drop Target"), "06C": ("#89/906 Flashlamps", "TL Dr Tgt/Top Jokers Flashers"),
	"07A": ("AE-26-1500", "BL Locking Kickbig"), "07C": ("#906/89 Flashlamps", "BL Dr Tgt/Mid Jokers Flashers"), "08A": ("AE-26-1200", "Knocker"), "08C": ("#906/89 Flashlamps", "BR Dr Tgt/Lwr Jokers Flashers"),
	"09": ("#906/89 Flashlamps", "Cntr Ramp/Jackpot Flashers"), "10": ("5580-12145-01", "P'fld/Inst Bd Gen Illumin Relays*"), "11": ("#89 Flashlamps", "Wheel Flashers"), "12": ("5580-09555-01", "Solenoid A/C Select Relay**"),
	"13": ("14-7948", "Wheel (Coil B)"), "14": ("14-7948", "Wheel (Coil A)"), "15": ("14-7944", "Center Ramp Motor"), "16": ("AE-23-800", "TR Eject"), "17": ("AE-23-800", "Left Jet Bumper"),
	"18": ("AE-26-1500", "Left Kicker (\"Sling\")"), "19": ("AE-23-800", "Right Jet Bumper"), "20": ("AE-26-1500", "Right Kicker (\"Sling\")"), "21": ("AE-23-800", "Lower Jet Bumper"), "22": ("#906 Flashlamps", "Lifter Ramp Flashers"),
}
SOLENOID_LABELS = {
	1: "Outhole Kicker", 2: "Ball Release", 3: "Bottom Left 3-Bank Reset", 4: "Bottom Right 3-Bank Reset", 5: "Top Left Kicker", 6: "Top Left 3-Bank Reset", 7: "Bottom Left Locking Kicker", 8: "Knocker",
	9: "Center Ramp and Jackpot Flashers", 10: "Playfield and Insert G.I. Relays", 11: "Wheel Flashers", 12: "Solenoid A/C Select Relay", 13: "Wheel Stepper Coil B", 14: "Wheel Stepper Coil A", 15: "Center Ramp Motor",
	16: "Top Right Eject", 17: "Left Jet Bumper", 18: "Left Kicker (Sling)", 19: "Right Jet Bumper", 20: "Right Kicker (Sling)", 21: "Lower Jet Bumper", 22: "Ramp Lifter Flashers",
	25: "Left Upper Playfield and JO Flashers", 26: "Upper Playfield and KE Flashers", 27: "Upper Playfield and RZ Flashers", 28: "Right Upper Playfield and Exclamation Flashers", 29: "Double Score Flashers",
	30: "Top Left Drop Target and Top Jokers Flashers", 31: "Bottom Left Drop Target and Middle Jokers Flashers", 32: "Bottom Right Drop Target and Lower Jokers Flashers",
}
SOLENOID_KIND = {
	**dict.fromkeys((1, 2, 3, 4, 5, 6, 7, 8, 16, 17, 18, 19, 20, 21), "coil"), **dict.fromkeys((9, 11, 22, *range(25, 33)), "flasher"), 10: "gi", 12: "relay", 13: "motor", 14: "motor", 15: "motor",
}
UNUSED_SOLENOIDS: dict[int, str] = {}
# address: (bulbs on the insert board, bulbs on the playfield)
FLASHLAMPS = {9: (1, 2), 11: (4, 0), 22: (0, 2), 29: (3, 0), **dict.fromkeys((25, 26, 27, 28, 30, 31, 32), (1, 1))}
SOLENOID_ELSEWHERE = frozenset({8, 11, 13, 14, 29})
SOLENOID_ROLES = {8: ["cabinet.knocker"], 10: ["gi.playfield"], 11: ["cabinet.insert-panel"], 13: ["cabinet.backbox-toy"], 14: ["cabinet.backbox-toy"], 29: ["cabinet.insert-panel"]}
_STEPPER = (
	"One of the two stepper outputs of the backbox Draw Poker wheel (C-12036-1), through its D-12045 control board. In the Wheel Test the ROM raised 13 and 14 together and, while the wheel stepped, dropped each in turn "
	"for about 17 ms; in the gameplay run it held both on for 0.82 s, 0.65 s after the ball closed the Top Right Eject switch (47). The board takes them as levels that set the motor's phase, not as coil pulses. The Solenoid "
	"Table prints 5J2-4 for both 13 and 14, one of which is a misprint."
)
_TUBE = "The playfield bulb is one of four #906 wedge lamps standing in clear tubes at the rear of the upper playfield."
_LETTERS = " The manual gives the insert letters as \"{manual}\", the ROM's Coil Test as \"{rom}\"; the label follows the manual."
SOLENOID_NOTES = {
	1: "In the gameplay run the ROM fired it about 0.55 s after the ball closed the outhole switch (10); with 10 held from power-up it repeated every 1.96-2.18 s.",
	2: "It feeds the next ball from the trough to the shooter lane. In the gameplay run it fired at the start of the ball and, while switch 11 stayed closed, again about every 2.3 s.",
	3: "It raises all three targets of the bank (25-27). In the gameplay run it fired about 0.55 s after the third target fell and once more about 0.8 s later. With the bank held down from power-up it did not fire.",
	4: "It raises all three targets of the bank (36-38). In the gameplay run it fired about 0.55 s after the third target fell and once more about 0.8 s later. With the bank held down from power-up it did not fire.",
	5: "In the gameplay run it fired about 1.7 s after the ball closed 44. The parts list of its B-11395-1 kickbig assembly (PDF 55) prints AE-26-800; the label of the coil on a photographed underside reads AE-23-800, as both tables do.",
	6: "It raises all three targets of the bank (41-43). In the gameplay run it fired about 0.55 s after the third target fell and once more about 0.8 s later. With the bank held down from power-up it did not fire.",
	7: (
		"One kick empties the lock. In the gameplay run it fired about 3.1 s after the second ball closed 46, which started Multi-Ball; with 45 or 46 held from power-up it repeated every 1.91-2.06 s. The solenoid diagram swaps the "
		"drivers of 07 and 08 (Q30 and Q22), a difference in wiring detail only."
	),
	8: "The knocker assembly is in the cabinet.",
	9: "The two playfield bulbs are in the domes on top of the centre ramp; the third lights JACKPOT on the insert board. The list's \"09\" callout ends between the two domes.",
	10: (
		"Two relays (C-11998-1 relay boards with a 5580-12145-01), one under the playfield and one on the insert board, switch the general illumination of both; energized means G.I. off. Pinned PinMAME types the output as a "
		"reverse-acting #44 6.3 V AC bulb, so its modulated level is the brightness of the lamps. The power wiring diagram feeds the coin door lamps from the same 5.9 VAC supply through 2J10, without a relay. The manual prints no bulb count."
	),
	11: "The four bulbs light the Draw Poker wheel in the backbox.",
	12: "In the Coil Test and the C-Side Test the ROM energizes it before every C-side pulse; the contact that reports it is switch 2.",
	13: _STEPPER, 14: _STEPPER,
	15: (
		"The motor turns while the output is on and moves the centre ramp up and down through a cam and a lift arm (parts list of C-12281), so one direction serves both ways and the ROM stops it on the switch it wants. In the gameplay run Ramp RAISE (52) started it within 0.1 s "
		"and the Ramp UP switch (15) stopped it within 0.1 s; a locked ball (45) started it again and Ramp DOWN (16) stopped it. At power-up the ROM runs it even with the ramp already down, until a ramp switch changes or about 22 s have "
		"passed (runs ramp-motor-l6, boot-trough-ramp-down-l6 and boot-ramp-up-l6). Both tables print 14-7944, the parts page of the C-12281 assembly (PDF 56) 14-7941-4, an 11 RPM 24 VAC motor; a C-11902-1 relay board switches its 26 VAC."
	),
	16: "In the gameplay run it fired about 7.5 s after the ball closed 47, once the Draw Poker award had run; with 47 held from power-up it repeated every 1.80-1.97 s.",
	22: (
		"Two bulbs beside the opening of the centre ramp point into it from the left and the right. In the gameplay run they flashed while the ramp rose and during two-ball play. The solenoid diagram misprints the box as a jet bumper."
	),
	25: _TUBE, 26: _TUBE, 27: _TUBE + _LETTERS.format(manual="RZ", rom="R"), 28: _TUBE + _LETTERS.format(manual="!", rom="Z"),
	29: "Three bulbs behind DOUBLE YER SCORE on the insert board.",
	30: "The playfield bulb is in the dome above the top left drop targets.", 31: "The playfield bulb is in the dome above the bottom left drop targets.", 32: "The playfield bulb is in the dome above the bottom right drop targets.",
}
SOLENOID_SCRIPT = {
	2: "SolCallback(2) = \"SolRelease\", which kicks the sw11 kicker into the shooter lane (lines 631-637)", 3: "SolCallback(3) = \"SolBLDropTgt\"", 4: "SolCallback(4) = \"SolBRDropTgt\"", 5: "SolCallback(5) = \"bsLEject.SolOut\"",
	6: "SolCallback(6) = \"SolTLDropTgt\"", 7: "SolCallback(7) = \"SolBLKicker\", which opens 46 and 45 and kicks both balls out", 8: "SolCallback(8) plays the knocker sound", 9: "SolModCallback(9) = \"FlashSol109\"",
	10: "SolModCallback(10) = \"SolGi\", the level of every G.I. light", 11: "SolModCallback(11), the wheel flashers of the backglass", 13: "the card wheel's stepper model, .Sol2 = 13 (lines 186-212)", 14: "the card wheel's stepper model, .Sol1 = 14 (lines 186-212)",
	15: "SolCallback(15) = \"SolRamp\", which moves the ramp while on and reverses at each end stop (lines 466-552)", 16: "SolCallback(16) = \"bsREject\"", 22: "SolModCallback(22) = \"SetModLamp 122,\"",
	**{address: f"SolModCallback({address}) = \"Flash{'s' if address < 29 else 'S'}ol{address + 100}\"" for address in range(25, 33)},
}
SPECIAL_RESPONSES = {60: 17, 61: 19, 62: 21, 63: 18, 64: 20}
ATTRACT_OUTPUTS = ()

# ---------------------------------------------------------------- displays, aliases, drivers

DISPLAYS = (
	(0, 0, "upper-alphanumeric", "Upper sixteen-character alphanumeric display (players 1 and 2)", 16),
	(1, 20, "lower-alphanumeric", "Lower sixteen-character alphanumeric display (players 3 and 4)", 16),
)
_NUMBERED = [*range(1, 9), *range(10, 33), 36, 37, 38, 41, 42, 43, *range(45, 51), 52, 53, 56, *range(60, 65), *range(81, 85)]
LEGACY_ALIASES = {
	"switch": {
		**{address: () for address in _NUMBERED}, -7: ("s_advance",), -6: ("s_up_down",), -5: ("s_cpu_diagnostics",), -4: ("s_sound_diagnostics",), 1: ("s_tilt",), 2: ("s_ball_roll_tilt",), 3: ("s_start_button",),
		4: ("s_coin_3",), 5: ("s_coin_2",), 6: ("s_coin_1",), 7: ("s_slam_tilt",), 8: ("s_high_score_reset",), 81: ("s_flipper_upper_right",), 82: ("s_flipper_lower_right",), 83: ("s_flipper_upper_left",),
		84: ("s_flipper_lower_left",),
	},
	"solenoid": {
		**{address: () for address in (*range(2, 12), 15, 16, 22, *range(25, 33))}, 23: ("c_game_on",), 34: ("c_flipper_upper_right",), 36: ("c_flipper_upper_left",), 46: ("c_flipper_lower_right",), 48: ("c_flipper_lower_left",),
	},
	"lamp": {address: () for address in range(1, 65)},
}
DRIVERS = {
	"jokrz_l6": (
		"Production L-6 game ROMs (U26 jokeru26.l6, U27 jokeru27.l6) and the retained script's cGameName. All three drivers use the same jokrzGameData and the same U21, U22 and U5 sound ROMs. Every mechanism and gameplay run was "
		"made on this ROM."
	),
	"jokrz_l3": (
		"Earlier L-3 game ROMs (u26-l3.rom, u27-l3.rom) on the same game data and sound ROMs. Its Coil Test, Single Lamps and Switch Levels tests name every address like the L-6 ROM's (runtime evidence)."
	),
	"jokrz_g4": (
		"German G-4 game ROMs: the L-3 U26 with another U27 (jokerz_U27.g4), on the same game data and sound ROMs; the pinned source notes that it reports itself as G-4. The manual's ROM for German games has its own pricing and replay "
		"adjustments (53-58) on the same hardware. No archive of it was available, so it was not run."
	),
}

# ---------------------------------------------------------------- mechanisms

_R = (MANUAL, RUNTIME_SOURCE, SCRIPT, CORE)
MECHANISMS = (
	{"id": "trough", "label": "Outhole, three-ball trough and shooter lane feeder", "kind": "kicker", "actuators": [1, 2], "sensors": [10, 11, 12, 13, 14], "assembly": "B-8039-2 with C-9638-3", "refs": _R, "behavior": (
		"The game holds three balls. A drained ball rests on the outhole switch (10) until the Outhole Kicker (1) throws it into the trough, where the balls lie on 11 (right, next to be served), 12 and 13. Ball Release (2, the Shooter Lane "
		"Feeder) puts the ball on 11 into the shooter lane, where it closes 14 until it is plunged. In the gameplay run the ROM fired 2 after Start, kicked a drained ball about 0.55 s after 10 closed and repeated either coil while its switch "
		"stayed closed. With an empty trough at power-up it searches for balls once with 1, 7, 5 and 16; with 11-13 closed it does not."
	)},
	{"id": "center-ramp", "label": "Motorized centre drawbridge ramp", "kind": "motorized", "actuators": [15], "sensors": [52, 15, 16], "assembly": "C-12281", "refs": _R, "behavior": (
		"A hinged ramp in the middle of the playfield (D-12275) that an 11 RPM motor raises and lowers through a cam and a lift arm; output 15 runs the motor through a relay board. Lowered, it lies level with the playfield and a ball rolls "
		"over it onto the Ramp RAISE target (52) behind it, which raises it; raised, its rear end meets the fixed centre ramp and a ball runs up it to the lock. Ramp UP (15) and Ramp DOWN (16) are microswitches at the front and the rear of the opening. The ROM runs the motor until the switch of the wanted "
		"position closes: 52 raised it in the gameplay run, a ball in the lock (45) lowered it before the next ball was served, and a second hit on 52 raised it again. At power-up it runs the motor until a ramp switch changes, or for about "
		"22 s. The Ramp Lifter Flashers (22) flash while it moves. Adjustment 42 decides whether it lowers itself after each ball and adjustment 43 whether it lowers during Multi-Ball."
	)},
	{"id": "left-lock", "label": "Two-ball locking kickbig", "kind": "kicker", "actuators": [7], "sensors": [45, 46], "assembly": "B-11395-1", "refs": _R, "behavior": (
		"The pocket at the left above the return lanes holds up to two balls: the first closes 45, the second 46. After the first the ROM lowers the centre ramp and serves another ball; the second starts two-ball Multi-Ball, and one pulse of "
		"the Bottom Left Locking Kicker (7), about 3.1 s later in the gameplay run, throws both back into play. Adjustment 42 can keep a locked ball from game to game."
	)},
	{"id": "top-left-kicker", "label": "Top left kickbig", "kind": "kicker", "actuators": [5], "sensors": [44], "refs": _R, "behavior": (
		"A ball in the pocket at the top left closes 44, and the Top Left Kicker (5) throws it out, about 1.7 s later in the gameplay run."
	)},
	{"id": "top-right-eject", "label": "Draw Poker eject hole", "kind": "kicker", "actuators": [16], "sensors": [47], "assembly": "B-9361-R-6", "refs": _R, "behavior": (
		"A ball in the eject hole at the top right closes 47. The ROM turns the backbox Draw Poker wheel, shows its award and then ejects the ball with 16, about 7.5 s after the closure in the gameplay run."
	)},
	{"id": "draw-poker-wheel", "label": "Backbox Draw Poker wheel", "kind": "motorized", "actuators": [13, 14], "sensors": [59], "assembly": "C-12036-1", "refs": _R, "behavior": (
		"A card wheel (Carousel Wheel 03-8161) behind the backglass, turned by a 14-7948 stepper motor through the D-12045 Wheel Opto Positioner board, whose opto reports home at 59; the four Wheel Flashers (11) light it. Outputs 13 and 14 steer one winding "
		"each, so their levels set the motor's phase. The manual's Wheel Test (08) shows the last known position on player 2 and the home state (\"H\") and the step count on player 4: 1-200, or up to 256 when the home switch fails; the wheel stops "
		"on the next counterclockwise position. In the retained runs the ROM counted to 256 and reported an error with 59 held at either level, and showed \"H\" only with 59 at 0. The retained script models the wheel as a stepper mech with 14 and 13 "
		"as its two inputs. The flyer calls it a feature that awards increased score values, an extra ball or a special; adjustments 47 and 48 set how often."
	)},
	{"id": "bottom-left-drop-targets", "label": "Bottom left three-bank drop targets", "kind": "drop_target_bank", "actuators": [3], "sensors": [25, 26, 27], "assembly": "C-11223-1", "refs": _R, "behavior": (
		"Three drop targets with an opto board (C-11318-1) that closes 25, 26 and 27 as they fall. The ROM raises the bank with 3 about 0.55 s after the third target and pulses it again about 0.8 s later. Dropping all nine targets of the three "
		"banks lights the 1 Million shot for the time of adjustment 33: any one bank completed in that time collects it."
	)},
	{"id": "bottom-right-drop-targets", "label": "Bottom right three-bank drop targets", "kind": "drop_target_bank", "actuators": [4], "sensors": [36, 37, 38], "assembly": "C-11223-1", "refs": _R, "behavior": (
		"Three drop targets with an opto board (C-11318-1) that closes 36, 37 and 38 as they fall; 4 raises them. They work like the bottom left bank."
	)},
	{"id": "top-left-drop-targets", "label": "Top left three-bank drop targets", "kind": "drop_target_bank", "actuators": [6], "sensors": [41, 42, 43], "assembly": "C-11223-1", "refs": _R, "behavior": (
		"Three drop targets with an opto board (C-11318-1) that closes 41, 42 and 43 as they fall; 6 raises them. They work like the bottom left bank."
	)},
	{"id": "jet-bumpers", "label": "Three jet bumpers", "kind": "other", "actuators": [17, 19, 21], "sensors": [60, 61, 62], "refs": _R, "behavior": (
		"Left (17, switch 60), Right (19, switch 61) and Lower (21, switch 62) jet bumpers, special solenoids 1, 3 and 5 with AE-23-800 coils. The driver maps no special-solenoid switch, so in PinMAME the ROM fires each coil after reading its "
		"switch; the gameplay run showed each pair. Lamps 47 and 48 announce 10,000 points at the left and the right pair of jets. Their caps are lit by the general illumination."
	)},
	{"id": "slingshots", "label": "Left and right kickers (slingshots)", "kind": "other", "actuators": [18, 20], "sensors": [63, 64], "refs": _R, "behavior": (
		"Left (18, scoring switch 63) and Right (20, scoring switch 64) kickers, special solenoids 2 and 4 with AE-26-1500 coils. Each has a second, actuating switch without a matrix address (the Switches list's footnote). In PinMAME the ROM "
		"fires each coil after reading its scoring switch, as the gameplay run showed."
	)},
	{"id": "flippers", "label": "Two flippers with lane change", "kind": "other", "actuators": [], "sensors": [57, 58], "refs": _R, "behavior": (
		"Two lower flippers with FL 11630/50VDC coils, fired from the cabinet buttons through the flipper circuit, so the manual prints no Sol. No. and PinMAME fabricates 45-48 from the buttons at public 82 and 84. Optotransistors on the Backbox "
		"Interconnect Board report each flipper circuit at 57 (right) and 58 (left); core_updateSw copies them from 82 and 84. They serve the lane change."
	)},
	{"id": "upper-playfield-and-ramps", "label": "Left and right ramps and the clear upper playfield", "kind": "other", "actuators": [], "sensors": [49, 50, 28, 29, 30, 31, 32, 48], "assembly": "D-12277 with D-12276 and R-12279", "refs": (*_R, FLYER, PHOTOS), "behavior": (
		"The left ramp (D-12277, score switch 49) and the right ramp (D-12276, score switch 50, behind the spinner 48) lead to the clear upper mini-playfield (R-12279) at the rear, where the ball runs through one of the five card lanes Ace, King, "
		"Queen, Jack and Ten (28-32, left to right) and drops to the playfield above the B-E-T lanes. Each lane lights its card (lamps 28-32). The flyer gives 100,000 points for completing all five, with a table bonus that grows to a possible "
		"Special; adjustment 46 sets how many bells (lamps 36-40) light Special, and each card adds to the Jackpot (adjustment 44). The flyer also names a ball shooter skill shot with a Wild Card bonus of up to 1,000,000 points."
	)},
	{"id": "lanes-and-targets", "label": "Top lanes, return lanes, outlanes, standup target and rubber switches", "kind": "other", "actuators": [], "sensors": [17, 18, 19, 20, 21, 22, 23, 24, 53, 56], "refs": _R, "behavior": (
		"The B-E-T rollover lanes (17-19, lamps 17-19) between the upper playfield and the jet bumpers, the return lanes (21, 22) and outlanes (20, 23) with their lamps, the Double Score standup target (24, lamp 24) and two 10-point rubber switches "
		"on the right (53, 56)."
	)},
	{"id": "general-illumination", "label": "Playfield and insert board G.I. relays", "kind": "other", "actuators": [10], "sensors": [], "assembly": "C-11998-1", "refs": _R, "behavior": (
		"Output 10 energizes two relays at once, one on the playfield and one on the insert board; energized, they turn the general illumination off. During effects the ROM pulses it. The coin door lamps are not switched."
	)},
	{"id": "ac-select", "label": "Solenoid A/C select relay", "kind": "other", "actuators": [12], "sensors": [2], "assembly": "D-12247-559", "refs": _R, "behavior": (
		"The relay on the Aux Power Driver Board switches the eight switched drivers between their A loads (released) and C loads (energized). A contact reports it to switch 2, which PinMAME writes itself. Pinned PinMAME publishes the C loads at 25-32."
	)},
	{"id": "knocker", "label": "Knocker", "kind": "other", "actuators": [8], "sensors": [], "refs": _R, "behavior": "The A-side load of pair 08 (AE-26-1200), which sounds for a credit award."},
)

# ---------------------------------------------------------------- evidence

RUNTIME = {
	"folder": "williams.jokerz.1988/harness", "game": GAME, "prefix": "jokrz", "init": "nvram-init", "display_rows": 2, "frames": "tools/seeds/williams/jokerz-1988-display-frames.json",
	"manifest_sha256": "0e293cc0e1518fbe0902b4dccfbfd1e6f1c105eda69f8456ebf89093068b2e83",
	"games": {
		"jokrz_l6": {"init": "init-l6", "evidence": "evidence/runtime/system-11/jokerz-l6-service-and-mechanisms.json", "runs": (
			"coil-test-l6", "single-lamps-l6", "switch-levels-l6", "c-side-test-l6", "wheel-test-59-0-l6", "wheel-test-59-1-l6", "wheel-test-reactive-l6", "ramp-motor-l6", "gameplay-l6", "boot-baseline-l6",
			"boot-trough-ramp-down-l6", "boot-ramp-up-l6", "boot-outhole-l6", "boot-shooter-l6", "boot-top-left-kicker-l6", "boot-left-lock-1-l6", "boot-left-lock-2-l6", "boot-top-right-eject-l6", "boot-drops-bottom-left-l6",
			"boot-drops-bottom-right-l6", "boot-drops-top-left-l6",
		)},
		"jokrz_l3": {"init": "init-l3", "evidence": "evidence/runtime/system-11/jokerz-l3-service-tests.json", "runs": ("coil-test-l3", "single-lamps-l3", "switch-levels-l3")},
	},
}
SPATIAL_SEED = "tools/seeds/williams/jokerz-1988-spatial.json"
SPATIAL_SEED_SHA256 = "802e1270a35d1696078d3a40efadbc68593b32f9ee46ae9cbe923c7c9e26eaff"

_MANUALS = "by-machine/williams.jokerz.1988/ipdb-1308"
_COMPLETE, _SECTION_3 = "Williams_1988_Jokerz_Schematics.pdf", "Williams_1988_Jokerz_Operations_Manual_Section_3_only_pages_67_88_diagrams_schematics.pdf"
RETAINED_MANUALS = {
	f"{_MANUALS}/{_COMPLETE}": "f4fc5bb00075333d1f3595542857c4530f08a5b2c3af939b9ec097d297a00b2e",
	f"{_MANUALS}/{_SECTION_3}": "b9aef3715889340aef93bd8868bfd4da02aa5469f260079a804837d5fab4c915",
	f"{_MANUALS}/ipdb-1308-page.html": "7843874b9dfe305bb0454c62a612f16aee96430e688c02b6dc72e787f0a6193a",
}
_READ = "curator, read from the rendered pages"
_COPIED = "curator, copied from the pinned source"
_SCRIPT_NAME = "Jokerz! (Williams 1988) VPW V1.3.1.vbs"
_TABLE_FOLDER = "williams/jokerz-1988/vpw-1.3.1"
_NONE = {"license": "NOASSERTION", "rights": "NOASSERTION"}
SOURCES = (
	{
		"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REVISION,
		"locator": "Pinned PinmameGetGames catalog records jokrz_l6 (root), jokrz_l3 and jokrz_g4 (clones of jokrz_l6)", "license": "BSD-3-Clause", "attribution": "PinMAME contributors",
	},
	{
		"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/tree/{REVISION}", "revision": REVISION,
		"locator": (
			"src/wpc/driver.c lines 2787-2789; src/wpc/s11games.c INITGAME (lines 33-36) and the Jokerz block (lines 708-735); src/wpc/s11.c s11_dispS11b2 (70-72), the special-solenoid loop, pia2a_r, setSSSol, updsol, "
			"pia0cb2_w, pia4a_r, the S11_MUXSW2 copy, output sizing and the jokrz_ output types (1025-1031); s11.h; gen.h lines 21-22; core.h; core.c core_updateSw"
		),
		"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		"excerpts": (("pinmame-contract", "driver.c 2787-2789; s11games.c 33-36 and 708-735; s11.c 70-72, 371-372, 537-584, 611-616, 800-801, 1025-1031; s11.h 89-99 and 222-225; gen.h 21-22", _COPIED),),
	},
	{
		"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/1308/{_COMPLETE}", "original_filename": _COMPLETE, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_COMPLETE}"], "acquired_at": "2027-01-01T11:41:00Z",
		"source_id": "ipdb.1308",
		"locator": (
			"IPDB machine 1308 (Williams Jokerz!, model 567; https://www.ipdb.org/machine.cgi?id=1308). The file is the complete 94-page Jokerz! instruction manual with schematics, image-only scans. The printed folio \"JOKERZ n\" is PDF page "
			"n + 4. PDF 2 Solenoid Table; 11 Game Operation; 22-24 adjustments 31-49; 32-38 Test/Diagnostic Procedures; 51-63 and 70 assemblies; 65, 66 and 69 the Solenoids/Flashers, Switches and Lamps lists with their location drawings; 72 and 73 "
			f"cabinet wiring and 3-bank opto board; 93 the Switch-Matrix and Lamp-Matrix Tables. Retained at external:pinmame-manuals/{_MANUALS}/."
		),
		**_NONE, "attribution": "Williams Electronics Games, Inc.; scan hosted by the Internet Pinball Database",
		"excerpts": (
			("switch-matrix", "PDF page 93, Switch-Matrix Table", _READ), ("lamp-matrix", "PDF page 93, Lamp-Matrix Table", _READ), ("solenoid-table", "PDF page 2, Solenoid Table and its notes", _READ),
			("parts-lists", "PDF pages 65, 66 and 69, Solenoids/Flashers, Switches and Lamps lists; pages 51-63, 70, 72 and 73, boards, assemblies and cabinet wiring", _READ),
			("operation-and-tests", "PDF pages 11, 22-24 and 32-38, Game Operation, adjustments 31-48 and Test/Diagnostic Procedures", _READ),
		),
	},
	{
		"id": SECTION_3, "kind": "manual", "uri": f"https://www.ipdb.org/files/1308/{_SECTION_3}", "original_filename": _SECTION_3, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_SECTION_3}"], "acquired_at": "2027-01-01T11:41:00Z",
		"source_id": "ipdb.1308",
		"locator": f"IPDB machine 1308: a sharper scan of the manual's pages 67-88. PDF page 17 the controlled, special and switched solenoid diagram, page 18 the power wiring diagram. Retained at external:pinmame-manuals/{_MANUALS}/.",
		**_NONE, "attribution": "Williams Electronics Games, Inc.; scan hosted by the Internet Pinball Database",
		"excerpts": (("power-and-solenoid-diagrams", "PDF pages 17 and 18, solenoid and power wiring diagrams", _READ),),
	},
	{
		"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1308", "sha256": RETAINED_MANUALS[f"{_MANUALS}/ipdb-1308-page.html"], "acquired_at": "2027-01-01T11:41:00Z",
		"locator": (
			"IPDB machine 1308: Jokerz!, Williams, December 1988, model number 567, Williams System 11B, 5,403 units; flippers (2), pop bumpers (3), 3-bank drop targets (3), kick-out holes (2), ramps to an upper playfield, a motorized centre ramp "
			"for the ball lock, a spinning wheel in the backbox and 2-ball Multi-Ball; design by Barry Oursler and Python Anghelo, art by John Youssi, mechanics by Joe Joos Jr., software by Bill Pfutzenreuter."
		),
		"license": "NOASSERTION", "attribution": "The Internet Pinball Database",
	},
	{
		"id": FLYER, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/jokerz/gallery", "sha256": "5d2ba6e80755a77ea56d0d3e41f0748a4da4987461f49cc267463c989135fc96", "acquired_at": "2027-01-01T12:00:00Z",
		"locator": "Both sides of the Williams sales flyer from the Pinside gallery; the digest is that of the side with the text, retained at external:pinmame-review-artifacts/williams.jokerz.1988/photos/pinside/pinside-archive-260_58270c211ab6.jpg.",
		**_NONE, "attribution": "Williams Electronics Games, Inc.; picture hosted by Pinside", "excerpts": (("flyer", "The text of the flyer's inner side", "curator, read from the picture"),),
	},
	{
		"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games']['jokrz_l6']['evidence']}", "revision": REVISION,
		"locator": (
			"Compact evidence recomputed by tools/system11_service_evidence.py from 21 LibPinMAME harness runs of jokrz_l6, each in a new state directory: the Coil Test, Single Lamps and Switch Levels tests, the C-Side Test, three Wheel Tests, a ramp motor "
			"run, a scripted game and eleven power-up probes. Raw runs under external:pinmame-review-artifacts/williams.jokerz.1988/harness; every cited display frame is pinned in tools/seeds/williams/jokerz-1988-display-frames.json."
		),
		"license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	},
	{
		"id": RUNTIME_L3, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games']['jokrz_l3']['evidence']}", "revision": REVISION,
		"locator": "The Coil Test, Single Lamps and Switch Levels runs of jokrz_l3, retained beside the L-6 runs.", "license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	},
	{
		"id": SCRIPT, "kind": "vpx_script", "known_working": True, "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/{quote(_SCRIPT_NAME)}", "original_filename": _SCRIPT_NAME,
		"sha256": "8150592298992ce8e97b4bf035c45b061a6d850f0a2245efb14328934e51305c", "source_id": "https://vpuniverse.com/files/file/9971-jokerz-williams-1988-vpw/",
		"locator": (
			"The embedded script (4,691 lines) of the retained VPW table: cGameName \"jokrz_l6\" (line 61), LoadVPM \"03060000\", \"S11.VBS\", 3.26 (line 72), the card wheel (186-212), the solenoid callbacks (403-432, 557-558), G.I. (434-454), "
			"the centre ramp (474-552), the trough (598-637) and the switch handlers (648-834). Runtime authority for the bindings in the excerpt."
		),
		**_NONE, "attribution": "VPin Workshop (VPW)", "excerpts": (("script-contract", "Lines 61-72, 173-227, 316-332, 372-395, 403-464, 478-540, 557-558, 602-651 and 662-834, with omissions marked", "curator, from the embedded script"),),
	},
	{
		"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/{quote('Jokerz! (Williams 1988) VPW V1.3.1.vpx')}", "original_filename": "Jokerz! (Williams 1988) VPW V1.3.1.vpx",
		"sha256": "efc348e69b72bc2c8cc629dd34c1fefd702249618497442ff9934e5b221c2186", "acquired_at": "2027-01-01T11:40:00Z", "source_id": "https://vpuniverse.com/files/file/9971-jokerz-williams-1988-vpw/",
		"locator": "Retained copy of the VPW table V1.3.1, which runs jokrz_l6; playfield bounds 952 by 2090 units. Its flat picture of the playfield has every hole and insert cut out. Geometry authority for the objects that a measurement or a callout confirms.",
		**_NONE, "attribution": "VPin Workshop (VPW)",
	},
	{
		"id": EXTRACTION, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/extracted-vpxtool", "sha256": "863b9243f328cee568db8308ba36a6092ddf3f6f9f4aefa978b2a1966c674326", "acquired_at": "2027-01-01T12:00:00Z",
		"locator": "Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under extracted-vpxtool/: 2690 files, 313148488 bytes, produced with vpxtool v0.33.3 (tools/build_external_evidence_manifest.py, game jokrz_l6).",
		"license": "NOASSERTION", "attribution": "vpxtool extraction",
	},
	{
		"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/jokerz", "sha256": "33ef0784d23d14ccd88aeedc295af65aed2e8ca051a8fbc52693ec3274403a14", "acquired_at": "2027-01-01T13:00:00Z",
		"locator": (
			"182 owners' photographs from Pinside posts, galleries and closed classified ads and from IPDB machine 1308: a complete bare board from above (IPDB image 6), the undersides of four machines and views of assembled machines at an angle. Retained under "
			"external:pinmame-review-artifacts/williams.jokerz.1988/photos/ with sources.json, which gives every picture's address and digest; the digest here is that folder's manifest. The readings lie beside them in placement-reads/."
		),
		**_NONE, "attribution": "Pinside members and IPDB contributors; each post, ad or image number is in sources.json",
		"excerpts": (("placement-method", "The photo register, the callout check, the cameras and what the undersides show", "curator, summarizing the spatial seed"),),
	},
)
EXCLUDED_OBJECTS = [
	"Flashers Flasherflash1-Flasherflash5: glow images 0.05-0.07 away from the domes that the photographs locate",
	"Kickers sw12 and sw13: places where the table keeps waiting balls, 0.06-0.08 from the trough switches seen on the undersides",
	"The G.I. light at (0.039, 0.543): its hole is empty on three photographed undersides",
	"Lights and bulb meshes of the table's G.I. and insert layers that only carry glow or light maps",
]
# excerpt name: SHA-256 of evidence/excerpts/williams.jokerz.1988/<name>.md
EXCERPTS = {
	"flyer": "82542bb06e4c507dd1ffdb7005f0ae68a9bcb508797ac872443382d577b482a6",
	"lamp-matrix": "781fc5638d86d3dda9c10fb71b6140b674f9d71e6e75eef0629c36d40604f430",
	"operation-and-tests": "bc8ce6ac3b8c938909bfef5aacaeeaa29fbe2cdec145076c470fcf70f584057f",
	"parts-lists": "e5ff46989884378e5e977b672d20c8f1783fc77fcddbff7cc00525229b65c335",
	"pinmame-contract": "b1fc4c88e2785557746ffab1f058970a33a96bfc61b40c054171dbde6a146f6f",
	"placement-method": "a96e38112d95e5ee76ae015f1dd7472e564c243c784f4a2c99eeef61431bd6f5",
	"power-and-solenoid-diagrams": "ad3ff2bbb0e6b03b3d7fc473ab2bf5aa98fec0743696518be270f5f21040da9e",
	"script-contract": "14aa999bd1d9519a7f89a1eb43e7a68e3ff01be9474909ed9d71b0f49d186e8c",
	"solenoid-table": "c3b00800b768a539ea6158a033c6f3c9c5e663f9e2bfc29144740937106d323b",
	"switch-matrix": "38480c20d28e3a042bdf2acc32ed8207620c3419dcea509ba5236eb60fb01d4c",
}
