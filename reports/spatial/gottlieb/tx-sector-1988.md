# TX-Sector (Gottlieb 1988) spatial audit

31 switches, 39 lamps and 8 coils have one placement each, except `coil.lower-left-hole-and-right-teleport-flash-circuit` with 3 and `coil.lower-right-hole-and-right-ramp-flash-circuit` with 3 and `coil.top-left-hole-and-left-teleport-flash-circuit` with 3 and `coil.top-right-hole-and-left-ramp-flash-circuit` with 3 and `lamp.left-spinner-and-return` with 2 and `lamp.lock` with 2 and `lamp.right-spinner-and-return` with 2 and `lamp.shoot-again` with 2 and `switch.outside-rollovers` with 2 and `switch.parallel-rubber-and-kicking-target-scoring-contacts` with 7, 97 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a flat picture of the whole board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.0125 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Every picture was read from enlarged, gridded tiles by readers who were given neutral names and descriptions of the features to look for, and neither the table positions nor another reader's result.

Each fitted part was then resampled from every photograph into the playfield frame and looked at beside its read.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-top-a` | Pinside image 2540964: a stripped board from above | 65 | 0.0103 | 0.0128 |
| `bare-top-b` | Pinside image 1398190: another stripped board from above | 65 | 0.0071 | 0.0077 |
| `bare-top-c` | Pinside image 2376349: the rear of an unused board from above | 37 | 0.0076 | 0.0111 |
| `bare-underside-d` | Pinside image 535417: a stripped board from below | 61 | 0.0076 | 0.0087 |
| `drawing` | manual PDF page 54, folio 48: playboard drawing with lamps, switches and solenoids | 46 | 0.0102 | 0.0131 |
| `playfield-picture` | the retained table's playfield picture TXplayfieldNEW.png | frame | - | - |
| `targets-down-f` | Pinside image 970351: the rear of a machine from above, ramps off, drop targets down | 35 | 0.0066 | 0.0105 |
| `underside-e` | Pinside image 981794: a board from below with its sockets and ground braid and without its wiring | 63 | 0.0101 | 0.0108 |
| `underside-e-front` | the front half of the same picture, with its own fit | 42 | 0.0066 | 0.0078 |

## Projections

- `coil.ball-release.ballrelease`: the cut-out at the shooter end of the trough, where the coil's arm pushes the ball out.
- `lamp.shoot-again.emitter.1`: the two inserts, the left one first; a bulb stands below each.
- `lamp.shoot-again.emitter.2`: the two inserts, the left one first; a bulb stands below each.
- `lamp.top-left-pop-bumper-lamp.l5`: the pop bumper's centre; the bulb is in the bumper's body.
- `lamp.top-right-pop-bumper-lamp.l6`: the pop bumper's centre; the bulb is in the bumper's body.
- `lamp.bottom-pop-bumper-lamp.l7`: the pop bumper's centre; the bulb is in the bumper's body.
- `lamp.teleport-to-capture.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shoot-to-release.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.warning-rollover-drop-target.emitter.1`: the round hole beside the rollover drop target in which the bulb stands behind its warning shield; the board has no insert for it.
- `coil.rollover-drop-target-trip.sw42`: the drop target that it trips; the coil is below the board.
- `lamp.mega-level-1.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.mega-level-2.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.mega-level-3.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.mega-level-4.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.mega-level-5.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.mega-level-6.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.mega-level-7.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.mega-level-8.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.mega-level-9.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.lock.emitter.1`: the two sockets at the rear edge of the long insert, the left one first; their bulbs reach below it.
- `lamp.lock.emitter.2`: the two sockets at the rear edge of the long insert, the left one first; their bulbs reach below it.
- `lamp.top-bank-multiplier-1x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.top-bank-multiplier-2x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.top-bank-multiplier-3x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-bank-multiplier-1x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-bank-multiplier-2x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-bank-multiplier-3x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-ramp-tele.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-ramp-port.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-ramp-tele.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-ramp-port.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.top-right-hole-tele.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.top-right-hole-port.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-spot-extra-ball.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-spot-extra-ball.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-spot-special.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-spot-special.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-spot-advance.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-spinner-and-return.emitter.1`: the insert in front of the spinner and the one at the return lane; a bulb stands below each.
- `lamp.left-spinner-and-return.emitter.2`: the insert in front of the spinner and the one at the return lane; a bulb stands below each.
- `lamp.right-spot-advance.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-spinner-and-return.emitter.1`: the insert in front of the spinner and the one at the return lane; a bulb stands below each.
- `lamp.right-spinner-and-return.emitter.2`: the insert in front of the spinner and the one at the return lane; a bulb stands below each.
- `coil.top-left-hole-and-left-teleport-flash-circuit.kickertre`: first the hole that the coil empties, where the coil acts, then the holes of the screws that fix the two bulb brackets under the dome, the standing one first. The bulbs themselves stand a little way off the screws.
- `coil.top-left-hole-and-left-teleport-flash-circuit.flash-1`: first the hole that the coil empties, where the coil acts, then the holes of the screws that fix the two bulb brackets under the dome, the standing one first. The bulbs themselves stand a little way off the screws.
- `coil.top-left-hole-and-left-teleport-flash-circuit.flash-2`: first the hole that the coil empties, where the coil acts, then the holes of the screws that fix the two bulb brackets under the dome, the standing one first. The bulbs themselves stand a little way off the screws.
- `coil.lower-left-hole-and-right-teleport-flash-circuit.kickertre1`: first the hole that the coil empties, where the coil acts, then the holes of the screws that fix the two bulb brackets under the dome, the standing one first. The bulbs themselves stand a little way off the screws.
- `coil.lower-left-hole-and-right-teleport-flash-circuit.flash-1`: first the hole that the coil empties, where the coil acts, then the holes of the screws that fix the two bulb brackets under the dome, the standing one first. The bulbs themselves stand a little way off the screws.
- `coil.lower-left-hole-and-right-teleport-flash-circuit.flash-2`: first the hole that the coil empties, where the coil acts, then the holes of the screws that fix the two bulb brackets under the dome, the standing one first. The bulbs themselves stand a little way off the screws.
- `coil.right-four-target-bank-reset.effect.1`: the middle of the bank's slot; the reset coil hangs below it and lifts all four targets at once.
- `coil.top-four-target-bank-reset.effect.1`: the middle of the bank's slot; the reset coil hangs below it and lifts all four targets at once.
- `coil.top-right-hole-and-left-ramp-flash-circuit.kickerpassagebottom`: first the hole that the coil empties, where the coil acts, then the two holes in the board under the ramp, the rear one first, in which its bulbs stand.
- `coil.top-right-hole-and-left-ramp-flash-circuit.flash-1`: first the hole that the coil empties, where the coil acts, then the two holes in the board under the ramp, the rear one first, in which its bulbs stand.
- `coil.top-right-hole-and-left-ramp-flash-circuit.flash-2`: first the hole that the coil empties, where the coil acts, then the two holes in the board under the ramp, the rear one first, in which its bulbs stand.
- `coil.lower-right-hole-and-right-ramp-flash-circuit.kickerpassagebottom1`: first the hole that the coil empties, where the coil acts, then the two holes in the board under the ramp, the rear one first, in which its bulbs stand.
- `coil.lower-right-hole-and-right-ramp-flash-circuit.flash-1`: first the hole that the coil empties, where the coil acts, then the two holes in the board under the ramp, the rear one first, in which its bulbs stand.
- `coil.lower-right-hole-and-right-ramp-flash-circuit.flash-2`: first the hole that the coil empties, where the coil acts, then the two holes in the board under the ramp, the rear one first, in which its bulbs stand.
- `coil.rollover-drop-target-reset.sw42`: the drop target that it raises; the coil hangs below the board.
- `coil.outhole.drain`: the outhole, where the coil's arm strikes the ball.
- `switch.left-return-rollover.sw35`: the slot of the rollover's wire.
- `switch.right-return-rollover.sw36`: the slot of the rollover's wire.
- `switch.top-drop-target-1.sw40`: the drop target in its slot, seen with the targets down; the contact that reads it is on the bank below the board.
- `switch.right-drop-target-1.sw41`: the drop target in its slot, seen with the targets down; the contact that reads it is on the bank below the board.
- `switch.rollover-drop-target.sw42`: the rollover drop target in its slot; the contact that reads it is on the assembly below the board.
- `switch.left-ramp-rollunder.sw43`: the round hole in the board through which the switch's wire reaches up into the ball's path; the switch itself is below the board.
- `switch.right-ramp-rollunder.sw44`: the round hole in the board through which the switch's wire reaches up into the ball's path; the switch itself is below the board.
- `switch.top-left-hole.kickertre`: the capture hole; the switch's arm reaches into it from the kicker assembly below the board.
- `switch.outside-rollovers.sw46l`: the slot of the rollover's wire.
- `switch.outside-rollovers.sw46r`: the slot of the rollover's wire.
- `switch.top-drop-target-2.sw50`: the drop target in its slot, seen with the targets down; the contact that reads it is on the bank below the board.
- `switch.right-drop-target-2.sw51`: the drop target in its slot, seen with the targets down; the contact that reads it is on the bank below the board.
- `switch.top-left-pop-bumper.bumper2`: the pop bumper's centre.
- `switch.left-spot-target.sw53`: the slot of the spot target; its contacts stand behind it in the same slot.
- `switch.right-spot-target.sw54`: the slot of the spot target; its contacts stand behind it in the same slot.
- `switch.lower-left-hole.kickertre1`: the capture hole; the switch's arm reaches into it from the kicker assembly below the board.
- `switch.trough-number-2.sensor.1`: the inner fixing screw of the switch below the board. Its blade runs about 0.08 of the width to the left from there and ends at the slot of the trough, which the second ball presses.
- `switch.tilt.playboard-contact`: the fixing screw of the playboard contact, a weighted leaf switch below the board. The plumb-bob and ball-roll contacts are in the cabinet and have no placement.
- `switch.top-drop-target-3.sw60`: the drop target in its slot, seen with the targets down; the contact that reads it is on the bank below the board.
- `switch.right-drop-target-3.sw61`: the drop target in its slot, seen with the targets down; the contact that reads it is on the bank below the board.
- `switch.top-right-pop-bumper.bumper3`: the pop bumper's centre.
- `switch.shooter-ramp-rollunder.sw63`: the round hole in the board through which the switch's wire reaches up into the ball's path; the switch itself is below the board.
- `switch.top-spot-target.sw64`: the slot of the spot target; its contacts stand behind it in the same slot.
- `switch.top-right-hole.kickerpassagebottom`: the capture hole; the switch's arm reaches into it from the kicker assembly below the board.
- `switch.outhole.drain`: the outhole.
- `switch.top-drop-target-4.sw70`: the drop target in its slot, seen with the targets down; the contact that reads it is on the bank below the board.
- `switch.right-drop-target-4.sw71`: the drop target in its slot, seen with the targets down; the contact that reads it is on the bank below the board.
- `switch.bottom-pop-bumper.bumper1`: the pop bumper's centre.
- `switch.left-spinner.sw73`: the hole in the board through which the spinner's wire works its switch below.
- `switch.right-spinner.sw74`: the hole in the board through which the spinner's wire works its switch below.
- `switch.lower-right-hole.kickerpassagebottom1`: the capture hole; the switch's arm reaches into it from the kicker assembly below the board.
- `switch.parallel-rubber-and-kicking-target-scoring-contacts.sensor.1`: the seven scoring contacts: the left and the right kicking rubber, the left and the right kicking target, the bays behind the top and the right bank in which the banks' rubber switches stand, and the hole of the top right rubber switch. The contacts themselves stand beside or behind these openings.
- `switch.parallel-rubber-and-kicking-target-scoring-contacts.sensor.2`: the seven scoring contacts: the left and the right kicking rubber, the left and the right kicking target, the bays behind the top and the right bank in which the banks' rubber switches stand, and the hole of the top right rubber switch. The contacts themselves stand beside or behind these openings.
- `switch.parallel-rubber-and-kicking-target-scoring-contacts.sensor.3`: the seven scoring contacts: the left and the right kicking rubber, the left and the right kicking target, the bays behind the top and the right bank in which the banks' rubber switches stand, and the hole of the top right rubber switch. The contacts themselves stand beside or behind these openings.
- `switch.parallel-rubber-and-kicking-target-scoring-contacts.sensor.4`: the seven scoring contacts: the left and the right kicking rubber, the left and the right kicking target, the bays behind the top and the right bank in which the banks' rubber switches stand, and the hole of the top right rubber switch. The contacts themselves stand beside or behind these openings.
- `switch.parallel-rubber-and-kicking-target-scoring-contacts.sensor.5`: the seven scoring contacts: the left and the right kicking rubber, the left and the right kicking target, the bays behind the top and the right bank in which the banks' rubber switches stand, and the hole of the top right rubber switch. The contacts themselves stand beside or behind these openings.
- `switch.parallel-rubber-and-kicking-target-scoring-contacts.sensor.6`: the seven scoring contacts: the left and the right kicking rubber, the left and the right kicking target, the bays behind the top and the right bank in which the banks' rubber switches stand, and the hole of the top right rubber switch. The contacts themselves stand beside or behind these openings.
- `switch.parallel-rubber-and-kicking-target-scoring-contacts.sensor.7`: the seven scoring contacts: the left and the right kicking rubber, the left and the right kicking target, the bays behind the top and the right bank in which the banks' rubber switches stand, and the hole of the top right rubber switch. The contacts themselves stand beside or behind these openings.

## Extrapolated placements

- `coil.ball-release.ballrelease`: extrapolated from photographs of two boards that agree within 0.0009 (bare-top-a: 0.1036 beyond its controls, 12 controls held out over 0.2128, worst error 0.0091; bare-underside-d: 0.1036 beyond its controls, 11 controls held out over 0.2128, worst error 0.0077).

## General illumination

`gi.playboard-illumination` has 9 more placements, all `validated`: the nine holes without an insert that no other circuit uses; a socket stands below each.

- `gi.playboard-illumination.socket-1` (0.946, 0.08): `gi-hole-right-rear`.
- `gi.playboard-illumination.socket-2` (0.787, 0.217): `gi-hole-right-spinner`.
- `gi.playboard-illumination.socket-3` (0.392, 0.245): `gi-hole-left-spinner`.
- `gi.playboard-illumination.socket-4` (0.105, 0.277): `gi-hole-left-ramp`.
- `gi.playboard-illumination.socket-5` (0.654, 0.376): `gi-hole-right-ramp`.
- `gi.playboard-illumination.socket-6` (0.841, 0.531): `gi-hole-right-target`.
- `gi.playboard-illumination.socket-7` (0.068, 0.534): `gi-hole-left-target`.
- `gi.playboard-illumination.socket-8` (0.189, 0.675): `gi-hole-left-slingshot`.
- `gi.playboard-illumination.socket-9` (0.724, 0.672): `gi-hole-right-slingshot`.

## Lamps of the plastic ramp

16 more placements belong to the fifteen lamps on the plastic ramp and the dome at its corner. They stand above the board, so no bare board shows them. Each takes its place from the one playboard drawing of the manual, which draws the lamp itself; the drawing's controls enclose all of them. 10 photographs of four machines check that: a camera is fitted to each, two readers read every lamp without seeing the other's reads, and the place where the sight lines meet has to lie within 0.02 of the drawn one. All placements are `validated`.

Lamps 17, 16 and 15 at the right end of the ramp are seen 0.010 to 0.014 nearer the rear than the manual draws them, in the same direction. That is inside the limit; the drawn places are kept.

The dome at the corner was read at two features. The foot of its coloured band is the check in the table. The centre of its top face, seen on five photographs, comes out at (0.895, 0.053), 0.006 from the drawn place, but its reads miss their common point by up to 30.5 pixels, above the limit, so it does not count. Lamp holes of three bare boards below the dome lie at (0.901, 0.057), (0.904, 0.050) and (0.901, 0.049).

One pixel limit serves all photographs. Where the photograph shows the ramp from close by, 30 pixels are about 0.01 of the board's width, and where it shows it from afar or at a low angle, up to 0.037; the limit on the place itself is the stricter one there.

Loose plastic ramps shown in one owner's posts are reproductions with sockets fitted by that owner. They were not used.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `1022240` | machine 4 | 78 | 2.1 | 6.3 |
| `1047917` | machine 2 | 46 | 1.8 | 3.7 |
| `1047918` | machine 2 | 53 | 4.0 | 15.1 |
| `1047921` | machine 2 | 101 | 1.0 | 2.6 |
| `1053255` | machine 2 | 104 | 3.2 | 8.6 |
| `2850228` | machine 3 | 38 | 1.1 | 2.2 |
| `915027` | machine 1 | 31 | 1.8 | 3.1 |
| `915031` | machine 1 | 46 | 4.3 | 9.0 |
| `915032` | machine 1 | 41 | 5.3 | 11.7 |
| `915034` | machine 1 | 29 | 1.7 | 3.9 |

| Lamp | Drawn x | Drawn y | Seen x | Seen y | Height | Photographs | Largest misfit, pixels | Offset | Worst | Mixed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| corner-dome-foot | 0.891 | 0.049 | 0.892 | 0.051 | 182 | 4 | 27.0 | 0.002 | 0.014 | 0.003 |
| ramp-lamp-15-left | 0.403 | 0.03 | 0.405 | 0.03 | 149 | 7 | 24.4 | 0.002 | 0.007 | 0.005 |
| ramp-lamp-15-rear | 0.85 | 0.074 | 0.851 | 0.075 | 193 | 5 | 24.9 | 0.002 | 0.004 | 0.003 |
| ramp-lamp-15-right | 0.893 | 0.257 | 0.9 | 0.25 | 101 | 6 | 18.7 | 0.01 | 0.013 | 0.011 |
| ramp-lamp-16-left | 0.311 | 0.027 | 0.304 | 0.025 | 134 | 8 | 14.8 | 0.007 | 0.014 | 0.01 |
| ramp-lamp-16-rear | 0.769 | 0.051 | 0.769 | 0.049 | 179 | 6 | 18.8 | 0.002 | 0.005 | 0.004 |
| ramp-lamp-16-right | 0.924 | 0.229 | 0.923 | 0.217 | 112 | 7 | 22.8 | 0.012 | 0.013 | 0.013 |
| ramp-lamp-17-left | 0.216 | 0.023 | 0.212 | 0.02 | 126 | 7 | 18.5 | 0.005 | 0.014 | 0.008 |
| ramp-lamp-17-rear | 0.681 | 0.041 | 0.677 | 0.04 | 178 | 6 | 17.8 | 0.004 | 0.008 | 0.005 |
| ramp-lamp-17-right | 0.943 | 0.196 | 0.934 | 0.185 | 124 | 7 | 22.3 | 0.014 | 0.018 | 0.016 |
| ramp-lamp-18-left | 0.125 | 0.031 | 0.12 | 0.034 | 120 | 7 | 18.6 | 0.006 | 0.011 | 0.008 |
| ramp-lamp-18-rear | 0.589 | 0.039 | 0.586 | 0.037 | 168 | 6 | 20.9 | 0.003 | 0.006 | 0.005 |
| ramp-lamp-18-right | 0.933 | 0.152 | 0.933 | 0.153 | 136 | 7 | 26.1 | 0.001 | 0.005 | 0.003 |
| ramp-lamp-19-left | 0.035 | 0.036 | 0.031 | 0.037 | 118 | 7 | 19.1 | 0.004 | 0.011 | 0.008 |
| ramp-lamp-19-rear | 0.495 | 0.035 | 0.494 | 0.034 | 163 | 8 | 28.0 | 0.001 | 0.007 | 0.004 |
| ramp-lamp-19-right | 0.907 | 0.11 | 0.906 | 0.11 | 153 | 7 | 27.7 | 0.001 | 0.005 | 0.004 |

"Worst" is the largest distance of a lamp from its recorded place when its reads all move by the largest difference between the two readers, and every photograph takes any lens that its controls allow. "Mixed" is the same over every mixture of the two readers' reads. Both stay within the limit.

The focal lengths tried, in lengths of each photograph's long side: `915034` 0.785 to 0.8; `915027` 0.716 to 0.749; `915031` 0.893 to 0.93; `915032` 0.79 to 0.827; `1047921` 0.802 to 0.828; `1053255` 0.765 to 0.824; `1047917` 0.863 to 0.879; `1047918` 0.824 to 0.871; `2850228` 0.79 to 0.814; `1022240` 0.991 to 1.037. A range ends where the residual of the controls has grown by 10 %.

Other sets of photographs, with the same limit:

- All ten photographs and 915035: every lamp stays within 0.016 at worst, except the lamp 17 at the right with 0.023; the largest misfit is 66.9 pixels.
- These eleven and 1003207: the same figures, again 0.023 for the lamp 17 at the right.
- The first machine alone, five photographs: at worst 0.018 for lamps 19, 18, 17, 16 and 15 at the left and 19 and 18 at the rear, and 0.022 to 0.063 for the others.
- The second machine alone, four photographs: at worst 0.049 to 0.104 for the five lamps at the left and 0.019 for the others.
- The first and the second machine together, nine photographs: at worst 0.016, except the lamp 17 at the right with 0.022.
- The top face of the dome: 0.018 at worst and 0.009 mixed on its five photographs, 0.019 and 0.015 with 1003207 as well, 0.022 and 0.030 on 1047921 and 1047918 alone.

Not used: 1003207: it is out of focus, and a reader marked every lamp on it as uncertain.
Not used: 1053257: its controls reach only from 0.25 to 0.63 of the board's length and leave the rear without any.
Not used: 915029: too few parts of the artwork could be matched to fit a camera.
Not used: 915035: it is nearly square on to the board, so its controls leave the focal length open between 0.624 and 0.683 of the long side.
