# Atlantis switch matrix

- Source: `Bally_1989_Atlantis_Manual.pdf` (SHA-256 `5fbee7fff133969ad30f594ed6cd4040a7dbd6ad1703127c75eafe454d0042b2`), PDF page 126 (printed 6-30): the switch matrix beside the switch location drawing.
- Region: the whole matrix with both headings and its note. The number in each cell is printed; it equals 8 x strobe + input + 1.

| Input | ST0 | ST1 | ST2 | ST3 | ST4 | ST5 |
|---|---|---|---|---|---|---|
| wire, pin | WHT/RED CJ4-15 | WHT/BLU CJ4-14 | WHT/YEL CJ4-13 | WHT/GRN CJ4-12 | WHT/BRN CJ4-11 | WHT/VIO CJ4-1 |
| I0 RED CJ4-10 | 1 DROP TARGET #1, LEFT | 9 COINS, RIGHT #3 | 17 LEFT BUMPER | 25 LEFT TARGET, ORANGE | 33 MIDDLE TARGET, ORANGE | 41 (blank) |
| I1 BLUE CJ4-9 | 2 DROP TARGET #2 | 10 COINS, LEFT #1 | 18 MIDDLE BUMPER | 26 LEFT TARGET, WHITE | 34 MIDDLE TARGET, WHITE | 42 SUB BALL LOWER |
| I2 YELLOW CJ4-8 | 3 DROP TARGET #3 | 11 COINS, MIDDLE #2 | 19 RIGHT BUMPER | 27 LEFT TARGET, YELLOW | 35 MIDDLE TARGET, YELLOW | 43 SUB BALL UPPER |
| I3 GREEN CJ4-7 | 4 DROP TARGET #4, RIGHT | 12 TOP LANE "A" | 20 LEFT SLINGSHOT | 28 RIGHT TARGET, ORANGE | 36 SPINNER | 44 BALL IN SUBMARINE |
| I4 WHITE CJ4-6 | 5 CABINET, LEFT | 13 TOP LANE "B" | 21 RIGHT SLINGSHOT | 29 RIGHT TARGET, WHITE | 37 RAMP SENSOR | 45 HOLD BONUS |
| I5 BROWN CJ4-4 | 6 CREDIT | 14 SLAM | 22 PLUG-POST SENSOR | 30 RIGHT TARGET, YELLOW | 38 RETURN LANES | 46 LEFT TROUGH #1 |
| I6 ORANGE CJ4-3 | 7 CABINET, RIGHT | 15 TILT | 23 LEFT OUTLANE | 31 RE-BOUNDERS | 39 SAUCER | 47 MIDDLE TROUGH #2 |
| I7 BLACK CJ4-2 | 8 OUTHOLE | 16 SHOOTER LANE | 24 RIGHT OUTLANE | 32 TURN AROUND LOOP | 40 POPPER DISH | 48 RIGHT TROUGH #3 |

NOTE as printed: "I=Input and ST=Strobe. Columns 7 and 8 have been omitted, since they contain null values in this matrix."

No contact is marked normally closed. The switch wiring sheet on PDF page 125 (6-29) prints the sixth column one position off; the ROM's switch test agrees with this matrix.
