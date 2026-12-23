# Strikes and Spares - A6 playfield wiring, sheet W-1192-4c

Transcribed from `Bally_1978_Strikes_and_Spares_Schematic_Diagram_paginated_but_not_split_into_halves.pdf`, PDF page 9 (sheet W-1192-4c, "PLAYFIELD A6", 1135-E), read from native-resolution crops of the scan, which is stained but legible throughout. The image beside this file is the switch matrix.

## Switch matrix

"(C)" marks a cell drawn with a capacitor across the contact. Every contact is drawn open. Strobes: ST0 wire 51 A4J2-1, ST1 wire 93 A4J2-2, ST2 wire 52 A4J2-3, ST3 wire 53 A4J2-4, ST4 wire 31 A4J2-5. PinMAME's public address is `8 * strobe + return + 1`.

| Return | Wire and pin | ST0 | ST1 | ST2 | ST3 | ST4 |
| --- | --- | --- | --- | --- | --- | --- |
| I0 | 54 A4J2-8 | "B" TOP MIDDLE AUTO STRIKE (C) | *(blank)* | PIN "1" (C) | SPINNER | "S" TARGET (C) |
| I1 | 56 A4J2-9 | "C" TOP RIGHT (C) | *(blank)* | PIN "2" (C) | PIN "9" (C) | RT OUT LANE |
| I2 | 57 A4J2-10 | "A" TOP LEFT (C) | *(blank)* | PIN "3" (C) | PIN "10" (C) | LT OUT LINE |
| I3 | 58 A4J2-11 | RT RETURN LANE | 500 SIDE TARGET (C) | PIN "4" (C) | "E" TARGET (C) | RT SLING SHOT |
| I4 | 60 A4J2-12 | LT RETURN LANE | 10 POINT REBOUND | PIN "5" (C) | "R" TARGET (C) | LT SLING SHOT |
| I5 | 63 A4J2-13 | *(blank)* (diode drawn) | 50 POINT REBOUND | PIN "6" (C) | "A" TARGET (C) | BOTTOM BUMPER (C) |
| I6 | 65 A4J2-14 | TILT | *(blank)* | PIN "7" (C) | "P" TARGET (C) | LT BUMPER (C) |
| I7 | 70 A4J2-15 | OUT HOLE | *(blank)* (diode drawn) | PIN "8" (C) | SAUCER | RT BUMPER (C) |

"LT OUT LINE" is the sheet's spelling. The blank ST0/I5, ST1/I0-I2 and ST1/I7 cells are the credit button, the three coin switches and the slam switches, which the cabinet sheet wires; the blank ST1/I6 cell is public 15, which no sheet or table names.

## Coils

| Load | Supply | Return (wire) |
| --- | --- | --- |
| LT FLIPPER (two windings, normally closed contact across the upper one) | +43 VDC, wire 60, A2J1-6 | A3J1-8 (40) |
| RT FLIPPER (the same) | wire 60 | A3J1-9 (70) |
| OUT HOLE | wire 30, after the 1A. S.B. fuse | A3J1-5 (95) |
| SAUCER | wire 30 | A3J5-10 (74) |
| RT BUMPER | wire 30 | A3J5-11 (78) |
| LT BUMPER | wire 30 | A3J5-12 (75) |
| BOTTOM BUMPER | wire 30 | A3J5-9 (71) |
| LT SLING SHOT | wire 30 | A3J5-15 (85) |
| *(blank)* | wire 30 | A3J5-13 (80) |
| RT SLING SHOT | wire 30 | A3J5-14 (83) |
| *(blank)* | wire 30 | A3J5-8 (18) |

## General illumination

GEN. ILLUM., 5.9 VAC: wires 10 and 70 from A2J1-8 and A2J1-5, RET. wires 40 and 50 to A2J1-2 and A2J1-1. One lamp symbol stands for the string; the sheet prints no count.

## Lamps

| Wire | Pin | Printed function |
| --- | --- | --- |
| 58 | A5J1-18 | 1K BONUS |
| 60 | A5J1-19 | 5K BONUS |
| 57 | A5J1-17 | 9K BONUS |
| 56 | A5J1-23 | "R" |
| 54 | A5J1-14 | "E" |
| 13 | A5J1-15 | PIN "1" |
| 12 | A5J1-16 | PIN "5" |
| 78 | A5J1-28 | PIN "9" |
| 50 | A5J1-24 | STRIKE VAL. 5000 |
| 90 | A5J1-25 | STRIKE VAL. 30,000 |
| 91 | A5J1-26 | N/U |
| 53-1 | A5J1-27 | ABC "SPEC" |
| 41 | A5J1-1 | 2K BONUS |
| 52 | A5J1-9 | 6K BONUS |
| 51 | A5J1-8 | 10K BONUS |
| 45 | A5J1-3 | "A" |
| 43 | A5J1-2 | "B" TOP CENTER |
| 32 | A5J1-10 | PIN "2" |
| 34 | A5J1-7 | PIN "6" |
| 25 | A5J1-6 | PIN "10" |
| 48 | A5J1-5 | STRIKE VAL. 10.000 |
| 65 | A5J1-11 | STRIKE VAL. "SPEC" |
| 35 | A5J1-4 | N/U |
| 61 | A5J1-12 | SPARE SPEC |
| 96 | A5J1-13 | 3X |
| 38 | A5J3-26 | 3K BONUS |
| 36 | A5J3-25 | 7K BONUS |
| 67 | A5J3-19 | 20K BONUS |
| 27 | A5J3-17 | "P" |
| 25 | A5J3-16 | "C" TOP RIGHT |
| 98 | A5J3-23 | PIN "3" |
| 40 | A5J3-27 | PIN "7" |
| 30 | A5J3-21 | STRIKE VAL. 15,000 |
| 64 | A5J3-20 | BOTTOM BUMPER |
| 23 | A5J3-22 | S.P.S.A. |
| 72 | A5J3-24 | 5X |
| 10 | A5J3-1 | 4K BONUS |
| 21 | A5J3-12 | 8K BONUS |
| 53 | A5J3-15 | SPINNER |
| 20 | A5J3-11 | "S" |
| 15 | A5J3-9 | "A" TOP LELT |
| 13 | A5J3-13 | CREDIT INDICATOR |
| 14 | A5J3-4 | PIN "8" |
| 95 | A5J3-2 | 2X |
| 91 | A5J3-10 | STRIKE VAL. 20,000 |
| 56 | A5J3-18 | AUTO STRIKE W/L |
| 81 | A5J3-3 | PIN "4" |
| 84 | A5J3-14 | ABC 5K |
| 20 | A2J1-7 | FEATURE LAMP BUS (5.4 VDC) |
| 85 | A5J2-6 | RETURN LANE LEFT |
| 91 | A5J2-7 | RETURN LANE RIGHT |
| 34 | A5J2-16 | OUT LANE LEFT |
| 35 | A5J2-20 | OUT LANE RIGHT |

"LELT" and "10.000" are the sheet's spellings.
