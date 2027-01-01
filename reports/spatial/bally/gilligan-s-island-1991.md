# Gilligan's Island (Bally 1991) spatial audit

45 switches, 54 lamps and 23 coils have one placement each, except `switch.island-entrance` with 2 and `switch.left-slingshot` with 2 and `switch.right-slingshot` with 2, 125 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a cleaned picture of a bare board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers located the marks on enlarged, overlapping tiles with a pixel grid and labels, each picture by itself and without the coordinates of the table. A lane slot is given by the middle between its two ends. A target of a bank stands at an equal part of the bank's slot, and the two bulbs below one long insert at a quarter and three quarters of its length.

The reads are kept as they came in the retained folder. A second picture of another board, the factory drawings or the underside of an assembled machine repeats every position.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `blank-playfield` | IPDB 1004, image 21: an unused playfield from above | 53 | 0.0083 | 0.0098 |
| `lamp-drawing` | manual PDF 94, printed 2-35, Lamp Locations | 39 | 0.0114 | 0.0209 |
| `playfield-picture` | the table's playfield picture, a cleaned scan of a bare board | frame | - | - |
| `solenoid-drawing` | manual PDF 98, printed 2-39, Solenoid/Flasher Locations | 40 | 0.0125 | 0.0248 |
| `switch-drawing` | manual PDF 96, printed 2-37, Switch Locations | 39 | 0.0114 | 0.0236 |
| `underside-159720` | photograph sale-25-06: the front part of a wired playfield from below | 15 | 0.0182 | 0.0264 |
| `underside-224211` | photograph 224211-00: a whole wired playfield from below | 23 | 0.0099 | 0.0108 |
| `underside-topic` | photograph skipper-club-58: a whole wired playfield from below | 25 | 0.0095 | 0.0105 |

## Projections

- `lamp.outlane-bonus-ball.emitter.1`: the insert; its bulb stands below it.
- `lamp.outlane-2-million.emitter.1`: the insert; its bulb stands below it.
- `lamp.outlane-gift-of-gods.emitter.1`: the insert; its bulb stands below it.
- `lamp.outlane-500k.emitter.1`: the insert; its bulb stands below it.
- `lamp.outlane-100k.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-return-lane.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-return-lane.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-outlane.emitter.1`: the insert; its bulb stands below it.
- `lamp.lagoon-n.emitter.1`: the insert; its bulb stands below it.
- `lamp.lagoon-second-o.emitter.1`: the insert; its bulb stands below it.
- `lamp.lagoon-first-o.emitter.1`: the insert; its bulb stands below it.
- `lamp.lagoon-g.emitter.1`: the insert; its bulb stands below it.
- `lamp.lagoon-a.emitter.1`: the insert; its bulb stands below it.
- `lamp.lagoon-l.emitter.1`: the insert; its bulb stands below it.
- `lamp.top-lock-top.emitter.1`: the insert; its bulb stands below it.
- `lamp.top-lock-bottom.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-bank-left.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-bank-middle.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-bank-right.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-bank-left.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-bank-middle.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-bank-right.emitter.1`: the insert; its bulb stands below it.
- `lamp.popper-ready-top.emitter.1`: the insert; its bulb stands below it.
- `lamp.popper-ready-bottom.emitter.1`: the insert; its bulb stands below it.
- `lamp.formula-coconuts.emitter.1`: the insert; its bulb stands below it.
- `lamp.formula-bananas.emitter.1`: the insert; its bulb stands below it.
- `lamp.formula-shrunken-head.emitter.1`: the insert; its bulb stands below it.
- `lamp.formula-pineapples.emitter.1`: the insert; its bulb stands below it.
- `lamp.formula-shell.emitter.1`: the insert; its bulb stands below it.
- `lamp.formula-turtle-eggs.emitter.1`: the insert; its bulb stands below it.
- `lamp.formula-rope.emitter.1`: the insert; its bulb stands below it.
- `lamp.bonus-ball.emitter.1`: the insert; its bulb stands below it.
- `lamp.leaf-1.emitter.1`: the insert; its bulb stands below it.
- `lamp.leaf-2.emitter.1`: the insert; its bulb stands below it.
- `lamp.leaf-3.emitter.1`: the insert; its bulb stands below it.
- `lamp.leaf-4.emitter.1`: the insert; its bulb stands below it.
- `lamp.leaf-5.emitter.1`: the insert; its bulb stands below it.
- `lamp.treasure.emitter.1`: the insert; its bulb stands below it.
- `lamp.head-hunter.emitter.1`: the insert; its bulb stands below it.
- `lamp.bananas.emitter.1`: the insert; its bulb stands below it.
- `lamp.turtle-top.emitter.1`: the insert; its bulb stands below it.
- `lamp.turtle-bottom.emitter.1`: the insert; its bulb stands below it.
- `lamp.turtle-2.emitter.1`: the insert; its bulb stands below it.
- `lamp.turtle-3.emitter.1`: the insert; its bulb stands below it.
- `lamp.kona-top.emitter.1`: the insert; its bulb stands below it.
- `lamp.kona-bottom.emitter.1`: the insert; its bulb stands below it.
- `lamp.jungle-run-top.emitter.1`: the insert; its bulb stands below it.
- `lamp.jungle-run-bottom.emitter.1`: the insert; its bulb stands below it.
- `lamp.eject-kicker.emitter.1`: the insert; its bulb stands below it.
- `lamp.eject-ramp-down-200k.emitter.1`: the insert; its bulb stands below it.
- `lamp.eject-spot.emitter.1`: the insert; its bulb stands below it.
- `lamp.eject-ramp-down-100k.emitter.1`: the insert; its bulb stands below it.
- `lamp.rope-top.emitter.1`: the insert; its bulb stands below it.
- `lamp.rope-bottom.emitter.1`: the insert; its bulb stands below it.
- `solenoid.left-lock-kicker.effect.1`: the kicker at the front end of the left lock lane.
- `solenoid.island-lock-release.effect.1`: the window in the playfield below the island's edge, through which the locking pin rises into the ring under the island.
- `solenoid.outhole-kicker.effect.1`: the lower left end of the ball trough's slot, where the outhole kicker strikes a drained ball; the coil hangs below the playfield.
- `solenoid.ball-popper.effect.1`: the popper's hole; the coil hangs below it.
- `solenoid.right-slingshot.effect.1`: the slot of the kicker arm in the playfield.
- `solenoid.left-slingshot.effect.1`: the slot of the kicker arm in the playfield.
- `solenoid.kickback.effect.1`: the pocket of the kickback at the lower end of the left outlane.
- `solenoid.island-motor.effect.1`: the opening in the playfield through which the motor turns the island.
- `solenoid.ball-release.effect.1`: the upper right end of the ball trough's slot, where the ball leaves for the shooter lane; the coil hangs below the playfield.
- `solenoid.island-lock-hold.effect.1`: the window in the playfield below the island's edge, through which the locking pin rises into the ring under the island; this is the second winding of the same coil.
- `solenoid.island-light.emitter.1`: the hole in which the bulb stands.
- `solenoid.left-jet-bumper.effect.1`: the jet bumper's centre.
- `solenoid.right-jet-bumper.effect.1`: the jet bumper's centre.
- `solenoid.bottom-jet-bumper.effect.1`: the jet bumper's centre.
- `solenoid.top-eject.effect.1`: the eject hole; the coil hangs below it.
- `solenoid.island-flasher.emitter.1`: the hole in which the bulb stands.
- `solenoid.left-bank-flasher.emitter.1`: the hole in which the bulb stands.
- `solenoid.left-flipper-flasher.emitter.1`: the hole in which the bulb stands.
- `solenoid.right-flipper-flasher.emitter.1`: the hole in which the bulb stands.
- `solenoid.ramp-up.effect.1`: the slot through which the lifting crank reaches the jungle run ramp.
- `solenoid.ramp-down.effect.1`: the slot through which the lifting crank reaches the jungle run ramp.
- `solenoid.right-bank-flasher.emitter.1`: the hole in which the bulb stands.
- `solenoid.treasure-flasher.emitter.1`: the Treasure insert, which the bulb lights from below beside the lamp 56.
- `switch.trough-left.sensor.1`: the end of the switch's actuator wire, which lies along the slot of the ball trough, read from below; the ball that presses it rests a little farther left.
- `switch.trough-right.sensor.1`: the end of the switch's actuator wire in the slot of the ball trough, next to the ball release, read from below.
- `switch.outhole.sensor.1`: the tip of the switch's lever at the lower left end of the ball trough, read from below.
- `switch.left-outlane.sensor.1`: the slot of the rollover.
- `switch.left-return-lane.sensor.1`: the slot of the rollover.
- `switch.right-return-lane.sensor.1`: the slot of the rollover.
- `switch.right-outlane.sensor.1`: the slot of the rollover.
- `switch.payoff-middle-left.sensor.1`: the slot of the rollover.
- `switch.right-10-points.sensor.1`: the leaf switch's hole behind its rubber.
- `switch.left-lock.sensor.1`: the slot of the rollover in front of the left lock's kicker.
- `switch.left-standup-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.left-bank-left-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.left-bank-middle-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.left-bank-right-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.left-jet-bumper.sensor.1`: the jet bumper's centre.
- `switch.right-jet-bumper.sensor.1`: the jet bumper's centre.
- `switch.bottom-jet-bumper.sensor.1`: the jet bumper's centre.
- `switch.left-slingshot.sensor.1`: the two leaf switches of the slingshot, behind and in front of the kicker arm, the rear one first.
- `switch.left-slingshot.sensor.2`: the two leaf switches of the slingshot, behind and in front of the kicker arm, the rear one first.
- `switch.right-slingshot.sensor.1`: the two leaf switches of the slingshot, behind and in front of the kicker arm, the rear one first.
- `switch.right-slingshot.sensor.2`: the two leaf switches of the slingshot, behind and in front of the kicker arm, the rear one first.
- `switch.right-bank-left-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.right-bank-middle-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.right-bank-right-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.lagoon-n-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.lagoon-second-o-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.lagoon-first-o-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.lagoon-g-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.lagoon-a-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.lagoon-l-target.sensor.1`: the standup target's share of the slot in the playfield.
- `switch.ramp-standup-target.sensor.1`: the slot of the standup target behind the raised ramp.
- `switch.jet-10-points.sensor.1`: the leaf switch's hole behind its rubber.
- `switch.island-entrance.sensor.1`: the two rollovers at the island's entrance, the rear one first.
- `switch.island-entrance.sensor.2`: the two rollovers at the island's entrance, the rear one first.
- `switch.ramp-status.sensor.1`: the slot through which the lifting crank reaches the jungle run ramp; the microswitch is part of the same assembly below the playfield.
- `switch.left-loop.sensor.1`: the slot of the rollover.
- `switch.right-loop.sensor.1`: the slot of the rollover.
- `switch.s-turn.sensor.1`: the slot of the rollover.
- `switch.ball-popper.sensor.1`: the popper's hole.
- `switch.top-eject.sensor.1`: the eject hole, over which the switch's lever ends.
- `switch.top-right-lane.sensor.1`: the slot of the rollover.
- `switch.payoff-top-left.sensor.1`: the big hole at the left rear corner, in which the ball falls past the switch.
- `switch.lock-lane.sensor.1`: the slot of the rollover.
- `switch.wheel-lock.sensor.1`: the window in the playfield below the island's edge, through which the locking pin rises into the ring under the island; the microswitch is part of the lock below the playfield.
- `switch.wheel-opto.sensor.1`: the optical switch beside the island's shaft, through which the notched rim of the hub below the island runs.
- `switch.shooter-lane.sensor.1`: the slot of the rollover.
- `switch.top-left-loop.sensor.1`: the slot of the rollover.
- `switch.top-right-loop.sensor.1`: the slot of the rollover.

## Raised parts

5 more devices stand above the playfield. A camera is fitted to the flat inserts that each photograph shows, and a part is the point that all its photographs agree on. The switch drawing, or for the dome the table's light, gives the same part a place of its own, which has to lie within 0.04. No photograph shows the bulb behind Kona's face. It takes the place of the table's light, and the factory drawing prints its number there. All are `validated`.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `sale-24-01` | machine of Pinside advertisement 159317 | 18 | 3.5 | 7.7 |
| `sale-25-19` | machine of Pinside advertisement 159720 | 27 | 1.7 | 4.1 |
| `sale-27-08` | machine of Pinside advertisement 160695 | 24 | 2.1 | 6.8 |
| `sale-38-06` | machine of Pinside advertisement 201590 | 31 | 1.6 | 3.2 |
| `sale-38-08` | machine of Pinside advertisement 201590 | 20 | 1.9 | 4.5 |

| Part | x | y | Photographs | Checked against | Offset |
| --- | ---: | ---: | ---: | --- | ---: |
| dome-17 | 0.136 | 0.063 | 3 | F117 | 0.034 |
| gate-plate-72 | 0.428 | 0.107 | 4 | drawn:switch-72 | 0.006 |
| plate-73 | 0.512 | 0.243 | 4 | drawn:switch-73 | 0.033 |
| plate-74 | 0.177 | 0.318 | 4 | drawn:switch-74 | 0.01 |
| switch-72 | 0.421 | 0.096 | 3 | drawn:switch-72 | 0.01 |

- `solenoid.head-1-flasher.emitter.1` (0.136, 0.063), cameras, part dome-17: the red dome at the left rear corner, above the big hole.
- `switch.payoff-top-right.sensor.1` (0.428, 0.107), cameras, part gate-plate-72: the middle of the bracket of the one-way gate behind the island's rear exit, whose wire works the switch.
- `switch.payoff-bottom-right.sensor.1` (0.512, 0.243), cameras, part plate-73: the switch plate at the island's right front exit.
- `switch.payoff-bottom-left.sensor.1` (0.177, 0.318), cameras, part plate-74: the switch plate at the island's left front exit.
- `solenoid.head-2-flasher.emitter.1` (0.285, 0.062), table light F122, checked by the drawn number: the bulb behind Kona's face, where the table has its light; the factory drawing prints the number there.

Not used: Kona's eyes and nose: they belong to no device.
Not used: photograph sale-24-02: it shows too few controls.
Not used: the six LAGOON inserts and the two eject holes as controls: the readers took the bright middle of the inserts and the far rim of the holes, which are not the points that the flat picture gives.

## Drawn numbers

The three factory drawings print 125 device numbers beside their parts. Carried onto the playfield, each stands within 0.07 of its device, except: solenoid 3 at 0.134, printed in the blank apron, which hides the trough; solenoid 10 at 0.0702, printed in the blank apron, which hides the trough; switch 16 at 0.1415, printed in the blank apron, which hides the trough; switch 17 at 0.1078, printed in the blank apron, which hides the trough.

## General illumination

Every position is the register's, seen on the table's picture and on the unused playfield. The manual names the three strings bottom, middle and top. On the undersides orange feeds end at the first group and yellow ones at the second; the third is the rest at the rear, where no feed could be followed. The retained table groups the first and the third string the same way.

- `gi.bottom-playfield-illumination`, each socket stands in its own round hole, numbered from the rear: (0.183, 0.74), (0.72, 0.74), (0.219, 0.769), (0.686, 0.769), (0.224, 0.825), (0.682, 0.826).
- `gi.middle-playfield-illumination`, each socket stands in its own round hole, numbered from the rear: (0.396, 0.309), (0.854, 0.315), (0.237, 0.32), (0.218, 0.342), (0.876, 0.344), (0.389, 0.347), (0.232, 0.364), (0.726, 0.41), (0.125, 0.425), (0.772, 0.448), (0.088, 0.455), (0.136, 0.494), (0.851, 0.536), (0.112, 0.541), (0.065, 0.561), (0.066, 0.604), (0.824, 0.605), (0.824, 0.634).
- `gi.top-playfield-illumination`, eight sockets in round holes of their own, numbered from the rear, then the sockets in the left, right and bottom jet bumper: (0.926, 0.025), (0.204, 0.028), (0.412, 0.032), (0.308, 0.033), (0.358, 0.067), (0.064, 0.079), (0.492, 0.106), (0.654, 0.131), (0.64, 0.225), (0.822, 0.176), (0.822, 0.273).
