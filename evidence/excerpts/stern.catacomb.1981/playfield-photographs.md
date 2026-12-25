# Catacomb lamps, illumination and back-box relay from photographs

Pictures are named by their Pinside number. All are retained outside Git; `photos/sources.json` of the retained set records page, user, time and hash of each.

## General illumination of the playfield

The playfield string runs from `A2J1-8 (W)` to `A2J1-1 (R)` ([wiring sheets](general-illumination.md)). No sheet prints a number of bulbs.

| Bulb at (the register's positions) | Seen on |
| --- | --- |
| `gi.socket-003`, `-004`, `-010`, `-014`, `-017`, `-021`, `-025`, `-026`, `-027`, `-028`, `-029`, `-031` | 2163198, a partly stripped original: twelve bulbs standing in their holes. Four of them also have their socket on a wired underside |
| `gi.socket-001`, `-002` | 5090068: the socket below |
| `gi.socket-005`, `-006` | 2551173: the bulb in the hole between flipper lane and slingshot; 5090068 and ad168655-1 show the socket of `-006` |
| `gi.socket-007`, `-008`, `-032` | 5090067: the socket below, partly behind the harness |
| `gi.socket-011` | pinside-22160: lit under the red lane guide |
| `gi.socket-009` | 2551173 and pinside-21373: the metal rim of a socket at the bottom of the hole. The mechanism of bank C covers it from below on both wired undersides |
| Caps of the two thumper bumpers | 2463353 and 4993713: lit with the string; no lamp row names a bumper |

That makes 21 bulbs in drilled holes and two in the bumper caps.

The remaining holes of similar size carry no bulb. A flat upright metal strip stands in the one behind bank B (2551173, pinside-21373). The one at the right rear corner, outside the ball arch, is empty on every photograph. The others lie under the apron or beside the runway.

The star button is not lit. The retained table has a glow under it, but on the lit machines 2463353, 2463344 and 4993713 it is no brighter than its surroundings, and none of the undersides shows a socket at its opening.

## Lamp-driver positions without a row

5090064 shows the lamp driver board of the machine of 5090067 and 5090068, an original LDA-100 with its harness. On J1, pin 28 and pins 26 to 23 are wired, 22 to 19 are empty and 18 to 13 are wired again. On J2, pin 23 is empty; 22 (grey), 21 (grey and red) and 20 (orange) follow. The wires have the colours of the printed table. J1-19 is the end of Q12 and J2-23 the end of Q15, so neither drives a lamp on this machine.

## Relay of the back-box playfield flipper

3122616, 3122615 and 1805077 (cottonm4) show the back of the back-box playfield. A plug-in relay is screwed to it above the flipper. A red-and-white and a blue-and-white wire end on the two terminals of its coil, with a diode across them. A red-and-yellow wire goes to its moving contact and a black one to a fixed contact.

The solenoid sheet gives `BLU-W` as the 43 V feed and `R-W` as `J2-15 BACKBOX PLAYFIELD`, the wire of Q18. The manual's flipper figure draws the return `-B-` of the flipper through the relay contact to `R-Y`. The four wires are therefore the relay's supply, the drive of Q18 and the two sides of the contact: Q18 closes the relay, and the relay connects the flipper to the right button.

## Runway, out-hole and apron

- 2506292 (kickabit) and 2506391 (TheLaw), taken with the apron off, show the ball channel with its wire-form leaf contacts and the turnstyle wheel at its right end. Two balls are in it, and both rest at the wheel: the channel slopes that way, and a missing ball leaves the place next to the out-hole empty.
- ad168655-1 and 590900 (edcianci) show the same place from below: the leaf contacts at the long opening and, at its end, the shaft of the wheel with a coil marked J-28/2300.
- The out-hole reflex coil, also J-28/2300, lies on the board under the apron (2506292). Its wires pass through a hole beside it.
- The apron cards on 2551173 (FLASHBALL) read `Left flipper advance lights` and `Right flipper whip action`. The left button is matrix switch 8.
