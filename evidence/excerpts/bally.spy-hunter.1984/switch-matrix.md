# Spy Hunter playfield switch matrix

Source: schematics PDF sheet 8, M051-00A17-A003. The switch at strobe s and return i is self-test number 8s + i + 1.

| strobe | connector | wire |
| --- | --- | --- |
| ST0 | A4J2-1 | 51 |
| ST1 | A4J2-2 | 70 |
| ST2 | A4J2-3 | 93 |
| ST3 | A4J2-4 | 53 |
| ST4 | A4J2-5 | 31 |
| ST5 | A4J4-, no pin number | NU |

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

Every named cell carries the symbol of an open contact with its own series diode, 1N4148. Capacitors are .05 MFD (E-586-80).

| public | strobe | return | printed on the sheet | capacitor |
| --- | --- | --- | --- | --- |
| 1 | ST0 | I0 | REBOUNDS |  |
| 2 | ST0 | I1 | LT. MISSLE |  |
| 3 | ST0 | I2 | MIDDLE MISSLE |  |
| 4 | ST0 | I3 | RIGHT MISSLE |  |
| 5 | ST0 | I4 | SAUCER |  |
| 6 | ST0 | I5 | [blank] |  |
| 7 | ST0 | I6 | SPINNER |  |
| 8 | ST0 | I7 | OUTHOLE |  |
| 9 | ST1 | I0 | [blank] |  |
| 10 | ST1 | I1 | [blank] |  |
| 11 | ST1 | I2 | [blank] |  |
| 12 | ST1 | I3 | [blank] |  |
| 13 | ST1 | I4 | LEFT SLINGSHOT |  |
| 14 | ST1 | I5 | BUMPER | drawn |
| 15 | ST1 | I6 | TILT |  |
| 16 | ST1 | I7 | [blank] |  |
| 17 | ST2 | I0 | DT LEFT |  |
| 18 | ST2 | I1 | DT #2 |  |
| 19 | ST2 | I2 | DT #3 |  |
| 20 | ST2 | I3 | DT RIGHT |  |
| 21 | ST2 | I4 | SHOT "S" | drawn |
| 22 | ST2 | I5 | SHOT "H" | drawn |
| 23 | ST2 | I6 | SHOT "O" | drawn |
| 24 | ST2 | I7 | SHOT "T" | drawn |
| 25 | ST3 | I0 | RIGHT & GATE LANE |  |
| 26 | ST3 | I1 | AGENT "A" | drawn |
| 27 | ST3 | I2 | AGENT "G" 1st | drawn |
| 28 | ST3 | I3 | AGENT "E" | drawn |
| 29 | ST3 | I4 | AGENT "N" | drawn |
| 30 | ST3 | I5 | AGENT "T" | drawn |
| 31 | ST3 | I6 | AGENT "G" 2nd | drawn |
| 32 | ST3 | I7 | AGENT "K" | drawn |
| 33 | ST4 | I0 | SHOOTER LANE | drawn |
| 34 | ST4 | I1 | LT. SMOKE |  |
| 35 | ST4 | I2 | MIDDLE SMOKE |  |
| 36 | ST4 | I3 | RIGHT SMOKE |  |
| 37 | ST4 | I4 | BOOPBALL | drawn |
| 38 | ST4 | I5 | LEFT OIL |  |
| 39 | ST4 | I6 | MIDDLE OIL |  |
| 40 | ST4 | I7 | RIGHT OIL |  |
| 41 | ST5 | I0 | [blank] |  |
| 42 | ST5 | I1 | [blank] |  |
| 43 | ST5 | I2 | [blank] |  |
| 44 | ST5 | I3 | [blank] |  |
| 45 | ST5 | I4 | [blank] |  |
| 46 | ST5 | I5 | [blank] |  |
| 47 | ST5 | I6 | [blank] |  |
| 48 | ST5 | I7 | [blank] |  |

Where the sheet prints no name the cell is `[blank]`. The cabinet switches 6, 9 to 11 and 16 are on the [cabinet sheet](cabinet-wiring.md). The cells of ST5, 41 to 48, are drawn without names, and the strobe is not used.
