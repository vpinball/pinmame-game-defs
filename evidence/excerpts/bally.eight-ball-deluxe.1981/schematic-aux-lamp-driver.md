# Eight Ball Deluxe - auxiliary lamp driver A9, sheet W-1207-6c

Transcribed from `Bally_1981_Eight_Ball_Deluxe_Installation_And_General_Game_Operating_Instructions_Model_1220_with_schematics_OCR_searchable.pdf`, PDF page 48 (dated 1-22-81, #1220). The wire column comes from the A9 J2 and J3 lists on the right of the sheet.

Four MC14028B decoders; decoder `d` output `a` is public lamp `64 + 16 * d + a + 1`. Output 7 of each decoder is printed N/U.

| Public lamp | Decoder / output | SCR | A9 pin | Wire | Printed function |
| --- | --- | --- | --- | --- | --- |
| 65 | U2 / 0 | Q1 | J2-7 | 10 | 10K LEFT LANE |
| 66 | U2 / 1 | Q2 | J2-4 | 15 | 70K LEFT LANE |
| 67 | U2 / 2 | Q3 | J2-8 | 51 | 20K SAUCER |
| 68 | U2 / 3 | Q4 | J2-10 | 80 | "D" |
| 69 | U2 / 4 | Q5 | J2-9 | 54 | "X" |
| 70 | U2 / 5 | Q6 | J2-6 | 45 | LEFT THUMPER BUMPER |
| 71 | U2 / 6 | Q7 | J2-5 | 60 | 56K BONUS |
| 72 | U2 / 7 | - | - | - | N/U |
| 81 | U3 / 0 | Q8 | J2-14 | 12 | 30K LEFT LANE |
| 82 | U3 / 1 | Q9 | J2-11 | 18 | SPECIAL LEFT LANE |
| 83 | U3 / 2 | Q10 | J2-15 | 52 | 40K SAUCER |
| 84 | U3 / 3 | Q11 | J2-18 | 57 | "E" FIRST |
| 85 | U3 / 4 | Q12 | J2-17 | 43 | "E" 2ND |
| 86 | U3 / 5 | Q13 | J2-13 | 40 | RIGHT THUMPER BUMPER |
| 87 | U3 / 6 | Q14 | J2-12 | 62 | 112K BONUS |
| 88 | U3 / 7 | - | - | - | N/U |
| 97 | U4 / 0 | Q15 | J3-8 | 13 | 50K LEFT LANE |
| 98 | U4 / 1 | Q16 | J3-3 | 20 | 50K IN LINE |
| 99 | U4 / 2 | Q17 | J3-9 | 53 | 60K SAUCER |
| 100 | U4 / 3 | Q18 | J3-11 | 70 | "L" |
| 101 | U4 / 4 | Q19 | J3-10 | 25 | #1 LEFT & RIGHT LANE STROBE (BOTTOM) |
| 102 | U4 / 5 | Q20 | J3-7 | 82 | BOTTOM THUMPER BUMPER |
| 103 | U4 / 6 | Q21 | J3-4 | 95 | SPECIAL BONUS |
| 104 | U4 / 7 | - | - | - | N/U |
| 113 | U5 / 0 | Q22 | J3-15 | 14 | X-BALL LEFT LANE |
| 114 | U5 / 1 | Q23 | J3-12 | 21 | SPECIAL IN LINE |
| 115 | U5 / 2 | Q24 | J3-16 | 56 | SPECIAL SAUCER |
| 116 | U5 / 3 | Q25 | J3-18 | 72 | "U" |
| 117 | U5 / 4 | Q26 | J3-17 | 83 | #2 LEFT & RIGHT LANE STROBE |
| 118 | U5 / 5 | Q27 | J3-14 | 27 | #3 LEFT & RIGHT LANE STROBE |
| 119 | U5 / 6 | Q28 | J3-13 | 96 | #4 LEFT & RIGHT LANE STROBE (TOP) |
| 120 | U5 / 7 | - | - | - | N/U |

Other pins: J2-1, 2, 16 N/U, J2-3 KEY; J3-1, 5, 6, 19, 20 without a wire (5, 6, 19 and 20 are drawn as GND on the board), J3-2 KEY.
