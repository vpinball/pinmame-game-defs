# Hurricane (Williams 1991) spatial audit

26 switches, 53 lamps and 21 coils have one placement each, except `lamp.flipper-lanes` with 2 and `solenoid.left-side-flashers` with 2 and `solenoid.right-side-flashers` with 2 and `switch.left-slingshot` with 2 and `switch.right-slingshot` with 2, 105 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a cleaned scan of a bare board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers located the marks on enlarged, overlapping tiles with a pixel grid and labels, each picture by itself and without the coordinates of the table. Lane slots, the drop target and standup slots are given by the two ends of the slot; the targets stand at equal parts of it. The corners of the wood on the blank playfield and the front right corner of the wood beside the shooter lane were read on enlargements by the curator.

The reads are kept as they came in the retained folder. A second picture of another board, the factory drawings or the underside of an assembled machine repeats every position.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `blank-playfield` | IPDB 1257, image 23: an unused playfield from above | 31 | 0.0149 | 0.0168 |
| `lamp-drawing` | manual PDF 88, printed 2-32, Lamp Locations | 25 | 0.0092 | 0.0184 |
| `playfield-picture` | the table's playfield picture, a cleaned scan of a bare board | frame | - | - |
| `solenoid-drawing` | manual PDF 90, printed 2-34, Solenoid/Flasher Locations | 35 | 0.0168 | 0.0287 |
| `switch-drawing` | manual PDF 89, printed 2-33, Switch Locations | 30 | 0.0108 | 0.0208 |
| `underside-115025` | photograph 115025-16: the front part of a wired playfield from below | 9 | 0.0038 | 0.0236 |
| `underside-135343` | photograph 135343-16: the whole wired playfield from below | 34 | 0.0138 | 0.0146 |
| `underside-138137` | photograph 138137-11: the front part of a wired playfield from below | 8 | 0.0031 | 0.0094 |
| `underside-138137-12` | photograph 138137-12: the middle of a wired playfield from below | 17 | 0.0078 | 0.009 |
| `underside-157342` | photograph 157342-15: the front part of a wired playfield from below | 11 | 0.0076 | 0.0113 |

## Projections

- `lamp.left-clown-eye.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-clown-eye.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-clown-cheek.emitter.1`: the insert; its bulb stands below it.
- `lamp.clown-nose.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-clown-cheek.emitter.1`: the insert; its bulb stands below it.
- `lamp.clown-mouth.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-outlane.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-return-lane.emitter.1`: the insert; its bulb stands below it.
- `lamp.bonus-2x.emitter.1`: the insert; its bulb stands below it.
- `lamp.bonus-3x.emitter.1`: the insert; its bulb stands below it.
- `lamp.bonus-4x.emitter.1`: the insert; its bulb stands below it.
- `lamp.bonus-5x.emitter.1`: the insert; its bulb stands below it.
- `lamp.bonus-6x.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-drop-target-1.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-drop-target-2.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-drop-target-3.emitter.1`: the insert; its bulb stands below it.
- `lamp.palace-p.emitter.1`: the insert; its bulb stands below it.
- `lamp.palace-first-a.emitter.1`: the insert; its bulb stands below it.
- `lamp.palace-l.emitter.1`: the insert; its bulb stands below it.
- `lamp.palace-second-a.emitter.1`: the insert; its bulb stands below it.
- `lamp.palace-c.emitter.1`: the insert; its bulb stands below it.
- `lamp.palace-e.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-outlane.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-return-lane.emitter.1`: the insert; its bulb stands below it.
- `lamp.special.emitter.1`: the insert; its bulb stands below it.
- `lamp.clown-time.emitter.1`: the insert; its bulb stands below it.
- `lamp.spot-palace.emitter.1`: the insert; its bulb stands below it.
- `lamp.skill-shot.emitter.1`: the insert; its bulb stands below it.
- `lamp.hurricane-value.emitter.1`: the insert; its bulb stands below it.
- `lamp.lock-2.emitter.1`: the insert; its bulb stands below it.
- `lamp.lock-1.emitter.1`: the insert; its bulb stands below it.
- `lamp.mystery.emitter.1`: the insert; its bulb stands below it.
- `lamp.jackpot.emitter.1`: the insert; its bulb stands below it.
- `lamp.play-it-again.emitter.1`: the insert; its bulb stands below it.
- `lamp.quick-score.emitter.1`: the insert; its bulb stands below it.
- `lamp.ferris-wheel.emitter.1`: the insert; its bulb stands below it.
- `lamp.comet-million.emitter.1`: the insert; its bulb stands below it.
- `lamp.comet-50k.emitter.1`: the insert; its bulb stands below it.
- `lamp.comet-100k.emitter.1`: the insert; its bulb stands below it.
- `lamp.comet-200k.emitter.1`: the insert; its bulb stands below it.
- `lamp.comet-300k.emitter.1`: the insert; its bulb stands below it.
- `lamp.dunk-the-dummy.emitter.1`: the insert under the printed dunk tank, which cannot be told from the print on a bare board; its hole and socket show from below.
- `lamp.all-scores-x2.emitter.1`: the insert; its bulb stands below it.
- `lamp.all-scores-x3.emitter.1`: the insert; its bulb stands below it.
- `lamp.all-scores-x5.emitter.1`: the insert; its bulb stands below it.
- `lamp.palace-clock.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-standup-target-4.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-standup-target-3.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-standup-target-2.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-standup-target-1.emitter.1`: the insert; its bulb stands below it.
- `lamp.flipper-lanes.emitter.1`: the two sockets at the flipper lanes, the left one first.
- `lamp.flipper-lanes.emitter.2`: the two sockets at the flipper lanes, the left one first.
- `lamp.left-slingshot.emitter.1`: the socket behind the left slingshot.
- `lamp.right-slingshot.emitter.1`: the socket behind the right slingshot.
- `solenoid.left-drop-target-bank-reset.effect.1`: the slot of the drop target bank that it raises; the coil hangs below the playfield.
- `solenoid.left-juggler.effect.1`: the eject hole; the coil hangs below it.
- `solenoid.right-juggler.effect.1`: the eject hole; the coil hangs below it.
- `solenoid.ferris-wheel-motor.effect.1`: the opening in the playfield in which the front Ferris wheel turns; the one motor that drives both wheels hangs below the playfield.
- `solenoid.outhole-kicker.effect.1`: the lower left end of the ball trough's slot, where the outhole kicker strikes a drained ball; the coil hangs below the playfield.
- `solenoid.ball-release.effect.1`: the upper right end of the ball trough's slot, where the ball leaves for the shooter lane; the coil hangs below the playfield.
- `solenoid.left-slingshot.effect.1`: the slot of the kicker arm in the playfield.
- `solenoid.right-slingshot.effect.1`: the slot of the kicker arm in the playfield.
- `solenoid.left-jet-bumper.effect.1`: the jet bumper's centre.
- `solenoid.right-jet-bumper.effect.1`: the jet bumper's centre.
- `solenoid.bottom-jet-bumper.effect.1`: the jet bumper's centre.
- `solenoid.right-side-flashers.emitter.1`: the two holes at the right edge, the rear one first; the backbox bulb has no place on the playfield.
- `solenoid.right-side-flashers.emitter.2`: the two holes at the right edge, the rear one first; the backbox bulb has no place on the playfield.
- `solenoid.all-scores-x5-flashers.emitter.1`: the insert that the bulb lights from below; the other bulb of the circuit is in the backbox.
- `solenoid.comet-million-flashers.emitter.1`: the insert that the bulb lights from below; the other bulb of the circuit is in the backbox.
- `solenoid.jackpot-flashers.emitter.1`: the insert that the bulb lights from below; the other bulb of the circuit is in the backbox.
- `solenoid.ferris-wheel-flashers.emitter.1`: the insert that the bulb lights from below; the other bulb of the circuit is in the backbox.
- `solenoid.left-return-lane-flashers.emitter.1`: the hole in which the bulb stands; the other bulb of the circuit is in the hood.
- `solenoid.right-return-lane-flashers.emitter.1`: the hole in which the bulb stands; the other bulb of the circuit is in the hood.
- `solenoid.jet-bumper-flashers.emitter.1`: the insert that the bulb lights from below; the other bulb of the circuit is in the backbox.
- `solenoid.dunk-the-dummy-flashers.emitter.1`: the hole in which the bulb stands; the other bulb of the circuit is in the backbox.
- `solenoid.left-side-flashers.emitter.1`: the two holes at the left edge, the rear one first; the backbox bulb has no place on the playfield.
- `solenoid.left-side-flashers.emitter.2`: the two holes at the left edge, the rear one first; the backbox bulb has no place on the playfield.
- `switch.outhole.sensor.1`: the tip of the switch's flat lever, which lies over the lower left end of the ball trough's slot.
- `switch.trough-1-right.sensor.1`: the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield.
- `switch.trough-2-middle.sensor.1`: the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield.
- `switch.trough-3-left.sensor.1`: the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield.
- `switch.right-slingshot.sensor.1`: the two leaf switches of the slingshot, in the round holes behind and in front of the kicker arm, the rear one first.
- `switch.right-slingshot.sensor.2`: the two leaf switches of the slingshot, in the round holes behind and in front of the kicker arm, the rear one first.
- `switch.right-return-lane.sensor.1`: the slot of the rollover.
- `switch.right-outlane.sensor.1`: the slot of the rollover.
- `switch.ball-shooter-lane.sensor.1`: the slot of the rollover.
- `switch.ferris-wheel-entry.sensor.1`: the slot beside the juggler box, at the right of the lane that leads up into the first Ferris wheel; the drawing shades it, and the manual puts the detector of the light barrier on this side of the ball's path.
- `switch.left-drop-target-1-front.sensor.1`: the target's third of the bank's slot.
- `switch.left-drop-target-2-middle.sensor.1`: the target's third of the bank's slot.
- `switch.left-drop-target-3-rear.sensor.1`: the target's third of the bank's slot.
- `switch.left-slingshot.sensor.1`: the two leaf switches of the slingshot, in the round holes behind and in front of the kicker arm, the rear one first.
- `switch.left-slingshot.sensor.2`: the two leaf switches of the slingshot, in the round holes behind and in front of the kicker arm, the rear one first.
- `switch.left-return-lane.sensor.1`: the slot of the rollover.
- `switch.left-outlane.sensor.1`: the slot of the rollover.
- `switch.right-standup-target-1-rear.sensor.1`: the standup target's quarter of the slot that the four targets share.
- `switch.right-standup-target-2.sensor.1`: the standup target's quarter of the slot that the four targets share.
- `switch.right-standup-target-3.sensor.1`: the standup target's quarter of the slot that the four targets share.
- `switch.right-standup-target-4-front.sensor.1`: the standup target's quarter of the slot that the four targets share.
- `switch.left-jet-bumper.sensor.1`: the jet bumper's centre.
- `switch.right-jet-bumper.sensor.1`: the jet bumper's centre.
- `switch.bottom-jet-bumper.sensor.1`: the jet bumper's centre.
- `switch.dunk-the-dummy-target.sensor.1`: the slot of the standup target.
- `switch.left-juggler.sensor.1`: the eject hole at the left of the juggler box, over which the switch's lever ends.
- `switch.right-juggler.sensor.1`: the eject hole at the right of the juggler box, over which the switch's lever ends.
- `switch.hurricane-ramp-exit.sensor.1`: the recess in the playfield's edge below the top of the ramp, where the drawing shows the switch.

## Raised parts

12 more devices stand above the playfield, on a ramp, in the juggler box or under a dome, with 14 placements. Photographs of five assembled machines show them. A camera is fitted to the flat inserts that each photograph shows, and a part is the point that all its photographs agree on. The factory drawings give the same parts a place of their own, which has to lie within 0.025. The switches and the lit digits take the cameras' place. The outer and front domes of two flashers and the four lamps in the juggler box take the drawn place, because the cameras see only the caps of the domes and the front of the box. All are `validated`.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `135343-05` | machine of Pinside advertisement 135343 | 39 | 3.3 | 8.6 |
| `135343-06` | machine of Pinside advertisement 135343 | 35 | 3.2 | 7.1 |
| `174923-01` | machine of Pinside advertisement 174923 | 20 | 3.4 | 7.5 |
| `178281-06` | machine of Pinside advertisement 178281 | 41 | 3.3 | 8.4 |
| `214205-03` | machine of Pinside advertisement 214205 | 40 | 2.9 | 5.9 |
| `222581-03` | machine of Pinside advertisement 222581 | 26 | 4.4 | 8.1 |

| Part | x | y | Photographs | Checked against | Offset |
| --- | ---: | ---: | ---: | --- | ---: |
| digit-1 | 0.752 | 0.274 | 5 | - | - |
| digit-2 | 0.786 | 0.277 | 5 | drawn:sign-front | 0.006 |
| digit-5 | 0.82 | 0.279 | 5 | - | - |
| dome-rear-right | 0.946 | 0.041 | 2 | drawn:flasher-18-outer | 0.023 |
| dome-wheel | 0.186 | 0.133 | 2 | drawn:flasher-23-front | 0.008 |
| gate-comet | 0.425 | 0.357 | 6 | drawn:switch-63 | 0.015 |
| gate-hurricane | 0.734 | 0.336 | 4 | drawn:switch-61 | 0.007 |
| juggler-box-front | 0.568 | 0.131 | 4 | drawn:box-front | 0.009 |
| lever-comet-exit | 0.674 | 0.245 | 6 | drawn:switch-64 | 0.012 |

- `lamp.hurricane-1-million.emitter.1` (0.752, 0.274), cameras, part digit-1: the lit digit at the front of the "HURRICANE" sign above the ramp's entrance.
- `lamp.hurricane-2-million.emitter.1` (0.786, 0.277), cameras, part digit-2: the lit digit at the front of the "HURRICANE" sign above the ramp's entrance.
- `lamp.hurricane-5-million.emitter.1` (0.82, 0.279), cameras, part digit-5: the lit digit at the front of the "HURRICANE" sign above the ramp's entrance.
- `switch.hurricane-ramp-entry.sensor.1` (0.734, 0.336), cameras, part gate-hurricane: the middle of the wire gate over the ramp's entrance, whose axle works the switch.
- `switch.comet-ramp-entry.sensor.1` (0.425, 0.357), cameras, part gate-comet: the middle of the wire gate over the ramp's entrance, whose axle works the switch.
- `switch.comet-ramp-exit.sensor.1` (0.674, 0.245), cameras, part lever-comet-exit: the switch's lever in the ramp's floor.
- `lamp.juggler-1.emitter.1` (0.539, 0.066), factory drawing, checked by the cameras at part juggler-box-front: the factory drawing's place along the rear wall of the juggler box; photographs of four machines give the box the same place, and show the four red spots of its panel in this order.
- `lamp.juggler-2.emitter.1` (0.589, 0.08), factory drawing, checked by the cameras at part juggler-box-front: the factory drawing's place along the rear wall of the juggler box; photographs of four machines give the box the same place, and show the four red spots of its panel in this order.
- `lamp.juggler-3.emitter.1` (0.675, 0.105), factory drawing, checked by the cameras at part juggler-box-front: the factory drawing's place along the rear wall of the juggler box; photographs of four machines give the box the same place, and show the four red spots of its panel in this order.
- `lamp.juggler-4.emitter.1` (0.725, 0.119), factory drawing, checked by the cameras at part juggler-box-front: the factory drawing's place along the rear wall of the juggler box; photographs of four machines give the box the same place, and show the four red spots of its panel in this order.
- `solenoid.top-right-flashers.emitter.1` (0.826, 0.042), register, position flasher-18-inner: the two domes at the right rear corner, first the one over a hole in the playfield, then the outer one, which photographs of two machines show within 0.023 of its drawn place.
- `solenoid.top-right-flashers.emitter.2` (0.968, 0.048), factory drawing, checked by the cameras at part dome-rear-right: the two domes at the right rear corner, first the one over a hole in the playfield, then the outer one, which photographs of two machines show within 0.023 of its drawn place.
- `solenoid.top-left-flashers.emitter.1` (0.059, 0.034), register, position flasher-23-rear: the two domes at the Ferris wheels, first the one over a hole in the playfield, then the front one, which photographs of two machines show within 0.009 of its drawn place.
- `solenoid.top-left-flashers.emitter.2` (0.192, 0.128), factory drawing, checked by the cameras at part dome-wheel: the two domes at the Ferris wheels, first the one over a hole in the playfield, then the front one, which photographs of two machines show within 0.009 of its drawn place.

Not used: dome-wheel and dome-r-out on the other photographs: the caps of the domes are seen at small angles to each other there, or are partly cut off; with them the reads of the rear right dome lie up to 39 pixels from one point.
Not used: dome-wheel-base, dome-r-out-base, dome-r-in-base, dome-l and jug-bl: base rings and edges that are partly hidden, or a part that no device needs.
Not used: juggler screws on 135343-06: they lie up to 28 pixels from the point that the four other photographs give.
Not used: palace and value on 222581-03, stand-2 on 135343-05: one rule for all six photographs: the insert window that lies farthest from its image is left out until none is more than 11 pixels off. These three, which show beside or through a ramp, were 15, 12 and 16 pixels off. With them the places move by less than 0.005, and the rear right dome lies 0.028 from its drawn place.
Not used: photographs 174923-00, 203526-12, 172053-05, 155910-10 and 206051-10: they show fewer than 12 insert windows clearly enough to fit a camera.

## General illumination

Each playfield socket of the string stands in its own round hole, numbered from the rear. Every position is the register's, seen on the table's picture and on the blank playfield; the wires' colours on the undersides tell the two strings apart.

- `gi.playfield-g-i-left-and-center`: 18 sockets: (0.127, 0.045), (0.162, 0.115), (0.192, 0.153), (0.141, 0.193), (0.174, 0.3), (0.043, 0.312), (0.523, 0.33), (0.197, 0.331), (0.058, 0.355), (0.535, 0.36), (0.616, 0.369), (0.047, 0.385), (0.069, 0.453), (0.059, 0.48), (0.044, 0.561), (0.053, 0.602), (0.694, 0.743), (0.209, 0.744).
- `gi.playfield-g-i-right-and-rear`: 19 sockets: (0.613, 0.068), (0.941, 0.074), (0.812, 0.078), (0.816, 0.138), (0.919, 0.144), (0.771, 0.196), (0.868, 0.202), (0.935, 0.215), (0.672, 0.239), (0.663, 0.258), (0.855, 0.289), (0.967, 0.329), (0.861, 0.36), (0.939, 0.373), (0.838, 0.407), (0.86, 0.454), (0.867, 0.509), (0.855, 0.569), (0.863, 0.598).
