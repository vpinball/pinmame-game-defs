# Evel Knievel - playfield wiring: switch matrix, playfield coils, lamps and G.I.

Transcribed from `Bally_1977_Evel_Knievel_Manual.pdf`, PDF pages 46 and 47, the two halves of the "WIRING DIAGRAM" part no. W-1186-2c, "E.K. 1094-E", stamped APR 18 1977, sheet 2 of 3, whose drawing is labelled "PLAYFIELD A6", read from the 300 dpi scan. Every text element of the drawing is transcribed. Wire numbers are in parentheses; the colour code is on the back box diagram (`schematic-backbox-diagram.md`).

## Switch matrix

Returns I0 to I7 enter from the left; the strobe lines ST0 (leftmost switch column) to ST4 run down to the connector pins below. Every cell is drawn with one switch symbol, shown open; "(2)" is printed over three of them. A series diode is drawn in every ST0, ST2 and ST3 cell, in the ST4 cells I3 to I7, and in the ST1 column only at I7. C1, C2 and C3 are capacitors drawn between the return line and the switch's diode side.

| return | connector (wire) | ST0 | ST1 | ST2 | ST3 | ST4 |
| --- | --- | --- | --- | --- | --- | --- |
| I0 | A4J28 (54) | CR2, DROP A | *(no name)* | "E" | (2) L&R SCORE BUMPER | N/U |
| I1 | A4J2-9 (56) | CR4, DROP B | *(no name)* | "L" | G.P.100 | N/U |
| I2 | A4J2-10 (57) | CR8, DROP C | *(no name)* | "C" | N/U | N/U |
| I3 | A4J2-11 (58) | CR9, DROP D | *(no name)* | "Y" LANE | N/U | (2) RIGHT SLINGSHOT |
| I4 | A4J2-12 (60) | CR13, DROP E | N/U | "C" LANE | TOP HOLE SAUCER | (2) LEFT SLINGSHOT |
| I5 | A4J2-13 (63) | CR14, *(no name)* | N/U | CENTER TARGET, C3 .05 | R.SPINNER | BOTTOM BUMPER |
| I6 | A4J2-14 (65) | CR18, TILT | N/U | R.OUTLANE | L.SPINNER | MIDDLE BUMPER, C1 .05µf |
| I7 | A4J2-15 (70) | CR19, OUTHOLE | *(no name)* | L.OUT LANE | L&R FEEDER LANE | TOP BUMPER, C2 .05µf |

| strobe | connector (wire) |
| --- | --- |
| ST0 | A4J2-1 (51) |
| ST1 | A4J2-2 (93), printed N/U |
| ST2 | A4J2-3 (52) |
| ST3 | A4J2-4 (53) |
| ST4 | A4J2-5 (31) |

"A4J28" for I0 is printed without its hyphen (A4J2-8).

## Playfield coils

All coils hang from +43VDC, A2J1-6 (30); each has a diode across it.

| ref | coil as printed | return connector (wire) | drawing |
| --- | --- | --- | --- |
| L1 | LEFT FLIPPER | A3J1-8 (40) | two windings with CR1 and CR2, and a contact drawn across the lower one |
| L2 | RIGHT FLIPPER | A3J1-9 (70) | two windings with CR3 and CR4, and a contact drawn across the lower one |
| L3 | OUTHOLE | A3J1-5 (63) | CR5 |
| L4 | SAUCER | A3J5-10 (74) | CR6 |
| L5 | BUMPER #2 | A3J5-11 (78) | CR7 |
| L6 | BUMPER #1 | A3J5-12 (75) | CR8 |
| L7 | BUMPER #3 | A3J5-9 (71) | CR9 |
| L8 | LEFT SLINGSHOT | A3J5-15 (85) | CR10 |
| L12, L9 | DROP TARGET RESET | A3J5-13 (80) | two coils in parallel, a diode across each: "CR" without a number, and CR11 |
| L10 | RIGHT SLINGSHOT | A3J5-14 (83) | CR12 |
| L11 | N/U | A3J5-8 (18) | CR13 |

The back box diagram prints other wire numbers for A3J5-10 (40), -11 (70) and -12 (65).

## Lamps

Every line is drawn with one lamp to the 5.4 VDC bus, the NOTE 1 lines included, so the drawing states no bulb quantities.

| wire | connector | printed function |
| --- | --- | --- |
| 58 | A5J1-18 | BONUS 1K |
| 60 | A5J1-19 | BONUS 5K |
| 57 | A5J1-17 | BONUS 9K |
| 56 | A5J1-23 | "S" TOP |
| 54 | A5J1-14 | "R" TOP |
| 13 | A5J1-15 | NOTE 1 |
| 12 | A5J1-16 | "S" |
| 78 | A5J1-28 | "R" |
| 50 | A5J1-24 | "C" TOP |
| 90 | A5J1-25 | "C" |
| 91 | A5J1-26 | NOTE 1 |
| 53 | A5J1-27 | NOTE 1 |
| 41 | A5J1-1 | BONUS 2K |
| 52 | A5J1-9 | BONUS 6K |
| 51 | A5J1-8 | BONUS 10K |
| 45 | A5J1-3 | "U" TOP |
| 43 | A5J1-2 | NOTE 1 |
| 32 | A5J1-10 | SPECIAL TGT |
| 34 | A5J1-7 | "U" |
| 25 | A5J1-6 | NOTE 1 |
| 48 | A5J1-5 | "Y" TOP |
| 65 | A5J1-11 | "L" |
| 35 | A5J1-4 | NOTE 1 |
| 61 | A5J1-12 | NOTE 1 |
| 96 | A5J1-13 | R.SPINNER |
| 38 | A5J3-26 | BONUS 3K |
| 36 | A5J3-25 | BONUS 7K |
| 67 | A5J3-19 | NOTE 1 |
| 27 | A5J3-17 | "P" TOP |
| 25 | A5J3-16 | BUMPER |
| 98 | A5J3-23 | EX BALL TGT |
| 40 | A5J3-27 | "P" |
| 30 | A5J3-21 | R.OUTLANE SP |
| 64 | A5J3-20 | "E" |
| 23 | A5J3-22 | S.P.S.A. |
| 72 | A5J3-24 | NOTE 1 |
| 10 | A5J3-1 | BONUS 4K |
| 21 | A5J3-12 | BONUS 8K |
| 53 | A5J3-15 | DOUBLE BONUS |
| 20 | A5J3-11 | "E" TOP |
| 15 | A5J3-9 | TOP & MID BUMPER |
| 13 | A5J3-13 | CREDIT IND |
| 14 | A5J3-4 | "E" |
| 95 | A5J3-2 | L.SPINNER |
| 91 | A5J3-10 | L.OUTLANE S.P. |
| 56 | A5J3-18 | NOTE 1 |
| 81 | A5J3-3 | D.B. TARGET |
| 84 | A5J3-14 | NOTE 1 |
| 20 | A2J1-7 | FEATURE LAMP BUS (the bus itself, no lamp) |

## G.I.

One lamp symbol, "GEN ILLUM.", between 5.9VAC on A2J1-8 (10) and A2J1-5 (70) and "RET" on A2J1-2 (40) and A2J1-1 (50). No driver is drawn in the circuit.

## NOTES

> 1. NOTE 1 INDICATES NOT USED.
> 2. N/U NOT USED ON PLAYFIELD
> 3. \*\* INDICATES AID TEST POINT
