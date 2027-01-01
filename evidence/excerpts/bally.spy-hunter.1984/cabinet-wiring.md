# Spy Hunter cabinet wiring: coin door, tilts, flipper buttons, knocker, coin lockout and power module

Source: schematics PDF sheet 6, M051-00A17-A004. Wire numbers are given in parentheses. All switches are drawn open.

## Door side

| device | drawn between |
| --- | --- |
| COIN LOCKOUT | +43 VDC A2J2-4 (40) and A3J2-8 (36) |
| SLAM, series diode CR12 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| COIN NO. 2 | ST1 A4J3-3 (14) and I2 A4J3-11 (20) |
| COIN NO. 1 | ST1 A4J3-3 (14) and I1 A4J3-10 (65) |
| COIN NO. 3 | ST1 A4J3-3 (14) and I0 A4J3-9 (15) |
| CREDIT, series diode CR4 | ST0 A4J3-2 (13) and I5 A4J3-14 (25) |
| three lamps in parallel | A2J2-6 (38), GEN. ILL. BUSS 5.9 VAC, and A2J2-3 (41) |
| TEST SWITCH | A4J3-1 (10) and A3J2-7 (31) |

I3 A4J3-12 (21), I4 A4J3-13 (23) and I6 A4J3-15 (27) have no contact on the door.

## Cabinet side

| device | drawn between |
| --- | --- |
| KNOCKER | A2J2-4 (40) and A3J2-6 (85) |
| SLAM, series diode CR11 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| TILT PLUMB BOB and TILT ROLL CAGE in parallel, C1 .05 across them, common diode CR10, jumper (58) | ST1 A4J3-3 (14) and I6 A4J3-15 (27) |
| LEFT FLIPPER SWITCH | A3J2-2 (20) and A2J2-2 (70) |
| RIGHT FLIPPER SWITCH | A3J2-1 (10) and A2J2-2 (70) |

On the cabinet side the 14 of ST1 is struck out by hand and 12 written beside it.

The sheet does not draw the lane change contact 12 and no other sheet gives it a wire. The identification table and Figure V have it in the cabinet, the parts list as Lane Change (Cabinet), and the rules give its function to the right flipper button.

## A2 POWER MODULE, plug J1 PLAYFIELD

| pin | wire | printed |
| --- | --- | --- |
| 1 | 70 | GI BUSS |
| 2 | (none) | N/U |
| 3 | 50 | GI RETURN |
| 4 | 10 | GI BUSS |
| 5 | 20 | SW ILL BUSS |
| 6 | 40 | GI RETURN |
| 7 | 60 | +43 |
| 8 | (none) | N/U |
| 9 | 80 | A9J1-3 |

Plug J4 BACKBOX carries the general illumination of the back box: busses at 8 (10) and 9 (70), returns at 1 (50) and 4 (40). The triac of the playfield's general illumination is mounted on the chassis of the power module.
