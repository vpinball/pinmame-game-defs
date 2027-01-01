# Vector lamp driver outputs

Sources: manual PDF page 47, A5 lamp driver schematic W-1182-38 revision c (decoder, SCR and connector of each output); page 46, back box sheet W-1187-34c, LAMP DRIVER A5 block with the wires. The two agree on every pin. The lamp region of the playfield sheet (page 44) repeats the playfield loads.

The public column is not printed: public = 16 × decoder + output + 1, with U1 as decoder 0. Output 15 of each decoder is not connected, so 16, 32, 48 and 64 have no lamp.

| public | decoder output | SCR | connector | wire | printed function | second branch, N/U |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | U1:0 | A5Q14 | A5J1-18 | 58 | TO AUX. DRIVER J1-3 (INSERT) |  |
| 2 | U1:1 | A5Q12 | A5J1-19 | 60 | 1K BONUS |  |
| 3 | U1:2 | A5Q13 | A5J1-17 | 57 | 5K BONUS |  |
| 4 | U1:3 | A5Q8 | A5J1-23 | 12 | 9K BONUS |  |
| 5 | U1:4 | A5Q9 | A5J1-14 | 54 | N/U |  |
| 6 | U1:5 | A5Q10 | A5J1-15 | 13 | 'E' TARGET |  |
| 7 | U1:6 | A5Q11 | A5J1-16 | 15 | RELEASE ALL BALLS ARROW |  |
| 8 | U1:7 | A5Q4 | A5J1-28 | 78 | RIGHT OUT SPECIAL |  |
| 9 | U1:8 | A5Q1 | A5J1-24 | 50 | 5K RIGHT SIDE |  |
| 10 | U1:9 | A5Q2 | A5J1-25 | 75 | 25K RIGHT SIDE |  |
| 11 | U1:10 | A5Q3 | A5J2-21 | 47 | SHOOT AGAIN | A5J1-26 |
| 12 | U1:11 | A5Q7 | A5J1-27 | 53 | THUMPER BUMPER | A5J2-13 |
| 13 | U1:12 | A5Q16 | A5J2-22 | 62 | BALL IN PLAY |  |
| 14 | U1:13 | A5Q5 | A5J2-16 | 34 | H-Y-P-E RELEASE 1 BALL ARROW |  |
| 15 | U1:14 | A5Q6 | A5J2-14 | 12 | X-Y-Z DROP TAR. 25K |  |
| 17 | U2:0 | A5Q29 | A5J1-1 | 41 | N/U |  |
| 18 | U2:1 | A5Q27 | A5J1-9 | 43 | 2K BONUS |  |
| 19 | U2:2 | A5Q28 | A5J1-8 | 51 | 6K BONUS |  |
| 20 | U2:3 | A5Q35 | A5J1-3 | 45 | 10K BONUS |  |
| 21 | U2:4 | A5Q34 | A5J1-2 | 52 | 'Z' DROP TARGET ARROW |  |
| 22 | U2:5 | A5Q22 | A5J1-10 | 23 | 'P' TARGET |  |
| 23 | U2:6 | A5Q26 | A5J1-7 | 34 | #1 ENERGY IN STORAGE |  |
| 24 | U2:7 | A5Q25 | A5J1-6 | 25 | RIGHT RETURN LANE |  |
| 25 | U2:8 | A5Q24 | A5J1-5 | 48 | 10K RIGHT SIDE |  |
| 26 | U2:9 | A5Q17 | A5J1-11 | 65 | VECTOR SCAN SPEED YOUR FLIP |  |
| 27 | U2:10 | A5Q23 | A5J2-8 | 70 | MATCH | A5J1-4 |
| 28 | U2:11 | A5Q21 | A5J1-12 | 61 | LOWER DROP TAR. RIGHT ARROW | A5J2-12 |
| 29 | U2:12 | A5Q15 | A5J2-23 | 97 | HIGH SCORE TO DATE |  |
| 30 | U2:13 | A5Q18 | A5J2-20 | 98 | 2X BONUS |  |
| 31 | U2:14 | A5Q19 | A5J2-15 | 23 | X-Y-Z DROP TAR. SPECIAL |  |
| 33 | U3:0 | A5Q36 | A5J3-26 | 43 | TO PIN 3 G.I. FLASH DRIVER (INSERT) |  |
| 34 | U3:1 | A5Q38 | A5J3-25 | 36 | 3K BONUS |  |
| 35 | U3:2 | A5Q44 | A5J3-19 | 67 | 7K BONUS |  |
| 36 | U3:3 | A5Q49 | A5J3-17 | 13 | 20K BONUS |  |
| 37 | U3:4 | A5Q48 | A5J3-16 | 25 | 'Y' DROP TARGET ARROW |  |
| 38 | U3:5 | A5Q37 | A5J3-23 | 98 | 'Y' TARGET |  |
| 39 | U3:6 | A5Q32 | A5J3-27 | 40 | #2 ENERGY IN STORAGE |  |
| 40 | U3:7 | A5Q20 | A5J1-13 | 30 | LEFT OUT SPECIAL |  |
| 41 | U3:8 | A5Q42 | A5J3-21 | 64 | 15K RIGHT SIDE |  |
| 42 | U3:9 | A5Q41 | A5J3-20 | 78 | VECTOR SCAN TO DATE FASTEST FLIP |  |
| 43 | U3:10 | A5Q40 | A5J3-22 | 23 | SAME PLAYER SHOOT AGAIN | A5J2-9 |
| 44 | U3:11 | A5Q39 | A5J3-24 | 72 | LOWER DROP TAR. MIDDLE ARROW | A5J2-4 |
| 45 | U3:12 | A5Q33 | A5J2-11 | 95 | GAME OVER |  |
| 46 | U3:13 | A5Q30 | A5J2-6 | 85 | 3X BONUS |  |
| 47 | U3:14 | A5Q31 | A5J2-2 | 67 | X-Y-Z DROP TAR. SPOTS MULT. |  |
| 49 | U4:0 | A5Q57 | A5J3-1 | 10 | TO PIN 3 G.I. FLASH DRIVER (PANEL) |  |
| 50 | U4:1 | A5Q50 | A5J3-12 | 21 | 4K BONUS |  |
| 51 | U4:2 | A5Q51 | A5J3-15 | 53 | 8K BONUS |  |
| 52 | U4:3 | A5Q54 | A5J3-11 | 20 | BONUS SPECIAL |  |
| 53 | U4:4 | A5Q55 | A5J3-9 | 15 | 'X' DROP TARGET ARROW |  |
| 54 | U4:5 | A5Q60 | A5J3-3 | 81 | 'H' TARGET |  |
| 55 | U4:6 | A5Q59 | A5J3-4 | 14 | #3 ENERGY IN STORAGE |  |
| 56 | U4:7 | A5Q58 | A5J3-2 | 95 | LEFT RETURN LANE |  |
| 57 | U4:8 | A5Q56 | A5J3-10 | 91 | 20K RIGHT SIDE |  |
| 58 | U4:9 | A5Q46 | A5J3-18 | 56 | VECTOR SCAN BONUS SCORE, BONUS SCORE |  |
| 59 | U4:10 | A5Q52 | A5J3-13 | 35 | CREDIT INDICATOR | A5J2-5 |
| 60 | U4:11 | A5Q53 | A5J3-14 | 84 | LOWER DROP TAR. LEFT ARROW | A5J2-3 |
| 61 | U4:12 | A5Q47 | A5J2-10 | 35 | TILT |  |
| 62 | U4:13 | A5Q43 | A5J2-7 | 91 | 5X BONUS |  |
| 63 | U4:14 | A5Q45 | A5J2-1 | 60 | TO PIN 2 SOL. EXPANDER |  |

Four outputs drive no insert themselves:

- 1 (wire 58) feeds pin 3 of the lamp flasher in the back box, whose triac switches the centre ring.
- 33 (wire 43) feeds pin 3 of the G.I. flasher in the back box, whose triac switches the lower panel's lighting.
- 49 (wire 10) feeds pin 3 of the lamp flasher under the playfield, whose triac switches the top panel's lighting.
- 63 (wire 60) feeds the solenoid expander.

Each of the four has a small bulb beside its board as the load of the lamp driver. Outputs 5 and 17 are N/U.

The schematic's outputs for A5J2-5 and A5J2-3, the second branches of 59 and 60, end in N/U. A1J2, table A of page 46, lists A5J2-2 twice, at pin 10 with wire 20 and at pin 21 with wire 67.
