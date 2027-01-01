# Banzai Run general illumination and the relays of the Backbox Interconnect Board

Williams operations manual 16-566-101: the power wiring on PDF 77 (printed 74), of which `general-illumination.webp` is the region, and
the schematic of the Backbox Interconnect Board D-12112 on PDF 71 (printed 68). Read from the drawings and visually checked.

| Supply | Return, fuse | Relay | Goes to |
| --- | --- | --- | --- |
| BRN, 2J8-1 | WHT-BRN, F4 5A | rly4, normally closed contact | upper playfield, 2J9-1 and -3 |
| YEL, 2J8-2 | WHT-YEL, F3 5A | rly5, normally closed contact | lower playfield, 2J10-2 and -1 |
| VIO, 2J8-4 | WHT-VIO, F1 5A | rly5, second normally closed contact | lower playfield, 2J10-3 and -4 |
| GRN, 2J8-3 | WHT-GRN, F2 5A | none | marquee, 2J5-10 and -9 |
| YEL, 2J8-2, ahead of the relay | WHT-YEL, F3 | none | coin door, 2J18-2 and -1 |

The circuits run at 5.9 Vac. Solenoid 11 works rly4 and solenoid 10 rly5. Both relays interrupt their circuit when energized, so an
energized 10 darkens the lower playfield and an energized 11 the upper one. Nothing switches the marquee and the coin door. The solenoid
table numbers the same relays K4 (11) and K3 (10).

On PDF 71 the released contacts of the two flipper relays (solenoid 9) lead to J17 and the flippers of the lower playfield, the energized
ones to J16 and those of the upper one. The lamp relay (solenoid 22) is described in `lamp-matrix.md`.
