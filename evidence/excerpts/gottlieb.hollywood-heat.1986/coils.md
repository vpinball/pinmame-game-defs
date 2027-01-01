# Hollywood Heat coils and relays

Source: Premier Technology, "Hollywood Heat" instruction manual, game #703, 57 scanned pages without a text layer.

Wire colour code printed on the sheets: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 violet, 8 gray, 9 white. "xxx" in a box is a wire.

## Solenoid test chart

Printed page 11 (PDF page 17):

| number displayed | assignment | A3 driver board transistor |
| --- | --- | --- |
| Sol.1 | Left Hole | Q60 |
| Sol.2 | Right Hole | Q57/Q58 |
| Sol.3 | Not Used | Q54 |
| Sol.4 | #2 Trip (L And R) | Q55 |
| Sol.5 | Left Bank Reset | Q61/Q62 |
| Sol.6 | Right Bank Reset | Q63/Q64 |
| Sol.7 | #3 Trip (L And R) | Q56 |
| Sol.8 | Knocker Assembly | Q53 |
| Sol.9 | Outhole | Q59 |

Below it: Q (Game Over) Relay A3J3 PIN-A-bar (Q1), T (Tilt) Relay A3J3 PIN-B-bar (Q2).

## Controlled coils

Printed page 41 (PDF page 47), E-24953:

| output | pin | wire | through | coil | number | supply |
| --- | --- | --- | --- | --- | --- | --- |
| L2 | A3J5-2, then A9P1-6 from the bottom cabinet | 877 | Q6 (2N5879), wire 800 | LEFT #1 TRIP and RIGHT #1 TRIP | 19508, 19508 | +24 V, F11 1 A slo-blo, wire 288 |
| SOLENOID 4 | A3J6-2 | 644 | Q7 (2N5879), wire 811 | LEFT #2 TRIP and RIGHT #2 TRIP | 19508, 19508 | F11 |
| SOLENOID 7 | A3J6-1 | 633 | Q8 (2N5879), wire 833 | LEFT #3 TRIP and RIGHT #3 TRIP | 19508, 19508 | F11 |
| SOLENOID 5 | A3J4-6 | 211 | A9P2/J2-8 | LEFT BANK RESET | 18102 | F11 |
| SOLENOID 6 | A3J4-12 | 233 | A9P3/J3-8 | RIGHT BANK RESET | 18102 | F11 |
| L0 | A3J3-A-bar | 277 |  | GAME OVER RELAY (Q) | 16890 | +24 V (222) |
| L1 | A3J3-B-bar | 288 |  | TILT RELAY (T) | 16890 | +24 V (222) |
| L4 | A3J2-2 | 500 | A9P1-5, to A6J1-8 | (SOUND 16, no coil) |  |  |
| SOLENOID 1 | A3J4-7 | 266 |  | LEFT HOLE | 5195 | F10 1 A slo-blo, wire 188 |
| SOLENOID 2 | A3J4-13 | 200 |  | RIGHT HOLE | 5195 | F10 |
| SOLENOID 9 | A3J4-8 | 244 |  | OUTHOLE | 5195 | F10 |
| L12 | A3J3-25 | 133 | Q5 (2N5879), wire 200 | BALL RELEASE | 16570 | F9 1 A slo-blo, wire 488 |

A3J6 has wires on pins 1, 2 and 4 (ground) only. Solenoid 3, pin 3, is not drawn. Solenoid 8, the knocker 5195, is in the cabinet (wire 888).

## Coils without a CPU output

Printed page 42 (PDF page 48), PLAYBOARD "NON-CONTROLLED" SOLENOIDS AND ILLUMINATION. A contact of the relay Q passes +24 V (222) to SWITCHED +24V DC (388):

| coil | number | contacts | ground |
| --- | --- | --- | --- |
| TOP KICKING COIL | 5194 | one KICKING RUBBER SW. | A12J2-1 |
| CENTER KICKING COIL | 1496 | two | A12J2-2 |
| BOT. LEFT KICKING COIL | 1496 | two | A12J2-3 |
| BOT. RIGHT KICKING COIL | 1496 | two | A12J2-4 |
| TOP LEFT FLIPPER COIL | 17875 | left flipper switch in the cabinet (388 to 033, A9P1-1); ON LEFT FLIPPER SW., normally closed | A12J2-6 |
| BOT. LEFT FLIPPER COIL | 20095 | the same | A12J2-7 |
| TOP RIGHT FLIPPER COIL | 17875 | right flipper switch in the cabinet (388 to 044, A9P1-2); ON RIGHT FLIPPER SW., normally closed | A12J2-8 |
| BOT. RIGHT FLIPPER COIL | 20095 | the same | A12J2-9 |
| POP BUMPER COIL | 5194 | POP BUMPER SW. (077) through the pop bumper driver board 1A8, plug 1A8J1; F12 2 A slo-blo (233) | 1A8J1-1 (188) |

Plug 1A8J1: 4 pop bumper switch (077), 6 DC ground (333), 1 output (188), 5 input +5V DC (688), 2 ground (A12J2-5).
