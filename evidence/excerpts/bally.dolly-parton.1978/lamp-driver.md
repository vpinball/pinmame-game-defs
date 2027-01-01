# Dolly Parton lamp driver outputs

Sources: manual PDF page 44, A5 lamp driver schematic W-1182-19 revision c, drawn 6-8-79 (decoder, SCR and connector of each output); page 45, plug-connector sheet W-1187-15c, LAMP DRIVER A5 block; page 42, lamp list of the playfield sheet W-1192-15c. The three agree on every pin and wire.

The public column is not printed: public = 16 × decoder + output + 1, with U1 as decoder 0. Output 15 of each decoder is not connected, so 16, 32, 48 and 64 have no lamp.

| public | decoder output | SCR | connector | wire | printed function | second branch, N/U |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | U1:0 | A5Q14 | A5J1-18 | 58 | "D" TARGET |  |
| 2 | U1:1 | A5Q12 | A5J1-19 | 60 | "Y" TARGET |  |
| 3 | U1:2 | A5Q13 | A5J1-17 | 57 | "T" SAUCER |  |
| 4 | U1:3 | A5Q8 | A5J1-23 | 56 | N/U |  |
| 5 | U1:4 | A5Q9 | A5J1-14 | 54 | 20K DROP TARGET |  |
| 6 | U1:5 | A5Q10 | A5J1-15 | 13 | SPECIAL RIGHT OUTLANE |  |
| 7 | U1:6 | A5Q11 | A5J1-16 | 12 | "D" CENTER |  |
| 8 | U1:7 | A5Q4 | A5J1-28 | 78 | "Y" CENTER |  |
| 9 | U1:8 | A5Q1 | A5J1-24 | 50 | "T" CENTER |  |
| 10 | U1:9 | A5Q2 | A5J1-25 | 90 | N/U |  |
| 11 | U1:10 | A5Q3 | A5J2-21 | 47 | SHOOT AGAIN | A5J1-26 |
| 12 | U1:11 | A5Q7 | A5J1-27 | 53 | 2X BONUS | A5J2-13 |
| 13 | U1:12 | A5Q16 | A5J2-22 | 62 | BALL IN PLAY |  |
| 14 | U1:13 | A5Q5 | A5J2-16 | 34 | N/U |  |
| 15 | U1:14 | A5Q6 | A5J2-14 | 12 | N/U |  |
| 17 | U2:0 | A5Q29 | A5J1-1 | 41 | "O" TARGET |  |
| 18 | U2:1 | A5Q27 | A5J1-9 | 52 | "P" SAUCER |  |
| 19 | U2:2 | A5Q28 | A5J1-8 | 51 | "O" SAUCER |  |
| 20 | U2:3 | A5Q35 | A5J1-3 | 45 | 5K PARTON SAUCER |  |
| 21 | U2:4 | A5Q34 | A5J1-2 | 43 | 22K BONUS |  |
| 22 | U2:5 | A5Q22 | A5J1-10 | 23 | 5K RIGHT FLIP/FEED LANE |  |
| 23 | U2:6 | A5Q26 | A5J1-7 | 34 | DOLLY "O" CENTER |  |
| 24 | U2:7 | A5Q25 | A5J1-6 | 25 | "P" CENTER |  |
| 25 | U2:8 | A5Q24 | A5J1-5 | 48 | PARTON "O" CENTER |  |
| 26 | U2:9 | A5Q17 | A5J1-11 | 65 | N/U |  |
| 27 | U2:10 | A5Q23 | A5J2-8 | 93 | MATCH | A5J1-4 |
| 28 | U2:11 | A5Q21 | A5J1-12 | 61 | 3X BONUS | A5J2-12 |
| 29 | U2:12 | A5Q15 | A5J2-23 | 97 | HIGH SCORE TO DATE |  |
| 30 | U2:13 | A5Q18 | A5J2-20 | 35 | N/U |  |
| 31 | U2:14 | A5Q19 | A5J2-15 | 23 | N/U |  |
| 33 | U3:0 | A5Q36 | A5J3-26 | 38 | FIRST "L" TARGET |  |
| 34 | U3:1 | A5Q38 | A5J3-25 | 36 | "A" SAUCER |  |
| 35 | U3:2 | A5Q44 | A5J3-19 | 67 | "N" SAUCER |  |
| 36 | U3:3 | A5Q49 | A5J3-17 | 27 | 1K DOLLY TARGET |  |
| 37 | U3:4 | A5Q48 | A5J3-16 | 25 | 44K BONUS |  |
| 38 | U3:5 | A5Q37 | A5J3-23 | 98 | 5K LEFT FLIP./FEED LANE |  |
| 39 | U3:6 | A5Q32 | A5J3-27 | 40 | FIRST "L" CENTER |  |
| 40 | U3:7 | A5Q20 | A5J1-13 | 96 | "A" CENTER |  |
| 41 | U3:8 | A5Q42 | A5J3-21 | 30 | "N" CENTER |  |
| 42 | U3:9 | A5Q41 | A5J3-20 | 64 | EXTRA BALL DROP TARGET |  |
| 43 | U3:10 | A5Q40 | A5J3-22 | 23 | S.P.S.A. | A5J2-9 |
| 44 | U3:11 | A5Q39 | A5J3-24 | 72 | 5X BONUS | A5J2-4 |
| 45 | U3:12 | A5Q33 | A5J2-11 | 95 | GAME OVER |  |
| 46 | U3:13 | A5Q30 | A5J2-6 | 85 | N/U |  |
| 47 | U3:14 | A5Q31 | A5J2-2 | 20 | N/U |  |
| 49 | U4:0 | A5Q57 | A5J3-1 | 10 | 2ND "L" TARGET |  |
| 50 | U4:1 | A5Q50 | A5J3-12 | 21 | "R" SAUCER |  |
| 51 | U4:2 | A5Q51 | A5J3-15 | 53 | N/U |  |
| 52 | U4:3 | A5Q54 | A5J3-11 | 20 | SPINNER 1K |  |
| 53 | U4:4 | A5Q55 | A5J3-9 | 15 | SPECIAL DOLLY PARTON |  |
| 54 | U4:5 | A5Q60 | A5J3-3 | 81 | SPECIAL LEFT OUTLANE |  |
| 55 | U4:6 | A5Q59 | A5J3-4 | 14 | 2ND "L" CENTER |  |
| 56 | U4:7 | A5Q58 | A5J3-2 | 95 | "R" CENTER |  |
| 57 | U4:8 | A5Q56 | A5J3-10 | 91 | N/U |  |
| 58 | U4:9 | A5Q46 | A5J3-18 | 56 | SPECIAL DROP TAR. |  |
| 59 | U4:10 | A5Q52 | A5J3-13 | 13 | CREDIT INDICATOR | A5J2-5 |
| 60 | U4:11 | A5Q53 | A5J3-14 and A5J2-3 | 84 and 84 | N/U / N/U |  |
| 61 | U4:12 | A5Q47 | A5J2-10 | 98 | TILT |  |
| 62 | U4:13 | A5Q43 | A5J2-7 | 91 | N/U |  |
| 63 | U4:14 | A5Q45 | A5J2-1 | 60 | N/U |  |

4, 10, 14, 15, 26, 30, 31, 46, 47, 51, 57, 60, 62, 63 are N/U on every branch.

## Complete plugs

### J1

| pin | wire | printed |
| --- | --- | --- |
| 1 | 41 | "O" TARGET |
| 2 | 43 | 22K BONUS |
| 3 | 45 | 5K PARTON SAUCER |
| 4 | 35 | N/U |
| 5 | 48 | PARTON "O" CENTER |
| 6 | 25 | "P" CENTER |
| 7 | 34 | DOLLY "O" CENTER |
| 8 | 51 | "O" SAUCER |
| 9 | 52 | "P" SAUCER |
| 10 | 23 | 5K RIGHT FLIP/FEED LANE |
| 11 | 65 | N/U |
| 12 | 61 | 3X BONUS |
| 13 | 96 | "A" CENTER |
| 14 | 54 | 20K DROP TARGET |
| 15 | 13 | SPECIAL RIGHT OUTLANE |
| 16 | 12 | "D" CENTER |
| 17 | 57 | "T" SAUCER |
| 18 | 58 | "D" TARGET |
| 19 | 60 | "Y" TARGET |
| 20 | (none) | KEY |
| 21 | (none) | N/U |
| 22 | (none) | N/U |
| 23 | 56 | N/U |
| 24 | 50 | "T" CENTER |
| 25 | 90 | N/U |
| 26 | 91 | N/U |
| 27 | 53 | 2X BONUS |
| 28 | 78 | "Y" CENTER |

### J2

| pin | wire | printed |
| --- | --- | --- |
| 1 | 60 | N/U |
| 2 | 20 | N/U |
| 3 | 84 | N/U |
| 4 | 72 | N/U |
| 5 | (none) | N/U |
| 6 | 85 | N/U |
| 7 | 91 | N/U |
| 8 | 93 | MATCH |
| 9 | (none) | N/U |
| 10 | 98 | TILT |
| 11 | 95 | GAME OVER |
| 12 | 61 | N/U |
| 13 | 53 | N/U |
| 14 | 12 | N/U |
| 15 | 23 | N/U |
| 16 | 34 | N/U |
| 17 | (none) | N/U |
| 18 | (none) | KEY |
| 19 | (none) | N/U |
| 20 | 35 | N/U |
| 21 | 47 | SHOOT AGAIN |
| 22 | 62 | BALL IN PLAY |
| 23 | 97 | HIGH SCORE TO DATE |

### J3

| pin | wire | printed |
| --- | --- | --- |
| 1 | 10 | 2ND "L" TARGET |
| 2 | 95 | "R" CENTER |
| 3 | 81 | SPECIAL LEFT OUTLANE |
| 4 | 14 | 2ND "L" CENTER |
| 5 | (none) | N/U |
| 6 | (none) | N/U |
| 7 | (none) | N/U |
| 8 | (none) | KEY |
| 9 | 15 | SPECIAL DOLLY PARTON |
| 10 | 91 | N/U |
| 11 | 20 | SPINNER 1K |
| 12 | 21 | "R" SAUCER |
| 13 | 13 | CREDIT INDICATOR |
| 14 | 84 | N/U |
| 15 | 53 | N/U |
| 16 | 25 | 44K BONUS |
| 17 | 27 | 1K DOLLY TARGET |
| 18 | 56 | SPECIAL DROP TAR. |
| 19 | 67 | "N" SAUCER |
| 20 | 64 | EXTRA BALL DROP TARGET |
| 21 | 30 | "N" CENTER |
| 22 | 23 | S.P.S.A. |
| 23 | 98 | 5K LEFT FLIP./FEED LANE |
| 24 | 72 | 5X BONUS |
| 25 | 36 | "A" SAUCER |
| 26 | 38 | FIRST "L" TARGET |
| 27 | 40 | FIRST "L" CENTER |
| 28 | (none) | N/U |

The switched illumination bus is 5.4 VDC on wire 20: A2J1-7 to the playfield and A2J3-6 to the back box. The playfield sheet prints A5J3-22 as SAME PLAYER S.A.

## Lamp sockets of the insert block

Page 45 also draws twenty lamp sockets in the A1 INSERT block, among them P. UP 1 to 4 (A5J2-14, -15, -2, -1) and N PLAY 1 to 4 (A5J2-16, -20, -6, -7). The plug list beside it prints N/U for these eight pins, and so does the lamp driver schematic of this game.
