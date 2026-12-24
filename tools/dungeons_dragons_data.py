"""Reviewed device tables of Bally Dungeons & Dragons, shared by its curator and its runtime summary."""

from __future__ import annotations

MACHINE_ID = "bally.dungeons-dragons.1987"

# Wire colours by the code printed in the manual: body digit, then tracer digit.
WIRE_COLOURS = {"1": "RED", "2": "BLU", "3": "YEL", "4": "GRN", "5": "WHT", "6": "BRN", "7": "ORN", "8": "BLK", "9": "GRY"}


def colour(code: str) -> str:
	"""``"511"`` is white with a violet tracer; ``"10"`` is plain red."""
	body, tracer = WIRE_COLOURS[code[0]], code[1:]
	if tracer in ("", "0"):
		return body
	return f"{body}/{'VIO' if tracer == '11' else WIRE_COLOURS[tracer]}"


# Matrix lines on the two switch connectors: (pin, wire code).
PLAYFIELD_STROBES = {0: ("CJ4-15", "51"), 1: ("CJ4-14", "52"), 2: ("CJ4-13", "53"), 3: ("CJ4-12", "54"), 4: ("CJ4-11", "56"), 5: ("CJ4-1", "511")}
PLAYFIELD_RETURNS = {0: ("CJ4-10", "10"), 1: ("CJ4-9", "20"), 2: ("CJ4-8", "30"), 3: ("CJ4-7", "40"), 4: ("CJ4-6", "50"), 5: ("CJ4-4", "60"), 6: ("CJ4-3", "70"), 7: ("CJ4-2", "80")}
CABINET_STROBES = {0: ("CJ3-15", "13"), 1: ("CJ3-14", "14"), 2: ("CJ3-13", "74"), 3: ("CJ3-12", "35")}
CABINET_RETURNS = {0: ("CJ3-10", "15"), 1: ("CJ3-9", "65"), 2: ("CJ3-8", "20"), 3: ("CJ3-7", "21"), 4: ("CJ3-6", "97"), 5: ("CJ3-5", "30"), 6: ("CJ3-4", "27")}
CABINET = {5, 6, 7, 9, 10, 11, 14, 15}
KEYPAD = {1: "ENTER", 2: "0", 3: "CLEAR", 4: "GAME", 9: "3", 10: "2", 11: "1", 12: "A", 17: "6", 18: "5", 19: "4", 20: "B", 25: "9", 26: "8", 27: "7", 28: "C"}
CAPACITOR = {1, 2, 3, 4, 12, 13, 25, 26, 27, 28, 29, 30, 36, 37, 38, 43}

# number: (id, label, the ROM's name in its switch test, switch type where a source states one)
SWITCHES = {
	1: ("dust-target-1", "Dust Target 1 (Left)", "DUST 1 LEFT", "unknown"),
	2: ("dust-target-2", "Dust Target 2", "DUST 2", "unknown"),
	3: ("dust-target-3", "Dust Target 3", "DUST 3", "unknown"),
	4: ("dust-target-4", "Dust Target 4 (Right)", "DUST 4 RIGHT", "unknown"),
	5: ("left-ball-saver-button", "Left Ball Saver Button", "LEFT CABINET", "button"),
	6: ("credit-button", "Credit Button", "NEW GAME", "button"),
	7: ("right-ball-saver-button", "Right Ball Saver Button", "RIGHT CABINET", "button"),
	8: ("outhole", "Outhole", "OUTHOLE", "unknown"),
	9: ("right-coin", "Right Coin Switch", "RIGHT COIN", "unknown"),
	10: ("left-coin", "Left Coin Switch", "LEFT COIN", "unknown"),
	11: ("middle-coin", "Middle Coin Switch", "MIDDLE COIN", "unknown"),
	12: ("left-return-lane", "Left Return Lane", "LEFT RETLANE", "unknown"),
	13: ("right-return-lane", "Right Return Lane", "RIGHT RETLANE", "unknown"),
	14: ("slam", "Slam Switch", "SLAM", "unknown"),
	15: ("tilt", "Tilt", "TILT", "tilt"),
	16: ("rebound", "Rebound", "REBOUND", "unknown"),
	17: ("top-bumper", "Top Bumper", "TOP BUMPER", "unknown"),
	18: ("left-bumper", "Left Bumper", "LEFT BUMPER", "unknown"),
	19: ("right-bumper", "Right Bumper", "RIGHT BUMPER", "unknown"),
	20: ("bottom-bumper", "Bottom Bumper", "BOTTOM BUMPER", "unknown"),
	21: ("left-slingshot", "Left Slingshot", "LEFT SLING", "unknown"),
	22: ("right-slingshot", "Right Slingshot", "RIGHT SLING", "unknown"),
	23: ("left-dragons-lair", "Left Dragon's Lair", "DRAGONS LAIR LT", "unknown"),
	24: ("right-dragons-lair", "Right Dragon's Lair", "DRAGONS LAIR RT", "unknown"),
	25: ("shield-target-1", "Shield Target 1 (Left)", "SHIELD 1 LEFT", "unknown"),
	26: ("shield-target-2", "Shield Target 2 (Middle)", "SHIELD 2", "unknown"),
	27: ("shield-target-3", "Shield Target 3 (Right)", "SHIELD 3 RIGHT", "unknown"),
	28: ("sword-target-1", "Sword Target 1 (Left)", "SWORD 1 LEFT", "unknown"),
	29: ("sword-target-2", "Sword Target 2 (Middle)", "SWORD 2", "unknown"),
	30: ("sword-target-3", "Sword Target 3 (Right)", "SWORD 3 RIGHT", "unknown"),
	31: ("left-teleport-empty", "Left Teleport Block Down", "TELE LT EMPTY", "leaf"),
	32: ("left-teleport-loaded", "Left Teleport Ball Present", "TELE LT LOADED", "leaf"),
	33: ("drop-target-bottom", "Bell Tower Drop Target, Bottom", "BOTTOM DT", "unknown"),
	34: ("drop-target-middle", "Bell Tower Drop Target, Middle", "MIDDLE DT", "unknown"),
	35: ("drop-target-top", "Bell Tower Drop Target, Top", "TOP DT", "unknown"),
	36: ("skill-lane-lower", "Inclined Lane Lower Rollover", "SKILL 1 LOWER", "unknown"),
	37: ("skill-lane-upper", "Inclined Lane Upper Rollover", "SKILL 2 MIDDLE", "unknown"),
	38: ("back-panel-entrance-gate", "Back Panel Entrance Gate", "SKILL 3 TOP", "unknown"),
	39: ("right-teleport-empty", "Right Teleport Block Down", "TELE RT EMPTY", "leaf"),
	40: ("right-teleport-loaded", "Right Teleport Ball Present", "TELE RT LOADED", "leaf"),
	41: ("left-return-gate", "Left Wire Ramp Gate", "LEFT GATE", "unknown"),
	42: ("back-panel-exit-gate", "Back Panel Exit Gate", "LEVEL SWITCH", "unknown"),
	43: ("million-gate", "Bell Tower Rear Gate", "MILLION SWITCH", "unknown"),
	44: ("restore-weapons", "Restore Weapons Rollover", "RESTORE WEAPONS", "unknown"),
	45: ("switch-45", "Switch 45 (Not Fitted)", "SWITCH 45", "none"),
	46: ("trough-left", "Trough Left", "OUTHOLE 1 LEFT", "opto"),
	47: ("trough-middle", "Trough Middle", "OUTHOLE 2 MIDL", "opto"),
	48: ("trough-right", "Trough Right", "OUTHOLE 3 RIGHT", "opto"),
}
SWITCH_QUANTITIES = {12: 2, 13: 2, 21: 2, 22: 2}

# public: (id, label, transistor, connector pin, control wire code), from the driver listing of drawing M051-00H06-A012
SOLENOIDS = {
	1: ("top-bumper", "Top Bumper", "Q11", "CJ6-1", "31"),
	2: ("left-bumper", "Left Bumper", "Q12", "CJ6-2", "32"),
	3: ("right-bumper", "Right Bumper", "Q13", "CJ6-3", "34"),
	4: ("bottom-bumper", "Bottom Bumper", "Q14", "CJ6-4", "35"),
	5: ("left-slingshot", "Left Slingshot", "Q16", "CJ8-7", "27"),
	6: ("right-slingshot", "Right Slingshot", "Q15", "CJ8-6", "25"),
	7: ("drop-target-reset", "Drop Target Reset", "Q17", "CJ6-5", "36"),
	8: ("left-lair-kicker", "Left Dragon's Lair Kicker", "Q18", "CJ9-1", "51"),
	9: ("right-lair-kicker", "Right Dragon's Lair Kicker", "Q19", "CJ9-2", "52"),
	10: ("left-teleport", "Left Teleport Raise", "Q20", "CJ9-3", "53"),
	11: ("right-teleport", "Right Teleport Raise", "Q21", "CJ9-4", "54"),
	12: ("trough-eject", "Trough Eject", "Q22", "CJ9-6", "56"),
	14: ("outhole-kicker", "Outhole Kicker", "Q39", "CJ9-8", "58"),
	15: ("knocker", "Knocker", "Q40", "CJ9-11", "59"),
	18: ("right-ball-saver", "Right Ball Saver", "Q10", "CJ6-7", "311"),
	19: ("flipper-enable", "Flipper Enable", "Q07", "CJ6-8", "90"),
	20: ("left-ball-saver", "Left Ball Saver", "Q08", "CJ9-10", "24"),
}
# The coil test's order, with the pin the ROM shows where it differs from the manual.
COIL_TEST = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 18, 20, 19)
ROM_COIL_PINS = {20: "CJ7-3"}

S, B, T = "standard", "bright", "topbox"
# printed: (public, id, label, connector pin, SCR, wire code, type)
LAMPS = {
	1: (1, "shield-1", "Shield 1 (Left)", "CJ10-1", "Q23", "12", S), 2: (17, "shield-2", "Shield 2 (Middle)", "CJ10-7", "Q70", "24", S), 3: (33, "shield-3", "Shield 3 (Right)", "CJ10-16", "Q55", "38", S),
	4: (2, "sword-1", "Sword 1 (Left)", "CJ10-2", "Q24", "13", S), 5: (18, "sword-2", "Sword 2 (Middle)", "CJ10-8", "Q41", "25", S), 6: (34, "sword-3", "Sword 3 (Right)", "CJ10-17", "Q56", "41", S),
	7: (19, "extra-life", "Extra Life", "CJ10-9", "Q42", "26", S), 8: (35, "flame-20k", "Dragon's Flame 20K", "CJ10-18", "Q57", "43", S), 9: (4, "flame-19k", "Dragon's Flame 19K", "CJ10-4", "Q26", "15", S),
	10: (20, "flame-18k", "Dragon's Flame 18K", "CJ10-11", "Q43", "31", S), 11: (36, "flame-17k", "Dragon's Flame 17K", "CJ10-19", "Q58", "45", S), 12: (5, "flame-16k", "Dragon's Flame 16K", "CJ10-5", "Q27", "18", S),
	13: (21, "flame-15k", "Dragon's Flame 15K", "CJ10-12", "Q44", "32", S), 14: (37, "flame-14k", "Dragon's Flame 14K", "CJ10-14", "Q59", "37", S), 15: (6, "flame-13k", "Dragon's Flame 13K", "CJ10-6", "Q28", "21", S),
	16: (22, "flame-12k", "Dragon's Flame 12K", "CJ10-10", "Q45", "28", S), 17: (38, "flame-11k", "Dragon's Flame 11K", "CJ10-13", "Q60", "36", S), 18: (7, "flame-10k", "Dragon's Flame 10K", "CJ11-8", "Q29", "64", S),
	19: (23, "flame-9k", "Dragon's Flame 9K", "CJ11-16", "Q46", "78", S), 20: (39, "flame-8k", "Dragon's Flame 8K", "CJ11-6", "Q61", "62", S), 21: (8, "flame-7k", "Dragon's Flame 7K", "CJ11-12", "Q30", "72", S),
	22: (24, "flame-6k", "Dragon's Flame 6K", "CJ11-11", "Q47", "71", S), 23: (40, "flame-5k", "Dragon's Flame 5K", "CJ11-4", "Q62", "61", S), 24: (9, "flame-4k", "Dragon's Flame 4K", "CJ11-13", "Q31", "73", S),
	25: (25, "flame-3k", "Dragon's Flame 3K", "CJ11-10", "Q48", "68", S), 26: (41, "flame-2k", "Dragon's Flame 2K", "CJ11-3", "Q63", "59", S), 27: (10, "flame-1k", "Dragon's Flame 1K", "CJ11-14", "Q32", "74", S),
	28: (26, "dust-1", "Dust 1 (Left)", "CJ11-9", "Q49", "67", S), 29: (42, "dust-2", "Dust 2", "CJ11-2", "Q64", "58", S), 30: (11, "dust-3", "Dust 3", "CJ11-15", "Q33", "75", S), 31: (27, "dust-4", "Dust 4 (Right)", "CJ11-7", "Q50", "63", S),
	32: (43, "topper-left-flash", "Topper Left Reflector", "CJ11-1", "Q65", "48", T), 33: (12, "right-slingshot-flash", "Right Slingshot Bright Light", "CJ13-1", "Q34", "81", B),
	34: (28, "sword-flash", "Sword Bright Light", "CJ13-8", "Q51", "93", B), 35: (44, "topper-dragon-3", "Topper Dragon 3", "CJ13-6", "Q66", "87", T),
	36: (13, "million-flash", "Mystical Million Bright Light", "CJ13-2", "Q35", "83", B), 37: (29, "shield-flash", "Shield Bright Light", "CJ13-13", "Q52", "97", B),
	38: (45, "skill-lane-middle-flash", "Inclined Lane Middle Bright Light", "CJ13-5", "Q67", "86", B), 39: (14, "drop-target-flash", "Bell Tower Bright Light", "CJ13-3", "Q36", "84", B),
	40: (30, "left-return-lane", "Left Return Lane Stars", "CJ13-12", "Q53", "96", S), 41: (46, "right-return-lane", "Right Return Lane Stars", "CJ13-10", "Q68", "94", S),
	42: (15, "flame-2x", "Dragon's Flame 2X", "CJ13-4", "Q37", "85", S), 43: (31, "flame-3x", "Dragon's Flame 3X", "CJ13-11", "Q54", "95", S),
	44: (49, "restore-sword-bottom", "Restore Sword, Bottom", "CJ10-1", "Q23", "12", S), 45: (65, "restore-sword-top", "Restore Sword, Top", "CJ10-7", "Q70", "24", S),
	46: (81, "advance-level-bottom", "Advance Level, Bottom", "CJ10-16", "Q55", "38", S), 47: (50, "advance-level-top", "Advance Level, Top", "CJ10-2", "Q24", "13", S),
	48: (66, "restore-dust-bottom", "Restore Dust, Bottom", "CJ10-8", "Q41", "25", S), 49: (82, "restore-dust-top", "Restore Dust, Top", "CJ10-17", "Q56", "41", S),
	50: (51, "right-teleport-bottom", "Right Teleport, Bottom", "CJ10-3", "Q25", "14", S), 51: (67, "right-teleport-top", "Right Teleport, Top", "CJ10-9", "Q42", "26", S),
	52: (83, "restore-shield-bottom", "Restore Shield, Bottom", "CJ10-18", "Q57", "43", S), 53: (52, "restore-shield-top", "Restore Shield, Top", "CJ10-4", "Q26", "15", S),
	54: (68, "left-teleport-bottom", "Left Teleport, Bottom", "CJ10-11", "Q43", "31", S), 55: (84, "left-teleport-top", "Left Teleport, Top", "CJ10-19", "Q58", "45", S),
	56: (53, "level-2x", "Dungeon Level 2X", "CJ10-5", "Q27", "18", S), 57: (69, "level-3x", "Dungeon Level 3X", "CJ10-12", "Q44", "32", S), 58: (85, "level-4x", "Dungeon Level 4X", "CJ10-14", "Q59", "37", S), 59: (54, "level-5x", "Dungeon Level 5X", "CJ10-6", "Q28", "21", S),
	60: (70, "top-bumper", "Top Bumper", "CJ10-10", "Q45", "28", S), 61: (86, "left-bumper", "Left Bumper", "CJ10-13", "Q60", "36", S), 62: (55, "right-bumper", "Right Bumper", "CJ11-8", "Q29", "64", S), 63: (71, "bottom-bumper", "Bottom Bumper", "CJ11-16", "Q46", "78", S),
	64: (87, "left-dragons-lair", "Left Dragon's Lair", "CJ11-6", "Q61", "62", S), 65: (56, "right-dragons-lair", "Right Dragon's Lair", "CJ11-12", "Q30", "72", S),
	66: (91, "left-slingshot-flash", "Left Slingshot Bright Light", "CJ11-1", "Q65", "48", B), 67: (60, "topper-right-flash", "Topper Right Reflector", "CJ13-1", "Q34", "81", T),
	68: (76, "topper-dragon-1", "Topper Dragon 1", "CJ13-8", "Q51", "93", T), 69: (92, "topper-dragon-2", "Topper Dragon 2", "CJ13-6", "Q66", "87", T),
	70: (61, "dust-flash", "Dust Bright Light", "CJ13-2", "Q35", "83", B), 71: (77, "skill-lane-top-flash", "Inclined Lane Top Bright Light", "CJ13-13", "Q52", "97", B),
	72: (93, "back-panel-extra-life", "Back Panel Extra Life Bright Light", "CJ13-5", "Q67", "86", B), 73: (62, "skill-lane-bottom-flash", "Inclined Lane Bottom Bright Light", "CJ13-3", "Q36", "84", B),
	74: (78, "back-panel-100k", "Back Panel 100K", "CJ13-12", "Q53", "96", S), 75: (94, "back-panel-summon-help", "Back Panel Summon Help", "CJ13-10", "Q68", "94", S), 76: (63, "restore-weapons", "Restore Weapons", "CJ13-4", "Q37", "85", S),
}
PUBLIC_LAMPS = {row[0]: number for number, row in LAMPS.items()}
UNFITTED_LAMPS = (3, 57, 58, 59, 72, 73, 74, 75, 79, 88, 89, 90)
RELAY_LAMPS = (47, 95)
