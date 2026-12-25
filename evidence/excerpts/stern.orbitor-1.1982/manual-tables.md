# Orbitor 1 manual: tables and rules

Source: `Stern_1982_Orbitor_1_Manual.pdf` (48 pages, IPDB 1725). The PDF page is the printed page plus one. Transcribed from 300 dpi renders. Spelling and wire colours are the printed ones.

## Table 8-2, switch identification (PDF 21, printed 20)

`*` marks a switch with a .05 capacitor. Printed note: "DIODE IN4148 (SWS. #1, 2 & 3 NO DIODE ALL OTHERS HAVE DIODE)". The buses drawn beside the table are R-Y (J3-2) for 1, 2, 3, 6 and 7; W-R (J2-1) for 4, 5 and 8; BRN-W (J2-2) for 9 to 16; W-BLU (J2-3) for 17 to 24; W-Y (J2-4) for 25 to 32; Y-R (J2-5) for 33 to 40.

| SWITCH NO. | WIRE COLOR | JACK NO. | DESCRIPTION |
| --- | --- | --- | --- |
| 1 | BLU | J3-9 | Coin Chute #1 |
| 2 | BRN-W | J3-10 | Coin Chute #2 |
| 3 | R-W | J3-11 | Coin Chute #3 |
| 4* | W-B | J2-11 | Incr. Spinner Value |
| 5 | W-G | J2-12 | Spinner |
| 6 | BLU-W | J3-14 | Credit Button |
| 7 | BLU-O | J3-15 | Tilt |
| 8* | -O- | J2-15 | Left & Right Bottom Gate |
| 9 | BRN | J2-8 | Flipper Time Check |
| 10* | GREY | J2-9 | Stand Up Target "R2" |
| 11* | W-O | J2-10 | Stand Up Target "O1" |
| 12* | W-B | J2-11 | Stand Up Target "T" |
| 13* | W-G | J2-12 | Stand Up Target "I" |
| 14* | W-BRN | J2-13 | Stand Up Target "B" |
| 15* | BRN-Y | J2-14 | Stand Up Target "R2" |
| 16* | -O- | J2-15 | Stand Up Target "O1" |
| 17 | BRN | J2-8 | Lower Rotor |
| 18* | GREY | J2-9 | Ball Lane |
| 19 | W-O | J2-10 | L. Bank Left |
| 20 | W-B | J2-11 | L. Bank Mid. |
| 21 | W-G | J2-12 | L. Bank Right |
| 22 | W-BRN | J2-13 | R. Bank Left |
| 23 | BRN-Y | J2-14 | R. Bank Mid. |
| 24 | -O- | J2-15 | R. Bank Right |
| 25 | BRN | J2-8 | Upper Rotor |
| 26 | GREY | J2-9 | Drop Target "R2" |
| 27 | W-O | J2-10 | Drop Target "O1" |
| 28 | W-B | J2-11 | Drop Target "T" |
| 29 | W-G | J2-12 | Drop Target "I" |
| 30 | W-BRN | J2-13 | Drop Target "B" |
| 31 | BRN-Y | J2-14 | Drop Target "R2" |
| 32 | -O- | J2-15 | Drop Target "O1" |
| 33 | BRN | J2-8 | Out Hole Right |
| 34 | GREY | J2-9 | Out Hole Left |
| 35 | W-O | J2-10 | Ball Holder |
| 36 | W-B | J2-11 | N/U |
| 37* | W-G | J2-12 | Top Left Bumper |
| 38* | W-BRN | J2-13 | Top Right Bumper |
| 39* | BRN-Y | J2-14 | Bottom Left Bumper |
| 40* | -O- | J2-15 | Bottom Right Bumper |

The word spells ORBITOR with the first O at 16 and 32. The rows 11 and 27 print "O1" for the second O, and 15 and 31 print "R2" for the first R. The definition calls them O2 and R1, as Table 8-3 does.

Front door slam switch, drawn beside the table: MPU J4-13, B-O, through the contact to Y-R, SDU J2-7.

## Table 8-3, solenoid identification (PDF 19, printed 18)

| SOL. NO. | TRANS. | JACK | WIRE COLOR | DESCRIPTION |
| --- | --- | --- | --- | --- |
| 1 | Q1 | J2-9 | G-O | Right Drop Target |
| 2 | Q2 | J2-4 | G-BLU | Top Drop Target |
| 3 | Q3 | J2-5 | G-B | Knocker |
| 4 | Q4 | J1-5 | N/U | N/U |
| 5 | Q5 | J2-10 | G-Y | Left Drop Target |
| 6 | Q6 | J2-11 | G-R | Outhole |
| 7 | Q7 | J2-12 | R-Y | Multi-Ball Holder |
| 8 | Q8 | J5-10 | N/U | N/U |
| 9 | Q9 | J5-9 | R-BLU | Drop Target "B" |
| 10 | Q10 | J5-15 | O-W | Drop Target "I" |
| 11 | Q11 | J5-14 | O-B | Drop Target "O2" |
| 12 | Q12 | J5-13 | O-G | Drop Target "T" |
| 13 | Q13 | J5-12 | B-Y | Drop Target "O1" |
| 14 | Q14 | J5-11 | B-G | Drop Target "R1" |
| 15 | Q15 | J1-8, 9 | 8G, 9-0 | Flipper Enable Relay |
| 16 | Q16 | J5-8 | G-W | Drop Target "R2" |
| 17 | Q17 | N/U | N/U | N/U |
| 18 | Q18 | J2-15 | R-W | Rotor Wheel Enable Relay |
| 19 | Q19 | J2-8 | N/U | N/U |

The diagram beside the table feeds +43 VDC from T.A. J1-6 through the playfield fuse and each solenoid, with an IN4004 across it, to the S.D.U.

## Lamp table (PDF 31, drawing 34D-431-S), in printed order

| DESCRIPTION | WIRE COLOR | JACK LDA | PIN NO. | TRANSISTOR | I.C. | PIN | CODE |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S.U. TARGET "O" | BLU-R | J1 | 18 | Q14 | U1 | 11 | 0000 |
| S.U. TARGET "R" | O-R | J1 | 1 | Q29 | U2 | 11 | 0000 |
| S.U. TARGET "B" | BLU-Y | J3 | 26 | Q36 | U3 | 11 | 0000 |
| S.U. TARGET "I" | W-BLU | J3 | 1 | Q57 | U4 | 11 | 0000 |
| S.U. TARGET "O" | GREY-B | J1 | 9 | Q27 | U2 | 9 | 0001 |
| S.U. TARGET "R" | R-Y | J3 | 25 | Q38 | U3 | 9 | 0001 |
| RIGHT BANK L. DROP TARGET | BLU-W | J3 | 12 | Q50 | U4 | 9 | 0001 |
| RIGHT BANK MID. DROP TARGET | G-R | J1 | 17 | Q13 | U1 | 10 | 0010 |
| RIGHT BANK R. DROP TARGET | B-G | J1 | 8 | Q28 | U2 | 10 | 0010 |
| LEFT BANK L. DROP TARGET | BLU-O | J3 | 19 | Q44 | U3 | 10 | 0010 |
| LEFT BANK MID. DROP TARGET | W-B | J3 | 15 | Q51 | U4 | 10 | 0010 |
| LEFT BANK R. DROP BANK | BRN-BLU | J1 | 23 | Q8 | U1 | 8 | 0011 |
| LEFT SPECIAL BY RIGHT DROP BANK | R-G | J1 | 14 | Q9 | U1 | 7 | 0100 |
| GREEN SHOOT AGAIN | Y-BLU | J1 | 2 | Q34 | U2 | 7 | 0100 |
| SPECIAL DROP TARGET | O | J3 | 3 | Q60 | U4 | 6 | 0101 |
| S.U. TARGET "T" | O-W | J1 | 19 | Q12 | U1 | 9 | 0001 |
| SHOOT AGAIN (BACK BOX) | BRN-B | J2 | 23 | Q15 | U2 | 14 | 1100 |
| 3000/SPIN BY SPINNER | BRN-B | J1 | 24 | Q1 | U1 | 18 | 1000 |
| 3000/SPIN BY SPINNER | PUR-W | J1 | 5 | Q24 | U2 | 18 | 1000 |
| 3000/SPIN BY SPINNER | G-B | J3 | 21 | Q42 | U3 | 18 | 1000 |
| MULTIPLIER 1X | O-B | J3 | 10 | Q56 | U4 | 18 | 1000 |
| MULTIPLIER 2X | B-BLU | J1 | 25 | Q2 | U1 | 17 | 1001 |
| MULTIPLIER 3X | B-O | J1 | 11 | Q17 | U2 | 17 | 1001 |
| MULTIPLIER 4X | W-O | J3 | 20 | Q41 | U3 | 17 | 1001 |
| MULTIPLIER 5X | R-BLU | J3 | 18 | Q46 | U4 | 17 | 1001 |
| SHOOT AGAIN | GREY-R | J1 | 26 | Q3 | U1 | 20 | 1010 |
| EXTRA BALL | GREY-R | J2 | 21 | Q3 | U1 | 20 | 1010 |
| HIGH SCORE TO DATE | GREY-O | J2 | 22 | Q16 | U1 | 14 | 1100 |
| GAME OVER & HIGH GAME TO DATE | GREY-W | J2 | 11 | Q33 | U3 | 14 | 1100 |
| TILT | GREY-B | J2 | 10 | Q47 | U4 | 14 | 1100 |
| 100th GAME | O | J2 | 20 | Q18 | U2 | 13 | 1100 |
| 100th GAME | Y | J2 | 6 | Q30 | U3 | 13 | 1100 |
| EXTRA BALL SPECIAL | R-W | J2 | 14 | Q6 | U1 | 16 | 1110 |
| MATCH | GREY-Y | J2 | 1 | Q45 | U4 | 16 | 1110 |

The table has no row for the six bulbs that light the ball's path ([films](films.md)). Both 100th-game rows print code 1100 although pin 13 is the 1101 output.

## Table 7-2, option switches (PDF 8, printed 7)

| Switches | Option | Settings |
| --- | --- | --- |
| 32, 31 | Special Award | None OFF OFF; X Ball ON OFF; 100K OFF ON; Replay ON ON |
| 30 | Special Limit | 1/Game ON; 1/Ball OFF |
| 29 | Reset the Multiplier Lights | Yes ON; No OFF |
| 28 to 25 | Coin Chute #3 | See Catalog Or Label On Side Of Cabinet |
| 24 | Extra Ball | Yes ON; No OFF |
| 23 | Add-A-Ball | ON; OFF |
| 22 | Add-A-Ball Limit | 5 ON; 3 OFF |
| 21 | Match Feature | ON; OFF |
| 20 | Display Credits | ON; OFF |
| 19, 18 | Awarded Maximum Credit | 10 OFF OFF; 15 OFF ON; 25 ON OFF; 40 ON ON |
| 17 | Talking | Yes ON; No OFF |
| 16, 15 | High Game To Date | 0 OFF OFF; 1 OFF ON; 2 ON OFF; 3 ON ON |
| 14, 13 | Green Timing Special (Sec.) | 90 OFF OFF; 120 OFF ON; 150 ON OFF; 180 ON ON |
| 12 to 9 | Coin Chute #2 | |
| 8 | Background Sound | ON; OFF |
| 7 | Balls Per Game | 5 ON; 3 OFF |
| 6 | High Score Feature | Replay ON; X-Ball OFF |
| 5 | 100th Game: Free Credit | Yes ON; No OFF |
| 4 to 1 | Coin Chute #1 | |

PDF 11 (printed 10) gives the Add-A-Ball limit the other way round, 3 with the switch on and 5 with it off.

## Table 4-1, self test (PDF 6, printed 5)

1st push: burn-in test. 2nd: lamp test. 3rd: display test. 4th: solenoid test, "solenoid driver transistor, “Q” number displayed". 5th: switch test, "switch I.D. number appears on display when it is manually closed". Pushes 6 to 22 show the bookkeeping, the last one "Most time on Ball".

## Rules (PDF 10, printed 9)

- TOP SPECIAL: "Lights when 7X Bonus Multiplier is achieved. To collect, ball must go through spinner and light second “R” in ORBITOR in the same shot."
- EXTRA BALL: lights at 5X; the ball must go through the spinner and hit the "T" in the same shot.
- TIME ON ONE BALL: "Beating high time awards Special".
- RIGHT BANK SPECIAL: "Light Orbitor to light special then hit middle drop target to collect."
- MULTI-BALL: "Releases ball when 7 top drop targets are down."
- LEFT AND RIGHT SIDE GATES: "Side gates will drop Orbitor drop target in order."
- ADVANCE BONUS MULTIPLIER: by the top bank, by lighting O, B, T, R or R, I, O, or by the left or right bank.
- SPINNER: 1,000, raised to 3,000, 6,000 and 9,000 by the upper left target or by lighting all drop target lights.
- ROTOR WHEEL: 1,000.
- 100th QUARTER FEATURE.
- MINIMUM GAME FEATURE: "Awards free ball until minimum time of game is used up."

## Parts (PDF 14, 16 and 17)

Coils: 7-bank reset B-24-1600; 3-bank resets B-27-2300; flippers J-25-475/34-4500; Ball Ejector Release J-28-2300; Ball Trap N-26-1200; knocker N-26-1200; drop target trips C1-31-1600, seven. The coils on photographs of the target bank are marked C1-31-1800.

Assemblies: motor assemblies C-2152 (clockwise) and C-2153 (counter-clockwise); motor wheel 7A-147; drive cleat 1A-2098; two optic boards A-2119; drop target banks D-2140-3-A1 (left), D-2140-3-B1 (right) and D-2184-7A (top); stand-up targets B-2186 (top) and B-2192 (upper left); lane gate A-2181; spinner A-563-4; up-ramp gate A-2216; ball shooter light indicator A-890; clear playfield 4D-440; substrate 4D-441; light housing B-2182; bulbs #44, 8A-101.
