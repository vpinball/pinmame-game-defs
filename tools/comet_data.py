"""Reviewed Comet (Williams, 1985) facts, read from this game's instruction manual.

Every row below is a transcription of a table retained as an excerpt under
evidence/excerpts/williams.comet.1985/. Matrix numbers are the public PinMAME
addresses: the ROM's own switch and solenoid tests display them (see the runtime
evidence). Labels are normalized; the literal printed cells stay beside them.
"""

MACHINE_ID = "williams.comet.1985"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
MANUAL_SHA256 = "030ff32a25bf8434d51cdc2be0749be8b9d1ffc59abbae9dda656277d0481f6b"
MANUAL_FILENAME = "Comet_manual.pdf"
SUPPLEMENT_SHA256 = "2280a4bbda4d3142eb51d43240f256decfe488bcf5ca7542d5b583e46ca943f0"
SUPPLEMENT_FILENAME = "Williams_1985_Comet_Manual_Supplement_for_Game_Adjustment_Table_undated.pdf"
ROM_SHA256 = {
	"comet_l4": "9d101e12aa20b4f9720b9efc2b55a23b12c2208a597250d05892dea5f992da6f",
	"comet_l5": "6dc67b19ce4592ea1a8429116add73daf531e3ef2df0a1363a01b7a351131d66",
}

SWITCH_COLUMNS = [("GRN-BRN", "1J8-1"), ("GRN-RED", "1J8-2"), ("GRN-ORN", "1J8-3"), ("GRN-YEL", "1J8-4"),
                  ("GRN-BLK", "1J8-5"), ("GRN-BLU", "1J8-7"), ("GRN-VIO", "1J8-8"), ("GRN-GRY", "1J8-9")]
SWITCH_ROWS = [("WHT-BRN", "1J10-9"), ("WHT-RED", "1J10-8"), ("WHT-ORN", "1J10-7"), ("WHT-YEL", "1J10-6"),
               ("WHT-GRN", "1J10-5"), ("WHT-BLU", "1J10-3"), ("WHT-VIO", "1J10-2"), ("WHT-GRY", "1J10-1")]
LAMP_COLUMNS = [("YEL-BRN", "1J7-1"), ("YEL-RED", "1J7-2"), ("YEL-ORN", "1J7-3"), ("YEL-BLK", "1J7-4"),
                ("YEL-GRN", "1J7-6"), ("YEL-BLU", "1J7-7"), ("YEL-VIO", "1J7-8"), ("YEL-GRY", "1J7-9")]
LAMP_ROWS = [("RED-BRN", "1J6-1"), ("RED-BLK", "1J6-2"), ("RED-ORN", "1J6-3"), ("RED-YEL", "1J6-5"),
             ("RED-GRN", "1J6-6"), ("RED-BLU", "1J6-7"), ("RED-VIO", "1J6-8"), ("RED-GRY", "1J6-9")]

# address: (normalized label, literal matrix cell, switch-list function, part number, switch type, location)
SWITCHES = {
	1: ("Plumb Bob Tilt", "Plumb-Bob Tilt", "Plumb Bob Tilt", "A-8476", "tilt", "cabinet"),
	2: ("Ball Roll Tilt", "Ball-Roll Tilt", "Ball Roll Tilt", "B-6572", "tilt", "cabinet"),
	3: ("Credit Button", "Credit Button", "Credit Button", "B-8536", "button", "cabinet"),
	4: ("Right Coin Switch", "Right Coin", "Right Coin Switch", "5647-10141-00", "microswitch", "cabinet"),
	5: ("Center Coin Switch", "Center Coin", "Ctr Coin Switch (Int'l only)", "5647-10141-00", "microswitch", "cabinet"),
	6: ("Left Coin Switch", "Left Coin", "Left Coin Switch", "5647-10141-00", "microswitch", "cabinet"),
	7: ("Slam Tilt", "Slam Tilt", "Slam Tilt", "SW-1A-127", "tilt", "cabinet"),
	8: ("High Score Reset", "High-Score Reset", "High Score Reset", "5647-09957-00", "button", "cabinet"),
	9: ("Corkscrew Rollover", "C'screw Rollover", "Corkscrew Rollover", "B-10516", "leaf", "playfield"),
	10: ("Duck Target 1", "Duck-Target #1", "#1 Duck Target", "A-9268", "leaf", "playfield"),
	11: ("Duck Target 2", "Duck-Target #2", "#2 Duck Target", "A-9268", "leaf", "playfield"),
	12: ("Duck Target 3", "Duck-Target #3", "#3 Duck Target", "A-9268", "leaf", "playfield"),
	13: ("Duck Target 4", "Duck-Target #4", "#4 Duck Target", "A-9268", "leaf", "playfield"),
	14: ("Rabbit Target 1", "Rabbit-Target #1", "#1 Rabbit Target", "A-9268", "leaf", "playfield"),
	15: ("Rabbit Target 2", "Rabbit-Target #2", "#2 Rabbit Target", "A-9268", "leaf", "playfield"),
	16: ("Rabbit Target 3", "Rabbit Target #3", "#3 Rabbit Target", "A-9268", "leaf", "playfield"),
	17: ("Rabbit Target 4", "Rabbit Target #4", "#4 Rabbit Target", "A-9268", "leaf", "playfield"),
	18: ("Advance Bonus X (Bull's-Eye)", "Advance Bonus X (Eye)", "Advance Bonus X (EYE)", "A-9618", "leaf", "playfield"),
	19: ("Corkscrew Lower Gate", "C'screw Lower Sw", "Corkscrew Exit Switch", "B-8307", "leaf", "playfield"),
	20: ("Top Lane 1", "Top Lanes 1", "Top Lane \"1\"", "B-8410", "leaf", "playfield"),
	21: ("Top Lane 9", "Top Lanes 9", "Top Lane \"9\"", "B-8410", "leaf", "playfield"),
	22: ("Top Lane 8", "Top Lanes 8", "Top Lane \"8\"", "B-8410", "leaf", "playfield"),
	23: ("Top Lane 6", "Top Lanes 6", "Top Lane \"6\"", "B-8410", "leaf", "playfield"),
	24: ("Funhouse Eject Hole", "Funhouse (Eject Hole)", "Fun House Eject", "A-9381-R", "leaf", "playfield"),
	25: ("Cycle Jump Lower Ring Eject", "C-Jump Lwr-Ring Eject", "Cycle Jump Lwr Ring Eject", "A-9381-R", "leaf", "playfield"),
	26: ("Cycle Jump Center Ring", "C-Jump Ctr-Ring Sw", "Cycle Jump Center Ring", "B-8410", "leaf", "playfield"),
	27: ("Cycle Jump Upper Ring", "C-Jump Upr-Ring Sw", "Cycle Jump Upper Ring", "B-8410", "leaf", "playfield"),
	# The list names 28 the entry and 50 the exit; the matrix, the parts catalogue, an owner's connector
	# test and the ROM's own scoring make 28 the upper (exit) gate and 50 the lower (entrance) gate.
	28: ("COMET Ramp Exit (Upper Gate)", "COMET Ramp/Upr Sw", "COMET Ramp Entry Switch", "B-8307", "leaf", "playfield"),
	29: ("Dummy Drop Target", "\"Dummy Dunk\" Dr Target", "\"Dummy Dunk\" Target", "A-9613", "microswitch", "playfield"),
	30: ("Lane Change (Right Flipper)", "LANE-CHANGE?™ Sw", "Lane Change", "B-9951", "leaf", "playfield"),
	31: ("Right Drain Special", "Right Drain Spcl", "Right Drain Special", "B-8410", "leaf", "playfield"),
	32: ("Left Drain Special", "Left Drain Spcl", "Left Drain Special", "B-8410", "leaf", "playfield"),
	33: ("Lower Left Standup", "L-Left Standup Sw", "Lower Left Standup Switch", "B-4834-J", "leaf", "playfield"),
	34: ("Upper Left Standup", "U-Left Standup Sw", "Upper Left Standup Switch", "B-4834-J", "leaf", "playfield"),
	35: ("Upper Right Standup", "U-Right Standup Sw", "Upper Right Standup Switch", "B-4834-J", "leaf", "playfield"),
	36: ("Left Center Standup", "Left-Ctr Standup Sw", "Left Center Standup Switch", "B-4834-J", "leaf", "playfield"),
	37: ("Lower Right Standup", "L-Right Standup Sw", "Lower Right Standup Switch", "A-4834-K", "leaf", "playfield"),
	38: ("Center Standup", "Center Standup Sw", "Center Standup Switch", "B-4834-J", "leaf", "playfield"),
	39: ("Center Right Standup", "C-Right Standup Sw", "Center Right Standup Switch", "A-4834-K", "leaf", "playfield"),
	40: ("Upper Jet Bumper", "Upper Jet-Bumper", "Upper Jet Bumper", "A-7459-7", "leaf", "playfield"),
	41: ("Left Jet Bumper", "Left Jet-Bumper", "Left Jet Bumper", "A-7459-7", "leaf", "playfield"),
	42: ("Lower Jet Bumper", "Lower Jet-Bumper", "Lower Jet Bumper", "A-7459-7", "leaf", "playfield"),
	43: ("Left Outside Lane", "Left-Outside Lane", "Left Outside Lane", "B-8410", "leaf", "playfield"),
	44: ("Left Inside Lane", "Left-Inside Lane", "Left Inside Lane", "B-8410", "leaf", "playfield"),
	45: ("Outhole", "Outhole", "Outhole", "A-10417", "leaf", "playfield"),
	46: ("Plunger Switch (Shooter Lane)", "Plunger Switch", "Plunger Switch", "B-8677", "leaf", "playfield"),
	47: ("Left Kicker (Slingshot)", "Left Kicker", "Left Kicker", "B-8309", "leaf", "playfield"),
	48: ("Right Kicker (Slingshot)", "Right Kicker", "Right Kicker", "B-8309", "leaf", "playfield"),
	49: ("Playfield Tilt", "Playfield Tilt", "Playfield Tilt", "B-8306", "tilt", "playfield"),
	50: ("COMET Ramp Entrance (Lower Gate)", "COMET Ramp/Lwr Sw", "COMET Ramp Exit Switch", "B-8307", "leaf", "playfield"),
}
UNUSED_SWITCHES = frozenset(range(51, 65))
CABINET_SWITCHES = frozenset(range(1, 9))
SPECIAL_SWITCH_SOLENOIDS = {47: 17, 48: 18, 40: 19, 41: 20, 42: 21}

# address: (literal function, solenoid type, wire, CPU connection, playfield/cabinet connection, transistor, part)
SOLENOIDS = {
	1: ("Outhole", "controlled", "GRY-BRN", "1J11-1", "8P3-1", "Q47", "SA-23-850-DC"),
	2: ("Drop Target", "controlled", "GRY-RED", "1J11-3", "8P3-2", "Q48", "SA-5-24-750-DC"),
	3: ("\"Funhouse\" Eject Hole", "controlled", "GRY-ORN", "1J11-4", "8P3-3", "Q49", "SG1-23-850-DC"),
	4: ("\"Corkscrew\" Flashers", "controlled", "GRY-YEL", "1J11-5", "8P3-4", "Q50", "#63 flashlamps"),
	5: ("\"Cycle Jump\" Flashers", "controlled", "GRY-GRN", "1J11-6", "8P3-5", "Q39", "#63 flashlamps"),
	6: ("\"Cycle Jump\" Eject-Hole", "controlled", "GRY-BLU", "1J11-7", "8P3-6", "Q40", "SG1-23-850-DC"),
	7: ("Player-3 Flashers", "controlled", "GRY-VIO", "1J11-8", "8P3-7", "Q41", "#63 flashlamps"),
	8: ("Player-1 Flashers", "controlled", "GRY-BLK", "1J11-9", "8P3-8", "Q42", "#63 flashlamps"),
	9: ("Player-4 Flashers", "controlled", "BRN-BLK", "1J12-1", "8P3-9", "Q54", "#63 flashlamps"),
	10: ("Player-2 Flashers", "controlled", "BRN-RED", "1J12-2", "8P3-10", "Q55", "#63 flashlamps"),
	11: ("General Illumination", "controlled", "BRN-ORN", "1J12-4", "3P7-1", "Q56", "5580-09555-00"),
	12: ("Not Used", "controlled", "BRN-YEL", "1J12-5", "8P3-12", "Q57", None),
	13: ("Insert Illumination", "controlled", "BRN-GRN", "1J12-6", "8P3-13", "Q58", None),
	14: ("Not Used", "controlled", "BRN-BLU", "1J12-7", "8P3-14", "Q59", None),
	15: ("Knocker", "controlled", "BRN-VIO", "1J12-8", "7P1-17", "Q60", "SA-4-23-850-DC"),
	16: ("Coin-Lockout Coil", "controlled", "BRN-GRY", "1J12-9", "7P1-18, 7P2-4", "Q61", "SM-35-4000-DC"),
	17: ("Left Kicker", "special #1", "BLU-BRN", "1J19-7", "8P3-17", "Q75", "SG1-23-850-DC"),
	18: ("Right Kicker", "special #2", "BLU-RED", "1J19-4", "8P3-18", "Q77", "SG1-23-850-DC"),
	19: ("Upper Jet-Bumper", "special #3", "BLU-ORN", "1J19-3", "8P3-19", "Q79", "SG1-23-850-DC"),
	20: ("Left Jet-Bumper", "special #4", "BLU-YEL", "1J19-6", "8P3-20", "Q81", "SG1-23-850-DC"),
	21: ("Lower Jet-Bumper", "special #5", "BLU-GRN", "1J19-8", "8P3-21", "Q83", "SG1-23-850-DC"),
	22: ("Not Used", "special #6", "BLU-BLK", "1J19-9", "8P3-22", "Q85", None),
}
# Note 1 of the solenoid table: special-switch connections for 17-21.
SPECIAL_SWITCH_WIRING = {17: ("ORN-BRN", "1J18-5", "8P3-24"), 18: ("ORN-RED", "1J18-3", "8P3-25"),
                         19: ("ORN-BLK", "1J18-2", "8P3-26"), 20: ("ORN-YEL", "1J18-4", "8P3-27"),
                         21: ("ORN-GRN", "1J18-8", "8P3-28")}
UNUSED_SOLENOIDS = frozenset({14, 22})
OPTIONAL_SOLENOIDS = frozenset({12})

# address: (normalized label, literal matrix cell, lamp-list description, location)
LAMPS = {
	1: ("Game Over", "Game Over Lamp", "Game Over (Backglass)", "backbox"),
	2: ("Match", "Match", "Match (Backglass)", "backbox"),
	3: ("Tilt", "Tilt", "Tilt (Backglass)", "backbox"),
	4: ("High Score to Date", "High-Scores", "High Score to Date (Backglass)", "backbox"),
	5: ("Ride Again (Backglass)", "Ride Again 2X (Bkbox)", "Ride Again (Backglass)", "backbox"),
	6: ("Ball in Play", "Ball-In-Play", "Ball-in-Play (Backglass)", "backbox"),
	7: ("COMET Eyes 7", "COMET Eyes", "COMET Eyes (Backglass)", "backbox"),
	8: ("COMET Eyes 8", "COMET Eyes", "COMET Eyes (Backglass)", "backbox"),
	9: ("Corkscrew Special", "Cork-screw Special", "Corkscrew Special", "playfield"),
	10: ("Duck Target 1", "Duck Target #1", "#1 Duck Target", "playfield"),
	11: ("Duck Target 2", "Duck Target #2", "#2 Duck Target", "playfield"),
	12: ("Duck Target 3", "Duck Target #3", "#3 Duck Target", "playfield"),
	13: ("Duck Target 4", "Duck Target #4", "#4 Duck Target", "playfield"),
	14: ("Rabbit Target 1", "Rabbit Target #1", "#1 Rabbit Target", "playfield"),
	15: ("Rabbit Target 2", "Rabbit Target #2", "#2 Rabbit Target", "playfield"),
	16: ("Rabbit Target 3", "Rabbit Target #3", "#3 Rabbit Target", "playfield"),
	17: ("Rabbit Target 4", "Rabbit Target #4", "#4 Rabbit Target", "playfield"),
	18: ("Advance Bonus Multiplier", "Advance Bonus Mult.", "Duck Advance Bonus", "playfield"),
	19: ("Collect Duck Bonus", "Collect Duck Bonus", "Collect Duck Bonus", "playfield"),
	20: ("Top Lane 1", "Top Lanes 1", "Top Lane \"1\"", "playfield"),
	21: ("Top Lane 9", "Top Lanes 9", "Top Lane \"9\"", "playfield"),
	22: ("Top Lane 8", "Top Lanes 8", "Top Lane \"8\"", "playfield"),
	23: ("Top Lane 6", "Top Lanes 6", "Top Lane \"6\"", "playfield"),
	24: ("Collect Rabbit Bonus", "Collect Rabbit Bonus", "Collect Rabbit Bonus", "playfield"),
	25: ("Cycle Jump 20K", "Cycle-Jump 20K", "Cycle Jump 20K", "playfield"),
	26: ("Cycle Jump 50K", "Cycle-Jump 50K", "Cycle Jump 50K", "playfield"),
	27: ("Cycle Jump 200K", "Cycle-Jump 200K", "Cycle Jump 200K", "playfield"),
	28: ("Cycle Jump Extra Ball (Lower)", "C-Jump Ex Ball (Btm)", "Cycle Jump Extra Ball (lwr)", "playfield"),
	29: ("Cycle Jump Extra Ball (Middle)", "C-Jump Ex Ball (Mid)", "Cycle Jump Extra Ball (mid)", "playfield"),
	30: ("Cycle Jump Extra Ball (Top)", "C-Jump Ex Ball (Top)", "Cycle Jump Extra Ball (top)", "playfield"),
	31: ("Right Drain Special", "Right Drain Spcl.", "Right Drain Special", "playfield"),
	32: ("Left Drain Special", "Left Drain Spcl.", "Left Drain Special", "playfield"),
	33: ("Duck Outhole Bonus", "Duck-Outhole Bonus", "Duck Outhole Bonus", "playfield"),
	34: ("Duck Bonus X1", "Duck-Bonus #1", "X 1 Duck Bonus", "playfield"),
	35: ("Duck Bonus X2", "Duck-Bonus #2", "X 2 Duck Bonus", "playfield"),
	36: ("Duck Bonus X4", "Duck-Bonus #4", "X 4 Duck Bonus", "playfield"),
	37: ("Duck Bonus X8", "Duck-Bonus #8", "X 8 Duck Bonus", "playfield"),
	38: ("Duck Bonus X16", "Duck-Bonus #16", "X 16 Duck Bonus", "playfield"),
	39: ("Duck Bonus X32", "Duck-Bonus #32", "X 32 Duck Bonus", "playfield"),
	40: ("All Rabbits Down", "All Rabbits Down", "All Rabbits Down", "playfield"),
	41: ("Rabbit Outhole Bonus", "Rabbit-Outhole Bonus", "Rabbit Outhole Bonus", "playfield"),
	42: ("Rabbit Bonus X1", "Rabbit-Bonus #1", "X 1 Rabbit Bonus", "playfield"),
	43: ("Rabbit Bonus X2", "Rabbit-Bonus #2", "X 2 Rabbit Bonus", "playfield"),
	44: ("Rabbit Bonus X4", "Rabbit-Bonus #4", "X 4 Rabbit Bonus", "playfield"),
	45: ("Rabbit Bonus X8", "Rabbit-Bonus #8", "X 8 Rabbit Bonus", "playfield"),
	46: ("Rabbit Bonus X16", "Rabbit-Bonus #16", "X 16 Rabbit Bonus", "playfield"),
	47: ("Rabbit Bonus X32", "Rabbit-Bonus #32", "X 32 Rabbit Bonus", "playfield"),
	48: ("All Ducks Down", "All Ducks Down", "All Ducks Down", "playfield"),
	49: ("COMET Ramp 30K", "COMET Ramp 30K", "COMET Ramp 30K", "playfield"),
	50: ("COMET Ramp 50K", "50K", "COMET Ramp 50K", "playfield"),
	51: ("COMET Ramp 100K Lights Extra Ball", "100K Lts Extra Ball", "COMET Ramp 100K, Lights Extra Ball", "playfield"),
	52: ("COMET Ramp 100K Lights Special", "100K Lts Special", "COMET Ramp 100K, Lights Special", "playfield"),
	53: ("All Scores 2X", "All Scores 2X", "All Scores X2", "playfield"),
	54: ("All Scores 3X", "All Scores 3X", "All Scores X3", "playfield"),
	55: ("All Scores 5X", "All Scores 5X", "All Scores X5", "playfield"),
	56: ("Corkscrew Extra Ball", "C'screw Extra Ball", "Corkscrew Extra Ball", "playfield"),
	57: ("One Million (Row 1, No Bulb)", "One Million", "ONE MILLION (Cycle Jump)", "no fitted lamp"),
	58: ("Win a Million", "Win a Million", "Win a Million (Backglass)", "backbox"),
	59: ("One Million (Cycle Jump Sign)", "One Million", "NOT USED", "playfield"),
	60: ("Ride Again (Playfield)", "Ride Again (Pfld)", "Ride Again (Playfield)", "playfield"),
	61: ("Bonus Multiplier 2X", "2X", "2X", "playfield"),
	62: ("Bonus Multiplier 3X", "3X", "3X", "playfield"),
	63: ("Bonus Multiplier 4X", "4X", "4X", "playfield"),
	64: ("Bonus Multiplier 5X", "5X", "5X", "playfield"),
}
# Published identifiers that do not follow the label.
LAMP_IDS = {57: "one-million-cycle-jump-sign", 59: "one-million-fitment-unresolved"}
