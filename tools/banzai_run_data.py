"""Reviewed Banzai Run tables; the manual's own spellings stay in the excerpts."""

# Public switch -> label, part. Addresses 43, 44, 47 and 48 each serve one target on either playfield.
SWITCHES: dict[int, tuple[str, str | None]] = {
	1: ("Plumb Bob Tilt", "A-8476"), 2: ("Playfield Tilt", "B-8306-1"), 3: ("Credit Button", "SW-1A-126"), 4: ("Right Coin Chute", "27-1092"), 5: ("Center Coin Chute", None), 6: ("Left Coin Chute", "27-1092"),
	7: ("Slam Tilt", "27-1066"), 8: ("High Score Reset", "27-1008"), 9: ("Outhole", "17-1067"), 10: ("Ball Trough 1 (Right)", "5647-12073-08"), 11: ("Ball Trough 2 (Middle)", "5647-09957-00"),
	12: ("Ball Trough 3 (Left)", "5647-09957-00"), 13: ("Left Eject Hole (Ball Lifter Pick-Up)", "17-1012"), 14: ("Top Lane Left (Race)", "5647-12073-10"), 15: ("Top Lane Center (Green)", "5647-12073-10"),
	16: ("Top Lane Right (Machine)", "5647-12073-10"), 17: ("Center Eject Hole", "17-1012"), 18: ("Middle Red Standup Target (Red)", "B-11696-4"), 19: ("Ball Shooter Lane", "5647-12073-04"), 20: ("Right Outlane", "5647-12073-10"),
	21: ("Left Spinner", "5647-12133-08"), 22: ("Right Spinner", "5647-12133-08"), 23: ("Left Flipper Lane", "5647-12073-10"), 24: ("Right Flipper Lane", "5647-12073-10"), 25: ("Left Flipper Lane Change", "5647-12073-14"),
	26: ("Ramp Upper Exit", "5647-12073-13"), 27: ("Left Jet Bumper", "SW-11A-35"), 28: ("Upper Right Jet Bumper", "SW-11A-35"), 29: ("Lower Right Jet Bumper", "SW-11A-35"), 30: ("Left Kicker (Slingshot)", "A-4834-H"),
	31: ("Right Kicker (Slingshot)", "A-4834-H"), 32: ("Left Outlane", "5647-12073-10"), 33: ("Ramp Entrance", "5647-12073-11"), 34: ("Right Flipper Lane Change", "5647-12073-14"), 35: ("Ramp Lower Exit", "5647-12073-13"),
	36: ("Ball Cannon", "5647-12133-01"), 37: ("Lower Captive Ball Target", "B-11696-5"), 38: ("Left Yellow Standup Target (Race)", "B-11696-6"), 39: ("Middle Yellow Standup Target (Yellow)", "B-11696-6"),
	40: ("Right Yellow Standup Target (Belly)", "B-11696-6"), 41: ("Lower Red Standup Target (Race)", "B-11696-4"), 42: ("Freestyle Upper Blue Target", "B-11696-1"),
	43: ("Upper Red Standup Target (Hot) / Freestyle Lower Yellow Target", "B-11696-4, B-11696-6"), 44: ("Lower Blue Standup Target (Race) / Freestyle Upper Yellow Target", "B-11696-1, B-11696-6"),
	45: ("Middle Blue Standup Target (Blue)", "B-11696-1"), 46: ("Upper Blue Standup Target (Beard)", "B-11696-1"), 47: ("Left 1 Lap Standup Target / Freestyle Lower Red Target", "B-11696-5, B-11696-4"),
	48: ("Right 1 Lap Standup Target / Freestyle Upper Red Target", "B-11696-5, B-11696-4"), 49: ("Freestyle Lower Blue Target", "B-11696-1"), 50: ("Flipper Post Down", "5647-12073-06"), 51: ("Lower Ball Lifter", "5647-12133-10"),
	52: ("Defeat Red (Cliff Jump Tunnel Entrance)", "5647-12073-16"), 53: ("Defeat Yellow Roll-Under", "5647-12133-09"), 54: ("Defeat Blue Roll-Under", "5647-12133-09"), 55: ("Upper Captive Ball Target", "B-11696-5"),
	56: ("Defeat Green Standup Target", "B-11696-2"), 57: ("Freestyle Lower Green Target", "B-11696-2"), 58: ("Freestyle Upper Green Target", "B-11696-2"), 59: ("Mouse Hole Drain", "5647-12073-16"),
	60: ("A Standup Target", "B-11696-5"), 61: ("B Standup Target", "B-11696-5"), 62: ("C Standup Target", "B-11696-5"), 63: ("Upper Ball Lifter", "5647-12133-10"), 64: ("Ball Popper (Left Lock)", "SW-1A-175"),
}
TWO_BOARD_SWITCHES = (43, 44, 47, 48)
SWITCH_COLUMNS = [
	("GRN-BRN", "1J8-1", "Q45"), ("GRN-RED", "1J8-2", "Q49"), ("GRN-ORN", "1J8-3", "Q44"), ("GRN-YEL", "1J8-4", "Q48"),
	("GRN-BLK", "1J8-5", "Q43"), ("GRN-BLU", "1J8-7", "Q47"), ("GRN-VIO", "1J8-8", "Q42"), ("GRN-GRY", "1J8-9", "Q46"),
]
SWITCH_ROWS = [("WHT-BRN", "1J10-9"), ("WHT-RED", "1J10-8"), ("WHT-ORN", "1J10-7"), ("WHT-YEL", "1J10-6"), ("WHT-GRN", "1J10-5"), ("WHT-BLU", "1J10-3"), ("WHT-VIO", "1J10-2"), ("WHT-GRY", "1J10-1")]

# Column 3 has two sets of lamps: 17-24 on the lower playfield, printed as 65-72 on the upper one.
UPPER_COLUMN = {17: "Cliff Jump 2X", 18: "Upper Extra Ball", 19: "Upper Rank 1", 20: "A Target", 21: "B Target", 22: "C Target", 23: "Post Out", 24: "Cliff Jump"}
LAMPS: list[str] = [
	"Banzai Hill Arrow", "Rank 1 Ramp Arrow", "Race Again", "Ball In Play (Marquee)", "Kickback", "Lower Captive Ball Extra Ball", "Lower Captive Ball 50,000", "Lower Captive Ball 25,000",
	"Center Eject Lock", "Center Eject Freestyle", "Center Eject Time Lock", "Center Eject Kickback", "Left Spinner 3,000 When Lit", "Top Lane Race", "Top Lane Green", "Top Lane Machine",
	*(f"{lower} / {UPPER_COLUMN[17 + n]}" for n, lower in enumerate(("Super", "Cycle", "Stunt", "Ramp Double Lap", "Ramp Spot", "Right Spinner 3,000 When Lit", "Flipper Lanes", "1 Lap Targets"))),
	"Freestyle Lower Blue", "Freestyle Upper Blue", "Freestyle Lower Yellow", "Freestyle Upper Yellow", "Freestyle Lower Green", "Freestyle Upper Green", "Freestyle Lower Red", "Freestyle Upper Red",
	"Rank 6", "Rank 5", "Rank 4", "Rank 3", "Rank 2 / Upper Lock Arrow", "Left Yellow Target (Race)", "Middle Yellow Target (Yellow)", "Right Yellow Target (Belly)",
	"Lower Red Target (Race)", "Middle Red Target (Red)", "Upper Red Target (Hot)", "Lower Blue Target (Race)", "Middle Blue Target (Blue)", "Upper Blue Target (Beard)", "Blue Beard Challenged / Defeat Blue Beard", "Yellow Belly Challenged / Defeat Yellow Belly",
	"Green Machine Challenged / Defeat Green Machine", "Red Hot Challenged / Defeat Red Hot", "Prior Race Blue", "Prior Race Yellow", "Prior Race Green", "Prior Race Red", "Right Outlane Special", "Ball Popper Arrow",
	"Left Outlane Special", "Lap 1", "Laps 2", "Laps 3", "Laps 4", "Laps 5", "Laps 10", "Laps 20",
]
BOTH_BOARDS = (*range(17, 25), 37, 47, 48, 49, 50)
UPPER_ONLY = (*range(25, 33), 56)
BULBS_44 = (1, 3, 5, 6, 7, 8, 13, 22, 23, 24, 37, 40, 55, 57)
LAMP_COLUMNS = [("YEL-BRN", "1J7-1", "Q66"), ("YEL-RED", "1J7-2", "Q64"), ("YEL-ORN", "1J7-3", "Q62"), ("YEL-BLK", "1J7-4", "Q60"), ("YEL-GRN", "1J7-6", "Q58"), ("YEL-BLU", "1J7-7", "Q56"), ("YEL-VIO", "1J7-8", "Q54"), ("YEL-GRY", "1J7-9", "Q52")]
LAMP_ROWS = [("RED-BRN", "1J6-1", "Q80"), ("RED-BLK", "1J6-2", "Q81"), ("RED-ORN", "1J6-3", "Q82"), ("RED-YEL", "1J6-5", "Q83"), ("RED-GRN", "1J6-6", "Q84"), ("RED-BLU", "1J6-7", "Q85"), ("RED-VIO", "1J6-8", "Q86"), ("RED-GRY", "1J6-9", "Q87")]

# Public address, printed number, label, kind, wire from the CPU board, CPU connector, playfield or backbox connector, transistor, part.
SOLENOIDS = [
	(1, "01A", "Outhole Kicker", "coil", "Vio-Brn", "1P11-1", "5J4-9", "Q33", "AE-23-800"),
	(2, "02A", "Ball Release (Shooter Lane Feeder)", "coil", "Vio-Red", "1P11-3", "5J4-8", "Q25", "AE-23-800"),
	(3, "03A", "Ball Popper (Lock Kicker, Upper Playfield)", "coil", "Vio-Orn", "1P11-4", "5J4-7", "Q32", "AE-23-800"),
	(4, "04A", "Ball Cannon", "coil", "Vio-Yel", "1P11-5", "5J4-6", "Q24", "AE-23-800"),
	(5, "05A", "Pop-Up Flipper Post (Upper Playfield)", "coil", "Vio-Grn", "1P11-6", "5J4-5", "Q31", "AE-23-800"),
	(6, "06A", "Freestyle Kicker (Upper Playfield)", "coil", "Vio-Blu", "1P11-7", "5J4-4", "Q23", "AE-23-800"),
	(7, "07A", "Knocker", "coil", "Vio-Blk", "1P11-8", "5J4-2", "Q30", "AE-23-800-02"),
	(8, "08A", "Center Eject Hole", "coil", "Vio-Gry", "1P11-9", "5J4-1", "Q22", "AE-26-1500"),
	(9, "09", "Upper Flipper Relay", "relay", "Brn-Blk", "1P12-1", "2J4-3", "Q17", "5580-12299-00"),
	(10, "10", "Lower Playfield General Illumination Relay", "gi", "Brn-Red", "1P12-2", "2J4-5", "Q9", "5580-12145-01"),
	(11, "11", "Upper Playfield General Illumination Relay", "gi", "Brn-Orn", "1P12-4", "2J4-6", "Q16", "5580-12145-01"),
	(12, "12", "Solenoid Select (A/C) Relay", "relay", "Brn-Yel", "1P12-5", "5J2-5", "Q8", "5580-09555-01"),
	(13, "13", "Ball Lifter Magnet", "magnet", "Brn-Grn", "1P12-6", "5J6-5", "Q15", "LW-31-3000"),
	(14, "14", "Left Drain Lane Kickback", "coil", "Brn-Blu", "1P12-7", "5J6-3", "Q7", "AE-23-800"),
	(15, "15", "Ball Lifter Motor Relay", "motor", "Brn-Vio", "1P12-8", "5J6-2", "Q14", "14-7949, 5580-12145-01"),
	(16, "16", "Left Eject Hole", "coil", "Brn-Gry", "1P12-9", "5J6-1", "Q6", "AE-26-1200"),
	(17, "17", "Left Jet Bumper", "coil", "Blu-Brn", "1P19-7", "5J7-7", "Q75", "AE-23-800"),
	(18, "18", "Left Kicker (Slingshot)", "coil", "Blu-Red", "1P19-4", "5J7-6", "Q71", "AE-26-1500"),
	(19, "19", "Upper Right Jet Bumper", "coil", "Blu-Orn", "1P19-3", "5J7-3", "Q73", "AE-23-800"),
	(20, "20", "Right Kicker (Slingshot)", "coil", "Blu-Yel", "1P19-6", "5J7-5", "Q69", "AE-26-1500"),
	(21, "21", "Lower Right Jet Bumper", "coil", "Blu-Grn", "1P19-8", "5J7-2", "Q77", "AE-23-800"),
	(22, "22", "Lamp Column 3 Relay (Upper/Lower Playfield)", "relay", "Blu-Blk", "1P19-9", "5J7-1", "Q79", "5580-09555-01"),
	(25, "01C", "Left Spinner Flasher", "flasher", "Blk-Brn", "1P11-1", "5J5-9", "Q33", "#89 flashlamp"),
	(26, "02C", "Right Spinner Flasher", "flasher", "Blk-Red", "1P11-3", "5J5-8", "Q25", "#89 flashlamp"),
	(27, "03C", "Marquee 1, Ramp and Captive Ball Arrow Flashers", "flasher", "Blk-Orn", "1P11-4", "5J5-7", "Q32", "#89 flashlamps"),
	(28, "04C", "Marquee 2, Ramp and Speedometer Flashers", "flasher", "Blk-Yel", "1P11-5", "5J5-5", "Q24", "#89 flashlamps"),
	(29, "05C", "Marquee 3, Ramp and Upper Playfield High Flashers", "flasher", "Blk-Grn", "1P11-6", "5J5-4", "Q31", "#89 flashlamps"),
	(30, "06C", "Marquee 4, Ramp and Upper Playfield Low Flashers", "flasher", "Blk-Blu", "1P11-7", "5J5-3", "Q23", "#89 flashlamps"),
	(31, "07C", "Marquee 5, Ramp and Tachometer Flashers", "flasher", "Blk-Vio", "1P11-8", "5J5-2", "Q30", "#89 flashlamps"),
	(32, "08C", "Marquee 6, Ramp and Captive Ball Lane Flashers", "flasher", "Blk-Gry", "1P11-9", "5J5-1", "Q22", "#89 flashlamps"),
]
# Flash bulbs of each C load: marquee, lower playfield and ramp, upper playfield.
FLASH_BULBS = {25: (0, 1, 0), 26: (0, 1, 0), 27: (1, 2, 0), 28: (1, 2, 0), 29: (1, 1, 1), 30: (1, 1, 1), 31: (1, 2, 0), 32: (1, 2, 0)}
# Wire between the CPU board and the Aux Power Driver Board for drivers 1-8; behind the select relay each load has a wire of its own.
CPU_WIRES = ("Gry-Brn", "Gry-Red", "Gry-Orn", "Gry-Yel", "Gry-Grn", "Gry-Blu", "Gry-Vio", "Gry-Blk")
