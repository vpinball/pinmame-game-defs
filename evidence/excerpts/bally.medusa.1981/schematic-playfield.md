# Medusa playfield wiring diagram (W-1192-31c)

Source: `Bally_1981_Medusa_Schematics_paginated.pdf`, SHA-256 `a4a8d3c6717cde7afc8015e556400ddec19c420bc1f3990977c8514a872b93b6`, PDF page 2, sheet W-1192-31c "WIRING DIAGRAM PLAYFIELD", assembly "PLAYFIELD A6". Transcribed from the native 6616 x 4677 render and read a second time against it. Wire numbers are Bally's two-digit colour codes, literal.

## Feature lamps

Every row runs from the lamp driver pin to one lamp symbol on the "FEATURE LAMP BUS", 5.4 VDC, A2J1-5, wire 20. The number is the public lamp that the pin carries on the A5 sheet; the sheet itself prints the function. The three rows marked N/U and the expander row A5J3-25 have a lamp symbol like every other row, so the printed words, not the symbols, say what is fitted.

| Pin | Wire | Public lamp | Function |
| --- | --- | ---: | --- |
| A5J1-18 | 58 | 1 | 10K RIGHT GATE LANE |
| A5J1-19 | 60 | 2 | 50K RIGHT GATE LANE |
| A5J1-17 | 57 | 3 | 50K SAUCER |
| A5J1-23 | 12 | 4 | L & R GATE LANE ARROW |
| A5J1-14 | 67 | 5 | 2X LEFT GATE LANE |
| A5J1-15 | 13 | 6 | 1K MEDUSA BONUS |
| A5J1-16 | 15 | 7 | 5K MEDUSA BONUS |
| A5J1-28 | 78 | 8 | 9K MEDUSA BONUS |
| A5J1-24 | 50 | 9 | SPECIAL SAUCER |
| A5J1-25 | 75 | 10 | TOP "B" ARROW |
| A5J1-26 | 91 | (none) | N/U |
| A5J1-27 | 53 | 12 | #1 TARGET ARROW |
| A5J1-1 | 41 | 17 | 20K RIGHT GATE LANE |
| A5J1-9 | 43 | 18 | SPECIAL RIGHT GATE LANE |
| A5J1-8 | 51 | 19 | 100K SAUCER |
| A5J1-3 | 45 | 20 | 3 ADVANCE OLYMPUS |
| A5J1-2 | 52 | 21 | 3X LEFT GATE LANE,2X BONUS |
| A5J1-10 | 23 | 22 | 2K MEDUSA BONUS |
| A5J1-7 | 34 | 23 | 6K MEDUSA BONUS |
| A5J1-6 | 25 | 24 | 10K MEDUSA BONUS |
| A5J1-5 | 48 | 25 | SAUCER BONUS ARROW |
| A5J1-11 | 65 | 26 | TOP "A" ARROW |
| A5J1-4 | 35 | (none) | N/U |
| A5J1-12 | 61 | 28 | #2 TARGET ARROW |
| A5J1-13 | 30 | 40 | 20K MEDUSA BONUS |
| A5J3-26 | 43 | 33 | 30K RIGHT GATE LANE |
| A5J3-25 | 36 | 34 | TO AUX. EXPANDER J1-2 |
| A5J3-19 | 67 | 35 | 150K SAUCER |
| A5J3-17 | 13 | 36 | 2 ADVANCE OLYMPUS |
| A5J3-16 | 25 | 37 | 5X LEFT GATE LANE,3X BONUS |
| A5J3-23 | 98 | 38 | 3K MEDUSA BONUS |
| A5J3-27 | 40 | 39 | 7K MEDUSA BONUS |
| A5J3-21 | 64 | 41 | LAST BALL X-TENDED PLAY |
| A5J3-20 | 78 | 42 | 60K MEDUSA BONUS |
| A5J3-22 | 23 | 43 | SAME PLAYER SHOOT AGAIN |
| A5J3-24 | 72 | 44 | #3 TARGET ARROW |
| A5J3-1 | 10 | 49 | 40K RIGHT GATE LANE |
| A5J3-12 | 21 | (none) | N/U |
| A5J3-15 | 53 | 51 | 200K SAUCER |
| A5J3-11 | 20 | 52 | 1 ADVANCE OLYMPUS |
| A5J3-9 | 15 | 53 | 50K LEFT GATE LANE,5X BONUS |
| A5J3-13 | 35 | 59 | CREDIT INDICATOR |
| A5J3-4 | 14 | 55 | 8K MEDUSA BONUS |
| A5J3-2 | 95 | 56 | 40K MEDUSA BONUS |
| A5J3-10 | 91 | 57 | SAUCER X-TENDED PLAY ARROW |
| A5J3-18 | 56 | 58 | 80K MEDUSA BONUS |
| A5J3-3 | 81 | 54 | 4K MEDUSA BONUS |
| A5J3-14 | 84 | 60 | #21 TOP OF PANEL (RIGHT) |
| A5J2-2 | 20 | 47 | TOP MIDDLE BACK TARGET |
| A5J2-14 | 12 | 15 | 150K COLOSSUS BONUS |
| A5J2-15 | 23 | 31 | COLOSSUS SPECIAL |
| A5J2-20 | 98 | 30 | 60K COLOSSUS BONUS |
| A5J2-6 | 10 | 46 | 90K COLOSSUS BONUS |
| A5J2-7 | 91 | 62 | 120K COLOSSUS BONUS |
| A5J2-1 | 60 | 63 | SPECIAL MEDUSA |
| A5J2-16 | 34 | 14 | 30K COLOSSUS BONUS |

## Coils

Playfield coils hang on +43 VDC, A2J1-7, wire 60. A 1 A slow-blow fuse on the playfield feeds them on wire 30.

| Control pin | Wire | Load as drawn |
| --- | --- | --- |
| A3J5-8 | 18 | TOP RIGHT SLINGSHOT |
| A3J5-14 | 83 | BOTTOM RIGHT SLINGSHOT |
| A3J5-11 | 78 | BOTTOM RIGHT THUMPER BUMPER |
| A3J5-12 | 80 | BOTTOM LEFT THUMPER BUMPER |
| A3J5-9 | 71 | TOP LEFT THUMPER BUMPER |
| A3J5-15 | 74 | TOP RIGHT THUMPER BUMPER |
| A3J5-13 | 67 | LEFT SLINGSHOT |
| A3J5-10 | 85 | OUTHOLE / SAUCER |
| A3J2-11 | 95 | #2 / #3 TOP DROP TARGET |
| A3J2-12 | 81 | #4 / #5 TOP DROP TARGET |
| A3J2-5 | 85 | #6 / #7 TOP DROP TARGET |
| A3J2-10 | 71 | 7 DROP TARGET RESET / #1 TOP DROP TARGET |
| A3J1-2 | 78 | 4 DROP TARGET RESET / CLOSE MOVABLE FLIPPER |
| A3J1-3 | 74 | KNOCKER / OPEN MOVABLE FLIPPER (the cabinet sheet draws the same knocker on this pin) |
| A3J1-8 | 40 | LEFT FLIPPERS |
| A3J1-9 | 70 | RIGHT FLIPPERS |

The sheet draws no coil for the Shield of the Gods post and no A3J1-5; that coil is only on the A3 sheet. The expander's two load buses are wires 67 and 91. Each upper flipper coil is fed through an N.O. contact on the lower flipper of the same side, wire 18 on the left and 83 on the right.

A "SOLENOID EXPANDER LITE" is drawn beside the expander A15, between its J1-2, wire 36, and the switched illumination bus.

Wire disagreement: A5J2-6, 90K COLOSSUS BONUS, is wire 10 here. The back box sheet prints 85 for that pin in its lamp column, its table A and its 12-pin plug table.

## Switches

The matrix matches the identification table (manual-io.md). Capacitors are drawn on 12, 13, 14, 27, 29, 30 and 37 to 40. A TILT contact stands in this playfield matrix at ST1, I6 (wire 65, A4J2-14); the cabinet sheet draws the plumb bob and the roll cage on the same strobe and return. The movable flipper contact stands on ST5, I0 with the words "CLOSED WHEN MOVABLE FLIPPERS ARE OPEN". A 3.3 K ohm resistor leads to A4J4-16, wire 96.

## General illumination

| Pin | Wire | |
| --- | --- | --- |
| A2J1-4 | 10 | 5.9 VAC |
| A2J1-1 | 70 | 5.9 VAC |
| A2J1-6 | 40 | RET. |
| A2J1-3 | 50 | RET. |

One lamp symbol, "GEN. ILLUM.", stands for the string and no count is printed. Off the same feed two N.C. contacts are drawn: the one at "TOP LEFT FLIPPER" leads on wire 75 to two lamps marked BOTTOM LEFT FLIPPER, the one at "TOP RIGHT FLIPPER" on wire 20 to two lamps marked BOTTOM RIGHT FLIPPER. The four lamps share the return 40 / 50.
