"""Reviewed Road Kings tables; the manual's own spellings stay in the excerpts."""

SWITCH_LABELS = [
	"Plumb Bob Tilt", "Ball Roll Tilt", "Credit Button", "Right Coin Chute", "Center Coin Chute", "Left Coin Chute", "Slam Tilt", "High Score Reset",
	*(f"{letter} Stationary Target" for letter in "ROADKINGS"), "Lane 1", "Lane 2", "Lane 3 (Right Return Lane)", "Lane 4 (Left Return Lane)", "Right Ramp 1 Enter (Right)", "Ramp Raise EOS (Closed With the Ramp Down)", "Top Jet Bumper",
	"Left Jet Bumper", "Right Jet Bumper", "Bottom Jet Bumper", "Left Outlane", "Right Outlane", "Drop Target", "Center Ramp - Enter", "Center Ramp - Right Exit",
	"Right Ten Point", "Upper Left Kicker", "Right Rollunder", "Left Rollunder", "Left Eject", "Center Eject", "Ball Shooter Lane", "Outhole",
	"Right Trough", "Left Trough", "Left Kicker (Scoring)", "Right Kicker (Scoring)", "Left Ten Point", "Playfield Tilt", "Left Flipper Lane Change", "Right Flipper Lane Change",
	*["Not Used"] * 5, "Right Ramp 2 Exit (Left)", *["Not Used"] * 10,
]
SWITCH_PARTS = [
	"A-8476", "B-6572", "SW-1A-126", "904845", "904845", "904845", "904704", "5641-09369-00",
	*["A-11022"] * 9, *["SW-1A-124"] * 4, "5647-11074-00", "5647-12001-00", "A-7459-7",
	"A-7459-7", "A-7459-7", "A-7459-7", "SW-1A-124", "SW-1A-124", "17-1042", "5647-12000-00", "SW-1A-118",
	"A-4834-H", "5647-09633-00", "SW-1A-118", "SW-1A-118", "17-1012", "17-1012", "SW-1A-138", "17-1067",
	"5647-09633-00", "5647-09957-00", "SW-1A-122", "SW-1A-122", "A-4834-H", "SW-1A-117", "SW-1A-150-1", "SW-1A-150",
	*[None] * 5, "5647-11099-00", *[None] * 10,
]
SWITCH_COLUMNS = [
	("GRN-BRN", "1J8-1", "Q45"), ("GRN-RED", "1J8-2", "Q49"), ("GRN-ORN", "1J8-3", "Q44"), ("GRN-YEL", "1J8-4", "Q48"),
	("GRN-BLK", "1J8-5", "Q43"), ("GRN-BLU", "1J8-7", "Q47"), ("GRN-VIO", "1J8-8", "Q42"), ("GRN-GRY", "1J8-9", "Q46"),
]
SWITCH_ROWS = [("WHT-BRN", "1J10-9"), ("WHT-RED", "1J10-8"), ("WHT-ORN", "1J10-7"), ("WHT-YEL", "1J10-6"), ("WHT-GRN", "1J10-5"), ("WHT-BLU", "1J10-3"), ("WHT-VIO", "1J10-2"), ("WHT-GRY", "1J10-1")]
LAMP_LABELS = [
	"Game Over (Backglass)", "Match (Backglass)", "Shoot Again (Backglass)", "Ball In Play (Backglass)", "Hold Bonus", "Spots Letter", "Left Lock", "Center Lock",
	*(f"Target {letter}" for letter in "ROADKINGS"), "Lane 1", "Lane 2", "Lane 3 (Right Return Lane)", "Lane 4 (Left Return Lane)", "Bonus Holdover When Lit", "All Scores Double", "Left - Collect Detour Value When Lit",
	"Right - Collect Detour Value When Lit", "Left Timelock", "Center Timelock", "Power Kick", "Right Special", "Left Special", "Right Timelock", "Right Lock",
	"Right Extra Ball", "Mega-Score", "2X", "3X", "4X", "5X", "Bonus 10,000", "Bonus 20,000", "Bonus 40,000", "Bonus 60,000", "Bonus 80,000", "Cruise Again",
	*(f"Bonus {n},000" for n in range(1, 10)), "Center Extra Ball", "Detour When Lit", *["Not Used"] * 9,
]
LAMP_COLUMNS = [("YEL-BRN", "1J7-1", "Q66"), ("YEL-RED", "1J7-2", "Q64"), ("YEL-ORN", "1J7-3", "Q62"), ("YEL-BLK", "1J7-4", "Q60"), ("YEL-GRN", "1J7-6", "Q58"), ("YEL-BLU", "1J7-7", "Q56"), ("YEL-VIO", "1J7-8", "Q54"), ("YEL-GRY", "1J7-9", "Q52")]
LAMP_ROWS = [("RED-BRN", "1J6-1", "Q80"), ("RED-BLK", "1J6-2", "Q81"), ("RED-ORN", "1J6-3", "Q82"), ("RED-YEL", "1J6-5", "Q83"), ("RED-GRN", "1J6-6", "Q84"), ("RED-BLU", "1J6-7", "Q85"), ("RED-VIO", "1J6-8", "Q86"), ("RED-GRY", "1J6-9", "Q87")]

# Public address, printed number, label, kind, load wire, CPU connector, playfield connector, transistor, part, the name in the ROM's coil test.
SOLENOIDS = [
	(1, "01", "Outhole Kicker", "coil", "Gry-Brn", "1P11-1", "8P3-1", "Q33", "AE-23-800-01", "OUTHOLE"),
	(2, "02", "Ball Trough Feeder", "coil", "Gry-Red", "1P11-3", "8P3-2", "Q25", "AE-23-800-03", "BALL RELEASE"),
	(3, "03", "Left Eject Hole", "coil", "Gry-Orn", "1P11-4", "8P3-3", "Q32", "AE-23-800-03", "LEFT EJECT"),
	(4, "04", "Center Eject Hole", "coil", "Gry-Yel", "1P11-5", "8P3-4", "Q24", "AE-23-800-03", "CENTER EJECT"),
	(5, "05A", "Rear Playfield Flashers", "flasher", "Vio-Grn", "1P11-6", "8P3-5", "Q31", "#63 flashlamps", "REAR FLASH"),
	(6, "06", "Power Kicker (Left Outlane)", "coil", "Gry-Blu", "1P11-7", "8P3-6", "Q23", "AE-24-900-01", "LOWER L. KICKER"),
	(7, "07", "Left Lightning Bolt Flashers", "flasher", "Gry-Vio", "1P11-8", "8P3-7", "Q30", "#63 flashlamps", "LEFT Z-BOLT"),
	(8, "08", "Right Lightning Bolt Flashers", "flasher", "Gry-Blk", "1P11-9", "8P3-8", "Q22", "#63 flashlamps", "RIGHT Z-BOLT"),
	(9, "09", "Left Gate", "coil", "Brn-Blk", "1P12-1", "8P3-9", "Q17", "SM1-35-4000-DC", "LEFT GATE"),
	(10, "10", "Right Gate", "coil", "Brn-Red", "1P12-2", "8P3-10", "Q9", "SM1-35-4000-DC", "RIGHT GATE"),
	(11, "11", "General Illumination Relay", "gi", "Brn-Orn", "1P12-4", "3P7-1", "Q16", "5580-09555-00", "GEN'L ILLUM."),
	(12, "12", "Solenoid Select (A/C) Relay", "relay", "Brn-Yel", "1P12-5", "8P3-12", "Q8", "5580-09555-00", "SELECT RELAY"),
	(13, "13A", "Knocker", "coil", "Vio-Wht", "1P12-6", "8P3-13", "Q15", "AE-23-800-02", "KNOCKER"),
	(14, "14A", "Mid-Insert Board Flashers", "flasher", "Vio-Blu", "1P12-7", "8P3-14", "Q7", "#63 flashlamps", "CHARIOT FLASH"),
	(15, "15A", "Bikes Flashers (Backbox)", "flasher", "Vio-Blk", "1P12-8", "8P3-15", "Q14", "#63 flashlamps", "BIKES FLASH"),
	(16, "16", "Coin-Lockout Relay", "relay", "Brn-Gry", "1P12-9", "7P1-7, 7P2-4", "Q6", "404603-2", "COIN LOCKOUT"),
	(17, "17", "Left Kicker (Slingshot)", "coil", "Blu-Brn", "1P19-7", "8P3-17", "Q75", "AE-23-800-03", "LEFT KICKER"),
	(18, "18", "Right Kicker (Slingshot)", "coil", "Blu-Red", "1P19-4", "8P3-18", "Q71", "AE-23-800-03", "RIGHT KICKER"),
	(19, "19", "Top Jet Bumper", "coil", "Blu-Orn", "1P19-3", "8P3-19", "Q73", "AE-23-800-03", "T. JET BUMPER"),
	(20, "20", "Left Jet Bumper", "coil", "Blu-Yel", "1P19-6", "8P3-20", "Q69", "AE-23-800-03", "L. JET BUMPER"),
	(21, "21", "Right Jet Bumper", "coil", "Blu-Grn", "1P19-8", "8P3-21", "Q77", "AE-23-800-03", "R. JET BUMPER"),
	(22, "22", "Bottom Jet Bumper", "coil", "Blu-Blk", "1P19-9", "8P3-22", "Q79", "AE-23-800-03", "B. JET BUMPER"),
	(25, "05C", "Upper Left Kicker", "coil", "Blk-Grn", "1P11-6", "8P3-5", "Q31", "AE-23-800-11", "UPPER L. KICKER"),
	(26, "13C", "Ramp Up", "coil", "Blk-Wht", "1P12-6", "8P3-13", "Q15", "AE-24-900-02", "RAMP UP"),
	(27, "14C", "Ramp Down", "coil", "Blk-Blu", "1P12-7", "8P3-14", "Q7", "SM-26-600-DC", "RAMP DOWN"),
	(28, "15C", "Drop Target Reset", "coil", "Blk-Vio", "1P12-8", "8P3-15", "Q14", "SA-5-24-750-DC", "DROP TARGET"),
]
# A side -> C side, and the terminal and wire between the CPU board and the Diode Switching Board.
SWITCHED_PAIRS = {5: (25, "B4", "Brn-Grn"), 13: (26, "B3", "Brn-Grn"), 14: (27, "B2", "Brn-Blu"), 15: (28, "B1", "Brn-Vio")}
