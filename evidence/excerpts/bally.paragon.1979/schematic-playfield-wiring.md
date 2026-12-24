# Paragon - playfield wiring: switch matrix, coils, lamps and general illumination (W-1192-11)

Source: `Bally_1979_Paragon_Schematic_Diagrams_paginated.pdf`, PDF page 10, the drawing named "SWITCH MATRIX", material "PARAGON", Bally game "#1167-E", part number W-1192-11, titled "PLAYFIELD A6" below the wiring; approval dates 4-4-79. Read from the 300 dpi scan. The number beside each connector pin is the printed wire code. An empty matrix cell means the sheet draws the contact symbol and its diode there without a name.

## Switch matrix, MPU connector A4J2

Strobes: ST0 A4J2-1 wire 51; ST1 A4J2-2 wire 93; ST2 A4J2-3 wire 52; ST3 A4J2-4 wire 53; ST4 A4J2-5 wire 31. All contacts are drawn open, each with its own series diode.

| return | pin | wire | ST0 | ST1 | ST2 | ST3 | ST4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I0 | A4J2-8 | 54 | DROP TARGET IN LINE "D" (TOP) | | DROP TARGET "C" (BOTTOM) | | SPINNER |
| I1 | A4J2-9 | 56 | "C" | | "B" | TOP CENTER ROLL OVER BUTTON | TOP RIGHT, GOLDEN CLIFFS R.O. BUTTON. DROP TARGET REB. |
| I2 | A4J2-10 | 57 | "B" | *(handwritten: #2 Coin)* | "A" (TOP) | 500 POINT REBOUND (2) | RIGHT SLINGSHOT |
| I3 | A4J2-11 | 58 | "A" (BOTTOM) | | | WATER FALL LANE R.O. BUTTON | LEFT SLINGSHOT |
| I4 | A4J2-12 | 60 | | | | CENTER TARGET *(capacitor)* | BOTTOM THUMPER BUMPER *(capacitor)* |
| I5 | A4J2-13 | 63 | | | RIGHT OUTLANE | TOP CENTER TARGET *(capacitor)* | CENTER THUMPER BUMPER *(capacitor)* |
| I6 | A4J2-14 | 65 | TILT | | RIGHT FLIPPER FEEDER LANE | TREASURE CHAMBER SAUCER | RIGHT THUMPER BUMPER *(capacitor)* |
| I7 | A4J2-15 | 70 | OUTHOLE | | PARAGON SAUCER | GOLDEN CLIFFS SAUCER | LEFT THUMPER BUMPER *(capacitor)* |

Only the 500 point rebound carries a count, "(2)". The sheet draws one symbol per cell; it prints no count at the slingshots.

## Coils

Supply: "+ 43 VDC", A2J1-6 wire 60. The four flippers hang on wire 60. A fuse drawn as "1A.S.B." feeds wire 30, and every other playfield coil hangs on wire 30. Every coil has a diode across it.

| coil | pin | wire | drawn path |
| --- | --- | --- | --- |
| LEFT FLIPPER | A3J1-8 | 40 | N.C. contact across its second winding |
| UPPER LEFT FLIPPER | A3J1-8 | 40 | N.C. contact across its second winding; returns on wire 90 through the N.O. contact "LEFT FLIPPER E.O.S." |
| RIGHT FLIPPER | A3J1-9 | 70 | N.C. contact across its second winding |
| UPPER RIGHT FLIPPER | A3J1-9 | 70 | N.C. contact across its second winding; returns on wire 50 through the N.O. contact "RIGHT FLIPPER E.O.S." |
| OUTHOLE KICKER | A3J1-5 | 95 | |
| TREASURE CHAMBER SAUCER | A3J5-10 | 74 | |
| PARAGON SAUCER | A3J5-11 | 78 | |
| GOLDEN CLIFFS SAUCER | A3J5-12 | 75 | |
| LEFT THUMPER BUMPER | A3J5-9 | 71 | |
| RIGHT THUMPER BUMPER | A3J5-15 | 85 | |
| CENTER THUMPER BUMPER | A3J5-13 | 80 | |
| LEFT SLINGSHOT | A3J5-14 | 83 | |
| RIGHT SLINGSHOT | A3J5-8 | 18 | |
| 3 DROP TARGET RESET | A3J5-7 | 81 | |
| DROP TARGET (IN LINE) | A3J1-2 | 67 | |
| BOTTOM THUMPER BUMPER | A3J1-3 | 81 | |

## General illumination

One lamp symbol labelled "GEN. ILLUM.", with no count: "5.9 VAC" from A2J1-8 (wire 10) and A2J1-5 (wire 70), "RET." to A2J1-2 (wire 40) and A2J1-1 (wire 50).

## Lamps

Feature lamp bus "A2J1-7 FEATURE LAMP BUS", wire 20, "5.4 VDC". One lamp symbol per line.

| pin | wire | printed | pin | wire | printed |
| --- | --- | --- | --- | --- | --- |
| A5J1-18 | 58 | 1 K BONUS | A5J3-26 | 38 | 3 K BONUS |
| A5J1-19 | 60 | 5 K BONUS | A5J3-25 | 36 | 7 K BONUS |
| A5J1-17 | 57 | 9 K BONUS | A5J3-19 | 67 | 20 K SUPER BONUS |
| A5J1-23 | 56 | 40 K SUPER BONUS | A5J3-17 | 27 | 15 K DROP TARGET |
| A5J1-14 | 54 | 25 K DROP TARGET | A5J3-16 | 25 | PARAGON SAUCER SPECIAL |
| A5J1-15 | 13 | 2 X BONUS | A5J3-23 | 98 | 5 X BONUS |
| A5J1-16 | 12 | SAUCER "P" | A5J3-27 | 40 | SAUCER "R" |
| A5J1-28 | 78 | SAUCER "G" | A5J3-21 | 30 | CENTER "R" |
| A5J1-24 | 50 | CENTER "P" | A5J3-20 | 64 | CENTER "N" |
| A5J1-25 | 90 | CENTER "G" | A5J3-22 | 23 | S. P. S. A. |
| A5J1-26 | 91 | N/U | A5J3-24 | 72 | 6 K GOLDEN CLIFF |
| A5J1-27 | 53 | 2 K GOLDEN CLIFF | A5J3-1 | 10 | 4 K BONUS |
| A5J1-1 | 41 | 2 K BONUS | A5J3-12 | 21 | 8 K BONUS |
| A5J1-9 | 52 | 6 K BONUS | A5J3-15 | 53 | 30 K SUPER BONUS |
| A5J1-8 | 51 | 10 K BONUS | A5J3-11 | 20 | 20 K DROP TARGET |
| A5J1-3 | 45 | 10 K DROP TARGET | A5J3-9 | 15 | 5 X TREASURE SAUCER |
| A5J1-2 | 43 | WATER LANE SPECIAL | A5J3-13 | 13 | CREDIT INDICATOR |
| A5J1-10 | 32 | 3 X BONUS | A5J3-4 | 14 | SAUCER "A" (RIGHT) |
| A5J1-7 | 34 | SAUCER "A" (LEFT) | A5J3-2 | 95 | SPECIAL TREASURE SAUCER |
| A5J1-6 | 25 | SAUCER "O" | A5J3-10 | 91 | CENTER (A) (RIGHT) |
| A5J1-5 | 48 | CENTER "A" (LEFT) | A5J3-18 | 56 | SPECIAL DROP TARGET |
| A5J1-11 | 65 | CENTER "O" | A5J3-3 | 81 | EXTRA BALL TREASURE SAUCER |
| A5J1-4 | 35 | N/U | A5J3-14 | 84 | 8 K GOLDEN CLIFF |
| A5J1-12 | 61 | 4 K GOLDEN CLIFF | A5J1-13 | 96 | SAUCER "N" |

Through "TO W-1187-11": A5J2-1 wire 60 20 K GOLDEN CLIFF; A5J2-2 wire 20 10 K GOLDEN CLIFF; A5J2-14 wire 12 10 K WATER LANE; A5J2-15 wire 32 5 K WATER LANE; A5J2-16 wire 34 SPINNER (1) (BOTTOM); A5J2-20 wire 35 SPINNER (2); A5J2-6 wire 85 SPINNER (3); A5J2-7 wire 91 SPINNER (4) (TOP).

## Notes printed on the sheet

> 1. INDICATES NOT USED
> 2. N/U = NOT USED ON PLAYFIELD
> 3. * INDICATES AID TEST POINT
> 4. ALL DIODES ARE IN4004 ,(E-587-6)
>    ALL CAPACITORS ARE .05 MFD. (E-586-80)
