# Spy Hunter general illumination

Sources: schematics PDF sheets 6 (M051-00A17-A004, power module and door), 7 (M051-00A17-A002, back box), 8 (M051-00A17-A003, playfield) and 17 (W-1253, G.I. flasher AS-2518-68, P2948-451); the photographs named in [the register](photo-register.md).

Wire colour code: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no tracer. The first digit is the body, the second the tracer.

| string | feed | return | switched by | bulbs |
| --- | --- | --- | --- | --- |
| playfield | A2J1-4 (10) and A2J1-1 (70), 5.9 VAC | A2J1-3 (50) and A2J1-6 (40), through the triac | lamp output 58, through the G.I. flasher under the playfield and the triac on the power module | 17, from photographs |
| back box | A2J4-8 (10) and A2J4-9 (70) | A2J4-1 (50) and A2J4-4 (40) | nothing | the sheet leaves the count blank: "GEN ILL. LAMPS ( )" |
| coin door | A2J2-6 (38) | A2J2-3 (41) | nothing | 3 |

The manual prints no bulb count for the playfield or the back box. A photograph of an open back box (back-box) shows the light board behind the glass only in part, so its bulbs are not counted here.

Plug of the G.I. flasher under the playfield:

| pin | wire | to |
| --- | --- | --- |
| 1 | N/U |  |
| 2 | 20 | SW ILL BUSS |
| 3 | 56 | LAMP DRIVER SCR, A5J3-18 |
| 4 | 21 | TRIAC GATE |
| 5 | KEY |  |
| 6 | 80 | GND |

The flasher couples the lamp driver's output through an opto coupler (MOC3011) to the triac, so the string is lit while the output is on. A #44 bulb on the board loads the lamp driver. It lights nothing the player sees.

## Sockets on the playfield

The bare playfield (bare-top) has 16 holes for bulbs that belong to no lamp output, and the undersides with harness show sockets there. One more bulb stands in the body of the thumper bumper. That makes 17. Their places are in [the register](photo-register.md).

## The gate arrow

The insert GATE OPEN in front of the left lanes has a bulb but no lamp output. On the undersides its wires go to a stack of contacts beside the coil of the gate's relay. So it is lit while coil 17 is off and the gate is open. No sheet draws this contact.
