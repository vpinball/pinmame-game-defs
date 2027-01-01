# Strange Science coils

Sources: operating manual PDF page 57 (driver listing), PDF page 53 (playfield sheet 1, M051-00E35-A025), PDF page 55 (back box sheets, M051-00E35-A026), and the ROM's solenoid test.

| public | self test # | listing | transistor | pin | wire | shown by the ROM | ROM transistor, pin |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 2 | THUMPER BUMPER (MIDDLE) | Q12 | CJ6-2 | 32 | MIDDLE BUMPER | Q12, J6-2 |
| 3 | 3 | THUMPER BUMPER (LEFT) | Q13 | CJ6-3 | 34 | LEFT BUMPER | Q13, J6-3 |
| 4 | 4 | THUMPER BUMPER (RIGHT) | Q14 | CJ6-4 | 35 | RIGHT BUMPER | Q14, J6-4 |
| 5 | 5 | SLINGSHOT (LEFT) | Q16 | CJ8-7 | 27 | LEFT SLING | Q15, J7-1 |
| 6 | 6 | SLINGSHOT (RIGHT) | Q15 | CJ8-6 | 25 | RIGHT SLING | Q16, J8-6 |
| 7 | 7 | BALL SAVE | Q17 | CJ6-5 | 36 | LT BALL SAVE | Q17, J6-5 |
| 9 | 9 | SAUCER | Q19 | CJ9-2 | 52 | RIGHT SAUCER | Q19, J9-2 |
| 10 | 10 | OPEN ATOM SMASHER | Q20 | CJ9-3 | 53 | LOWER BAL STP | Q21, J9-4 |
| 11 | 11 | CLOSE ATOM SMASHER | Q21 | CJ9-4 | 54 | RAISE BAL STP | Q21, J9-4 |
| 12 | 12 | KICKER | Q22 | CJ9-6 | 56 | OUT KICKER | Q22, J9-6 |
| 14 | 14 | OUTHOLE | Q39 | CJ9-8 | 58 | OUTHOLE | Q39, J9-8 |
| 15 | 15 | KNOCKER | Q40 | CJ9-11 | 59 | KNOCKER | Q40, J9-11 |
| 18 | 17 | NEON DISPLAY (THROUGH SOLID STATE RELAY BOARD) | Q10 | CJ6-7 | 311 | NEON | Q09, J9-9 |
| 19 | 19 | LEFT FLIPPER, RIGHT FLIPPER (THROUGH FLIPPER RELAY K1) | Q7 | CJ6-8, CJ6-9 | 90, 95 | FLIPPER | Q07, J6-89 |
| 20 | 18 | BACK BOX LIGHTS (THROUGH SOLID STATE RELAY BD.) | Q8 | CJ8-1 | 24 | BACK BOX | Q08, J9-10 |

- 13, RESERVED FOR GERMAN USE, is driver Q38 at CJ9-7, wire 57. Sheet 1 draws a coil named USE RESERVED. The parts manual lists no coil for it and the ROM's test skips it.
- 1, 8 and 16 are not used. PDF page 55 prints N/U at CJ6-1 and CJ9-1.
- The ROM's screens differ from the sheets at five outputs: the slingshots, 10, 18 and 20. The sheets, the connector lists on PDF page 55 and the listing agree with each other, so the definition uses them.
- Sheet 1 names 7 KICKER POST and 12 KICK TO PLAYFIELD.

## Supply

+43 VDC comes from PJ1-7 on wire 60. The flippers hang on it directly. All other playfield coils are behind a 1 A slow-blow fuse on wire 18. Each coil has a diode.

## Flippers

Relay K1 (Q7) gives the three flippers their ground: CJ6-8, wire 90, the left one, CJ6-9, wire 95, the lower right one. The upper right one is connected to wire 95 through RIGHT FLIPPER END OF STROKE SWITCH and wire 98, so it moves only after the lower right flipper.

The cabinet buttons close CJ7-7 (wire 20, left) and CJ7-8 (wire 10, right) to PJ2-5 (wire 70).
