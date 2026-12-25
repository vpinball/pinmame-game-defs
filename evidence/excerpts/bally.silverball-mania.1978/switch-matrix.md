# Silverball Mania playfield switch matrix

Source: manual PDF page 43, playfield wiring sheet W-1192-17 revision c. Connector names are checked against the plug-connector sheet W-1187-17 revision c on page 44, whose J2 pin 2 (ST1) has a lead without a number. The switch at strobe s and return i is self-test number 8s + i + 1.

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

Every contact is drawn open, each with its own series diode. The sheet draws a .05 mfd capacitor across the contacts of 2 (both buttons), 17 to 24, 28, 31, 32, 38, 39 and 40, and none across 1, 3, 4, 5, 25, 26, 27, 29, 30, 33, 34, 35, 36 and 37.

Names that say more than the identification table:

| public | printed on the sheet |
| ---: | --- |
| 1 | BOTTOM CENTER LANE ROLLOVER (ON UNIT) |
| 2 | HOOP ROLLOVER BUTTON (2) |
| 7 | TILT |
| 34 | 50 POINT REBOUNDS (4) & TOP BUMPERS (4) |
| 35 | SERVICE SW. (ON PANEL) FOR BACKGLASS SILVERBALL |

The cells of 6, 9, 10, 11 and 16 are not on this sheet: those contacts are on the cabinet connector A4J3 ([cabinet wiring](cabinet-wiring.md)). Cells 12 to 15 carry no contact on either sheet.

Notes on the sheet: 1 INDICATES NOT USED; 2 N/U = NOT USED ON PLAYFIELD. Coil diodes are 1N4004 (E-587-6), switch diodes 1N4148 (E-587-14), capacitors E-586-80.
