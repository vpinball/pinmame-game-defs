# Mr. & Mrs. Pac-Man lamp driver outputs

Sources: schematics PDF half-sheets 17 and 18, the lamp driver A5 schematic W-1182 revision g (decoder, SCR and connector of each output); 5 and 6, the LAMP DRIVER A5 block of the back box sheet W-1187-37c with the wires; 3 and 4, the lamp region of the playfield sheet W-1192-37c with the loads.

The public column is not printed: public = 16 × decoder + output + 1, with U1 as decoder 0. Output 15 of each decoder is not connected, so 16, 32, 48 and 64 have no lamp.

| public | decoder output | SCR | connector | wire | wire on the back box sheet | printed function | second branch, N/U |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | U1:0 | A5Q14 | A5J1-18 | 58 | the same | #4 YELLOW PAC MAZE |  |
| 2 | U1:1 | A5Q12 | A5J1-19 | 60 | the same | #8 YELLOW PAC MAZE |  |
| 3 | U1:2 | A5Q13 | A5J1-17 | 57 | the same | #12 YELLOW PAC MAZE |  |
| 4 | U1:3 | A5Q8 | A5J1-23 | 12 | the same | #16 YELLOW PAC MAZE |  |
| 5 | U1:4 | A5Q9 | A5J1-14 | 67 | the same | #20 YELLOW PAC MAZE |  |
| 6 | U1:5 | A5Q10 | A5J1-15 | 13 | 18 | #24 YELLOW PAC MAZE |  |
| 7 | U1:6 | A5Q11 | A5J1-16 | 15 | 90 | 3 DROP TARGET 20K |  |
| 8 | U1:7 | A5Q4 | A5J1-28 | 78 | the same | PAC MAN MAZE AGGRESSIVE |  |
| 9 | U1:8 | A5Q1 | A5J1-24 | 50 | the same | LEFT & RIGHT LANE 10K ARROW |  |
| 10 | U1:9 | A5Q2 | A5J1-25 | 75 | the same | LEFT & RIGHT LANE X BALL |  |
| 11 | U1:10 | A5Q3 | A5J2-21 | 47 | the same | SHOOT AGAIN | J1-26 |
| 12 | U1:11 | A5Q7 | A5J1-27 | 53 | the same | "UP" DIRECTION ARROW | J2-13 |
| 13 | U1:12 | A5Q16 | A5J2-22 | 62 | the same | BALL IN PLAY |  |
| 14 | U1:13 | A5Q5 | A5J2-16 | 34 | the same | #1 PAC-MAN |  |
| 15 | U1:14 | A5Q6 | A5J2-14 | 12 | the same | #5 PAC-MAN |  |
| 17 | U2:0 | A5Q29 | A5J1-1 | 41 | 4 | #3 YELLOW PAC MAZE |  |
| 18 | U2:1 | A5Q27 | A5J1-9 | 43 | the same | #7 YELLOW PAC MAZE |  |
| 19 | U2:2 | A5Q28 | A5J1-8 | 51 | the same | #11 YELLOW PAC MAZE |  |
| 20 | U2:3 | A5Q35 | A5J1-3 | 45 | the same | #15 YELLOW PAC MAZE |  |
| 21 | U2:4 | A5Q34 | A5J1-2 | 52 | the same | #19 YELLOW PAC MAZE |  |
| 22 | U2:5 | A5Q22 | A5J1-10 | 23 | the same | #23 YELLOW PAC MAZE |  |
| 23 | U2:6 | A5Q26 | A5J1-7 | 34 | the same | 3 DROP TARGET 30K |  |
| 24 | U2:7 | A5Q25 | A5J1-6 | 25 | the same | "P" LEFT DROP TARGET |  |
| 25 | U2:8 | A5Q24 | A5J1-5 | 48 | the same | LEFT & RIGHT LANE 20K ARROW |  |
| 26 | U2:9 | A5Q17 | A5J1-11 | 65 | the same | RIGHT SAUCER 10 MOVES ARROW |  |
| 27 | U2:10 | A5Q23 | A5J2-8 | 70 | the same | MATCH | J1-4 |
| 28 | U2:11 | A5Q21 | A5J1-12 | 61 | the same | (RIGHT) DIRECTION ARROW | J2-12 |
| 29 | U2:12 | A5Q15 | A5J2-23 | 97 | the same | HIGH SCORE TO DATE |  |
| 30 | U2:13 | A5Q18 | A5J2-20 | 98 | the same | #2 PAC-MAN |  |
| 31 | U2:14 | A5Q19 | A5J2-15 | 23 | the same | "M" RIGHT DROP TARGET |  |
| 33 | U3:0 | A5Q36 | A5J3-26 | 38 | the same | #2 YELLOW PAC MAZE |  |
| 34 | U3:1 | A5Q38 | A5J3-25 | 36 | the same | #6 YELLOW PAC MAZE |  |
| 35 | U3:2 | A5Q44 | A5J3-19 | 67 | the same | #10 YELLOW PAC MAZE |  |
| 36 | U3:3 | A5Q49 | A5J3-17 | 13 | the same | #14 YELLOW PAC MAZE |  |
| 37 | U3:4 | A5Q48 | A5J3-16 | 25 | the same | #18 YELLOW PAC MAZE |  |
| 38 | U3:5 | A5Q37 | A5J3-23 | 98 | the same | #22 YELLOW PAC MAZE |  |
| 39 | U3:6 | A5Q32 | A5J3-27 | 40 | the same | 3 DROP TARGET PAC-MAN |  |
| 40 | U3:7 | A5Q20 | A5J1-13 | 30 | 96 | "A" LEFT DROP TARGET |  |
| 41 | U3:8 | A5Q42 | A5J3-21 | 64 | the same | LEFT & RIGHT LANE 30K ARROW |  |
| 42 | U3:9 | A5Q41 | A5J3-20 | 78 | the same | LEFT & RIGHT SAUCER MAZE ARROW |  |
| 43 | U3:10 | A5Q40 | A5J3-22 | 23 | the same | SAME PLAYER SHOOT AGAIN | J2-9 |
| 44 | U3:11 | A5Q39 | A5J3-24 | 72 | the same | "DOWN" DIRECTION ARROW | J2-4 |
| 45 | U3:12 | A5Q33 | A5J2-11 | 95 | the same | GAME OVER |  |
| 46 | U3:13 | A5Q30 | A5J2-6 | 85 | the same | #3 PAC-MAN |  |
| 47 | U3:14 | A5Q31 | A5J2-2 | 20 | the same | "A" RIGHT DROP TARGET |  |
| 49 | U4:0 | A5Q57 | A5J3-1 | 10 | the same | #1 YELLOW PAC MAZE |  |
| 50 | U4:1 | A5Q50 | A5J3-12 | 31 | 21 | #5 YELLOW PAC MAZE |  |
| 51 | U4:2 | A5Q51 | A5J3-15 | 53 | the same | #9 YELLOW PAC MAZE |  |
| 52 | U4:3 | A5Q54 | A5J3-11 | 20 | the same | #13 YELLOW PAC MAZE |  |
| 53 | U4:4 | A5Q55 | A5J3-9 | 15 | the same | #17 YELLOW PAC MAZE |  |
| 54 | U4:5 | A5Q60 | A5J3-3 | 81 | the same | #21 YELLOW PAC MAZE |  |
| 55 | U4:6 | A5Q59 | A5J3-4 | 14 | the same | #21 YELLOW PAC MAZE |  |
| 56 | U4:7 | A5Q58 | A5J3-2 | 95 | the same | "C" LEFT DROP TARGET |  |
| 57 | U4:8 | A5Q56 | A5J3-10 | 91 | the same | LEFT & RIGHT LANE 40K ARROW |  |
| 58 | U4:9 | A5Q46 | A5J3-18 | 56 | the same | LEFT GATE ARROW |  |
| 59 | U4:10 | A5Q52 | A5J3-13 | 35 | the same | CREDIT INDICATOR | J2-5 |
| 60 | U4:11 | A5Q53 | A5J3-14 | 84 | the same | "LEFT" DIRECTION ARROW | J2-3 |
| 61 | U4:12 | A5Q47 | A5J2-10 | 35 | the same | TILT |  |
| 62 | U4:13 | A5Q43 | A5J2-7 | 91 | the same | #4 PAC-MAN |  |
| 63 | U4:14 | A5Q45 | A5J2-1 | 60 | the same | "N" RIGHT DROP TARGET |  |

The wire column is the playfield sheet's for the playfield loads. The two sheets disagree on five wires and agree on every pin.

The schematic prints "#21" twice: at 54 and at 55. The playfield sheet and the back box sheet name 55 (A5J3-4) #25. The ROM lights 55 for the last space of the maze.

The numbers of the maze lamps count its 25 spaces from the rear left to the front right, row by row ([maze](maze.md)).
