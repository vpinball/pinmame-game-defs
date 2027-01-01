# Batman (Data East 1991): coils, flashers and relays

Source: `Data_East_1991_Batman_Manual.pdf`, PDF pages 32 and 33 (printed 28 and 29), 49 to 51 (printed 45 to 47), 57 (CPU sheet 3, printed 53) and 65 (printed 61). Read from renders at native resolution.

## Drives 1 to 8

One transistor serves two loads. Relay K1 on the PPB board, which drive 10 switches, puts the power either on the coils (side A, the normally closed contact, `L`) or on the flash lamps (side B, the normally open contact, `R`). `Insert` is the lamp panel behind the backglass. The bulbs are those of the PPB board in the backbox wiring diagram, PDF page 49.

| Drive | Control wire | CPU connector | Transistor | A coil | A wire | A connector | A coil type | B bulbs | B bulb types | B wire | B connector |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | GRY-BRN | CN11-1 | Q46 | Outhole | VIO-BRN | J2-9 | 23-840 | 1 insert, 3 playfield | (4) 89 | BLK-BRN | J9-5 |
| 2 | GRY-RED | CN11-3 | Q45 | Trough Eject | VIO-RED | J2-8 | 23-840 | 1 insert, 1 playfield, 2 ramp | (1) 89, (3) 906 | BLK-RED | J9-6 |
| 3 | GRY-ORN | CN11-4 | Q44 | Left VUK | VIO-ORN | J2-7 | 23-800 | 2 insert, 2 playfield | (2) 89, (2) 906 | BLK-ORN | J9-7 |
| 4 | GRY-YEL | CN11-5 | Q43 | Ball Launch | VIO-YEL | J8-2 | 22-600 | 2 insert, 2 playfield | (2) 89, (2) 906 | BLK-YEL | J9-8 |
| 5 | GRY-GRN | CN11-6 | Q42 | Not Used | VIO-GRN | J2-5 |  | 4 playfield | (4) 89 | BLK-GRN | J9-9 |
| 6 | GRY-BLU | CN11-7 | Q41 | Right VUK | VIO-BLU | J2-4 | 23-800 | 1 insert, 3 playfield | (4) 89 | BLK-BLU | J9-10 |
| 7 | GRY-VIO | CN11-8 | Q40 | Not Used | VIO-BLK | J2-2 |  | 1 insert, 3 playfield | (4) 89 | BLK-VIO | J9-11 |
| 8 | GRY-BLK | CN11-9 | Q39 | 50V Knocker | VIO-GRY | J8-4 | 23-800 | 2 insert, 2 bat symbol | (2) 89, (2) 906 | BLK-GRY | J9-12 |

Drive 4 side A leads from J2-6, WHT-YEL, to J8-1, where Q5 (TIP 36C) switches J8-2; drive 8 side A from J2-1, WHT-GRY, to J8-3, where Q4 switches J8-4. PDF page 33 prints Q3 for the second one.

PDF page 49 calls the coil of drive 4 `TURBO BOOST KICKER` and that of drive 6 `MUSEUM VUK`. PDF page 33 has `NO COIL AT THIS LOCATION (NOT USED)` at drives 5 and 7.

Power of side A: +32 V, BRN, J6-1/2/3; drives 4 and 8 +50 VDC, YEL-VIO, J7-8/9. Power of side B: +32 V, ORN, J6-4/5.

PDF page 33 has the connectors the other way round, the A wires on J9-5 to J9-12 and the B wires on J2. PDF pages 49 and 50 agree with each other.

## The pages disagree on the bulbs

| Drive | PDF page 33 | PDF page 50 | PDF page 49 |
| --- | --- | --- | --- |
| 1B | 3 plfd 1 insert; (4) 89 | 1 insert 3 plfd; (4) 89 | 1 insert 3 plfd |
| 2B | 3 ramp 1 plfd; ( ) 89 (3) 906 | 0 insert 4 plfd; (4) 89 | 1 insert 1 plfd 2 ramp |
| 3B | 2 insert 2 plfd; (2) 89 (2) 906 | 2 insert 2 plfd; (2) 89 (2) 906 | 2 insert 2 plfd |
| 4B | 2 insert 2 plfd; (2) 906 (2) 89 | 2 insert 2 plfd; (2) 89 (2) 906 | 2 insert 2 plfd |
| 5B | 4 plfd; (4) 89 | 0 insert 4 plfd; (4) 89 | 0 insert 4 plfd |
| 6B | 3 plfd 1 insert; (4) 89 | 1 insert 3 plfd; (4) 89 | 1 insert 3 plfd |
| 7B | 4 plfd; (4) 89 | 4 plfd; (4) 89 | 1 insert 3 plfd |
| 8B | 2 insert 2 plfd; (2) 89 (2) 906 | 2 insert 2 plfd; (2) 89 (2) 906 | 2 insert 2 plfd bat symbol |
| 9 | 3 insert 1 plfd; (4) 89 | 2 insert 2 plfd; (4) 89 | 2 insert 1 plfd 1 ramp |
| 12 | 3 insert 1 plfd; (4) 89 | 3 insert 1 plfd; (4) 89 | 3 insert 1 plfd |
| 13 | 2 insert 2 plfd; (4) 89 | 2 insert 2 plfd; (4) 89 | 2 insert 2 plfd |
| 14 | 4 insert; (4) 89 | 4 insert; (4) 89 | 3 insert 1 plfd |

The ROM's coil test names the bulbs of each drive as PDF page 49 does, except that it says `PLFD` and `RAMP` in another order. The drawing of the backbox flash lamps on PDF page 32 has the same numbers on the insert panel: 1B, 2B, 6B and 7B once, 3B, 4B, 8B, 9, 12 and 13 twice, 14 three times.

## Flash lamps of their own drives

Power is +32 V, ORN, from J6-4/5 of the PPB board, behind the contact of relay K1 that also feeds side B (PDF page 50). PDF page 33 draws ORG from CN3-5/6 of the power supply for drive 9.

| Drive | Control wire | CPU connector | Transistor | PPB connector | Bulbs | Bulb types |
| --- | --- | --- | --- | --- | --- | --- |
| 9 | BRN-BLK | CN12-1 | Q30 | J9-13 | 2 insert, 1 playfield, 1 ramp | (4) 89 |
| 12 | BRN-YEL | CN12-5 | Q27 | J9-14 | 3 insert, 1 playfield | (4) 89 |
| 13 | BRN-GRN | CN12-6 | Q26 | J9-15 | 2 insert, 2 playfield | (4) 89 |
| 14 | BRN-BLU | CN12-7 | Q25 | J9-1 | 3 insert, 1 playfield | (4) 89 |

## Relays

| Drive | Printed load | Control wire | CPU connector | Transistor | Load side |
| --- | --- | --- | --- | --- | --- |
| 10 | left/right coil relay K1 on the PPB board | BLK-RED | CN12-2 | Q29 | RED-WHT, J6-7; coil at J6-9 |
| 11 | general illumination relay on the power supply board | BRN-ORN | CN12-4 | Q28 | power supply CN7-1/3 |
| 15 | OPTIONAL TICKET DISPENSER | BRN-VIO | CN12-8 | Q24 | J9-2, not used |
| 16 | relay board 520-5010-00, BATBAR MOTOR 515-5256-00-11 | BRN-GRY | CN12-9 | Q23 | RED, +32 VDC, power supply CN3-6/7 |

The relay board of drive 16 switches 28 VAC, WHT-RED, from bridge BR2 to the motor. PDF page 27: `The motor on this mechanism is controlled by a relay driven by Q23 on the CPU`.

## Special coils

PDF page 51 (printed 47, `Playfield Special Coil Diagram`). The page calls the bumpers `THUMPER BUMPER`. Power is +32 VDC, RED, power supply CN3-6.

| Drive | Coil | Wire | CPU connector | Transistor | Coil type |
| --- | --- | --- | --- | --- | --- |
| SP1 | Right Turbo Bumper | BLU-ORN | CN19-3 | Q8 | 23-800 |
| SP2 | Center Turbo Bumper | BLU-RED | CN19-4 | Q9 | 23-800 |
| SP3 | Left Slingshot | BLU-YEL | CN19-6 | Q10 | 23-800 |
| SP4 | Left Turbo Bumper | BLU-BRN | CN19-7 | Q11 | 23-800 |
| SP5 | Right Slingshot | BLU-GRN | CN19-8 | Q12 | 23-800 |
| SP6 | Gate | BLU-BLK | CN19-9 | Q13 | 31-1800 |

PDF page 49 has WHT-BLU at CN19-9. The drawing of the diverter's assembly on PDF page 44 has coil 27-1400, 090-5015-00.

## Auxiliary solenoids

`CPU Controlled Auxiliary Solenoids`, PDF page 32. The numbers and the names of 17 to 21 agree with the ROM and with PinMAME. The wires, pins and transistors are in the order of SP1 to SP6 instead, so that rows 17, 19 and 20 have those of other coils. Row 22 repeats the text of the game before, Teenage Mutant Ninja Turtles, whose SP6 is a motor; here the special coil diagram has a gate.

| Table number | Coil | Wire | CPU connector | Transistor |
| --- | --- | --- | --- | --- |
| 17 | Left Turbo Bumper | BLU-ORN | CN19-3 | Q8 |
| 18 | Center Turbo Bumper | BLU-RED | CN19-4 | Q9 |
| 19 | Right Turbo Bumper | BLU-YEL | CN19-6 | Q10 |
| 20 | Left Slingshot | BLU-BRN | CN19-7 | Q11 |
| 21 | Right Slingshot | BLU-GRN | CN19-8 | Q12 |
| 22 | Motor Circuit (See Schematic) | - | CN19-9 | Q13 |

## Where the CPU drives the special coils

PDF page 57, CPU sheet 3 REV.B.

| Drive | Transistor | Source |
| --- | --- | --- |
| SP1 | Q8 | PIA 8H, CB2 |
| SP2 | Q9 | PIA 9B, CB2 |
| SP3 | Q10 | PIA 11D, CA2 |
| SP4 | Q11 | PIA 8H, CA2 |
| SP5 | Q12 | PIA 11D, CB2 |
| SP6 | Q13 | PIA 9B, CA2 |

## Flippers

PDF pages 32 and 65.

| Flipper | Ground wire | CPU connector | Switch to flipper board | Flipper board to coil | Coil type |
| --- | --- | --- | --- | --- | --- |
| Left Flipper | ORN-GRY | CN19-2 | BLU-GRY, CN1-9 | GRY-YEL, CN2-1,2 | 23-900 |
| Right Flipper | ORN-VIO | CN19-1 | BLU-VIO, CN1-1 | BLU-YEL, CN2-4,5 | 23-900 |

The table on PDF page 32 prints `BLK-WHT CN1-1` for the last wire of the right flipper; PDF page 65 has BLU-YEL on CN2-4,5. Power input to the flipper board: BLK-WHT, 50 VDC, from PPB J7-1 and J7-5; GRY and GRY-GRN, 9 VAC, from the power supply.

On PDF page 65 the flipper board closes SW. DRV 2 (CN1-4, GRN-RED, CPU CN8-2) to SW. RET 7 (CN1-5, WHT-VIO, CPU CN10-2) and SW. RET 8 (CN1-3, WHT-GRY, CPU CN10-1). These are the addresses 15 and 16. They follow the cabinet buttons. PDF page 40 has `SWITCH & BRACKET ASSY NOT USED WITH SOLID STATE FLIPPER ASSY` at the end-of-stroke switch.
