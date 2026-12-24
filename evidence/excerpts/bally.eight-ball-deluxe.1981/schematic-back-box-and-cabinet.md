# Eight Ball Deluxe - cabinet and back box wiring

Transcribed from `Bally_1981_Eight_Ball_Deluxe_Installation_And_General_Game_Operating_Instructions_Model_1220_with_schematics_OCR_searchable.pdf`, PDF page 43 (sheet W-1187-28c, #1220, dated 1-30-81) and PDF page 41 (sheet W-1186-9c).

## Back box insert A1, lamps

Switched illumination bus: wire 20, A2J3-11, 5.4 V.D.C. In the sheet's order; "-" is a blank.

| Pin | Wire | Lamp |
| --- | --- | --- |
| A5J2-14 | 12 | 'X' |
| A5J2-15 | 23 | 2nd 'E' |
| A5J2-2 | 20 | - |
| A5J2-1 | 60 | - |
| A5J2-21 | 47 | SHOOT AGAIN |
| A5J2-11 | 95 | GAME OVER |
| A5J2-10 | 35 | TILT |
| A5J2-16 | 34 | 'D' |
| A5J2-20 | 98 | FIRST 'E' |
| A5J2-6 | 85 | 'L' |
| A5J2-7 | 91 | 'U' |
| A5J2-23 | 97 | HIGH SCORE |
| A5J2-8 | 70 | MATCH |
| A5J2-22 | 62 | BALL IN PLAY |
| A5J2-3 | - | - |
| A5J2-4 | - | - |
| A5J2-5 | - | NOTE 1 |
| A5J2-9 | - | NOTE 1 |
| A5J2-12 | - | - |
| A5J2-13 | - | - |

NOTE 1: these pins are reserved for future use. GEN ILL. LAMPS (30), 5.9 V.A.C.: A2J4-8 and A2J4-9 (10/70), A2J4-1 and A2J4-4 (50/40).

The connector lists of A5, A4 and A3 on the same sheet repeat the pins, wires and names of the driver sheets; J2-1 is SPECIAL DELUXE, J2-2 50K DELUXE and J3-14 4X BONUS there too.

WIRE COLOR CODE: 1-RED, 2-BLUE, 3-YELLOW, 4-GREEN, 5-WHITE, 6-BROWN, 7-ORANGE, 8-BLACK, 9-GRAY, 0-NO TRACE.

## Cabinet

| Part | From | To |
| --- | --- | --- |
| COIN LOCK OUT | A2J2-4 (40), +43 VDC | A3J2-8 (36) |
| KNOCKER | A2J2-4 (40) | A3J2-5 (85) |
| CREDIT RESET (diode CR4) | A4J3-2 (13), ST0 | A4J3-14 (25), I5 |
| COIN NO. 3 | A4J3-3 (14), ST1 | A4J3-9 (15), I0 |
| COIN NO. 1 | A4J3-3 (14), ST1 | A4J3-10 (65), I1 |
| COIN NO. 2 | A4J3-3 (14), ST1 | A4J3-11 (20), I2 |
| SLAM (door, diode CR12) | A4J3-3 (14), ST1 | A4J3-16 (30), I7 |
| SLAM (cabinet, diode CR11) | A4J3-3 (14), ST1 | A4J3-16 (30), I7 |
| TILT PLUMB BOB | A4J3-2 (13), ST0, through CR10 and wire 58 | A4J3-15 (27), I6 |
| TILT ROLL CAGE | A4J3-2 (13), ST0, through CR10 | A4J3-15 (27), I6 |
| TEST SW. | A4J3-1 (10) | A3J2-7 (31), TEST SW. RETURN |
| LEFT FLIPPER SWITCH | A3J2-2 (20) | A2J2-2 (70) |
| RIGHT FLIPPER SWITCH | A3J2-1 (10) | A2J2-2 (70) |
| GEN. ILL. BUS (5.9 VAC), three lamps | A2J2-6 (38) | A2J2-3 (41) |

A .05 capacitor C1 lies across the two tilt contacts. I3 (A4J3-12, wire 21) and I4 (A4J3-13, wire 23) reach the door without a contact.
