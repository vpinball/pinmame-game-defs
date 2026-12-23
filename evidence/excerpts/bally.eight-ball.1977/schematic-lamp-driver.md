# Eight Ball - A5 lamp driver schematic

Transcribed from `Bally_1977_Eight_Ball_Schematic_Diagram_paginated_but_not_split_into_halves.pdf`, PDF page 2, "A5 8-BALL LAMP DRIVER SCHEMATIC", part no. W-1182-3c, game 1118-E (the "BALL" of the title block is hand lettered), read from the 300 ppi scan. The sheet draws four MC14514CP "BINARY TO ONE OF SIXTEEN DECODERS" (U1 to U4), each output driving one SCR through a resistor (and, for the SCRs marked \*\*, a buffer amplifier), and brings the SCR anodes to connectors J1 and J3 ("TO PLAYFIELD") and J2 ("TO BACK BOX"). U1 to U4 take the data lines PD0 to PD3 and share the address lines AD0 to AD3. The connector lists are transcribed whole in printed order. "Δ" is the sheet's triangle.

The sheet misprints two J3 names: the service bulletin of October 1, 1977 (`service-bulletin.md`) changes J3-3 to S.P.S.A. and J3-13 to CREDIT IND. The resistors are given as printed here: each carries its SCR's number. The bulletin renumbers 52 of them, and its table gives the corrected number.

## Decoder outputs

Each decoder output's SCR and every connector pin its anode reaches, followed line by line on the scan. A line that crosses another without a junction dot is not connected.

| decoder | output | resistor, as printed | SCR | pins |
| --- | --- | --- | --- | --- |
| U1 | 0 | R14 | Q14 | J1-18 |
| U1 | 1 | R12 | Q12 | J1-19 |
| U1 | 2 | R13 | Q13 | J1-17 |
| U1 | 3 | R8 | Q8\*\* | J1-23 |
| U1 | 4 | R9 | Q9\*\* | J1-14 |
| U1 | 5 | R10 | Q10\*\* | J1-15 |
| U1 | 6 | R11 | Q11 | J1-16 |
| U1 | 7 | R4 | Q4 | J1-28 |
| U1 | 8 | R1 | Q1\*\* | J1-24 |
| U1 | 9 | R2 | Q2\*\* | J1-25 |
| U1 | 10 | R3 | Q3\*\* | J1-26, J2-21 |
| U1 | 11 | R7 | Q7 | J1-27, J2-13 |
| U1 | 12 | R16 | Q16\*\* | J2-22 |
| U1 | 13 | R5 | Q5 | J2-16 |
| U1 | 14 | R6 | Q6 | J2-14 |
| U1 | 15 | *(not connected)* | *(not connected)* | *(none)* |
| U2 | 0 | R29 | Q29 | J1-1 |
| U2 | 1 | R27 | Q27 | J1-9 |
| U2 | 2 | R28 | Q28 | J1-8 |
| U2 | 3 | R35 | Q35\*\* | J1-3 |
| U2 | 4 | R34 | Q34\*\* | J1-2 |
| U2 | 5 | R22 | Q22\*\* | J1-10 |
| U2 | 6 | R26 | Q26 | J1-7 |
| U2 | 7 | R25 | Q25 | J1-6 |
| U2 | 8 | R24 | Q24\*\* | J1-5 |
| U2 | 9 | R17 | Q17\*\* | J1-11 |
| U2 | 10 | R23 | Q23\*\* | J2-8, J1-4 |
| U2 | 11 | R21 | Q21 | J1-12, J2-12 |
| U2 | 12 | R15 | Q15\*\* | J2-23 |
| U2 | 13 | R18 | Q18 | J2-20 |
| U2 | 14 | R19 | Q19 | J2-15 |
| U2 | 15 | *(not connected)* | *(not connected)* | *(none)* |
| U3 | 0 | R36 | Q36 | J3-26 |
| U3 | 1 | R38 | Q38 | J3-25 |
| U3 | 2 | R44 | Q44 | J3-19 |
| U3 | 3 | R49 | Q49\*\* | J3-17 |
| U3 | 4 | R48 | Q48\*\* | J3-16 |
| U3 | 5 | R37 | Q37 | J3-23 |
| U3 | 6 | R32 | Q32 | J3-27 |
| U3 | 7 | R20 | Q20 | J1-13 |
| U3 | 8 | R42 | Q42\*\* | J3-21 |
| U3 | 9 | R41 | Q41\*\* | J3-20 |
| U3 | 10 | R40 | Q40\*\* | J3-22, J2-9 |
| U3 | 11 | R39 | Q39 | J3-24, J2-4 |
| U3 | 12 | R33 | Q33\*\* | J2-11 |
| U3 | 13 | R30 | Q30 | J2-6 |
| U3 | 14 | R31 | Q31 | J2-2 |
| U3 | 15 | *(not connected)* | *(not connected)* | *(none)* |
| U4 | 0 | R57 | Q57 | J3-1 |
| U4 | 1 | R50 | Q50 | J3-12 |
| U4 | 2 | R51 | Q51 | J3-15 |
| U4 | 3 | R54 | Q54\*\* | J3-11 |
| U4 | 4 | R55 | Q55\*\* | J3-9 |
| U4 | 5 | R60 | Q60 | J3-3 |
| U4 | 6 | R59 | Q59 | J3-4 |
| U4 | 7 | R58 | Q58 | J3-2 |
| U4 | 8 | R56 | Q56\*\* | J3-10 |
| U4 | 9 | R46 | Q46 | J3-18 |
| U4 | 10 | R52 | Q52 | J3-13, J2-5 |
| U4 | 11 | R53 | Q53 | J3-14, J2-3 |
| U4 | 12 | R47 | Q47\*\* | J2-10 |
| U4 | 13 | R43 | Q43 | J2-7 |
| U4 | 14 | R45 | Q45 | J2-1 |
| U4 | 15 | *(not connected)* | *(not connected)* | *(none)* |

## J1 (TO PLAYFIELD)

| pin | function |
| ---: | --- |
| 22 | N/U |
| 21 | N/U |
| 20 | KEY |
| 18 | 1 BALL |
| 19 | 5 BALL |
| 17 | 9 BALL |
| 23 | 13 BALL |
| 14 | ALLEY 1 |
| 15 | ALLEY 5 |
| 16 | Δ 1 |
| 28 | Δ 5 |
| 24 | Δ 9 |
| 25 | Δ 13 |
| 26 | NOTE 1 |
| 27 | SUPER BONUS |
| 1 | 2 BALL |
| 9 | 6 BALL |
| 8 | 10 BALL |
| 3 | 14 BALL |
| 2 | ALLEY 2 |
| 10 | ALLEY 6 |
| 7 | Δ 2 |
| 6 | Δ 6 |
| 5 | Δ 10 |
| 11 | Δ 14 |
| 13 | Δ 7 |
| 4 | N/U |
| 12 | 5X |

## J2 (TO BACK BOX)

| pin | function |
| ---: | --- |
| 21 | S.P.S.A. |
| 13 | *(blank)* |
| 22 | BALL IN PLAY |
| 16 | 1 PLAYER |
| 14 | 1ST PLAYER UP |
| 8 | MATCH |
| 12 | N/U |
| 23 | HIGH SCORE |
| 20 | 2 PLAYER |
| 15 | 2ND PLAYER UP |
| 11 | GAME OVER |
| 6 | 3 PLAYER |
| 2 | 3RD PLAYER UP |
| 9 | N/U |
| 4 | N/U |
| 5 | N/U |
| 3 | N/U |
| 10 | TILT |
| 7 | 4 PLAYER |
| 1 | 4TH PLAYER UP |
| 17 | N/U |
| 18 | KEY |
| 19 | N/U |

## J3 (TO PLAYFIELD)

| pin | function |
| ---: | --- |
| 26 | 3 BALL |
| 25 | 7 BALL |
| 19 | 11 BALL |
| 17 | 15 BALL |
| 16 | ALLEY 3 |
| 23 | OUTLANE SPECIAL |
| 27 | Δ 3 |
| 21 | Δ 11 |
| 20 | Δ 15 |
| 22 | SPINNER & RETURN ARROW |
| 24 | 3X |
| 1 | 4 BALL |
| 12 | 8 BALL |
| 15 | 12 BALL |
| 11 | LEFT ARROW |
| 9 | ALLEY 4 |
| 3 | CREDIT IND. |
| 4 | Δ 4 |
| 2 | Δ 8 |
| 10 | Δ 12 |
| 18 | RIGHT ARROW |
| 13 | S.P.S.A. |
| 14 | 2X |
| 5 | N/U |
| 6 | N/U |
| 7 | N/U |
| 8 | KEY |
| 28 | N/U |

## Notes printed on the sheet

> NOTES:
> 1.\* SCRs ARE MCR 106-1 ALL OTHERS ARE 2N5060 OR EQUIVALENTS.
> 2. U5, U6, U7 & U8 ARE CD4050AE OR EQUIVALENT.
> 3. ALL RESISTORS ARE 1/4W, ± 5%.
> 4. PREFIX ALL REFERENCE DESIGNATIONS WITH "A5".
> 5. VOLTAGES SHOWN ARE FOR A GAME UP CONDITION.
> 6. "U5","U6","U7" AND "U8" PINS 1 ARE CONNECTED TO +5V PINS 8 TO GROUND.
> 7. \* INDICATES 'AID' TEST POINT
