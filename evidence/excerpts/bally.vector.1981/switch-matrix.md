# Vector playfield switch matrix

Source: manual PDF page 44, W-1192-34 revision c, checked against the A4 J2 and J4 blocks of page 46. The switch at strobe s and return i is self-test number 8s + i + 1.

| strobe | connector | wire |
| --- | --- | --- |
| ST0 | A4J2-1 | 51 |
| ST1 | A4J2-2 | 70 |
| ST2 | A4J2-3 | 93 |
| ST3 | A4J2-4 | 53 |
| ST4 | A4J2-5 | 31 |
| ST5 | A4J4-5 | 72 |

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

ST5 leaves the MPU at A4J4-5, which page 46 marks "ST 5** ... ** PLAYFIELD SW. STROBE", and also goes through a resistor of 3.3K to A4J4-16 (wire 96).

Every named cell carries the symbol of an open contact with its own series diode, 1N4148 (E-587-14). Capacitors are .05 MFD (E-586-80).

| public | strobe | return | printed on the sheet | capacitor |
| --- | --- | --- | --- | --- |
| 1 | ST0 | I0 | #1 RIGHT OF OUTHOLE AND #2 LEFT OF OUTHOLE |  |
| 2 | ST0 | I1 | #1 LEFT OF OUTHOLE |  |
| 3 | ST0 | I2 | OUTHOLE |  |
| 4 | ST0 | I3 | RIGHT BOTTOM SAUCER |  |
| 5 | ST0 | I4 | LEFT BOTTOM SAUCER |  |
| 6 | ST0 | I5 | [blank] |  |
| 7 | ST0 | I6 | [blank] |  |
| 8 | ST0 | I7 | RESET BUTTON FOR VECTORSCAN RECORD |  |
| 9 | ST1 | I0 | [blank] |  |
| 10 | ST1 | I1 | [blank] |  |
| 11 | ST1 | I2 | [blank] |  |
| 12 | ST1 | I3 | SHOOTER LANE |  |
| 13 | ST1 | I4 | TOP RIGHT ARROW LANE |  |
| 14 | ST1 | I5 | VECTORSCAN LEFT GATE | drawn |
| 15 | ST1 | I6 | TILT |  |
| 16 | ST1 | I7 | [blank] |  |
| 17 | ST2 | I0 | BOTTOM CAPTIVE BALL SAUCER |  |
| 18 | ST2 | I1 | MIDDLE CAPTIVE BALL SAUCER |  |
| 19 | ST2 | I2 | TOP CAPTIVE BALL SAUCER |  |
| 20 | ST2 | I3 | [blank] |  |
| 21 | ST2 | I4 | 'E' TARGET | drawn |
| 22 | ST2 | I5 | 'P' TARGET | drawn |
| 23 | ST2 | I6 | 'Y' TARGET | drawn |
| 24 | ST2 | I7 | 'H' TARGET | drawn |
| 25 | ST3 | I0 | [blank] |  |
| 26 | ST3 | I1 | 3 LOWER DROP TARGET (RIGHT) |  |
| 27 | ST3 | I2 | 3 LOWER DROP TARGET (MIDDLE) |  |
| 28 | ST3 | I3 | 3 LOWER DROP TARGET (LEFT) |  |
| 29 | ST3 | I4 | 3 TOP DROP TARGET (RIGHT) |  |
| 30 | ST3 | I5 | 3 TOP DROP TARGET (MIDDLE) |  |
| 31 | ST3 | I6 | 3 TOP DROP TARGET (LEFT) |  |
| 32 | ST3 | I7 | [blank] |  |
| 33 | ST4 | I0 | RIGHT OUTLANE |  |
| 34 | ST4 | I1 | RIGHT RETURN LANE |  |
| 35 | ST4 | I2 | LEFT OUTLANE |  |
| 36 | ST4 | I3 | LEFT RETURN LANE |  |
| 37 | ST4 | I4 | ADVANCE BONUS ROLLOVER BUTTON | drawn |
| 38 | ST4 | I5 | RIGHT SLINGSHOT |  |
| 39 | ST4 | I6 | LEFT SLINGSHOT |  |
| 40 | ST4 | I7 | THUMPER BUMPER | drawn |
| 41 | ST5 | I0 | [blank] |  |
| 42 | ST5 | I1 | [blank] |  |
| 43 | ST5 | I2 | [blank] |  |
| 44 | ST5 | I3 | [blank] |  |
| 45 | ST5 | I4 | [blank] |  |
| 46 | ST5 | I5 | 'Z' DROP TARGET |  |
| 47 | ST5 | I6 | 'Y' DROP TARGET |  |
| 48 | ST5 | I7 | 'X' DROP TARGET |  |

Where the sheet prints no name the cell is `[blank]`; the cabinet switches 6, 9 to 11 and 16 are on the cabinet sheet. This copy also carries an owner's handwritten numbers, which are not transcribed.
