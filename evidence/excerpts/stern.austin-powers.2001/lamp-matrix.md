# Austin Powers — Lamp Matrix Grid

Transcribed from `Stern_2001_Austin_Powers_Manual_with_paginated_schematics.pdf`, PDF page 36 (printed page 22,
"LAMP MATRIX GRID"), cross-checked against the Playfield Lamp Wiring Diagram on PDF page 108 (printed page 94).
Every cell was visually read from 150 dpi renders of the manual pages.

## Drive columns (header row, 18v)

| Column | Driver IC | Drive wire | Connector |
| --- | --- | --- | --- |
| 1 | U17 | YEL-BRN | J13-P9 |
| 2 | U16 | YEL-RED | J13-P8 |
| 3 | U15 | YEL-ORG | J13-P7 |
| 4 | U14 | YEL-BLK | J13-P6 |
| 5 | U13 | YEL-GRN | J13-P5 |
| 6 | U12 | YEL-BLU | J13-P4 |
| 7 | U11 | YEL-VIO | J13-P3 |
| 8 | U10 | YEL-GRY | J13-P1 |

## Return rows (header column, GND)

| Row | Transistor | Return wire | Connector |
| --- | --- | --- | --- |
| 1 | Q33 | RED-BRN | J12-P1 |
| 2 | Q34 | RED-BLK | J12-P2 |
| 3 | Q35 | RED-ORG | J12-P3 |
| 4 | Q36 | RED-YEL | J12-P4 |
| 5 | Q37 | RED-GRN | J12-P5 |
| 6 | Q38 | RED-BLU | J12-P6 |
| 7 | Q39 | RED-VIO | J12-P8 |
| 8 | Q40 | RED-GRY | J12-P9 |
| 9 | Q41 | RED-WHT | J12-P10 |
| 10 | Q42 | RED | J12-P11 |

## Matrix cells (Lamps 1-80)

Lamp number = (row - 1) x 8 + column. `DOTS` denotes Diode On Terminal Strip.

| Lamp | Row / Col | Name as printed | Bulb Type |
| --- | --- | --- | --- |
| 1 | 1 / 1 | MINI ME 1 (BOTTOM) | #555 Bulb |
| 2 | 1 / 2 | MINI ME 2 | #555 Bulb |
| 3 | 1 / 3 | MINI ME 3 | #555 Bulb |
| 4 | 1 / 4 | MINI ME 4 (TOP) | #555 Bulb |
| 5 | 1 / 5 | IVANA | #555 Bulb |
| 6 | 1 / 6 | ALOTTA | #555 Bulb |
| 7 | 1 / 7 | SPECIAL | #555 Bulb |
| 8 | 1 / 8 | MYSTERY | #44 Bulb |
| 9 | 2 / 1 | (M)OJO | #44 Bulb |
| 10 | 2 / 2 | M(O)JO | #44 Bulb |
| 11 | 2 / 3 | MO(J)O | #44 Bulb |
| 12 | 2 / 4 | MOJ(O) | #44 Bulb |
| 13 | 2 / 5 | LEFT BUMPER (DOTS) | #555 Bulb |
| 14 | 2 / 6 | RIGHT BUMPER (DOTS) | #555 Bulb |
| 15 | 2 / 7 | BOTTOM BUMPER (DOTS) | #555 Bulb |
| 16 | 2 / 8 | SHOOT AGAIN BABY | #555 Bulb |
| 17 | 3 / 1 | BONUS 1 | #44 Bulb |
| 18 | 3 / 2 | BONUS 2 | #44 Bulb |
| 19 | 3 / 3 | BONUS 3 | #44 Bulb |
| 20 | 3 / 4 | BONUS 4 | #44 Bulb |
| 21 | 3 / 5 | BONUS 5 | #555 Bulb |
| 22 | 3 / 6 | BONUS 10 | #555 Bulb |
| 23 | 3 / 7 | BONUS 25 | #555 Bulb |
| 24 | 3 / 8 | BONUS 50 | #555 Bulb |
| 25 | 4 / 1 | BONUS 75 | #44 Bulb |
| 26 | 4 / 2 | BONUS 100 | #555 Bulb |
| 27 | 4 / 3 | BONUS 200 | #555 Bulb |
| 28 | 4 / 4 | BONUS 300 | #555 Bulb |
| 29 | 4 / 5 | BONUS 400 | #555 Bulb |
| 30 | 4 / 6 | BONUS 500 | #555 Bulb |
| 31 | 4 / 7 | BONUS 1000 | #555 Bulb |
| 32 | 4 / 8 | BONUS HELD | #555 Bulb |
| 33 | 5 / 1 | (A)P | #44 Bulb |
| 34 | 5 / 2 | A(P) | #44 Bulb |
| 35 | 5 / 3 | EVIL HENCHMEN | #555 Bulb |
| 36 | 5 / 4 | SUB DRILL | #555 Bulb |
| 37 | 5 / 5 | TIME MACHINE | #555 Bulb |
| 38 | 5 / 6 | LASER BEAM | #555 Bulb |
| 39 | 5 / 7 | FAT BASTARD | #555 Bulb |
| 40 | 5 / 8 | MINI ME | #555 Bulb |
| 41 | 6 / 1 | TOILET 1 (BOTTOM) | #555 Bulb |
| 42 | 6 / 2 | TOILET 2 | #555 Bulb |
| 43 | 6 / 3 | TOILET 3 | #555 Bulb |
| 44 | 6 / 4 | TOILET 4 (TOP) | #555 Bulb |
| 45 | 6 / 5 | (S)HAG | #555 Bulb |
| 46 | 6 / 6 | S(H)AG | #555 Bulb |
| 47 | 6 / 7 | SH(A)G | #555 Bulb |
| 48 | 6 / 8 | SHA(G) | #555 Bulb |
| 49 | 7 / 1 | LASER BEAM 1 (BOTTOM) | #555 Bulb |
| 50 | 7 / 2 | LASER BEAM 2 | #555 Bulb |
| 51 | 7 / 3 | LASER BEAM 3 | #555 Bulb |
| 52 | 7 / 4 | LASER BEAM 4 (TOP) | #44 Bulb |
| 53 | 7 / 5 | FIRE BUTTON | #555 Bulb |
| 54 | 7 / 6 | DR. EVIL SPOTLIGHT X2 (DOTS) | #555 Bulbs (X2) |
| 55 | 7 / 7 | NOT USED | (blank) |
| 56 | 7 / 8 | NOT USED | (blank) |
| 57 | 8 / 1 | TIME MACHINE 1 (BOTTOM) | #555 Bulb |
| 58 | 8 / 2 | TIME MACHINE 2 | #555 Bulb |
| 59 | 8 / 3 | TIME MACHINE 3 | #555 Bulb |
| 60 | 8 / 4 | TIME MACHINE 4 (TOP) | #555 Bulb |
| 61 | 8 / 5 | MOON BASE | #555 Bulb |
| 62 | 8 / 6 | VIRTUCON | #555 Bulb |
| 63 | 8 / 7 | MOJO | #555 Bulb |
| 64 | 8 / 8 | EXTRA BALL | #44 Bulb |
| 65 | 9 / 1 | SUB DRILL 1 (BOTTOM) | #555 Bulb |
| 66 | 9 / 2 | SUB DRILL 2 | #555 Bulb |
| 67 | 9 / 3 | SUB DRILL 3 | #555 Bulb |
| 68 | 9 / 4 | SUB DRILL 4 (TOP) | #555 Bulb |
| 69 | 9 / 5 | NOT USED | (blank) |
| 70 | 9 / 6 | NOT USED | (blank) |
| 71 | 9 / 7 | NOT USED | (blank) |
| 72 | 9 / 8 | NOT USED | (blank) |
| 73 | 10 / 1 | EVIL HENCHMEN 1 (BOT) | #555 Bulb |
| 74 | 10 / 2 | EVIL HENCHMEN 2 | #555 Bulb |
| 75 | 10 / 3 | EVIL HENCHMEN 3 | #555 Bulb |
| 76 | 10 / 4 | EVIL HENCHMEN 4 (TOP) | #555 Bulb |
| 77 | 10 / 5 | NOT USED | (blank) |
| 78 | 10 / 6 | NOT USED | (blank) |
| 79 | 10 / 7 | NOT USED | (blank) |
| 80 | 10 / 8 | NOT USED | (blank) |
