# Medusa cabinet and back box wiring: illumination, tilt and coin door

Source: `Bally_1981_Medusa_Schematics_paginated.pdf`, SHA-256 `a4a8d3c6717cde7afc8015e556400ddec19c420bc1f3990977c8514a872b93b6`, transcribed from the native 6616 x 4677 renders. Wire numbers are Bally's two-digit colour codes, literal.

## PDF page 1, cabinet wiring, A7 CABINET ASS'Y. WIRING

| Circuit | Pin | Wire |
| --- | --- | --- |
| COIN LOCK OUT L1, +43 VDC | A2J2-4 | 40 |
| COIN LOCK OUT L1, driver | A3J2-8 | 36 |
| ST1 | A4J3-3 | 14 |
| ST0 | A4J3-2 | 13 |
| CREDIT RESET, I5 | A4J3-14 | 25 |
| COIN NO. 3, I0 | A4J3-9 | 15 |
| COIN NO. 1, I1 | A4J3-10 | 65 |
| COIN NO. 2, I2 | A4J3-11 | 20 |
| SLAM (coin door and cabinet), I7 | A4J3-16 | 30 |
| I3, no switch drawn | A4J3-12 | 21 |
| I4, no switch drawn | A4J3-13 | 23 |
| TILT PLUMB BOB and TILT ROLL CAGE, ST1 to I6 | A4J3-15 | 27 |
| LEFT FLIPPER SWITCH | A3J2-2 | 20 |
| RIGHT FLIPPER SWITCH | A3J2-1 | 10 |
| flipper switch common | A2J2-2 | 70 |
| POST KICKER BUTTON SWITCH, ST2 | A4J2-3 | 93 |
| POST KICKER BUTTON SWITCH, I0 | A4J2-8 | 54 |
| KNOCKER | A3J1-3 | 74 |
| KNOCKER, solenoid expander J1-7 | (blank) | 91 |
| TEST SW. | A4J3-1 | 10 |
| TEST SW. RETURN | A3J2-7 | 31 |
| GEN. ILL. BUS (5.9 VAC) | A2J2-6 | 38 |
| GEN. ILL. BUS return | A2J2-3 | 41 |

Three lamps are drawn across the GEN. ILL. BUS, between the coin door switches and the test switch. A .05 capacitor C1 lies across the two tilt contacts.

## PDF page 4, W-1187-31, A1 INSERT

"10/70 GEN ILL. LAMPS (  )", 5.9 V.A.C., drawn as one lamp symbol; the parentheses for the count are blank. Feed A2J4-8 and A2J4-9, return A2J4-1 and A2J4-4, wires "50/40".

The switched lamps of the insert stand on the 5.4 V.D.C. "SWITCHED ILL. BUS":

| Pin | Wire | Function |
| --- | --- | --- |
| A5J2-14 | 12 | (blank) |
| A5J2-15 | 23 | (blank) |
| A5J2-2 | 20 | (blank) |
| A5J2-1 | 60 | (blank) |
| A5J2-21 | 47 | SHOOT AGAIN |
| A5J2-11 | 95 | GAME OVER |
| A5J2-10 | 35 | TILT |
| A5J2-16 | 34 | (blank) |
| A5J2-20 | 98 | (blank) |
| A5J2-6 | 85 | (blank) |
| A5J2-7 | 91 | (blank) |
| A5J2-23 | 97 | HIGH SCORE |
| A5J2-8 | 70 | MATCH |
| A5J2-22 | 62 | BALL IN PLAY |
| A5J2-3 | (blank) | (blank) |
| A5J2-4 | (blank) | (blank) |
| A5J2-5 | (blank) | NOTE 1 |
| A5J2-9 | (blank) | NOTE 1 |
| A5J2-12 | (blank) | (blank) |
| A5J2-13 | (blank) | (blank) |

Note 1: "THESE PINS ARE RESERVED FOR FUTURE USE." The rows with a wire and no function are the pins that run on to the playfield sheet. The sheet's 12-pin plug "PANEL TO BACK BOX" carries the same eight wires.

WIRE COLOR CODE: 1-RED, 2-BLUE, 3-YELLOW, 4-GREEN, 5-WHITE, 6-BROWN, 7-ORANGE, 8-BLACK, 9-GRAY, 0-NO TRACE.
