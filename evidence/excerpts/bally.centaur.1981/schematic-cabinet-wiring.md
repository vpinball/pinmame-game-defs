# Centaur - cabinet wiring and power module connectors (W-1186-15 c, game 1239)

Source: `Bally_1981_Centaur_Installation_and_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf`, PDF page 45, "A7 CABINET ASS'Y. WIRING", named "WIRING DIAGRAM-CABINET", part number W-1186-15 c, stamped 1239. Read from the rendered page. Wire numbers are printed in boxes and given in parentheses. All switches are drawn open. An asterisk on the sheet marks an AID test point and is left out here.

## Door side (plug P1)

| device | drawn between |
| --- | --- |
| COIN LOCK OUT L1, CR1 across it | +43 VDC A2J2-4 (40) and A3J2-8 (36) |
| SLAM, series diode CR12 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| COIN NO. 2 | ST1 A4J3-3 (14) and I2 A4J3-11 (20) |
| COIN NO. 1 | ST1 A4J3-3 (14) and I1 A4J3-10 (65) |
| COIN NO. 3 | ST1 A4J3-3 (14) and I0 A4J3-9 (15) |
| CREDIT RESET, series diode CR4 | ST0 A4J3-2 (13) and I5 A4J3-14 (25) |
| *(no device)* | I3 A4J3-12 (21) |
| *(no device)* | I6 A4J3-15 (27) |
| *(no device)* | I4 A4J3-13 (23) |
| three lamps in parallel, GEN. ILL. BUS (5.9 VAC) | A2J2-6 (38) and A2J2-3 (41) |
| REMOTE VOLUME CONTROL | A8J2-2 (80), wiper to SPEAKER (50), A8J2-1 (70) |
| TEST SW., a push button | A4J3-1 (10) and TEST SW. RETURN A3J2-7 (31) |

## Cabinet side

| device | drawn between |
| --- | --- |
| SPEAKER 8 ohm | A8J2-1 (70) and REMOTE VOLUME CONTROL WIPER (50) |
| KNOCKER, a diode across it | A2J2-4 (40) and A3J2-5 (85) |
| SLAM, series diode CR11 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| TILT PLUMB BOB and TILT ROLL CAGE in parallel, C1 .05 across both, common diode CR10, jumper wire (58) | ST1 A4J3-3 (14) and I6 A4J3-15 (27) |
| LEFT FLIPPER SWITCH | A3J2-2 (20) and A2J2-2 (70) |
| RIGHT FLIPPER SWITCH | A3J2-1 (10) and A2J2-2 (70) |
| LANE CHANGE LT. & RT. FLIPPER BUTTON SWITCH | ST2 A4J2-3 (93) and I4 A4J2-12 (60) |

## A2 power module (AS 3071-X)

"SEE W-1233 FOR PIN FUNCTIONS". A hand-drawn ring encloses "FLASHER TRIAC E-585-67", "MOUNTED ON POWER MODULE CHASSIS": pin 3 is its gate, wire 58, marked A5J1-18; one side has pins 1 (wire 40) and 5 (wire 50) to the playfield cable, the other side's pins 1 and 5 go to J1-6 and J1-3, the two playfield G.I. RETURN pins.

| J1 PLAYFIELD | wire | function | J2 CABINET | wire | function | J4 BACKBOX | wire | function |
| ---: | --- | --- | ---: | --- | --- | ---: | --- | --- |
| 1 | 70 | G.I. BUSS | 1 | 40 | POWER LINE GND | 1 | 50 | G.I. RETURN |
| 2 | N/U | | 2 | 70 | FLIP SW RETURN | 2 | 13 | A3J3-23 |
| 3 | 50 | G.I. RETURN | 3 | 41 | G.I. RETURN | 3 | 57 | A3J3-24 |
| 4 | 10 | G.I. BUSS | 4 | 40 | +43 BUSS | 4 | 40 | G.I. RETURN |
| 5 | 20 | SW. ILL. BUSS | 5 | N/U | | 5 | N/U | |
| 6 | 40 | G.I. RETURN | 6 | 38 | G.I. BUSS | 6 | 92 | A3J3-6 |
| 7 | 60 | +43 BUSS | | | | 7 | 85 | A18J1-5 |
| 8 | N/U | | | | | 8 | 10 | G.I. BUSS |
| 9 | 85 | G.I. FLASHER J1-6 | | | | 9 | 70 | G.I. BUSS |
