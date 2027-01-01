# Riverboat Gambler (Williams 1990) spatial audit

44 switches, 49 lamps and 23 coils and flashers have 160 placements: 151 on the playfield, 3 on parts above it and 6 on the upright back panel. Every one is `validated`. The JSON report lists each with its checks.

## The playfield

The frame is a picture of a bare printed board laid on the whole extent of the retained table, so a pixel divided by the picture's size is a table coordinate. Every photograph and drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit, or when two boards' photographs extrapolate to it and pass a test over twice the distance.

Two readers marked the parts on enlarged, gridded tiles of the pictures. They worked from pictures that only name the parts, without the table's positions, any fit or each other's figures; a pixel is the mean of their reads where both read the part. The bare-board picture is the front of a stripped playfield, laid on the whole extent of the table by one affine transformation that a program fitted to the printed artwork of both pictures. On the photographs of complete machines the controls named `art-...` are patches of printed artwork that a program matched with that picture; their names hold the coordinate in ten-thousandths. On the drawings the read `arm-16` and `arm-42` is the middle of the switch's drawn wire, between its bracket and its end; the others are the middle of the drawn mark.

The pictures show ten boards, and the three drawings are prints of one factory drawing, which therefore counts once. One reader alone gave these reads: the outer bulb of lamp 24 on both undersides, and the twist holder of lamp 40 on `underside-1` and on `underside-2`, where the other reader found too much of it under wires; that reader described its rim around the same point. The corner `corner-step-right` of the bare board was read by one reader too, because the picture is cut along the board's right edge there: the shooter-lane slot stands 0.058 of the width from that edge on it, 0.056 and 0.060 on the new board and 0.060 to 0.062 on the drawings.

| Page | Picture | Board | Controls | Largest residual | Largest leave-one-out |
| --- | --- | --- | ---: | ---: | ---: |
| `bare-board` | bare printed board laid on the whole extent of the table | bare board of VPForums file 4806 | frame | - | - |
| `bare-rear` | rear half of a stripped board | board of weirpinball | 36 | 0.0085 | 0.0105 |
| `drawing-coils` | coil drawing of the manual, PDF page 88 | factory drawing | 69 | 0.0133 | 0.0191 |
| `drawing-lamps` | lamp drawing of the manual, PDF page 91 | factory drawing | 49 | 0.0116 | 0.0161 |
| `drawing-switches` | switch drawing of the manual, PDF page 89 | factory drawing | 67 | 0.0125 | 0.0193 |
| `machine-1` | front half of a complete machine, from the front | machine of IPDB images 4 to 6 | 74 | 0.0069 | 0.0072 |
| `machine-2` | front half of a machine, from the front | machine of nsmith | 70 | 0.0077 | 0.0084 |
| `machine-3` | whole machine from the front | machine of pomc | 30 | 0.0074 | 0.009 |
| `machine-4` | whole machine from the front | machine of 72devilz | 78 | 0.0054 | 0.0071 |
| `new-board` | new old stock board from above | new old stock board | 135 | 0.0143 | 0.015 |
| `new-board-below` | the new old stock board from below | new old stock board | 131 | 0.0098 | 0.0108 |
| `stripped-board` | stripped board with its ball trough | board of jmountjoy111 | 100 | 0.0088 | 0.0092 |
| `stripped-front` | the same machine, front half | machine of 72devilz | 79 | 0.0141 | 0.0146 |
| `stripped-middle` | the same machine, middle | machine of 72devilz | 88 | 0.0096 | 0.0099 |
| `stripped-rear` | rear half of a machine without ramps and plastics | machine of 72devilz | 33 | 0.0065 | 0.007 |
| `table-picture` | the table's playfield picture | board of the table picture | 71 | 0.0149 | 0.0162 |
| `underside-1` | its wired underside | machine of nsmith | 28 | 0.0118 | 0.0135 |
| `underside-2` | wired underside of another machine | machine of flipper_mcgavin | 49 | 0.0146 | 0.0155 |
| `underside-2-front` | the same underside, front end | machine of flipper_mcgavin | 14 | 0.0096 | 0.0115 |
| `underside-2-jets` | the same underside, left side and jet bumpers | machine of flipper_mcgavin | 9 | 0.0037 | 0.0087 |
| `underside-2-middle` | the same underside, above the slingshots | machine of flipper_mcgavin | 9 | 0.0023 | 0.0088 |
| `underside-2-rear` | the same underside, rear end | machine of flipper_mcgavin | 16 | 0.0069 | 0.018 |
| `underside-2-targets` | the same underside, standup targets and right bank | machine of flipper_mcgavin | 9 | 0.0026 | 0.0105 |
| `without-ramps` | machine without its ramps, rear part | machine of nsmith | 40 | 0.0068 | 0.009 |
| `without-ramps-whole` | the same machine, whole board | machine of nsmith | 52 | 0.0123 | 0.013 |

## Switches under the ramps

These rollovers have no slot in the board: their wires reach over it from brackets. Each keeps the coordinate of the retained table's trigger, and the manual's drawing, inside its own controls, shows the switch's wire there.

- `sw16`: 0.0178, 0.0163, 0.0192 away.
- `sw20`: 0.0064 away.
- `sw25`: 0.0153 away.
- `sw26`: 0.015 away.
- `sw27`: 0.0128 away.
- `sw39`: 0.0148 away.
- `sw42`: 0.0052 away.

## Parts above the playfield and on the back panel

Cameras fitted to the printed artwork locate these parts from two or three photographs of one machine. *Mixed* is the largest move of a part over every mixture of the two readers' points and every lens the controls allow; it has to stay within 0.025. *Worst* moves all reads in the worst directions at once and is stated only. The back panel's parts are placed on its face, which the manual's drawings put at y 0.1, and count along the panel only: photographs of two machines, each with cameras of its own, have to agree there within 0.02. Parts named after a jet bumper's cap, and `lever-39`, only test the cameras.

Photographs under one `camera` name were taken by one telephone and share its lens.

The controls are patches of the printed artwork that a program matched between each photograph and the bare-board picture of the photo register; each name holds the patch's table coordinate in ten-thousandths. Two readers, who saw neither the table's positions nor each other's figures, marked every raised part on enlarged tiles of the photographs; `reads` and `second_reads` hold their pixels.

The table's playfield picture is not true to shape. The cameras of these photographs and of two more machines, solved together with the shape left free, make the board 1.0532 times as long as the table draws it and lean it sideways by 0.0593 of the width over its length. `bounds` and `shear` undo both before a camera is fitted; a located part is carried back to table coordinates.

The focal lengths tried, in lengths of each photograph's long side: `ipdb-rear` 1.15 to 1.335; `ipdb-whole` 1.312 to 1.464; `owner-front-1` 0.812 to 0.862; `owner-front-2` 0.812 to 0.862; `owner-lanes` 0.812 to 0.862; `reassembly-close` 0.929 to 1.008; `reassembly-rear` 0.929 to 1.008. A range ends where the residual of the controls has grown by 10 %.

| Part | x | y | Height | Mixed | Worst | Checks |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| cap-bottom | 0.543 | 0.358 | 99 | 0.007 | 0.008 | the table's `Bumper2` lies 0.011 away |
| cap-right | 0.707 | 0.302 | 107 | 0.011 | 0.014 | the table's `Bumper3` lies 0.017 away |
| dome-left | 0.142 | 0.1 | 267 | 0.011 | 0.016 | a second machine has it at x 0.141, 0.002 away (mixed 0.011, worst 0.012); located at y 0.1 and 0.092 |
| dome-right | 0.94 | 0.1 | 264 | 0.01 | 0.025 | a second machine has it at x 0.941, 0.001 away (mixed 0.019, worst 0.025); located at y 0.09 and 0.092 |
| flap-14 | 0.808 | 0.335 | 138 | 0.009 | 0.013 | none of its own |
| lever-24 | 0.946 | 0.755 | 78 | 0.003 | 0.01 | the table's `sw24` lies 0.017 away |
| lever-39 | 0.96 | 0.188 | 86 | 0.007 | 0.024 | the table's `sw39` lies 0.016 away |
| lever-39 ipdb | 0.956 | 0.206 | 93 | 0.008 | 0.012 | the table's `sw39` lies 0.025 away |
| lever-48 | 0.875 | 0.418 | 102 | 0.005 | 0.007 | the manual's drawing marks it 0.009 away |
| oval-1 | 0.731 | 0.1 | 231 | 0.003 | 0.007 | a second machine has it at x 0.735, 0.004 away (mixed 0.013, worst 0.014); located at y 0.081 and 0.079 |
| oval-2 | 0.619 | 0.1 | 247 | 0.003 | 0.005 | a second machine has it at x 0.626, 0.007 away (mixed 0.009, worst 0.011); located at y 0.078 and 0.076 |
| oval-3 | 0.509 | 0.1 | 262 | 0.001 | 0.002 | a second machine has it at x 0.516, 0.007 away (mixed 0.005, worst 0.006); located at y 0.075 and 0.074 |
| window-4 | 0.372 | 0.1 | 240 | 0.001 | 0.004 | a second machine has it at x 0.379, 0.007 away (mixed 0.004, worst 0.005); located at y 0.073 and 0.082 |

## What the positions stand for

- `lamp.matrix-4`: first the insert, then the window on the upright back panel.
- `lamp.matrix-8`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-9`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-10`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-11`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-12`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-13`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-14`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-15`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-16`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-17`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-18`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-19`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-20`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-21`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-22`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-23`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-24`: the two twist sockets of the lamp board below the insert, the rear one first.
- `lamp.matrix-25`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-26`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-27`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-28`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-29`: first the middle of the jet bumper, then the oval window on the upright back panel.
- `lamp.matrix-30`: first the middle of the jet bumper, then the oval window on the upright back panel.
- `lamp.matrix-31`: first the middle of the jet bumper, then the oval window on the upright back panel.
- `lamp.matrix-33`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-34`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-35`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-36`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-37`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-39`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-40`: first the twist socket of the small lamp board below the insert, then the socket on a bracket beside it.
- `lamp.matrix-41`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-42`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-43`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-44`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-45`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-46`: the two sockets below the insert, the left one first.
- `lamp.matrix-47`: the two sockets below the insert, the left one first.
- `lamp.matrix-48`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-49`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-50`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-51`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-52`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-53`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-54`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-55`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-56`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-64`: the insert; its bulb stands in a socket below it.
- `solenoid.1`: the drain end of the ball trough, where the kicker strikes the ball.
- `solenoid.2`: the upper end of the ball trough's slot, where the feeder throws the ball into the shooter lane.
- `solenoid.3`: the middle of the drop target bank's slot; the reset coil hangs below it.
- `solenoid.4`: the middle of the drop target bank's slot; the reset coil hangs below it.
- `solenoid.5`: the slot through which the lift crank raises the ramp; the coil hangs below it.
- `solenoid.6`: the opening of the ball kicker at the locker.
- `solenoid.8`: the slot through which the lift crank holds the ramp; the coil that releases the crank hangs below it.
- `solenoid.9`: the right dome on the upright back panel.
- `solenoid.10`: the thirty-three lamp sockets in the board.
- `solenoid.13`: the hole of the diverter's shaft; the coil hangs below it.
- `solenoid.17`: the middle of the jet bumper.
- `solenoid.18`: the opening of the slingshot's kicker arm.
- `solenoid.19`: the middle of the jet bumper.
- `solenoid.20`: the opening of the slingshot's kicker arm.
- `solenoid.21`: the middle of the jet bumper.
- `solenoid.25`: the hole of the flash bulb in the board; its second bulb is on the insert panel in the backbox.
- `solenoid.26`: the hole of the flash bulb in the board; its second bulb is on the insert panel in the backbox.
- `solenoid.27`: the hole of the flash bulb in the board; its second bulb is on the insert panel in the backbox.
- `solenoid.28`: the hole of the flash bulb in the board; its second bulb is on the insert panel in the backbox.
- `solenoid.29`: the hole of the flash bulb in the board; its second bulb is on the insert panel in the backbox.
- `solenoid.30`: the hole of the flash bulb in the board; its second bulb is on the insert panel in the backbox.
- `solenoid.31`: the hole of the flash bulb in the board; its second bulb is on the insert panel in the backbox.
- `solenoid.32`: the left dome on the upright back panel.
- `switch.matrix-9`: the slot of the switch's wire in the shooter lane.
- `switch.matrix-10`: the roller of the switch at the drain end of the ball trough.
- `switch.matrix-11`: the spot where the switch's wire enters the ball trough, below the playfield.
- `switch.matrix-12`: the spot where the switch's wire enters the ball trough, below the playfield.
- `switch.matrix-13`: the upper end of the ball trough's slot, where the first ball rests on the switch's wire.
- `switch.matrix-14`: the middle of the bracket across the entrance of the right ramp, from which the gate's wire hangs; the switch sits at the bracket's right end.
- `switch.matrix-15`: the slot of the rollover's wire.
- `switch.matrix-16`: the middle of the switch's wire across the ramp.
- `switch.matrix-17`: the slot of the rollover's wire.
- `switch.matrix-18`: the slot of the rollover's wire.
- `switch.matrix-19`: the slot of the rollover's wire.
- `switch.matrix-20`: the middle of the switch's wire across the ramp.
- `switch.matrix-22`: the slot of the rollover's wire.
- `switch.matrix-23`: the slot of the rollover's wire.
- `switch.matrix-24`: the switch's lever where the right return ramp ends.
- `switch.matrix-25`: the middle of the switch's wire across the ramp.
- `switch.matrix-26`: the middle of the switch's wire across the ramp.
- `switch.matrix-27`: the middle of the switch's wire across the ramp.
- `switch.matrix-28`: the two holes of the slingshot's leaf switches, the rear one first.
- `switch.matrix-29`: the middle of the jet bumper.
- `switch.matrix-30`: the middle of the jet bumper.
- `switch.matrix-31`: the middle of the jet bumper.
- `switch.matrix-32`: the two holes of the slingshot's leaf switches, the rear one first.
- `switch.matrix-33`: the front of the standup target at the board.
- `switch.matrix-34`: the front of the standup target at the board.
- `switch.matrix-35`: the front of the standup target at the board.
- `switch.matrix-36`: the front of the standup target at the board.
- `switch.matrix-37`: the front of the standup target at the board.
- `switch.matrix-39`: the middle of the switch's wire across the ramp.
- `switch.matrix-40`: the slot of the standup target in the board.
- `switch.matrix-42`: the middle of the switch's wire across the ramp.
- `switch.matrix-43`: the slot of the standup target in the board.
- `switch.matrix-44`: the slot of the switch in front of the ball locker.
- `switch.matrix-45`: the body of the microswitch on the ramp lifter, below the playfield.
- `switch.matrix-48`: the switch's lever at the diverter, above the playfield.
- `switch.matrix-49`: the middle of the target's face.
- `switch.matrix-50`: the middle of the target's face.
- `switch.matrix-51`: the middle of the target's face.
- `switch.matrix-52`: the middle of the target's face.
- `switch.matrix-53`: the middle of the target's face.
- `switch.matrix-54`: the middle of the target's face.
- `switch.matrix-55`: the middle of the target's face.
- `switch.matrix-56`: the middle of the target's face.
- `switch.matrix-64`: the holes of its three leaf switches behind rubbers: left of the upper lanes, behind the jet bumpers and right of them.

## Extrapolated placements

- `solenoid.10.emitter.1`: extrapolated from photographs of two boards that agree within 0.0015 (stripped-rear: 0.0446 beyond its controls, 7 controls held out over 0.1892, worst error 0.0041; bare-rear: 0.0454 beyond its controls, 5 controls held out over 0.0929, worst error 0.0065).
- `solenoid.10.emitter.24`: extrapolated from photographs of two boards that agree within 0.0004 (stripped-rear: 0.0525 beyond its controls, 3 controls held out over 0.1364, worst error 0.0029; bare-rear: 0.0525 beyond its controls, 3 controls held out over 0.1364, worst error 0.0037).
- `switch.matrix-44.sensor.1`: extrapolated from photographs of two boards that agree within 0.007 (new-board-below: 0.0051 beyond its controls, 2 controls held out over 0.1169, worst error 0.0039; underside-2: 0.0142 beyond its controls, 2 controls held out over 0.0647, worst error 0.0107).
- `switch.matrix-49.sensor.1`: extrapolated from photographs of two boards that agree within 0.0085 (stripped-middle: 0 beyond its controls, largest leave-one-out error 0.0099; machine-1: 0.0611 beyond its controls, 7 controls held out over 0.1367, worst error 0.0056).
- `switch.matrix-50.sensor.1`: extrapolated from photographs of two boards that agree within 0.0081 (stripped-middle: 0 beyond its controls, largest leave-one-out error 0.0099; machine-1: 0.0493 beyond its controls, 7 controls held out over 0.1367, worst error 0.0056).
- `switch.matrix-51.sensor.1`: extrapolated from photographs of two boards that agree within 0.0075 (stripped-middle: 0 beyond its controls, largest leave-one-out error 0.0099; machine-1: 0.0379 beyond its controls, 2 controls held out over 0.09, worst error 0.004).
- `switch.matrix-52.sensor.1`: extrapolated from photographs of two boards that agree within 0.0074 (stripped-middle: 0 beyond its controls, largest leave-one-out error 0.0099; machine-1: 0.0257 beyond its controls, 2 controls held out over 0.09, worst error 0.004).

## Measured past the front edge

- `solenoid.1.effect.1`: measured at y 1.018, recorded at 1.
- `switch.matrix-10.sensor.1`: measured at y 1.018, recorded at 1.

## Where a source differs

- `switch.matrix-14`: The retained table puts its trigger 0.074 and the manual's drawing the end of the gate's wire 0.046 farther to the rear.
- `switch.matrix-15`: The retained table's trigger lies 0.023 away.
- `switch.matrix-17`: The retained table's trigger lies 0.032 and the slot on the manual's drawing 0.030 away; three boards agree on the slot within 0.003.
- `switch.matrix-24`: The manual's drawing marks the switch 0.05 farther to the rear.
- `switch.matrix-48`: The retained table's kicker lies 0.029 away.
- `solenoid.25`: The manual's drawing prints a circle 0.06 nearer the middle; eight pictures agree on the hole, and the flasher's socket hangs in it.
- `solenoid.26`: The manual's drawing prints a circle 0.06 nearer the middle; eight pictures agree on the hole, and the flasher's socket hangs in it.
