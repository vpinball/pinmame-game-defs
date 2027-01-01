# Raven cabinet wiring

Source: Premier Technology, "Raven" instruction manual, game #702, 59 scanned pages without a text layer. Printed pages 45 and 46 (PDF pages 51 and 52), TRANSFORMER PANEL/CABINET SCHEMATIC/WIRING DIAGRAM, E-24878, 9 DEC 85.

Wire colour code printed on the sheets: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 violet, 8 gray, 9 white. "xxx" in a box is a wire.

## Switches

| switch | drawn | strobe | return | number |
| --- | --- | --- | --- | --- |
| SLAM SW. | normally closed | ground (9) to A1J5-10 (700), not in the matrix |  |  |
| LEFT COIN SW. | normally open | 1 (411) | 7 (511, diode board 1A7, 677) | 17 |
| RIGHT COIN SW. | normally open | 2 (422) | 7 (522) | 27 |
| CENTER COIN SW. | normally open | 3 (433) | 7 (533) | 37 |
| PLAY/TEST SW. | normally open | 0 (400) | 7 (500) | 07 |
| REPLAY BUTTON | normally open | 4 (444) | 7 (544) | 47 |
| PLUMB BOB TILT SW. | normally open | 5 (455) | 7 (555) | 57 |
| BALL ROLL TILT SW. | normally open, parallel to the plumb bob | 5 | 7 | 57 |
| LEFT ADVANCE BUTTON | normally open | 0 (400) | 6 (300, 666) | 06 |
| RIGHT ADVANCE BUTTON | normally open | 1 (411) | 6 (311) | 16 |
| RIGHT FLIPPER SW. | normally open | 388 to 044, A9J1-4 and 2 |  |  |
| LEFT FLIPPER SW. | normally open | 388 to 033, A9J1-3 and 1 |  |  |

The last column is worked out from the two columns before it. The flipper switches carry the coils' current and are not in the matrix.

## Lamps, knocker, sound

- Three coin chute lamps on the front door, between 066 and 000 (6.3 V AC), A10P1-2 and 1. No output switches them.
- KNOCKER ASSY. 5195 between 222 (+24 V) and A3J5-8, KNOCKER (SOL. 8), wire 888 at the board and on both sides of the plug A10P3/A10J3-2.
- SOUND 1, 2, 4, 8 from A3J5-6, 5, 1, 7 and SOUND 16 (500, from A9J1-5) to the sound board A6.
- L2 is not drawn on these pages: A3J5 is printed without a pin 2 and A9J1 with pins 1 to 5. It leaves the driver board at A3J5-2 (printed page 27, PDF page 33, E-20915) and reaches the playboard at A9P1-6 as wire 877 (printed page 41, PDF page 47, E-24877).
- F6 7-1/2 A PLAYFIELD ILLUMINATION, 6.3 V AC (066, 000). F7 1/2 A slo-blo LIGHTBOX ILLUMINATION, 115 V AC: one fluorescent lamp in the lightbox (printed pages 34 and 35). F5 15 A controlled lamps, F4 8 A slo-blo solenoids (+24 V DC).
