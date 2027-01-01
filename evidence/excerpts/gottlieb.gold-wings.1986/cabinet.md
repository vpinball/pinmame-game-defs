# Gold Wings cabinet wiring

Source: Premier Technology, "Gold Wings" instruction manual, game #707, 59 scanned pages without a text layer. Printed pages 45 and 46 (PDF pages 51 and 52), TRANSFORMER PANEL/CABINET SCHEMATIC/WIRING DIAGRAM, E-25184, 9-OCT-86.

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

## Siren

SIREN ASSEMBLY MA-883. L2 (877) runs from A3J5-2 to A9J1-6, through the playboard (A9P1-6 to A9P2-2) and back to A9J2-2 in the cabinet, to the coil 16890 of the SIREN RELAY "B" with its diode 1N4004; the other end is +24 V DC (222, A9J2-1). The relay's contact B passes 60 V AC from the transformer 25162 (plug A12J10/A12P10, fuse F9 2 A slo-blo) to the SIREN.

## Lamps, knocker, sound

- Three COIN CHUTE LAMPS on the front door, between 066 and 000 (6.3 V AC), A10P1-2 and 1. No output switches them.
- KNOCKER ASSY. 5195 between 222 (+24 V) and A3J5-8, KNOCKER (SOL. 8), wire 888 at the board and on both sides of the plug A10P3/A10J3-2.
- SOUND 1, 2, 4, 8 from A3J5-6, 5, 1, 7 and SOUND 16 (500, from A9J1-5) to the sound board A6. SPEAKER #2, 4 ohm, 3 W, 8", is in the cabinet; SPEAKER #1 in the lightbox.
- F6 6-1/4 A slo-blo, 6.3 V AC (066, 000) for the playboard. F7 1/2 A slo-blo, 115 V AC to the lightbox: one fluorescent lamp (printed page 34, E-25052). F5 8 A slo-blo, 8 V AC, controlled lamps, F4 8 A slo-blo, 27 V AC, solenoids.
