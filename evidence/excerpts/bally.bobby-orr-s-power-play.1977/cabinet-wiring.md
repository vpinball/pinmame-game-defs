# Power Play cabinet wiring: coin door, tilts, flipper buttons, chimes and coin lockout

Source: schematics PDF page 6 (manual PDF page 40), "A7 CABINET ASSY. WIRING", named "WIRING DIAGRAM ELECTRONIC", part number W-1186-4 revision c, model 1120-E, drawn 11-76, checked 2-77. Wire numbers are printed in boxes and given in parentheses. All switches are drawn open.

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
| CHIME X L4, CR5 across it | + 43VDC A2J2-2 (40) and A3J2-11 (54) |
| CHIME 1000 L5, CR6 | the same and A3J2-10 (56) |
| CHIME 100 L6, CR7 | the same and A3J2-9 (57) |
| CHIME 10 L7, CR8 | the same and A3J2-4 (58) |
| SLAM, series diode CR11 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| TILT PLUMB BOB and TILT ROLL CAGE in parallel, C1 .05 across both, common diode CR10 | ST0 A4J3-2 (13) and I6 A4J3-15 (27) |
| LEFT FLIPPER SWITCH | A3J2-2 (20) and A2J2-9 (70) |
| RIGHT FLIPPER SWITCH | A3J2-1 (10) and A2J2-9 (70) |

The mains side (power switch, service outlet, line filter and line cord) is drawn at the right and not transcribed.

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

## The chimes' pins

This sheet prints A3J2-4, -9, -10 and -11 for the chimes 10, 100, 1000 and X. The plug sheet W-1187c and the solenoid driver schematic W-1183-4c both print A3J2-9, -10, -11 and -12, with the same wires 58, 57, 56 and 54. W-1183-4c prints J2-4 N/U.
