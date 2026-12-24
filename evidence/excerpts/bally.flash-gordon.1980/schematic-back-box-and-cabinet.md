# Flash Gordon - cabinet and back box wiring

Transcribed from `Flash Gordon Bally 1981 English Manual.pdf`: PDF pages 44 and 45 (`WIRING DIAGRAM CABINET`, W-1186-10, `1215`), 42 and 43 (`POWER SUPPLY SCHEMATIC`, W-1233), 48 and 49 (`WIRING DIAGRAM BACK BOX`, W-1187-26C) and 54 (back box insert). The connector tables of the back box sheet are in `lamp-driver-a5-connectors.md` and `solenoid-driver-a3-connectors.md`.

## Cabinet

| Part | From | To |
| --- | --- | --- |
| COIN LOCK OUT | A2J2-4 (40), +43 VDC | A3J2-8 (36) |
| KNOCKER | A2J2-4 (40) | A3J2-5 (85) |
| CREDIT RESET, diode CR4 | A4J3-2 (13), ST0 | A4J3-14 (25), I5 |
| COIN NO. 3 | A4J3-3 (14), ST1 | A4J3-9 (15), I0 |
| COIN NO. 1 | A4J3-3 (14), ST1 | A4J3-10 (65), I1 |
| COIN NO. 2 | A4J3-3 (14), ST1 | A4J3-11 (20), I2 |
| SLAM, two contacts with their own diodes CR11 and CR12 | A4J3-3 (14), ST1 | A4J3-16 (30), I7 |
| TILT PLUMB BOB and TILT ROLL CAGE, in parallel on wire 58 with a .05 capacitor C1, diode CR10 | A4J3-2 (13), ST0 | A4J3-15 (27), I6 |
| TEST SW. | A4J3-1 (10) | A3J2-7 (31) |
| LEFT FLIPPER SWITCH | A3J2-2 (20) | A2J2-2 (70) |
| RIGHT FLIPPER SWITCH | A3J2-1 (10) | A2J2-2 (70) |
| GEN. ILL. BUS (5.9 VAC), three lamps | A2J2-6 (38) | A2J2-3 (41) |

## Power module A2, playfield plug J1

| Pin | Wire | Cabinet sheet, page 45 | Power supply schematic, page 43 |
| --- | --- | --- | --- |
| 1 | 70 | G.I. BUSS | GEN ILL BUS |
| 2 | - | N/U | SPARE |
| 3 | 50 | G.I. RETURN | GEN ILL RETURN |
| 4 | 10 | G.I. BUSS | GEN ILL BUS |
| 5 | 20 | SW. ILL. BUSS | SW ILL BUS |
| 6 | 40 | G.I. RETURN | GEN ILL RETURN |
| 7 | 60 | +43 BUSS | SOLENOID BUS, +43 |
| 8 | - | N/U | SW ILL BUS |
| 9 | - | N/U | SPARE GND |

The playfield sheet prints other pin numbers for the same six wires (10 on 8, 70 on 5, 40 on 2, 50 on 1, 20 on 7 and 60 on 6). Nothing but the pin numbers is in doubt.

## Back box

- Switched illumination bus: wire 20, A2J3-11, 5.4 VDC. The insert lamps on it are GAME OVER (A5J2-11, 95), TILT (A5J2-10, 35), MATCH (A5J2-8, 70), BALL IN PLAY (A5J2-22, 62), SHOOT AGAIN (A5J2-21, 47) and HIGH SCORE TO DATE (A5J2-23, 97).
- `GEN ILL. LAMPS ( )`, 5.9 V.A.C.; the count between the brackets is blank. A2J4-8 (10) with A2J4-1 (50), and A2J4-9 (70) with A2J4-4 (40).
- Strobe module A13, J1: pins 1 and 3 115 VAC, pin 7 to A9J3-18 (72), pin 8 to the switched illumination bus (20).

## Back box insert, PDF page 54

Six FLASH GORDON letter circuits, seen from the back in the order 6, 5, 4, the strobe, 3, 2, 1, with two bulbs each: 1 on A9J2-4 (15), 2 on A9J2-11 (18), 3 on A9J3-3 (20), 4 on A9J2-8 (51), 5 on A9J2-15 (52) and 6 on A9J3-9 (53).
