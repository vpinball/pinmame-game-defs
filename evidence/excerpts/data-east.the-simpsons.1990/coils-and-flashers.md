# The Simpsons (Data East 1990): coils, flashers and relays

Source: `Data_East_1990_The_Simpsons_English_Manual_with_schematics_very_high_resolution.pdf`, PDF pages 30-31 (printed 26-27), 46 (printed 42), 47 (printed 43), 52-53 (printed 48-49). Read from renders at native resolution.

## Drives 1 to 8

One transistor serves two loads. Relay K1 on the PPB board, which drive 10 switches, puts +32 V either on the flash lamps (side A, BRN from J6-3) or on the coils (side B, ORN from J6-4/5). `Insert` is the lamp panel behind the backglass.

| Drive | Control wire | CPU connector | Transistor | A wire | A connector | A bulbs | A bulb types | B coil | B wire | B connector | B coil type |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | GRY-BRN | CN11-1 | Q46 | VIO-BRN | J9-5 | 3 insert, 1 playfield | (4) 89 | Outhole | BLK-BRN | J2-9 | 23-840 |
| 2 | GRY-RED | CN11-3 | Q45 | VIO-RED | J9-6 | 2 insert, 2 playfield | (2) 89, (2) 906 | Shooter Lane Eject | BLK-RED | J2-8 | 23-840 |
| 3 | GRY-ORN | CN11-4 | Q44 | VIO-ORN | J9-7 | 0 insert, 1 back panel, 1 ramp, 2 playfield | (2) 89, (2) 906 | Left Lock Eject | BLK-ORN | J2-7 | 23-840 |
| 4 | GRY-YEL | CN11-5 | Q43 | VIO-YEL | J9-8 | 1 insert, 1 back panel, 1 ramp, 1 playfield | (3) 89, (1) 906 | Center Lock VUK | BLK-YEL | J2-6 | 23-800 |
| 5 | GRY-GRN | CN11-6 | Q42 | VIO-GRN | J9-9 | 2 insert, 1 ramp, 1 playfield | (3) 89, (1) 906 | no load drawn |  | J2-5 |  |
| 6 | GRY-BLU | CN11-7 | Q41 | VIO-BLU | J9-10 | 2 insert, 1 ramp, 1 playfield | (3) 89, (1) 906 | Right Lock VUK | BLK-BLU | J2-4 | 23-800 |
| 7 | GRY-VIO | CN11-8 | Q40 | VIO-BLK | J9-11 | 1 insert, 1 ramp, 2 playfield | (2) 89, (2) 906 | Center Drop Target | BLK-VIO | J2-2 | 23-800 |
| 8 | GRY-BLK | CN11-9 | Q39 | VIO-GRY | J9-12 | 2 insert, 2 playfield | (2) 89, (2) 906 | Knocker | BLK-GRY | J8-4 | 23-800 |

The knocker of drive 8 hangs behind another transistor: J2-1, WHT-GRY, leads to J8-3, and Q4 (TIP 36C) switches J8-4. Its power is +50 VDC, YEL-VIO, from J7-6/7.

## Flash lamps of their own drives

Each has four bulbs of type 89 on +32 V, RED, from CN3-6/7/8 of the power supply.

| Drive | Control wire | CPU connector | Transistor | PPB connector | Bulbs |
| --- | --- | --- | --- | --- | --- |
| 9 | BRN-BLK | CN12-1 | Q30 | J9-13 | 1 insert, 3 playfield |
| 12 | BRN-YEL | CN12-5 | Q27 | J9-14 | 1 insert, 3 playfield |
| 13 | BRN-GRN | CN12-6 | Q26 | J9-15 | 3 insert, 1 playfield |
| 14 | BRN-BLU | CN12-7 | Q25 | J9-1 | 1 insert, 1 back panel, 2 playfield |
| 15 | BRN-VIO | CN12-8 | Q24 | J9-2 | 0 insert, 4 playfield |

## Relays and the laser kick

| Drive | Printed load | Control wire | CPU connector | Transistor | Load side |
| --- | --- | --- | --- | --- | --- |
| 10 | K1 left/right relay on the PPB board | BLK-RED | CN12-2 | Q29 | RED-WHT, J6-7 |
| 11 | K-1 general illumination relay on the power supply board | BRN-ORN | CN12-4 | Q28 | power supply CN7-1/3 |
| 16 | Laser Kick | GRY | CN12-9 | Q23 | J8-1, then Q5 (TIP 36C), J8-2, BRN-GRY; +50 VDC, VIO-YEL, J7-3; 23-800 |

## Special coils

PDF page 47 (printed 43) and the table `Auxiliary Solenoids` on PDF page 30 (printed 26). The table numbers them 18 to 23. Power is RED, power supply CN3-6.

| Drive | Table number | Coil | Wire | CPU connector | Transistor | Coil type |
| --- | --- | --- | --- | --- | --- | --- |
| SP1 | 18 | Right Turbo Bumper | BLU-ORN | CN19-3 | Q8 | 23-800 |
| SP2 | 19 | Center Turbo Bumper | BLU-RED | CN19-4 | Q9 | 23-800 |
| SP3 | 20 | Left Slingshot | BLU-YEL | CN19-6 | Q10 | 23-800 |
| SP4 | 21 | Left Turbo Bumper | BLU-BRN | CN19-7 | Q11 | 23-800 |
| SP5 | 22 | Right Slingshot | BLU-GRN | CN19-8 | Q12 | 23-800 |
| SP6 | 23 | Right Drop Target | BLU-BLK | CN19-9 | Q13 | 23-1200 |

The table on PDF page 30 prints row 23 as `NOT USED`, with a dash for the wire; the wiring diagram on PDF page 47 draws the coil of the right drop targets there.

## Where the CPU drives the special coils

PDF page 53, CPU sheet 3. Each output of a PIA and the direct switch input of the same coil on CN18 are joined in front of the driver.

| Drive | Transistor | Source |
| --- | --- | --- |
| SP1 | Q8 | PIA 8H, CB2 |
| SP2 | Q9 | PIA 9B, CB2 |
| SP3 | Q10 | PIA 11D, CA2 |
| SP4 | Q11 | PIA 8H, CA2 |
| SP5 | Q12 | PIA 11D, CB2 |
| SP6 | Q13 | PIA 9B, CA2 |

## Flippers

| Flipper | Ground wire | CPU connector | Switch to flipper board | Flipper board to coil | Coil type |
| --- | --- | --- | --- | --- | --- |
| Left Flipper | ORN-GRY | CN19-2 | BLU-GRY, CN1-9 | GRY-YEL, CN2-1,2 | 23-900 |
| Right Flipper | ORN-VIO | CN19-1 | BLU-VIO, CN1-1 | BLK-WHT, CN1-1 | 23-900 |

Power input to the flipper board: BLK-WHT, 50 VDC; GRY and GRY-GRN, 8 VAC.

## Bulbs on the insert panel

The inset drawing on PDF page 30 prints 9, 1A three times, 12, 2A twice, 14, 13 three times, 7A, 5A twice, 6A twice and 8A twice. The one insert bulb of 4A that PDF page 31 lists is not in it.
