# Evel Knievel - back box wiring: A1 insert, A2, A3, A4 and A5 connectors

Transcribed from `Bally_1977_Evel_Knievel_Manual.pdf`, PDF pages 44 and 45, the two halves of the "WIRING DIAGRAM ELECTRONIC", "BACKBOX WIRING", part no. W-1186-2C, "E.K. 1094-E", sheet 1 of 3, read from the 300 dpi scan. Transcribed: the A1 insert's lamp list, general illumination and knocker, the A1J2 table, every A2 and A3 connector, A4 J2 and J3, A5 J1 to J3, the wire colour code and the notes. Not transcribed: the display connectors 1A1J1 to 5A1J1 and the board-to-board or test connectors A4 J1, J4 and J5 and A5 J4. A wire box that is empty or absent is marked blank.

## Printed errors and disagreements

- The two back box G.I. feeds disagree: the insert drawing gives the thirteen-lamp string A2J3-10 wire 70 and "A3J3-1" wire 40, the A2 J3 list 10 as wire 70 and 1 as wire 40, and the A1J2 table 10 as wire 40 and 1 as wire 70. A3J3-1 is N/U in the A3 list, so the return is A2J3-1.
- A2 J1-5 is printed SW. ILL BUSS and J1-1 and J1-8 carry wires 30 and 50; the playfield sheet makes 5 a general illumination feed (wire 70) and gives 1 wire 50 and 8 wire 10.
- The A1J2 table's pin 1 reads A5J3-6 wire 20; the insert drawing takes the 5.4 VDC bus, wire 20, from A2J3-6.
- A3 J5-10, -11 and -12 carry wires 40, 70 and 65 here and 74, 78 and 75 on the playfield sheet.

## A1 INSERT, switched illumination

One lamp per line, from the 5.4VDC SWITCHED ILL. BUS, A2J3-6 (20).

| wire | connector | printed function |
| --- | --- | --- |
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
| 84 | A5J2-3 | JUMP 4 |
| 72 | A5J2-4 | JUMP 3 |
| *(blank)* | A5J2-5 | NOTE 1 |
| *(blank)* | A5J2-9 | NOTE 1 |
| 61 | A5J2-12 | JUMP 2 |
| 53 | A5J2-13 | JUMP 1 |

General illumination, 5.9VAC: "GEN. ILL. LAMPS (14)" between A2J3-11 (10) and A2J3-2 (50); "GEN ILL LAMPS (13)" between A2J3-10 (70) and "A3J3-1" (40). Neither string has a driver.

KNOCKER: L1 with CR1 across it, from 43 VDC, A2J3-13 (53), to A3J3-4 (83).

The insert box names five display modules: 1A1 (PLAYER 1), 2A1 (PLAYER 2), 3A1 (PLAYER 3), 4A1 (PLAYER 4) and 5A1 (CREDIT DISPLAY).

## A1J2 table

| FROM | A1J2 PIN | *(wire)* |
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
| A5J2-3 | 23 | 84 |

## A2 TRANSFORMER

### J1 (PLAYFIELD)

| pin | wire | printed |
| --- | --- | --- |
| 1 | 30 | GEN ILL RET (PLAYFLD) |
| 2 | 40 | GEN ILL RET |
| 3 | *(blank)* | SPARE |
| 4 | *(blank)* | KEY |
| 5 | 70 | SW. ILL BUSS |
| 6 | 30 | SOL BUS (PLAYFIELD) |
| 7 | 20 | SW. ILL BUSS " |
| 8 | 50 | GEN ILL BUSS " |

### J2 (CABINET)

| pin | wire | printed |
| --- | --- | --- |
| 1 | 38 | GEN ILL BUSS |
| 2 | 40 | SOL BUSS |
| 3 | *(blank)* | SPARE |
| 4 | *(blank)* | SPARE GND |
| 5 | 41 | GEN ILL RET |
| 6 | 30 | SW AC POWER |
| 7 | 50 | AC RET |
| 8 | *(blank)* | KEY |
| 9 | 70 | FLIP SW RET |
| 10 | 40 | PWR LINE GND |

### J3

| pin | wire | printed |
| --- | --- | --- |
| 1 | 40 | GEN. ILL RET (BACKBOX) |
| 2 | 50 | GEN. ILL RET (BACKBOX) |
| 3 | 18 | A5J4-2 |
| 4 | 51 | A5J4-1 |
| 5 | 92 | A3J3-6 |
| 6 | 20 | SW ILL BUS |
| 7 | *(blank)* | KEY |
| 8 | 70 | A3J3-12 |
| 9 | 30 | A3J3-5 |
| 10 | 70 | GEN. ILL BUS |
| 11 | 10 | GEN ILL BUS |
| 12 | 90 | A4J4-15 |
| 13 | 53 | SOL BUS |
| 14 | 58 | A5J4-11 |
| 15 | 52 | A3J3-21 |
| 16 | 82 | A3J3-22 |
| 17 | 56 | A3J3-10 |
| 18 | 50 | A3J3-3 |
| 19 | 13 | A3J3-23 |
| 20 | 15 | A3J3-24 |

## VOLTAGE REGULATOR/SOLEN DRIVER A3

### J1

| pin | wire | printed |
| --- | --- | --- |
| 1 | *(blank)* | N/U |
| 2 | *(blank)* | NOTE 1 |
| 3 | *(blank)* | NOTE 1 |
| 4 | *(blank)* | N/U |
| 5 | 63 | OUTHOLE |
| 6 | *(blank)* | N/U |
| 7 | *(blank)* | KEY |
| 8 | 40 | L. FLIP COIL |
| 9 | 70 | R. FLIP COIL |

### J2

| pin | wire | printed |
| --- | --- | --- |
| 1 | 10 | R. FLIP SW. |
| 2 | 20 | L. FLIP SW. |
| 3 | *(blank)* | KEY |
| 4 | *(blank)* | NOTE 1 |
| 5 | *(blank)* | NOTE 1 |
| 6 | *(blank)* | NOTE 1 |
| 7 | 31 | TST. SW. RTN |
| 8 | 36 | COIN L.O. |
| 9 | 58 | CHIME 10 |
| 10 | 57 | CHIME 100 |
| 11 | 56 | CHIME 1000 |
| 12 | 54 | EXTRA CHIME |
| 13 | *(blank)* | N/U |
| 14 | *(blank)* | N/U |
| 15 | *(blank)* | NOTE 1 |

### J3

| pin | wire | printed |
| --- | --- | --- |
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
| --- | --- | --- |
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
| --- | --- | --- |
| 1 | *(blank)* | N/U |
| 2 | *(blank)* | N/U |
| 3 | *(blank)* | NOTE 1 |
| 4 | *(blank)* | N/U |
| 5 | *(blank)* | N/U |
| 6 | *(blank)* | KEY |
| 7 | 81 | NOTE 1 |
| 8 | 18 | NOTE 1 |
| 9 | 71 | BUMPER 3 |
| 10 | 40 | SAUCER |
| 11 | 70 | BUMPER 2 |
| 12 | 65 | BUMPER 1 |
| 13 | 80 | DROP TARGET RESET |
| 14 | 83 | R. SLINGSHOT |
| 15 | 85 | L. SLINGSHOT |

## MPU-A4

### J2 (PLAYFIELD SW STROBE, PLAYFIELD SW RETURN)

| pin | wire | printed |
| --- | --- | --- |
| 1 | 51 | ST0 |
| 2 | *(blank)* | ST1 |
| 3 | 52 | ST2 |
| 4 | 53 | ST3 |
| 5 | 31 | ST4 |
| 6 | *(blank)* | KEY |
| 7 | *(blank)* | N/U |
| 8 | 54 | I0 |
| 9 | 56 | I1 |
| 10 | 57 | I2 |
| 11 | 58 | I3 |
| 12 | 60 | I4 |
| 13 | 63 | I5 |
| 14 | 65 | I6 |
| 15 | 70 | I7 |

### J3 (SW. CAB. STROBE, CAB. SW. RET.)

| pin | wire | printed |
| --- | --- | --- |
| 1 | 10 | SELF. TST. SW. |
| 2 | 13 | ST0 |
| 3 | 14 | ST1 |
| 4 | *(blank)* | KEY |
| 5 | *(blank)* | N/U |
| 6 | *(blank)* | N/U |
| 7 | *(blank)* | N/U |
| 8 | *(blank)* | N/U |
| 9 | 15 | I0 |
| 10 | 65 | I1 |
| 11 | 20 | I2 |
| 12 | 21 | I3 |
| 13 | 23 | I4 |
| 14 | 25 | I5 |
| 15 | 27 | I6 |
| 16 | 30 | I7 |

## LAMP DRIVER A5

### J1

| pin | wire | printed |
| --- | --- | --- |
| 1 | 41 | BONUS 2K |
| 2 | 43 | NOTE 1 |
| 3 | 45 | "U" TOP |
| 4 | 35 | NOTE 1 |
| 5 | 48 | "Y" TOP |
| 6 | 25 | NOTE 1 |
| 7 | 34 | "U" |
| 8 | 51 | BONUS 10K |
| 9 | 52 | BONUS 6K |
| 10 | 32 | P SPEC TGT |
| 11 | 65 | "L" |
| 12 | 61 | NOTE 1 |
| 13 | 96 | RT SPINNER |
| 14 | 54 | "R" TOP |
| 15 | 13 | NOTE 1 |
| 16 | 12 | "S" |
| 17 | 57 | BONUS 9K |
| 18 | 58 | BONUS 1K |
| 19 | 60 | BONUS 5K |
| 20 | *(blank)* | KEY |
| 21 | *(blank)* | N/U |
| 22 | *(blank)* | N/U |
| 23 | 56 | "S" TOP |
| 24 | 50 | "C" TOP |
| 25 | 90 | "C" |
| 26 | 91 | NOTE 1 |
| 27 | 53 | NOTE 1 |
| 28 | 78 | NOTE 1 |

### J2

| pin | wire | printed |
| --- | --- | --- |
| 1 | 60 | P UP 4 |
| 2 | 20 | P UP 3 |
| 3 | 84 | JUMP 4 |
| 4 | 72 | JUMP 3 |
| 5 | *(blank)* | NOTE 1 |
| 6 | 85 | N PLAY 3 |
| 7 | 91 | N PLAY 4 |
| 8 | 93 | MATCH |
| 9 | *(blank)* | NOTE 1 |
| 10 | 98 | TILT |
| 11 | 95 | GAME OVER |
| 12 | 61 | JUMP 2 |
| 13 | 53 | JUMP 1 |
| 14 | 12 | P UP 1 |
| 15 | 32 | P UP 2 |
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
| --- | --- | --- |
| 1 | 10 | BONUS 4K |
| 2 | 95 | L. SPINNER |
| 3 | 81 | D.B. TARGET |
| 4 | 14 | "E" |
| 5 | *(blank)* | N/U |
| 6 | *(blank)* | N/U |
| 7 | *(blank)* | N/U |
| 8 | *(blank)* | KEY |
| 9 | 15 | TOP-MID BUMPER |
| 10 | 91 | L.OUTLANE S.P. |
| 11 | 20 | "E" TOP |
| 12 | 21 | BONUS 8K |
| 13 | 13 | CREDIT IND |
| 14 | 84 | NOTE 1 |
| 15 | 53 | D.B. |
| 16 | 25 | BUMPER |
| 17 | 27 | "P" TOP |
| 18 | 56 | NOTE 1 |
| 19 | 67 | NOTE 1 |
| 20 | 64 | "E" |
| 21 | 30 | R.OUTLANE |
| 22 | 23 | SPSA |
| 23 | 98 | EX BALL TGT |
| 24 | 72 | NOTE 1 |
| 25 | 36 | BONUS 7K |
| 26 | 38 | BONUS 3K |
| 27 | 40 | "P" |
| 28 | *(blank)* | N/U |

## WIRE COLOR CODE

1-RED, 2-BLUE, 3-YELLOW, 4-GREEN, 5-WHITE, 6-BROWN, 7-ORANGE, 8-BLACK, 9-GRAY, 0-NO TRACE

## NOTES

> 1. THESE PINS ARE RESERVED FOR FUTURE USE.
> 2. WIRE COLORS ARE SHOWN FOR ALL CONNECTOR PINS, SOME WIRES MAY NOT BE USED IN ALL GAMES.
> 3. \* INDICATES AID TEST POINT
