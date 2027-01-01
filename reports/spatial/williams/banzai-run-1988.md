# Banzai Run (Williams 1988) spatial audit

55 switches, 63 lamps and 26 coils and flashers have 222 placements: 140 on the lower playfield, 14 on parts that stand above it and 68 on the upright upper playfield. Every one is `validated`. The JSON report lists each with its checks.

## The lower playfield

The frame is the retained table's picture of the lower playfield, a picture of a bare board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit, or when two boards' photographs extrapolate to it and pass a test over twice the distance.

Pixel reads by independent readers who were given the pictures in enlarged tiles with a pixel grid, a list of parts and key pictures with their names, and saw no table or definition data. Each page had its own reader or was read apart from the others.

Every page was fitted and every read projected onto the frame. A read that lies more than 0.015 from its place on the frame is no control, and one that lies more than 0.02 from a position does not check it; the report names both kinds. On the undersides the reads are sockets and switch stacks that hang below the board, so they scatter more than the holes. tilt-leaf-middle is the midpoint of one reader's reads of the straight leaf's two ends.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-board-scan` | scan of a second bare printed board | 153 | 0.0068 | 0.0069 |
| `board-without-print` | bare board without print, from above | 125 | 0.0106 | 0.0108 |
| `playfield-picture` | the table's lower playfield picture: a scan of a bare printed board | frame | - | - |
| `production-underside` | wired underside of a production machine | 78 | 0.0141 | 0.0144 |
| `prototype-underside` | wired underside of the prototype | 96 | 0.0146 | 0.0157 |
| `solenoid-drawing` | manual PDF 62 (printed 59), lower solenoid drawing | 123 | 0.0136 | 0.0156 |
| `switch-drawing` | manual PDF 59 (printed 56), lower switch drawing | 124 | 0.0144 | 0.0167 |

## The upper playfield

The upper playfield is a second board that stands upright at the rear of the lower one. It has a register of its own, with a picture of the bare upper board as the frame and the same rules.

Pixel reads by independent readers who were given the pictures in enlarged tiles with a pixel grid, a list of parts and key pictures with their names, and saw no table or definition data. Each page had its own reader or was read apart from the others. Reads named middle are the midpoint of two reads of one reader: the two ends of a roll-under's arm, or the popper's two slots.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `prototype-front` | upper board of the prototype with its parts, lit | 59 | 0.0148 | 0.0153 |
| `prototype-rear` | wired rear side of the prototype's upper board | 52 | 0.015 | 0.0157 |
| `stripped-board` | upper board of a production machine with its parts taken off | 88 | 0.0096 | 0.0104 |
| `upper-picture` | the table's upper playfield picture: a picture of a real upper board | frame | - | - |
| `upper-solenoid-drawing` | manual PDF 62 (printed 59), upper solenoid drawing | 81 | 0.0123 | 0.014 |
| `upper-switch-drawing` | manual PDF 61 (printed 58), upper switch drawing | 79 | 0.0114 | 0.0117 |

One coordinate space holds both boards, so the upper one is projected on to the lower: `x` is the part's fraction of the upper board's own width and `y` is 0, the rear edge. How far down the board a part is, as a share of the board's height from its top edge, is in the table below and in the device's note. Two machines show that the widths match. On a photograph of the prototype with 37 known parts of the lower and 22 of the upper board, the ends of the upper board's foot lie 0.004 and 0.003 from the lower board's edges and no part of the upper board is more than 0.019 from its place. On a photograph of a production machine the ends of the foot lie -0.008 and -0.009 away. That picture shows only 6 known parts of the lower board, one of which decides how upright the upper one comes out: its top corner lies 0.042 off with it and less than 0.01 without it, so only the foot counts there. The board's foot stands about 0.04 of the playfield's length in front of the rear edge, and the board leans back.

Both focal lengths come from the pictures' EXIF data: 35 mm on a 35 mm film's diagonal for prototype-front, which is 1.011 lengths of its long side, and 44 mm, 1.222 lengths, for production-before. prototype-front was cut from 2448 to 1947 pixels in width; the camera's centre that fits the reads best lies where a cut of 501 pixels from the left puts it.

| Placement | x | Down the board |
| --- | ---: | ---: |
| `lamp.matrix-17.emitter.2` | 0.427 | 0.154 |
| `lamp.matrix-18.emitter.2` | 0.54 | 0.186 |
| `lamp.matrix-19.emitter.2` | 0.497 | 0.183 |
| `lamp.matrix-20.emitter.2` | 0.459 | 0.614 |
| `lamp.matrix-21.emitter.2` | 0.802 | 0.597 |
| `lamp.matrix-22.emitter.2` | 0.833 | 0.636 |
| `lamp.matrix-23.emitter.3` | 0.638 | 0.723 |
| `lamp.matrix-24.emitter.3` | 0.379 | 0.091 |
| `lamp.matrix-25.emitter.1` | 0.738 | 0.266 |
| `lamp.matrix-26.emitter.1` | 0.733 | 0.18 |
| `lamp.matrix-27.emitter.1` | 0.809 | 0.184 |
| `lamp.matrix-28.emitter.1` | 0.767 | 0.14 |
| `lamp.matrix-29.emitter.1` | 0.881 | 0.265 |
| `lamp.matrix-30.emitter.1` | 0.892 | 0.094 |
| `lamp.matrix-31.emitter.1` | 0.977 | 0.307 |
| `lamp.matrix-32.emitter.1` | 0.927 | 0.147 |
| `lamp.matrix-37.emitter.2` | 0.535 | 0.513 |
| `lamp.matrix-47.emitter.2` | 0.776 | 0.503 |
| `lamp.matrix-48.emitter.2` | 0.452 | 0.548 |
| `lamp.matrix-49.emitter.2` | 0.667 | 0.561 |
| `lamp.matrix-50.emitter.2` | 0.291 | 0.074 |
| `lamp.matrix-56.emitter.1` | 0.267 | 0.309 |
| `solenoid.3.effect.1` | 0.263 | 0.532 |
| `solenoid.5.effect.1` | 0.64 | 0.775 |
| `solenoid.6.effect.1` | 0.697 | 0.457 |
| `solenoid.11.emitter.1` | 0.699 | 0.056 |
| `solenoid.11.emitter.2` | 0.965 | 0.059 |
| `solenoid.11.emitter.3` | 0.463 | 0.065 |
| `solenoid.11.emitter.4` | 0.624 | 0.158 |
| `solenoid.11.emitter.5` | 0.309 | 0.114 |
| `solenoid.11.emitter.6` | 0.2 | 0.11 |
| `solenoid.11.emitter.7` | 0.111 | 0.122 |
| `solenoid.11.emitter.8` | 0.039 | 0.336 |
| `solenoid.11.emitter.9` | 0.627 | 0.386 |
| `solenoid.11.emitter.10` | 0.626 | 0.418 |
| `solenoid.11.emitter.11` | 0.796 | 0.42 |
| `solenoid.11.emitter.12` | 0.948 | 0.43 |
| `solenoid.11.emitter.13` | 0.867 | 0.542 |
| `solenoid.11.emitter.14` | 0.893 | 0.573 |
| `solenoid.11.emitter.15` | 0.928 | 0.712 |
| `solenoid.11.emitter.16` | 0.958 | 0.7 |
| `solenoid.11.emitter.17` | 0.246 | 0.751 |
| `solenoid.11.emitter.18` | 0.282 | 0.776 |
| `solenoid.13.effect.1` | 0.16 | 0.957 |
| `solenoid.15.effect.1` | 0.157 | 0.366 |
| `solenoid.29.emitter.2` | 0.653 | 0.063 |
| `solenoid.30.emitter.2` | 0.623 | 0.124 |
| `switch.matrix-42.sensor.1` | 0.683 | 0.142 |
| `switch.matrix-43.sensor.2` | 0.797 | 0.236 |
| `switch.matrix-44.sensor.2` | 0.714 | 0.109 |
| `switch.matrix-47.sensor.2` | 0.964 | 0.364 |
| `switch.matrix-48.sensor.2` | 0.904 | 0.202 |
| `switch.matrix-49.sensor.1` | 0.757 | 0.319 |
| `switch.matrix-50.sensor.1` | 0.64 | 0.775 |
| `switch.matrix-51.sensor.1` | 0.16 | 0.957 |
| `switch.matrix-52.sensor.1` | 0.257 | 0.154 |
| `switch.matrix-53.sensor.1` | 0.42 | 0.505 |
| `switch.matrix-54.sensor.1` | 0.912 | 0.436 |
| `switch.matrix-55.sensor.1` | 0.546 | 0.057 |
| `switch.matrix-56.sensor.1` | 0.689 | 0.507 |
| `switch.matrix-57.sensor.1` | 0.872 | 0.318 |
| `switch.matrix-58.sensor.1` | 0.971 | 0.097 |
| `switch.matrix-59.sensor.1` | 0.33 | 0.722 |
| `switch.matrix-60.sensor.1` | 0.403 | 0.591 |
| `switch.matrix-61.sensor.1` | 0.837 | 0.561 |
| `switch.matrix-62.sensor.1` | 0.868 | 0.601 |
| `switch.matrix-63.sensor.1` | 0.17 | 0.436 |
| `switch.matrix-64.sensor.1` | 0.263 | 0.532 |

## Parts above the lower playfield

Spinners, the ramp's flashers, gate and switches, and three standup targets cannot be placed by a flat fit. Cameras fitted to inserts of the lower playfield place them from two or three photographs of two machines. Table objects that show the same part check the cameras. *Mixed* is the largest move of the part over every mixture of two independent readings and every lens tried, and has to stay within 0.025; *worst* moves all reads in the worst directions at once.

Two independent readers read the raised parts on tiles of the three photographs, without table or definition data; the controls are the means of their reads of the inserts, on prototype-assembled a third reader's. They may differ by up to 9 pixels there.

prototype-assembled keeps its full height of 3264 pixels and names its lens in its EXIF data: 37 mm on a 35 mm film's diagonal, which is 1.072 lengths of its long side. It looks almost straight down, so its controls alone cannot tell the lens from the distance.

| Part | x | y | Photographs | Mixed | Worst | Table object |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| eject-center | 0.576 | 0.17 | 2 | 0.004 | 0.008 | eject-center, 0.009 away |
| ramp-dome-1 | 0.132 | 0.338 | 3 | 0.007 | 0.011 | flashercap6, 0.01 away |
| ramp-dome-2 | 0.186 | 0.222 | 3 | 0.005 | 0.007 | - |
| ramp-dome-3 | 0.326 | 0.148 | 3 | 0.007 | 0.008 | - |
| ramp-dome-4 | 0.785 | 0.132 | 3 | 0.01 | 0.014 | flashercap3, 0.025 away |
| ramp-dome-5 | 0.881 | 0.234 | 3 | 0.005 | 0.009 | flashercap1, 0.022 away |
| ramp-dome-6 | 0.811 | 0.373 | 3 | 0.007 | 0.011 | flashercap2, 0.018 away |
| ramp-entrance-gate | 0.853 | 0.432 | 3 | 0.006 | 0.011 | - |
| ramp-exit-front | 0.053 | 0.367 | 2 | 0.006 | 0.008 | Switch_35, 0.02 away |
| ramp-exit-rear | 0.052 | 0.312 | 2 | 0.006 | 0.008 | Switch_26, 0.008 away |
| spinner-left | 0.284 | 0.222 | 2 | 0.003 | 0.008 | Spinner_21, 0.02 away |
| spinner-right | 0.71 | 0.392 | 2 | 0.005 | 0.014 | Spinner_22, 0.008 away |
| target-38 | 0.384 | 0.315 | 2 | 0.004 | 0.008 | - |
| target-39 | 0.44 | 0.307 | 2 | 0.006 | 0.008 | - |
| target-40 | 0.593 | 0.368 | 3 | 0.003 | 0.006 | - |

## What the positions stand for

- `lamp.matrix-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-2`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-3`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-5`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-6`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-7`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-8`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-9`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-10`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-11`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-12`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-13`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-14`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-15`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-16`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-17`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-18`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-19`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-20`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-21`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-22`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-23`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-24`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-25`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-26`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-27`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-28`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-29`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-30`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-31`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-32`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-33`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-34`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-35`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-36`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-37`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-38`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-39`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-40`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-41`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-42`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-43`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-44`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-45`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-46`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-47`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-48`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-49`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-50`: the insert; its bulb stands in a socket below it, first on the lower and then on the upper playfield.
- `lamp.matrix-51`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-52`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-53`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-54`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-55`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-56`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-57`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-58`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-59`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-60`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-61`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-62`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-63`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-64`: the insert; its bulb stands in a socket below it.
- `solenoid.1`: the left end of the ball trough's slot, where the kicker strikes the drained ball; the slot ends past the front edge of the table's picture.
- `solenoid.2`: the right end of the ball trough's slot, where the feeder throws the ball into the shooter lane; the coil hangs below the playfield.
- `solenoid.3`: midway between the two slots of the ball popper; the coil is behind the board.
- `solenoid.4`: the slot of the ball cannon; the coil hangs below the playfield.
- `solenoid.5`: the hole of the pop-up post; the coil is behind the board.
- `solenoid.6`: the slot of the kicker in the Freestyle area; the coil is behind the board.
- `solenoid.8`: the eject hole; its mechanism hangs below the playfield.
- `solenoid.10`: first the thirty-four lamp sockets of the lower playfield, then the bulb in each jet bumper.
- `solenoid.11`: the eighteen lamp sockets of the upper playfield.
- `solenoid.13`: the foot of the lifter's slot, where the magnet at the end of the carrier tube picks the ball up; the magnet travels with the carrier.
- `solenoid.14`: the coil of the kickback at the foot of the left outlane, as the manual's two drawings outline it.
- `solenoid.15`: the top of the slot along which the motor moves the carrier; the motor is behind the upper left part of the board.
- `solenoid.16`: the eject hole; its mechanism hangs below the playfield.
- `solenoid.17`: the middle of the jet bumper.
- `solenoid.18`: the slot of the slingshot's kicker arm.
- `solenoid.19`: the middle of the jet bumper.
- `solenoid.20`: the slot of the slingshot's kicker arm.
- `solenoid.21`: the middle of the jet bumper.
- `solenoid.25`: the insert of lamp 13, under which the flash bulb stands too.
- `solenoid.26`: the insert of lamp 22, under which the flash bulb stands too.
- `solenoid.27`: first the insert of lamp 8, under which the flash bulb stands too, then the top of the red cap on the ramp's flange, whose bulb stands below it.
- `solenoid.28`: first the speedometer's insert, then the top of the red cap on the ramp's flange, whose bulb stands below it.
- `solenoid.29`: first the top of the red cap on the ramp's flange, whose bulb stands below it, then the socket on the upper playfield.
- `solenoid.30`: first the top of the red cap on the ramp's flange, whose bulb stands below it, then the socket on the upper playfield.
- `solenoid.31`: first the tachometer's insert, then the top of the red cap on the ramp's flange, whose bulb stands below it.
- `solenoid.32`: first the insert in front of the captive ball, then the top of the red cap on the ramp's flange, whose bulb stands below it.
- `switch.matrix-2`: the middle of the switch's long straight leaf, below the front left corner of the lower playfield.
- `switch.matrix-9`: the left end of the ball trough's slot, over which the switch's lever reaches; the slot ends past the front edge of the table's picture.
- `switch.matrix-10`: the end of the switch's long wire in the ball trough's slot, below the playfield.
- `switch.matrix-11`: the slot in the switch plate below the ball trough through which the switch's wire passes.
- `switch.matrix-12`: the slot in the switch plate below the ball trough through which the switch's wire passes.
- `switch.matrix-13`: the eject hole; its mechanism hangs below the playfield.
- `switch.matrix-14`: the slot of the rollover's wire.
- `switch.matrix-15`: the slot of the rollover's wire.
- `switch.matrix-16`: the slot of the rollover's wire.
- `switch.matrix-17`: the eject hole; its mechanism hangs below the playfield.
- `switch.matrix-18`: the face of the standup target.
- `switch.matrix-19`: the slot of the rollover's wire.
- `switch.matrix-20`: the slot of the rollover's wire.
- `switch.matrix-21`: the middle of the spinner's bracket; the switch sits at its end.
- `switch.matrix-22`: the middle of the spinner's bracket; the switch sits at its end.
- `switch.matrix-23`: the slot of the rollover's wire.
- `switch.matrix-24`: the slot of the rollover's wire.
- `switch.matrix-26`: the point where the switch's lever leaves its body, at the outer wall of the ramp along the left side.
- `switch.matrix-27`: the middle of the jet bumper.
- `switch.matrix-28`: the middle of the jet bumper.
- `switch.matrix-29`: the middle of the jet bumper.
- `switch.matrix-30`: the slot of the slingshot's kicker arm; the two leaf switches stand beside it.
- `switch.matrix-31`: the slot of the slingshot's kicker arm; the two leaf switches stand beside it.
- `switch.matrix-32`: the slot of the rollover's wire.
- `switch.matrix-33`: the middle of the gate's bracket across the ramp's entrance.
- `switch.matrix-35`: the point where the switch's lever leaves its body, at the outer wall of the ramp along the left side.
- `switch.matrix-36`: the slot of the ball cannon.
- `switch.matrix-37`: the slot of the standup target in the board.
- `switch.matrix-38`: the face of the standup target.
- `switch.matrix-39`: the face of the standup target.
- `switch.matrix-40`: the face of the standup target.
- `switch.matrix-41`: the face of the standup target.
- `switch.matrix-42`: the face of the standup target.
- `switch.matrix-43`: first the face of the standup target on the lower playfield, then the slot of the standup target in the board on the upper one.
- `switch.matrix-44`: the face of the standup target, first on the lower and then on the upper playfield.
- `switch.matrix-45`: the face of the standup target.
- `switch.matrix-46`: the face of the standup target.
- `switch.matrix-47`: the slot of the standup target in the board, first on the lower and then on the upper playfield.
- `switch.matrix-48`: the slot of the standup target in the board, first on the lower and then on the upper playfield.
- `switch.matrix-49`: the slot of the standup target in the board.
- `switch.matrix-50`: the hole of the pop-up post, which keeps the switch closed while it is down; the switch itself is on the bracket behind the board.
- `switch.matrix-51`: the foot of the lifter's slot, where the carrier closes the switch.
- `switch.matrix-52`: the slot of the switch's wire in the tunnel or mouse hole.
- `switch.matrix-53`: the middle of the swinging arm of the roll-under.
- `switch.matrix-54`: the middle of the swinging arm of the roll-under.
- `switch.matrix-55`: the slot of the standup target in the board.
- `switch.matrix-56`: the slot of the standup target in the board.
- `switch.matrix-57`: the slot of the standup target in the board.
- `switch.matrix-58`: the slot of the standup target in the board.
- `switch.matrix-59`: the slot of the switch's wire in the tunnel or mouse hole.
- `switch.matrix-60`: the slot of the standup target in the board.
- `switch.matrix-61`: the face of the standup target.
- `switch.matrix-62`: the face of the standup target.
- `switch.matrix-63`: the switch's lever at the lifter's slot, behind the board.
- `switch.matrix-64`: midway between the two slots of the ball popper.

## Extrapolated placements

- `solenoid.1.effect.1`: extrapolated from photographs of two boards that agree within 0.0114 (bare-board-scan: 0.0421 beyond its controls, 8 controls held out over 0.1541, worst error 0.0024; board-without-print: 0.0447 beyond its controls, 2 controls held out over 0.165, worst error 0.0102).
- `solenoid.10.emitter.1`: extrapolated from photographs of two boards that agree within 0.0075 (bare-board-scan: 0.0363 beyond its controls, 2 controls held out over 0.0791, worst error 0.001; board-without-print: 0.0359 beyond its controls, 2 controls held out over 0.0791, worst error 0.0094).
- `solenoid.10.emitter.2`: extrapolated from photographs of two boards that agree within 0.0078 (bare-board-scan: 0.0648 beyond its controls, 8 controls held out over 0.135, worst error 0.001; board-without-print: 0.0732 beyond its controls, 6 controls held out over 0.1465, worst error 0.0097).
- `solenoid.11.emitter.16`: extrapolated from photographs of two boards that agree within 0.0014 (stripped-board: 0.0042 beyond its controls, 2 controls held out over 0.0458, worst error 0.0082; prototype-front: 0.0124 beyond its controls, 2 controls held out over 0.1114, worst error 0.0025).
- `solenoid.13.effect.1`: extrapolated from photographs of two boards that agree within 0.0017 (stripped-board: 0.1622 beyond its controls, 20 controls held out over 0.3325, worst error 0.01; prototype-front: 0.2152 beyond its controls, 18 controls held out over 0.4347, worst error 0.0103).
- `solenoid.16.effect.1`: extrapolated from photographs of two boards that agree within 0.0082 (bare-board-scan: 0.0298 beyond its controls, 5 controls held out over 0.0906, worst error 0.0016; board-without-print: 0.0298 beyond its controls, 5 controls held out over 0.101, worst error 0.0059).
- `switch.matrix-9.sensor.1`: extrapolated from photographs of two boards that agree within 0.0114 (bare-board-scan: 0.0421 beyond its controls, 8 controls held out over 0.1541, worst error 0.0024; board-without-print: 0.0447 beyond its controls, 2 controls held out over 0.165, worst error 0.0102).
- `switch.matrix-12.sensor.1`: extrapolated from photographs of two boards that agree within 0.0071 (prototype-underside: 0.0091 beyond its controls, 2 controls held out over 0.165, worst error 0.0133; production-underside: 0.0091 beyond its controls, 2 controls held out over 0.165, worst error 0.0086).
- `switch.matrix-13.sensor.1`: extrapolated from photographs of two boards that agree within 0.0082 (bare-board-scan: 0.0298 beyond its controls, 5 controls held out over 0.0906, worst error 0.0016; board-without-print: 0.0298 beyond its controls, 5 controls held out over 0.101, worst error 0.0059).
- `switch.matrix-19.sensor.1`: extrapolated from photographs of two boards that agree within 0.0102 (bare-board-scan: 0.0718 beyond its controls, 18 controls held out over 0.1542, worst error 0.0027; board-without-print: 0.165 beyond its controls, 38 controls held out over 0.3302, worst error 0.0092).
- `switch.matrix-51.sensor.1`: extrapolated from photographs of two boards that agree within 0.0017 (stripped-board: 0.1622 beyond its controls, 20 controls held out over 0.3325, worst error 0.01; prototype-front: 0.2152 beyond its controls, 18 controls held out over 0.4347, worst error 0.0103).

## Measured past the front edge

- `solenoid.1.effect.1`: measured at y 1.006, recorded at 1.
- `switch.matrix-9.sensor.1`: measured at y 1.006, recorded at 1.

## Where a source differs

- `solenoid.4`: The manual's two drawings show the hole 0.023 farther to the rear.
- `solenoid.28`: The manual's drawing puts the circle of the ramp flasher at (0.216, 0.196), 0.04 to the right and rear of the cap on the photographs of two machines.
- `solenoid.15`: The drawing and a photograph of the prototype's rear show the motor itself left of the slot, at 0.12 of the board's width and 0.19 of its height.
- `switch.matrix-2`: The weight on its other leaf swings; two photographs show it 0.025 apart.
- `switch.matrix-9`: The manual's drawings mark the device at a small circle 0.04 in front of the slot's end.
- `switch.matrix-26`: The manual's drawing puts its mark at (0.061, 0.292).
- `switch.matrix-33`: The leader on the manual's drawing ends at (0.903, 0.454), right of the gate.
- `switch.matrix-50`: The leader on the manual's drawing ends at the insert of lamp 71, 0.05 of the board's height above the hole.
- `switch.matrix-51`: On one photograph of the prototype's rear the lower switch's lever stands 0.016 to the right and higher up the slot, 0.71 of the way down the board.
- `switch.matrix-10`: The numbers 10, 11 and 12 on the manual's drawing run the other way than in its own list, which calls 10 the right one; the list fits the photographs.
