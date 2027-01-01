# Mr. & Mrs. Pac-Man playfield switch matrix

Source: schematics PDF half-sheets 3 and 4, W-1192-37 revision c, checked against the A4 J2 and J4 blocks of half-sheets 5 and 6. The switch at strobe s and return i is self-test number 8s + i + 1.

| strobe | connector | wire |
| --- | --- | --- |
| ST0 | A4J2-1 | 51 |
| ST1 | A4J2-2 | 70 |
| ST2 | A4J2-3 | 93 |
| ST3 | A4J2-4 | 53 |
| ST4 | A4J2-5 | 31 |
| ST5 | A4J4-8 | 72 |

| return | connector | wire |
| --- | --- | --- |
| I0 | A4J2-8 | 54 |
| I1 | A4J2-9 | 63 |
| I2 | A4J2-10 | 57 |
| I3 | A4J2-11 | 78 |
| I4 | A4J2-12 | 60 |
| I5 | A4J2-13 | 56 |
| I6 | A4J2-14 | 65 |
| I7 | A4J2-15 | 52 |

ST5 strobes the playfield display only: no cell of 41 to 48 has a name.

Every named cell carries the symbol of an open contact with its own series diode, 1N4148 (E-587-14). Capacitors are .05 MFD (E-586-80).

| public | strobe | return | printed on the sheet | capacitor |
| --- | --- | --- | --- | --- |
| 1 | ST0 | I0 | LEFT 4 DROP TARGET 1 (BOTTOM) |  |
| 2 | ST0 | I1 | LEFT 4 DROP TARGET 2 |  |
| 3 | ST0 | I2 | LEFT 4 DROP TARGET 3 |  |
| 4 | ST0 | I3 | LEFT 4 DROP TARGET 4 (TOP) |  |
| 5 | ST0 | I4 | OUTHOLE |  |
| 6 | ST0 | I5 | [blank] |  |
| 7 | ST0 | I6 | TOP LEFT SAUCER |  |
| 8 | ST0 | I7 | RIGHT SAUCER |  |
| 9 | ST1 | I0 | [blank] |  |
| 10 | ST1 | I1 | [blank] |  |
| 11 | ST1 | I2 | [blank] |  |
| 12 | ST1 | I3 | LEFT RETURN & RIGHT OUTLANE | drawn |
| 13 | ST1 | I4 | RIGHT RETURN LANE | drawn |
| 14 | ST1 | I5 | LEFT OUTLANE | drawn |
| 15 | ST1 | I6 | TILT |  |
| 16 | ST1 | I7 | [blank] |  |
| 17 | ST2 | I0 | LEFT THUMPER BUMPER |  |
| 18 | ST2 | I1 | CENTER THUMPER BUMPER |  |
| 19 | ST2 | I2 | LEFT SLINGSHOT |  |
| 20 | ST2 | I3 | RIGHT SLINGSHOT |  |
| 21 | ST2 | I4 | RIGHT SAUCER ROLLOVER BUTTON |  |
| 22 | ST2 | I5 | TOP 3 DROP TARGET 1 (BOTTOM) |  |
| 23 | ST2 | I6 | TOP 3 DROP TARGET 2 |  |
| 24 | ST2 | I7 | TOP 3 DROP TARGET 3 (TOP) |  |
| 25 | ST3 | I0 | RIGHT 4 DROP TARGET 1 (TOP) |  |
| 26 | ST3 | I1 | RIGHT 4 DROP TARGET 2 |  |
| 27 | ST3 | I2 | RIGHT 4 DROP TARGET 3 | drawn |
| 28 | ST3 | I3 | RIGHT 4 DROP TARGET 4 (BOTTOM) |  |
| 29 | ST3 | I4 | 30 POINT REBOUND | drawn |
| 30 | ST3 | I5 | LEFT AND RIGHT WIRE SPINNER | drawn |
| 31 | ST3 | I6 | LEFT CABINET BUTTON |  |
| 32 | ST3 | I7 | [blank] |  |
| 33 | ST4 | I0 | LEFT FLIPPER CABINET BUTTON |  |
| 34 | ST4 | I1 | "M" BACK TARGET |  |
| 35 | ST4 | I2 | "A" BACK TARGET |  |
| 36 | ST4 | I3 | "N" BACK TARGET |  |
| 37 | ST4 | I4 | RIGHT FLIPPER CABINET BUTTON | drawn |
| 38 | ST4 | I5 | "P" BACK TARGET | drawn |
| 39 | ST4 | I6 | "A" BACK TARGET | drawn |
| 40 | ST4 | I7 | "C" BACK TARGET | drawn |
| 41 | ST5 | I0 | [blank] |  |
| 42 | ST5 | I1 | [blank] |  |
| 43 | ST5 | I2 | [blank] |  |
| 44 | ST5 | I3 | [blank] |  |
| 45 | ST5 | I4 | [blank] |  |
| 46 | ST5 | I5 | [blank] |  |
| 47 | ST5 | I6 | [blank] |  |
| 48 | ST5 | I7 | [blank] |  |

Where the sheet prints no name the cell is `[blank]`; the cabinet switches 6, 9 to 11 and 16 are on the cabinet sheet.

The cell 31, LEFT CABINET BUTTON, has no counterpart: the identification table leaves 31 blank, Figure 5 does not draw it, and the cabinet sheet has no such button. The two cabinet buttons that the game reads are 33 and 37. The ROM does nothing when 31 closes, neither in play nor in the maze (run mr-mrs-pac-man-spare-contacts).
