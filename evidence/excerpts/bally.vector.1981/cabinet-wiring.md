# Vector cabinet wiring: coin door, tilts, flipper buttons, knocker, coin lockout and power module

Source: manual PDF page 43, W-1186-17 revision c. Wire numbers are given in parentheses. All switches are drawn open.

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
| REMOTE VOLUME CONTROL | A8J2 |

No series diode is drawn at the coin switches.

## Cabinet side

| device | drawn between |
| --- | --- |
| KNOCKER | A2J2-4 (40) and A3J2-5 (85) |
| SLAM, series diode CR11 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| TILT PLUMB BOB and TILT ROLL CAGE in parallel, C1 .05 across them, common diode CR10, jumper (58) | ST1 A4J3-3 (14) and I6 A4J3-15 (27) |
| LEFT FLIPPER SWITCH | A3J2-2 (20) and A2J2-2 (70) |
| RIGHT FLIPPER SWITCH | A3J2-1 (10) and A2J2-2 (70) |

The mains side is not transcribed.

## Door plug J1

| to | J1 pin |
| --- | ---: |
| A4J3-9 | 1 |
| A4J3-10 | 2 |
| A4J3-11 | 3 |
| A4J3-12 | 4 |
| A4J3-13 | 5 |
| A4J3-14 | 6 |
| A4J3-15 | 7 |
| A4J3-16 | 8 |
| SPEAKER | 9 |
| A4J3-2 | 10 |
| A4J3-3 | 11 |
| A8J2-1 | 12 |
| A8J2-2 | 13 |
| A2J2-4 | 15 |
| A3J2-8 | 16 |
| A2J2-6 | 17 |
| A2J2-3 | 18 |
| A4J3-1 | 19 |
| A3J2-7 | 20 |

## MPU A4 J3 (page 46)

| pin | wire | printed |
| --- | --- | --- |
| 1 | 10 | SELF TEST SW. |
| 2 | 13 | ST 0, SW. CAB. STROBE |
| 3 | 14 | ST 1, SW. CAB. STROBE |
| 4 | (none) | KEY |
| 5 | (none) | N/U |
| 6 | (none) | N/U |
| 7 | (none) | N/U |
| 8 | (none) | N/U |
| 9 | 15 | I 0, CAB. SW. RET. |
| 10 | 65 | I 1, CAB. SW. RET. |
| 11 | 20 | I 2, CAB. SW. RET. |
| 12 | 21 | I 3, CAB. SW. RET. |
| 13 | 23 | I 4, CAB. SW. RET. |
| 14 | 25 | I 5, CAB. SW. RET. |
| 15 | 27 | I 6, CAB. SW. RET. |
| 16 | 30 | I 7, CAB. SW. RET. |

## A2 POWER MODULE, in the lower cabinet

| plug | pin | wire | printed |
| --- | --- | --- | --- |
| J1 PLAYFIELD | 1 | 70 | G.I. BUSS |
| J1 PLAYFIELD | 2 | (none) | N/U |
| J1 PLAYFIELD | 3 | 50 | G.I. RETURN |
| J1 PLAYFIELD | 4 | 10 | G.I. BUSS |
| J1 PLAYFIELD | 5 | 20 | SW. ILL. BUSS |
| J1 PLAYFIELD | 6 | 40 | G.I. RETURN |
| J1 PLAYFIELD | 7 | 60 | +43 BUSS |
| J1 PLAYFIELD | 8 | (none) | N/U |
| J1 PLAYFIELD | 9 | 85 | G.I. FLASHER J1-6, LAMP FLASHER |
| J2 CABINET | 1 | 40 | power line ground |
| J2 CABINET | 2 | 70 | FLIP. SW. RETURN |
| J2 CABINET | 3 | 41 | G.I. RETURN |
| J2 CABINET | 4 | 40 | +43 BUSS |
| J2 CABINET | 5 | (none) | N/U |
| J2 CABINET | 6 | 38 | G.I. BUSS |
| J4 BACKBOX | 1 | 50 | G.I. RETURN |
| J4 BACKBOX | 2 | 13 | A3J3-23 |
| J4 BACKBOX | 3 | 57 | A3J3-24 |
| J4 BACKBOX | 4 | 40 | G.I. RETURN |
| J4 BACKBOX | 5 | (none) | N/U |
| J4 BACKBOX | 6 | 92 | A3J3-6 |
| J4 BACKBOX | 7 | (none) | [blank] |
| J4 BACKBOX | 8 | 10 | G.I. BUSS |
| J4 BACKBOX | 9 | 70 | G.I. BUSS |

A triac (E-585-67), "MOUNTED ON POWER MODULE CHASSIS", stands between the transformer's G.I. returns and the pins J1-3 and J1-6 to the playfield. Its gate comes from the back box on wire 15, pin 4 of the G.I. flasher (page 46, pin 19 of the plug CABINET TO BACK BOX).
