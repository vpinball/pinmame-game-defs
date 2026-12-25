# Embryon wiring sheets: playfield, back box and cabinet

Literal rows of the three sheets, read from the native TIFF scans. `[blank]` marks a cell without print.

## W-1192-29c, WIRING DIAGRAM PLAYFIELD (`switch.tif`)

### Switch matrix

| Return | Wire | Pin | ST 0 | ST 1 | ST 2 | ST 3 | ST 4 |
|---|---|---|---|---|---|---|---|
| I 0 | 54 | A4J2-8 | 10 POINT REBOUND (4) | [blank] | BACK TARGET, wire 50, SINGLE DROP TARGET | 3 LEFT DROP TARGETS (UPPER) | RIGHT CENTER INSIDE TARGET |
| I 1 | 63 | A4J2-9 | ROLLOVER BUTTON (3) | [blank] | SPINNER | 3 LEFT DROP TARGETS (CENTER) | LEFT CENTER INSIDE TARGET |
| I 2 | 57 | A4J2-10 | RIGHT FLIPPER BUTTON | [blank] | TOP CENTER ROLLOVER | 3 LEFT DROP TARGETS (LOWER) | RIGHT SLINGSHOT |
| I 3 | 78 | A4J2-11 | SAUCER | "A" ROLLOVER | 3 TOP DROP TARGETS (UPPER) | LEFT SIDE CAPTIVE BALL TARGET | LEFT SLINGSHOT |
| I 4 | 60 | A4J2-12 | #1 LEFT & RIGHT OF OUTHOLE | "B" ROLLOVER | 3 TOP DROP TARGETS (CENTER) | CENTER RIGHT UPPER TARGET | RIGHT BOTTOM THUMPER BUMPER |
| I 5 | 56 | A4J2-13 | [blank] | RIGHT OUTLANE | 3 TOP DROP TARGETS (LOWER) | CENTER RIGHT LOWER TARGET | RIGHT TOP THUMPER BUMPER |
| I 6 | 65 | A4J2-14 | TILT | LEFT OUTLANE | #1 ROLLOVER | CENTER LEFT LOWER TARGET | LEFT BOTTOM THUMPER BUMPER |
| I 7 | 52 | A4J2-15 | OUTHOLE | [blank] | #2 ROLLOVER | CENTER LEFT UPPER TARGET | LEFT TOP THUMPER BUMPER |

| Strobe | Wire | Pin |
|---|---|---|
| ST 0 | 51 | A4J2-1 |
| ST 1 | 70 | A4J2-2 |
| ST 2 | 93 | A4J2-3 |
| ST 3 | 53 | A4J2-4 |
| ST 4 | 31 | A4J2-5 |

The returns are numbered by hand. The sheet draws a switch with its diode in every cell, the blank ones included.

### Coils

+43 VDC comes on wire 60 from A2J1-7. The flippers hang on it directly; behind a 1A S.B. fuse it goes on as wire 30 to the other coils.

| Wire | Pin | Literal label |
|---|---|---|
| 40 | A3J1-8 | LEFT FLIPPER |
| 70 | A3J1-9 | RIGHT FLIPPER, and through a N.O. contact marked RIGHT FLIPPER and wire 85 the UPPER RIGHT FLIPPER |
| 80 | A3J5-3 | RIGHT OUTLANE FLIPPER |
| 85 | A3J5-10 | [blank] |
| 78 | A3J5-11 | LEFT TOP THUMPER BUMPER |
| 80 | A3J5-12 | [blank] |
| 71 | A3J5-9 | LEFT BOTTOM THUMPER BUMPER |
| 74 | A3J5-15 | RIGHT TOP THUMPER BUMPER |
| 67 | A3J5-13 | RIGHT BOTTOM THUMPER BUMPER |
| 83 | A3J5-14 | LEFT SLINGSHOT |
| 18 | A3J5-8 | RIGHT SLINGSHOT |
| 81 | A3J5-7 | [blank] |
| 71 | A3J2-10 | TOP 3 DROP TARGET RESET |
| 91 | A3J2-11 | SAUCER |
| 81 | A3J2-12 | OUTHOLE KICKER |
| 75 | A3J2-9 | LEFT 3 DROP TARGET RESET |
| 74 | A3J2-4 | SINGLE DROP TARGET RESET |

### General illumination

One lamp symbol, GEN. ILLUM., 5.9 VAC: wires 10 (A2J1-4) and 70 (A2J1-1); RET.: wires 40 (A2J1-6) and 50 (A2J1-3). No count is printed.

### Lamp flasher driver, J1

| Pin | Wire | Literal label |
|---|---|---|
| 1 | 85 | GRD. A2J1-9 |
| 2 | 20 | SW. ILL. BUSS A2J1-5 |
| 3 | 95 | LAMP DRIVER BOARD SCR A5J3-2 |
| 4 | N/U | [blank] |
| 5 | KEY | [blank] |
| 6 | 80 | TO 921 LAMPS (four in series) +43 |

### Feature lamps, 5.4 VDC

| Wire | Pin | Literal label |
|---|---|---|
| 58 | A5J1-18 | 1K BONUS |
| 60 | A5J1-19 | 5K BONUS |
| 57 | A5J1-17 | 9K BONUS |
| 12 | A5J1-23 | 20K BONUS |
| 54 | A5J1-14 | 2X BONUS |
| 13 | A5J1-15 | BOTTOM ROLLOVER BUTTON |
| 90 | A5J1-16 | "E" |
| 78 | A5J1-28 | "Y" |
| 50 | A5J1-24 | "A" LANE |
| 75 | A5J1-25 | 25K ARROW (TOP LANES) |
| 91 | A5J1-26 | N/U |
| 53 | A5J1-27 | RIGHT BOTTOM THUMPER BUMPER |
| 41 | A5J1-1 | 2K BONUS |
| 43 | A5J1-9 | 6K BONUS |
| 51 | A5J1-8 | 10K BONUS |
| 45 | A5J1-3 | 40K BONUS |
| 52 | A5J1-2 | 3X BONUS |
| 23 | A5J1-10 | MIDDLE ROLLOVER BUTTON |
| 34 | A5J1-7 | "M" |
| 25 | A5J1-6 | "O" |
| 48 | A5J1-5 | "B" LANE |
| 65 | A5J1-11 | 50K ARROW (TOP LANES) |
| 35 | A5J1-4 | N/U |
| 61 | A5J1-12 | RIGHT TOP THUMPER BUMPER |
| 96 | A5J1-13 | "N" |
| 43 | A5J3-26 | 3K BONUS |
| 36 | A5J3-25 | 7K BONUS |
| 67 | A5J3-19 | RIGHT OUTLANE SPECIAL |
| 13 | A5J3-17 | BONUS SPECIAL |
| 25 | A5J3-16 | 4X BONUS |
| 98 | A5J3-23 | TOP ROLLOVER BUTTON |
| 40 | A5J3-27 | "B" |
| 30 | A5J3-21 | "1" LANE |
| 64 | A5J3-20 | EXTRA BALL ARROW (TOP LANES) |
| 23 | A5J3-22 | SAME PLAYER SHOOT AGAIN |
| 72 | A5J3-24 | LEFT BOTTOM THUMPER BUMPER |
| 10 | A5J3-1 | 4K BONUS |
| 21 | A5J3-12 | 8K BONUS |
| 53 | A5J3-15 | LEFT OUTLANE SPECIAL |
| 20 | A5J3-11 | N/U |
| 15 | A5J3-9 | 5X BONUS |
| 35 | A5J3-13 | CREDIT INDICATOR |
| 14 | A5J3-4 | "R" |
| 95 | A5J3-2 | TO PIN 3 LAMP FLASH DRIVER |
| 91 | A5J3-10 | "2" LANE |
| 56 | A5J3-18 | SPECIAL ARROW (TOP LANES) |
| 81 | A5J3-3 | SAUCER ARROW |
| 84 | A5J3-14 | LEFT TOP THUMPER BUMPER |
| 20 | A2J1-5 | FEATURE LAMP BUS |

Handwriting on this copy of the sheet: "Orange" at wire 70, "Brown" at wire 60 and "bl, w" at wire 85, which is what the printed code of the
back box sheet gives for them.

## W-1187-29c, WIRING DIAGRAM BACKBOX (`wiring2.tif`)

### WIRE COLOR CODE

| Digit | Color |
|---|---|
| 1 | RED |
| 2 | BLUE |
| 3 | YELLOW |
| 4 | GREEN |
| 5 | WHITE |
| 6 | BROWN |
| 7 | ORANGE |
| 8 | BLACK |
| 9 | GRAY |
| 0 | NO TRACE |

A wire's number names its body and its trace: 45 is green with a white trace, 40 plain green.

### Insert (A1): switched lamps on the 5.4 V.D.C. SWITCHED ILL. BUS, wire 20, A2J3-11

| Wire | Pin | Literal label |
|---|---|---|
| 12 | A5J2-14 | "Y" |
| 23 | A5J2-15 | "O" |
| 20 | A5J2-2 | "N" |
| 60 | A5J2-1 | [blank] |
| 47 | A5J2-21 | SHOOT AGAIN |
| 95 | A5J2-11 | GAME OVER |
| 35 | A5J2-10 | TILT |
| 34 | A5J2-16 | "E" |
| 98 | A5J2-20 | "M" |
| 85 | A5J2-6 | "B" |
| 91 | A5J2-7 | "R" |
| 97 | A5J2-23 | HIGH SCORE |
| 70 | A5J2-8 | MATCH |
| 62 | A5J2-22 | BALL IN PLAY |

### Insert (A1): general illumination

One lamp symbol, GEN ILL. LAMPS ( ), the count left empty, 5.9 V.A.C.: wires 10/70 to A2J4-8 and A2J4-9, wires 50/40 to A2J4-1 and A2J4-4.

### Panel to back box plug, rows of the captive-ball lamps

| From | Pin | Wire |
|---|---|---|
| A9J2-13 | 5 | 40 |
| A9J2-6 | 7 | 45 |

## W-1186-12c, WIRING DIAGRAM-CABINET (`switch1.tif`)

| Strobe | Return | Contacts drawn |
|---|---|---|
| ST0, wire 13, A4J3-2 | I5, wire 25, A4J3-14 | CREDIT RESET |
| ST0, wire 13, A4J3-2 | I6, wire 27, A4J3-15 | TILT PLUMB BOB and TILT ROLL CAGE, side by side |
| ST1, wire 14, A4J3-3 | I0, wire 15, A4J3-9 | COIN NO. 3 |
| ST1, wire 14, A4J3-3 | I1, wire 65, A4J3-10 | COIN NO. 1 |
| ST1, wire 14, A4J3-3 | I2, wire 20, A4J3-11 | COIN NO. 2 |
| ST1, wire 14, A4J3-3 | I7, wire 30, A4J3-16 | SLAM (coin door) and SLAM (cabinet), each with its own diode |
| STO, wire 51, A4J2-1 | I2, wire 57, A4J2-10 | RIGHT FLIPPER BUTTON SWITCH |

LEFT FLIPPER SWITCH, wire 20, A3J2-2, and RIGHT FLIPPER SWITCH, wire 10, A3J2-1, both to wire 70, A2J2-2 (FLIP SW RETURN).
COIN LOCK OUT: +43 VDC wire 40, A2J2-4; wire 36, A3J2-8. KNOCKER: wire 40, A2J2-4; wire 85, A3J2-5.
GEN. ILL. BUS (5.9 VAC): three lamps, wire 38, A2J2-6, and wire 41, A2J2-3.
