# The manual's Playboard Schematic Diagram

Source: an owner's photograph of the printed manual open at pages 49 and 50, section "VI. WIRING AND SCHEMATIC DIAGRAMS,
PARTS LISTS". Retained as `photos-2026-12-25/3703290_e11ff46e5cde.jpeg` (SHA-256
`281fd06564eda776c5dd4bbacd73eb8987dbcccff0175ca58abeaa5f8bd911ba`).

Title block: Premier Technology, PLAYBOARD SCHEMATIC DIAGRAM, used on #731, drawn RLM, 09-06-91, number 28139.

The whole sheet, in its own spelling. A number in a box on the sheet is a wire, three stripes in the colour code. SOL.n counts
from 0, so the public address is n + 1.

## Illumination

| Feed from the transformer | Lamps | Return | Through | Relay contact, drawn closed |
| --- | --- | --- | --- | --- |
| 000 COMMON, A12J1-2 and -10, A9J5/P5-1 and -2 | (28) LIGHTBOX INSERT ILLUMINATION | 488, A9P5/J5-3 and -4 | A9J3/P3-3 and -12 | A, to 066 6VAC (A9J3/P3-1 and -10; A12J1-3 and -11) |
| 000 COMMON, A12J1-1 and -9 | (13) PLAYBOARD ILLUMINATION | 788 | A9J3/P3-4 and -13 | T, to 088 6VAC (A9J3/P3-2 and -11; A12J1-4 and -12) |
| the same 000, A9J9/P9-1 | (14) LIGHT STRIP ILLUMINATION | the same 788, A9P9/J9-2 | A9J3/P3-4 and -13 | T |

588 +20VDC comes from A12J1-6 and -14.

## Flashers

Every lamp on these lines is marked 67. The bracketed number is the lamp count printed on the sheet.

| Driver pin | Drive wire | SOL. | Connector | Count | Name | Lamp wire | Resistor board pin | Resistor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A3J5-16 | 322 | 10 | A9J6/P6-1 | (2) | LIGHTBOX INSERT #1 | 622 | 1A13J1-3 | R1 3.3 7W |
| A3J5-15 | 333 | 11 | A9J6/P6-2 | (2) | LIGHTBOX INSERT #2 | 633 | 1A13J1-2 | R2 3.3 7W |
| A3J5-14 | 344 | 12 | A9J6/P6-3 | (2) | LIGHTBOX INSERT #3 | 644 | 1A13J1-1 | R3 3.3 7W |
| A3J5-13 | 355 | 13 | A9J6/P6-4 | (2) | LIGHTBOX INSERT #4 | 655 | 1A13J1-5 | R4 3.3 7W |
| A3J5-12 | 366 | 14 | - | (2) | POP BUMPERS | 666, A9J6/P6-5 | 1A13J1-7 | R5 3.3 7W |
| A3J5-11 | 377 | 15 | A9J16/P16-1, back on -2 | (2) | UNDER RAPIDS RAMP | 677, A9J6/P6-6 | 1A13J1-6 | R6 3.3 7W |
| A3J6-17 | 100 | 16 | A9J14/P14-1, back on -5 | (1) | #1 WHIRLPOOL DOME | 800 | 2A13J1-3 | R1 6.6 5W |
| A3J6-16 | 111 | 17 | A9J14/P14-2, back on -6 | (1) | #2 WHIRLPOOL DOME | 811 | 2A13J1-2 | R2 6.6 5W |
| A3J6-15 | 122 | 18 | A9J14/P14-3, back on -7 | (1) | #3 WHIRLPOOL DOME | 822 | 2A13J1-1 | R3 6.6 5W |
| A3J6-14 | 133 | 19 | A9J14/P14-4, back on -8 | (1) | #4 WHIRLPOOL DOME | 833 | 2A13J1-5 | R4 6.6 5W |
| A3J6-13 | 144 | 20 | A9J15/P15-1, back on -3 | (1) | #1 L. RAPIDS DOME | 844 | 3A13J1-3 | R1 6.6 5W |
| A3J6-12 | 155 | 21 | A9J15/P15-2, back on -4 | (1) | #2 L. RAPIDS DOME | 855 | 3A13J1-2 | R2 6.6 5W |
| A3J6-11 | 166 | 22 | - | (1) | SPINNER "250,000" | 866 | 3A13J1-1 | R3 6.6 5W |
| A3J6-10 | 177 | 23 | - | (1) | ARCADE TARGET | 877 | 3A13J1-5 | R4 6.6 5W |
| A3J6-1 | 500 | 24 | A9J13/P13-1, back on -2 | (1) | R. RAPIDS DOME | 600 | 3A13J1-7 | R5 6.6 5W |

Pin 4 of each resistor board takes 588 (+20VDC); 1A13's goes through A9P6/J6-7.

## Relays and cabinet

| Driver pin | Drive wire | SOL. | Connector | Load | Supply |
| --- | --- | --- | --- | --- | --- |
| A3J6-2 | 511 | 25 | A9J3/P3-17 | (A-16890) LB INSERT ILLUM RELAY (A) | 588, A9P3/J3-8 |
| A3J6-8 | 577 | 31 | A9J3/P3-16 | (A-16890) GAME OVER RELAY (Q) | 588, A9P3/J3-8 |
| A3J6-7 | 566 | 30 | A9J3/P3-7 | (A-16890) TILT RELAY (T) | 588, A9P3/J3-8 |
| A3J6-6 | 555 | 29 | A9J2-6 | KNOCKER | not on this sheet |
| A3J6-3 | 522 | 26 | A9J2-7 | TKT/COIN MTR | not on this sheet |

Also from the cabinet: 9 GROUND on A9J2-5, marked N/U, and 688 +5VDC on A9J2-10, which goes to pin 1 of 1A25J1, 2A25J1 and
3A25J1.

## Coils

| Driver pin | Drive wire | SOL. | Coil | Name | Supply wire | Fuse |
| --- | --- | --- | --- | --- | --- | --- |
| A3J6-4 | 533 | 27 | (A-26451) | BALL RELEASE | 077 | F21 1/2 AMP SLO-BLO |
| A3J6-5 | 544 | 28 | (A-26451) | OUTHOLE | 077 | F21 1/2 AMP SLO-BLO |
| A3J5-7 | 266 | 6 | (A-5195) | LEFT UPKICKER | 888 | F23 1.5 AMP SLO-BLO |
| A3J5-17 | 311 | 9 | (A-5195) | TOP UPKICKER | 888 | F23 1.5 AMP SLO-BLO |
| A3J5-8 | 277 | 7 | (A-26926), A9J10/P10-1 | CENTER 3 BANK RESET | 188, A9P10/J10-2 | F22 1.0 AMP SLO-BLO |
| A3J5-18 | 300 | 8 | (A-26926), A9J11/P11-1 | RIGHT 3 BANK RESET | 188, A9P11/J11-2 | F22 1.0 AMP SLO-BLO |
| A3J5-1 | 200 | 0 | (A-16570) | LEFT POP BUMPER | 011 | F15 1.5 AMP SLO-BLO |
| A3J5-2 | 211 | 1 | (A-16570) | RIGHT POP BUMPER | 022 | F16 1.5 AMP SLO-BLO |
| A3J5-3 | 222 | 2 | (A-16570) | BOTTOM POP BUMPER | 033 | F17 1.5 AMP SLO-BLO |
| A3J5-4 | 233 | 3 | (A-5195) | LEFT KICKING RUBBER | 044 | F18 1.5 AMP SLO-BLO |
| A3J5-5 | 244 | 4 | (A-5195) | RIGHT KICKING RUBBER | 055 | F19 1.5 AMP SLO-BLO |
| A3J5-6 | 255 | 5 | (A-5195) | KICKING TARGET | 066 | F20 1.5 AMP SLO-BLO |

F21, F22 and F23 hang on 288 +48VDC (A12J1-5 and -13, A3J5-9, A3J6-9). 288 also goes through A9P3/J3-5 and -14 to an open
contact of relay Q and comes back as 388 on A9P3/J3-6 and -15. F15-F20 and both flippers hang on 388.

| Flipper | Coil | Ground wire from the cabinet | Second winding |
| --- | --- | --- | --- |
| BOTTOM LEFT FLIPPER | (A-25959) | 022, A9J2-1; also to 1A15J1-4 | a contact drawn closed, ON LEFT FLIPPER SW, across C1 2.2uf 200V |
| BOTTOM RIGHT FLIPPER | (A-25959) | 033, A9J2-2; also to 1A15J1-3 | a contact drawn closed, ON RIGHT FLIPPER SW, across C2 2.2uf 200V |

A9J2-3 (044) and A9J2-4 (055) end open. 388 +48VDC goes to 1A15J1-7, the A15 sensor board.

## Optos

One box each, OPTICAL TRANSMITTER and OPTICAL RECEIVER, for the three interface boards 1A25J2, 2A25J2 and 3A25J2: pin 1 OPT
TRAN 111, pin 4 DC GROUND 333, pin 2 OPT RECV 555, pin 5 DC GROUND 333.

## Notes and grounds

A3J7-1 to -8, wire 9, SOLENOID, RELAY and LAMP GROUNDS, to A18J4-1 to -8 of the ground bus.

1. ALL DIODES ARE TYPE 1N4004.
2. UNLESS OTHERWISE SPECIFIED ALL LAMPS ARE TYPE #44.

Color code: 0 BLACK, 1 BROWN, 2 RED, 3 ORANGE, 4 YELLOW, 5 GREEN, 6 BLUE, 7 VIOLET, 8 GRAY, 9 WHITE.
