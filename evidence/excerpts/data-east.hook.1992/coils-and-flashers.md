# Hook (Data East 1992): coils, flash lamps and relays

Source: `Data_East_1992_Hook_English_Manual_1992_OCR_searchable_schematic_pages_45_to_67_are_cut_in_half.pdf`, PDF pages 32 and 33 (printed 28 and 29), 49 to 54 (printed 45 to 47), 65 and 66 (CPU sheet 3) and 82. Read from renders at 300 dpi and below.

## Drives 1 to 8

One transistor serves two loads. Relay K1 on the PPB board, which drive 10 switches, puts the power either on the coils (side A, the normally closed contact, `L`) or on the flash lamps (side B, the normally open contact, `R`). `Insert` is the lamp panel behind the backglass.

| Drive | Control wire | CPU connector | Transistor | A coil | A wire | A connector | A coil type | B bulbs | B bulb types | B wire | B connector |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | GRY-BRN | CN11-1 | Q46 | Outhole | VIO-BRN | J2-9 | 23-840 | 2 insert, 2 Pirate Town | (4) 89 | BLK-BRN | J9-5 |
| 2 | GRY-RED | CN11-3 | Q45 | Trough Eject | VIO-RED | J2-8 | 23-840 | 2 insert, 2 playfield | (2) 89, (2) 906 | BLK-RED | J9-6 |
| 3 | GRY-ORN | CN11-4 | Q44 | Left VUK | VIO-ORN | J8-12 | 23-800 | 2 insert, 2 playfield | (4) 89 | BLK-ORN | J9-7 |
| 4 | GRY-YEL | CN11-5 | Q43 | Big Kick | VIO-YEL | J8-10 | 22-600 | 2 insert, 2 playfield | (4) 89 | BLK-YEL | J9-8 |
| 5 | GRY-GRN | CN11-6 | Q42 | Drop Target | VIO-GRN | J2-5 | 23-800 | 2 insert, 2 playfield | (4) 89 | BLK-GRN | J9-9 |
| 6 | GRY-BLU | CN11-7 | Q41 | Power Scoop | VIO-BLU | J8-7 | 23-800 | 2 insert, 2 playfield | (4) 89 | BLK-BLU | J9-10 |
| 7 | GRY-VIO | CN11-8 | Q40 | Ticket Dispenser (Optional) | VIO-BLK | J2-2 |  | 2 insert, 1 playfield, 1 ramp | (3) 89, (1) 906 | BLK-VIO | J9-11 |
| 8 | GRY-BLK | CN11-9 | Q39 | 50V Knocker | VIO-GRY | J8-2 | 23-800 | 2 insert, 2 playfield | (4) 89 | BLK-GRY | J9-12 |

## The 50 V transistors

Four of the coils of side A run at 50 V, each behind a transistor TIP 36C on the PPB board:

| Drive | Wire on the board's far side | From | To | Transistor |
| --- | --- | --- | --- | --- |
| 3 | WHT-ORN | J2-7 | J8-11 | Q1 |
| 4 | WHT-YEL | J2-6 | J8-9 | Q2 |
| 6 | WHT-BLU | J2-4 | J8-6 | Q3 |
| 8 | WHT-GRY | J2-1 | J8-1 | Q5 |

Power of side A: +32 V, BRN, J6-1/2/3, for drives 1, 2, 5 and 7; +50 VDC, YEL-VIO, J7-8/9, for drives 3, 4, 6 and 8. Power of side B: +32 V, ORN, J6-4/5.

PDF page 33 prints the bulbs of 7B as `(1) INSERT (1) RAMP (2) INSERT`; PDF pages 50 and 52 have `1 PLFD 1 RAMP 2 INSERT`, and the drawing on PDF page 32 has a 7B on a round window of the playfield. PDF page 50 calls the two bulbs of 1B `2 PIRATE WHARF`.

## Flash lamps of their own drives

Power is +32 V, ORN, from J6-4/5 of the PPB board, behind the contact of relay K1 that also feeds side B (PDF page 51).

| Drive | Control wire | CPU connector | Transistor | PPB connector | Bulbs | Bulb types |
| --- | --- | --- | --- | --- | --- | --- |
| 9 | BRN-BLK | CN12-1 | Q30 | J9-13 | 2 insert, 2 playfield | (4) 89 |
| 12 | BRN-YEL | CN12-5 | Q27 | J9-14 | 2 insert, 2 playfield | (4) 89 |
| 13 | BRN-GRN | CN12-6 | Q26 | J9-15 | 1 insert, 3 skull | (4) 89 |
| 14 | BRN-BLU | CN12-7 | Q25 | J9-1 | 3 insert, 1 playfield | (4) 89 |

## Relays and the laser kick

| Drive | Printed load | Control wire | CPU connector | Transistor | Load side |
| --- | --- | --- | --- | --- | --- |
| 10 | left/right coil relay K1 on the PPB board | BLK-RED | CN12-2 | Q29 | RED-WHT, J6-7; coil at J6-8 (PDF page 33) or J6-9 (PDF pages 50 and 52) |
| 11 | K-1 general illumination relay on the power supply board | BRN-ORN | CN12-4 | Q28 | power supply CN7-1/3 |
| 15 | LASER KICK | WHT-VIO | CN12-8 | Q24 | J8-3, Q4 (TIP 36C), J8-4; coil 23-800, BRN-VIO, and +50 VDC, VIO-YEL, J7-3 |
| 16 | NOT USED NO COIL AT THIS LOCATION | BRN-GRY | CN12-9 | Q23 | N.C. |

PDF page 50 writes WHT-BRN at J8-3. CPU sheet 3 on PDF page 66 has drive 10 on CN12-3.

## Special coils

PDF pages 53 and 54 (printed 47). The page calls the bumpers `THUMPER BUMPER`. Power is +32 VDC, RED, power supply CN3-6.

| Drive | Coil | Wire | CPU connector | Transistor | Coil type |
| --- | --- | --- | --- | --- | --- |
| SP1 | Right Turbo Bumper | BLU-ORN | CN19-3 | Q8 | 23-800 |
| SP2 | Center Turbo Bumper | BLU-RED | CN19-4 | Q9 | 23-800 |
| SP3 | Left Slingshot | BLU-YEL | CN19-6 | Q10 | 23-800 |
| SP4 | Left Turbo Bumper | BLU-BRN | CN19-7 | Q11 | 23-800 |
| SP5 | Right Slingshot | BLU-GRN | CN19-8 | Q12 | 23-800 |
| SP6 | Diverter | BLU-BLK | CN19-9 | Q13 | 27-1400 |

PDF page 53 draws the diverter's coil on the line of the right slingshot and prints no wire for it. The row above has the wire and the pin of PDF page 32. PDF page 50 prints WHT-BLU at CN19-9.

## Auxiliary solenoids

`CPU Controlled Auxillary Solenoids`, PDF page 32. Power is RED, PS CN3-6, for all.

| Table number | Coil | Wire | CPU connector | Transistor | Coil type |
| --- | --- | --- | --- | --- | --- |
| 17 | Left Turbo Bumper | BLU-BRN | CN19-7 | Q11 | 23-800 |
| 18 | Center Turbo Bumper | BLU-RED | CN19-4 | Q9 | 23-800 |
| 19 | Right Turbo Bumper | BLU-ORN | CN19-3 | Q8 | 23-800 |
| 20 | Left Slingshot | BLU-YEL | CN19-6 | Q10 | 23-800 |
| 21 | Right Slingshot | BLU-GRN | CN19-8 | Q12 | 23-800 |
| 22 | Diverter(See Schematic) | BLU-BLK | CN19-9 | Q13 | 27-1400 |

## Where the CPU drives the special coils

CPU sheet 3, PDF pages 65 and 66.

| Drive | Transistor | Source |
| --- | --- | --- |
| SP1 | Q8 | PIA 8H, CB2 |
| SP2 | Q9 | PIA 9B, CB2 |
| SP3 | Q10 | PIA 11D, CA2 |
| SP4 | Q11 | PIA 8H, CA2 |
| SP5 | Q12 | PIA 11D, CB2 |
| SP6 | Q13 | PIA 9B, CA2 |

## Flippers

PDF pages 32 and 82.

| Flipper | Ground wire | CPU connector | Switch to flipper board | Flipper board to coil | Coil type |
| --- | --- | --- | --- | --- | --- |
| Left Flipper | ORN-GRY | CN19-2 | BLU-GRY, CN1-9 | GRY-YEL, CN2-1,2 | 23-1100 |
| Right Flipper | ORN-VIO | CN19-1 | BLU-VIO, CN1-1 | BLU-YEL, CN2-4,5 | 23-900 |

The coil types are those of PDF page 32, which also prints the parts 090-5030-00 and 090-5020-30; the drawing of the left flipper on PDF page 40 has 090-5030-00 as well. PDF page 82 prints 23-900 at both coils. The table on PDF page 32 prints `BLK-WHT CN1-1` for the last wire of the right flipper; the wiring diagram on PDF page 82 has BLU-YEL on CN2-4,5. Power input to the flipper board: BLK-WHT, 50 VDC, from PPB J7-1 and J7-5; GRY and GRY-GRN, 9 VAC, from the power supply.

On PDF page 82 the flipper board closes a switch of the matrix for each side, from CN1-4 GRN-RED (CPU CN8-2, drive 2) to CN1-5 WHT-VIO (CPU CN10-2, return 7) and CN1-3 WHT-GRY (CPU CN10-1, return 8). These are the addresses 15 and 16. They follow the cabinet buttons; the game has no switch at the end of a flipper's stroke.

## Location drawing

PDF page 32. On the playfield it prints:

| Mark | Where |
| --- | --- |
| 1A, 2A | the left and the right end of the trough |
| 3A | the hole in the left rear corner |
| 4A | the front end of the groove beside the shooter lane |
| 5A | the drop target bank at the left edge |
| 6A | the scoop |
| 7A | a dashed box in the left front corner |
| 17, 19, 18 | the left, the right and the front bumper |
| 20, 21 | the slingshots |
| 22 | the board in front of the single target, left of the right return lane |
| 1B x 2 | Pirate Town, the raised plastic behind the drop targets |
| 1Bx3 | the hole in the skull |
| 2B, 2B | the two largest round windows, those of the lamps 6 and 5 |
| 4B, 3B, 4B, 3B | the four round windows beside the left ramp, from the rear |
| 5B | the pointed window at the left rear, that of lamp 16 |
| 6Bx2 | the oval window behind the bumpers |
| 7B | the round window of lamp 15, and the right rear corner |
| 8, 8, 9, 9, 12, 12 | the six round windows at the right ramp, in rows from the rear |
| 14 | the board beside the scoop |

Drive 1B has two bulbs on Pirate Town and two on the insert panel, and drive 13 has three in the skull, by every other page. The `1Bx3` in the skull can only be a misprint of 13x3.

`Backbox Flash Lamps` on the same page prints 1B to 8B, 9 and 12 twice each, 14 three times and 13 once: 24 bulbs.
