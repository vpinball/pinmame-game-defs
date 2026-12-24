# Skateball — general illumination strings, coin door, tilts and flipper buttons

Source: the retained schematic set (SHA-256 `1a16295a490fb6b3b00c9a88e829dbe9ee0aa3577c3b050dd0159406e241c91c`), read from the rendered pages: PDF 9, PLUG CONNECTORS, "SKATE BALL", W-1187-23c, and PDF 8, A7 CABINET ASS'Y. WIRING, W-1186-8. The playfield sheet's own general illumination symbol is transcribed in `playfield-wiring-candidate.md`. Wire colour code printed on PDF 9: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no trace. A pin without a printed wire number is written `(none)`; a pin that a connector does not have is `-`.

## A2 TRANSFORMER (W-1187-23c)

| Pin | J1 wire | J1 TO, PLAYFIELD | J2 wire | J2 TO, CABINET | J3 wire | J3 TO |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | 50 | GEN.ILL.RET.(PLAYFIELD) | 38 | GEN.ILL. BUSS | 40 | GEN.ILL.RET.(BACKBOX) |
| 2 | 40 | GEN.ILL.RET. | 40 | SOL. BUSS | 50 | GEN.ILL.RET.(BACKBOX) |
| 3 | (none) | SPARE | (none) | SPARE | 18 | A5J4-2 |
| 4 | (none) | KEY | (none) | SPARE GRND. | 51 | A5J4-1 |
| 5 | 70 | GEN.ILL. BUSS | 41 | GEN.ILL. RET. | 92 | A3J3-6 |
| 6 | 60 | SOL.BUSS (PLAYFIELD) | 30 | SW.AC POWER | 20 | SW.ILL. BUSS |
| 7 | 20 | SW.ILL. BUSS | 20 | AC RET. | (none) | KEY |
| 8 | 10 | GEN.ILL. BUSS | (none) | KEY | 70 | A3J3-12, A8J1-10 |
| 9 | - | - | 70 | FLIP.SW. RET. | 30 | A3J3-5, A8J1-9 |
| 10 | - | - | 40 | PWR.LINE GND. | 70 | GEN.ILL. BUSS |
| 11 | - | - | - | - | 10 | GEN.ILL. BUSS |
| 12 | - | - | - | - | 90 | A4J4-15 |
| 13 | - | - | - | - | 53 | SOL. BUSS |
| 14 | - | - | - | - | 58 | A5J4-11 |
| 15 | - | - | - | - | 52 | A3J3-21 |
| 16 | - | - | - | - | 82 | A3J3-22 |
| 17 | - | - | - | - | 56 | A3J3-10 |
| 18 | - | - | - | - | 50 | A3J3-3 |
| 19 | - | - | - | - | 13 | A3J3-23 |
| 20 | - | - | - | - | 57 | A3J3-24 |

## A1 INSERT, general illumination (W-1187-23c)

Two lamp symbols, both captioned "GEN ILL. LAMPS ( )" with nothing between the parentheses, under "5.9V.A.C.":

| symbol | drawn between |
| --- | --- |
| first | TO A2J3-11, wire 10, and TO A2J3-2, wire 50 |
| second | TO A2J3-10, wire 70, and TO A2J3-1, wire 40 |

Junction dots join wire 10 with wire 70 and wire 50 with wire 40, so the two strings are in parallel. The switched lamps of the insert have their own bus, SWITCHED ILL. BUS 5.4 V.D.C., wire 20, TO A2J3-6.

## Cabinet sheet W-1186-8

| device | drawn between |
| --- | --- |
| COIN LOCK OUT L1, CR1 across it | + 43 VDC A2J2-2 (40) and A3J2-8 (36) |
| SLAM, series diode CR12 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| COIN No. 2 | ST1 A4J3-3 (14) and I2 A4J3-11 (20) |
| COIN No. 1 | ST1 A4J3-3 (14) and I1 A4J3-10 (65) |
| COIN No. 3 | ST1 A4J3-3 (14) and I0 A4J3-9 (15) |
| CREDIT RESET, series diode CR4 | ST0 A4J3-2 (13) and I5 A4J3-14 (25) |
| *(no device)* | I3 A4J3-12 (21), I6 A4J3-15 (27) and I4 A4J3-13 (23) |
| three lamps in parallel, GEN. ILL. BUS (5.9 VAC) | A2J2-1 (38) and A2J2-5 (41) |
| TEST SW. | A4J3-1 (10) and TEST SW. RETURN A3J2-7 (31) |
| SPEAKER 8 ohm | A8J2-1 (10) and A8J2-2 (20) |
| KNOCKER, a diode across it | A2J2-2 (40) and A3J2-5 (85) |
| second SLAM, series diode CR11 | ST1 A4J3-3 (14) and I7 A4J3-16 (30) |
| TILT PLUMB BOB and TILT ROLL CAGE in parallel, C1 .05 across them, common diode CR10, wire (58) | ST0 A4J3-2 (13) and I6 A4J3-15 (27) |
| LEFT FLIPPER SWITCH, C2 .01 across it | A3J2-2 (20) and A2J2-9 (70) |
| RIGHT FLIPPER SWITCH, C3 .01 across it | A3J2-1 (10) and A2J2-9 (70) |

The mains side at the right of the sheet and the door plug's pin list are not transcribed.
