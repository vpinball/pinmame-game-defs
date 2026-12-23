# Eight Ball - back box diagram: A1 insert, A2, A3, A4 and A5 connectors

Transcribed from `Bally_1977_Eight_Ball_Schematic_Diagram_paginated_but_not_split_into_halves.pdf`, PDF page 6, "BACKBOX DIAGRAM", part no. W-1186-3c, "8-BALL 1118-E", sheet 1 of 3, read from the 300 ppi scan. Transcribed: the A1 insert's lamp list, general illumination and knocker, "TABEL A" (as spelled), every A2 and A3 connector, A4 J2 and J3, A5 J1 to J3, the wire colour code and the notes. Not transcribed: the display connectors 1A1J1 to 5A1J1 and the board-to-board or test connectors A4 J1, J4 and J5 and A5 J4.

## Printed errors

- A5 J3-3 CREDIT IND. and J3-13 S.P.S.A. are exchanged; the service bulletin (`service-bulletin.md`) corrects the same pair on the lamp driver sheet, and the playfield diagram prints them right.
- A5 J1-15 is printed ALLEY 2, like J1-2; the lamp driver sheet and the playfield diagram print ALLEY 5.
- A5 J3-19 is printed 14 BALL, like J1-3; the other two sheets print 11 BALL.
- The two back box G.I. feeds disagree: the insert drawing gives the twelve-lamp string A2J3-10 wire 70 and "A3J3-1" wire 40, the A2 J3 list 10 as wire 70 and 1 as wire 40, and TABEL A 10 as wire 40 and 1 as wire 70.
- TABEL A prints A5J2-13 for both pin 20 and pin 23; the A5 J2 list gives wire 84 to pin 3.
- TABEL A pin 1 reads A5J3-6 wire 20; the insert drawing takes the 5.4 VDC bus, wire 20, from A2J3-6.

## A1 INSERT, switched illumination

One lamp per line, from the "5.4 V.D.C." SWITCHED ILL. BUS, A2J3-6 (20).

| wire | connector | printed function |
| ---: | --- | --- |
| 12 | A5J2-14 | P. UP 1 |
| 32 | A5J2-15 | P. UP 2 |
| 20 | A5J2-2 | P. UP 3 |
| 60 | A5J2-1 | P. UP 4 |
| 47 | A5J2-21 | SHOOT AGAIN |
| 95 | A5J2-11 | GAME OVER |
| 98 | A5J2-10 | TILT |
| 34 | A5J2-16 | N PLAY 1 |
| 35 | A5J2-20 | N PLAY 2 |
| 85 | A5J2-6 | N PLAY 3 |
| 91 | A5J2-7 | N PLAY 4 |
| 97 | A5J2-23 | HIGH SCORE |
| 93 | A5J2-8 | MATCH |
| 62 | A5J2-22 | BALL IN PLAY |
| 84 | A5J2-3 | NOTE 1 |
| 72 | A5J2-4 | NOTE 1 |
| *(blank)* | A5J2-5 | NOTE 1 |
| *(blank)* | A5J2-9 | NOTE 1 |
| 61 | A5J2-12 | NOTE 1 |
| 53 | A5J2-13 | NOTE 1 |

General illumination, 5.9 V.A.C.: "GEN ILL. LAMPS (17)" between A2J3-11 (10) and A2J3-2 (50); "GEN ILL. (12) LAMPS" between A2J3-10 (70) and "A3J3-1" (40). Neither string has a driver.

KNOCKER: L1 with CR1 across it, from 43 V.D.C., A2J3-13 (53), to A3J3-4 (83).

## TABEL A, A1J2

| from | pin | wire |
| --- | --- | --- |
| A5J3-6 | 1 | 20 |
| A5J2-14 | 2 | 12 |
| A2J3-2 | 3 | 50 |
| A2J3-11 | 4 | 10 |
| A5J2-23 | 5 | 97 |
| A5J2-15 | 6 | 32 |
| A5J2-22 | 7 | 62 |
| A5J2-8 | 8 | 93 |
| A5J2-1 | 9 | 60 |
| A5J2-2 | 10 | 20 |
| A5J2-11 | 11 | 95 |
| A5J2-21 | 12 | 47 |
| A5J2-10 | 13 | 98 |
| A5J2-7 | 14 | 91 |
| A5J2-6 | 15 | 85 |
| A5J2-20 | 16 | 35 |
| A5J2-16 | 17 | 34 |
| A2J3-10 | 18 | 40 |
| A2J3-1 | 19 | 70 |
| A5J2-13 | 20 | 53 |
| A5J2-12 | 21 | 61 |
| A5J2-4 | 22 | 72 |
| A5J2-13 | 23 | 84 |
| *(blank)* | 24 | *(blank)* |

## A2 TRANSFORMER

### J1 (PLAYFIELD)

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | 50 | GEN. ILL. RET. (PLAYFIELD) |
| 2 | 40 | GEN. ILL. RET. |
| 3 | *(blank)* | SPARE |
| 4 | *(blank)* | KEY |
| 5 | 70 | GEN. ILL. BUSS |
| 6 | 30 | SOL. BUSS (PLAYFIELD) |
| 7 | 20 | SW. ILL. BUSS |
| 8 | 10 | GEN. ILL. BUSS |

### J2 (CABINET)

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | 38 | GEN. ILL. BUSS |
| 2 | 40 | SOL. BUSS |
| 3 | *(blank)* | SPARE |
| 4 | *(blank)* | SPARE GRND. |
| 5 | 41 | GEN. ILL. RET. |
| 6 | 30 | SW. AC POWER |
| 7 | 50 | AC RET. |
| 8 | *(blank)* | KEY |
| 9 | 70 | FLIP. SW. RET. |
| 10 | 40 | PWR. LINE GND. |

### J3

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | 40 | GEN. ILL. RET. (BACKBOX) |
| 2 | 50 | GEN. ILL. RET. (BACKBOX) |
| 3 | 18 | A5J4-2 |
| 4 | 51 | A5J4-1 |
| 5 | 92 | A3J3-6 |
| 6 | 20 | SW. ILL. BUSS |
| 7 | *(blank)* | KEY |
| 8 | 70 | A3J3-12 |
| 9 | 30 | A3J3-5 |
| 10 | 70 | GEN. ILL. BUSS |
| 11 | 10 | GEN. ILL. BUSS |
| 12 | 90 | A4J4-15 |
| 13 | 53 | SOL. BUSS |
| 14 | 58 | A5J4-11 |
| 15 | 52 | A3J3-21 |
| 16 | 82 | A3J3-22 |
| 17 | 56 | A3J3-10 |
| 18 | 50 | A3J3-3 |
| 19 | 13 | A3J3-23 |
| 20 | 15 | A3J3-24 |

## VOLTAGE REGULATOR / SOLENOID DRIVER A3

### J1

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | *(blank)* | N/U |
| 2 | *(blank)* | NOTE 1 |
| 3 | *(blank)* | NOTE 1 |
| 4 | *(blank)* | N/U |
| 5 | 63 | OUTHOLE |
| 6 | *(blank)* | N/U |
| 7 | *(blank)* | KEY |
| 8 | 40 | L. FLIP. COIL |
| 9 | 70 | R. FLIP. COIL |

### J2

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | 10 | R. FLIP. SW. |
| 2 | 20 | L. FLIP. SW. |
| 3 | *(blank)* | KEY |
| 4 | *(blank)* | NOTE 1 |
| 5 | *(blank)* | NOTE 1 |
| 6 | *(blank)* | NOTE 1 |
| 7 | 31 | TST. SW. RTN. |
| 8 | 36 | COIN L.O. |
| 9 | 58 | CHIME 10 |
| 10 | 57 | CHIME 100 |
| 11 | 56 | CHIME 1000 |
| 12 | 54 | EXTRA CHM |
| 13 | *(blank)* | N/U |
| 14 | *(blank)* | N/U |
| 15 | *(blank)* | NOTE 1 |

### J3

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | *(blank)* | N/U |
| 2 | *(blank)* | KEY |
| 3 | 50 | A2J3-18 |
| 4 | 83 | KNOCKER |
| 5 | 30 | A2J3-9 |
| 6 | 92 | A2J3-5 |
| 7 | *(blank)* | NOTE 1 |
| 8 | 10 | A1J1-1 |
| 9 | *(blank)* | NOTE 1 |
| 10 | 56 | A3J3-17 |
| 11 | 14 | A4J4-12 |
| 12 | 70 | A2J3-8 |
| 13 | 64 | A3J3-25 |
| 14 | 96 | A4J4-16 |
| 15 | 54 | A4J4-17 |
| 16 | 84 | A5J4-3 |
| 17 | 45 | A1J1-20 |
| 18 | 94 | A4J4-18 |
| 19 | 81 | A4J4-19 |
| 20 | 60 | A1J1-13 |
| 21 | 52 | A2J3-15 |
| 22 | 82 | A2J3-16 |
| 23 | 13 | A2J3-19 |
| 24 | 57 | A2J3-20 |
| 25 | 64 | A3J3-13 |

### J4

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | *(blank)* | N/U |
| 2 | *(blank)* | KEY |
| 3 | 15 | A4J4-1 |
| 4 | 78 | A4J4-2 |
| 5 | 21 | A4J4-3 |
| 6 | 23 | A4J4-4 |
| 7 | 61 | A4J4-10 |
| 8 | 25 | A4J4-7 |
| 9 | 27 | A4J4-6 |
| 10 | 31 | A4J4-8 |
| 11 | 36 | A4J4-5 |
| 12 | *(blank)* | N/U |

### J5

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | *(blank)* | N/U |
| 2 | *(blank)* | N/U |
| 3 | *(blank)* | NOTE 1 |
| 4 | *(blank)* | N/U |
| 5 | *(blank)* | N/U |
| 6 | *(blank)* | KEY |
| 7 | 81 | NOTE 1 |
| 8 | 18 | NOTE 1 |
| 9 | 71 | BOTTOM BUMPER |
| 10 | 40 | SIDE RETURN KICKER |
| 11 | 70 | RIGHT BUMPER |
| 12 | 65 | LEFT BUMPER |
| 13 | 80 | N/U |
| 14 | 83 | RIGHT SLINGSHOT |
| 15 | 85 | LEFT SLINGSHOT |

## MPU A4

### J2

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | 51 | ST 0 (PLAYFIELD SW STROBE) |
| 2 | *(blank)* | ST 1 |
| 3 | 52 | ST 2 |
| 4 | 53 | ST 3 |
| 5 | 31 | ST 4 |
| 6 | *(blank)* | KEY |
| 7 | *(blank)* | N/U |
| 8 | 54 | I 0 (PLAYFIELD SW RETURN) |
| 9 | 56 | I 1 |
| 10 | 57 | I 2 |
| 11 | 58 | I 3 |
| 12 | 60 | I 4 |
| 13 | 63 | I 5 |
| 14 | 65 | I 6 |
| 15 | 70 | I 7 |

### J3

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | 10 | SELF TEST SW. |
| 2 | 13 | ST 0 (SW. CAB. STROBE) |
| 3 | 14 | ST 1 |
| 4 | *(blank)* | KEY |
| 5 | *(blank)* | N/U |
| 6 | *(blank)* | N/U |
| 7 | *(blank)* | N/U |
| 8 | *(blank)* | N/U |
| 9 | 15 | I 0 (CAB. SW. RET.) |
| 10 | 65 | I 1 |
| 11 | 20 | I 2 |
| 12 | 21 | I 3 |
| 13 | 23 | I 4 |
| 14 | 25 | I 5 |
| 15 | 27 | I 6 |
| 16 | 30 | I 7 |

## LAMP DRIVER A5

### J1

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | 41 | 2 BALL |
| 2 | 43 | ALLEY 2 |
| 3 | 45 | 14 BALL |
| 4 | 35 | N/U |
| 5 | 48 | Δ 10 |
| 6 | 25 | Δ 6 |
| 7 | 34 | Δ 2 |
| 8 | 51 | 10 BALL |
| 9 | 52 | 6 BALL |
| 10 | 32 | ALLEY 6 |
| 11 | 65 | Δ 14 |
| 12 | 61 | 5X |
| 13 | 96 | Δ 7 |
| 14 | 54 | ALLEY 1 |
| 15 | 13 | ALLEY 2 |
| 16 | 12 | Δ 1 |
| 17 | 57 | 9 BALL |
| 18 | 58 | 1 BALL |
| 19 | 60 | 5 BALL |
| 20 | *(blank)* | KEY |
| 21 | *(blank)* | N/U |
| 22 | *(blank)* | N/U |
| 23 | 56 | 13 BALL |
| 24 | 50 | Δ 9 |
| 25 | 90 | Δ 13 |
| 26 | 91 | NOTE 1 |
| 27 | 53 | SUPER BONUS |
| 28 | 78 | Δ 5 |

### J2

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | 60 | P. UP 4 |
| 2 | 20 | P. UP 3 |
| 3 | 84 | NOTE 1 |
| 4 | 72 | NOTE 1 |
| 5 | *(blank)* | NOTE 1 |
| 6 | 85 | N PLAY 3 |
| 7 | 91 | N PLAY 4 |
| 8 | 93 | MATCH |
| 9 | *(blank)* | NOTE 1 |
| 10 | 98 | TILT |
| 11 | 95 | GAME OVER |
| 12 | 61 | NOTE 1 |
| 13 | 53 | NOTE 1 |
| 14 | 12 | P. UP 1 |
| 15 | 32 | P. UP 2 |
| 16 | 34 | N PLAY 1 |
| 17 | *(blank)* | N/U |
| 18 | *(blank)* | KEY |
| 19 | *(blank)* | N/U |
| 20 | 35 | N PLAY 2 |
| 21 | 47 | SHOOT AGAIN |
| 22 | 62 | BALL IN PLAY |
| 23 | 97 | HI SCORE |

### J3

| pin | wire | printed |
| ---: | ---: | --- |
| 1 | 10 | 4 BALL |
| 2 | 95 | Δ 8 |
| 3 | 81 | CREDIT IND. |
| 4 | 14 | Δ 4 |
| 5 | *(blank)* | N/U |
| 6 | *(blank)* | N/U |
| 7 | *(blank)* | N/U |
| 8 | *(blank)* | KEY |
| 9 | 15 | ALLEY 4 |
| 10 | 91 | Δ 12 |
| 11 | 20 | LEFT ARROW |
| 12 | 21 | 8 BALL |
| 13 | 13 | S.P.S.A. |
| 14 | 84 | 2 X |
| 15 | 53 | 12 BALL |
| 16 | 25 | ALLEY 3 |
| 17 | 27 | 15 BALL |
| 18 | 56 | RIGHT ARROW |
| 19 | 67 | 14 BALL |
| 20 | 64 | Δ 15 |
| 21 | 30 | Δ 11 |
| 22 | 23 | SPNR. & R. ARR. |
| 23 | 98 | OUTLN. SPEC. |
| 24 | 72 | 3 X |
| 25 | 36 | 7 BALL |
| 26 | 38 | 3 BALL |
| 27 | 40 | Δ 3 |
| 28 | *(blank)* | N/U |

## WIRE COLOR CODE

1-RED, 2-BLUE, 3-YELLOW, 4-GREEN, 5-WHITE, 6-BROWN, 7-ORANGE, 8-BLACK, 9-GRAY, 0-NO TRACE

## NOTES

> 1 THESE PINS ARE RESERVED FOR FUTURE USE.
> 2 WIRE COLORS ARE SHOWN FOR ALL CONNECTOR PINS, SOME WIRES MAY NOT BE USED IN ALL GAMES.
> 3 \* INDICATES AID TEST POINT.
