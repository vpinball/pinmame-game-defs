# Gold Wings coils, relays and the outputs of the solenoid drivers

Source: Premier Technology, "Gold Wings" instruction manual, game #707, 59 scanned pages without a text layer.

Wire colour code printed on the sheets: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 violet, 8 gray, 9 white. "xxx" in a box is a wire.

## Solenoid test chart

Printed page 11 (PDF page 17):

| number displayed | assignment | A3 driver board transistor |
| --- | --- | --- |
| Sol.1 | Hole Kicker | Q60 |
| Sol.2 | Vertical Loop Lamps | Q57/Q58 |
| Sol.3 | (Not Used) | Q54 |
| Sol.4 | (Not Used) | Q55 |
| Sol.5 | Top Left Domes | Q61/Q62 |
| Sol.6 | Top Right Dome | Q63/Q64 |
| Sol.7 | (Not Used) | Q56 |
| Sol.8 | Knocker Assembly | Q53 |
| Sol.9 | Outhole | Q59 |

Below it: Q (Game Over) Relay A3J3 PIN-A-bar (Q1), T (Tilt) Relay A3J3 PIN-B-bar (Q2), (Any other relays which may be used).

## Controlled coils and relays

Printed page 41 (PDF page 47), E-25183, 9-OCT-86:

| output | pin | wire | through | coil | number | supply |
| --- | --- | --- | --- | --- | --- | --- |
| L0 | A3J3-A-bar | 277 |  | GAME OVER RELAY (Q) | 16890 | +24 V (222) |
| L1 | A3J3-B-bar | 288 |  | TILT RELAY (T) | 16890 | +24 V (222) |
| L13 | A3J3-24 | 122 |  | LIGHTBOX LAMP RELAY (A) | 16890 | +24 V (222) |
| L2 | A3J5-2, then A9P1-6 from the bottom cabinet and A9P2-2 back to it | 877 |  | SIREN RELAY (B) | 16890 | +24 V (222), A9P2-1 |
| L4 | A3J2-2 | 500 | A9P1-5, to A6J1-8 | (SOUND 16, no coil) |  |  |
| SOLENOID 1 | A3J4-7 | 266 |  | HOLE KICKER | 5195 | F10 1 A slo-blo, wire 188 |
| SOLENOID 9 | A3J4-8 | 244 |  | OUTHOLE | 5195 | F10 |
| L12 | A3J3-25 | 133 | Q7 (2N5879), wire 266 | BALL RELEASE | 16570 | F11 1 A slo-blo, wire 255 |

Solenoids 2, 5 and 6 work lamps; see the excerpt `lamps`. The sheet's ground list prints A3J6-4, GROUND (SOLENOIDS 3, 4 AND 7); no other pin of A3J6 has a wire on it, and the sheet draws no load for solenoids 3, 4 and 7. Solenoid 8, the knocker 5195, is in the cabinet (wire 888).

## Coils without a CPU output

Printed page 42 (PDF page 48), PLAYBOARD "NON-CONTROLLED" SOLENOIDS AND ILLUMINATION. A contact of the relay Q passes +24 V (222) to SWITCHED +24V DC (388):

| coil | number | contacts | ground |
| --- | --- | --- | --- |
| KICKING RUBBER COIL | 1496 | two KICKING RUBBER SW., in parallel | A12J2-3 |
| KICKING TARGET COIL | 1496 | KICKING TARGET SW. | A12J2-4 |
| FLIPPER COIL (center, bottom) | 20095 | left flipper switch in the cabinet (388 to 033, A9P1-1); ON CENTER FLIPPER SW. (BOTTOM), normally closed | A12J2-5 |
| FLIPPER COIL (left, bottom) | 17875 | the same; ON LEFT FLIPPER SW. (BOTTOM), normally closed | A12J2-6 |
| FLIPPER COIL (left, top) | 24161 | right flipper switch in the cabinet (388 to 044, A9P1-2); ON LEFT FLIPPER SW. (TOP), normally closed | A12J2-7 |
| FLIPPER COIL (right, bottom) | 24161 | the same; ON RIGHT FLIPPER SW. (BOTTOM), normally closed | A12J2-8 |
| POP BUMPER COIL, top left | 1496 | TOP LEFT POP BUMPER SW. (077), driver board 1A8, output 188; F13 2 A slo-blo (200) | P/O 12J3-8 |
| POP BUMPER COIL, top right | 1496 | TOP RIGHT POP BUMPER SW. (011), driver board 2A8, output 488; F12 2 A slo-blo (211) | P/O 12J3-9 |
| POP BUMPER COIL, center | 1496 | CENTER POP BUMPER SW. (022), driver board 3A8, output 888; F14 2 A slo-blo (233) | A12J4-8 |
| POP BUMPER COIL, bottom | 1496 | BOTTOM POP BUMPER SW. (033), driver board 4A8, output 266; F15 2 A slo-blo (244) | A12J4-9 |

Each plug 1A8J1 to 4A8J1: 4 pop bumper switch, 6 DC ground (333), 1 output, 5 input +5 V DC (688), 2 ground. The ground column of the bumpers is that of the driver board.

The parts drawing, printed page 50 (PDF page 56), names the flipper assemblies: 44 Top Left MA-710, 45 Bottom Left MA-22, 46 Bottom Center MA-91, 47 Bottom Right MA-657; 65 Kicking Target Assembly MA-205, 73 Kicker Assembly MA-135, 42 Hole Kicker Assembly MA-444, 66 Ball Return Unit Assembly 21622, 64 1-1/16" Steel Ball (2) 21864.
