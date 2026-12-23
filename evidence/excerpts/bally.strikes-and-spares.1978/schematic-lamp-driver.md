# Strikes and Spares - A5 lamp driver, sheet W-1182-8c

Transcribed from `Bally_1978_Strikes_and_Spares_Schematic_Diagram_paginated_but_not_split_into_halves.pdf`, PDF page 2 (sheet "W-1182-8C", 1135-E), read from native-resolution crops of the scan. The connector lists keep the sheet's order. The SCR column is the transistor traced along the sheet's line from that pin; "-" means no line reaches it.

The sheet draws four one-of-sixteen decoders on a common latched address, one per lamp data line PD0-PD3. Decoder output `a` of data line `d` is public lamp `16 * d + a + 1`; output 15 of each decoder is open, so 16, 32, 48 and 64 have no lamp.

| Public lamp | SCR | A5 pin | Printed function |
| --- | --- | --- | --- |
| 1 | Q14 | J1-18 | BONUS 1K |
| 2 | Q12 | J1-19 | BONUS 5K |
| 3 | Q13 | J1-17 | BONUS 9K |
| 4 | Q8 | J1-23 | "R" |
| 5 | Q9 | J1-14 | "E" |
| 6 | Q10 | J1-15 | PIN "1" |
| 7 | Q11 | J1-16 | PIN "5" |
| 8 | Q4 | J1-28 | PIN "9" |
| 9 | Q1 | J1-24 | STRIKE VAL. 5,000 |
| 10 | Q2 | J1-25 | STRIKE VAL. 30,000 |
| 11 | Q3 | J2-21 | SHOOT AGAIN |
| 12 | Q7 | J1-27 | ABC SPECIAL |
| 13 | Q16 | J2-22 | BALL IN PLAY |
| 14 | Q5 | J2-16 | LEFT OUT LANE |
| 15 | Q6 | J2-14 | 1ST PLAYER UP |
| 17 | Q29 | J1-1 | BONUS 2K |
| 18 | Q27 | J1-9 | BONUS 6K |
| 19 | Q28 | J1-8 | BONUS 10K |
| 20 | Q35 | J1-3 | "A" |
| 21 | Q34 | J1-2 | "B" TOP CENTER |
| 22 | Q22 | J1-10 | PIN "2" |
| 23 | Q26 | J1-7 | PIN "6" |
| 24 | Q25 | J1-6 | PIN "10" |
| 25 | Q24 | J1-5 | STRIKE VAL. 10,000 |
| 26 | Q17 | J1-11 | STRIKE VAL. "SPEC" |
| 27 | Q23 | J2-8 | MATCH |
| 28 | Q21 | J1-12 | SPARE SPECIAL |
| 29 | Q15 | J2-23 | HIGH GAME TO DATE |
| 30 | Q18 | J2-20 | RIGHT OUT LANE |
| 31 | Q19 | J2-15 | 2ND PLAYER UP |
| 33 | Q36 | J3-26 | BONUS 3K |
| 34 | Q38 | J3-25 | BONUS 7K |
| 35 | Q44 | J3-19 | BONUS 20K |
| 36 | Q49 | J3-17 | "P" |
| 37 | Q48 | J3-16 | "C" TOP RT |
| 38 | Q37 | J3-23 | PIN "3" |
| 39 | Q32 | J3-27 | PIN "7" |
| 40 | Q20 | J1-13 | 3X |
| 41 | Q42 | J3-21 | STRIKE VAL. 15,000 |
| 42 | Q41 | J3-20 | BOTTOM BUMPER |
| 43 | Q40 | J3-22 | SAME PLAYER SHOOTS AGAIN |
| 44 | Q39 | J3-24 | 5X |
| 45 | Q33 | J2-11 | GAME OVER |
| 46 | Q30 | J2-6 | LEFT RETURN LANE |
| 47 | Q31 | J2-2 | 3RD PLAYER UP |
| 49 | Q57 | J3-1 | BONUS 4K |
| 50 | Q50 | J3-12 | BONUS 8K |
| 51 | Q51 | J3-15 | SPINNER |
| 52 | Q54 | J3-11 | "S" |
| 53 | Q55 | J3-9 | "A" TOP LT |
| 54 | Q60 | J3-3 | PIN "4" |
| 55 | Q59 | J3-4 | PIN "8" |
| 56 | Q58 | J3-2 | 2X |
| 57 | Q56 | J3-10 | STRIKE VAL. 20,000 |
| 58 | Q46 | J3-18 | AUTO. STRIKE W/L |
| 59 | Q52 | J3-13 | CREDIT INDICATOR |
| 60 | Q53 | J3-14 | ABC 5000 |
| 61 | Q47 | J2-10 | TILT |
| 62 | Q43 | J2-7 | RIGHT RETURN LANE |
| 63 | Q45 | J2-1 | 4TH PLAYER UP |

## J1, TO PLAYFIELD

| Pin | Printed function | SCR |
| --- | --- | --- |
| 18 | BONUS 1K | Q14 |
| 19 | BONUS 5K | Q12 |
| 17 | BONUS 9K | Q13 |
| 23 | "R" | Q8 |
| 14 | "E" | Q9 |
| 15 | PIN "1" | Q10 |
| 16 | PIN "5" | Q11 |
| 28 | PIN "9" | Q4 |
| 24 | STRIKE VAL. 5,000 | Q1 |
| 25 | STRIKE VAL. 30,000 | Q2 |
| 26 | N/U | Q3 |
| 27 | ABC SPECIAL | Q7 |
| 1 | BONUS 2K | Q29 |
| 9 | BONUS 6K | Q27 |
| 8 | BONUS 10K | Q28 |
| 3 | "A" | Q35 |
| 2 | "B" TOP CENTER | Q34 |
| 10 | PIN "2" | Q22 |
| 7 | PIN "6" | Q26 |
| 6 | PIN "10" | Q25 |
| 5 | STRIKE VAL. 10,000 | Q24 |
| 11 | STRIKE VAL. "SPEC" | Q17 |
| 13 | 3X | Q20 |
| 4 | *(blank)* | Q23 |
| 12 | SPARE SPECIAL | Q21 |
| 20 | KEY | - |
| 21 | N/U | - |
| 22 | N/U | - |

## J2, TO BACKBOX

| Pin | Printed function | SCR |
| --- | --- | --- |
| 21 | SHOOT AGAIN | Q3 |
| 13 | N/U | Q7 |
| 22 | BALL IN PLAY | Q16 |
| 16 | LEFT OUT LANE | Q5 |
| 14 | 1ST PLAYER UP | Q6 |
| 8 | MATCH | Q23 |
| 12 | N/U | Q21 |
| 23 | HIGH GAME TO DATE | Q15 |
| 20 | RIGHT OUT LANE | Q18 |
| 15 | 2ND PLAYER UP | Q19 |
| 11 | GAME OVER | Q33 |
| 6 | LEFT RETURN LANE | Q30 |
| 2 | 3RD PLAYER UP | Q31 |
| 9 | N/U | Q40 |
| 4 | N/U | Q39 |
| 5 | N/U | Q52 |
| 3 | N/U | Q53 |
| 10 | TILT | Q47 |
| 7 | RIGHT RETURN LANE | Q43 |
| 1 | 4TH PLAYER UP | Q45 |
| 17 | N/U | - |
| 18 | KEY | - |
| 19 | N/U | - |

## J3, TO PLAYFIELD

| Pin | Printed function | SCR |
| --- | --- | --- |
| 26 | BONUS 3K | Q36 |
| 25 | BONUS 7K | Q38 |
| 19 | BONUS 20K | Q44 |
| 17 | "P" | Q49 |
| 16 | "C" TOP RT | Q48 |
| 23 | PIN "3" | Q37 |
| 27 | PIN "7" | Q32 |
| 21 | STRIKE VAL. 15,000 | Q42 |
| 20 | BOTTOM BUMPER | Q41 |
| 22 | SAME PLAYER SHOOTS AGAIN | Q40 |
| 24 | 5X | Q39 |
| 1 | BONUS 4K | Q57 |
| 12 | BONUS 8K | Q50 |
| 15 | SPINNER | Q51 |
| 11 | "S" | Q54 |
| 9 | "A" TOP LT | Q55 |
| 3 | PIN "4" | Q60 |
| 4 | PIN "8" | Q59 |
| 2 | 2X | Q58 |
| 10 | STRIKE VAL. 20,000 | Q56 |
| 18 | AUTO. STRIKE W/L | Q46 |
| 13 | CREDIT INDICATOR | Q52 |
| 14 | ABC 5000 | Q53 |
| 5 | N/U | - |
| 6 | N/U | - |
| 7 | N/U | - |
| 8 | KEY | - |
| 28 | N/U | - |
