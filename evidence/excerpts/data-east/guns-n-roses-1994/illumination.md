# General illumination and flash-lamp wiring

From the retained schematics `Data_East_1994_Guns_N_Roses_Schematics_paginated.pdf`: PDF 26 and 27 (printed 79) Power Supply Board 520-5047-02, PDF 7 (printed 69) and 15 (printed 73) wiring, PDF 9 (printed 70) flash lamps; and from the main manual, PDF 8, the fuse list.

## Strings

All four strings carry 6.3 VAC. Pins 1 and 3 of CN9 pass the two normally closed contacts of relay RY1 to CN8 pins 1-4; pins 2 and 4 of CN9 go straight to CN8 pins 6-9. Relay coil: CN7-1, BRN/ORG, output 11; CN7-3, +34 V. When output 11 pulls the relay in, all four strings go dark.

| CN8 pin | Wire | Other side | Wire | String | Fuse, 5 A S.B. |
| ---: | --- | ---: | --- | --- | --- |
| 1 | BRN | 6 | WHT/BRN | backbox door | F4 |
| 2 | YEL | 7 | WHT/YEL | playfield and coin door | F3 |
| 3 | GRN | 8 | WHT/GRN | backbox door and speaker panel | F2 |
| 4 | VIO | 9 | WHT/VIO | playfield | F1 |

Pin 5 is the key. The playfield connector carries 1 YEL, 2 WHT-YEL, 3 VIO, 4 WHT-VIO.

## Flash-lamp drives

| Bank | Output | Wire | Bulbs outside the backbox insert |
| --- | ---: | --- | --- |
| 1R | 25 | BLK/BRN | (2) back panel, and two at the rear corners |
| 2R | 26 | BLK/RED | (2) right playfield |
| 3R | 27 | BLK/ORG | (2) left playfield |
| 4R | 28 | BLK/YEL | (2) at the bumpers |
| 5R | 29 | BLK/GRN | (1) in front of the R ramp |
| 6R | 30 | BLK/BLU | (1) in front of the G ramp |
| 7R | 31 | BLK/VIO | (2) under the R ramp |
| 8R | 32 | BLK/GRY | (2) under the G ramp |

The common feed is ORG.
