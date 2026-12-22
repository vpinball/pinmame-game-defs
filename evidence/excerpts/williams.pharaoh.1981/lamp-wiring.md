# Pharaoh — Playfield Lamp Wiring Diagram (`16P-504-101`, PDF pages 37-38 / printed 24)

## Connector routing
- Columns 1-8: `2J5/2P5` -> `8P2/8J2` (pins 3-10) -> `8P5/8J5` (pins 3-10, lower playfield only; pin 7 unlabeled on 8P5 side).
  - Col 1 `YEL-BRN` `2J5-8` `8P2-3` `8P5-3` (with `*` tap to backbox)
  - Col 2 `YEL-RED` `2J5-9` `8P2-4` `8P5-4`
  - Col 3 `YEL-ORN` `2J5-6` `8P2-5` `8P5-5`
  - Col 4 `YEL-BLK` `2J5-7` `8P2-6` `8P5-6`
  - Col 5 `YEL-GRN` `2J5-3` `8P2-7` (with `*` tap to backbox)
  - Col 6 `YEL-BLU` `2J5-5` `8P2-8` `8P5-8` (with `*` tap to backbox)
  - Col 7 `YEL-VIO` `2J5-1` `8P2-9` `8P5-9`
  - Col 8 `YEL-GRY` `2J5-2` `8P2-10` `8P5-10`
- Rows 1-8: `2J7/2P7` -> `8P2/8J2` (pins 11-18) -> `8P5/8J5` (pins 11-18); every row carries a `*` tap to the backbox.
- TYPICAL inset: one bulb in series with one diode between COLUMN and ROW.
- Notes printed on sheet: `* SEE INSERT BOARD WIRING DIAGRAM FOR CONNECTIONS FOR BACKBOX LAMPS.` and `ONLY CONNECTIONS TO LAMPS IN LOWER PLAYFIELD ARE ROUTED THRU 8P5/8J5.`

## Matrix location grid (column-major 01-64, matching PinMAME public addresses)
- Col 1 (`01-08`): `01-07` BACKBOX; `08` LOWER.
- Col 2 (`09-16`): `09-16` LOWER.
- Col 3 (`17-24`): `17-20` LOWER; `21-24` UPPER.
- Col 4 (`25-32`): `25-31` UPPER; `32` LOWER.
- Col 5 (`33-40`): `33-34` UPPER; `35` LOWER; `36-40` BACKBOX.
- Col 6 (`41-48`): `41-42` BACKBOX; `43-48` UPPER.
- Col 7 (`49-56`): `49-56` LOWER.
- Col 8 (`57-64`): `57-64` LOWER.
(Totals: 14 BACKBOX, 19 UPPER, 31 LOWER = 64.)

## Printed `Bulb No.` list on page 38 (verbatim, row-major order across Figure 1)

The `Bulb No.` list numbers across Figure 1's rows (`(row - 1) * 8 + col`), unlike the column-major grid on the same page, the insert board, and PinMAME (`(col - 1) * 8 + row`).

| Bulb No. | Function (verbatim) |
| --- | --- |
| 01 | Same Player Shoots Again (Backbox) |
| 02 | Left Magnet, Bottom Arrow |
| 03 | 2X Scoring |
| 04 | "A" |
| 05 | Slaves Tomb Extra Ball When Lit |
| 06 | "O" |
| 07 | "1" Bonus |
| 08 | "9" Bonus |
| 09 | Ball in Play |
| 10 | Left Magnet, 2+ Arrow |
| 11 | Hidden Tomb Collect Bonus |
| 12 | "O" |
| 13 | Upper Eject Hole Arrow |
| 14 | "H" |
| 15 | "2" Bonus |
| 16 | "10" Bonus |
| 17 | Tilt |
| 18 | Left Magnet 4+ Arrow |
| 19 | Lower Center 3-Bank |
| 20 | "H" |
| 21 | Lower Eject Hole Arrow |
| 22 | Extra Ball When Lit Hidden Tomb |
| 23 | "3" Bonus |
| 24 | "20" Bonus |
| 25 | Game Over |
| 26 | Right Magnet Bottom Arrow |
| 27 | Lower Right 3-Bank |
| 28 | Upper Bull's-Eye Target |
| 29 | "P" (Backbox) |
| 30 | Slaves Tomb General Illumination |
| 31 | "4" Bonus |
| 32 | "30" Bonus |
| 33 | Match |
| 34 | Right Magnet 2+ Arrow |
| 35 | "P" (Playfield) |
| 36 | Upper Left 3-Bank Bottom Arrow |
| 37 | "H" |
| 38 | Captive Ball General Illumination |
| 39 | "5" Bonus |
| 40 | "40" Bonus |
| 41 | High Score to Date |
| 42 | Right Magnet 4+ Arrow |
| 43 | "H" |
| 44 | Upper Left 3-Bank Center Arrow |
| 45 | "A" |
| 46 | Upper Center 3-Bank Left Arrow |
| 47 | "6" Bonus |
| 48 | 2X |
| 49 | Bonus Ball Timer |
| 50 | Left ? Lane |
| 51 | "A" |
| 52 | Upper Left 3-Bank Top Arrow |
| 53 | "R" |
| 54 | Upper Center 3-Bank Center Arrow |
| 55 | "7" Bonus |
| 56 | 3X |
| 57 | Same Player Shoots Again (Playfield) |
| 58 | Right ? Lane |
| 59 | "R" |
| 60 | Lower Bull's-Eye Target |
| 61 | "A" |
| 62 | Upper Center 3-Bank Right Arrow |
| 63 | "8" Bonus |
| 64 | 5X |

## General Illumination (6.3 VAC, bottom of page 37)
- `8J8/8P8`: `YEL` (pin 5) and `YEL-WHT` (pin 2) feed upper playfield G.I. bulbs; `VIO` (pin 1) and `WHT` (pin 4) route through `8P5/8J5` (pins 1, 2) to lower playfield G.I. bulbs (drawn with continuation dashes; no total bulb count printed).
