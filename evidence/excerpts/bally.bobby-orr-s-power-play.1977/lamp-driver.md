# Power Play lamp driver outputs

Sources: schematics PDF page 2, A5 lamp driver schematic W-1182-4 revision c (decoder, SCR and connector of each output); page 7, plug sheet W-1187c, LAMP DRIVER A5 block; page 8, lamp list of the playfield sheet W-1192c. The three agree on every pin and name. The playfield sheet adds a suffix to ten wire numbers, such as 58-1, and the table below keeps it.

The public column is not printed: public = 16 × decoder + output + 1, with U1 as decoder 0. Output 15 of each decoder is not connected, so 16, 32, 48 and 64 have no lamp.

| public | decoder output | SCR | connector | wire | printed function | second branch, N/U |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | U1:0 | A5Q14 | A5J1-18 | 58-1 | BONUS 1K |  |
| 2 | U1:1 | A5Q12 | A5J1-19 | 60-1 | BONUS 5K |  |
| 3 | U1:2 | A5Q13 | A5J1-17 | 57-1 | BONUS 9K |  |
| 4 | U1:3 | A5Q8 | A5J1-23 | 56-2 | RT. ALLEY |  |
| 5 | U1:4 | A5Q9 | A5J1-14 | 54-1 | POT. 2X |  |
| 6 | U1:5 | A5Q10 | A5J1-15 | 13 | POT. SPECIAL |  |
| 7 | U1:6 | A5Q11 | A5J1-16 | 12 | TOP 3K |  |
| 8 | U1:7 | A5Q4 | A5J1-28 | 78-1 | TOP 15K |  |
| 9 | U1:8 | A5Q1 | A5J1-24 | 50 | N/U |  |
| 10 | U1:9 | A5Q2 | A5J1-25 | 90 | N/U |  |
| 11 | U1:10 | A5Q3 | A5J2-21 | 47 | SHOOT AGAIN | A5J1-26 |
| 12 | U1:11 | A5Q7 | A5J1-27 and A5J2-13 | 53 and 53 | N/U / NOTE 1 |  |
| 13 | U1:12 | A5Q16 | A5J2-22 | 62 | BALL IN PLAY |  |
| 14 | U1:13 | A5Q5 | A5J2-16 | 34 | N. PLAYER 1 |  |
| 15 | U1:14 | A5Q6 | A5J2-14 | 12 | PLAYER UP 1 |  |
| 17 | U2:0 | A5Q29 | A5J1-1 | 41 | BONUS 2K |  |
| 18 | U2:1 | A5Q27 | A5J1-9 | 52-1 | BONUS 6K |  |
| 19 | U2:2 | A5Q28 | A5J1-8 | 51-1 | BONUS 10K |  |
| 20 | U2:3 | A5Q35 | A5J1-3 | 45 | RT. ALLEY X2 |  |
| 21 | U2:4 | A5Q34 | A5J1-2 | 43 | POT 3X |  |
| 22 | U2:5 | A5Q22 | A5J1-10 | 32 | NOTE 1 |  |
| 23 | U2:6 | A5Q26 | A5J1-7 | 34 | TOP 6K |  |
| 24 | U2:7 | A5Q25 | A5J1-6 | 25 | N/U |  |
| 25 | U2:8 | A5Q24 | A5J1-5 | 48 | 5 X |  |
| 26 | U2:9 | A5Q17 | A5J1-11 | 65-1 | POST UP X2 |  |
| 27 | U2:10 | A5Q23 | A5J2-8 | 93 | MATCH | A5J1-4 |
| 28 | U2:11 | A5Q21 | A5J1-12 and A5J2-12 | 61 and 61 | NOTE 1 / NOTE 1 |  |
| 29 | U2:12 | A5Q15 | A5J2-23 | 97 | HIGH SCORE TO DATE |  |
| 30 | U2:13 | A5Q18 | A5J2-20 | 35 | N. PLAY 2 |  |
| 31 | U2:14 | A5Q19 | A5J2-15 | 32 | PLAYER UP 2 |  |
| 33 | U3:0 | A5Q36 | A5J3-26 | 38 | BONUS 3 |  |
| 34 | U3:1 | A5Q38 | A5J3-25 | 36 | BONUS 7K |  |
| 35 | U3:2 | A5Q44 | A5J3-19 | 67 | BONUS 20K |  |
| 36 | U3:3 | A5Q49 | A5J3-17 | 27 | LT. ALLEY |  |
| 37 | U3:4 | A5Q48 | A5J3-16 | 25 | POT 5X |  |
| 38 | U3:5 | A5Q37 | A5J3-23 | 98 | N/U |  |
| 39 | U3:6 | A5Q32 | A5J3-27 | 40 | TOP 9K |  |
| 40 | U3:7 | A5Q20 | A5J1-13 | 96 | NOTE 1 |  |
| 41 | U3:8 | A5Q42 | A5J3-21 | 30 | BONUS 3X |  |
| 42 | U3:9 | A5Q41 | A5J3-20 | 64 | L.& R. BUMPER |  |
| 43 | U3:10 | A5Q40 | A5J3-22 | 23 | S.P.S.A. | A5J2-9 |
| 44 | U3:11 | A5Q39 | A5J3-24 | 72 | R. OUTLN. SPEC. | A5J2-4 |
| 45 | U3:12 | A5Q33 | A5J2-11 | 95 | GAME OVER |  |
| 46 | U3:13 | A5Q30 | A5J2-6 | 85 | N. PLAY 3 |  |
| 47 | U3:14 | A5Q31 | A5J2-2 | 20 | PLAYER UP 3 |  |
| 49 | U4:0 | A5Q57 | A5J3-1 | 10 | BONUS 4K |  |
| 50 | U4:1 | A5Q50 | A5J3-12 | 21 | BONUS 8K |  |
| 51 | U4:2 | A5Q51 | A5J3-15 | 53 | N/U |  |
| 52 | U4:3 | A5Q54 | A5J3-11 | 20 | LT. ALLEY X2 |  |
| 53 | U4:4 | A5Q55 | A5J3-9 | 15 | POT. EX. BALL |  |
| 54 | U4:5 | A5Q60 | A5J3-3 | 81 | N/U |  |
| 55 | U4:6 | A5Q59 | A5J3-4 | 14 | TOP 12K |  |
| 56 | U4:7 | A5Q58 | A5J3-2 | 95 | N/U |  |
| 57 | U4:8 | A5Q56 | A5J3-10 | 91 | DOUBLE BONUS |  |
| 58 | U4:9 | A5Q46 | A5J3-18 | 56-1 | BOTTOM BUMP. |  |
| 59 | U4:10 | A5Q52 | A5J3-13 | 13-1 | CREDIT INDEX | A5J2-5 |
| 60 | U4:11 | A5Q53 | A5J3-14 | 84 | LT. OUTLN. SPEC. | A5J2-3 |
| 61 | U4:12 | A5Q47 | A5J2-10 | 98 | TILT |  |
| 62 | U4:13 | A5Q43 | A5J2-7 | 91 | N. PLAY 4 |  |
| 63 | U4:14 | A5Q45 | A5J2-1 | 60 | PLAYER UP 4 |  |

NOTE 1 on the plug sheet: THESE PINS ARE RESERVED FOR FUTURE USE. W-1182-4c prints N/U for the same pins. Public 9, 10, 12, 22, 24, 28, 38, 40, 51, 54 and 56 have no lamp on any branch.

"X2" stands at RT. ALLEY X2, LT. ALLEY X2 and POST UP X2: two bulbs each. L.& R. BUMPER are two bulbs as well.

## Complete plugs (W-1187c)

### J1

| pin | wire | printed |
| --- | --- | --- |
| 1 | 41 | BONUS 2K |
| 2 | 43 | POT 3X |
| 3 | 45 | RT. ALLEY X2 |
| 4 | 35 | N/U |
| 5 | 48 | 5 X |
| 6 | 25 | N/U |
| 7 | 34 | TOP 6K |
| 8 | 51 | BONUS 10K |
| 9 | 52 | BONUS 6K |
| 10 | 32 | NOTE 1 |
| 11 | 65 | POST UP X2 |
| 12 | 61 | NOTE 1 |
| 13 | 96 | NOTE 1 |
| 14 | 54 | POT. 2X |
| 15 | 13 | POT. SPECIAL |
| 16 | 12 | TOP 3K |
| 17 | 57 | BONUS 9K |
| 18 | 58 | BONUS 1K |
| 19 | 60 | BONUS 5K |
| 20 | (none) | KEY |
| 21 | (none) | N/U |
| 22 | (none) | N/U |
| 23 | 56 | RT. ALLEY |
| 24 | 50 | N/U |
| 25 | 90 | N/U |
| 26 | 91 | N/U |
| 27 | 53 | N/U |
| 28 | 78 | TOP 15K |

### J2

| pin | wire | printed |
| --- | --- | --- |
| 1 | 60 | PLAYER UP 4 |
| 2 | 20 | PLAYER UP 3 |
| 3 | 84 | NOTE 1 |
| 4 | 72 | NOTE 1 |
| 5 | (none) | NOTE 1 |
| 6 | 85 | N. PLAY 3 |
| 7 | 91 | N. PLAY 4 |
| 8 | 93 | MATCH |
| 9 | (none) | NOTE 1 |
| 10 | 98 | TILT |
| 11 | 95 | GAME OVER |
| 12 | 61 | NOTE 1 |
| 13 | 53 | NOTE 1 |
| 14 | 12 | PLAYER UP 1 |
| 15 | 32 | PLAYER UP 2 |
| 16 | 34 | N. PLAYER 1 |
| 17 | (none) | N/U |
| 18 | (none) | KEY |
| 19 | (none) | N/U |
| 20 | 35 | N. PLAY 2 |
| 21 | 47 | SHOOT AGAIN |
| 22 | 62 | BALL IN PLAY |
| 23 | 97 | HIGH SCORE TO DATE |

### J3

| pin | wire | printed |
| --- | --- | --- |
| 1 | 10 | BONUS 4K |
| 2 | 95 | N/U |
| 3 | 81 | N/U |
| 4 | 14 | TOP 12K |
| 5 | (none) | N/U |
| 6 | (none) | N/U |
| 7 | (none) | N/U |
| 8 | (none) | KEY |
| 9 | 15 | POT. EX. BALL |
| 10 | 91 | DOUBLE BONUS |
| 11 | 20 | LT. ALLEY X2 |
| 12 | 21 | BONUS 8K |
| 13 | 13 | CREDIT INDEX |
| 14 | 84 | LT. OUTLN. SPEC. |
| 15 | 53 | N/U |
| 16 | 25 | POT 5X |
| 17 | 27 | LT. ALLEY |
| 18 | 56 | BOTTOM BUMP. |
| 19 | 67 | BONUS 20K |
| 20 | 64 | L.& R. BUMPER |
| 21 | 30 | BONUS 3X |
| 22 | 23 | S.P.S.A. |
| 23 | 98 | N/U |
| 24 | 72 | R. OUTLN. SPEC. |
| 25 | 36 | BONUS 7K |
| 26 | 38 | BONUS 3 |
| 27 | 40 | TOP 9K |
| 28 | (none) | N/U |

The switched illumination bus is 5.4 VDC on wire 20: A2J1-7, FEATURE LAMP BUS, to the playfield and A2J3-6 to the back box.

## TABEL A, A1J2, INSERT TO BACK CABINET PLUG

| pin | from | wire |
| --- | --- | --- |
| 1 | A2J3-6 | 20 |
| 2 | A5J2-14 | 12 |
| 3 | A2J3-2 | 50 |
| 4 | A2J3-11 | 10 |
| 5 | A5J2-23 | 97 |
| 6 | A5J2-15 | 32 |
| 7 | A5J2-22 | 62 |
| 8 | A5J2-8 | 93 |
| 9 | A5J2-1 | 60 |
| 10 | A5J2-2 | 20 |
| 11 | A5J2-11 | 95 |
| 12 | A5J2-21 | 47 |
| 13 | A5J2-10 | 98 |
| 14 | A5J2-7 | 91 |
| 15 | A5J2-6 | 85 |
| 16 | A5J2-20 | 35 |
| 17 | A5J2-16 | 34 |
| 18 | A2J3-1 | 40 |
| 19 | A2J3-10 | 70 |
| 20 | A5J2-13 | 53 |
| 21 | A5J2-12 | 61 |
| 22 | A5J2-4 | 72 |
| 23 | A5J2-3 | 84 |
| 24 | [blank] | [blank] |
