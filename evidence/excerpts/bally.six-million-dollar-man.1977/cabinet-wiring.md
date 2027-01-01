# Six Million Dollar Man cabinet wiring: coin door, tilts, flipper buttons, knocker and coin lockout

Source: manual PDF pages 41 and 42, one sheet, "A7 CABINET ASS'Y. WIRING", named "WIRING DIAGRAM ELECTRONIC", part number W-1186-5 revision c, checked 2-3-78, change A "ADDED SP. & KNOCKER" 6-8-78. The title block prints 1112-E: Bally shared the sheet between games and bound it into this manual. Its pins and wires agree with the A2 J2, A3 J2 and A4 J3 columns of this game's own plug sheet W-1187-6c, with two exceptions: the plug sheet prints wire 20 at A8J2-1 and wire 10 at A8J2-2 for the speaker, and this sheet prints the knocker's supply, wire 40, as A8J2-2, a misprint for the solenoid bus A2J2-2. The binding hides the left edge of the door side, with the top of the slam switch. Wire numbers are printed in boxes and given in parentheses. All switches are drawn open.

## Door side (plug P1)

| device | drawn between |
| --- | --- |
| COIN LOCK OUT L1, CR1 across it | + 43 VDC A2J2-2 (40) and A3J2-8 (36) |
| SLAM, series diode CR12 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| COIN NO. 2 | ST1 A4J3-3 (14) and I2 A4J3-11 (20) |
| COIN NO. 1 | ST1 A4J3-3 (14) and I1 A4J3-10 (65) |
| COIN NO. 3 | ST1 A4J3-3 (14) and I0 A4J3-9 (15) |
| CREDIT RESET, series diode CR4 | ST0 A4J3-2 (13) and I5 A4J3-14 (25) |
| *(no device)* | I3 A4J3-12 (21) |
| *(no device)* | I6 A4J3-15 (27) |
| *(no device)* | I4 A4J3-13 (23) |
| three lamps in parallel, GEN. ILL. BUS (5.9 VAC) | A2J2-1 (38) and A2J2-5 (41) |
| TEST SW., a push button | A4J3-1 (10) and TEST SW. RETURN A3J2-7 (31) |

## Cabinet side

| device | drawn between |
| --- | --- |
| SPEAKER 8 ohm | A8J2-1 (10) and A8J2-2 (20) |
| KNOCKER, a diode across it | A2J2-2 (40) and A3J2-5 (85) |
| SLAM, series diode CR11 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| TILT PLUMB BOB and TILT ROLL CAGE in parallel, C1 .05 across both, common diode CR10; the jumper from the plumb bob's contact to the node of CR10, C1 and the roll cage carries wire (58) | ST0 A4J3-2 (13) and I6 A4J3-15 (27) |
| LEFT FLIPPER SWITCH | A3J2-2 (20) and A2J2-9 (70) |
| RIGHT FLIPPER SWITCH | A3J2-1 (10) and A2J2-9 (70) |

The mains side (power switch, service outlet, line filter and varistor) is drawn at the right and not transcribed.

## Door plug J1

| to | J1 pin | to | J1 pin |
| --- | ---: | --- | ---: |
| A4J3-9 | 1 | A4J3-3 | 11 |
| A4J3-10 | 2 | A2J2-2 | 15 |
| A4J3-11 | 3 | A3J2-8 | 16 |
| A4J3-12 | 4 | A2J2-1 | 17 |
| A4J3-13 | 5 | A2J2-5 | 18 |
| A4J3-14 | 6 | A4J3-1 | 19 |
| A4J3-15 | 7 | A3J2-7 | 20 |
| A4J3-16 | 8 | *(blank)* | *(blank)* |
| A4J3-2 | 10 | *(blank)* | *(blank)* |

## Note

> DIODES ARE 1N4004, (E-587-6)
