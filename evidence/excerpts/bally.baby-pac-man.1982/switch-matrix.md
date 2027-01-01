# Baby Pac-Man playfield switch matrix

Source: manual PDF page 40, W-1280 revision c, checked against the plugs A4 J2 and A4 J4 of W-1282 (PDF page 42). The switch at strobe s and return i is self-test number 8s + i + 1.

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

W-1282 prints 67 for the wire of I2 at A4J2-10; W-1280, W-1281 and its own list of the playfield plug have 57.

ST5 and the cells of 33 to 48 have no name. Every cell carries the symbol of an open contact with its own series diode, 1N4148 (E-587-14). Capacitors are .05 MFD (E-586-80) and drawn on cells without a name only.

| public | strobe | return | printed on the sheet | capacitor |
| --- | --- | --- | --- | --- |
| 1 | ST0 | I0 | RIGHT FLIPPER |  |
| 2 | ST0 | I1 | [blank] |  |
| 3 | ST0 | I2 | START GAME FOR 2 |  |
| 4 | ST0 | I3 | [blank] |  |
| 5 | ST0 | I4 | 10 POINT REBOUND (2) |  |
| 6 | ST0 | I5 | START GAME FOR 1 |  |
| 7 | ST0 | I6 | RIGHT SPINNER |  |
| 8 | ST0 | I7 | LEFT SPINNER |  |
| 9 | ST1 | I0 | [blank] |  |
| 10 | ST1 | I1 | [blank] |  |
| 11 | ST1 | I2 | [blank] |  |
| 12 | ST1 | I3 | [blank] | drawn |
| 13 | ST1 | I4 | [blank] | drawn |
| 14 | ST1 | I5 | [blank] | drawn |
| 15 | ST1 | I6 | [blank] |  |
| 16 | ST1 | I7 | [blank] |  |
| 17 | ST2 | I0 | TOP CENTER LOOP (RIGHT) |  |
| 18 | ST2 | I1 | [blank] |  |
| 19 | ST2 | I2 | [blank] |  |
| 20 | ST2 | I3 | TOP CENTER LOOP (LEFT) |  |
| 21 | ST2 | I4 | TUNNEL OUTLANE |  |
| 22 | ST2 | I5 | LEFT INSIDE OUTLANE |  |
| 23 | ST2 | I6 | RIGHT INSIDE OUTLANE |  |
| 24 | ST2 | I7 | FRUITS OUTLANE |  |
| 25 | ST3 | I0 | #5 DROP TARGET (RIGHT) |  |
| 26 | ST3 | I1 | #4 DROP TARGET |  |
| 27 | ST3 | I2 | #3 DROP TARGET |  |
| 28 | ST3 | I3 | #2 DROP TARGET |  |
| 29 | ST3 | I4 | #1 DROP TARGET (LEFT) |  |
| 30 | ST3 | I5 | OUTHOLE SAUCER |  |
| 31 | ST3 | I6 | TOP RIGHT SAUCER |  |
| 32 | ST3 | I7 | TOP LEFT SAUCER |  |
| 33 | ST4 | I0 | [blank] |  |
| 34 | ST4 | I1 | [blank] |  |
| 35 | ST4 | I2 | [blank] |  |
| 36 | ST4 | I3 | [blank] |  |
| 37 | ST4 | I4 | [blank] | drawn |
| 38 | ST4 | I5 | [blank] | drawn |
| 39 | ST4 | I6 | [blank] | drawn |
| 40 | ST4 | I7 | [blank] | drawn |

The names of 22 and 24 are exchanged on the sheet. [The service bulletin](service-bulletins.md) of April 1983 corrects it: I5/ST2 is FRUITS OUTLANE and I7/ST2 LEFT INSIDE OUTLANE, as the self-test table prints.

The blank cells 9, 10, 15 and 16 are wired in the cabinet ([cabinet wiring](cabinet-wiring.md)).
