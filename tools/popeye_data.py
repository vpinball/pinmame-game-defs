"""Popeye Saves the Earth (1994) tables of the operations manual 16-50022-101."""
from __future__ import annotations

# Column or row number -> wire, connector, driver. The cabinet contacts use the cabinet pins.
SWITCH_COLUMNS = {1: ("Green-Brown", "J207-1", "U20-18"), 2: ("Green-Red", "J207-2", "U20-17"), 3: ("Green-Orange", "J207-3", "U20-16"), 4: ("Green-Yellow", "J207-4", "U20-15"),
	5: ("Green-Black", "J207-5", "U20-14"), 6: ("Green-Blue", "J207-6", "U20-13"), 7: ("Green-Violet", "J207-7", "U20-12"), 8: ("Green-Gray", "J207-9", "U20-11")}
SWITCH_ROWS = {1: ("White-Brown", "J209-1", "U18-11"), 2: ("White-Red", "J209-2", "U18-9"), 3: ("White-Orange", "J209-3", "U18-5"), 4: ("White-Yellow", "J209-4", "U18-7"),
	5: ("White-Green", "J209-5", "U19-11"), 6: ("White-Blue", "J209-7", "U19-9"), 7: ("White-Violet", "J209-8", "U19-5"), 8: ("White-Gray", "J209-9", "U19-7")}
SWITCH_CABINET_COLUMNS = {1: "J212-1", 2: "J212-2"}
SWITCH_CABINET_ROWS = {1: "J212-4", 2: "J212-6", 3: "J212-7", 4: "J212-8"}
LAMP_COLUMNS = {1: ("Yellow-Brown", "J138-1", "Q98"), 2: ("Yellow-Red", "J138-2", "Q97"), 3: ("Yellow-Orange", "J138-3", "Q96"), 4: ("Yellow-Black", "J138-4", "Q95"),
	5: ("Yellow-Green", "J138-5", "Q94"), 6: ("Yellow-Blue", "J138-6", "Q93"), 7: ("Yellow-Violet", "J138-7", "Q92"), 8: ("Yellow-Gray", "J138-9", "Q91")}
LAMP_ROWS = {1: ("Red-Brown", "J134-1", "Q90"), 2: ("Red-Black", "J134-2", "Q89"), 3: ("Red-Orange", "J134-4", "Q88"), 4: ("Red-Yellow", "J134-5", "Q87"),
	5: ("Red-Green", "J134-6", "Q86"), 6: ("Red-Blue", "J134-7", "Q85"), 7: ("Red-Violet", "J134-8", "Q84"), 8: ("Red-Gray", "J134-9", "Q83")}
# Lamps away from the playfield -> column pin, row pin.
LAMP_PINS = {71: ("J136-2", "J133-1"), 72: ("J136-2", "J133-2"), 74: ("J136-2", "J133-6"), 86: ("J137-9", "J135-7"), 87: ("J137-9", "J135-8"), 88: ("J137-9", "J135-9")}

# Public address -> label, wire, connector.
DEDICATED = {1: ("Left Coin Chute", "Orange-Brown", "J205-1"), 2: ("Center Coin Chute", "Orange-Red", "J205-2"), 3: ("Right Coin Chute", "Orange-Black", "J205-3"), 4: ("Fourth Coin Chute", "Orange-Yellow", "J205-4"),
	5: ("Service Credits / Escape", "Orange-Green", "J205-6"), 6: ("Volume Down / Down", "Orange-Blue", "J205-7"), 7: ("Volume Up / Up", "Orange-Violet", "J205-8"), 8: ("Begin Test / Enter", "Orange-Gray", "J205-9")}
# Public address of the flipper column -> printed number, label, kind, part, wire, connector. The matrix exchanges the wires of F2 and F6; four other pages agree on these.
FLIPPER_COLUMN = {
	111: ("F1", "Lower Right Flipper End of Stroke", "leaf", "SW-1A-194", "Black-Green", "J906-1"), 112: ("F2", "Lower Right Flipper Button", "opto", "A-17316", "Black-Yellow", "J905-1"),
	113: ("F3", "Lower Left Flipper End of Stroke", "leaf", "SW-1A-194", "Black-Blue", "J906-3"), 114: ("F4", "Lower Left Flipper Button", "opto", "A-17316", "Blue-Gray", "J905-2"),
	115: ("F5", "Upper Right Flipper End of Stroke", "leaf", "SW-1A-194", "Black-Violet", "J906-4"), 116: ("F6", "Upper Right Flipper Button", "opto", "A-17316", "Blue-Violet", "J905-3"),
	117: ("F7", "Upper Left Flipper End of Stroke", "leaf", "SW-1A-194", "Black-Gray", "J906-5"), 118: ("F8", "Upper Left Flipper Button", "opto", "A-17316", "Black-Blue", "J905-5"),
}

# Address -> label, kind of switch, part.
_LANE, _LOCK, _ANIMAL = ("microswitch", "5647-12693-19"), ("microswitch", "5647-12693-25"), ("microswitch", "5647-12693-21")
_BEAM, _TROUGH, _CODE = ("opto", "A-16908 (LED), A-16909 (transistor)"), ("opto", "A-16927 (LED), A-16926 (transistor)"), ("opto", "A-17069")
_LETTER_E, _LETTER_P, _SIDE, _CHEEK = ("leaf", "A-17778-15"), ("leaf", "A-17799-15"), ("leaf", "A-17795-6"), ("leaf", "A-17799-4")
SWITCHES = {
	11: ("Left Lane", *_LANE), 12: ("Buy-In Button", "button", "20-9663-9"), 13: ("Start Button", "button", "20-9663-1"), 14: ("Plumb Bob Tilt", "tilt", "A-15361"), 15: ("Right Lane", *_LANE),
	16: ("Left Jet Bumper", "leaf", "SW-11A-37"), 17: ("Right Jet Bumper", "leaf", "SW-11A-37"), 18: ("Center Jet Bumper", "leaf", "SW-11A-37"),
	21: ("Slam Tilt", "tilt", "A-17238"), 22: ("Coin Door Closed", "microswitch", "5643-09288-00"), 23: ("Ball Launch Button", "button", "20-9663-B-4"), 24: ("Always Closed", "other", "5643-09112-00"),
	25: ("Left Loop", *_LANE), 26: ("Popeye First \"E\" Target", *_LETTER_E), 27: ("Popeye \"Y\" Target", *_LETTER_E), 28: ("Popeye Second \"E\" Target", *_LETTER_E),
	31: ("Left Popper", *_BEAM), 32: ("Right Popper", *_BEAM), 33: ("Right Loop Opto", *_BEAM), 34: ("Ramp Entrance", *_BEAM), 35: ("Ramp Completion", *_BEAM), 36: ("Escalator Popper", *_BEAM),
	37: ("Wheel Exit", *_BEAM), 38: ("\"Hag\" Standup Target", *_SIDE),
	41: ("Two Bank Targets", "leaf", "A-17226-4"), 42: ("Center Lane", *_LANE), 43: ("Lockup Upper", *_LOCK), 44: ("Lockup Center", *_LOCK), 45: ("Lockup Lower", *_LOCK),
	46: ("Wheel Opto 1", *_CODE), 47: ("Wheel Opto 2", *_CODE), 48: ("Wheel Opto 3", *_CODE),
	51: ("Right Trough", *_TROUGH), 52: ("Trough Second", *_TROUGH), 53: ("Trough Third", *_TROUGH), 54: ("Trough Fourth", *_TROUGH), 55: ("Trough Fifth", *_TROUGH), 56: ("Left Trough", *_TROUGH),
	57: ("Trough Jam", *_TROUGH), 58: ("\"Sea\" Standup Target", *_SIDE),
	61: ("Left Cheek Target", *_CHEEK), 62: ("Right Cheek Target", *_CHEEK), 63: ("Escalator Exit", *_LANE), 64: ("Animal Dolphin", *_ANIMAL), 65: ("Animal Eagle", *_ANIMAL),
	66: ("Animal Leopard", *_ANIMAL), 67: ("Animal Panda", *_ANIMAL), 68: ("Animal Rhino", *_ANIMAL),
	71: ("Popeye First \"P\" Target", *_LETTER_P), 72: ("Popeye \"O\" Target", *_LETTER_P), 73: ("Popeye Second \"P\" Target", *_LETTER_P), 74: ("Left Outlane", *_LANE), 75: ("Left Flipper Lane", *_LANE),
	76: ("Left Slingshot", "leaf", "SW-1A-114, SW-1A-120"), 77: ("Right Slingshot", "leaf", "SW-1A-114, SW-1A-120"), 78: ("Right Flipper Lane", *_LANE),
	81: ("Upper Exit to Wheel", *_BEAM), 82: ("Upper Ramp Left", *_BEAM), 83: ("Upper Ramp Right", *_BEAM), 84: ("Animal Jackpot", *_LOCK), 85: ("Right Outlane", *_LANE), 86: ("Shooter Lane", *_LANE),
	87: ("Lockup Kicker", *_LOCK), 88: ("Upper Shot Exit", *_LANE),
}

# Address -> label, kind, wire, pins, driver, part, assembly, supply.
HIGH, LOW, FLASH, BOTH = ("Violet-Yellow", "J107-3", 50), ("Violet-Orange", "J107-2", 50), ("Red-White", "J107-6", 20), ("Red-White", "J107-6, J106-5", 20)
_BIG, _SMALL = "24-8802 (#906)", "24-8704 (#89), 24-8802 (#906)"
SOLENOIDS = {
	1: ("Right Popper", "coil", "Violet-Brown", "J130-1", "Q82", "AE-26-1200", "A-17258", HIGH),
	2: ("Left Popper", "coil", "Violet-Red", "J130-2", "Q80", "AE-24-900", "A-17180", HIGH),
	3: ("Ball Shooter", "coil", "Violet-Orange", "J130-4", "Q78", "AE-23-800", "A-14525", HIGH),
	4: ("Animal Diverter", "coil", "Violet-Yellow", "J130-5", "Q76", "AE-26-1200", "A-17251", HIGH),
	5: ("Trough Coil", "coil", "Violet-Green", "J130-6", "Q64", "AE-26-1500", "A-16765", HIGH),
	6: ("Lockup Kicker", "coil", "Violet-Blue", "J130-7", "Q66", "AE-23-800", "A-17505", HIGH),
	7: ("Knocker", "coil", "Violet-Black", "J130-8", "Q68", "AE-23-800", "B-16086-1", HIGH),
	8: ("Escalator Popper", "coil", "Violet-Gray", "J130-9", "Q70", "AE-23-800", "A-17774", HIGH),
	9: ("Left Jet Bumper", "coil", "Brown-Black", "J127-1", "Q58", "AE-26-1200", "A-9415-2", LOW),
	10: ("Right Jet Bumper", "coil", "Brown-Red", "J127-3", "Q56", "AE-26-1200", "A-9415-2", LOW),
	11: ("Center Jet Bumper", "coil", "Brown-Orange", "J127-4", "Q54", "AE-26-1200", "A-9415-2", LOW),
	12: ("Left Slingshot", "coil", "Brown-Yellow", "J127-5", "Q52", "AE-26-1200", "A-17809", LOW),
	13: ("Right Slingshot", "coil", "Brown-Green", "J127-6", "Q50", "AE-26-1200", "A-17809-1", LOW),
	14: ("Left Gate", "coil", "Brown-Blue", "J127-7", "Q48", "A-14406", "A-17796", LOW),
	15: ("Right Gate", "coil", "Brown-Violet", "J127-8", "Q46", "A-14406", "A-17796", LOW),
	16: ("Lockup Release", "coil", "Brown-Gray", "J127-9", "Q44", "AE-26-1500", "A-17505", LOW),
	17: ("Wheel Motor", "motor", "Black-Brown", "J126-1", "Q42", "14-7990", "A-17623", FLASH),
	18: ("Upper Playfield Left Flasher", "flasher", "Black-Red", "J126-2", "Q40", _SMALL, "", FLASH),
	19: ("Right Loop Flasher", "flasher", "Black-Orange", "J126-3, J125-3", "Q38", _SMALL, "A-17803", BOTH),
	20: ("Fight Bluto Flasher", "flasher", "Black-Yellow", "J126-4", "Q36", _SMALL, "", FLASH),
	21: ("Left Loop Flasher", "flasher", "Blue-Green", "J126-5, J125-6", "Q28", _SMALL, "A-17803", BOTH),
	22: ("Animal Ramp Flasher", "flasher", "Blue-Black", "J126-6, J125-7", "Q30", _BIG, "", BOTH),
	23: ("Skill Wheel Flasher", "flasher", "Blue-Violet", "J126-7, J125-8", "Q34", _BIG, "A-12336-1", BOTH),
	24: ("Right Popper Flasher", "flasher", "Blue-Gray", "J126-8, J125-9", "Q32", _BIG, "C-13337", BOTH),
	26: ("Ramp Jackpot Flasher", "flasher", "Blue-Red", "J122-2, J124-2", "Q24", _SMALL, "A-17803", BOTH),
	27: ("Lockjaw Arrow Flasher", "flasher", "Blue-Orange", "J122-3, J124-3", "Q22", _SMALL, "", BOTH),
	28: ("Escalator Flasher", "flasher", "Blue-Yellow", "J122-4, J124-5", "Q20", _BIG, "A-12336-1", BOTH),
}
# What the solenoid table prints where the two wiring pages agree on another pin.
TABLE_PINS = {19: "J125-5", 28: "J124-4"}
# Flasher -> bulbs on the playfield, bulbs in the backbox.
FLASHER_BULBS = {18: (2, 0), 19: (1, 1), 20: (2, 0), 21: (1, 1), 22: (2, 1), 23: (1, 1), 24: (1, 1), 26: (1, 1), 27: (2, 1), 28: (1, 1)}
# Public address -> printed label, role, wire, pin, transistor, coil, assembly, supply wire, supply pin. The supply pins are those of the two circuit drawings.
FLIPPER_COILS = {
	33: ("Upper Right Flipper Power", "flipper.upper.right", "Black-Yellow", "J902-6", "Q2", "FL-11722", "A-16976-R", "Blue-Yellow", "J907-1"),
	34: ("Upper Right Flipper Hold", "flipper.upper.right", "Orange-Violet", "J902-4", "Q7", "FL-11722", "A-16976-R", "Blue-Yellow", "J907-1"),
	35: ("Upper Left Flipper Power", "flipper.upper.left", "Black-Blue", "J902-3", "Q1", "FL-11722", "A-16976-L-1", "Gray-Yellow", "J907-4"),
	36: ("Upper Left Flipper Hold", "flipper.upper.left", "Orange-Gray", "J902-1", "Q5", "FL-11722", "A-16976-L-1", "Gray-Yellow", "J907-4"),
	45: ("Lower Right Flipper Power", "flipper.lower.right", "Blue-Violet", "J902-13", "Q4", "FL-11629", "A-15849-R-2", "Blue-Yellow", "J907-7"),
	46: ("Lower Right Flipper Hold", "flipper.lower.right", "Orange-Green", "J902-11", "Q11", "FL-11629", "A-15849-R-2", "Blue-Yellow", "J907-7"),
	47: ("Lower Left Flipper Power", "flipper.lower.left", "Blue-Gray", "J902-9", "Q3", "FL-11629", "A-15849-L-2", "Gray-Yellow", "J907-9"),
	48: ("Lower Left Flipper Hold", "flipper.lower.left", "Orange-Blue", "J902-7", "Q9", "FL-11629", "A-15849-L-2", "Gray-Yellow", "J907-9"),
}

LAMPS = {
	11: "Left Lane \"O\"", 12: "Center Lane \"Y\"", 13: "Right Lane \"L\"", 14: "Fight Bluto", 15: "Right Popper Can", 16: "Right Loop Arrow", 17: "Right Loop Can", 18: "\"Hag\" Standup",
	21: "Island Rhino", 22: "Island Leopard", 23: "Island Eagle", 24: "Island Dolphin", 25: "Item Can Opener", 26: "Item Bottle", 27: "Item Ketchup", 28: "Island Panda",
	31: "Lockjaw", 32: "Never Green Co.", 33: "Earth Paving Co.", 34: "Escalator Enter", 35: "Popeye First \"E\"", 36: "Popeye \"Y\"", 37: "Popeye Second \"E\"", 38: "Item Flower",
	41: "Spillco Oil Co.", 42: "Blutonium Waste", 43: "Left Outlane", 44: "Left Flipper Lane", 45: "Right Flipper Lane", 46: "Special", 47: "Shoot Again", 48: "Save Olive",
	51: "Left Loop Arrow", 52: "Left Loop Can", 53: "Popeye First \"P\"", 54: "Popeye \"O\"", 55: "Popeye Second \"P\"", 56: "Left Ramp Arrow", 57: "Collect Item", 58: "Left Ramp Can",
	61: "\"Sea\" Standup", 62: "Animal Dolphin", 63: "Instant Multiball Arrow", 64: "Left Popper Can", 65: "Left Cheek", 66: "Right Cheek", 67: "Animal Panda", 68: "Animal Leopard",
	71: "Backbox Tail", 72: "Backbox Star", 73: "Animal Rhino", 74: "Backbox Right", 75: "Animal Eagle", 76: "Upper Ramp Left", 77: "Upper Ramp Center", 78: "Upper Ramp Right",
	81: "Upper Extra Ball", 82: "Wimpy 2X Wheel", 83: "Two Bank Upper", 84: "Two Bank Lower", 85: "Animal Jackpot", 86: "Buy-In Button", 87: "Launch Button", 88: "Start Button",
}
BOARDS = {**dict.fromkeys((11, 12, 13), "A-17624"), **dict.fromkeys(range(14, 19), "A-17600"), **dict.fromkeys((*range(21, 29), *range(31, 39), 41, 42), "A-17602"), **dict.fromkeys((53, 54, 55), "A-17603"),
	**dict.fromkeys((83, 84), "A-17853")}

# Public string -> label, feed wire, feed pins, return wire, return pins, triac, the ROM's fuse, bulb.
STRINGS = {
	0: ("Left Playfield Illumination", "Brown", "J120-1", "White-Brown", "J120-7", "Q18", "F110", "24-6549 (#44)"),
	1: ("Right Playfield Illumination", "Orange", "J120-2", "White-Orange", "J120-8", "Q10", "F109", "24-6549 (#44)"),
	2: ("General Backbox Illumination", "Yellow", "J121-3", "White-Yellow", "J121-9", "Q14", "F108", "24-8768 (#555)"),
	3: ("Backbox Title Illumination", "Green", "J121-5", "White-Green", "J121-10", "Q16", "F107", "24-8768 (#555)"),
	4: ("Upper Playfield Illumination", "Violet", "J120-6, J119-3", "White-Violet", "J120-11, J119-1", "Q12", "F106", "24-6549 (#44)"),
}
