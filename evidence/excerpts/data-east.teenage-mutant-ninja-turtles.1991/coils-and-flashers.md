# Teenage Mutant Ninja Turtles (Data East 1991): coils, flashers and relays

Source: `Data_East_1991_Teenage_Mutant_Ninja_Turtles_Manual.pdf`, PDF pages 32 and 33 (printed 28 and 29), 51 to 54 (two double pages, printed 46 and 47), 65 (CPU sheet 3) and 80 (PPB schematic). Read from renders at native resolution.

## Drives 1 to 8

One transistor serves two loads. Relay K1 on the PPB board, which drive 10 switches, puts the power either on the coils (side A, the normally closed contact, `L`) or on the flash lamps (side B, the normally open contact, `R`). `Insert` is the lamp panel behind the backglass.

| Drive | Control wire | CPU connector | Transistor | A coil | A wire | A connector | A coil type | B bulbs | B bulb types | B wire | B connector |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | GRY-BRN | CN11-1 | Q46 | Outhole | VIO-BRN | J2-9 | 23-840 | 2 insert, 2 playfield | (2) 89, (2) 906 | BLK-BRN | J9-5 |
| 2 | GRY-RED | CN11-3 | Q45 | Trough Eject | VIO-RED | J2-8 | 23-840 | 2 insert, 2 playfield | (2) 89, (2) 906 | BLK-RED | J9-6 |
| 3 | GRY-ORN | CN11-4 | Q44 | Not Used | VIO-ORN | J2-7 |  | 2 insert, 2 playfield | (2) 89, (2) 906 | BLK-ORN | J9-7 |
| 4 | GRY-YEL | CN11-5 | Q43 | Turbo Boost Kicker | VIO-YEL | J8-2 | 22-600 | 2 insert, 2 playfield | (2) 89, (2) 906 | BLK-YEL | J9-8 |
| 5 | GRY-GRN | CN11-6 | Q42 | Not Used | VIO-GRN | J2-5 |  | 1 insert, 2 TURTLES sign, 1 playfield | (4) 89 | BLK-GRN | J9-9 |
| 6 | GRY-BLU | CN11-7 | Q41 | Not Used | VIO-BLU | J2-4 |  | 4 back panel | (4) 89 | BLK-BLU | J9-10 |
| 7 | GRY-VIO | CN11-8 | Q40 | Man Hole VUK | VIO-BLK | J2-2 | 23-800 | 1 insert, 3 playfield | (2) 89, (2) 906 | BLK-VIO | J9-11 |
| 8 | GRY-BLK | CN11-9 | Q39 | 50V Knocker | VIO-GRY | J8-4 | 23-800 | 4 playfield | (4) 89 | BLK-GRY | J9-12 |

The connectors are those of the wiring diagram on PDF pages 51 and 52 and of the PPB schematic on PDF page 80. The drawing on PDF page 33 has them the other way round, the A wires on J9-5 to J9-12 and the B wires on J2. The schematic decides it: the lines to J9-5 to J9-12 pass through the resistors R1 to R8, which a flash lamp needs, and those to J2 do not.

Drive 4 side A leads from J2-6 to J8-1, where Q5 (TIP 36C) switches J8-2; drive 8 side A from J2-1, WHT-GRY, to J8-3, where Q4 switches J8-4. PDF page 33 prints Q3 for the second one; PDF page 51 and the schematic have Q4.

Power of side A: +32 V, BRN, J6-1/2/3; drives 4 and 8 +50 VDC, YEL-VIO, J7-8/9. Power of side B: +32 V, ORN, J6-4/5. PDF page 52 writes ORN at the common line of the side A coils as well, and BRN at J6.

PDF pages 33 and 51 differ in words, not in number, on the bulbs: 1B has `2 insert 2 ramp` against `2 insert 2 plfd`, and 8B has `4 insert` against `0 insert 4 plfd`. The location drawing on PDF page 32 puts 8B on the four round windows of the turtles' heads. The Manhole VUK is 23-800 on PDF page 51; the drawing of its assembly on PDF page 39 says 22-600.

## Flash lamps of their own drives

Power is +32 V, ORN, from J6-4/5 of the PPB board, behind the contact of relay K1 that also feeds side B (PDF page 51). PDF page 33 draws ORN from CN3-5/6 of the power supply for drive 9.

| Drive | Control wire | CPU connector | Transistor | PPB connector | Bulbs | Bulb types |
| --- | --- | --- | --- | --- | --- | --- |
| 9 | BRN-BLK | CN12-1 | Q30 | J9-13 | 2 insert, 2 playfield | (4) 89 |
| 12 | BRN-YEL | CN12-5 | Q27 | J9-14 | 2 insert, 2 playfield | (2) 89, (2) 906 |
| 13 | BRN-GRN | CN12-6 | Q26 | J9-15 | 2 insert, 2 playfield | (4) 89 |
| 14 | BRN-BLU | CN12-7 | Q25 | J9-1 | 4 playfield | (4) 89 |

PDF page 33 prints `(2) NO. 89 (2) NO. 906` for drive 13 and `4 INSERT` for drive 14; the location drawing on PDF page 32 has all four 14B on the playfield.

## Relays and the manhole cover

| Drive | Printed load | Control wire | CPU connector | Transistor | Load side |
| --- | --- | --- | --- | --- | --- |
| 10 | left/right coil relay K1 on the PPB board | BLK-RED | CN12-2 | Q29 | RED-WHT, J6-7; coil at J6-8 (PDF page 33) or J6-9 (PDF pages 52 and 80) |
| 11 | K-1 general illumination relay on the power supply board | BRN-ORN | CN12-4 | Q28 | power supply CN7-1/3 |
| 15 | OPTIONAL TICKET DISPENSER, NOT USED | BRN-VIO | CN12-8 | Q24 | J9-2 |
| 16 | MANHOLE COVER EJECT | BRN-GRY | CN12-9 | Q23 | coil 23-840, +32 V, RED, power supply CN3-6/7 |

CPU sheet 3 on PDF page 65 has drive 10 on CN12-3.

## Special coils

PDF pages 53 and 54 (printed 47). The page calls the bumpers `THUMPER BUMPER`. Power is +32 VDC, RED, power supply CN3-6.

| Drive | Coil | Wire | CPU connector | Transistor | Coil type |
| --- | --- | --- | --- | --- | --- |
| SP1 | Right Turbo Bumper | BLU-ORN | CN19-3 | Q8 | 23-800 |
| SP2 | Center Turbo Bumper | BLU-RED | CN19-4 | Q9 | 23-800 |
| SP3 | Left Slingshot | BLU-YEL | CN19-6 | Q10 | 23-800 |
| SP4 | Left Turbo Bumper | BLU-BRN | CN19-7 | Q11 | 23-800 |
| SP5 | Right Slingshot | BLU-GRN | CN19-8 | Q12 | 23-800 |
| SP6 | Motor Circuit | BLU-BLK | CN19-9 | Q13 | - |

SP6 leads to the relay board 520-5010-00, which switches the spinning pizza motor 515-5397-00. The motor's circuit is marked 24 VAC and is fed with 28 VAC, WHT-RED.

## Auxiliary solenoids

`CPU Controlled Auxiliary Solenoids`, PDF page 32. The numbers and the names agree with the ROM and with PinMAME. The wires, pins and transistors are in the order of SP1 to SP6 instead, so that rows 17, 19 and 20 have those of other coils.

| Table number | Coil | Wire | CPU connector | Transistor |
| --- | --- | --- | --- | --- |
| 17 | Left Turbo Bumper | BLU-ORN | CN19-3 | Q8 |
| 18 | Center Turbo Bumper | BLU-RED | CN19-4 | Q9 |
| 19 | Right Turbo Bumper | BLU-YEL | CN19-6 | Q10 |
| 20 | Left Slingshot | BLU-BRN | CN19-7 | Q11 |
| 21 | Right Slingshot | BLU-GRN | CN19-8 | Q12 |
| 22 | Motor Circuit (See Schematic) | - | CN19-9 | Q13 |

## Where the CPU drives the special coils

PDF page 65, CPU sheet 3.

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
| Left Flipper | ORN-GRY | CN19-2 | BLU-GRY, CN1-9 | GRY-YEL, CN2-1,2 | 23-900 |
| Right Flipper | ORN-VIO | CN19-1 | BLU-VIO, CN1-1 | BLU-YEL, CN2-4,5 | 23-900 |

The table on PDF page 32 prints `BLK-WHT CN1-1` for the last wire of the right flipper; the wiring diagram on PDF page 82 has BLU-YEL on CN2-4,5. Power input to the flipper board: BLK-WHT, 50 VDC, from PPB J7-1 and J7-5; GRY and GRY-GRN, 9 VAC, from the power supply.

On the same page the flipper board closes SWITCH DRIVE and SWITCH RETURN for each side, from CN1-4 GRN-RED (CPU CN8-2, drive 2) to CN1-5 WHT-VIO (CPU CN10-2, return 7) and CN1-3 WHT-GRY (CPU CN10-1, return 8). These are the addresses 15 and 16. They follow the cabinet buttons; the game has no switch at the end of a flipper's stroke.

## Bulbs on the insert panel

The drawing `Backbox Flash Lamps` on PDF page 32 prints 1B, 2B, 3B, 4B, 9B, 12B and 13B twice each and 5B and 7B once, sixteen in all. The drawing `Backpanel` below it prints 6B four times, on one round window at its left end.
