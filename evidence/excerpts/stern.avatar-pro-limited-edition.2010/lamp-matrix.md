# Avatar Pro/LE lamp matrix

Source: Avatar-Manual.pdf, PDF page 41 (printed y 7), Playfield Lamp Wiring Diagram. The page numbers the lamps and does not name them.

| Drive | IC | J13 pin | Wire | Lamps, returns 1 to 10 |
| ---: | --- | ---: | --- | --- |
| 1 | U17 | 9 | YEL-BRN | 01 09 17 25 33 41 49 57 65 73 |
| 2 | U16 | 8 | YEL-RED | 02 10 18 26 34 42 50 58 66 74 |
| 3 | U15 | 7 | YEL-ORG | 03 11 19 27 35 43 51 59 67 75 |
| 4 | U14 | 6 | YEL-BLK | 04 12 20 28 36 44 52 60 68 76 |
| 5 | U13 | 5 | YEL-GRN | 05 13 21 29 37 45 53 61 69 77 |
| 6 | U12 | 4 | YEL-BLU | 06 14 22 30 38 46 54 62 70 AME L1, 78 AME L1 |
| 7 | U11 | 3 | YEL-VIO | 07 15 23 31 39 47 55 63 71 79 |
| 8 | U10 | 1 | YEL-GRY | 08 16 24 32 40 48 56 64 72 80 |

| Return | Transistor | J12 pin | Wire |
| ---: | --- | ---: | --- |
| 1 | Q33 | 1 | RED-BRN |
| 2 | Q34 | 2 | RED-BLK |
| 3 | Q35 | 3 | RED-ORG |
| 4 | Q36 | 4 | RED-YEL |
| 5 | Q37 | 5 | RED-GRN |
| 6 | Q38 | 6 | RED-BLU |
| 7 | Q39 | 8 | RED-VIO |
| 8 | Q40 | 9 | RED-GRY |
| 9 | Q41 | 10 | RED-WHT |
| 10 | Q42 | 11 | RED |

J13 pins 2 and 10 and J12 pins 7 and 12 are key or N/C. Lamps 60, 61 and 62 are drawn as LEDs with `DOTS` (Diode On Terminal Strip). All 80 positions are drawn, fitted or not.
