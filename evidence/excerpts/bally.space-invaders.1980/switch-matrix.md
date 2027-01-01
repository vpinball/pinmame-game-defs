# Space Invaders playfield switch matrix

Source: the English manual with schematics on yellow pages, PDF page 44, "SWITCH MATRIX", W-1192-19 revision c, SPACE INVADERS, 1178, drawn 2-1-80. Connector names are checked against the plug connector sheet W-1187-19 on page 48, whose A4 J2 pin 2 (ST1) has a lead without a number. The switch at strobe s and return i is self-test number 8s + i + 1.

| strobe | connector | wire |
| --- | --- | --- |
| ST0 | A4J2-1 | 51 |
| ST1 | A4J2-2 | 93 |
| ST2 | A4J2-3 | 52 |
| ST3 | A4J2-4 | 53 |
| ST4 | A4J2-5 | 31 |

| return | connector | wire |
| --- | --- | --- |
| I0 | A4J2-8 | 54 |
| I1 | A4J2-9 | 56 |
| I2 | A4J2-10 | 57 |
| I3 | A4J2-11 | 58 |
| I4 | A4J2-12 | 60 |
| I5 | A4J2-13 | 63 |
| I6 | A4J2-14 | 65 |
| I7 | A4J2-15 | 70 |

All forty cells carry the symbol of an open contact with a diode in series. The sheet draws a capacitor at the contacts of 15, 17 to 21 and 38 to 40, and none at the others.

Names printed in the cells, in address order:

| public | printed on the sheet |
| --- | --- |
| 1 | DROP TARGET "C" (BOTTOM) |
| 2 | "B" |
| 3 | DROP TARGET "A" (TOP) |
| 4 | SPINNER |
| 5 | 50 POINT, 4 REBOUNDS 4 TOP BUMPERS, DROP TARGET REB. |
| 6 | [blank] |
| 7 | TILT |
| 8 | OUTHOLE |
| 9 | [blank] |
| 10 | [blank] |
| 11 | [blank] |
| 12 | [blank] |
| 13 | [blank] |
| 14 | [blank] |
| 15 | CLONE CHAMBER TARGET |
| 16 | [blank] |
| 17 | #5 HOOP TARGET |
| 18 | #4 TARGET |
| 19 | #3 TARGET |
| 20 | #2 TARGET |
| 21 | #1 TARGET (FROM LEFT) |
| 22 | TOP RIGHT ROLLOVER |
| 23 | TOP CENTER ROLLOVER |
| 24 | TOP LEFT ROLLOVER |
| 25 | RIGHT OUTLANE |
| 26 | RIGHT EXTRA BALL LANE |
| 27 | RIGHT SMALL FLIP. FEED. LANE |
| 28 | LEFT SMALL FLIP. FEED. LANE |
| 29 | LEFT EXTRA BALL LANE |
| 30 | LEFT OUTLANE |
| 31 | COLLECT BONUS ROLLOVER |
| 32 | HOOP ROLLOVER BUTTON (2) |
| 33 | UPPER RIGHT FLIPPER |
| 34 | SINGLE DROP TARGET |
| 35 | UPPER LEFT FLIPPER |
| 36 | RIGHT SLINGSHOT |
| 37 | LEFT SLINGSHOT |
| 38 | BOTTOM THUMPER BUMPER |
| 39 | RIGHT THUMPER BUMPER |
| 40 | LEFT THUMPER BUMPER |

The contacts of 6, 9, 10, 11 and 16 are on the cabinet connector A4J3 ([cabinet wiring](cabinet-wiring.md)). Cells 12 to 14 are named on no sheet and in no table.

Notes on the sheet:

> 1. INDICATES NOT USED
> 2. N/U = NOT USED ON PLAYFIELD
> 3. * INDICATES AID TEST POINT
> 4. COIL DIODES ARE IN4004 ,(E-587-6), SWITCH DIODES ARE IN 4148, (E-587-14)
> ALL CAPACITORS ARE .05 MFD. (E-586-80)
