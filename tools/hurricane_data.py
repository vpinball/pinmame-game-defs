"""Hurricane (1991) tables of the operations manual 16-50012 with its two amendments."""
from __future__ import annotations

# Column or row number -> wire, connector, driver. The start button, its lamp and the other cabinet contacts use the cabinet pins.
SWITCH_COLUMNS = {1: ("Green-Brown", "J207-1", "U20-18"), 2: ("Green-Red", "J207-2", "U20-17"), 3: ("Green-Orange", "J207-3", "U20-16"), 4: ("Green-Yellow", "J207-4", "U20-15"),
	5: ("Green-Black", "J207-5", "U20-14"), 6: ("Green-Blue", "J207-6", "U20-13"), 7: ("Green-Violet", "J207-7", "U20-12"), 8: ("Green-Gray", "J207-8", "U20-11")}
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
	5: ("Escape / Service Credits", "Orange-Green", "J205-6", "U16-9", "s_escape"), 6: ("Down / Volume Down", "Orange-Blue", "J205-7", "U16-11", "s_down"),
	7: ("Up / Volume Up", "Orange-Violet", "J205-8", "U16-7", "s_up"), 8: ("Enter / Begin Test", "Orange-Gray", "J205-9", "U16-5", "s_enter")}

# Address -> label, kind of switch, switch number, assembly number. Empty strings are dashes in the list.
_LANE = ("microswitch", "5647-12693-19", "A-12688")
_TARGET = ("leaf", "SW-1A-170-4", "B-12039-4")
_JET = ("leaf", "SW-11A-37", "B-12030-2")
SWITCHES = {
	11: ("Right Flipper", "leaf", "SW-10A-48", "A-9990-1"), 12: ("Left Flipper", "leaf", "SW-10A-48", "A-9990-1"), 13: ("Start Button", "button", "", "20-9663-3"), 14: ("Plumb Bob Tilt", "tilt", "", "20-6502-A"),
	15: ("Outhole", "microswitch", "5647-12133-12", "A-10417"), 16: ("Trough 1 (Right)", "microswitch", "5647-12693-08", "A-11680"), 17: ("Trough 2 (Middle)", "microswitch", "5647-09957-00", "B-8925"),
	18: ("Trough 3 (Left)", "microswitch", "5647-09957-00", "B-8925"), 21: ("Slam Tilt", "tilt", "", "20-1066"), 22: ("Coin Door Closed", "microswitch", "", "A-8630"), 23: ("Ticket Dispenser", "opto", "", ""),
	24: ("Always Closed", "other", "", "A-8630"), 25: ("Right Slingshot", "leaf", "", "B-8284-1"), 26: ("Right Return Lane", *_LANE), 27: ("Right Outlane", *_LANE),
	28: ("Ball Shooter Lane", "microswitch", "5647-12693-04", "A-11619-2"), 31: ("Ferris Wheel Entry", "opto", "A-14232", "A-14725"),
	33: ("Left Drop Target 1 (Front)", "opto", "", "A-13595-3"), 34: ("Left Drop Target 2 (Middle)", "opto", "", "A-13595-3"), 35: ("Left Drop Target 3 (Rear)", "opto", "", "A-13595-3"),
	36: ("Left Slingshot", "leaf", "", "B-8284-1"), 37: ("Left Return Lane", *_LANE), 38: ("Left Outlane", *_LANE),
	42: ("Right Standup Target 1 (Rear)", *_TARGET), 43: ("Right Standup Target 2", *_TARGET), 44: ("Right Standup Target 3", *_TARGET), 45: ("Right Standup Target 4 (Front)", *_TARGET),
	51: ("Left Jet Bumper", *_JET), 52: ("Right Jet Bumper", *_JET), 53: ("Bottom Jet Bumper", *_JET), 55: ("Dunk the Dummy Target", *_TARGET),
	56: ("Left Juggler", "microswitch", "", "A-11657"), 57: ("Right Juggler", "microswitch", "5647-12133-11", "A-9381-R"),
	61: ("Hurricane Ramp Entry", "microswitch", "", ""), 62: ("Hurricane Ramp Exit", "microswitch", "", ""), 63: ("Comet Ramp Entry", "microswitch", "", ""), 64: ("Comet Ramp Exit", "microswitch", "", ""),
}

# Address -> label, kind, wire, playfield pin, other pin, driver, part, assembly, supply.
HIGH, LOW, RED_WHITE, RED, TWELVE = (("Violet-Yellow", "J107-3", 50), ("Violet-Orange", "J107-2", 50), ("Red-White", "J107-6", 20), ("Red", "J107-5", 20), ("Gray-Yellow", "J116-2", 12))
_BIG, _SMALL = "24-8802 (#906)", "24-8704 (#89), 24-8802 (#906)"
SOLENOIDS = {
	1: ("Backbox Disc Motor", "motor", "Violet-Brown", "", "J132-1", "Q82", "14-7967", "A-14750", TWELVE),
	2: ("Left Drop Target Bank Reset", "coil", "Violet-Red", "J130-2", "", "Q80", "AE-26-1200", "A-13595-3", HIGH),
	4: ("Left Juggler", "coil", "Violet-Yellow", "J130-5", "", "Q76", "AE-24-900", "D-11335-1", HIGH),
	5: ("Right Juggler", "coil", "Violet-Green", "J130-6", "", "Q64", "AE-26-1500", "B-9361-R-1", HIGH),
	6: ("Ferris Wheel Motor", "motor", "Violet-Blue", "J130-7", "", "Q66", "14-7964-1", "A-14593-1", TWELVE),
	7: ("Knocker", "coil", "Violet-Black", "J130-8", "", "Q68", "AE-23-800", "B-10686-1", HIGH),
	9: ("Outhole Kicker", "coil", "Brown-Black", "J127-1", "", "Q58", "AE-27-1200", "A-8039-3", LOW),
	10: ("Ball Release", "coil", "Brown-Red", "J127-3", "", "Q56", "AE-26-1200", "A-14375-1", LOW),
	11: ("Left Slingshot", "coil", "Brown-Orange", "J127-4", "", "Q54", "AE-26-1500", "B-11203-R-1", LOW),
	12: ("Right Slingshot", "coil", "Brown-Yellow", "J127-5", "", "Q52", "AE-26-1500", "B-11203-R-1", LOW),
	13: ("Left Jet Bumper", "coil", "Brown-Green", "J127-6", "", "Q50", "AE-26-1200", "A-9415-2", LOW),
	14: ("Right Jet Bumper", "coil", "Brown-Blue", "J127-7", "", "Q48", "AE-26-1200", "A-9415-2", LOW),
	15: ("Bottom Jet Bumper", "coil", "Brown-Violet", "J127-8", "", "Q46", "AE-26-1200", "A-9415-2", LOW),
	17: ("Right Side Flashers", "flasher", "Black-Brown", "J126-1", "J125-1", "Q42", _BIG, "C-13337, A-12336-1", RED),
	18: ("Top Right Flashers", "flasher", "Black-Red", "J126-2", "J125-2", "Q40", _BIG, "C-13337, A-12336-1", RED),
	19: ("All Scores X5 Flashers", "flasher", "Black-Orange", "J126-3", "J125-3", "Q38", _BIG, "A-12336-1", RED_WHITE),
	20: ("Comet Million Flashers", "flasher", "Black-Yellow", "J126-4", "J125-5", "Q36", _BIG, "A-12336-1", RED),
	21: ("Jackpot Flashers", "flasher", "Blue-Green", "J126-5", "J125-6", "Q28", _BIG, "A-12336-1", RED_WHITE),
	22: ("Ferris Wheel Flashers", "flasher", "Blue-Black", "J126-6", "J125-7", "Q30", _BIG, "A-12336-1", RED),
	23: ("Top Left Flashers", "flasher", "Blue-Violet", "J126-7", "J125-8", "Q34", _BIG, "C-13337, A-12336-1", RED),
	24: ("Left Return Lane Flashers", "flasher", "Blue-Gray", "J126-8", "J125-9", "Q32", _SMALL, "A-8798, A-12336-1", RED_WHITE),
	25: ("Right Return Lane Flashers", "flasher", "Blue-Brown", "J122-1", "J123-1", "Q26", _SMALL, "A-8798, A-12336-1", RED),
	26: ("Jet Bumper Flashers", "flasher", "Blue-Red", "J122-2", "J123-3", "Q24", _BIG, "A-12336-1", RED_WHITE),
	27: ("Dunk the Dummy Flashers", "flasher", "Blue-Orange", "J122-3", "J123-4", "Q22", _SMALL, "A-8798, A-12336-1", RED_WHITE),
	28: ("Left Side Flashers", "flasher", "Blue-Yellow", "J122-4", "J123-5", "Q20", _SMALL, "A-8798, A-12336-1", RED_WHITE),
}
UNUSED_SOLENOIDS = {3: ("Violet-Orange", "Q78"), 8: ("Violet-Gray", "Q70"), 16: ("Brown-Gray", "Q44")}
# Flasher -> bulbs on the playfield, bulbs elsewhere.
FLASHER_BULBS = {17: (2, 1), 18: (2, 1), 19: (1, 1), 20: (1, 1), 21: (1, 1), 22: (1, 1), 23: (2, 1), 24: (1, 1), 25: (1, 1), 26: (1, 1), 27: (1, 1), 28: (2, 1)}

LAMPS = {
	11: "Left Clown Eye", 12: "Right Clown Eye", 13: "Left Clown Cheek", 14: "Clown Nose", 15: "Right Clown Cheek", 16: "Clown Mouth", 17: "Left Outlane", 18: "Left Return Lane",
	21: "Bonus 2X", 22: "Bonus 3X", 23: "Bonus 4X", 24: "Bonus 5X", 25: "Bonus 6X", 26: "Left Drop Target 1", 27: "Left Drop Target 2", 28: "Left Drop Target 3",
	31: "Palace \"P\"", 32: "Palace First \"A\"", 33: "Palace \"L\"", 34: "Palace Second \"A\"", 35: "Palace \"C\"", 36: "Palace \"E\"", 37: "Right Outlane", 38: "Right Return Lane",
	41: "Special", 42: "Clown Time", 43: "Spot Palace", 44: "Skill Shot", 45: "Hurricane Value", 46: "Hurricane 1 Million", 47: "Hurricane 2 Million", 48: "Hurricane 5 Million",
	51: "Lock 2", 52: "Lock 1", 53: "Mystery", 54: "Jackpot", 55: "Play It Again", 56: "Quick Score", 57: "Ferris Wheel", 58: "Comet Million",
	61: "Comet 50K", 62: "Comet 100K", 63: "Comet 200K", 64: "Comet 300K", 68: "Dunk the Dummy",
	71: "All Scores X2", 72: "All Scores X3", 73: "All Scores X5", 74: "Palace Clock", 75: "Right Standup Target 4", 76: "Right Standup Target 3", 77: "Right Standup Target 2", 78: "Right Standup Target 1",
	81: "Juggler 1", 82: "Juggler 2", 83: "Juggler 3", 84: "Juggler 4", 85: "Flipper Lanes", 86: "Start Button", 87: "Left Slingshot", 88: "Right Slingshot",
}
UNUSED_LAMPS = {65: "Left Jet Bumper", 66: "Right Jet Bumper", 67: "Bottom Jet Bumper"}
BAYONET_LAMPS = {17, 18, 26, 27, 28, 37, 38, 54, 55, 56, 57, 58, 68, 71, 72, 73, 74, 85, 86, 87, 88}

# Public string -> label, feed wire, feed pins, return wire, return pins, triac, printed fuse, the ROM's fuse, bulb.
STRINGS = {
	0: ("Backbox G.I. String 1", "Brown", "J121-1", "White-Brown", "J121-7", "Q18", "F107", "F110", "24-8768 (#555)"),
	1: ("Backbox G.I. String 2", "Orange", "J121-2", "White-Orange", "J121-8", "Q10", "F106", "F109", "24-8768 (#555)"),
	2: ("Playfield G.I. Left and Center", "Yellow", "J120-3", "White-Yellow", "J120-9", "Q14", "F110", "F108", "24-6549 (#44)"),
	3: ("Backbox G.I. String 3", "Green", "J121-5", "White-Green", "J121-10", "Q16", "F108", "F107", "24-8768 (#555)"),
	4: ("Playfield G.I. Right and Rear", "Violet", "J120-6, J119-3", "White-Violet", "J120-11, J119-1", "Q12", "F109", "F106", "24-6549 (#44)"),
}
