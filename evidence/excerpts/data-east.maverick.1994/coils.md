# Maverick coils and flash lamps (manual tables and wiring diagrams)

Source: `Data_East_1994_Maverick_The_Movie_Game_Manual_with_paginated_schematics_OCR_searchable.pdf` (SHA-256 `427ff90b5c865d2feefac0261ccd39f3972c48d23e2f2055d062ee1672a50675`): PDF page 38 (printed 34, coil and flash lamp locations), PDF page 39 (printed 35, driver and flipper tables), PDF page 40 (printed 36, coil and flash lamp wiring), PDF page 74 (printed 70, cabinet wiring), PDF page 75 (printed 71, backbox wiring), PDF page 82 (printed 78, CPU logic sheet 2), PDF pages 76-77 (printed 72-73, playfield coil/flashlamp and special coil wiring).

Conventions: a cell printed on two lines is joined with one space. Where one printed cell spans two rows its value stands in the first row and the second carries `[merged with row above]`; nothing else is repeated. Spelling and spacing are as printed.

## Driver table (PDF page 39)

Title: "Switched, CPU Controlled Auxillary & Constant Power Solenoids".

| Coil No. | Coil or Flashlamp Description | Drive Transistor (D.T.) | On Which Board? | D.T. Control Line | D.T. Control Line Connect | Power Line | Power Line Connection | Power Description | Coil or Flash Type |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1L | Coil: 4-Ball Assembly Lockout | Q46 | CPU | VIO-BRN | PPB J 2-1 | BRN | PPB J 6-1, 2 | 32v L | 25-1240 |
| 1R | Flashlamp: X4 P/F, Insert X0 Skill Shot Flash | [merged with row above] | [merged with row above] | BLK-BRN | PPB J 9-1 | ORN | PPB J 6-4, 5 | 32v R | Bulb #89 |
| 2L | Coil: Ball Release (Eject) | Q45 | CPU | VIO-RED | PPB J 2-2 | BRN | PPB J 6-1, 2 | 32v L | 23-800 |
| 2R | Flashlamp: X4 P/F, Insert X0 Jokers Flash | [merged with row above] | [merged with row above] | BLK-RED | PPB J 9-2 | ORN | PPB J 6-4, 5 | 32v R | Bulb #89 |
| 3L | Coil: Skill Shot Launch 50v | Q5 | PPB | VIO-ORN | PPB J 8-2 | YEL/VIO | PPB J 7-8 | 50v L | 23-800 |
| 3R | Flashlamp: X3 P/F, Insert X1 Turbo Bumpers Flash | Q44 | CPU | BLK-ORN | PPB J 9-3 | ORN | PPB J 6-4, 5 | 32v R | Bulb #89 |
| 4L | Coil: 5-Bank Autodrop Down | Q43 | CPU | VIO-YEL | PPB J 2-4 | BRN | PPB J 6-1, 2 | 32v L | 32-1800 |
| 4R | Flashlamp: X3 P/F, Insert X1 Paddle Wheel Flash | [merged with row above] | [merged with row above] | BLK-YEL | PPB J 9-4 | ORN | PPB J 6-4, 5 | 32v R | Bulb #89 |
| 5L | Coil: 5-Bank Drop Target | Q4 | PPB | VIO-GRN | PPB J 8-4 | YEL/VIO | PPB J 7-8 | 50v L | 23-700 |
| 5R | Flashlamp: X2 P/F, Insert X2 Lower Left Flash | Q42 | CPU | BLK-GRN | PPB J 9-5 | ORN | PPB J 6-4, 5 | 32v R | Bulb #89 |
| 6L | Coil: 3-Bank Drop Target | Q3 | PPB | VIO-BLU | PPB J 8-7 | YEL/VIO | PPB J 7-8 | 50v L | 23-800 |
| 6R | Flashlamp: X2 P/F, Insert X2 Right Drop Target Flash | Q41 | CPU | BLK-BLU | PPB J 9-6 | ORN | PPB J 6-4, 5 | 32v R | Bulb #89 |
| 7L | Coil: 4-Bank Drop Target | Q40 | CPU | VIO-BLK | PPB J 2-8 | BRN | PPB J 6-1, 2 | 32v L | 23-700 |
| 7R | Flashlamp: X1 P/F, Insert X3 3-Bank Drop Target Flash | [merged with row above] | [merged with row above] | BLK-VIO | PPB J 9-7 | ORN | PPB J 6-4, 5 | 32v R | Bulb #89 |
| 8L | Coil: Knocker 32v (In Cabinet) | Q39 | CPU | VIO-GRY | PPB J 2-8 | BRN | PPB J 6-1, 2 | 32v L | 23-800 |
| 8R | Flashlamp: X2 P/F, Insert X2 Lower Left 5-Bank D.T. Flash | [merged with row above] | [merged with row above] | BLK-GRY | PPB J 9-8 | ORN | PPB J 6-4, 5 | 32v R | Bulb #89 |
| 09 | Coil: Plastic Ramp Diverter | Q30 | CPU | BRN-BLK | CPU CN 12-1 | RED | PS CN 3-6,7 | 32v | 32-1800 |
| 10 | Coil: Located on PPB In Backbox Left & Right Relay | Q29 | CPU | BLK-RED | CPU CN 12-5 | RED | PS CN 6-7 | 32v | 24v DC 10A DPDT |
| 11 | Coil: Located on Power Supply Bd. G.I. Relay | Q28 | CPU | BRN-ORN | CPU CN 12-4 | RED | PS CN 3-6,7 | 32v | 24v DC 10A DPDT |
| 12 | Coil: Riverboat Post Ball Lock Assembly | Q27 | CPU | BRN-YEL | CPU CN 12-5 | RED | PS CN 3-6,7 | 32v | 27-1500 |
| 13 | Coil: 5-Bank Lower Left Drop Target | Q26 | CPU | BRN-GRN | CPU CN 12-6 | RED | PS CN 3-6,7 | 32v | 23-700 |
| 14 | Coil: Upper VUK 50v | Q25/Q3 | PPB | BRN-BLU | PPB J 8-7 | VIO-YEL | PPB J 7-3 | 50v | 25-1240 |
| 15 | Coil: Upper Left Wheel Ball Deflector | Q24 | CPU | BRN-VIO | CPU CN 12-8 | RED | PS CN 3-6,7 | 32v | 27-1500 |
| 16 | Coil: Paddle Wheel | Q23 | CPU | BRN-GRY | CPU CN 12-9 | RED | PS CN 3-6,7 | 32v | Relay |
| 17 | Coil: Left Turbo Bumper | Q11 | CPU | BLU-BRN | CPU CN 19-7 | RED | PS CN 3-6 | 32v | 23-700 |
| 18 | Coil: Center Turbo Bumper | Q9 | CPU | BLU-RED | CPU CN 19-4 | RED | PS CN 3-6 | 32v | 23-700 |
| 19 | Coil: Right Turbo Bumper | Q8 | CPU | BLU-ORN | CPU CN 19-3 | RED | PS CN 3-6 | 32v | 23-700 |
| 20 | Coil: Left Slingshot | Q10 | CPU | BLU-YEL | CPU CN 19-6 | RED | PS CN 3-6 | 32v | 23-800 |
| 21 | Coil: Right Slingshot | Q12 | CPU | BLU-GRN | CPU CN 19-8 | RED | PS CN 3-6 | 32v | 23-800 |
| 22 | Coil: Laser Kick 50v | Q13/Q1 | PPB | BLU-BLK | CPU CN 19-9 | VIO-YEL | PS CN 3-6 | 50v | 23-800 |

## Flipper Solenoids table (PDF page 39)

| SSFB No. | Flipper Coil | Cabinet Switch | Switch Drive | Switch Return | E.O.S. | GND | Flipper 50vDC Power | Flipper 8vAC Hold | Flipper Coil Output |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SSFB 1 | Lwr. Rt. Flipper 23-900 BLU/YEL ORN/VIO | BLU-VIO SSFB CN1-7 | GRN-GRY CPU CN8-9 TO SSFB CN1-4 | WHT-GRY CPU CN10-1 TO SSFB CN1-3 | BRN-VIO RT. EOS SW. TO CN1-1 | BLK CPU CN5 TO CN1-6 | BLK-WHT PPB J7-1, -5 to SSFB CN2-8, -9 | GRY-GRN-GRY P/S CN1-10, -11, to SSFB CN2-7, -8 | 50v Q2, Q3; 8vAC SR1; CN2-7, 8 |
| SSFB 1 | Lwr. Lt. Flipper 23-900 GRY/YEL ORN/GRY | BLU-GRY SSFB CN1-11 | GRN-GRY CPU CN8-9 TO SSFB CN1-4 | WHT-VIO CPU CN10-2 TO SSFB CN1-5 | BRN-GRY LT. EOS SW. TO CN1-9 | BLK CPU CN5 TO CN1-6 | BLK-WHT PPB J7-1, -5 to SSFB CN2-8, -9 | GRY-GRN-GRY P/S CN1-10, -11, to SSFB CN2-7, -8 | 50v Q10, Q9; 8vAC SR2; CN2-4, 5 |
| SSFB 1 | Upr. Rt. Flipper 23-900 BLU/YEL ORN/GRY | GRY-VIO SSFB CN1-12 | GRN-GRY CPU CN8-9 TO SSFB CN1-4 | WHT-GRY CPU CN10-2 TO SSFB CN1-10 | Not Used | BLK CPU CN5 TO CN1-6 | BLK-WHT PPB J7-1, -5 to SSFB CN2-8, -9 | GRY-GRN-GRY P/S CN1-10, -11, to SSFB CN2-7, -8 | 50v Q16, Q15; 8vAC SR3; CN2-1, 2 |

## Location legend (PDF page 38)

| No. | Text as printed |
| --- | --- |
| 1L | 4-Ball Ass'y Lockout |
| 1R | Skill Shot Flash |
| 2L | Ball Release (Eject) |
| 2R | Jokers Flash |
| 3L | Skill Shot Launch 50v |
| 3R | Turbo Bumpers Flash |
| 4L | 5-Bank Autodrop Down |
| 4R | Paddle Wheel Flash |
| 5L | 5-Bank Autodrop Reset Up |
| 5R | Lower Left Flash |
| 6L | 3-Bank Drop Target |
| 6R | Right Drop Target Flash |
| 7L | 4-Bank Drop Target |
| 7R | 3-Bank D.T. Flash |
| 8L (shaded) | Knocker 32v |
| 8R | Lwr. LT 5-Bank DT Flash |
| 09 | Platic Ramp Diverter |
| 10 (shaded) | Left/Right (A/B) Relay |
| 11 (shaded) | G.I. Relay |
| 12 | Ball Lock Assembly |
| 13 | 5-Bank Lwr. Left D.T. |
| 14 | Upper VUK 50v |
| 15 | Upr. Left Ball Deflector 50v |
| 16 | Paddle Wheel |
| 17 | Left Turbo Bumper |
| 18 | Bottom Turbo Bumper |
| 19 | Right Turbo Bumper |
| 20 | Left Slingshot |
| 21 | Right Slingshot |
| 22 | Laser Kick 50v |

"Note: Shaded areas not shown on Diagrams. G.I. General Illumination Lamps". The introduction says the Left/Right relay on the PPB board "is used in conjunction with drives 1 through 8 to switch +32 volts between coils or flash lamps".

## Location drawings (PDF page 38)

- Playfield balloons and what each points at: 1R four sockets at the skill shot lane, two inboard and two in the lane; 2R four at the right ramp and the upper right corner; 3R two arrow ends among the turbo bumpers, where the driver table and the wiring sheets count three playfield sockets; 4R four arrows at the upper left corner, one of them ending at the top edge, although the driver table counts three on the playfield; 5R two along the lower left 5-bank; 6R two, one above the right 4-bank and one in the lower playfield at the right; 7R one behind the center 3-bank, its leader running into the filled flash symbol there; 8R two, one at the upper left and one in the lower playfield at the left.
- Two balloons are misprinted. The coil behind the center 3-bank carries "3L", which the drawing also uses for the skill shot launcher; the 3-bank is 6L. The Laser Kick under the arch carries "21", which the drawing also uses for the right slingshot; the Laser Kick is 22. Neither 6L, 22 nor 09 has a balloon of its own.
- Backbox drawing "Backbox Flash Lamps": 3R x1 (ORG, BLK/ORG), 4R x1 (ORG, BLK/YEL), 5R x2 (ORG, BLK/GRN), 6R x2 (ORG, BLK/BLU), 7R x3 (ORG, BLK/VIO), 8R x2 (ORG, BLK/GRY), and 36 G.I. sockets, with the wire pairs BRN with WHT/BRN and GRN with WHT/GRN printed beside four of them.

## Wiring diagrams against the driver table (PDF pages 40, 74, 76, 77)

- PPB J2 pins: PDF page 40 numbers the eight L-side lines 1-8 like the coils (5L on 5, 6L on 6, 7L on 7, 8L on 8). PDF pages 75 and 76 number the same header with its key (1 N.C., 2 = 8L, 3 = 7L, 4 KEY, 5 = 6L, 6 = 5L, 7 = 4L, 8 = 3L, 9 = 2L, 10 = 1L), and PDF page 74 agrees for the knocker on 2. The driver table prints J 2-1, 2-2 and 2-4 like PDF page 40, and J 2-8 for both 7L and 8L.
- PPB J9 pins: the driver table and PDF page 40 number the R-side lines 1-8 like the coils. PDF pages 75 and 76 print 1-3 N.C., 4 KEY, 5 BLK/BRN, 6 BLK/RED, 7 BLK/ORG, 8 BLK/YEL, 9 BLK/GRN, 10 BLK/BLU, 11 BLK/VIO, 12 BLK/GRY and 13-15 N.C.
- 5L and 6L: both coil diagrams draw them from CPU Q42 and Q41 straight through the PPB (VIO/GRN and VIO/BLU) to coils on the +32VL BRN bus, labelled "TOP LEFT 5 BANK DT RESET 23-700" and "3 BANK DROP TARGET 23-800" on PDF page 40. PDF page 76 marks PPB Q4 and Q2 N.C. (NOT USED) and feeds Q3 from WHT/BLU, the up-kicker's drive. The driver table's 50v PPB cells for these two rows (Q4, J 8-4 and Q3, J 8-7, YEL/VIO) describe circuits those diagrams do not wire.
- 7L: both diagrams put it on BRN +32VL, like the table.
- 3L: "BALL LAUNCH 23-800", CPU Q44 to PPB Q5 over WHT/ORG, then VIO/ORG to the coil, fed YEL/VIO +50V from PPB J7-8/9, as in the table.
- 9: labelled "RIGHT RAMP DIVERTER 32-1800"; 12 "RIVERBOAT POST 27-1500"; 13 "5 BANK DROP TARGET 23-700"; 15 "WHEEL DIVERTER 27-1500".
- 1L: labelled "4 BALL LOCK OUT" on PDF page 40 and "6 BALL LOCK OUT" on PDF page 76.
- 10: the diagrams take the relay from CPU CN12-2 with RED/WHT power from PS CN3-5; the table prints CPU CN 12-5 (also the pin of row 12) and PS CN 6-7.
- 14: CPU Q25 (CN12-7) drives PPB Q3 over WHT/BLU on J8-6; Q3 leaves on J8-7 as BRN/BLU; the coil is fed VIO/YEL +50V from PPB J7-3.
- 16: the driver pulls in a relay board that switches 25/28 VAC to the paddle wheel motor.
- 17-19: PDF page 77 prints 23-800 for the three turbo bumpers; the table prints 23-700. PDF page 44 (printed 40), item 8, lists "Turbo Bumper Asm. (Qty. 3)" 500-5227-02, and PDF page 57 (printed 53) draws that assembly with a coil marked 23-700, item 12 "Coil 23-700, incl. Coil Sleeve" 090-5022-02.
- 22: CPU Q13 (CN19-9) drives PPB Q1 over WHT (J8-11); the coil is wired BLU/BLK to J8-12 and fed VIO/YEL +50VDC from PPB J7-3. The table prints PS CN 3-6, the 32v pin of the rows above.
- 6R, 7R, 8R: PDF page 76 prints "(1) RIGHT DROP TARGET (3) INSERT" for 6R, "(3) 3 BANK DROP TARGET" for 7R and two plus two for 8R, with 6R and 8R built from three No. 89 and one No. 906; the table and PDF page 40 print 2+2, 1+3 and 2+2.
- PDF page 75 names the R-side loads "(4) SKILL SHOT", "(4) JOKERS", "(3) TURBO BUMPERS (1) INSERT", "(3) PADDLE WHEEL (1) INSERT", "(2) LOWER LEFT (2) INSERT", "(2) RIGHT DT (2) INSERT", "(1) 3 BANK DT (3) INSERT" and "(2) 5 BANK DT (2) INSERT", the driver table's split.
- PDF page 75 prints PPB J8 as 1 WHT/ORG and 2 VIO/ORG "BALL LAUNCH", 3 WHT/BLU and 4 BRN/BLU "UPPER VUK", 5 KEY, 6 and 7 N.C. "NOT USED", 8 KEY, 9 and 10 N.C. "NOT USED", 11 WHT and 12 BLU/BLK "LASER KICK". The driver table and PDF pages 40 and 76 put the up-kicker on J8-7.
- PDF page 77 names the special solenoids: SP1 RIGHT TURBO BUMPER (SW.SOL DRIVE 1 Q8, CN19-3), SP2 CENTER TURBO BUMPER (2 Q9, CN19-4), SP3 LEFT SLINGSHOT (3 Q10, CN19-6), SP4 LEFT TURBO BUMPER (4 Q11, CN19-7), SP5 RIGHT SLINGSHOT (5 Q12, CN19-8) and SP6 LASER KICK (6 Q13, CN19-9).
- G.I.: PS relay 11 switches the 6.3 VAC strings. The playfield strings are YEL with WHT-YEL and VIO with WHT-VIO (PDF page 79), the backbox strings BRN and GRN, and the coin door taps YEL/RED from PS J7-4 for two lamps (PDF page 74).
- PDF page 74 (cabinet) draws the knocker between PPB J6-1 (BRN, +32VL) and PPB J2-2 (VIO/GRY, "COIL DRIVE 8L Q39"), in the reversed J2 numbering above. It also prints a SHAKER MOTOR BD on PPB J8-12 "SOLENOID DRIVE 16", an option this game's driver table does not list.
- PDF page 74 also draws a "PRINTER BOARD" whose CN1 pins 1-3 and 5-9 (ORG/BRN, ORG/RED, ORG/BLK, ORG/YEL, ORG/GRN, ORG/BLU, ORG/VIO, ORG/GRY; pin 4 KEY) are "DATA LINES CPU CN3/1-9", with control lines from CPU CN1/6 "PRINTER CONTROL", CN1/5 "PRINTER STROBE", CN2/1 "ENABLE" and CN3/11 "CN2 PRINTER BUSY", and a coin meter whose strobe is CPU CN3/10.
- PDF page 82 (CPU logic, sheet 2) takes PIA 11B port B to CN3: PB0 pin 9, PB1 pin 8, PB2 pin 7, PB3 pin 5, PB4 pin 4, PB5 pin 3, PB6 pin 2 and PB7 pin 1; pin 6 is the key, and pins 10 (CB2), 11 (CA2) and 12 are N.C.
- PDF page 74 draws the cabinet button lamps on other matrix pins than the lamp chart: CREDIT BUTTON on LAMP RETURN 9 (RED/GRY, CPU CN6-9) and LAMP DRIVE 2 (YEL/RED, CN7-2), BUY A BALL on LAMP RETURN 3 (RED/ORG, CN6-3) and LAMP DRIVE 4 (YEL/BLK, CN7-4).

## Cabinet flipper switches and the solid state flipper board (PDF pages 43, 74, 94, 95)

- PDF page 43 cabinet parts: item 14 "Flipper Switch, Left" 180-5122-01; item 15 "Flipper Switch, Right (Top/Bottom)" 180-5048-00; item 25 "Solid State 3-Flipper Board (SSFB)" 520-5076-00.
- PDF page 74 draws three open contacts with one common side on BLK, PS J3 pins 1-4 GND. RIGHT FLIPPER SWITCH BLU/VIO to FLIPPER BD 1 CN1-7; UPPER RIGHT FLIPPER SWITCH GRY/VIO to FLIPPER BD 2 CN1 "1/7"; LEFT FLIPPER SWITCH BLU/GRY to FLIPPER BD 2 CN1-10. The E.O.S. lines are BRN/VIO (right, CN1-1) and BRN/GRY (left, CN1-9).
- PDF page 94: "Check for a good Ground Connection to Flipper Cabinet Switch (Black Wires)"; "Check Flipper Switch mounted on side of cabinet. (Normally Open (NO) Switch)"; "one side of the Flipper Cabinet Switch is connected to ground (BLK-Wire), the other side (BLU-VIO Wire) is connected to the flipper switch input on the S.S.F.B. connector CN1 which enables your 9 Volt DC holding voltage and is connected in series to the E.O.S. switch which is a normally closed switch."
- PDF page 95 SSFB connector CN1: 1 END OF STROKE "A", 2 KEY, 3 SWITCH RETURN "A", 4 SWITCH DRIVE, 5 SWITCH RETURN "B", 6 GROUND, 7 FLIPPER SWITCH "A", 8 +5V DC, 9 END OF STROKE "B", 10 SWITCH RETURN "C", 11 FLIPPER SWITCH "B", 12 FLIPPER SWITCH "C". Transistors Q5, Q7 and Q13 connect SWITCH DRIVE to returns A, B and C.

## Connector disagreements (PDF pages 40, 76, 85)

- +32VL BRN: PDF page 40 prints PPB J6 pins 2 and 3; PDF page 76 prints "+32VL PPB J6-2/1" and draws J6 pins 1, 2 and 3 as BRN.
- G.I. relay: PDF page 40 draws BRN/ORG to PS CN7-1 and the 32v line to CN7-3; PDF page 76 draws them the other way round. PDF page 85 (power supply board 520-5047-03) connects CN7-3 to the cathode of diode D1 across relay RY1 and CN7-1 to its anode.
- PDF page 76, 5R: "(2) LOWER LEFT (2) INSERT", "(4) NO. 89", four bulbs drawn on BLK/GRN.
