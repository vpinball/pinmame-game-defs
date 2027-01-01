# Laser War lamp chart, location drawing and playfield wiring

Sources: `A` is the English instruction manual (42 pages), `B` the second scan with complete wiring pages (51 pages). Read from renders; the text layer of `A` gave a second reading.

## Lamp I.D. Chart (A, PDF page 21, printed page 19)

Columns are lamp drives, rows are lamp returns. Each cell prints the number below its name.

| Return | 1 YEL-BRN | 2 YEL-RED | 3 YEL-ORN | 4 YEL-BLK | 5 YEL-GRN | 6 YEL-BLU | 7 YEL-VIO | 8 YEL-GRY |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 RED-BRN | 1 Ball in Play | 9 Cannon Red | 17 Red Target (Center) | 25 Yellow Target (Center) | 33 Blue Target (Center) | 41 Flipper Return Lanes (Left & Right) | 49 Ion Cannon (Tip) | 57 Bonus 4K Yellow |
| 2 RED-BLK | 2 Match | 10 Cannon Yellow | 18 Red Target (Right) | 26 Yellow Target (Right) | 34 Blue Target (Right) | 42 Bonus Holds | 50 Bonus 1K Red | 58 Bonus 8K Yellow |
| 3 RED-ORN | 3 Blast Again | 11 Cannon Blue | 19 Hot Dog Red | 27 Hot Dog Yellow | 35 Hot Dog Blue | 43 2X | 51 Bonus 2K Red | 59 Bonus 16K Yellow |
| 4 RED-YEL | 4 "W" | 12 Ramp Green Shield | 20 Lock Eject Red | 28 Eject Lock Yellow | 36 Eject Blue | 44 3X | 52 Bonus 4K Red | 60 Bonus 1K Blue |
| 5 RED-GRN | 5 "A" | 13 Ramp Orange Arrow | 21 Red Eject Arrow Clear | 29 Yellow Eject Arrow Clear | 37 Blue Eject Arrow Clear | 45 4X | 53 Bonus 8K Red | 61 Bonus 2K Blue |
| 6 RED-BLU | 6 "R" | 14 Ramp Amber Arrow | 22 Red Eject Arrow Amber | 30 Yellow Eject Arrow Amber | 38 Blue Eject Arrow Amber | 46 5X | 54 Bonus 16K Red | 62 Bonus 4K Blue |
| 7 RED-VIO | 7 Ramp Multiplier | 15 Ramp Clear Arrow | 23 Red Eject Arrow Orange | 31 Yellow Eject Arrow Orange | 39 Blue Eject Arrow Orange | 47 Laser Kick | 55 Bonus 1K Yellow | 63 Bonus 8K Blue |
| 8 RED-GRY | 8 Return to Base | 16 Red Target (Left) | 24 Yellow Target (Left) | 32 Blue Target (Left) | 40 Left Outlane | 48 Right Outlane | 56 Bonus 2K Yellow | 64 Bonus 16K Blue |

## Lamp location page (A, PDF page 22, printed page 20)

- The list repeats the chart's names. It prints `BALL IN PLAY (BACK BOX)` at 1, `MATCH (BACK BOX)` at 2, `RETRUN TO BASE` at 8, `YELLOW TRAGET (RIGHT)` at 26, `FLIPPER RETURN LANES (LEFT AND RIGHT)` at 41 and `ION CANNON (TIP)` at 49.
- The drawing has callouts for 3-7, 9-48, 50-54 and 60-64; 41 has one in each return lane. 9, 10 and 11 point at the cannon. It has none for 8, 49 and 55-59. The fifteen bonus inserts form a ring around the large insert; 50-54 run up its left side and 60-64 its right side, and the five at the rear, without callouts, are 55-59.

## Playfield lamp wiring (B, PDF pages 35-36, printed page 28)

| Plug 3M/F4 pin | Wire | CPU connector |
| --- | --- | --- |
| 1 | YEL-BRN | CN7-1 |
| 2 | YEL-RED | CN7-2 |
| 3 | YEL-ORN | CN7-3 |
| 4 | YEL-BLK | CN7-4 |
| 5 | YEL-GRN | CN7-6 |
| 6 | YEL-BLU | CN7-7 |
| 7 | YEL-VIO | CN7-8 |
| 8 | YEL-GRY | CN7-9 |
| 9 | RED-BRN | CN6-1 |
| 10 | RED-BLK | CN6-2 |
| 11 | RED-ORN | CN6-3 |
| 12 | RED-YEL | CN6-5 |
| 13 | RED-GRN | CN6-6 |
| 14 | RED-BLU | CN6-7 |
| 15 | RED-VIO | CN6-8 |
| 16 | RED-GRY | CN6-9 |

Every address is drawn as one bulb with a diode, 41 too, which has one in each of two lanes. The page names 7 `RAMP UP` and 47 `KICKBACK`; 26 is `YELLOW TARGET (RIGHT)`.

The general illumination of the playfield is drawn as two strings on plug 4M/F6: YEL (1) with WHT-YEL (2), and VIO (3) with WHT-VIO (4), `TO G.I. FUSES`. Two bulbs stand for each string; the page gives no count.
