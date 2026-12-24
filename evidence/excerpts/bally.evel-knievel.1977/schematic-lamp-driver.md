# Evel Knievel - A5 lamp driver schematic

Transcribed from `Bally_1977_Evel_Knievel_Manual.pdf`, PDF pages 36 and 37, the two halves of the A5 lamp driver schematic, part no. W-1182-2c, game 1094-E, read from the 300 dpi scan. The sheet draws four "BINARY TO ONE OF SIXTEEN" decoders (U1 to U4), each output driving one SCR through a resistor (and, for the SCRs marked \*\*, a buffer amplifier), and brings the SCR anodes to connectors J1 and J3 (to the playfield) and J2 (to the back box). U1 to U4 take the data lines PD0 to PD3 and share the address lines AD0 to AD3. The connector lists are transcribed whole in printed order.

## Decoder outputs

Each decoder output's SCR and every connector pin its anode reaches, followed line by line on the scan.

| decoder | output | resistor | SCR | pins |
| --- | --- | --- | --- | --- |
| U1 | 0 | R14 | Q14 | J1-18 |
| U1 | 1 | R12 | Q12 | J1-19 |
| U1 | 2 | R13 | Q13 | J1-17 |
| U1 | 3 | R16 | Q8\*\* | J1-23 |
| U1 | 4 | R17 | Q9\*\* | J1-14 |
| U1 | 5 | R18 | Q10\*\* | J1-15 |
| U1 | 6 | R8 | Q11 | J1-16 |
| U1 | 7 | R7 | Q4 | J1-28 |
| U1 | 8 | R6 | Q1\*\* | J1-24 |
| U1 | 9 | R5 | Q2\*\* | J1-25 |
| U1 | 10 | R4 | Q3\*\* | J1-26, J2-21 |
| U1 | 11 | R1 | Q7 | J1-27, J2-13 |
| U1 | 12 | R20 | Q16\*\* | J2-22 |
| U1 | 13 | R3 | Q5 | J2-16 |
| U1 | 14 | R2 | Q6 | J2-14 |
| U1 | 15 | *(not connected)* | *(not connected)* | *(none)* |
| U2 | 0 | R29 | Q29 | J1-1 |
| U2 | 1 | R27 | Q27 | J1-9 |
| U2 | 2 | R28 | Q28 | J1-8 |
| U2 | 3 | R36 | Q35\*\* | J1-3 |
| U2 | 4 | R35 | Q34\*\* | J1-2 |
| U2 | 5 | R31 | Q22\*\* | J1-10 |
| U2 | 6 | R23 | Q26 | J1-7 |
| U2 | 7 | R22 | Q25 | J1-6 |
| U2 | 8 | R33 | Q24\*\* | J1-5 |
| U2 | 9 | R21 | Q17\*\* | J1-11 |
| U2 | 10 | R32 | Q23\*\* | J2-8, J1-4 |
| U2 | 11 | R9 | Q21 | J2-12, J1-12 |
| U2 | 12 | R19 | Q15\*\* | J2-23 |
| U2 | 13 | R15 | Q18 | J2-20 |
| U2 | 14 | R11 | Q19 | J2-15 |
| U2 | 15 | *(not connected)* | *(not connected)* | *(none)* |
| U3 | 0 | R45 | Q36 | J3-26 |
| U3 | 1 | R41 | Q38 | J3-25 |
| U3 | 2 | R43 | Q44 | J3-19 |
| U3 | 3 | R52 | Q49\*\* | J3-17 |
| U3 | 4 | R51 | Q48\*\* | J3-16 |
| U3 | 5 | R38 | Q37 | J3-23 |
| U3 | 6 | R25 | Q32 | J3-27 |
| U3 | 7 | R10 | Q20 | J1-13 |
| U3 | 8 | R47 (A) | Q42\*\* | J3-21 |
| U3 | 9 | R48 | Q41\*\* | J3-20 |
| U3 | 10 | R46 | Q40\*\* | J3-22, J2-9 |
| U3 | 11 | R24 | Q39 | J3-24, J2-4 |
| U3 | 12 | R34 | Q33\*\* | J2-11 |
| U3 | 13 | R30 | Q30 | J2-6 |
| U3 | 14 | R26 (A) | Q31 | J2-2 |
| U3 | 15 | *(not connected)* | *(not connected)* | *(none)* |
| U4 | 0 | R57 | Q57 | J3-1 |
| U4 | 1 | R55 | Q50 | J3-12 |
| U4 | 2 | R56 | Q51 | J3-15 |
| U4 | 3 | R58 | Q54\*\* | J3-11 |
| U4 | 4 | R59 | Q55\*\* | J3-9 |
| U4 | 5 | R54 | Q60 | J3-3 |
| U4 | 6 | R53 | Q59 | J3-4 |
| U4 | 7 | R50 | Q58 | J3-2 |
| U4 | 8 | R60 | Q56\*\* | J3-10 |
| U4 | 9 | R40 | Q46 | J3-18 |
| U4 | 10 | R37 | Q52 | J3-13, J2-5 |
| U4 | 11 | R39 | Q53 | J3-14, J2-3 |
| U4 | 12 | R49 | Q47\*\* | J2-10 |
| U4 | 13 | R44 | Q43 | J2-7 |
| U4 | 14 | R42 | Q45 | J2-1 |
| U4 | 15 | *(not connected)* | *(not connected)* | *(none)* |

Change A, dated 5-2-77: "R26 WAS R36, R47 WAS R42". The two resistors it renames are marked (A) above.

## J1 (to the playfield)

| pin | function |
| --- | --- |
| 22 | N/U |
| 21 | N/U |
| 20 | KEY |
| 18 | BONUS 1K |
| 19 | BONUS 5K |
| 17 | BONUS 9K |
| 23 | "S" TOP |
| 14 | "R" TOP |
| 15 | NOTE 1 |
| 16 | "S" |
| 28 | NOTE 1 |
| 24 | "C" TOP |
| 25 | "C" |
| 26 | NOTE 1 |
| 27 | NOTE 1 |
| 1 | BONUS 2K |
| 9 | BONUS 6K |
| 8 | BONUS 10K |
| 3 | "U" TOP |
| 2 | NOTE 1 |
| 10 | "P" SPEC TGT |
| 7 | "U" |
| 6 | NOTE 1 |
| 5 | "Y" TOP |
| 11 | "L" |
| 13 | RT SPINNER |
| 4 | NOTE 1 |
| 12 | NOTE 1 |

## J2 (to the back box)

| pin | function |
| --- | --- |
| 21 | SHOOT AGAIN |
| 13 | JUMP 1 |
| 22 | BALL IN PLAY |
| 16 | N PLAY 1 |
| 14 | PUP 1 |
| 8 | MATCH |
| 12 | JUMP 2 |
| 23 | HI SCORE |
| 20 | N PLAY 2 |
| 15 | PUP 2 |
| 11 | GAME OVER |
| 6 | N PLAY 3 |
| 2 | PUP 3 |
| 9 | NOTE 1 |
| 4 | JUMP 3 |
| 5 | NOTE 1 |
| 3 | JUMP 4 |
| 10 | TILT |
| 7 | N PLAY 4 |
| 1 | PUP 4 |
| 17 | N/U |
| 18 | KEY |
| 19 | N/U |

## J3 (to the playfield)

| pin | function |
| --- | --- |
| 26 | BONUS 3K |
| 25 | BONUS 7K |
| 19 | NOTE 1 |
| 17 | "P" TOP |
| 16 | BOTTOM BUMPER |
| 23 | EX. BALL TARGET |
| 27 | "P" |
| 21 | RT OUTLANE |
| 20 | "E" |
| 22 | SPSA |
| 24 | NOTE 1 |
| 1 | BONUS 4K |
| 12 | BONUS 8K |
| 15 | D.B. |
| 11 | "E" TOP |
| 9 | TOP & MIDDLE BUMPER |
| 3 | D.B. TARGET |
| 4 | "E" |
| 2 | LF SPINNER |
| 10 | LF OUTLANE SP |
| 18 | NOTE 1 |
| 13 | CREDIT |
| 14 | NOTE 1 |
| 5 | N/U |
| 6 | N/U |
| 7 | N/U |
| 8 | KEY |
| 28 | N/U |

J1-28 is NOTE 1 here and on the back box diagram; the playfield sheet prints it "R", with a lamp on wire 78.

## Notes printed on the sheet

> 1.\*\* SCRs ARE MCR 106-1 ALL OTHERS ARE 2N5060 OR EQUIVALENTS.
> 2. U5, U6, U7 & U8 ARE CD4050AE OR EQUIVALENT.
> 3. ALL RESISTORS ARE 1/4W, ± 5%.
> 4. PREFIX ALL REFERENCE DESIGNATIONS WITH "A5".
> 5. VOLTAGES SHOWN ARE FOR A GAME UP CONDITION.
> 6. "U5","U6","U7" AND "U8" PINS 1 ARE CONNECTED TO +5V PINS 8 TO GROUND.
> 7. \* INDICATES 'AID' TEST POINT
