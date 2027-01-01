# Space Invaders lamp driver outputs

Sources: the English manual with schematics on yellow pages, PDF page 49, A5 LAMP DRIVER SCHEMATIC W-1182-23c, drawn 2-1-80 (decoder, SCR and connector of each output); page 48, LAMP DRIVER A5 block of the plug connector sheet W-1187-19c (names and wires); page 44, lamp list of the playfield sheet W-1192-19c. The sheets agree on every pin, wire and use.

The public column is not printed: public = 16 × decoder + output + 1, with U1 as decoder 0. Output 15 of each decoder is not connected, so 16, 32, 48 and 64 have no lamp. `(none)` marks a pin without a wire number. The names are those of page 48.

| public | decoder output | SCR | connector | wire | printed function | second branch, N/U |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | U1:0 | A5Q14 | A5J1-18 | 58 | 1K BONUS |  |
| 2 | U1:1 | A5Q12 | A5J1-19 | 60 | 5K BONUS |  |
| 3 | U1:2 | A5Q13 | A5J1-17 | 57 | 9K BONUS |  |
| 4 | U1:3 | A5Q8 | A5J1-23 | 56 | 2X HOOP |  |
| 5 | U1:4 | A5Q9 | A5J1-14 | 54 | 20K (1-5) |  |
| 6 | U1:5 | A5Q10 | A5J1-15 | 13 | 25K HOOP |  |
| 7 | U1:6 | A5Q11 | A5J1-16 | 12 | No.1 TARGET (FROM LEFT) |  |
| 8 | U1:7 | A5Q4 | A5J1-28 | 78 | No.5 HOOP TARGET |  |
| 9 | U1:8 | A5Q1 | A5J1-24 | 50 | 10K CLONE CHAMBER |  |
| 10 | U1:9 | A5Q2 | A5J1-25 | 90 | 50K CLONE CHAMBER |  |
| 11 | U1:10 | A5Q3 | A5J2-21 | 47 | SHOOT AGAIN | A5J1-26 |
| 12 | U1:11 | A5Q7 | A5J1-27 | 53 | 5K HOOP | A5J2-13 |
| 13 | U1:12 | A5Q16 | A5J2-22 | 62 | BALL IN PLAY |  |
| 14 | U1:13 | A5Q5 | A5J2-16 | 34 | 10K DROP TARGET |  |
| 15 | U1:14 | A5Q6 | A5J2-14 | 12 | SPECIAL DROP TAR. |  |
| 17 | U2:0 | A5Q29 | A5J1-1 | 41 | 2K BONUS |  |
| 18 | U2:1 | A5Q27 | A5J1-9 | 52 | 6K BONUS |  |
| 19 | U2:2 | A5Q28 | A5J1-8 | 51 | 10K BONUS |  |
| 20 | U2:3 | A5Q35 | A5J1-3 | 45 | 3X HOOP, 2X BONUS |  |
| 21 | U2:4 | A5Q34 | A5J1-2 | 43 | 40K (1-5) |  |
| 22 | U2:5 | A5Q22 | A5J1-10 | 23 | TOP LEFT ROLLOVER |  |
| 23 | U2:6 | A5Q26 | A5J1-7 | 34 | No.2 TARGET |  |
| 24 | U2:7 | A5Q25 | A5J1-6 | 25 | BONUS INC. 50,000 ARROW |  |
| 25 | U2:8 | A5Q24 | A5J1-5 | 48 | 20K CLONE CHAMBER |  |
| 26 | U2:9 | A5Q17 | A5J1-11 | 65 | TARGET INC. 50,000 ARROW |  |
| 27 | U2:10 | A5Q23 | A5J2-8 | 93 | MATCH | A5J1-4 |
| 28 | U2:11 | A5Q21 | A5J1-12 | 61 | SPECIAL RIGHT HOOP | A5J2-12 |
| 29 | U2:12 | A5Q15 | A5J2-23 | 97 | HIGH SCORE TO DATE |  |
| 30 | U2:13 | A5Q18 | A5J2-20 | 35 | 15K DROP TARGET |  |
| 31 | U2:14 | A5Q19 | A5J2-15 | 23 | N/U |  |
| 33 | U3:0 | A5Q36 | A5J3-26 | 38 | 3K BONUS |  |
| 34 | U3:1 | A5Q38 | A5J3-25 | 36 | 7K BONUS |  |
| 35 | U3:2 | A5Q44 | A5J3-19 | 67 | 20K BONUS |  |
| 36 | U3:3 | A5Q49 | A5J3-17 | 27 | 4X HOOP, 3X BONUS |  |
| 37 | U3:4 | A5Q48 | A5J3-16 | 25 | 60K (1-5) |  |
| 38 | U3:5 | A5Q37 | A5J3-23 | 98 | TOP CENTER R.O. |  |
| 39 | U3:6 | A5Q32 | A5J3-27 | 40 | No.3 TARGET |  |
| 40 | U3:7 | A5Q20 | A5J1-13 | 96 | RIGHT SMALL FLIP FEED LANE |  |
| 41 | U3:8 | A5Q42 | A5J3-21 | 30 | 30K CLONE CHAMBER |  |
| 42 | U3:9 | A5Q41 | A5J3-20 | 64 | No.5 TARGET ARROW |  |
| 43 | U3:10 | A5Q40 | A5J3-22 | 23 | SAME PLAYER S.A. | A5J2-9 |
| 44 | U3:11 | A5Q39 | A5J3-24 | 72 | SPECIAL LEFT HOOP | A5J2-4 |
| 45 | U3:12 | A5Q33 | A5J2-11 | 95 | GAME OVER |  |
| 46 | U3:13 | A5Q30 | A5J2-6 | 85 | 20K DROP TARGET |  |
| 47 | U3:14 | A5Q31 | A5J2-2 | 20 | RIGHT E.B. LANE |  |
| 49 | U4:0 | A5Q57 | A5J3-1 | 10 | 4K BONUS |  |
| 50 | U4:1 | A5Q50 | A5J3-12 | 21 | 8K BONUS |  |
| 51 | U4:2 | A5Q51 | A5J3-15 | 53 | 5X BONUS |  |
| 52 | U4:3 | A5Q54 | A5J3-11 | 20 | 5X HOOP, 4X BONUS |  |
| 53 | U4:4 | A5Q55 | A5J3-9 | 15 | SPECIAL (1-5) |  |
| 54 | U4:5 | A5Q60 | A5J3-3 | 81 | TOP RIGHT R.O. |  |
| 55 | U4:6 | A5Q59 | A5J3-4 | 14 | No.4 TARGET |  |
| 56 | U4:7 | A5Q58 | A5J3-2 | 95 | LEFT SMALL FLIP FEED LANE |  |
| 57 | U4:8 | A5Q56 | A5J3-10 | 91 | 40K CLONE CHAMBER |  |
| 58 | U4:9 | A5Q46 | A5J3-18 | 56 | TOP CLONE CHAMBER |  |
| 59 | U4:10 | A5Q52 | A5J3-13 | 13 | CREDIT INDICATOR | A5J2-5 |
| 60 | U4:11 | A5Q53 | A5J3-14 | 84 | SPINNER 1000 | A5J2-3 |
| 61 | U4:12 | A5Q47 | A5J2-10 | 98 | TILT |  |
| 62 | U4:13 | A5Q43 | A5J2-7 | 91 | 25K DROP TARGET |  |
| 63 | U4:14 | A5Q45 | A5J2-1 | 60 | LEFT E.B. LANE |  |

31 is N/U on its only branch.

Page 44 spells four names more fully: BONUS INCREASE 50,000 ARROW (A5J1-6), TARGET INCREASE 50,000 ARROW (A5J1-11), LEFT X-BALL LANE (A5J2-1) and RIGHT X-BALL LANE (A5J2-2).

## Complete plugs

### J1

| pin | wire | printed |
| --- | --- | --- |
| 1 | 41 | 2K BONUS |
| 2 | 43 | 40K (1-5) |
| 3 | 45 | 3X HOOP, 2X BONUS |
| 4 | 35 | N/U |
| 5 | 48 | 20K CLONE CHAMBER |
| 6 | 25 | BONUS INC. 50,000 ARROW |
| 7 | 34 | No.2 TARGET |
| 8 | 51 | 10K BONUS |
| 9 | 52 | 6K BONUS |
| 10 | 23 | TOP LEFT ROLLOVER |
| 11 | 65 | TARGET INC. 50,000 ARROW |
| 12 | 61 | SPECIAL RIGHT HOOP |
| 13 | 96 | RIGHT SMALL FLIP FEED LANE |
| 14 | 54 | 20K (1-5) |
| 15 | 13 | 25K HOOP |
| 16 | 12 | No.1 TARGET (FROM LEFT) |
| 17 | 57 | 9K BONUS |
| 18 | 58 | 1K BONUS |
| 19 | 60 | 5K BONUS |
| 20 | (none) | KEY |
| 21 | (none) | N/U |
| 22 | (none) | N/U |
| 23 | 56 | 2X HOOP |
| 24 | 50 | 10K CLONE CHAMBER |
| 25 | 90 | 50K CLONE CHAMBER |
| 26 | 91 | N/U |
| 27 | 53 | 5K HOOP |
| 28 | 78 | No.5 HOOP TARGET |

### J2

| pin | wire | printed |
| --- | --- | --- |
| 1 | 60 | LEFT E.B. LANE |
| 2 | 20 | RIGHT E.B. LANE |
| 3 | 84 | N/U |
| 4 | 72 | N/U |
| 5 | (none) | N/U |
| 6 | 85 | 20K DROP TARGET |
| 7 | 91 | 25K DROP TARGET |
| 8 | 93 | MATCH |
| 9 | (none) | N/U |
| 10 | 98 | TILT |
| 11 | 95 | GAME OVER |
| 12 | 61 | N/U |
| 13 | 53 | N/U |
| 14 | 12 | SPECIAL DROP TAR. |
| 15 | 23 | N/U |
| 16 | 34 | 10K DROP TARGET |
| 17 | (none) | N/U |
| 18 | (none) | KEY |
| 19 | (none) | N/U |
| 20 | 35 | 15K DROP TARGET |
| 21 | 47 | SHOOT AGAIN |
| 22 | 62 | BALL IN PLAY |
| 23 | 97 | HIGH SCORE TO DATE |

### J3

| pin | wire | printed |
| --- | --- | --- |
| 1 | 10 | 4K BONUS |
| 2 | 95 | LEFT SMALL FLIP FEED LANE |
| 3 | 81 | TOP RIGHT R.O. |
| 4 | 14 | No.4 TARGET |
| 5 | (none) | N/U |
| 6 | (none) | N/U |
| 7 | (none) | N/U |
| 8 | (none) | KEY |
| 9 | 15 | SPECIAL (1-5) |
| 10 | 91 | 40K CLONE CHAMBER |
| 11 | 20 | 5X HOOP, 4X BONUS |
| 12 | 21 | 8K BONUS |
| 13 | 13 | CREDIT INDICATOR |
| 14 | 84 | SPINNER 1000 |
| 15 | 53 | 5X BONUS |
| 16 | 25 | 60K (1-5) |
| 17 | 27 | 4X HOOP, 3X BONUS |
| 18 | 56 | TOP CLONE CHAMBER |
| 19 | 67 | 20K BONUS |
| 20 | 64 | No.5 TARGET ARROW |
| 21 | 30 | 30K CLONE CHAMBER |
| 22 | 23 | SAME PLAYER S.A. |
| 23 | 98 | TOP CENTER R.O. |
| 24 | 72 | SPECIAL LEFT HOOP |
| 25 | 36 | 7K BONUS |
| 26 | 38 | 3K BONUS |
| 27 | 40 | No.3 TARGET |
| 28 | (none) | N/U |

The switched illumination bus is 5.4 VDC on wire 20: A2J1-7 to the playfield, where page 44 calls it FEATURE LAMP BUS, and A2J3-6 to the back box.

## Table "B", PANEL TO BACK CAB. PLUG

Seven outputs of plug J2, whose other lamps are in the back box, go down to the playfield through this plug:

| FROM | TO | WIRE |
| --- | --- | --- |
| A5J2-14 | 1 | 12 |
| A5J2-2 | 2 | 20 |
| A5J2-16 | 3 | 34 |
| A5J2-20 | 4 | 35 |
| A5J2-1 | 5 | 60 |
| A5J2-6 | 6 | 85 |
| A5J2-7 | 7 | 91 |
| A2J3-6 | 8 | 20 |

## Lamp sockets of the insert block

The A1 INSERT block of page 48 draws twenty sockets, one for each pin of A5J2 but 17 to 19. Only six have a name: SHOOT AGAIN, GAME OVER, TILT, HIGH SCORE, MATCH and BALL IN PLAY. The other pins are the seven of table "B" and the pins printed N/U, 5 and 9 with "NOTE 1": "THESE PINS ARE RESERVED FOR FUTURE USE."
