# Mr. & Mrs. Pac-Man general illumination

Sources: schematics PDF half-sheets 1 and 2 (W-1186-20c, power module), 3 and 4 (W-1192-37c, playfield), 6 (W-1187-37c, back box), 13 and 14 (W-1253 revision b, G.I. flasher AS-2518-68, P2948-451); the photographs named in [the register](photo-register.md).

Wire colour code: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no trace. The first digit is the body, the second the trace.

| string | feed | return | switched by | bulbs |
| --- | --- | --- | --- | --- |
| playfield | A2J1-4 (10) and A2J1-1 (70), 5.9 VAC | A2J1-3 (50) and A2J1-6 (40), before the triac the wires 67 and 78 | lamp output 71, through the G.I. flasher under the playfield and the triac on the power module | 27 |
| coin door | A2J2-6 (38) | A2J2-3 (41) | nothing | 3 |
| back box | fluorescent tube on a 115 VAC winding |  | nothing | 1 |

The manual prints no bulb count for the playfield.

Plug J1 of the G.I. flasher under the playfield:

| pin | wire | to |
| --- | --- | --- |
| 1 | N/U |  |
| 2 | 20 | SW. ILL. BUSS A2J1-8 |
| 3 | 61 | A9J2-5 |
| 4 | 21 | TRIAC GATE (ON POWER MODULE) |
| 5 | KEY |  |
| 6 | 85 | GND |

The flasher couples the lamp driver's output through an opto coupler to the triac, so the string is lit while the output is on.

## Sockets on the playfield

The bare underside (bare-underside-a) has 24 holes for bulbs that belong to no lamp output, and the undersides with harness (harness-underside, wired-underside) show sockets there on the wires of this string. Three more bulbs hang on it: the one under the roll-over button 21 and one in the body of each thumper bumper. That makes 27. Their places are in [the register](photo-register.md).
