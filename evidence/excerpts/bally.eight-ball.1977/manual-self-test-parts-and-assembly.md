# Eight Ball - self diagnostic test, Figure II parts lists, assembly adjustments and parts list

Transcribed from the Eight Ball installation and general game operation instructions (`Bally_1977_Eight_Ball_Installation_and_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf`), read from the 300 ppi page scans: PDF pages 17 and 18 (printed pages 13 and 14), PDF page 13 (printed page 9), PDF page 23 (printed page 19) and PDF page 24 (printed page 20).

## Printed page 13, Game Self-Diagnostic Tests

> **1.** Pressing the Self-Test button inside the door initiates the Self-Test routine. See Figures III and IV. All switched lamps flash off and on continuously.
> **2.** Pressing the Self-Test button again causes each digit on each display to cycle from 0 thru 9, and repeat continuously.
> **3.** Pressing the Self-Test button again causes each solenoid to be energized, one at a time, in a continuous sequence. Hold both flipper buttons 'in' during this test. The number appearing on the Player Score displays is the same as the number assigned to the solenoid. [...]
> **4.** Pressing the Self-Test button again causes the MPU to search each switch assembly for stuck contacts. If any are found, the number of the first set encountered is flashed on the Player Score displays. The number remains until the fault is cleared. See Page 17 for help in Stuck Switch identification. Other numbers may follow if more stuck contacts are present. If there are no stuck switches, the Match/Ball in Play display flashes '0.'
> **5.** Pressing the Self-Test button eleven more times causes the MPU to step thru the threshold and bookkeeping functions described previously and finally to repeat the power-up test. [...]

> At power on, the LED on the MPU module flashes once. (Flicker-Flash). After a pause, it flashes six more times and goes out. A power-up tune is played to announce game readiness.

## Printed page 14, FIGURE IV SELF DIAGNOSTIC TEST (flow chart boxes, in order)

| step | box | failure branch |
| --- | --- | --- |
| | ROUTINE MAINTENANCE CHECK | |
| | POWER-UP: TURN OFF POWER TURN ON POWER | |
| | LED ON MODULE A4 FLASHES 7X | NO: SEE SYMPTOM #1, PAGE 15 |
| (1) | PRESS SELF-TEST BUTTON ON INSIDE OF FRONT DOOR TO ENTER LAMP DRIVER MODULE TEST | |
| | ALL FEATURE LAMPS LIGHT, FLASH ON AND OFF? | NO: SEE SYMPTOM #2, PAGE 15 |
| (2) | PRESS SELF-TEST BUTTON (AGAIN) TO ENTER DISPLAY DRIVER MODULE TEST | |
| | ALL DISPLAYS COUNT 000000 to 999999 | NO: SEE SYMPTOM #3, PAGE 15 |
| (3) | PRESS SELF-TEST BUTTON (AGAIN) TO ENTER SOLENOID DRIVER MODULE TEST | |
| | ALL SOLENOIDS \* PULL-IN\*\* IN SEQUENCE? | NO: SEE SYMPTOM #4, PAGE 16 |
| (4) | PRESS SELF-TEST BUTTON (AGAIN) TO ENTER STUCK-SWITCH TEST | |
| | ALL SWITCHES\* OPEN? | NO: SEE SYMPTOM #5, PAGE 16 |
| (5) | PRESS SELF-TEST BUTTON 10X OR TURN POWER OFF AND THEN ON. GAME READY TO PLAY. REPEAT ENTIRE TEST IF REPAIR WAS MADE. | |

> \*SOLENOID AND STUCK-SWITCH NUMBER IS FLASHED ON PLAYER SCORE DISPLAYS AS AN AID IN TROUBLESHOOTING. See page 17.
> \*\*HOLD FLIPPER BUTTONS IN DURING TEST.

Page 13 prints "eleven more times" for the presses after the switch test and Figure IV "10X".

## Printed page 9, #1118-E EIGHT BALL, Figure II

### RUBBER PARTS

| key | part number | size | quantity |
| --- | --- | --- | --- |
| A. | R-521-1 | 1" DIA. | *(blank)* |
| B. | R-521-2 | 1½" DIA. | (3) |
| C. | R-521-3 | 2" DIA. | *(blank)* |
| D. | R-521-4 | 2½" DIA. | (2) |
| E. | R-521-5 | 3" DIA. | *(blank)* |
| F. | R-243 | 5/16" DIA. | (15) |
| G. | R-406-3 | FLIPPER | (2) |

### PANEL TOP PARTS

| no. | description | part number | quantity |
| --- | --- | --- | --- |
| 1. | ARCH RAIL | M-1774 | *(blank)* |
| 2. | RAIL POST | C-907 | (2) |
| 3. | RAIL POST CAP | C-908 | (2) |
| 4. | BOTTOM ARCH | P-5871-58 | *(blank)* |
| 5. | SHOOTER GAUGE | P-6359-24 | *(blank)* |
| 6. | BALL GATE (L) | A-1475-10 | *(blank)* |
| 7. | BALL GATE (R) | A-1475-9 | *(blank)* |
| 8. | SCREENED PLASTICS (SET) | M-1330-146 | *(blank)* |
| 9. | SPINNER GATE ASS'Y | ASE-2250-49 | *(blank)* |
| 10. | THUMPER CAP | A-3713-36 | (3) |
| 11. | MINIPOST & RUBBER | AS-2836-1 | *(blank)* |
| 12. | GUIDE WIRE | M-121-18 | *(blank)* |
| 13. | GUIDE WIRE | M-121-34 | *(blank)* |
| 14. | GUIDE WIRE | M-121-44 | *(blank)* |
| 15. | GUIDE WIRE | M-121-53 | (2) |
| 16. | GUIDE WIRE | M-121-16 | *(blank)* |
| 17. | GUIDE WIRE | M-121-67 | *(blank)* |
| 18. | GUIDE RAIL ASS'Y | A-3032-27 | *(blank)* |
| 19. | GUIDE RAIL ASS'Y | A-3032-28 | *(blank)* |
| 20. | GUIDE RAIL ASS'Y | A-3032-29 | *(blank)* |
| 21. | GUIDE RAIL | P-6244-72 | *(blank)* |
| 22. | PLASTIC GUIDE | C-695-1 | (3) |
| 23. | PLASTIC GUIDE | C-696-1 | (2) |
| 24. | TARGET ASS'Y | ASE-2911-3 | (3) |
| 25. | TARGET ASS'Y | ASE-2911-19 | *(blank)* |
| 26. | ROLLOVER WIRE | AS-2806 | (2) |
| 27. | ROLLOVER WIRE | AS-2806-1 | (5) |
| 28. | OUTHOLE WIRE | AS-2806-21 | *(blank)* |
| 29. | ROLLOVER BUTTON | C-900 | *(blank)* |
| 30. | FLIPPER & SHAFT ASS'Y | ASE-2214-24 | (2) |

> CONS.—CONSERVATIVE
> MED. —MEDIUM
> LIB. —LIBERAL
> INDICATES MOVABLE POSTS FOR SCORING ADJUSTMENTS

On the drawing, key 24 marks the top left target and the left and right targets, key 25 the 8-ball target, key 27 the four top lanes and the left lane, key 26 the two right lanes, and key 28 the outhole. LIB./MED./CON. are printed beside three movable posts: the top of the left slingshot, the top of the right slingshot, and the foot of the plastic above the right lanes. Key 11, the minipost, is the solid dot beside the lower right end of the spinner. Key F, the 5/16" post rubber, is not printed on the drawing.

## Printed page 19, ASSEMBLY ADJUSTMENTS: GENERAL

> All switch assemblies consist of leaf springs, contacts, separators, plastic tubing and screws to hold them to the mounting surface. [...] In general, all leaf springs are adjusted for a 1/16" gap in the open position and .010" overtravel or wipe in the closed position. All contacts should be in good condition. [...] Contacts, with the exception of the flipper button switch assemblies, are plated to resist corrosion. [...]

## Printed page 20, XI. PARTS LIST #1118-E EIGHT BALL

| section | description | PART NUMBER |
| --- | --- | --- |
| MISCELLANEOUS | Transformer (Domestic or Export) | E-122-125 |
| | Bulbs, #44 | E-125-22 |
| ASSEMBLY COILS | Chimes (4) | CN-31-2000 |
| | Coin Lockout | FO-36-7000 |
| | Flipper Left & Right (2) | AQ-25-500/ 34-5050 |
| | Knocker | AR-26-1200 |
| | Outhole Kicker | AN-26-1200 |
| | Left Kicker | AR-26-1200 |
| | Thumper-Bumper (3) | AN-26-1200 |
| | Sling-Shot (2) | AN-26-1200 |
| PLAYFIELD PARTS | | See Figure II |
| MODULES | Lamp Driver A5 | AS-2518-14 |
| | Display Driver A1 (5 Used) | AS-2518-15 |
| | Solenoid Driver/Voltage Regulator A3 | AS-2518-16 |
| | MPU A4 | AS-2887-4 |
| | Transformer & Rectifier A2 | AS-2887 |
| | Rectifier Board (Part of A2) | AS-2518-18 |
| REPAIR PROCEDURES/AIDS | Module and Component Replacement | F.O. 560 |
| | AID (Assistance in Diagnostics) Kit, used with F.O. 560 | KIT #485 |
| MODULE COMPONENTS | SEE MODULE PARTS LIST | |

> **MODULE COMPONENT STARTER KITS**
> Kit #490—Rectifier Board (Part of A2); Kit #503—MPU Board A4 (Less Memory U1-U6); Kit #492—Solenoid Driver/Voltage Regulator A3; Kit #493—Display Driver A1; Kit #494—Lamp Driver A5

The page lists no sound module, fuse or relay coil.
