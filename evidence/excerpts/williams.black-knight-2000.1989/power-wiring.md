# Black Knight 2000 — Power Wiring Diagram: flipper circuits and general illumination feeds

Source: `Williams_1989_Black_Knight_2000_Operations_Manual.pdf`, PDF page 96 (printed "Black Knight
92", "POWER WIRING DIAGRAM"), read from the page's native 214 dpi scan. The image is the flipper section.

## Right Flipper Circuitry, in the order the drawing connects it

| Step | Connector and pin | Wire or part |
| --- | --- | --- |
| Supply | 5P12-4 | BLU-YEL |
| | 2P5-2 / 2J5-2, 2P8-9 / 2J8-9 | BLU-YEL |
| Branch 1 | | Lwr Right Flipper coil, with its EOS Switch |
| Return 1 | 2P8-15 / 2J8-15, 2J10-1 / 2P10-1 | BLU-VIO, to the R Flipper Button |
| Branch 2 | | BLU-YEL to the "Upr R Flipper Switch", drawn open and joined by a dashed line to the Lwr Right Flipper's EOS Switch |
| | UPF Inter Bd J1-5 / J2-5 | to the Upr Right Flipper coil, with its own EOS Switch |
| Return 2 | J2-6 / J1-6 | BLK-YEL |
| | 2P8-13 / 2J8-13, 2J10-3 / 2P10-3 | BLK-YEL, to the same contact of the R Flipper Button as return 1 |
| Button | | "R Flipper Button", one normally open contact, .1µF 500V across it |
| Ground | 2P10-7 / 2J10-7, 2J5-5 / 2P5-5, 1P19-1 | ORN-VIO |

## Left Flipper Circuitry

| Step | Connector and pin | Wire or part |
| --- | --- | --- |
| Supply | 5P12-2 | GRY-YEL |
| | 2P5-3 / 2J5-3, 2P8-8 / 2J8-8 | GRY-YEL |
| Coil | | Lwr Left flipper coil, with its EOS Switch; no other coil |
| Return | 2P8-14 / 2J8-14, 2J10-2 / 2P10-2 | BLU-GRY |
| Button | | "L Flipper Button", one normally open contact, .1µF 500V across it |
| Ground | 2P10-8 / 2J10-8, 2J5-4 / 2P5-4, 1P19-2 | ORN-GRY |

## General illumination feeds on the same page

Transformer 7T1 winding "5.9 Vac", YEL and YEL-WHT, through 7P3 / 7J3 pins 1 and 2 (YEL) and 3 and 4
(YEL-WHT) to 2P6 / 2J6 on the Backbox Interconnect Board D-12313-563, which carries fuses F1 to F4
(5A each).

| Connector | Pin | Wire | Printed destination |
| --- | --- | --- | --- |
| 2J7 / 2P7 | 10 | BRN | To Insert Board (Backbox) General Illumin Ckt |
| 2J7 / 2P7 | 9 | GRN | same bracket |
| 2J7 / 2P7 | 8 | WHT-BRN | same bracket |
| 2J7 / 2P7 | 7 | WHT-GRN | same bracket |
| 2J10 / 2P10 | 10 | YEL | To Coin Door Gen Illumin Ckt |
| 2J10 / 2P10 | 9 | WHT-YEL | same bracket |
| 2J9 / 2P9 | 7 | WHT-YEL | To LPF & UPF General Illumin Ckt |
| 2J9 / 2P9 | 6 | YEL | same bracket |
| 2J9 / 2P9 | 5 | VIO | same bracket |
| 2J9 / 2P9 | 1 | WHT-VIO | same bracket |

The page does not say which 2P9 wires go to which playfield.
