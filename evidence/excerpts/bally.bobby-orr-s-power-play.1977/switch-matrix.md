# Power Play playfield switch matrix

Source: schematics PDF page 8 (manual PDF page 34), "WIRING DIAGRAM ELECTRONIC POWER PLAY", W-1192 revision c, model 1120-E, dated 9-27-77. Connector names are checked against the plug sheet W-1187 revision c on page 7, whose A4 J2 pin 2 (ST1) has no wire number. The switch at strobe s and return i is self-test number 8s + i + 1.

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

Capacitors of .05 uf are drawn at: 4 (C5), 5 (C6), 22 (C7), 25 (C1), 26 (C2), 30 (C8), 33 (C11), 34 (C3), 35 (C4), 38 (C9), 39 (C10), 40 (C12).

Names printed in the cells, in address order:

| public | printed on the sheet |
| --- | --- |
| 1 | L.& R. FEEDER LANES (2) |
| 2 | GP 50 (1) |
| 3 | GP10 (2) |
| 4 | BOT. RT. R.O. LANE |
| 5 | BOT. L. R.O. LANE |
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
| 17 | D. RIGHT D.TARG. |
| 18 | C. RIGHT D.TARG. |
| 19 | B. RIGHT D.TARG. |
| 20 | A. RIGHT D.TARG. |
| 21 | D. LEFT D.TARG. |
| 22 | C. LEFT D.TARG. |
| 23 | B. LEFT D.TARG. |
| 24 | A. LEFT D.TARG. |
| 25 | DWN. POST X2 |
| 26 | CNTR. R.O. LANE |
| 27 | R. OUTLANE |
| 28 | L. OUTLANE |
| 29 | TOP R. R.O. LANE |
| 30 | TOP L. R.O. LANE |
| 31 | [blank] |
| 32 | TOP HOLE SAUCER (HOLE SAUCER by hand) |
| 33 | TOP R.O. & CENTER TARGET (by hand) |
| 34 | MID. RIGHT R.O. LANE |
| 35 | MID. LEFT R.O. LANE |
| 36 | R. SLINGSHOT |
| 37 | L. SLINGSHOT |
| 38 | BOTT. BUMPER |
| 39 | R. BUMPER |
| 40 | L. BUMPER |

The names at 32 and 33 are lettered by hand where the other names are printed. The contacts of 6, 9, 10, 11 and 16 are on the cabinet connector A4J3 ([cabinet wiring](cabinet-wiring.md)). Cells 12 to 15 and 31 are named on no sheet and in no table.

Notes on the sheet: 1 INDICATES NOT USED; 2 N/U = NOT USED ON PLAYFIELD; 3 * INDICATES AID TEST POINT.
