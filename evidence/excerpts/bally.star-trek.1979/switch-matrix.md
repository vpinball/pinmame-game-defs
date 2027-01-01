# Star Trek playfield switch matrix

Source: schematics PDF page 9, the playfield wiring sheet W-1192-9 revision c, model 1148-E, drawn 9-14-78, approved 11-16-78. Connector names are checked against the plug sheet W-1187-9 revision c on page 8, whose A4 J2 pin 2 (ST1) has no wire number. The switch at strobe s and return i is self-test number 8s + i + 1.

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

Every cell carries the symbol of an open contact. The cells of strobes 0, 2, 3 and 4 and the cell ST1/I7 have a series diode of their own; the cells ST1/I0 to I6 are drawn without one.

Capacitors of .05 mfd are drawn at: 18, 21, 22, 24, 27, 28, 29, 38, 39, 40.

Names printed in the cells, in address order:

| public | printed on the sheet |
| --- | --- |
| 1 | DROP TARGET "D" (BOTTOM) |
| 2 | "C" |
| 3 | "B" |
| 4 | "A" (TOP) |
| 5 | COLLECT BONUS LANE |
| 6 | [blank] |
| 7 | TILT |
| 8 | OUTHOLE |
| 9 | [blank] |
| 10 | [blank] |
| 11 | [blank] |
| 12 | [blank] |
| 13 | [blank] |
| 14 | [blank] |
| 15 | [blank] |
| 16 | [blank] |
| 17 | [blank] |
| 18 | TOP LOWER ROLLOVER BUTTON |
| 19 | RIGHT FLIPPER FEEDER LANE |
| 20 | LEFT FLIPPER FEEDER LANE |
| 21 | TOP LEFT TARGET |
| 22 | TOP UPPER ROLLOVER BUTTON |
| 23 | [blank] |
| 24 | CENTER TARGET |
| 25 | LEFT MIDDLE INSIDE LANE |
| 26 | LEFT MIDDLE OUTSIDE LANE |
| 27 | "Y" TARGET |
| 28 | "L" TARGET (LOWER) |
| 29 | "L" TARGET (UPPER) |
| 30 | "A" ROLLOVER |
| 31 | "B" ROLLOVER |
| 32 | TOP SAUCER |
| 33 | [blank] |
| 34 | RIGHT OUTLANE |
| 35 | LEFT OUTLANE |
| 36 | RIGHT SLINGSHOT |
| 37 | LEFT SLINGSHOT |
| 38 | BOTTOM THUMPER BUMPER |
| 39 | RIGHT THUMPER BUMPER |
| 40 | LEFT THUMPER BUMPER |

The contacts of 6, 9, 10, 11 and 16 are on the cabinet connector A4J3 ([cabinet wiring](cabinet-wiring.md)). Cell 23 has no name here; the [identification table](identification.md) names it DROP TARGET & 3 10 PT. REBOUNDS. Cells 12 to 15, 17 and 33 are named on no sheet and in no table.

Notes on the sheet: 1 INDICATES NOT USED; 2 N/U = NOT USED ON PLAYFIELD; 3 * INDICATES "AID" TEST POINT; 4 ALL DIODES ARE 1N4004 (E-587-6), ALL CAPACITORS ARE .05 MFD (E-586-80).
