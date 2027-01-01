# Spy Hunter lamp driver outputs

Sources: schematics PDF sheet 9, the lamp driver A5 schematic W-1182 (decoder, SCR and connector of each output); 20, the driver list with the function, pin and wire of each SCR; 7 and 8, the back box sheet M051-00A17-A002 and the playfield sheet M051-00A17-A003; 3, 4, 18 and 19, the two lamp boards under the playfield.

The public column is not printed: public = 16 × decoder + output + 1, with U1 as decoder 0. Output 15 of each decoder is not connected, so 16, 32, 48 and 64 have no lamp.

| public | decoder output | SCR | connector | wire | printed on the driver list | remark |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | U1:0 | A5Q14 | A5J1-18 | 58 | WEAPONS 90K |  |
| 2 | U1:1 | A5Q12 | A5J1-19 | 60 | WEAPONS SPCL |  |
| 3 | U1:2 | A5Q13 | A5J1-17 | 57 | WEAPONS SPCL |  |
| 4 | U1:3 | A5Q8 | A5J1-23 | 12 | OUTHOLE 2X |  |
| 5 | U1:4 | A5Q9 | A5J1-14 | 67 | SKILL 10K |  |
| 6 | U1:5 | A5Q10 | A5J1-15 | 13 | WEAPONS X BALL | wire 31 on the back box sheet |
| 7 | U1:6 | A5Q11 | A5J1-16 | 15 | AGENT GK "N" |  |
| 8 | U1:7 | A5Q4 | A5J1-28 | 78 | SPINNER MATCH 25K | wire 70 on the driver list |
| 9 | U1:8 | A5Q1 | A5J1-24 | 50 | SPINNER MATCH 125K |  |
| 10 | U1:9 | A5Q2 | A5J1-25 | 75 | AGENT BONUS 70K |  |
| 11 | U1:10 | A5Q3 | A5J1-26 | 91 | SPSA PLAYFIELD | second branch: J2-21, wire 47, SPSA BACK BOX |
| 12 | U1:11 | A5Q7 | A5J1-27 | 53 | SHOT "S" |  |
| 13 | U1:12 | A5Q16 | A5J2-22 | 62 | BALL IN PLAY |  |
| 14 | U1:13 | A5Q5 | A5J2-16 | 34 | DROP TARGET BONUS 10K |  |
| 15 | U1:14 | A5Q6 | A5J2-14 | 12 | DROP TARGET BONUS 50K |  |
| 17 | U2:0 | A5Q29 | A5J1-1 | 41 | LT MISSLE |  |
| 18 | U2:1 | A5Q27 | A5J1-9 | 43 | OIL LT |  |
| 19 | U2:2 | A5Q28 | A5J1-8 | 51 | SMOKE LT |  |
| 20 | U2:3 | A5Q35 | A5J1-3 | 45 | OUTHOLE 3X |  |
| 21 | U2:4 | A5Q34 | A5J1-2 | 52 | SKILL 25K |  |
| 22 | U2:5 | A5Q22 | A5J1-10 | 32 | AGENT GK "A" | wire 23 on the driver list |
| 23 | U2:6 | A5Q26 | A5J1-7 | 34 | AGENT GK "T" |  |
| 24 | U2:7 | A5Q25 | A5J1-6 | 94 | SPINNER MATCH 50K |  |
| 25 | U2:8 | A5Q24 | A5J1-5 | 48 | SPINNER MATCH 150K |  |
| 26 | U2:9 | A5Q17 | A5J1-11 | 65 | AGENT BONUS 140K |  |
| 27 | U2:10 | A5Q23 | A5J2-8 | 82 | MATCH BACK BOX | the driver list gives the other branch, J1-4 with wire 35, which the back box sheet prints N/U |
| 28 | U2:11 | A5Q21 | A5J1-12 | 61 | SHOT "H" |  |
| 29 | U2:12 | A5Q15 | A5J2-23 | 97 | HIGH SCORE BACK BOX |  |
| 30 | U2:13 | A5Q18 | A5J2-20 | 98 | DROP TARGET BONUS 20K |  |
| 31 | U2:14 | A5Q19 | A5J2-15 | 23 | DROP TARGET BONUS 60K |  |
| 33 | U3:0 | A5Q36 | A5J3-26 | 43 | MID MISSLE |  |
| 34 | U3:1 | A5Q38 | A5J3-25 | 36 | OIL MID |  |
| 35 | U3:2 | A5Q44 | A5J3-19 | 67 | SMOKE MID |  |
| 36 | U3:3 | A5Q49 | A5J3-17 | 13 | OUTHOLE 4X |  |
| 37 | U3:4 | A5Q48 | A5J3-16 | 25 | SKILL 50K |  |
| 38 | U3:5 | A5Q37 | A5J3-23 | 98 | AGENT GK "G" 1ST |  |
| 39 | U3:6 | A5Q32 | A5J3-27 | 40 | AGENT GK "G" 2ND |  |
| 40 | U3:7 | A5Q20 | A5J1-13 | 30 | SPINNER MATCH 75K |  |
| 41 | U3:8 | A5Q42 | A5J3-21 | 64 | SPINNER MATCH 200K |  |
| 42 | U3:9 | A5Q41 | A5J3-20 | 78 | AGENT BONUS SPCL |  |
| 43 | U3:10 | A5Q40 | A5J3-22 | 23 | BOOP BALL ARROW |  |
| 44 | U3:11 | A5Q39 | A5J3-24 | 72 | SHOT "O" |  |
| 45 | U3:12 | A5Q33 | A5J2-11 | 95 | GAME OVER BACK BOX |  |
| 46 | U3:13 | A5Q30 | A5J2-6 | 85 | DROP TARGET BONUS 30K |  |
| 47 | U3:14 | A5Q31 | A5J2-2 | PINK | DROP TARGET BONUS 70K |  |
| 49 | U4:0 | A5Q57 | A5J3-1 | 10 | RT MISSLE |  |
| 50 | U4:1 | A5Q50 | A5J3-12 | 21 | OIL RT |  |
| 51 | U4:2 | A5Q51 | A5J3-15 | 53 | SMOKE RT |  |
| 52 | U4:3 | A5Q54 | A5J3-11 | 92 | OUTHOLE 5X |  |
| 53 | U4:4 | A5Q55 | A5J3-9 | 15 | SPINNER 1K |  |
| 54 | U4:5 | A5Q60 | A5J3-3 | 81 | AGENT GK "E" |  |
| 55 | U4:6 | A5Q59 | A5J3-4 | 14 | AGENT GK "K" |  |
| 56 | U4:7 | A5Q58 | A5J3-2 | 95 | SPINNER MATCH 100K |  |
| 57 | U4:8 | A5Q56 | A5J3-10 | 91 | SPINNER MATCH SPCL | wire 68 on the driver list |
| 58 | U4:9 | A5Q46 | A5J3-18 | 56 | "GI" CONTROL |  |
| 59 | U4:10 | A5Q52 | A5J3-13 | 35 | CREDIT INDICATOR |  |
| 60 | U4:11 | A5Q53 | A5J3-14 | 84 | SHOT "T" |  |
| 61 | U4:12 | A5Q47 | A5J2-10 | 35 | TILT BACK BOX |  |
| 62 | U4:13 | A5Q43 | A5J2-7 | 91 | DROP TARGET BONUS 40K |  |
| 63 | U4:14 | A5Q45 | A5J2-1 | 60 | DROP TARGET BONUS SPCL | the back box sheet prints "DT 10K" at this pin |

Where a remark gives another wire, two sheets disagree on it; they agree on the pin and the lamp. The scan is coarse and some digits are filled in.

"GI" CONTROL (58) drives no lamp but the G.I. flasher ([general illumination](general-illumination.md)).

## Lamps that share an output

The lower lamp board has one line for the insert SPINNER 1,000 and the arrow 25,000 SHOT, both on 53. The auxiliary outputs 83 and 99 feed a value of the Boop-Ball column and an insert of the lower board each ([auxiliary lamp driver](auxiliary-lamp-driver.md)).

## The plug of the drop target lamps

The eight value lamps of the drop targets leave the lamp driver at the back box connector J2 and come to the playfield over a plug of their own, PANEL TO BACKBOX:

| plug pin | from | wire | lamp |
| --- | --- | --- | --- |
| 1 | A5J2-14 | 12 | 15, DROP TARGET BONUS 50K |
| 2 | A5J2-2 | PINK | 47, DROP TARGET BONUS 70K |
| 3 | A5J2-15 | 23 | 31, DROP TARGET BONUS 60K |
| 4 | A5J2-16 | 34 | 14, DROP TARGET BONUS 10K |
| 5 | A5J2-1 | 60 | 63, DROP TARGET BONUS SPCL |
| 6 | A5J2-6 | 85 | 46, DROP TARGET BONUS 30K |
| 7 | A5J2-7 | 91 | 62, DROP TARGET BONUS 40K |
| 8 | A5J2-20 | 98 | 30, DROP TARGET BONUS 20K |
