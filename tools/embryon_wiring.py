"""Embryon's wiring as three factory sheets print it, transcribed row by row.

W-1192-29c is the playfield (``switch.tif``), W-1187-29c the back box (``wiring2.tif``) and W-1186-12c the cabinet (``switch1.tif``). The excerpt
``wiring-sheets.md`` prints the same rows; ``tests/test_embryon.py`` compares the two.
"""
from __future__ import annotations

# Return -> wire and pin of the playfield (A4J2) and of the cabinet (A4J3).
PLAYFIELD_RETURNS = (("54", "A4J2-8"), ("63", "A4J2-9"), ("57", "A4J2-10"), ("78", "A4J2-11"), ("60", "A4J2-12"), ("56", "A4J2-13"), ("65", "A4J2-14"), ("52", "A4J2-15"))
PLAYFIELD_STROBES = (("51", "A4J2-1"), ("70", "A4J2-2"), ("93", "A4J2-3"), ("53", "A4J2-4"), ("31", "A4J2-5"))
CABINET_RETURNS = (("15", "A4J3-9"), ("65", "A4J3-10"), ("20", "A4J3-11"), ("21", "A4J3-12"), ("23", "A4J3-13"), ("25", "A4J3-14"), ("27", "A4J3-15"), ("30", "A4J3-16"))
CABINET_STROBES = (("13", "A4J3-2"), ("14", "A4J3-3"))
# The switches the cabinet sheet draws. The tilt has contacts on both sheets.
CABINET_SWITCHES = (6, 9, 10, 11, 16)
# Coil -> wire and pin, playfield sheet; the coin lockout and the knocker are on the cabinet sheet.
COILS = {1: ("74", "A3J2-4"), 2: ("75", "A3J2-9"), 3: ("71", "A3J2-10"), 4: ("91", "A3J2-11"), 5: ("81", "A3J2-12"), 6: ("85", "A3J2-5"),
         10: ("78", "A3J5-11"), 11: ("71", "A3J5-9"), 12: ("74", "A3J5-15"), 13: ("67", "A3J5-13"), 14: ("83", "A3J5-14"), 15: ("18", "A3J5-8"),
         18: ("36", "A3J2-8"), 20: ("80", "A3J5-3"), 46: ("70", "A3J1-9"), 48: ("40", "A3J1-8")}
FUSED = tuple(n for n in COILS if n not in (6, 18, 20, 46, 48)) + (20,)
# Main lamp -> wire and pin on the playfield sheet.
MAIN_LAMPS = {1: ("58", "A5J1-18"), 2: ("60", "A5J1-19"), 3: ("57", "A5J1-17"), 4: ("12", "A5J1-23"), 5: ("54", "A5J1-14"), 6: ("13", "A5J1-15"), 7: ("90", "A5J1-16"),
              8: ("78", "A5J1-28"), 9: ("50", "A5J1-24"), 10: ("75", "A5J1-25"), 12: ("53", "A5J1-27"), 17: ("41", "A5J1-1"), 18: ("43", "A5J1-9"), 19: ("51", "A5J1-8"),
              20: ("45", "A5J1-3"), 21: ("52", "A5J1-2"), 22: ("23", "A5J1-10"), 23: ("34", "A5J1-7"), 24: ("25", "A5J1-6"), 25: ("48", "A5J1-5"), 26: ("65", "A5J1-11"),
              28: ("61", "A5J1-12"), 40: ("96", "A5J1-13"), 33: ("43", "A5J3-26"), 34: ("36", "A5J3-25"), 35: ("67", "A5J3-19"), 36: ("13", "A5J3-17"), 37: ("25", "A5J3-16"),
              38: ("98", "A5J3-23"), 39: ("40", "A5J3-27"), 41: ("30", "A5J3-21"), 42: ("64", "A5J3-20"), 43: ("23", "A5J3-22"), 44: ("72", "A5J3-24"), 49: ("10", "A5J3-1"),
              50: ("21", "A5J3-12"), 51: ("53", "A5J3-15"), 53: ("15", "A5J3-9"), 59: ("35", "A5J3-13"), 55: ("14", "A5J3-4"), 56: ("95", "A5J3-2"), 57: ("91", "A5J3-10"),
              58: ("56", "A5J3-18"), 54: ("81", "A5J3-3"), 60: ("84", "A5J3-14")}
# Back box lamp -> wire and pin on the back box sheet.
BACK_BOX_LAMPS = {15: ("12", "A5J2-14"), 31: ("23", "A5J2-15"), 47: ("20", "A5J2-2"), 11: ("47", "A5J2-21"), 45: ("95", "A5J2-11"), 61: ("35", "A5J2-10"), 14: ("34", "A5J2-16"),
                  30: ("98", "A5J2-20"), 46: ("85", "A5J2-6"), 62: ("91", "A5J2-7"), 29: ("97", "A5J2-23"), 27: ("70", "A5J2-8"), 13: ("62", "A5J2-22")}
# Auxiliary lamp -> wire on W-1255.
AUXILIARY_LAMPS = {116: "72", 115: "56", 113: "14", 118: "26", 119: "96", 114: "21", 100: "70", 101: "25", 99: "53", 97: "13", 102: "82", 103: "95", 98: "20", 84: "57", 85: "43",
                   83: "52", 81: "12", 86: "40", 87: "62", 82: "18", 68: "80", 69: "54", 67: "51", 65: "10", 70: "45", 71: "60", 66: "15"}


def switch_wiring(number: int) -> dict:
    strobe, line = divmod(number - 1, 8)
    returns, strobes = (CABINET_RETURNS, CABINET_STROBES) if number in CABINET_SWITCHES else (PLAYFIELD_RETURNS, PLAYFIELD_STROBES)
    return {"board": "MPU A4", "control_wire": strobes[strobe][0], "control_connection": strobes[strobe][1], "return_wire": returns[line][0], "return_connection": returns[line][1]}


def coil_wiring(number: int) -> dict:
    wire, pin = COILS[number]
    cabinet = number in (6, 18)
    power = "40" if cabinet else "60, then 30 behind the 1 A playfield fuse" if number in FUSED else "60"
    return {"board": "Solenoid driver A3", "drive_wire": wire, "drive_connection": pin, "power_wire": power,
            "power_connection": "A2J2-4" if cabinet else "A2J1-7", "nominal_voltage_v": 43, "voltage_type": "dc"}


def lamp_wiring(number: int) -> dict:
    if number > 64:
        return {"drive_wire": AUXILIARY_LAMPS[number], "power_wire": "20", "power_connection": "A2J1-5", "nominal_voltage_v": 5.4, "voltage_type": "dc"}
    playfield = number in MAIN_LAMPS
    wire, pin = (MAIN_LAMPS if playfield else BACK_BOX_LAMPS)[number]
    return {"drive_wire": wire, "drive_connection": pin, "power_wire": "20", "power_connection": "A2J1-5" if playfield else "A2J3-11", "nominal_voltage_v": 5.4, "voltage_type": "dc"}
