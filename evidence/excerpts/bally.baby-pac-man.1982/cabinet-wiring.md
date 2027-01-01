# Baby Pac-Man cabinet wiring

Sources: manual PDF page 41, W-1281 revision c, front door, control panel and cabinet; PDF page 42, W-1282 revision c, cabinet plugs; PDF page 43, W-1283 revision c, Vidiot; PDF page 45, the MPU.

Wire colour code: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no tracer. The first number is the body, the second the tracer.

## Front door (W-1281)

| part | one side | other side |
| --- | --- | --- |
| SLAM | ST1, wire 70, A4J3-3 | I7, wire 52, A4J3-16 |
| RIGHT COIN CHUTE | ST1, wire 70, A4J3-3 | printed I2, wire 54, A4J3-11 |
| LEFT COIN CHUTE | ST1, wire 70, A4J3-3 | I1, wire 63, A4J3-10 |
| TEST SW., a push button | wire 10, A4J3-1 | wire 31, TEST SW. RETURN, A3J2-7 |
| GEN. ILL., two lamps in parallel | wire 38, GEN. ILL. BUS (5.9 VAC), A2J2-6 | wire 41, A2J2-3 |
| REMOTE VOLUME CONTROL | wire 80, VJ5-2, and wire 71, VJ5-1 | wiper, wire 50, speaker |

The right coin chute is misprinted there. W-1282 gives the plug A4 J3 as I0 wire 54 at pin 9, I1 wire 63 at pin 10, I2 wire 57 at pin 11, I3 wire 78 at pin 12, I5 wire 56 at pin 14, I6 wire 65 at pin 15 and I7 wire 52 at pin 16, and its plug B leads the wire 54 from A4J3-9 to the front door. The wire 54 is I0, and ST1/I0 is number 09 of the self-test table, COIN II (RIGHT). W-1282 also leads the test switch's return to A3J8-20, as W-1279 does; W-1281 prints A3J2-7.

## Control panel (W-1281)

| part | one side | other side |
| --- | --- | --- |
| START GAME 2 PLAYER, with diode | ST0, wire 51, A4J2-1 | I2, wire 57, A4J2-10 |
| START GAME 1 PLAYER, with diode | ST0, wire 51, A4J2-1 | I5, wire 56, A4J2-13 |
| PAC-MAN RIGHT | wire 80, VJ2-10 | wire 93, VJ2-5 |
| PAC-MAN LEFT | wire 80, VJ2-10 | wire 53, VJ2-4 |
| PAC-MAN DOWN | wire 80, VJ2-10 | wire 13, VJ2-3 |
| PAC-MAN UP | wire 80, VJ2-10 | wire 23, VJ2-2 |
| LEFT FLIPPER SWITCH | wire 20, A3J11-3 | wire 70, A2J2-2 |
| RIGHT FLIPPER SWITCH | wire 10, A3J11-5 | wire 70, A2J2-2 |

The joystick belongs to the Vidiot, plug VJ2: pin 10 is the VIDEO SWITCH STROBE, pins 2 to 5 the VIDEO CONTROL SW'S. It is not in the switch matrix of the MPU.

## Cabinet (W-1281)

- TILT PLUMB BOB and TILT ROLL CAGE are in parallel between the wire 58, which comes from ST1 (wire 70, A4J3-3) through CR10, and I6 (wire 65, A4J3-15), with a capacitor C1 of .05 across them.
- Two speakers of 4 ohms in series, between VJ5-1 (wire 71) and the wiper of the volume control (wire 50).

All contacts are drawn open. The diodes are 1N4004 (E-587-6).

## Diagnostic buttons

| button | sheet | line |
| --- | --- | --- |
| SW1, VIDEO TEST | W-1283, Vidiot | NMI of the video MPU U8, MC6809 |
| SW2, SOUND TEST | W-1283, Vidiot | NMI of the sound MPU U27, MC6803 |
| S33, ACTIVITY | MPU | NMI of U9, 6800 |

All three are push buttons that rest open.
