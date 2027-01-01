# Lost World lamp driver outputs

Sources: manual PDF page 37, A5 LAMP DRIVER SCHEMATIC W-1182-7, #1119-E, checked and approved 2-3-78 (decoder, SCR and connector of each output, and all names of plug J2); page 43, lamp list of the playfield sheet W-1192-3c; page 42, LAMP DRIVER A5 block of the back box wiring sheet W-1187-3. The three agree on every pin, wire and use.

The public column is not printed: public = 16 × decoder + output + 1, with U1 as decoder 0. Output 15 of each decoder is not connected, so 16, 32, 48 and 64 have no lamp. `(none)` marks a pin without a wire number. The names are those of page 43 for J1 and J3 and of page 37 for J2. A wire with a suffix, such as 58-1, is page 43's; page 42 prints 58.

| public | decoder output | SCR | connector | wire | printed function | second branch, N/U |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | U1:0 | A5Q14 | A5J1-18 | 58-1 | 1K |  |
| 2 | U1:1 | A5Q12 | A5J1-19 | 60-1 | 5K |  |
| 3 | U1:2 | A5Q13 | A5J1-17 | 57-1 | 9K |  |
| 4 | U1:3 | A5Q8 | A5J1-23 | 56-1 | SPINNER 1 BOTTOM |  |
| 5 | U1:4 | A5Q9 | A5J1-14 | 54-1 | SPINNER 5 TOP |  |
| 6 | U1:5 | A5Q10 | A5J1-15 | 13 | N/U |  |
| 7 | U1:6 | A5Q11 | A5J1-16 | 12 | SAUCER 1000 |  |
| 8 | U1:7 | A5Q4 | A5J1-28 | 78 | SAUCER 8000 |  |
| 9 | U1:8 | A5Q1 | A5J1-24 | 50 | "F" TARGET |  |
| 10 | U1:9 | A5Q2 | A5J1-25 | 90 | N/U |  |
| 11 | U1:10 | A5Q3 | A5J2-21 | 47 | SHOOT AGAIN | A5J1-26 |
| 12 | U1:11 | A5Q7 | A5J1-27 | 53-1 | RT FEEDER LANE | A5J2-13 |
| 13 | U1:12 | A5Q16 | A5J2-22 | 62 | BALL IN PLAY |  |
| 14 | U1:13 | A5Q5 | A5J2-16 | 34 | N PLAY 1 |  |
| 15 | U1:14 | A5Q6 | A5J2-14 | 12 | PLAYER UP 1 |  |
| 17 | U2:0 | A5Q29 | A5J1-1 | 41 | 2K |  |
| 18 | U2:1 | A5Q27 | A5J1-9 | 52-1 | 6K |  |
| 19 | U2:2 | A5Q28 | A5J1-8 | 51-1 | 10K |  |
| 20 | U2:3 | A5Q35 | A5J1-3 | 45 | SPINNER 2 |  |
| 21 | U2:4 | A5Q34 | A5J1-2 | 43 | N/U |  |
| 22 | U2:5 | A5Q22 | A5J1-10 | 32 | 5X |  |
| 23 | U2:6 | A5Q26 | A5J1-7 | 34 | SAUCER 2000 |  |
| 24 | U2:7 | A5Q25 | A5J1-6 | 25 | SAUCER 10K |  |
| 25 | U2:8 | A5Q24 | A5J1-5 | 48 | "E" TARGET |  |
| 26 | U2:9 | A5Q17 | A5J1-11 | 65-1 | N/U |  |
| 27 | U2:10 | A5Q23 | A5J2-8 | 93 | MATCH | A5J1-4 |
| 28 | U2:11 | A5Q21 | A5J1-12 | 61 | LT FEEDER LANE | A5J2-12 |
| 29 | U2:12 | A5Q15 | A5J2-23 | 97 | HIGH GAME TO DATE |  |
| 30 | U2:13 | A5Q18 | A5J2-20 | 35 | N PLAYER 2 |  |
| 31 | U2:14 | A5Q19 | A5J2-15 | 32 | PLAYER UP 2 |  |
| 33 | U3:0 | A5Q36 | A5J3-26 | 38 | 3K |  |
| 34 | U3:1 | A5Q38 | A5J3-25 | 36 | 7K |  |
| 35 | U3:2 | A5Q44 | A5J3-19 | 67 | 20K |  |
| 36 | U3:3 | A5Q49 | A5J3-17 | 27 | SPINNER 3 |  |
| 37 | U3:4 | A5Q48 | A5J3-16 | 25 | DRAGON'S DEN X BALL |  |
| 38 | U3:5 | A5Q37 | A5J3-23 | 98 | 3X |  |
| 39 | U3:6 | A5Q32 | A5J3-27 | 40-1 | SAUCER 4000 |  |
| 40 | U3:7 | A5Q20 | A5J1-13 | 96 | SAUCER SPEC |  |
| 41 | U3:8 | A5Q42 | A5J3-21 | 30 | "D" TARGET |  |
| 42 | U3:9 | A5Q41 | A5J3-20 | 64 | "B" TARGET |  |
| 43 | U3:10 | A5Q40 | A5J3-22 | 23 | SPSA | A5J2-9 |
| 44 | U3:11 | A5Q39 | A5J3-24 | 72 | RT OUTLANE SPEC | A5J2-4 |
| 45 | U3:12 | A5Q33 | A5J2-11 | 95 | GAME OVER |  |
| 46 | U3:13 | A5Q30 | A5J2-6 | 85 | N PLAYER 3 |  |
| 47 | U3:14 | A5Q31 | A5J2-2 | 20 | PLAYER UP 3 |  |
| 49 | U4:0 | A5Q57 | A5J3-1 | 10 | 4K |  |
| 50 | U4:1 | A5Q50 | A5J3-12 | 21 | 8K |  |
| 51 | U4:2 | A5Q51 | A5J3-15 | 53 | N/U |  |
| 52 | U4:3 | A5Q54 | A5J3-11 | 20 | SPINNER 4 |  |
| 53 | U4:4 | A5Q55 | A5J3-9 | 15 | DRAGON'S DEN 5000 |  |
| 54 | U4:5 | A5Q60 | A5J3-3 | 81 | 2X |  |
| 55 | U4:6 | A5Q59 | A5J3-4 | 14 | SAUCER 6000 |  |
| 56 | U4:7 | A5Q58 | A5J3-2 | 95 | N/U |  |
| 57 | U4:8 | A5Q56 | A5J3-10 | 91 | "C" TARGET |  |
| 58 | U4:9 | A5Q46 | A5J3-18 | 56-2 | "A" TARGET |  |
| 59 | U4:10 | A5Q52 | A5J3-13 | 13 | CREDIT INDICATOR | A5J2-5 |
| 60 | U4:11 | A5Q53 | A5J3-14 | 84 | LT OUTLANE SPEC | A5J2-3 |
| 61 | U4:12 | A5Q47 | A5J2-10 | 98 | TILT |  |
| 62 | U4:13 | A5Q43 | A5J2-7 | 91 | N PLAYER 4 |  |
| 63 | U4:14 | A5Q45 | A5J2-1 | 60 | PLAYER UP 4 |  |

6, 10, 21, 26, 51, 56 are N/U on every branch.

## Complete plugs

### J1

| pin | wire | printed |
| --- | --- | --- |
| 1 | 41 | 2K |
| 2 | 43 | N/U |
| 3 | 45 | SPINNER 2 |
| 4 | 35 | N/U |
| 5 | 48 | "E" TARGET |
| 6 | 25 | SAUCER 10K |
| 7 | 34 | SAUCER 2000 |
| 8 | 51-1 | 10K |
| 9 | 52-1 | 6K |
| 10 | 32 | 5X |
| 11 | 65-1 | N/U |
| 12 | 61 | LT FEEDER LANE |
| 13 | 96 | SAUCER SPEC |
| 14 | 54-1 | SPINNER 5 TOP |
| 15 | 13 | N/U |
| 16 | 12 | SAUCER 1000 |
| 17 | 57-1 | 9K |
| 18 | 58-1 | 1K |
| 19 | 60-1 | 5K |
| 20 | (none) | KEY |
| 21 | (none) | N/U |
| 22 | (none) | N/U |
| 23 | 56-1 | SPINNER 1 BOTTOM |
| 24 | 50 | "F" TARGET |
| 25 | 90 | N/U |
| 26 | 91 | N/U |
| 27 | 53-1 | RT FEEDER LANE |
| 28 | 78 | SAUCER 8000 |

### J2

| pin | wire | printed |
| --- | --- | --- |
| 1 | 60 | PLAYER UP 4 |
| 2 | 20 | PLAYER UP 3 |
| 3 | 84 | N/U |
| 4 | 72 | N/U |
| 5 | (none) | N/U |
| 6 | 85 | N PLAYER 3 |
| 7 | 91 | N PLAYER 4 |
| 8 | 93 | MATCH |
| 9 | (none) | N/U |
| 10 | 98 | TILT |
| 11 | 95 | GAME OVER |
| 12 | 61 | N/U |
| 13 | 53 | N/U |
| 14 | 12 | PLAYER UP 1 |
| 15 | 32 | PLAYER UP 2 |
| 16 | 34 | N PLAY 1 |
| 17 | (none) | N/U |
| 18 | (none) | KEY |
| 19 | (none) | N/U |
| 20 | 35 | N PLAYER 2 |
| 21 | 47 | SHOOT AGAIN |
| 22 | 62 | BALL IN PLAY |
| 23 | 97 | HIGH GAME TO DATE |

### J3

| pin | wire | printed |
| --- | --- | --- |
| 1 | 10 | 4K |
| 2 | 95 | N/U |
| 3 | 81 | 2X |
| 4 | 14 | SAUCER 6000 |
| 5 | (none) | N/U |
| 6 | (none) | N/U |
| 7 | (none) | N/U |
| 8 | (none) | KEY |
| 9 | 15 | DRAGON'S DEN 5000 |
| 10 | 91 | "C" TARGET |
| 11 | 20 | SPINNER 4 |
| 12 | 21 | 8K |
| 13 | 13 | CREDIT INDICATOR |
| 14 | 84 | LT OUTLANE SPEC |
| 15 | 53 | N/U |
| 16 | 25 | DRAGON'S DEN X BALL |
| 17 | 27 | SPINNER 3 |
| 18 | 56-2 | "A" TARGET |
| 19 | 67 | 20K |
| 20 | 64 | "B" TARGET |
| 21 | 30 | "D" TARGET |
| 22 | 23 | SPSA |
| 23 | 98 | 3X |
| 24 | 72 | RT OUTLANE SPEC |
| 25 | 36 | 7K |
| 26 | 38 | 3K |
| 27 | 40-1 | SAUCER 4000 |
| 28 | (none) | N/U |

The switched illumination bus is 5.4 VDC on wire 20: A2J1-7 to the playfield, where the sheet calls it FEATURE LAMP BUS, and A2J3-6 to the back box.

## Lamp sockets of the insert block

Page 42 draws the sockets of the back box in the A1 INSERT block, with the same pins and wires as in the plug list: P. UP 1 to 4, N PLAY 1 to 4, SHOOT AGAIN, GAME OVER, TILT, HIGH GAME, MATCH and BALL IN PLAY. Six more sockets have no name: A5J2-3, -4, -5, -9, -12 and -13. The plug list marks those pins "NOTE 1": "THESE PINS ARE RESERVED FOR FUTURE USE."
