# Elektra A5 lamp driver schematic (PDF page 47, W-1182-37)

- Source: `Bally_1981_Elektra_Installation_And_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf`, PDF page 47. Title block: "A5 LAMP DRIVER SCHEMATIC", "ELEKTRA", part no. "W-1182-37", game "# 1248".
- Method: the page was rendered at 300 dpi (5100 x 3300) and read from the render. Each decoder output was followed through its resistor pair to its SCR and on to its connector arrow. Junction dots were located on the render by image analysis and each branch was followed to the connector row it reaches. Every row below was checked against the rendered page.
- Region: the four MC14514 decoders, all 60 SCR symbols, the three connector blocks J1, J2 and J3 with every printed row, and the drawing notes. The J4 input header, the strobe/data resistor networks and the title block are not transcribed beyond what is named here.

## Notes as printed

1. "**SCR's ARE MCR 106-1 (E-585-29), ALL OTHERS ARE 2N5060 (E-585-14) OR EQUIVALENTS."
2. "ALL RESISTORS ARE 1/4W, ±5%"
3. "PREFIX ALL REFERENCE DESIGNATIONS WITH "A5"."
4. "* INDICATES "AID" TEST POINT."

Decoders: four "MC14514CP E-620-37" (U1-U4), each labelled "BINARY TO ONE OF SIXTEEN DECODERS". Address inputs AD0-AD3 on D1-D4; U1-U4 inhibit inputs PD0-PD3. Output 15 of every decoder (pin 15) has no SCR drawn.

## Decoder outputs, SCRs and connector pins

Public lamp = 16 x decoder index + output + 1. The SCR designation is as printed, including its `**` or `xx` marking. "Pin" is the connector arrow the SCR line reaches; "branch" is a second arrow reached through a junction dot on the same line.

| Lamp | Decoder output | SCR | Pin | Branch |
|---|---|---|---|---|
| 1 | U1 0 | Q14 | J1-18 | |
| 2 | U1 1 | Q12 | J1-19 | |
| 3 | U1 2 | Q13 | J1-17 | |
| 4 | U1 3 | Q8** | J1-23 | |
| 5 | U1 4 | Q9** | J1-14 | |
| 6 | U1 5 | Q10** | J1-15 | |
| 7 | U1 6 | Q11 | J1-16 | |
| 8 | U1 7 | Q4 | J1-28 | |
| 9 | U1 8 | Q1** | J1-24 | |
| 10 | U1 9 | Q2** | J1-25 | |
| 11 | U1 10 | Q3** | J1-26 | J2-21 |
| 12 | U1 11 | Q7 | J1-27 | J2-13 |
| 13 | U1 12 | Q16** | J2-22 | |
| 14 | U1 13 | Q5 | J2-16 | |
| 15 | U1 14 | Q6 | J2-14 | |
| 17 | U2 0 | Q29 | J1-1 | |
| 18 | U2 1 | Q27 | J1-9 | |
| 19 | U2 2 | Q28 | J1-8 | |
| 20 | U2 3 | Q35** | J1-3 | |
| 21 | U2 4 | Q34** | J1-2 | |
| 22 | U2 5 | Q22** | J1-10 | |
| 23 | U2 6 | Q26 | J1-7 | |
| 24 | U2 7 | Q25 | J1-6 | |
| 25 | U2 8 | Q24** | J1-5 | |
| 26 | U2 9 | Q17xx | J1-11 | |
| 27 | U2 10 | Q23** | J2-8 | J1-4 |
| 28 | U2 11 | Q21 | J1-12 | J2-12 |
| 29 | U2 12 | Q15** | J2-23 | |
| 30 | U2 13 | Q18 | J2-20 | |
| 31 | U2 14 | Q19 | J2-15 | |
| 33 | U3 0 | Q36 | J3-26 | |
| 34 | U3 1 | Q38 | J3-25 | |
| 35 | U3 2 | Q44 | J3-19 | |
| 36 | U3 3 | Q49** | J3-17 | |
| 37 | U3 4 | Q48** | J3-16 | |
| 38 | U3 5 | Q37 | J3-23 | |
| 39 | U3 6 | Q32 | J3-27 | |
| 40 | U3 7 | Q20 | J1-13 | |
| 41 | U3 8 | Q42** | J3-21 | |
| 42 | U3 9 | Q41** | J3-20 | |
| 43 | U3 10 | Q40** | J3-22 | J2-9 |
| 44 | U3 11 | Q39 | J3-24 | J2-4 |
| 45 | U3 12 | Q33** | J2-11 | |
| 46 | U3 13 | Q30 | J2-6 | |
| 47 | U3 14 | Q31 | J2-2 | |
| 49 | U4 0 | Q57 | J3-1 | |
| 50 | U4 1 | Q50 | J3-12 | |
| 51 | U4 2 | Q51 | J3-15 | |
| 52 | U4 3 | Q54** | J3-11 | |
| 53 | U4 4 | Q55** | J3-9 | |
| 54 | U4 5 | Q60 | J3-3 | |
| 55 | U4 6 | Q59 | J3-4 | |
| 56 | U4 7 | Q58 | J3-2 | |
| 57 | U4 8 | Q56** | J3-10 | |
| 58 | U4 9 | Q46 | J3-18 | |
| 59 | U4 10 | Q52 | J3-13 | J2-5 |
| 60 | U4 11 | Q53 | J3-14 | J2-3 |
| 61 | U4 12 | Q47** | J2-10 | |
| 62 | U4 13 | Q43 | J2-7 | |
| 63 | U4 14 | Q45 | J2-1 | |

Every branch pin above is printed N/U except J2-21 (SHOOT AGAIN), so lamps 12, 27, 28, 43, 44, 59 and 60 reach one named row and one N/U row, and lamp 11 reaches J1-26 (N/U) and J2-21. The dots were found at render pixels (3920, 796) and (3882, 835) for lamps 11 and 12, (4066, 1523) and (4103, 1561) for 27 and 28, (3173, 2358) and (3211, 2396) for 43 and 44, and (3249, 2934) and (3286, 2952) for 59 and 60.

## Connector blocks as printed

J1, upper block (top to bottom): 22 N/U; 21 N/U; 20 KEY; 18 1K BONUS; 19 5K BONUS; 17 9K BONUS; 23 #1 TOP TARGET; 14 #4 TOP TARGET ARROW; 15 #1 BLUE TARGET (BOTTOM); 16 #1 MIDDLE LEFT TARGET; 28 RIGHT SPINNER ARROW; 24 A ELECTRA (BACK BOX); 25 2X BONUS; 26 N/U; 27 RIGHT OUTLANE SPECIAL.

J1, lower block: 1 2K BONUS; 9 6K BONUS; 8 10K BONUS; 3 #2 TOP TARGET; 2 #5 TOP TARGET ARROW; 10 #2 BLUE TARGET; 7 #2 MIDDLE CENTER TARGET; 6 LEFT SPINNER ARROW; 5 B ELECTRA (BACK BOX); 11 3X BONUS; 13 RIGHT SAUCER ARROW; 4 N/U; 12 LEFT OUTLANE SPECIAL. A J2 connector label is printed over the word OUTLANE in this last row. The J1 block is bracketed "TO PLAYFIELD".

J2 (bracketed "TO BACK BOX"): 21 SHOOT AGAIN; 13 N/U; 22 BALL IN PLAY; 16 #1 TOP R.O. BUTTON (LEFT LANE) (small lettering); 14 #5 TOP R.O. BUTTON; 8 MATCH; 12 N/U; 23 HIGH SCORE TO DATE; 20 #2 TOP R.O. BUTTON; 15 #6 TOP R.O. BUTTON; 11 GAME OVER; 6 #3 TOP R.O. BUTTON; 2 N/U; 9 N/U; 4 N/U; 5 N/U; 3 N/U; 10 TILT; 7 #4 TOP R.O. BUTTON (small lettering); 1 AUX. DRIVER PIN 3(PANEL) (small lettering); 17 N/U; 18 KEY; 19 N/U.

J3 (bracketed "TO PLAYFIELD"): 26 3K BONUS; 25 7K BONUS; 19 20K BONUS; 17 #3 TOP TARGET; 16 #6 TOP TARGET ARROW; 23 #3 BLUE TARGET; 27 #3 MIDDLE RIGHT TARGET; 21 C ELEKTRA (BACK BOX); 20 5X BONUS; 22 SAME PLAYER SHOOT AGAIN; 24 LEFT OUTLANE 10 UNITS; 1 4K BONUS; 12 8K BONUS; 15 BONUS SPECIAL; 11 10 ELEKTRA UNITS; 9 SPECIAL ROLLOVER BUTTON; 3 #4 BLUE TARGET; 4 #5 BLUE TARGET; 2 TOP SAUCER ARROW; 10 D ELEKTRA (BACK BOX); 18 N/U; 13 CREDIT INDICATOR; 14 COLLECT BONUS GATE ARROW; 5 N/U; 6 N/U; 7 N/U; 8 KEY; 28 N/U.

The sheet spells the run-up inserts "ELECTRA" on J1 and "ELEKTRA" on J3.

## Agreement with the other sheets

The J2 block prints J2-2 N/U although lamp 47's SCR Q31 is drawn to it; the playfield sheet and the backbox insert plug carry wire 20 on A5J2-2. J3-18, which lamp 58's Q46 reaches, is printed N/U here as on the playfield and backbox sheets.
