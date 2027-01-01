# Road Kings (Williams 1986) spatial audit

38 switches, 51 lamps and 20 coils have one placement each, except `solenoid.11` with 23 and `solenoid.7` with 2 and `solenoid.8` with 4, 135 in all, and every one is `validated` except `solenoid.7.emitter.1`, `solenoid.8.emitter.4`, which are `observed`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a scan of a bare playfield with redrawn art that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.025 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Pixel reads by independent readers who were given the pictures, a list of parts and key pictures with their names, and saw no table or definition data. The bare boards, the undersides, the assembled playfields and the manual's drawings were read separately.

Every page was fitted and every read projected onto the playfield picture. A read that had been taken for a neighbouring part, or that is hidden on its page, was dropped, not moved: inserts 7 and 26 and the upper end of the trough's slot on the two drawings, insert 7 and the lower end of that slot on underside 1, insert 25 on machine 2's playfield, and the leader of switch 11, which runs into line work. The corners of the table picture are no controls: two bare boards and both drawings put the board's own corner up to 0.013 outside the picture, so the picture is cropped a little inside the board. Two screw holes at the left edge of the board were added as controls afterwards. They were found by a script as the darkest spot near their place on the picture and on the two bare boards, and looked at, because the upper left kicker lay just outside the controls.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `assembled-2` | assembled playfield, machine 2 | 46 | 0.0108 | 0.0112 |
| `assembled-3` | assembled playfield, machine 3 | 31 | 0.0106 | 0.0122 |
| `bare-board-1-top` | bare playfield 1 from above | 108 | 0.008 | 0.0082 |
| `bare-board-1-underside` | the same board from below, with the staples and solder marks of its wiring | 110 | 0.0099 | 0.0106 |
| `bare-board-2-top` | bare playfield 2 from above, its illumination holes filled with plugs | 130 | 0.0082 | 0.0083 |
| `partly-assembled-board` | partly assembled playfield 3 from above | 98 | 0.0089 | 0.0094 |
| `playfield-picture` | the table's playfield picture: a scan of a bare playfield with redrawn art | frame | - | - |
| `solenoid-drawing` | manual PDF 49 (printed 40), solenoid drawing | 93 | 0.0106 | 0.0139 |
| `switch-drawing` | manual PDF 47 (printed 38), switch drawing | 93 | 0.0104 | 0.0135 |
| `underside-1` | wired underside, machine 1 | 68 | 0.0151 | 0.0162 |
| `underside-2` | wired underside, machine 2 | 44 | 0.0154 | 0.0183 |
| `underside-3` | wired underside, machine 3 | 20 | 0.0102 | 0.0128 |
| `underside-4` | wired underside, machine 4 | 21 | 0.0111 | 0.0194 |

## Projections

- `lamp.matrix-5.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-6.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-7.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-8.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-9.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-10.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-11.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-12.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-13.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-14.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-15.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-16.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-17.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-18.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-19.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-20.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-21.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-22.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-23.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-24.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-25.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-26.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-27.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-28.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-29.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-30.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-31.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-32.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-33.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-34.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-35.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-36.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-37.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-38.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-39.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-40.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-41.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-42.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-43.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-44.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-45.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-46.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-47.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-48.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-49.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-50.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-51.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-52.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-53.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-54.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-55.emitter.1`: the insert; its bulb stands in a socket below it.
- `solenoid.1.effect.1`: the lower left end of the ball trough's slot, where the kicker strikes the drained ball; the coil hangs below the playfield.
- `solenoid.2.effect.1`: the upper right end of the ball trough's slot, where the feeder throws the ball into the shooter lane; the coil hangs below the playfield.
- `solenoid.3.effect.1`: the eject hole; its mechanism hangs below the playfield.
- `solenoid.4.effect.1`: the eject hole; its mechanism hangs below the playfield.
- `solenoid.6.effect.1`: the kickback plunger at the foot of the left outlane.
- `solenoid.7.emitter.1`: the sockets of the flash bulbs below the long lightning bolt insert, the rear outer one first, then the front outer one, the rear inner one and the front inner one.
- `solenoid.7.emitter.2`: the sockets of the flash bulbs below the long lightning bolt insert, the rear outer one first, then the front outer one, the rear inner one and the front inner one.
- `solenoid.8.emitter.1`: the sockets of the flash bulbs below the long lightning bolt insert, in the order rear inner, rear outer, front inner, front outer.
- `solenoid.8.emitter.2`: the sockets of the flash bulbs below the long lightning bolt insert, in the order rear inner, rear outer, front inner, front outer.
- `solenoid.8.emitter.3`: the sockets of the flash bulbs below the long lightning bolt insert, in the order rear inner, rear outer, front inner, front outer.
- `solenoid.8.emitter.4`: the sockets of the flash bulbs below the long lightning bolt insert, in the order rear inner, rear outer, front inner, front outer.
- `solenoid.9.effect.1`: the hole for the gate's rod, which its coil turns from below.
- `solenoid.10.effect.1`: the hole for the gate's rod, which its coil turns from below.
- `solenoid.11.emitter.1`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.2`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.3`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.4`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.5`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.6`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.7`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.8`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.9`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.10`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.11`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.12`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.13`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.14`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.15`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.16`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.17`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.18`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.19`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.20`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.21`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.22`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.11.emitter.23`: first the nineteen lamp holes of the playfield, then the bulb in each jet bumper.
- `solenoid.17.effect.1`: the slot of the slingshot's kicker arm.
- `solenoid.18.effect.1`: the slot of the slingshot's kicker arm.
- `solenoid.19.effect.1`: the middle of the jet bumper.
- `solenoid.20.effect.1`: the middle of the jet bumper.
- `solenoid.21.effect.1`: the middle of the jet bumper.
- `solenoid.22.effect.1`: the middle of the jet bumper.
- `solenoid.25.effect.1`: the slot in the side lane along which the kicker's arm moves; the coil hangs below the playfield.
- `solenoid.26.effect.1`: the slot in the playfield through which the arm of the lifting mechanism raises the front end of the right ramp; the coil hangs below the playfield.
- `solenoid.27.effect.1`: the slot in the playfield through which the arm of the lifting mechanism raises the front end of the right ramp; the coil hangs below the playfield.
- `solenoid.28.effect.1`: the slot of the drop target, which its coil raises from below.
- `switch.matrix-9.sensor.1`: the face of the standup target.
- `switch.matrix-10.sensor.1`: the face of the standup target.
- `switch.matrix-11.sensor.1`: the face of the standup target.
- `switch.matrix-12.sensor.1`: the face of the standup target.
- `switch.matrix-13.sensor.1`: the face of the standup target.
- `switch.matrix-14.sensor.1`: the face of the standup target.
- `switch.matrix-15.sensor.1`: the face of the standup target.
- `switch.matrix-16.sensor.1`: the face of the standup target.
- `switch.matrix-17.sensor.1`: the face of the standup target.
- `switch.matrix-18.sensor.1`: the slot of the rollover's wire.
- `switch.matrix-19.sensor.1`: the slot of the rollover's wire.
- `switch.matrix-20.sensor.1`: the slot of the rollover's wire.
- `switch.matrix-21.sensor.1`: the slot of the rollover's wire.
- `switch.matrix-24.sensor.1`: the middle of the jet bumper.
- `switch.matrix-25.sensor.1`: the middle of the jet bumper.
- `switch.matrix-26.sensor.1`: the middle of the jet bumper.
- `switch.matrix-27.sensor.1`: the middle of the jet bumper.
- `switch.matrix-28.sensor.1`: the slot of the rollover's wire.
- `switch.matrix-29.sensor.1`: the slot of the rollover's wire.
- `switch.matrix-30.sensor.1`: the slot of the drop target; the lever of its microswitch is below the playfield.
- `switch.matrix-31.sensor.1`: the slot for the rod that leads from the wireform of the loop shot down to the microswitch.
- `switch.matrix-32.sensor.1`: the gate across the right end of the Y ramp; its leaf switch sits on the same bracket, above the right return lane.
- `switch.matrix-33.sensor.1`: the hole through which the leaf switch below the playfield reaches the rubber.
- `switch.matrix-34.sensor.1`: the slot in the side lane along which the kicker's arm moves; the ball rests over it.
- `switch.matrix-35.sensor.1`: the slot in which the leaf switch of the rollunder stands.
- `switch.matrix-36.sensor.1`: the slot in which the leaf switch of the rollunder stands.
- `switch.matrix-37.sensor.1`: the eject hole; its mechanism hangs below the playfield.
- `switch.matrix-38.sensor.1`: the eject hole; its mechanism hangs below the playfield.
- `switch.matrix-39.sensor.1`: the slot of the rollover's wire.
- `switch.matrix-40.sensor.1`: the microswitch's lever at the lower left end of the ball trough.
- `switch.matrix-41.sensor.1`: the microswitch's actuator at the upper right end of the ball trough.
- `switch.matrix-42.sensor.1`: the microswitch's actuator at the upper right end of the ball trough.
- `switch.matrix-43.sensor.1`: the slot of the slingshot's kicker arm; the leaf switches stand beside it.
- `switch.matrix-44.sensor.1`: the slot of the slingshot's kicker arm; the leaf switches stand beside it.
- `switch.matrix-45.sensor.1`: the hole through which the leaf switch below the playfield reaches the rubber.
- `switch.matrix-46.sensor.1`: the weight at the end of the tilt switch's long leaf, below the playfield.
- `switch.matrix-47.sensor.1`: the blades of the leaf switch on the flipper's bracket below the playfield.
- `switch.matrix-48.sensor.1`: the blades of the leaf switch on the flipper's bracket below the playfield.

## Extrapolated placements

- `solenoid.11.emitter.9`: extrapolated from photographs of two boards that agree within 0.0065 (bare-board-1-top: 0.1511 beyond its controls, 31 controls held out over 0.3037, worst error 0.008; bare-board-2-top: 0.1559 beyond its controls, 49 controls held out over 0.3227, worst error 0.0072).
- `switch.matrix-11.sensor.1`: extrapolated from photographs of two boards that agree within 0.0009 (partly-assembled-board: 0 beyond its controls, largest leave-one-out error 0.0094; underside-2: 0.0268 beyond its controls, 2 controls held out over 0.0741, worst error 0.0143).

## Parts seen on one page

These placements are `observed` and come on top of the count above.

| Placement | x | y | Page | What it is |
| --- | ---: | ---: | --- | --- |
| `switch.matrix-22.sensor.1` | 0.651 | 0.026 | `switch-drawing` | the mark of 22 on the rear stretch of the right ramp on the switch drawing |
| `switch.matrix-54.sensor.1` | 0.453 | 0.029 | `switch-drawing` | the mark of 54 on the rear stretch of the right ramp on the switch drawing |
| `switch.matrix-23.sensor.1` | 0.805 | 0.239 | `underside-1` | the microswitch beside the coil of the ramp's lifting mechanism, below the playfield |
| `solenoid.7.emitter.3` | 0.273 | 0.398 | `underside-2` | the glass of the rear inner bulb |
| `solenoid.7.emitter.4` | 0.261 | 0.422 | `underside-1` | the glass of the front inner bulb |

## Unresolved

- `solenoid.7.emitter.1`: for the rear outer bulb, underside 3 shows the socket too and agrees, but neither page has controls all round it. Resolution path: two photographs of bare undersides, taken straight on, that show the part with lamp sockets or holes on every side of it.
- `solenoid.8.emitter.4`: for the front outer bulb, underside 3 shows the socket too and agrees, but neither page has controls all round it. Resolution path: two photographs of bare undersides, taken straight on, that show the part with lamp sockets or holes on every side of it.
- `switch.matrix-22.sensor.1`: only the manual's switch drawing shows it; the drawing's controls do not surround it, and the photographs show this stretch of the ramp from above at a height that a flat fit cannot place. Resolution path: two sharp photographs of one machine from different sides that show the rear stretch of the right ramp and a dozen playfield features around it, or the ramp assembly's drawing with dimensions.
- `switch.matrix-54.sensor.1`: only the manual's switch drawing shows it; the drawing's controls do not surround it, and the photographs show this stretch of the ramp from above at a height that a flat fit cannot place. Resolution path: two sharp photographs of one machine from different sides that show the rear stretch of the right ramp and a dozen playfield features around it, or the ramp assembly's drawing with dimensions.
- `switch.matrix-23.sensor.1`: the switch hangs well below the playfield, and the second underside puts it 0.025 away. Resolution path: two photographs of bare undersides, taken straight on, that show the part with lamp sockets or holes on every side of it.
- `solenoid.7.emitter.3`: no page has controls all round it, and underside 3 puts it 0.037 away. Resolution path: two photographs of bare undersides, taken straight on, that show the part with lamp sockets or holes on every side of it.
- `solenoid.7.emitter.4`: only one underside shows it clear of the wiring. Resolution path: two photographs of bare undersides, taken straight on, that show the part with lamp sockets or holes on every side of it.
- `solenoid.5`: they stand behind the city skyline plastic at the rear edge of the playfield. Films of three machines show one bright area near each end of it, but no picture found shows the sockets or counts them. Resolution path: a photograph of the back panel with the skyline plastic taken off, or two views of one machine from different sides with the rear flashers lit and a second machine that agrees.
- `solenoid.11`: the bulbs that light the skyline plastic from behind have no placement: no picture found shows their sockets. Resolution path: a photograph of the back panel with the skyline plastic taken off, or two views of one machine from different sides with the rear flashers lit and a second machine that agrees.
