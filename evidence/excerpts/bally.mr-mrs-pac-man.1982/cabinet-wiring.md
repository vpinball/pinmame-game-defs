# Mr. & Mrs. Pac-Man cabinet wiring: coin door, tilts, flipper buttons, knocker, coin lockout and power module

Source: schematics PDF half-sheets 1 and 2, W-1186-20 revision c. Wire numbers are given in parentheses. All switches are drawn open.

## Door side

| device | drawn between |
| --- | --- |
| COIN LOCKOUT | +43 VDC A2J2-4 (40) and A3J2-8 (36) |
| SLAM, series diode CR12 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| COIN NO. 2 | ST1 A4J3-3 (14) and I2 A4J3-11 (20) |
| COIN NO. 1 | ST1 A4J3-3 (14) and I1 A4J3-10 (65) |
| COIN NO. 3 | ST1 A4J3-3 (14) and I0 A4J3-9 (15) |
| CREDIT, series diode CR4 | ST0 A4J3-2 (13) and I5 A4J3-14 (25) |
| three lamps in parallel | A2J2-6 (38) and A2J2-3 (41) |
| TEST SWITCH | A4J3-1 (10) and A3J2-7 (31) |
| REMOTE VOLUME CONTROL | A14J2 |

## Cabinet side

| device | drawn between |
| --- | --- |
| KNOCKER | A2J2-4 (40) and A3J2-5 (85) |
| SLAM, series diode CR11 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| TILT PLUMB BOB and TILT ROLL CAGE in parallel, C1 .05 across them, common diode CR10, jumper (58) | ST1 A4J3-3 (14) and I6 A4J3-15 (27) |
| LEFT FLIPPER SWITCH | A3J2-2 (20) and A2J2-2 (70) |
| RIGHT FLIPPER SWITCH | A3J2-1 (10) and A2J2-2 (70) |

The mains side is not transcribed.

## A2 POWER MODULE, plug J1 PLAYFIELD

| pin | wire | printed |
| --- | --- | --- |
| 1 | 70 | G.I. BUSS |
| 2 | (none) | N/U |
| 3 | 50 | G.I. RETURN |
| 4 | 10 | G.I. BUSS |
| 5 | 38 | SW. ILL. BUSS |
| 6 | 40 | G.I. RETURN |
| 7 | 60 | +43 |
| 8 | 75 | SW. ILL. BUSS |
| 9 | 85 | G.I. FLASHER J1-6 |

A triac (E-585-67) on the power module stands in the playfield's G.I. returns. Its gate comes from pin 4 of the G.I. flasher under the playfield; the wire is 23 on this sheet and 21 on the playfield sheet.

The back box is lit by a fluorescent tube with ballast and starter on a 115 VAC winding with a 1 A fuse.
