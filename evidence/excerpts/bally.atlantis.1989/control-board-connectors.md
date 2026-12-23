# Atlantis control board connectors

- Source: `Bally_1989_Atlantis_Manual.pdf` (SHA-256 `5fbee7fff133969ad30f594ed6cd4040a7dbd6ad1703127c75eafe454d0042b2`), PDF page 99 (printed 6-3), the backbox board drawing: the legends beside the control board connectors; and the switch pins of PDF page 105 (printed 6-9).
- Region: the lamp connectors CJ10, CJ11 and CJ13, the solenoid connectors CJ6, CJ8 and CJ9, and the switch connectors CJ3 and CJ4. Lamp and solenoid pins are listed from the highest down, with the numbers their tables give. The fuse board legends on the same drawing carry another game's names (TRUCK STOP, DOCK) and are not transcribed.

## Lamps

| Connector | Pins, highest first: lamps and wire |
|---|---|
| CJ10 | 19: 12,57 GRN/WHT; 18: 9,54 GRN/YEL; 17: 6,51 GRN/RED; 16: 3,48 YEL/BLK; 15: KEY; 14: 15,60 YEL/ORN; 13: 18,63 YEL/BRN; 12: 14,59 YEL/BLU; 11: 11,56 YEL/RED; 10: 17,62 BLU/BLK; 9: 8,53 BLU/BRN; 8: 5,50 BLU/WHT; 7: 2,47 BLU/GRN; 6: 16,61 BLU/RED; 5: 13,58 RED/BLK; 4: 10,55 RED/WHT; 3: 7,52 RED/GRN; 2: 4,49 RED/ORN; 1: 1,46 BLU/BLK |
| CJ11 | 16: 20,65 ORN/BLK; 15: 31,76 ORN/WHT; 14: 28,73 ORN/GRN; 13: 25,70 ORN/YEL; 12: 22,67 ORN/BLU; 11: 23,68 ORN/RED; 10: 26,71 BRN/BLK; 9: 74,29 BRN/ORN; 8: 19,64 BRN/GRN; 7: 32,77 BRN/YEL; 6: 21,66 BRN/BLU; 5: KEY; 4: 24,69 BRN/RED; 3: 27,12 (so printed; 72 elsewhere) WHT/GRY; 2: 30,75 WHT/BLK; 1: 33,78 GRN/BLK |
| CJ13 | 13: 38,83 GRY/ORN; 12: 41,86 GRY/BRN; 11: 44,89 GRY/WHT; 10: 42,87 GRY/GRN; 9: KEY; 8: 35,80 GRY/YEL; 7: 45,90 GRY/RED; 6: 36,81 BLK/ORN; 5: 39,84 BLK/BRN; 4: 43,88 BLK/WHT; 3: 40,85 BLK/GRN; 2: 37,82 BLK/YEL; 1: 34,79 BLK/RED |

The legend prints BLU/BLK at both CJ10-10 and CJ10-1.

## Solenoids

| Connector | Legend and wire |
|---|---|
| CJ6 | 9: LEFT FLIPPER SWITCH ORN/GRY; 8: RIGHT FLIPPER SWITCH ORN/VIO; 7: SUBMARINE EJECT YEL/VIO; 6: KEY; 5: LEFT SLINGSHOT YEL/BRN; 4: LEFT THUMPER BUMPER YEL/WHT; 3: RAMP LIFT MECH YEL/GRN; 2: DROP TARGET YEL/BLU; 1: BALL POPPER YEL/RED |
| CJ8 | 7: MID. THUMPER BUMPER BLU/ORN; 6: RIGHT THUMPER BUMPER BLU/WHT |
| CJ9 | 11: KNOCKER WHT/GRY; 10: BLU/GRN; 9: N/C; 8: OUTHOLE KICKER WHT/BLK; 7: N/C; 6: BALL EJECT WHT/BRN; 5: KEY; 4: SAUCER WHT/GRN; 3: RAMP DOWN WHT/YEL; 2: DRAIN PLUG WHT/BLU; 1: RIGHT SLINGSHOT WHT/RED |

The coil table and the coil wiring sheet put the left flipper on CJ6-8 and the right one on CJ6-9, the reverse of this legend.

## Switches

| Connector | Legend and wire |
|---|---|
| CJ3 | 15 rows, top to bottom: RED TEST SWITCH; N/C; KEY; BLU/ORN P.B. TILT & RT. FLIPPER SW.; YEL SLAM SWITCH; GRY/ORN LEFT FLIPPER SW.; N/C; BLU (no legend); BRN/WHT COIN SWITCH; RED/WHT COIN SWITCH; N/C; N/C; N/C; RED/GRN SLAM TILT; RED/ORN RESET & FLIPPER SW. |
| CJ4 | 15 rows, top to bottom: WHT/VIO SW. COL 6; BLK SW. ROW 8; ORN SW. ROW 7; BRN SW. ROW 6; KEY; WHT SW. ROW 5; GRN SW. ROW 4; YEL SW. ROW 3; BLU SW. ROW 2; RED SW. ROW 1; WHT/BRN SW. COL 5; WHT/GRN SW. COL 4; WHT/YEL SW. COL 3; WHT/BLU SW. COL 2; WHT/RED SW. COL 1 |

The drawing prints a 1 at both ends of each connector, so it does not say which end is pin 1. The switch matrix numbers CJ4 from the top (CJ4-1 is WHT/VIO, CJ4-15 is WHT/RED), and the logic diagram below puts CJ3's self test on pin 1 and its key on pin 3, so CJ3 also counts from the top.

## Switch pins on the logic diagram (6-9)

PDF page 105 (printed 6-9), 6803 PINBALL CONTROL MODULE schematic A084-91786-G000, sheets 3 and 4 of 7. The sheets write J3 and J4 for CJ3 and CJ4.

| Signal | Cabinet (J3) | Playfield (J4) |
|---|---|---|
| ST0 | 15 | 15 |
| ST1 | 14 | 14 |
| ST2 | 13 | 13 |
| ST3 | 12 | 12 |
| ST4 | N.U. (11) | 11 |
| I0 | 10 | 10 |
| I1 | 9 | 9 |
| I2 | 8 | 8 |
| I3 | 7 | 7 |
| I4 | 6 | 6 |
| I5 | 5 | 4 |
| I6 | 4 | 3 |
| I7 | (none) | 2 |
| KEY | 3 | 5 |
| Self test switch | 1 | |
| N.U. | 2 | |
| PB14 through jumper JW9 | | 1 |
