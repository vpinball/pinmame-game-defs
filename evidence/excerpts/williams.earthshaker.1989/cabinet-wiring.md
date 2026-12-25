# Earthshaker — Cabinet Wiring (printed page 72)

Source: `earthshaker.pdf`, PDF page 76 (printed "EARTHSHAKER 72", "EARTHSHAKER! CABINET WIRING"). Read from a render of the native
300 ppi scan. The image is the whole diagram.

## Sound

| From | Pin | Wire | Through | To |
| --- | --- | --- | --- | --- |
| 11J2 / 11P2 | 2 | BLK | cable p/n H-8527 | 7R1 Cabinet Volume Control ("Audio Out") |
| 11J2 / 11P2 | 1 | RED | same cable | 7R1 ("Audio In") |
| 11J2 / 11P2 | 4 | (cable shield) | same cable | "Shield" |
| 11J9 / 11P9 | 1 | BLK-YEL | cable p/n H-12299, 7P9 / 7J9-2 | Cabinet Bottom Speaker ("Audio") |
| 11J9 / 11P9 | 2 | BLK-YEL | 6P5 / 6J5-2 | Speaker/Display Assembly ("Audio") |
| 11J9 / 11P9 | 3 | BLK | 7P9 / 7J9-1 | Cabinet Bottom Speaker ("Ground") |
| 11J9 / 11P9 | 4 | BLK | 6P5 / 6J5-1 | Speaker/Display Assembly ("Ground") |

## Matrix column 1 ("Sw & Opto", CPU Board)

Column 1 leaves at 1J8 / 1P8-1, GRN-BRN, through 2P1 / 2J1-18, 2J18 / 2P18-1 and 7P1 / 7J1-5. Every contact on the page is drawn open.

| Row | 1J10 / 1P10 | Wire | 2P1 / 2J1 | 2J18 / 2P18 | 7P1 / 7J1 | Switch | Diode |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 9 | WHT-BRN | 1 | 12 | | 7SW2 Plumb Bob Tilt | 7D2 |
| 2 | 8 | WHT-RED | 2 | (none) | | (no switch) | |
| 3 | 7 | WHT-ORN | 3 | 10 | | 7SW3 Credit | 7D3 |
| 4 | 6 | WHT-YEL | 4 | 9 | 8 | 7SW4 Right Coin Chute | 7D4 |
| 5 | 5 | WHT-GRN | 5 | 8 | 9 | 7SW5 Center Coin Chute | 7D5 |
| 6 | 3 | WHT-BLU | 6 | 7 | 10 | 7SW6 Left Coin Chute | 7D6 |
| 7 | 2 | WHT-VIO | 7 | 6 | 11 | 7SW7 Slam Tilt | 7D7 |
| 8 | 1 | WHT-GRY | 8 | 5 | 12 | 7SW8 High Score Reset | 7D8 |

## Dedicated switches (CPU Board)

| Signal | 1J14 / 1P14 | Wire | 7P1 / 7J1 | Switch, as drawn |
| --- | --- | --- | --- | --- |
| Memory Protect | 1 | BLK-RED | | 7SW76 Memory Protect, open, to ground |
| Gnd | 2 | WHT | 13 | |
| ADVANCE | 3 | GRN | 14 | 7SW75, open, to ground |
| AUTO/MANUAL | 4 | BLU | 15 | 7SW74, two positions: AUTO-UP and MANUAL-DOWN; drawn in AUTO-UP |

## Flippers

| Circuit | Connector and pin | Wire |
| --- | --- | --- |
| Flipper Gnd (CPU Board) | 1J19 / 1P19-1, 2P5 / 2J5-5, 2J10 / 2P10-7 | ORN-VIO, to the Right Flipper Button |
| Flipper Gnd (CPU Board) | 1J19 / 1P19-2, 2P5 / 2J5-4, 2J10 / 2P10-8 | ORN-GRY, to the Lwr Left and Upr Left Flipper Buttons |
| Playfield Flipper Coils | 2P8 / 2J8-14, 2J10 / 2P10-2 | BLU-GRY, from the Lwr Left Flipper Button |
| Playfield Flipper Coils | 2P8 / 2J8-15, 2J10 / 2P10-1 | BLU-VIO, from the Right Flipper Button |
| Playfield Flipper Coils | 2P8 / 2J8-12, 2J10 / 2P10-4 | BLK-BLU, from the Upr Left Flipper Button |
| Flipper Power | 5J12 / 5P12-4, 2P5 / 2J5-2, 2P8 / 2J8-9 | BLU-YEL |
| Flipper Power | 5J12 / 5P12-2, 2P5 / 2J5-3, 2P8 / 2J8-8 | GRY-YEL |

The three flipper contacts are drawn open, each with 0.1 µF across it. A dashed line joins the Lwr Left and Upr Left contacts, so one
button works both.

## Coin door illumination

5.9 Vac from the transformer: YEL 2P6 / 2J6-2 to 2J10 / 2P10-10 and 7P1 / 7J1-1, and YEL-WHT 2P6 / 2J6-7 through fuse F2 (5A S-B) to
2J10 / 2P10-9 and 7P1 / 7J1-2, to "General Illumination: Coin Door".
