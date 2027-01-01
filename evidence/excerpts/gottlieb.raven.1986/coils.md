# Raven coils and relays

Source: Premier Technology, "Raven" instruction manual, game #702, 59 scanned pages without a text layer.

Wire colour code printed on the sheets: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 violet, 8 gray, 9 white. "xxx" in a box is a wire.

## Solenoid test chart

Printed page 11 (PDF page 17):

| number displayed | assignment | A3 driver board transistor |
| --- | --- | --- |
| Sol.1 | Top Left Bank Reset | Q60 |
| Sol.2 | Top Left Bank Trip | Q57/Q58 |
| Sol.3 | Not Used | Q54 |
| Sol.4 | Q2 Driver | Q55 |
| Sol.5 | Bot.Left Bank Reset | Q61/Q62 |
| Sol.6 | Bot.Left Bank Trip | Q63/Q64 |
| Sol.7 | Q3 Driver | Q56 |
| Sol.8 | Knocker Assembly | Q53 |
| Sol.9 | Outhole | Q59 |

Below it: Q (Game Over) Relay A3J3 PIN-A-bar (Q1), T (Tilt) Relay A3J3 PIN-B-bar (Q2).

The names of Sol.2 and Sol.6 differ from the wiring sheet below, which has the resets of the two right banks there.

## Controlled coils

Printed page 41 (PDF page 47), E-24877:

| output | pin | wire | through | coil | number | supply |
| --- | --- | --- | --- | --- | --- | --- |
| SOLENOID #1 | A3J4-7 | 266 | A9P2/J2-4 | TOP LEFT BANK RESET | 18102 | +24 V, F10 1 A slo-blo, wire 188 |
| L12 | A3J3-25 | 133 | A9P2/J2-3 | TOP LEFT BANK TRIP | 19508 | F10 |
| SOLENOID #2 | A3J4-13 | 200 | A9P3/J3-4 | TOP RIGHT BANK RESET | 18102 | F10 |
| L13 | A3J3-24 | 122 | A9P3/J3-3 | TOP RIGHT BANK TRIP | 19508 | F10 |
| SOLENOID #5 | A3J4-6 | 211 | A9P4/J4-4 | BOTTOM LEFT BANK RESET | 18102 | F11 1 A slo-blo, wire 488 |
| L14 | A3J3-22 | 100 | A9P4/J4-3 | BOTTOM LEFT BANK TRIP | 19508 | F11 |
| SOLENOID #6 | A3J4-12 | 233 | A9P5/J5-4 | BOTTOM RIGHT BANK RESET | 18102 | F11 |
| L15 | A3J3-23 | 111 | A9P5/J5-3 | BOTTOM RIGHT BANK TRIP | 19508 | F11 |
| SOLENOID #9 | A3J4-8 | 244 |  | OUTHOLE | 5195 | F9 1 A slo-blo |
| L0 | A3J3-A-bar | 277 |  | GAME OVER RELAY (Q) | 16890 | +24 V (222) |
| L1 | A3J3-B-bar | 288 |  | TILT RELAY (T) | 16890 | +24 V (222) |
| L16 | A3J3-13 | 144 | Q1 (2N5879), wire 388 | (the ramp coil, without a name) 17875; a normally closed contact, ON RAMP SWITCH, bridges one winding | 17875 | F16 2.5 A slo-blo, wire 088 |
| L2 | A9P1-6, from the bottom cabinet | 877 |  | MOTOR RELAY (A) | 16890 | +24 V (222) |
| L4 | A3J2-2 | 500 | A9P1-5 | (SOUND 16, to lightbox, no coil) |  |  |

The contact A passes 27 V AC (277 to 266, return 288) to the HELICOPTER MOTOR, with a varistor VR1, 35 V, across it. Solenoid 3, A3J6-3, is not drawn. Solenoid 8, the knocker 5195, is in the cabinet (wire 888).

## Coils without a CPU output

Printed page 42 (PDF page 48), PLAYBOARD "NON-CONTROLLED" SOLENOIDS AND ILLUMINATION. A contact passes +24 V (222) to SWITCHED +24V DC (388). The name of the contact, "GAME OVER RELAY Q", is written by hand on this copy; the sheet of the cabinet and page 41 print Q as the game over relay.

| coil | number | contacts | ground |
| --- | --- | --- | --- |
| KICKING COIL | 1496 | two KICKING RUBBER SW. | A12J2-2 |
| KICKING COIL | 1496 | two KICKING RUBBER SW. | A12J2-3 |
| LEFT FLIPPER COIL | 20095 | left flipper switch in the cabinet (033, A9P1-1); ON LEFT FLIPPER SW., normally closed | A12J2-4 |
| RIGHT FLIPPER COIL | 20095 | right flipper switch in the cabinet (044, A9P1-2); ON RIGHT FLIPPER SW., normally closed | A12J2-5 |

| pop bumper | driver board | switch wire | output wire | coil | fuse | ground |
| --- | --- | --- | --- | --- | --- | --- |
| TOP LEFT | 1A8 | 077 | 188 | 21741 | F12 2 A slo-blo (200) | A12J2-6 |
| TOP RIGHT | 2A8 | 011 | 488 | 21741 | F13 2 A slo-blo (211) | A12J2-7 |
| BOTTOM LEFT | 3A8 | 022 | 888 | 21741 | F14 2 A slo-blo (233) | A12J2-8 |
| BOTTOM RIGHT | 4A8 | 033 | 266 | 21741 | F15 2 A slo-blo (244) | A12J2-9 |

Each bumper's contact lies between pin 4 of its board and the DC ground (333) on pin 6. Pin 5 is +5V DC (688), pin 1 the output, pin 2 ground.

## Ramp

Printed page 51 (PDF page 57), exploded view: STARGATE RAMP AND RAMP PLATFORM C-20859, its two fences, and below the board a coil A-17875 whose plunger turns two ramp levers through slots in the board. Two contacts stand at the plunger: END-OF-STROKE SWITCH and RAMP DOWN LAMPS SWITCH. Two small pictures show the coil with the plunger out, STARGATE DE-ACTIVATED, the ramp's end on the board, and with the plunger in, STARGATE ACTIVATED, the ramp's end raised.

## Helicopter

Printed page 52 (PDF page 58): HELICOPTER 24885 stands on a mounting bracket; the shaft of the MOTOR ASSEMBLY 24894 comes up through it and turns the HELICOPTER BLADE 24886.
