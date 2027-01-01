"""Gilligan's Island (1991) tables of the operations manual 16-20003-101."""
from __future__ import annotations

# Column or row number -> wire, connector, driver. The start button and the other cabinet contacts use the cabinet pins.
SWITCH_COLUMNS = {1: ("Green-Brown", "J207-1", "U20-18"), 2: ("Green-Red", "J207-2", "U20-17"), 3: ("Green-Orange", "J207-3", "U20-16"), 4: ("Green-Yellow", "J207-4", "U20-15"),
	5: ("Green-Black", "J207-5", "U20-14"), 6: ("Green-Blue", "J207-6", "U20-13"), 7: ("Green-Violet", "J207-7", "U20-12"), 8: ("Green-Gray", "J207-9", "U20-11")}
SWITCH_ROWS = {1: ("White-Brown", "J209-1", "U18-11"), 2: ("White-Red", "J209-2", "U18-9"), 3: ("White-Orange", "J209-3", "U18-5"), 4: ("White-Yellow", "J209-4", "U18-7"),
	5: ("White-Green", "J209-5", "U19-11"), 6: ("White-Blue", "J209-7", "U19-9"), 7: ("White-Violet", "J209-8", "U19-5"), 8: ("White-Gray", "J209-9", "U19-7")}
SWITCH_CABINET_COLUMNS = {1: "J212-1", 2: "J212-2"}
SWITCH_CABINET_ROWS = {1: "J212-4", 2: "J212-6", 3: "J212-7", 4: "J212-8"}
LAMP_COLUMNS = {1: ("Yellow-Brown", "J138-1", "Q98"), 2: ("Yellow-Red", "J138-2", "Q97"), 3: ("Yellow-Orange", "J138-3", "Q96"), 4: ("Yellow-Black", "J138-4", "Q95"),
	5: ("Yellow-Green", "J138-5", "Q94"), 6: ("Yellow-Blue", "J138-6", "Q93"), 7: ("Yellow-Violet", "J138-7", "Q92"), 8: ("Yellow-Gray", "J138-9", "Q91")}
LAMP_ROWS = {1: ("Red-Brown", "J133-1", "Q90"), 2: ("Red-Black", "J133-2", "Q89"), 3: ("Red-Orange", "J133-4", "Q88"), 4: ("Red-Yellow", "J133-5", "Q87"),
	5: ("Red-Green", "J133-6", "Q86"), 6: ("Red-Blue", "J133-7", "Q85"), 7: ("Red-Violet", "J133-8", "Q84"), 8: ("Red-Gray", "J133-9", "Q83")}

# Public address -> label, wire, connector, receiver, earlier alias.
DEDICATED = {1: ("Left Coin Chute", "Orange-Brown", "J205-1", "U17-5", "s_coin_1"), 2: ("Center Coin Chute", "Orange-Red", "J205-2", "U17-7", "s_coin_2"),
	3: ("Right Coin Chute", "Orange-Black", "J205-3", "U17-11", "s_coin_3"), 4: ("4th Coin Chute", "Orange-Yellow", "J205-4", "U17-9", "s_coin_4"),
	5: ("Service Credits / Escape", "Orange-Green", "J205-6", "U16-9", "s_escape"), 6: ("Volume Down / Down", "Orange-Blue", "J205-7", "U16-11", "s_down"),
	7: ("Volume Up / Up", "Orange-Violet", "J205-8", "U16-7", "s_up"), 8: ("Begin Test / Enter", "Orange-Gray", "J205-9", "U16-5", "s_enter")}

# Address -> label, kind of switch, switch number, assembly number. Empty strings are dashes in the list.
_LANE = ("microswitch", "5647-12693-19", "A-12688")
_LEFT_BANK = ("leaf", "", "B-12912-16")
_RIGHT_BANK = ("leaf", "", "B-12912-5")
_LAGOON = ("leaf", "", "B-14060-10")
SWITCHES = {
	11: ("Right Flipper", "leaf", "SW-10A-48", "A-9990-1"), 12: ("Left Flipper", "leaf", "SW-10A-48", "A-9990-1"), 13: ("Start Button", "button", "", "20-9663-1"), 14: ("Plumb Bob Tilt", "tilt", "", "20-6502-A"),
	16: ("Trough Left", "microswitch", "5647-12693-08", "A-11680"), 17: ("Trough Right", "microswitch", "5647-09957-00", "B-11348"), 18: ("Outhole", "microswitch", "5647-12133-12", "A-10417"),
	21: ("Slam Tilt", "tilt", "", "27-1066"), 22: ("Coin Door Closed", "microswitch", "", "A-8630"), 23: ("Ticket Opto", "opto", "", ""), 24: ("Always Closed", "other", "", "A-8630"),
	25: ("Left Outlane", *_LANE), 26: ("Left Return Lane", *_LANE), 27: ("Right Return Lane", *_LANE), 28: ("Right Outlane", *_LANE),
	31: ("Payoff Middle Left", *_LANE), 32: ("Right 10 Points", "leaf", "", "B-4834-K"), 33: ("Left Lock", *_LANE), 35: ("Left Standup Target", "leaf", "", "B-14060-8"),
	36: ("Left Bank Left Target", *_LEFT_BANK), 37: ("Left Bank Middle Target", *_LEFT_BANK), 38: ("Left Bank Right Target", *_LEFT_BANK),
	41: ("Left Jet Bumper", "leaf", "SW-1A-87", "B-13267"), 42: ("Right Jet Bumper", "leaf", "SW-1A-87", "B-13267"), 43: ("Bottom Jet Bumper", "leaf", "SW-1A-187", "B-13267"),
	44: ("Left Slingshot", "leaf", "A-4834-H", "B-8284-1"), 45: ("Right Slingshot", "leaf", "A-4834-H", "B-8284-1"),
	46: ("Right Bank Left Target", *_RIGHT_BANK), 47: ("Right Bank Middle Target", *_RIGHT_BANK), 48: ("Right Bank Right Target", *_RIGHT_BANK),
	51: ("Lagoon \"N\" Target", *_LAGOON), 52: ("Lagoon Second \"O\" Target", *_LAGOON), 53: ("Lagoon First \"O\" Target", *_LAGOON),
	54: ("Lagoon \"G\" Target", *_LAGOON), 55: ("Lagoon \"A\" Target", *_LAGOON), 56: ("Lagoon \"L\" Target", *_LAGOON),
	57: ("Ramp Standup Target", "leaf", "", "B-12583-2"), 58: ("Jet 10 Points", "leaf", "", "B-4834-K"),
	61: ("Island Entrance", *_LANE), 62: ("Ramp Status", "microswitch", "5647-12001-00", ""), 63: ("Left Loop", *_LANE), 64: ("Right Loop", *_LANE), 65: ("S Turn", *_LANE),
	66: ("Ball Popper", "microswitch", "5647-12073-24", ""), 67: ("Top Eject", "microswitch", "5647-12133-11", "A-9381-R"), 68: ("Top Right Lane", *_LANE),
	71: ("Payoff Top Left", "microswitch", "5647-12073-13", "A-12163-1"), 72: ("Payoff Top Right", "microswitch", "5647-12073-36", "B-13243"),
	73: ("Payoff Bottom Right", "microswitch", "5647-12073-21", "A-12556"), 74: ("Payoff Bottom Left", "microswitch", "5647-12073-21", "A-12556"),
	75: ("Lock Lane", *_LANE), 76: ("Wheel Lock", "microswitch", "5647-12073-08", ""), 77: ("Wheel Opto", "opto", "A-14534-AI", "A-14534-1"), 78: ("Shooter Lane", "microswitch", "5647-12693-04", "A-11619-1"),
	83: ("Top Left Loop", *_LANE), 84: ("Top Right Loop", *_LANE),
}

# Address -> label, kind, wire, pins, driver, part, assembly, supply.
HIGH, LOW, RAMP, FLASH, TWELVE = (("Violet-Yellow", "J107-3", 50), ("Violet-Orange", "J107-2", 50), ("Violet-Green", "J107-1", 50), ("Red-White", "J107-6", 20), ("Gray-Yellow", "J118-2", 12))
_BIG, _SMALL = "24-8802 (#906)", "24-8704 (#89), 24-8802 (#906)"
SOLENOIDS = {
	1: ("Left Lock Kicker", "coil", "Violet-Brown", "J130-1", "Q82", "AE-23-800", "B-13959", HIGH),
	2: ("Island Lock Release", "coil", "Violet-Red", "J130-2", "Q80", "A-14701", "A-14651", HIGH),
	3: ("Outhole Kicker", "coil", "Violet-Orange", "J130-4", "Q78", "AE-26-1200", "A-8039-3", HIGH),
	4: ("Ball Popper", "coil", "Violet-Yellow", "J130-5", "Q76", "AE-26-1200", "A-14586", HIGH),
	5: ("Right Slingshot", "coil", "Violet-Green", "J130-6", "Q64", "AE-26-1500", "B-11203-L-1", HIGH),
	6: ("Left Slingshot", "coil", "Violet-Blue", "J130-7", "Q66", "AE-26-1500", "B-11203-R-1", HIGH),
	7: ("Knocker", "coil", "Violet-Black", "J130-8", "Q68", "AE-23-800", "B-10686-1", HIGH),
	8: ("Kickback", "coil", "Violet-Gray", "J130-9", "Q70", "AE-23-800", "B-11873", HIGH),
	9: ("Island Motor", "motor", "Brown-Black", "J127-1", "Q58", "14-7964-1", "A-14593-1", TWELVE),
	10: ("Ball Release", "coil", "Brown-Red", "J127-3", "Q56", "AE-26-1200", "C-9638", LOW),
	11: ("Island Lock Hold", "coil", "Brown-Orange", "J127-4", "Q54", "A-14701", "A-14651", LOW),
	12: ("Island Light", "flasher", "Brown-Yellow", "J127-5", "Q52", _BIG, "", LOW),
	13: ("Left Jet Bumper", "coil", "Brown-Green", "J127-6", "Q50", "AE-26-1200", "A-12842-2", LOW),
	14: ("Right Jet Bumper", "coil", "Brown-Blue", "J127-7", "Q48", "AE-26-1200", "A-12842-2", LOW),
	15: ("Bottom Jet Bumper", "coil", "Brown-Violet", "J127-8", "Q46", "AE-26-1200", "A-14746", LOW),
	16: ("Top Eject", "coil", "Brown-Gray", "J127-9", "Q44", "AE-28-1500", "B-9361-R-5", LOW),
	17: ("Head 1 Flasher", "flasher", "Black-Brown", "J126-1, J125-1", "Q42", _BIG, "", FLASH),
	18: ("Island Flasher", "flasher", "Black-Red", "J126-2, J125-2", "Q40", _SMALL, "", FLASH),
	19: ("Left Bank Flasher", "flasher", "Black-Orange", "J126-3, J125-3", "Q38", _SMALL, "", FLASH),
	20: ("Left Flipper Flasher", "flasher", "Black-Yellow", "J126-4, J125-5", "Q36", _SMALL, "", FLASH),
	21: ("Right Flipper Flasher", "flasher", "Blue-Green", "J126-5, J125-6", "Q28", _SMALL, "", FLASH),
	22: ("Head 2 Flasher", "flasher", "Blue-Black", "J126-6, J125-7", "Q30", _BIG, "", FLASH),
	23: ("Ramp Up", "coil", "Blue-Violet", "J126-7", "Q34", "AE-26-1200", "B-11304-3", RAMP),
	24: ("Ramp Down", "coil", "Blue-Gray", "J126-8", "Q32", "SM1-26-600", "B-11304-3", RAMP),
	25: ("Right Bank Flasher", "flasher", "Blue-Brown", "J122-1, J123-1", "Q26", _SMALL, "", FLASH),
	26: ("Treasure Flasher", "flasher", "Blue-Red", "J122-2, J123-3", "Q24", _BIG, "", FLASH),
	27: ("Title Flasher", "flasher", "Blue-Orange", "J123-4", "Q22", _BIG, "", FLASH),
	28: ("Professor Flasher", "flasher", "Blue-Yellow", "J123-5", "Q20", _BIG, "", FLASH),
}
# What the solenoid table prints where its pins differ from the two wiring pages.
TABLE_PINS = {17: "J125-1", 20: "J126-4", 21: "J126-6 and J125-6", 22: "J126-7 and J125-7", 23: "J126-8 and J125-8", 24: "J126-9 and J125-9", 25: "J122-1", 26: "J122-2", 27: "J122-3", 28: "J122-4"}
# Flasher -> bulbs on the playfield, bulbs in the backbox.
FLASHER_BULBS = {12: (1, 0), 17: (1, 1), 18: (1, 1), 19: (1, 1), 20: (1, 1), 21: (1, 1), 22: (1, 1), 25: (1, 1), 26: (1, 1), 27: (0, 2), 28: (0, 1)}

LAMPS = {
	11: "Outlane Bonus Ball", 12: "Outlane 2 Million", 13: "Outlane Gift of Gods", 14: "Outlane 500K", 15: "Outlane 100K", 16: "Left Return Lane", 17: "Right Return Lane", 18: "Right Outlane",
	21: "Lagoon \"N\"", 22: "Lagoon Second \"O\"", 23: "Lagoon First \"O\"", 24: "Lagoon \"G\"", 25: "Lagoon \"A\"", 26: "Lagoon \"L\"", 27: "Top Lock Top", 28: "Top Lock Bottom",
	31: "Left Bank Left", 32: "Left Bank Middle", 33: "Left Bank Right", 34: "Right Bank Left", 35: "Right Bank Middle", 36: "Right Bank Right", 37: "Popper Ready Top", 38: "Popper Ready Bottom",
	41: "Formula Coconuts", 42: "Formula Bananas", 43: "Formula Shrunken Head", 44: "Formula Pineapples", 45: "Formula Shell", 46: "Formula Turtle Eggs", 47: "Formula Rope", 48: "Bonus Ball",
	51: "Leaf 1", 52: "Leaf 2", 53: "Leaf 3", 54: "Leaf 4", 55: "Leaf 5", 56: "Treasure", 57: "Head Hunter", 58: "Bananas",
	61: "Turtle Top", 62: "Turtle Bottom", 63: "Turtle 2", 64: "Turtle 3", 65: "Kona Top", 66: "Kona Bottom", 67: "Jungle Run Top", 68: "Jungle Run Bottom",
	71: "Eject Kicker", 72: "Eject Ramp Down 200K", 73: "Eject Spot", 74: "Eject Ramp Down 100K", 76: "Rope Top", 77: "Rope Bottom", 88: "Start Button",
}
BAYONET_LAMPS = {16, 17, 18, 26, 27, 28, 37, 38, 47, 48, 56, 57, 58, 61, 65, 66, 67, 68, 76, 77}

# Public string -> label, feed wire, feed pins, return wire, return pins, triac, printed fuse, the ROM's fuse.
STRINGS = {
	0: ("Left Backbox Illumination", "Brown", "J121-1", "White-Brown", "J121-7", "Q18", "F10", "F110"),
	1: ("Bottom Playfield Illumination", "Orange", "J120-2, J121-2", "White-Orange", "J120-8, J121-8", "Q10", "F9", "F109"),
	2: ("Middle Playfield Illumination", "Yellow", "J120-3", "White-Yellow", "J120-9", "Q14", "F8", "F108"),
	3: ("Right Backbox Illumination", "Green", "J121-5", "White-Green", "J121-10", "Q16", "F7", "F107"),
	4: ("Top Playfield Illumination", "Violet", "J120-6, J119-3", "White-Violet", "J120-11, J119-1", "Q12", "F6", "F106"),
}
