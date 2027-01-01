"""Reviewed Riverboat Gambler tables; the manual's own spellings stay in the excerpts."""

# Public switch -> label, part; no part means that the manual lists no switch there.
SWITCHES: dict[int, tuple[str, str | None]] = {
	1: ("Plumb Bob Tilt", "20-6502-A"), 2: ("A/C Relay C-Side", "5580-09555-01"), 3: ("Start Button", "SW-1A-126"), 4: ("Right Coin Switch", "27-1092"), 5: ("Center Coin Switch", None), 6: ("Left Coin Switch", "27-1092"),
	7: ("Slam Tilt", "27-1066"), 8: ("High Score Reset", "27-1008"), 9: ("Shooter Lane", "5647-12073-04"), 10: ("Outhole", "5647-12133-12"), 11: ("Left Trough", "5647-09957-00"), 12: ("Center Trough", "5647-09957-00"),
	13: ("Right Trough", "5647-12073-08"), 14: ("Right Ramp Entry", "5647-12073-36"), 15: ("Top Ramp Entry", "5647-12073-19"), 16: ("Left Ramp Entry", "5647-12073-36"), 17: ("Left Ramp Return", "5647-12073-13"),
	18: ("Left Outlane", "5647-12073-19"), 19: ("Left Return Lane", "5647-12073-19"), 20: ("Skill Shot Made", "5647-12073-13"), 21: ("Not Used", None), 22: ("Right Return Lane", "5647-12073-19"), 23: ("Right Outlane", "5647-12073-19"),
	24: ("Right Ramp Return", "5647-12073-21"), 25: ("1/4 Skill Shot", "5647-12073-13"), 26: ("1/2 Skill Shot", "5647-12073-13"), 27: ("3/4 Skill Shot", "5647-12073-13"),
	28: ("Left Kicker (Slingshot)", "SW-1A-114 (Kick), SW-1A-120 (Score)"), 29: ("Top Jet Bumper", "B-12030-2"), 30: ("Bottom Jet Bumper", "B-12030-2"), 31: ("Right Jet Bumper", "B-12030-2"),
	32: ("Right Kicker (Slingshot)", "SW-1A-114 (Kick), SW-1A-120 (Score)"), 33: ("C Standup Target (CHIPS)", "B-12912-10"), 34: ("H Standup Target (CHIPS)", "B-12912-10"), 35: ("I Standup Target (CHIPS)", "B-12912-10"),
	36: ("P Standup Target (CHIPS)", "B-12912-10"), 37: ("S Standup Target (CHIPS)", "B-12912-10"), 38: ("Not Used", None), 39: ("Top Ramp Exit", "5647-12073-36"), 40: ("Bust Card Standup Target", "B-12583-6"), 41: ("Not Used", None),
	42: ("Past Skill Shot", "5647-12073-36"), 43: ("21 Standup Target", "B-12912-11"), 44: ("Ball Kicker (Locker)", "5647-12073-19"), 45: ("Ramp Down Now", "5647-12001-00"), 46: ("Not Used", None), 47: ("Not Used", None),
	48: ("Ball at Diverter", "5647-12073-21"), 49: ("F Left Drop Target", "p/o C-13450"), 50: ("I Left Drop Target", "p/o C-13450"), 51: ("V Left Drop Target", "p/o C-13450"), 52: ("E Left Drop Target", "p/o C-13450"),
	53: ("C Right Drop Target", "p/o C-13450"), 54: ("A Right Drop Target", "p/o C-13450"), 55: ("R Right Drop Target", "p/o C-13450"), 56: ("D Right Drop Target", "p/o C-13450"), 57: ("Right Flipper Button", "SW-10A-48"),
	58: ("Left Flipper Button", "SW-10A-48"), 59: ("Roulette Wheel Home", "p/o D-12045"), 60: ("Red Button", "5641-12673-00"), 61: ("Pass Button", "5641-12673-00"), 62: ("Green Button", "5641-12673-00"),
	63: ("Black Button", "5641-12673-00"), 64: ("Rebound Switch", "B-12715"),
}
UNUSED_SWITCHES = (21, 38, 41, 46, 47)
SWITCH_COLUMNS = [
	("GRN-BRN", "1J8-1", "Q45"), ("GRN-RED", "1J8-2", "Q49"), ("GRN-ORN", "1J8-3", "Q44"), ("GRN-YEL", "1J8-4", "Q48"),
	("GRN-BLK", "1J8-5", "Q43"), ("GRN-BLU", "1J8-7", "Q47"), ("GRN-VIO", "1J8-8", "Q42"), ("GRN-GRY", "1J8-9", "Q46"),
]
SWITCH_ROWS = [("WHT-BRN", "1J10-9"), ("WHT-RED", "1J10-8"), ("WHT-ORN", "1J10-7"), ("WHT-YEL", "1J10-6"), ("WHT-GRN", "1J10-5"), ("WHT-BLU", "1J10-3"), ("WHT-VIO", "1J10-2"), ("WHT-GRY", "1J10-1")]

LAMPS: list[str] = [
	"Red (Roulette)", "Green (Roulette)", "Black (Roulette)", "Play Roulette", "Gold Star 1", "Gold Star 2", "Gold Star 3", "Spot Card",
	"Bottom 21 Card", "Middle 21 Card", "Top 21 Card", "21 Hit", "Left Outlane", "Left Return Lane", "Right Return Lane", "Right Outlane",
	"C (CASINO)", "A (CASINO)", "S (CASINO)", "I (CASINO)", "N (CASINO)", "O (CASINO)", "Hold Card", "Collect Royal",
	"20 Chips", "10 Chips", "50 Chips", "Spot Star", "Top Jet Bumper and 1", "Bottom Jet Bumper and 3", "Right Jet Bumper and 2", "Not Used",
	"C Standup Target (CHIPS)", "H Standup Target (CHIPS)", "I Standup Target (CHIPS)", "P Standup Target (CHIPS)", "S Standup Target (CHIPS)", "Not Used", "Winning Streak", "Slot Shot",
	"Ten", "Jack", "Queen", "King", "Ace", "200 Chips", "100 Chips", "Shoot Again",
	"F Left Drop Target", "I Left Drop Target", "V Left Drop Target", "E Left Drop Target", "C Right Drop Target", "A Right Drop Target", "R Right Drop Target", "D Right Drop Target",
	"Win Meter 1 (Low)", "Win Meter 2", "Win Meter 3", "Win Meter 4", "Win Meter 5", "Win Meter 6", "Win Meter 7 (High)", "Bust Card",
]
UNUSED_LAMPS = (32, 38)
INSERT_PANEL_LAMPS = (1, 2, 3, 5, 6, 7, *range(57, 64))
# Lamps whose bulb is not a single #555: bulb, number of bulbs.
BULBS = {12: ("#44", 1), 13: ("#44", 1), 16: ("#44", 1), 46: ("#44", 2), 47: ("#44", 2), 48: ("#44", 1), 24: ("#555", 2), 40: ("#555, #44", 2), 4: ("#555", 2), 29: ("#555", 2), 30: ("#555", 2), 31: ("#555", 2)}
LAMP_COLUMNS = [("YEL-BRN", "1J7-1", "Q66"), ("YEL-RED", "1J7-2", "Q64"), ("YEL-ORN", "1J7-3", "Q62"), ("YEL-BLK", "1J7-4", "Q60"), ("YEL-GRN", "1J7-6", "Q58"), ("YEL-BLU", "1J7-7", "Q56"), ("YEL-VIO", "1J7-8", "Q54"), ("YEL-GRY", "1J7-9", "Q52")]
LAMP_ROWS = [("RED-BRN", "1J6-1", "Q80"), ("RED-BLK", "1J6-2", "Q81"), ("RED-ORN", "1J6-3", "Q82"), ("RED-YEL", "1J6-5", "Q83"), ("RED-GRN", "1J6-6", "Q84"), ("RED-BLU", "1J6-7", "Q85"), ("RED-VIO", "1J6-8", "Q86"), ("RED-GRY", "1J6-9", "Q87")]

# Public address, printed number, label, kind, wire to the load, CPU connector, playfield or backbox connector, transistor, part.
SOLENOIDS = [
	(1, "01A", "Outhole Kicker", "coil", "Vio-Brn", "1P11-1", "5J4-9", "Q33", "AE-23-800"),
	(2, "02A", "Ball Shooter Lane Feeder", "coil", "Vio-Red", "1P11-3", "5J4-8", "Q25", "AE-23-800"),
	(3, "03A", "Left Drop Target Bank Reset", "coil", "Vio-Orn", "1P11-4", "5J4-7", "Q32", "AE-24-900"),
	(4, "04A", "Right Drop Target Bank Reset", "coil", "Vio-Yel", "1P11-5", "5J4-6", "Q24", "AE-24-900"),
	(5, "05A", "Ramp Up", "coil", "Vio-Grn", "1P11-6", "5J4-5", "Q31", "AE-23-800"),
	(6, "06A", "Ball Kicker (Locker)", "coil", "Vio-Blu", "1P11-7", "5J4-4", "Q23", "AE-23-800"),
	(7, "07A", "Knocker", "coil", "Vio-Blk", "1P11-8", "5J4-2", "Q30", "AE-23-800"),
	(8, "08A", "Ramp Down", "coil", "Vio-Gry", "1P11-9", "5J4-1", "Q22", "SM1-26-600"),
	(9, "09", "Right Back Flasher", "flasher", "Brn-Blk", "1P12-1", "5J6-9", "Q17", "#906 flashlamp"),
	(10, "10", "Playfield and Insert Panel General Illumination Relay", "gi", "Brn-Red", "1P12-2", "5J6-8", "Q9", "5580-09555-01"),
	(11, "11", "Wheel Flashers (Upper Left and Lower Right)", "flasher", "Brn-Orn", "1P12-4", "5J6-7", "Q16", "#906 flashlamps"),
	(12, "12", "A/C Select Relay", "relay", "Brn-Yel", "1P12-5", "5J2-5", "Q8", "5580-09555-01"),
	(13, "13", "Diverter", "coil", "Brn-Grn", "1P12-6", "5J6-5", "Q15", "AE-24-900"),
	(14, "14", "Roulette Wheel Motor Phase B", "motor", "Brn-Blu", "1P12-7", "5J6-3", "Q7", "p/o B-12088"),
	(15, "15", "Roulette Wheel Motor Phase A", "motor", "Brn-Vio", "1P12-8", "5J6-2", "Q14", "p/o B-12088"),
	(16, "16", "Wheel Flashers (Lower Left and Upper Right)", "flasher", "Brn-Gry", "1P12-9", "5J6-1", "Q6", "#906 flashlamps"),
	(17, "17", "Top Jet Bumper", "coil", "Blu-Brn", "1P19-7", "5J7-7", "Q75", "AE-23-800"),
	(18, "18", "Left Kicker (Slingshot)", "coil", "Blu-Red", "1P19-4", "5J7-6", "Q71", "AE-26-1500"),
	(19, "19", "Bottom Jet Bumper", "coil", "Blu-Orn", "1P19-3", "5J7-3", "Q73", "AE-23-800"),
	(20, "20", "Right Kicker (Slingshot)", "coil", "Blu-Yel", "1P19-6", "5J7-5", "Q69", "AE-26-1500"),
	(21, "21", "Right Jet Bumper", "coil", "Blu-Grn", "1P19-8", "5J7-2", "Q77", "AE-23-800"),
	(25, "01C", "Left Kicker (Slingshot) Flasher", "flasher", "Blk-Brn", "1P11-1", "5J5-9", "Q33", "#89/906 flashlamps"),
	(26, "02C", "Right Kicker (Slingshot) Flasher", "flasher", "Blk-Red", "1P11-3", "5J5-8", "Q25", "#89/906 flashlamps"),
	(27, "03C", "Left Drop Target Bank Flasher", "flasher", "Blk-Orn", "1P11-4", "5J5-7", "Q32", "#89/906 flashlamps"),
	(28, "04C", "Right Drop Target Bank Flasher", "flasher", "Blk-Yel", "1P11-5", "5J5-5", "Q24", "#89/906 flashlamps"),
	(29, "05C", "Standup Target Flasher", "flasher", "Blk-Grn", "1P11-6", "5J5-4", "Q31", "#89/906 flashlamps"),
	(30, "06C", "Left Ramp Flasher", "flasher", "Blk-Blu", "1P11-7", "5J5-3", "Q23", "#89/906 flashlamps"),
	(31, "07C", "Right Ramp Flasher", "flasher", "Blk-Vio", "1P11-8", "5J5-2", "Q30", "#89/906 flashlamps"),
	(32, "08C", "Left Back Flasher", "flasher", "Blk-Gry", "1P11-9", "5J5-1", "Q22", "#906 flashlamp"),
]
# Flash bulbs of each load: playfield or back panel, insert panel.
FLASH_BULBS = {9: (1, 0), 11: (0, 2), 16: (0, 2), **dict.fromkeys(range(25, 32), (1, 1)), 32: (1, 0)}
# Wire between the CPU board and the Aux Power Driver Board for drivers 1-8; behind the select relay each load has a wire of its own.
CPU_WIRES = ("Gry-Brn", "Gry-Red", "Gry-Orn", "Gry-Yel", "Gry-Grn", "Gry-Blu", "Gry-Vio", "Gry-Blk")
