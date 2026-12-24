"""What the Stargate operation manual prints about switches, lamps, coils and their wiring.

Transcribed from the pages named in the excerpts under ``evidence/excerpts/gottlieb.stargate.1995``. Keys are public
addresses: a solenoid's public address is its printed SOL number plus one, a DRV number is lamp 120 plus the number, and the
printed rows A and B are 100-107 and 110-117. Wires are the manual's three-digit colour codes (0 black, 1 brown, 2 red,
3 orange, 4 yellow, 5 green, 6 blue, 7 violet, 8 gray, 9 white).
"""

from __future__ import annotations

from typing import Any

# --- Switch Assignments, printed page 65: name, part number. "P/O" is the manual's "part of".
SWITCHES: dict[int, tuple[str, str]] = {
	0: ("LEFT COIN CHUTE (#1)", "P/O FRONT DOOR"), 1: ("RIGHT COIN CHUTE (#2)", "P/O FRONT DOOR"), 2: ("CENTER COIN CHUTE (#3)", "P/O FRONT DOOR"),
	3: ("COIN CHUTE (#4)", "P/O ELECTRONIC DOOR"), 4: ("START (CREDIT) BUTTON", "18092"), 5: ("TOURNAMENT", "X0-1193"), 6: ("FRONT DOOR (SERVICE)", "29305"),
	10: ("BOTTOM POP BUMPER", "29819"), 11: ("TOP POP BUMPER", "29819"), 12: ("LEFT KICKING RUBBER (2)", "27702"), 13: ("RIGHT KICKING RUBBER (2)", "27702"),
	14: ("LEFT KICKING TARGET", "28511"), 15: ("CENTER KICKING TARGET", "28511"), 16: ("RIGHT KICKING TARGET", "28511"), 17: ("LEFT DROP TARGET #1", "18094"),
	21: ("GLIDER MOTOR STOP", "27667A"), 22: ("BULLSEYE TARGET (INNER)", "P/O 27544"), 23: ("TOP CENTER UPKICKER", "27667A"), 24: ("OUTHOLE", "26927"),
	25: ("LOWER LEFT KICKER", "25938"), 26: ("CENTER DROP TARGET #1", "25896"), 27: ("LEFT DROP TARGET #2", "18095"),
	30: ("GLIDER RIGHT (MOTOR)", "27667A"), 31: ("SHOOTER LANE ROLLOVER", "25938"), 32: ("BULLSEYE TARGET (OUTER)", "P/O 27544"), 33: ("TOP RIGHT UPKICKER", "27667A"),
	34: ("TROUGH", "25938"), 35: ("ROLLOVER DROP TARGET", "25895"), 36: ("CENTER DROP TARGET #2", "25897"), 37: ("LEFT DROP TARGET #3", "18093"),
	80: ("TOP LEFT UPKICKER (OPTICAL INTERFACE)", "P/O MA-1925"), 81: ("LEFT FLIPPER (SENSOR BOARD)", "P/O MA-1334"), 82: ("RIGHT FLIPPER (SENSOR BOARD)", "P/O MA-1334"),
	90: ("LOWER LEFT RAMP (OPTICAL INTERFACE)", "P/O MA-1925"), 91: ("TOP PYRAMID TROUGH (OPTICAL INTERFACE)", "P/O MA-1558"),
	100: ("TOP LEFT RAMP (OPTICAL INTERFACE)", "P/O MA-1925"), 101: ("BALL GATE (END OF STROKE)", "31232"), 102: ("PYRAMID (END OF STROKE)", "31185"),
	110: ("TOP RIGHT RAMP (OPTICAL INTERFACE)", "P/O MA-1925"), 111: ("LEFT OUTSIDE ROLLOVER", "28625"), 112: ("LEFT RETURN ROLLOVER", "28625"),
	113: ("RIGHT RETURN ROLLOVER", "28625"), 114: ("RIGHT OUTSIDE ROLLOVER", "28625"), 115: ("LEFT SIDE ROLLOVER", "28625"),
	116: ("LEFT PIVOT TARGET", "30726"), 117: ("RIGHT PIVOT TARGET", "30726"),
}
# Rows marked with an asterisk: piezo film switches with a transistor on the switch (printed page 22).
SMART_SWITCHES = frozenset({10, 11, 22, 32, *range(111, 118)})

# --- Switch and Lamp Matrix Schematics, printed pages 50-54: strobe and return wires with their board pins.
STROBES = {
	0: ("400", "9"), 1: ("411", "10"), 2: ("422", "11"), 3: ("433", "12"), 4: ("444", "13"), 5: ("455", "14"), 6: ("466", "6"), 7: ("477", "5"),
	8: ("700", "4"), 9: ("711", "3"), 10: ("722", "2"), 11: ("733", "1"),
}
SWITCH_RETURNS = {row: (f"6{row}{row}", str(8 - row)) for row in range(8)}
LAMP_RETURNS = {row: (f"8{row}{row}", str(pin)) for row, pin in enumerate((1, 2, 3, 4, 6, 7, 8, 9))}

# --- Lamp Assignments, printed page 66.
LAMPS = {
	0: "\"SHOOT AGAIN\"", 1: "Credit Button", 5: "Pyramid Feature", 6: "\"DOUBLE\"", 7: "Bracelet", 11: "\"SAVE\"", 12: "\"OPEN\"", 13: "\"OPEN\"",
	14: "\"SPECIAL\"", 15: "Pyramid Feature", 16: "\"COMBO\"", 17: "Transporter", 21: "\"QUARTZ\"", 22: "\"5M\"", 23: "\"10M\"", 24: "\"20M\"",
	25: "Pyramid Feature", 26: "\"HURRY-UP\"", 27: "\"SARCOPHAGUS\"", 32: "\"DOUBLE\"", 33: "\"40M\"", 34: "\"80M\"", 35: "Pyramid Feature", 36: "\"COMBO\"",
	37: "\"SPELL STARGATE\"", 41: "Bottom Pop Bumper", 42: "Top Pop Bumper", 43: "\"EXTRA BALL\"", 44: "\"HORUS\" Guard", 45: "Pyramid Feature",
	46: "\"BEGIN\"", 47: "\"LIGHT DOUBLE\"", 55: "Pyramid Feature", 56: "\"COMBO\"", 57: "Eye of Ra (Pyramid)", 65: "Pyramid Feature", 66: "\"COMBO\"",
	67: "\"QUARTZ TRADE\"", 71: "Eye of Ra", 72: "\"GLIDER CRAFT\"", 73: "\"REBELLION\" Round 2", 74: "\"RA'S TEMPLE\"", 75: "\"QUARTZ\"", 76: "\"BATTLE\"",
	77: "\"SAVE SARI\"", 81: "\"TRANSPORTER\"", 82: "\"HURRY-UP\"", 83: "\"PYRAMID\"", 84: "\"QUARTZ\"", 85: "\"SPELL STARGATE\"", 86: "\"COMBO\"",
	87: "\"SARCOPHAGUS\"", 90: "Lightbox #1", 91: "Lightbox #2", 92: "Lightbox #3", 100: "Lightbox #4", 101: "Lightbox #5", 102: "Lightbox #6",
	110: "Lightbox #7", 111: "Lightbox #8", 112: "Lightbox #9",
}
# --- Auxiliary drivers: name on printed page 66, wire and lightbox connector pin (A9J5) on the Playboard Schematic.
AUX = {
	120: ("REBELLION", "600", "7"), 121: ("TOP LEFT", "611", "8"), 122: ("LEFT STARGATE", "622", "9"), 123: ("RIGHT STARGATE", "633", "10"),
	124: ("TOP RIGHT", "644", "11"), 125: ("BOTTOM RIGHT", "655", "12"), 126: ("RA'S EYES", None, None), 127: ("RAILS", None, None),
}

# --- Solenoid list (printed 66), Playboard Schematic (55-56) and the fuse and coil chart (25), by public address:
# name, transistor, driver-board pin, control wire, load, supply wire, fuse and rating.
SOLENOIDS: dict[int, tuple[str, str, str, str, str | None, str | None, str | None]] = {
	1: ("BOTTOM POP BUMPER", "Q1", "A3J5-1", "200", "16570", "300", "F15, 1-1/2 A"), 2: ("TOP POP BUMPER", "Q2", "A3J5-2", "211", "16570", "311", "F16, 1-1/2 A"),
	3: ("LEFT KICKING RUBBER", "Q3", "A3J5-3", "222", "5195", "322", "F17, 1-1/2 A"), 4: ("RIGHT KICKING RUBBER", "Q4", "A3J5-4", "233", "5195", "333", "F18, 1-1/2 A"),
	5: ("LEFT KICKING TARGET", "Q5", "A3J5-5", "244", "5195", "344", "F19, 1-1/2 A"), 6: ("CENTER KICKING TARGET", "Q6", "A3J5-6", "255", "5195", "355", "F20, 1-1/2 A"),
	7: ("RIGHT KICKING TARGET", "Q7", "A3J5-7", "266", "5195", "366", "F21, 1-1/2 A"), 8: ("LOWER LEFT KICKER", "Q8", "A3J5-8", "277", "19300", "377", "F25, 2 A"),
	9: ("SHOOTER LANE KICKER", "Q9", "A3J5-18", "300", "19300", "011", "F26, 2 A"), 10: ("TOP LEFT UPKICKER", "Q10", "A3J5-17", "311", "16570", "022", "F27, 1-1/2 A"),
	11: ("TOP CENTER UPKICKER", "Q11", "A3J5-16", "322", "17876", "033", "F28, 1 A"), 12: ("TOP RIGHT UPKICKER", "Q12", "A3J5-15", "333", "17876", "044", "F29, 1 A"),
	13: ("LOWER LEFT BALL GATE", "Q13", "A3J5-14", "344", "31272", "200", "F30, 1/2 A"), 14: ("LEFT PIVOT TARGET", "Q14", "A3J5-13", "355", "31272", "211", "F31, 1/2 A"),
	15: ("RIGHT PIVOT TARGET", "Q15", "A3J5-12", "366", "31272", "233", "F32, 1/2 A"), 16: ("PYRAMID UNIT", "Q16", "A3J5-11", "377", "31272", "244", "F33, 1/2 A"),
	17: ("3 BANK TARGET RESET", "Q17", "A3J6-17", "100", "26926", "266", "F35, 1 A"), 18: ("2 BANK TARGET RESET", "Q18", "A3J6-16", "111", "26450", "255", "F34, 1/2 A"),
	19: ("ROLLOVER TARGET RESET", "Q19", "A3J6-15", "122", "26450", "255", "F34, 1/2 A"), 20: ("ROLLOVER TARGET TRIP", "Q20", "A3J6-14", "133", "26452", "255", "F34, 1/2 A"),
	22: ("ROPE LIGHTS", "Q22", "A3J6-12", "155", None, None, None), 23: ("(LEFT & RIGHT) GLIDER MOTOR", "Q23", "A3J6-11", "166", "31104", None, None),
	24: ("(FORWARD) GLIDER MOTOR", "Q24", "A3J6-10", "177", "31103", None, None), 26: ("LIGHTBOX ILLUM. RELAY (A)", "Q26", "A3J6-2", "511", "16890", "588", None),
	27: ("TICKET/COIN METER ENABLE", "Q27", "A3J6-3", "522", None, None, None), 28: ("BALL RELEASE", "Q28", "A3J6-4", "533", "26451", "255", "F34, 1/2 A"),
	29: ("OUTHOLE", "Q29", "A3J6-5", "544", "26451", "255", "F34, 1/2 A"), 30: ("KNOCKER", "Q30", "A3J6-6", "555", None, None, None),
	31: ("TILT RELAY (T)", "Q31", "A3J6-7", "566", "16890", "588", None), 32: ("GAME OVER RELAY (Q)", "Q32", "A3J6-8", "577", "16890", "588", None),
}


def printed(address: int) -> str:
	"""The number the manual prints for a public switch or lamp address."""
	return str(address) if address < 10 or 10 <= address < 100 else "AB"[address // 10 - 10] + str(address % 10)


def matrix_wiring(address: int, returns: dict[int, tuple[str, str]], connector: str) -> dict[str, Any]:
	column, row = divmod(address, 10)
	(drive, pin), (back, back_pin) = STROBES[column], returns[row]
	return {"drive_wire": drive, "drive_connection": f"A3J3-{pin}", "return_wire": back, "return_connection": f"{connector}-{back_pin}"}


def switch_wiring(address: int) -> dict[str, Any]:
	return matrix_wiring(address, SWITCH_RETURNS, "A1J5")


def lamp_wiring(address: int) -> dict[str, Any]:
	return matrix_wiring(address, LAMP_RETURNS, "A3J4")


def solenoid_wiring(address: int) -> dict[str, Any]:
	_, transistor, pin, wire, _, supply, _ = SOLENOIDS[address]
	wiring: dict[str, Any] = {"board": "A3 driver board", "driver_transistor": transistor, "drive_wire": wire, "drive_connection": pin}
	if supply:
		wiring.update(power_wire=supply, nominal_voltage_v=20 if supply == "588" else 48, voltage_type="dc")
	return wiring


def aux_wiring(address: int) -> dict[str, Any] | None:
	_, wire, pin = AUX[address]
	return None if wire is None else {"drive_wire": wire, "drive_connection": f"A9J5-{pin}", "power_wire": "444", "nominal_voltage_v": 20, "voltage_type": "dc"}
