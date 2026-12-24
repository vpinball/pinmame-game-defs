# Eight Ball Deluxe - A5 lamp driver, sheet W-1182-32c

Transcribed from `Bally_1981_Eight_Ball_Deluxe_Installation_And_General_Game_Operating_Instructions_Model_1220_with_schematics_OCR_searchable.pdf`, PDF page 49 (dated 1-30-81). The SCR of each pin was traced along the sheet's line.

Four one-of-sixteen decoders share a latched address, one per data line PD0-PD3. Decoder output `a` of data line `d` is public lamp `16 * d + a + 1`; output 15 of each decoder is open, so 16, 32, 48 and 64 do not exist.

| Public lamp | Decoder / output | SCR | A5 pin | Printed function |
| --- | --- | --- | --- | --- |
| 1 | U1 / 0 | Q14 | J1-18 | 1 RACK |
| 2 | U1 / 1 | Q12 | J1-19 | 5 RACK |
| 3 | U1 / 2 | Q13 | J1-17 | 9 RACK |
| 4 | U1 / 3 | Q8 | J1-23 | 13 RACK |
| 5 | U1 / 4 | Q9 | J1-14 | 1 TARGET |
| 6 | U1 / 5 | Q10 | J1-15 | 5 TARGET |
| 7 | U1 / 6 | Q11 | J1-16 | 9 TARGET |
| 8 | U1 / 7 | Q4 | J1-28 | 13 TARGET |
| 9 | U1 / 8 | Q1 | J1-24 | "A" LANE |
| 10 | U1 / 9 | Q2 | J1-25 | "A" LANE ARROW |
| 11 | U1 / 10 | Q3 | J1-26 | N/U; J2-21 SHOOT AGAIN |
| 12 | U1 / 11 | Q7 | J1-27 | 2X BONUS; J2-13 N/U |
| 13 | U1 / 12 | Q16 | J2-22 | BALL IN PLAY |
| 14 | U1 / 13 | Q5 | J2-16 | "D" |
| 15 | U1 / 14 | Q6 | J2-14 | "X" |
| 17 | U2 / 0 | Q29 | J1-1 | 2 RACK |
| 18 | U2 / 1 | Q27 | J1-9 | 6 RACK |
| 19 | U2 / 2 | Q28 | J1-8 | 10 RACK |
| 20 | U2 / 3 | Q35 | J1-3 | 14 RACK |
| 21 | U2 / 4 | Q34 | J1-2 | 2 TARGET |
| 22 | U2 / 5 | Q22 | J1-10 | 6 TARGET |
| 23 | U2 / 6 | Q26 | J1-7 | 10 TARGET |
| 24 | U2 / 7 | Q25 | J1-6 | 14 TARGET |
| 25 | U2 / 8 | Q24 | J1-5 | "B" LANE |
| 26 | U2 / 9 | Q17 | J1-11 | "B" LANE ARROW |
| 27 | U2 / 10 | Q23 | J1-4 | N/U; J2-8 MATCH |
| 28 | U2 / 11 | Q21 | J1-12 | 3X BONUS; J2-12 N/U |
| 29 | U2 / 12 | Q15 | J2-23 | HIGH SCORE TO DATE |
| 30 | U2 / 13 | Q18 | J2-20 | FIRST "E" |
| 31 | U2 / 14 | Q19 | J2-15 | 2ND "E" |
| 33 | U3 / 0 | Q36 | J3-26 | 3 RACK |
| 34 | U3 / 1 | Q38 | J3-25 | 7 RACK |
| 35 | U3 / 2 | Q44 | J3-19 | 11 RACK |
| 36 | U3 / 3 | Q49 | J3-17 | 15 RACK |
| 37 | U3 / 4 | Q48 | J3-16 | 3 TARGET |
| 38 | U3 / 5 | Q37 | J3-23 | 7 TARGET |
| 39 | U3 / 6 | Q32 | J3-27 | 11 TARGET |
| 40 | U3 / 7 | Q20 | J1-13 | 15 TARGET |
| 41 | U3 / 8 | Q42 | J3-21 | "C" LANE |
| 42 | U3 / 9 | Q41 | J3-20 | RIGHT OUTLANE |
| 43 | U3 / 10 | Q40 | J3-22 | SAME PLAYER SHOOT AGAIN; J2-9 N/U |
| 44 | U3 / 11 | Q39 | J3-24 | 4X BONUS; J2-4 N/U |
| 45 | U3 / 12 | Q33 | J2-11 | GAME OVER |
| 46 | U3 / 13 | Q30 | J2-6 | "L" |
| 47 | U3 / 14 | Q31 | J2-2 | 50K DELUXE |
| 49 | U4 / 0 | Q57 | J3-1 | 4 RACK |
| 50 | U4 / 1 | Q50 | J3-12 | 8 RACK |
| 51 | U4 / 2 | Q51 | J3-15 | 12 RACK |
| 52 | U4 / 3 | Q54 | J3-11 | FROM AUXI. EXPAND'R J1-3 |
| 53 | U4 / 4 | Q55 | J3-9 | 4 TARGET |
| 54 | U4 / 5 | Q60 | J3-3 | 8 SAUCER |
| 55 | U4 / 6 | Q59 | J3-4 | 12 TARGET |
| 56 | U4 / 7 | Q58 | J3-2 | N/U |
| 57 | U4 / 8 | Q56 | J3-10 | "D" LANE |
| 58 | U4 / 9 | Q46 | J3-18 | LEFT OUTLANE |
| 59 | U4 / 10 | Q52 | J3-13 | CREDIT INDICATOR; J2-5 N/U |
| 60 | U4 / 11 | Q53 | J3-14 | 4X BONUS; J2-3 N/U |
| 61 | U4 / 12 | Q47 | J2-10 | TILT |
| 62 | U4 / 13 | Q43 | J2-7 | "U" |
| 63 | U4 / 14 | Q45 | J2-1 | SPECIAL DELUXE |

Pins without an SCR: J1-20 KEY, 21 N/U, 22 N/U; J2-17 N/U, 18 KEY, 19 N/U; J3-5, 6, 7, 28 N/U, 8 KEY. J1 and J3 go to the playfield, J2 to the back box.

The sheet prints 4X BONUS at J3-24 and again at J3-14. The insert of the second reads 5X.
