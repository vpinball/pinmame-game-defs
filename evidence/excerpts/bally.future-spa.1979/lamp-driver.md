# Future Spa lamp driver outputs

Sources: manual PDF pages 25 and 26, A5 lamp driver schematic W-1182-20 revision c (decoder, SCR and connector of each output); page 33, plug-connector sheet W-1187-16c, LAMP DRIVER A5 block; pages 19 and 20, lamp list of the playfield sheet W-1192-16c. The three agree on every pin and wire. The plug sheet prints FIRT for FIRST at J1-19.

The public column is not printed: public = 16 × decoder + output + 1, with U1 as decoder 0. Output 15 of each decoder is not connected, so 16, 32, 48 and 64 have no lamp.

| public | decoder output | SCR | connector | wire | printed function | second branch, N/U |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | U1:0 | A5Q14 | A5J1-18 | 58 | CENTER TARGET "S" |  |
| 2 | U1:1 | A5Q12 | A5J1-19 | 60 | FIRT "U" ROLLOVER |  |
| 3 | U1:2 | A5Q13 | A5J1-17 | 57 | "E" ROLLOVER |  |
| 4 | U1:3 | A5Q8 | A5J1-23 | 56 | LOWER "S" |  |
| 5 | U1:4 | A5Q9 | A5J1-14 | 54 | LOWER FIRST "U" |  |
| 6 | U1:5 | A5Q10 | A5J1-15 | 13 | LOWER "E" |  |
| 7 | U1:6 | A5Q11 | A5J1-16 | 12 | KICKBACK 3K |  |
| 8 | U1:7 | A5Q4 | A5J1-28 | 78 | SAUCER 3K |  |
| 9 | U1:8 | A5Q1 | A5J1-24 | 50 | "R" ROLLOVER ARROW |  |
| 10 | U1:9 | A5Q2 | A5J1-25 | 90 | DROP TARGET 20K |  |
| 11 | U1:10 | A5Q3 | A5J2-21 | 47 | SHOOT AGAIN | A5J1-26 |
| 12 | U1:11 | A5Q7 | A5J1-27 | 53 | 2X BONUS | A5J2-13 |
| 13 | U1:12 | A5Q16 | A5J2-22 | 62 | BALL IN PLAY |  |
| 14 | U1:13 | A5Q5 | A5J2-16 | 34 | 2K ROLLOVER BUTTON |  |
| 15 | U1:14 | A5Q6 | A5J2-14 | 12 | 10K ROLLOVER BUTTON |  |
| 17 | U2:0 | A5Q29 | A5J1-1 | 41 | CENTER TARGET "P" |  |
| 18 | U2:1 | A5Q27 | A5J1-9 | 52 | "T" ROLLOVER |  |
| 19 | U2:2 | A5Q28 | A5J1-8 | 51 | 18K BONUS |  |
| 20 | U2:3 | A5Q35 | A5J1-3 | 45 | LOWER "P" |  |
| 21 | U2:4 | A5Q34 | A5J1-2 | 43 | LOWER "T" |  |
| 22 | U2:5 | A5Q22 | A5J1-10 | 23 | RIGHT SPINNER |  |
| 23 | U2:6 | A5Q26 | A5J1-7 | 34 | KICKBACK 5K |  |
| 24 | U2:7 | A5Q25 | A5J1-6 | 25 | SAUCER 6K |  |
| 25 | U2:8 | A5Q24 | A5J1-5 | 48 | 2ND "U" ROLLOVER ARROW |  |
| 26 | U2:9 | A5Q17 | A5J1-11 | 65 | DROP TARGET E. B. |  |
| 27 | U2:10 | A5Q23 | A5J2-8 | 93 | MATCH | A5J1-4 |
| 28 | U2:11 | A5Q21 | A5J1-12 | 61 | 4X BONUS | A5J2-12 |
| 29 | U2:12 | A5Q15 | A5J2-23 | 97 | HIGH SCORE TO DATE |  |
| 30 | U2:13 | A5Q18 | A5J2-20 | 35 | 4K ROLLOVER BUTTON |  |
| 31 | U2:14 | A5Q19 | A5J2-15 | 23 | N/U |  |
| 33 | U3:0 | A5Q36 | A5J3-26 | 38 | CENTER TARGET "A" |  |
| 34 | U3:1 | A5Q38 | A5J3-25 | 36 | 2ND "U" ROLLOVER |  |
| 35 | U3:2 | A5Q44 | A5J3-19 | 67 | 36K BONUS |  |
| 36 | U3:3 | A5Q49 | A5J3-17 | 27 | LOWER "A" |  |
| 37 | U3:4 | A5Q48 | A5J3-16 | 25 | LOWER 2ND "U" |  |
| 38 | U3:5 | A5Q37 | A5J3-23 | 98 | LEFT SPINNER |  |
| 39 | U3:6 | A5Q32 | A5J3-27 | 40 | KICKBACK 7K |  |
| 40 | U3:7 | A5Q20 | A5J1-13 | 96 | SAUCER 9K |  |
| 41 | U3:8 | A5Q42 | A5J3-21 | 30 | "T" ROLLOVER ARROW |  |
| 42 | U3:9 | A5Q41 | A5J3-20 | 64 | DROP TARGET SPECIAL |  |
| 43 | U3:10 | A5Q40 | A5J3-22 | 23 | SAME PLAYER S.A. | A5J2-9 |
| 44 | U3:11 | A5Q39 | A5J3-24 | 72 | 6X BONUS | A5J2-4 |
| 45 | U3:12 | A5Q33 | A5J2-11 | 95 | GAME OVER |  |
| 46 | U3:13 | A5Q30 | A5J2-6 | 85 | 6K ROLLOVER BUTTON |  |
| 47 | U3:14 | A5Q31 | A5J2-2 | 20 | N/U |  |
| 49 | U4:0 | A5Q57 | A5J3-1 | 10 | "F" ROLLOVER |  |
| 50 | U4:1 | A5Q50 | A5J3-12 | 21 | "R" ROLLOVER |  |
| 51 | U4:2 | A5Q51 | A5J3-15 | 53 | SPA SPECIAL |  |
| 52 | U4:3 | A5Q54 | A5J3-11 | 20 | LOWER "F" |  |
| 53 | U4:4 | A5Q55 | A5J3-9 | 15 | LOWER "R" |  |
| 54 | U4:5 | A5Q60 | A5J3-3 | 81 | BOTTOM GATE OPEN ARROW |  |
| 55 | U4:6 | A5Q59 | A5J3-4 | 14 | KICKBACK 9K |  |
| 56 | U4:7 | A5Q58 | A5J3-2 | 95 | BOTTOM LEFT T.B. |  |
| 57 | U4:8 | A5Q56 | A5J3-10 | 91 | FIRST "U" ROLLOVER ARROW |  |
| 58 | U4:9 | A5Q46 | A5J3-18 | 56 | S-P-A 5K |  |
| 59 | U4:10 | A5Q52 | A5J3-13 | 13 | CREDIT INDICATOR | A5J2-5 |
| 60 | U4:11 | A5Q53 | A5J3-14 | 84 | KICKBACK SPOTS LETTER | A5J2-3 |
| 61 | U4:12 | A5Q47 | A5J2-10 | 98 | TILT |  |
| 62 | U4:13 | A5Q43 | A5J2-7 | 91 | 8K ROLLOVER BUTTON |  |
| 63 | U4:14 | A5Q45 | A5J2-1 | 60 | DROP TARGET SPOTS LETTER |  |

31 and 47 are N/U on every branch.

The six lamps on J2 pins 1, 6, 7, 14, 16 and 20 belong to the playfield, not to the back glass. They leave the back box through a plug of their own, which the plug sheet draws as TABLE "B", PANEL TO BACK CAB. PLUG:

| pin | to | wire |
| --- | --- | --- |
| 1 | A5J2-14 | 12 |
| 2 | A5J2-16 | 34 |
| 3 | A5J2-20 | 35 |
| 4 | A5J2-1 | 60 |
| 5 | A5J2-6 | 85 |
| 6 | A5J2-7 | 91 |
| 7 | [blank] | [blank] |

## Complete plugs

### J1

| pin | wire | printed |
| --- | --- | --- |
| 1 | 41 | CENTER TARGET "P" |
| 2 | 43 | LOWER "T" |
| 3 | 45 | LOWER "P" |
| 4 | 35 | N/U |
| 5 | 48 | 2ND "U" ROLLOVER ARROW |
| 6 | 25 | SAUCER 6K |
| 7 | 34 | KICKBACK 5K |
| 8 | 51 | 18K BONUS |
| 9 | 52 | "T" ROLLOVER |
| 10 | 23 | RIGHT SPINNER |
| 11 | 65 | DROP TARGET E. B. |
| 12 | 61 | 4X BONUS |
| 13 | 96 | SAUCER 9K |
| 14 | 54 | LOWER FIRST "U" |
| 15 | 13 | LOWER "E" |
| 16 | 12 | KICKBACK 3K |
| 17 | 57 | "E" ROLLOVER |
| 18 | 58 | CENTER TARGET "S" |
| 19 | 60 | FIRT "U" ROLLOVER |
| 20 | (none) | KEY |
| 21 | (none) | N/U |
| 22 | (none) | N/U |
| 23 | 56 | LOWER "S" |
| 24 | 50 | "R" ROLLOVER ARROW |
| 25 | 90 | DROP TARGET 20K |
| 26 | 91 | N/U |
| 27 | 53 | 2X BONUS |
| 28 | 78 | SAUCER 3K |

### J2

| pin | wire | printed |
| --- | --- | --- |
| 1 | 60 | DROP TARGET SPOTS LETTER |
| 2 | 20 | N/U |
| 3 | 84 | N/U |
| 4 | 72 | N/U |
| 5 | (none) | N/U |
| 6 | 85 | 6K ROLLOVER BUTTON |
| 7 | 91 | 8K ROLLOVER BUTTON |
| 8 | 93 | MATCH |
| 9 | (none) | N/U |
| 10 | 98 | TILT |
| 11 | 95 | GAME OVER |
| 12 | 61 | N/U |
| 13 | 53 | N/U |
| 14 | 12 | 10K ROLLOVER BUTTON |
| 15 | 23 | N/U |
| 16 | 34 | 2K ROLLOVER BUTTON |
| 17 | (none) | N/U |
| 18 | (none) | KEY |
| 19 | (none) | N/U |
| 20 | 35 | 4K ROLLOVER BUTTON |
| 21 | 47 | SHOOT AGAIN |
| 22 | 62 | BALL IN PLAY |
| 23 | 97 | HIGH SCORE TO DATE |

### J3

| pin | wire | printed |
| --- | --- | --- |
| 1 | 10 | "F" ROLLOVER |
| 2 | 95 | BOTTOM LEFT T.B. |
| 3 | 81 | BOTTOM GATE OPEN ARROW |
| 4 | 14 | KICKBACK 9K |
| 5 | (none) | N/U |
| 6 | (none) | N/U |
| 7 | (none) | N/U |
| 8 | (none) | KEY |
| 9 | 15 | LOWER "R" |
| 10 | 91 | FIRST "U" ROLLOVER ARROW |
| 11 | 20 | LOWER "F" |
| 12 | 21 | "R" ROLLOVER |
| 13 | 13 | CREDIT INDICATOR |
| 14 | 84 | KICKBACK SPOTS LETTER |
| 15 | 53 | SPA SPECIAL |
| 16 | 25 | LOWER 2ND "U" |
| 17 | 27 | LOWER "A" |
| 18 | 56 | S-P-A 5K |
| 19 | 67 | 36K BONUS |
| 20 | 64 | DROP TARGET SPECIAL |
| 21 | 30 | "T" ROLLOVER ARROW |
| 22 | 23 | SAME PLAYER S.A. |
| 23 | 98 | LEFT SPINNER |
| 24 | 72 | 6X BONUS |
| 25 | 36 | 2ND "U" ROLLOVER |
| 26 | 38 | CENTER TARGET "A" |
| 27 | 40 | KICKBACK 7K |
| 28 | (none) | N/U |

The switched illumination bus is 5.4 VDC on wire 20: A2J1-7 to the playfield and A2J3-6 to the back box.
