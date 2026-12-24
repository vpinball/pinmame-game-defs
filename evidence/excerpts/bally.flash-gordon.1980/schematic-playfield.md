# Flash Gordon - playfield wiring, sheet W-1192-26

Transcribed from `Flash Gordon Bally 1981 English Manual.pdf`, PDF pages 46 and 47, the two halves of `WIRING DIAGRAM PLAYFIELD`, part no. `W-1192-26`, `FLASH GORDON`, `1215`. Numbers in the wire columns are the sheet's colour codes. The switch matrix on the left half is in `switch-matrix-schematic.md`.

## Lamps

Every lamp is one symbol between its wire and the `FEATURE LAMP BUS`, wire 20, printed `A2J1-7`, 5.4 VDC. In the sheet's order:

| Wire | Pin | Lamp |
| --- | --- | --- |
| 58 | A5J1-18 | 1K MINI BONUS |
| 60 | A5J1-19 | 5K MINI BONUS |
| 57 | A5J1-17 | 9K MINI BONUS |
| 12 | A5J1-23 | 1K SUPER BONUS |
| 54 | A5J1-14 | 5K SUPER BONUS |
| 13 | A5J1-15 | 9K SUPER BONUS |
| 90 | A5J1-16 | 2X BONUS |
| 78 | A5J1-28 | #1 DROP TARGET ARROW |
| 50 | A5J1-24 | 4 DROP TARGET "A" (BOTTOM) |
| 75 | A5J1-25 | RIGHT SIDE LOWER TARGET |
| 91 | A5J1-26 | N/U |
| 53 | A5J1-27 | 10K SAUCER |
| 41 | A5J1-1 | 2K MINI BONUS |
| 43 | A5J1-9 | 6K MINI BONUS |
| 51 | A5J1-8 | 10K MINI BONUS |
| 45 | A5J1-3 | 2K SUPER BONUS |
| 52 | A5J1-2 | 6K SUPER BONUS |
| 23 | A5J1-10 | 10K SUPER BONUS |
| 34 | A5J1-7 | 3X BONUS |
| 25 | A5J1-6 | #2 DROP TARGET ARROW |
| 48 | A5J1-5 | 4 DROP TARGET "B" |
| 65 | A5J1-11 | FLIPPER FEED LANE (RIGHT) |
| 35 | A5J1-4 | N/U |
| 61 | A5J1-12 | 20K SAUCER |
| 96 | A5J1-13 | #3 DROP TARGET ARROW |
| 43 | A5J3-26 | 3K MINI BONUS |
| 36 | A5J3-25 | 7K MINI BONUS |
| 67 | A5J3-19 | RIGHT SPINNER |
| 13 | A5J3-17 | 3K SUPER BONUS |
| 25 | A5J3-16 | 7K SUPER BONUS |
| 98 | A5J3-23 | 50K MINI BONUS |
| 40 | A5J3-27 | 4X BONUS |
| 30 | A5J3-21 | 4 DROP TARGET "C" |
| 64 | A5J3-20 | FLIPPER FEED LANE (LEFT) |
| 23 | A5J3-22 | SAME PLAYER SHOOT AGAIN |
| 72 | A5J3-24 | EXTRA BALL SAUCER |
| 10 | A5J3-1 | 4K MINI BONUS |
| 21 | A5J3-12 | 8K MINI BONUS |
| 53 | A5J3-15 | LEFT SPINNER |
| 20 | A5J3-11 | 4K SUPER BONUS |
| 15 | A5J3-9 | 8K SUPER BONUS |
| 35 | A5J3-13 | CREDIT INDICATOR |
| 14 | A5J3-4 | 5X BONUS |
| 95 | A5J3-2 | 4X 3 DROP TARGET |
| 91 | A5J3-10 | 4 DROP TARGET "D" (TOP) |
| 56 | A5J3-18 | RIGHT SIDE UPPER TARGET |
| 81 | A5J3-3 | 100K SUPER BONUS |
| 84 | A5J3-14 | 5X 4 DROP TARGET |
| 20 | A5J2-2 | LOWER TOP RIGHT R.O. BUTTON |
| 12 | A5J2-14 | RIGHT OUT SPECIAL |
| 23 | A5J2-15 | LEFT OUT SPECIAL |
| 34 | A5J2-16 | TOP THUMPER BUMPER |
| 98 | A5J2-20 | IN LINE DROP TAR X BALL |
| 85 | A5J2-6 | 30K SAUCER |
| 91 | A5J2-7 | TOP TARGET COLLECT BONUS |
| 60 | A5J2-1 | TOP TARGET SPECIAL |
| 10 | A9J2-7 | UPPER TOP RIGHT R.O. BUTTON |
| 12 | A9J2-14 | TOP SHOOTER ALLEY R.O. BUTTON |
| 54 | A9J2-9 | 3X 15 SECOND CLOCK |
| 43 | A9J2-17 | 2X 15 SECOND CLOCK |
| 25 | A9J3-10 | 3X SAUCER ARROW |
| 13 | A9J3-8 | MIDDLE SHOOTER ALLEY R.O. BUTTON |
| 14 | A9J3-15 | LOWER SHOOTER ALLEY R.O. BUTTON |
| 15 | A9J3-17 | 2X SAUCER ARROW |
| 80 | A9J2-10 | FACE OF MING |
| 57 | A9J2-18 | FACE OF MING |

No lamp on this sheet hangs on A9J3-11.

## Coils

+43 VDC enters on wire 60, printed `A2J1-6`. The three flippers hang on it directly; everything else is behind a `1A. S.B.` fuse on wire 30.

| Wire | Pin | Coil |
| --- | --- | --- |
| 40 | A3J1-8 | LEFT FLIPPER |
| 70 | A3J1-9 | RIGHT FLIPPER |
| 85 (boxed) | A3J1-9 through an `N.O.` contact labelled RIGHT FLIPPER | UPPER RIGHT FLIPPER |
| 95 | A3J1-5 | OUTHOLE KICKER |
| 85 | A3J5-10 | SAUCER KICK UP |
| 78 | A3J5-11 | LEFT THUMPER BUMPER |
| 80 | A3J5-12 | SINGLE DROP TARGET RESET |
| 71 | A3J5-9 | RIGHT THUMPER BUMPER |
| 74 | A3J5-15 | SINGLE DROP TARGET PULL DOWN |
| 67 | A3J5-13 | TOP THUMPER BUMPER |
| 83 | A3J5-14 | LEFT SLINGSHOT |
| 18 | A3J5-8 | RIGHT SLINGSHOT |
| 81 | A3J2-10 | IN LINE DROP TARGET RESET |
| 80 | A3J2-11 | SAUCER KICK DOWN |
| 18 | A3J1-2 | 3 DROP TARGET RESET |
| 67 | A3J1-3 | 4 DROP TARGET RESET |

Each flipper coil has two windings with an `N.C.` contact across one of them. Wire 80 on the saucer kick down pin A3J2-11 is this sheet's number; the back box sheet prints 75 on the same pin.

## General illumination

`GEN. ILLUM.`, 5.9 VAC, one lamp symbol without a count: supply wires 10 (`A2J1-8`) and 70 (`A2J1-5`), `RET.` wires 40 (`A2J1-2`) and 50 (`A2J1-1`).

## The A2J1 pin numbers

This sheet and the cabinet sheet give the same wires different pins on the power module's playfield plug A2J1. The cabinet sheet's numbers agree with the power supply schematic; see `schematic-back-box-and-cabinet.md`.

## Notes

1. (a symbol) INDICATES NOT USED. 2. N/U = NOT USED ON PLAYFIELD. 3. * INDICATES AID TEST POINT. 4. COIL DIODES ARE 1N4004 (E-587-6), ALL CAPACITORS ARE .05 MFD. (E-586-80), SWITCH DIODES ARE 1N4148 (E-587-14). 5. GERMANY ONLY - CAPACITOR .01 MFD @ 500V (E-586-65), drawn across the flipper coils' contacts.
