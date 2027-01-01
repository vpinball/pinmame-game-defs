# Six Million Dollar Man lamp driver outputs

Sources: manual PDF pages 53 and 54, A5 lamp driver schematic W-1182-10 revision c (decoder, SCR and connector of each output); pages 49 and 50, plug sheet W-1187-6c, LAMP DRIVER A5 block; page 52, lamp list of the playfield sheet W-1192-6. The plug sheet and the playfield sheet agree on every pin, wire and name.

The public column is not printed: public = 16 × decoder + output + 1, with U1 as decoder 0. Output 15 of each decoder is not connected, so 16, 32, 48 and 64 have no lamp.

| public | decoder output | SCR | connector | wire | printed function | second branch, N/U |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | U1:0 | A5Q14 | A5J1-18 | 58 | 1K BONUS |  |
| 2 | U1:1 | A5Q12 | A5J1-19 | 60 | 5K BONUS |  |
| 3 | U1:2 | A5Q13 | A5J1-17 | 57 | 9K BONUS |  |
| 4 | U1:3 | A5Q8 | A5J1-23 | 56 | #1 L.&R. SPINNER |  |
| 5 | U1:4 | A5Q9 | A5J1-14 | 54 | #5 L.&R. SPINNER |  |
| 6 | U1:5 | A5Q10 | A5J1-15 | 13 | "0" BOTTOM TAR. |  |
| 7 | U1:6 | A5Q11 | A5J1-16 | 12 | "5" LEFT TOP LANE |  |
| 8 | U1:7 | A5Q4 | A5J1-28 | 78 | BIONIC RT. "0" |  |
| 9 | U1:8 | A5Q1 | A5J1-24 | 50 | BIONIC "5" |  |
| 10 | U1:9 | A5Q2 | A5J1-25 | 90 | SAUCER 10K BONUS 5X |  |
| 11 | U1:10 | A5Q3 | A5J1-26 and A5J2-21 | 91 and 47 | S.P.S.A. / SHOOT AGAIN |  |
| 12 | U1:11 | A5Q7 | A5J1-27 | 53 | DROP TARGET SPIN. LITE | A5J2-13 |
| 13 | U1:12 | A5Q16 | A5J2-22 | 62 | BALL IN PLAY |  |
| 14 | U1:13 | A5Q5 | A5J2-16 | 34 | PLAYER UP 1 |  |
| 15 | U1:14 | A5Q6 | A5J2-14 | 12 | PLAYER UP 5 |  |
| 17 | U2:0 | A5Q29 | A5J1-1 | 41 | 2K BONUS |  |
| 18 | U2:1 | A5Q27 | A5J1-9 | 52 | 6K BONUS |  |
| 19 | U2:2 | A5Q28 | A5J1-8 | 51 | 10K BONUS |  |
| 20 | U2:3 | A5Q35 | A5J1-3 | 45 | #2 L.&R. SPINNER |  |
| 21 | U2:4 | A5Q34 | A5J1-2 | 43 | N/U |  |
| 22 | U2:5 | A5Q22 | A5J1-10 | 32 | "0" MIDLE TAR |  |
| 23 | U2:6 | A5Q26 | A5J1-7 | 34 | RT. OUTLANE SPEC. |  |
| 24 | U2:7 | A5Q25 | A5J1-6 | 25 | BIONIC 3RD LT "0" |  |
| 25 | U2:8 | A5Q24 | A5J1-5 | 48 | RT SPINNER 1K W/L |  |
| 26 | U2:9 | A5Q17 | A5J1-11 | 65 | SAUCER 5X BONUS 3X |  |
| 27 | U2:10 | A5Q23 | A5J2-8 | 93 | MATCH | A5J1-4 |
| 28 | U2:11 | A5Q21 | A5J1-12 | 61 | DROP TAR X BALL | A5J2-12 |
| 29 | U2:12 | A5Q15 | A5J2-23 | 97 | HIGH SCORE TO DATE |  |
| 30 | U2:13 | A5Q18 | A5J2-20 | 35 | PLAYER UP 2 |  |
| 31 | U2:14 | A5Q19 | A5J2-15 | 32 | PLAYER UP 6 |  |
| 33 | U3:0 | A5Q36 | A5J3-26 | 38 | 3K BONUS |  |
| 34 | U3:1 | A5Q38 | A5J3-25 | 36 | 7K BONUS |  |
| 35 | U3:2 | A5Q44 | A5J3-19 | 67 | 20K BONUS |  |
| 36 | U3:3 | A5Q49 | A5J3-17 | 27 | #3 L.&R. SPINNER |  |
| 37 | U3:4 | A5Q48 | A5J3-16 | 25 | SAUCER 5K |  |
| 38 | U3:5 | A5Q37 | A5J3-23 | 98 | "0" TOP TARGET |  |
| 39 | U3:6 | A5Q32 | A5J3-27 | 40 | LT. OUTLANE SPEC. |  |
| 40 | U3:7 | A5Q20 | A5J1-13 | 96 | BIONIC 2ND LT. "0" |  |
| 41 | U3:8 | A5Q42 | A5J3-21 | 30 | N/U |  |
| 42 | U3:9 | A5Q41 | A5J3-20 | 64 | SAUCER 3X BONUS 2X |  |
| 43 | U3:10 | A5Q40 | A5J3-22 and A5J2-9 | 23 and (none) | N/U / N/U |  |
| 44 | U3:11 | A5Q39 | A5J3-24 | 82 | DROP TAR. SPEC. | A5J2-4 |
| 45 | U3:12 | A5Q33 | A5J2-11 | 95 | GAME OVER |  |
| 46 | U3:13 | A5Q30 | A5J2-6 | 85 | PLAYER UP 3 |  |
| 47 | U3:14 | A5Q31 | A5J2-2 | 20 | N/U |  |
| 49 | U4:0 | A5Q57 | A5J3-1 | 10 | 4K BONUS |  |
| 50 | U4:1 | A5Q50 | A5J3-12 | 21 | 8K BONUS |  |
| 51 | U4:2 | A5Q51 | A5J3-15 | 53 | SAUCER 3K |  |
| 52 | U4:3 | A5Q54 | A5J3-11 | 20 | #4 L.&R. SPINNER |  |
| 53 | U4:4 | A5Q55 | A5J3-9 | 15 | POST UP (2) |  |
| 54 | U4:5 | A5Q60 | A5J3-3 | 81 | "0" RT. TOP LANE |  |
| 55 | U4:6 | A5Q59 | A5J3-4 | 14 | 50K SPEC. W/L |  |
| 56 | U4:7 | A5Q58 | A5J3-2 | 95 | BIONIC LT. "0" |  |
| 57 | U4:8 | A5Q56 | A5J3-10 | 91 | LT. SPINNER 1K W/L |  |
| 58 | U4:9 | A5Q46 | A5J3-18 | 56 | SAUCER 2X |  |
| 59 | U4:10 | A5Q52 | A5J3-13 | 13 | CREDIT INDICATOR | A5J2-5 |
| 60 | U4:11 | A5Q53 | A5J3-14 and A5J2-3 | 84 and 84 | N/U / N/U |  |
| 61 | U4:12 | A5Q47 | A5J2-10 | 98 | TILT |  |
| 62 | U4:13 | A5Q43 | A5J2-7 | 91 | PLAYER UP 4 |  |
| 63 | U4:14 | A5Q45 | A5J2-1 | 60 | N/U |  |

Output 11 alone has a lamp on both of its branches: S.P.S.A. on the playfield and SHOOT AGAIN in the back box.

Public 21, 41, 43, 47, 60, 63 have no lamp on any branch.

## Complete plugs (W-1187-6c)

### J1

| pin | wire | printed |
| --- | --- | --- |
| 1 | 41 | 2K BONUS |
| 2 | 43 | N/U |
| 3 | 45 | #2 L.&R. SPINNER |
| 4 | 35 | N/U |
| 5 | 48 | RT SPINNER 1K W/L |
| 6 | 25 | BIONIC 3RD LT "0" |
| 7 | 34 | RT. OUTLANE SPEC. |
| 8 | 51 | 10K BONUS |
| 9 | 52 | 6K BONUS |
| 10 | 32 | "0" MIDLE TAR |
| 11 | 65 | SAUCER 5X BONUS 3X |
| 12 | 61 | DROP TAR X BALL |
| 13 | 96 | BIONIC 2ND LT. "0" |
| 14 | 54 | #5 L.&R. SPINNER |
| 15 | 13 | "0" BOTTOM TAR. |
| 16 | 12 | "5" LEFT TOP LANE |
| 17 | 57 | 9K BONUS |
| 18 | 58 | 1K BONUS |
| 19 | 60 | 5K BONUS |
| 20 | (none) | KEY |
| 21 | (none) | N/U |
| 22 | (none) | N/U |
| 23 | 56 | #1 L.&R. SPINNER |
| 24 | 50 | BIONIC "5" |
| 25 | 90 | SAUCER 10K BONUS 5X |
| 26 | 91 | S.P.S.A. |
| 27 | 53 | DROP TARGET SPIN. LITE |
| 28 | 78 | BIONIC RT. "0" |

### J2

| pin | wire | printed |
| --- | --- | --- |
| 1 | 60 | N/U |
| 2 | 20 | N/U |
| 3 | 84 | N/U |
| 4 | 72 | N/U |
| 5 | (none) | N/U |
| 6 | 85 | PLAYER UP 3 |
| 7 | 91 | PLAYER UP 4 |
| 8 | 93 | MATCH |
| 9 | (none) | N/U |
| 10 | 98 | TILT |
| 11 | 95 | GAME OVER |
| 12 | 61 | N/U |
| 13 | 53 | N/U |
| 14 | 12 | PLAYER UP 5 |
| 15 | 32 | PLAYER UP 6 |
| 16 | 34 | PLAYER UP 1 |
| 17 | (none) | [blank] |
| 18 | (none) | KEY |
| 19 | (none) | [blank] |
| 20 | 35 | PLAYER UP 2 |
| 21 | 47 | SHOOT AGAIN |
| 22 | 62 | BALL IN PLAY |
| 23 | 97 | HIGH SCORE TO DATE |

### J3

| pin | wire | printed |
| --- | --- | --- |
| 1 | 10 | 4K BONUS |
| 2 | 95 | BIONIC LT. "0" |
| 3 | 81 | "0" RT. TOP LANE |
| 4 | 14 | 50K SPEC. W/L |
| 5 | (none) | N/U |
| 6 | (none) | N/U |
| 7 | (none) | N/U |
| 8 | (none) | KEY |
| 9 | 15 | POST UP (2) |
| 10 | 91 | LT. SPINNER 1K W/L |
| 11 | 20 | #4 L.&R. SPINNER |
| 12 | 21 | 8K BONUS |
| 13 | 13 | CREDIT INDICATOR |
| 14 | 84 | N/U |
| 15 | 53 | SAUCER 3K |
| 16 | 25 | SAUCER 5K |
| 17 | 27 | #3 L.&R. SPINNER |
| 18 | 56 | SAUCER 2X |
| 19 | 67 | 20K BONUS |
| 20 | 64 | SAUCER 3X BONUS 2X |
| 21 | 30 | N/U |
| 22 | 23 | N/U |
| 23 | 98 | "0" TOP TARGET |
| 24 | 82 | DROP TAR. SPEC. |
| 25 | 36 | 7K BONUS |
| 26 | 38 | 3K BONUS |
| 27 | 40 | LT. OUTLANE SPEC. |
| 28 | (none) | N/U |

The playfield sheet prints pin J3-4 as BIONIC SPEC. W/L where the plug sheet prints 50K SPEC. W/L. The switched illumination bus is 5.4 VDC on wire 20: A2J1-7 to the playfield and A2J3-6 to the back box.

## A1 insert, lamps on the switched bus

| wire | from | printed |
| --- | --- | --- |
| 12 | A5J2-14 | P UP 5 |
| 32 | A5J2-15 | P UP 6 |
| 20 | A5J2-2 | N/U |
| 60 | A5J2-1 | N/U |
| 47 | A5J2-21 | SHOOT AGAIN |
| 95 | A5J2-11 | GAME OVER |
| 98 | A5J2-10 | TILT |
| 34 | A5J2-16 | P UP 1 |
| 35 | A5J2-20 | P UP 2 |
| 85 | A5J2-6 | P UP 3 |
| 91 | A5J2-7 | P UP 4 |
| 97 | A5J2-23 | HIGH SCORE |
| 93 | A5J2-8 | MATCH |
| 62 | A5J2-22 | BALL IN PLAY |
| 84 | A5J2-3 | N/U |
| 72 | A5J2-4 | N/U |
| (none) | A5J2-5 | NOTE 1 |
| (none) | A5J2-9 | NOTE 1 |
| 61 | A5J2-12 | N/U |
| 53 | A5J2-13 | N/U |
