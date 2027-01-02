# Popeye Saves the Earth (Bally 1994) spatial audit

34 switches, 42 lamps and 17 coils have one placement each, except `switch.left-slingshot` with 2 and `switch.right-slingshot` with 2 and `switch.two-bank-targets` with 2, 96 in all. They come from the photo register, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, redrawn from a real board, which the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers located the marks on enlarged, overlapping tiles with a pixel grid and labels, each picture by itself and without the coordinates of the table. The openings of the blank playfield are the middles of its white areas, measured by a program. The screw holes and the corners of the cutouts in the board near the edges were read separately on enlargements of both pictures. A lane slot is given by the middle between its two ends. The three targets of POP and of EYE and the two of the two bank stand at equal parts of their slots.

The reads are kept as they came in the retained folder. A second board or the factory drawings repeat every position.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `blank-playfield` | flat scan of a blank playfield 36-50022-SP, at one sixth of its size | 49 | 0.0141 | 0.0154 |
| `lamp-drawing` | manual PDF 105, Lamp Locations, the main playfield | 38 | 0.0194 | 0.0409 |
| `lamp-drawing-upper` | manual PDF 105, Lamp Locations, the inset of the upper playfield | 27 | 0.016 | 0.0199 |
| `playfield-picture` | the table's playfield picture, drawn over a bare board | frame | - | - |
| `solenoid-drawing` | manual PDF 109, Solenoid/Flasher Locations, the main playfield | 37 | 0.0184 | 0.0384 |
| `solenoid-drawing-upper` | manual PDF 109, Solenoid/Flasher Locations, the inset of the upper playfield | 27 | 0.0162 | 0.0202 |
| `switch-drawing` | manual PDF 107, Switch Locations, the main playfield | 37 | 0.0177 | 0.0372 |
| `switch-drawing-upper` | manual PDF 107, Switch Locations, the inset of the upper playfield | 27 | 0.0157 | 0.0196 |
| `upper-picture` | the table's picture of the upper playfield, in the same frame as the playfield below it | frame | - | - |

## Projections

- `lamp.left-lane-o.emitter.1`: the insert; its bulb stands below it.
- `lamp.center-lane-y.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-lane-l.emitter.1`: the insert; its bulb stands below it.
- `lamp.fight-bluto.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-popper-can.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-loop-arrow.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-loop-can.emitter.1`: the insert; its bulb stands below it.
- `lamp.hag-standup.emitter.1`: the insert; its bulb stands below it.
- `lamp.lockjaw.emitter.1`: the insert; its bulb stands below it.
- `lamp.never-green-co.emitter.1`: the insert; its bulb stands below it.
- `lamp.earth-paving-co.emitter.1`: the insert; its bulb stands below it.
- `lamp.escalator-enter.emitter.1`: the insert; its bulb stands below it.
- `lamp.popeye-first-e.emitter.1`: the insert; its bulb stands below it.
- `lamp.popeye-y.emitter.1`: the insert; its bulb stands below it.
- `lamp.popeye-second-e.emitter.1`: the insert; its bulb stands below it.
- `lamp.spillco-oil-co.emitter.1`: the insert; its bulb stands below it.
- `lamp.blutonium-waste.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-outlane.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-flipper-lane.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-flipper-lane.emitter.1`: the insert; its bulb stands below it.
- `lamp.special.emitter.1`: the insert; its bulb stands below it.
- `lamp.shoot-again.emitter.1`: the insert; its bulb stands below it.
- `lamp.save-olive.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-loop-arrow.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-loop-can.emitter.1`: the insert; its bulb stands below it.
- `lamp.popeye-first-p.emitter.1`: the insert; its bulb stands below it.
- `lamp.popeye-o.emitter.1`: the insert; its bulb stands below it.
- `lamp.popeye-second-p.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-ramp-arrow.emitter.1`: the insert; its bulb stands below it.
- `lamp.collect-item.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-ramp-can.emitter.1`: the insert; its bulb stands below it.
- `lamp.sea-standup.emitter.1`: the insert; its bulb stands below it.
- `lamp.instant-multiball-arrow.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-popper-can.emitter.1`: the insert; its bulb stands below it.
- `lamp.left-cheek.emitter.1`: the insert; its bulb stands below it.
- `lamp.right-cheek.emitter.1`: the insert; its bulb stands below it.
- `lamp.upper-ramp-left.emitter.1`: the insert; its bulb stands below it.
- `lamp.upper-ramp-center.emitter.1`: the insert; its bulb stands below it.
- `lamp.upper-ramp-right.emitter.1`: the insert; its bulb stands below it.
- `lamp.upper-extra-ball.emitter.1`: the insert; its bulb stands below it.
- `lamp.wimpy-2x-wheel.emitter.1`: the insert; its bulb stands below it.
- `lamp.animal-jackpot.emitter.1`: the insert; its bulb stands below it.
- `solenoid.right-popper.effect.1`: the popper's hole; the coil hangs below the playfield.
- `solenoid.left-popper.effect.1`: the popper's hole; the coil hangs below the playfield.
- `solenoid.animal-diverter.effect.1`: the opening through which the kicker strikes the ball on the animal ramp.
- `solenoid.left-jet-bumper.effect.1`: the jet bumper's centre.
- `solenoid.right-jet-bumper.effect.1`: the jet bumper's centre.
- `solenoid.center-jet-bumper.effect.1`: the jet bumper's centre.
- `solenoid.left-slingshot.effect.1`: the slot of the kicker arm in the playfield.
- `solenoid.right-slingshot.effect.1`: the slot of the kicker arm in the playfield.
- `solenoid.wheel-motor.effect.1`: the opening for the wheel's motor.
- `solenoid.right-loop-flasher.emitter.1`: the arrow insert, which the bulb lights from below beside the lamp.
- `solenoid.left-loop-flasher.emitter.1`: the arrow insert, which the bulb lights from below beside the lamp.
- `solenoid.skill-wheel-flasher.emitter.1`: the red dome beside the skill wheel.
- `solenoid.ramp-jackpot-flasher.emitter.1`: the arrow insert, which the bulb lights from below beside the lamp.
- `solenoid.lower-right-flipper-power.effect.1`: the flipper's shaft.
- `solenoid.lower-right-flipper-hold.effect.1`: the flipper's shaft.
- `solenoid.lower-left-flipper-power.effect.1`: the flipper's shaft.
- `solenoid.lower-left-flipper-hold.effect.1`: the flipper's shaft.
- `switch.left-lane.sensor.1`: the slot of the rollover.
- `switch.right-lane.sensor.1`: the slot of the rollover.
- `switch.left-jet-bumper.sensor.1`: the jet bumper's centre.
- `switch.right-jet-bumper.sensor.1`: the jet bumper's centre.
- `switch.center-jet-bumper.sensor.1`: the jet bumper's centre.
- `switch.left-loop.sensor.1`: the slot of the rollover.
- `switch.popeye-first-e-target.sensor.1`: the standup target's share of its slot in the playfield.
- `switch.popeye-y-target.sensor.1`: the standup target's share of its slot in the playfield.
- `switch.popeye-second-e-target.sensor.1`: the standup target's share of its slot in the playfield.
- `switch.left-popper.sensor.1`: the hole of the left popper.
- `switch.right-popper.sensor.1`: the hole of the right popper.
- `switch.right-loop-opto.sensor.1`: the middle between the two openings of the light barrier across the right loop.
- `switch.ramp-entrance.sensor.1`: the opening of the light barrier at the ramp's entrance.
- `switch.hag-standup-target.sensor.1`: the standup target's share of its slot in the playfield.
- `switch.two-bank-targets.sensor.1`: the two standup targets of the bank at equal parts of its slot in the upper playfield, the rear one first.
- `switch.two-bank-targets.sensor.2`: the two standup targets of the bank at equal parts of its slot in the upper playfield, the rear one first.
- `switch.center-lane.sensor.1`: the slot of the rollover.
- `switch.wheel-opto-1.sensor.1`: the opening for the wheel's motor; the three light barriers of the code wheel are part of the motor assembly.
- `switch.wheel-opto-2.sensor.1`: the opening for the wheel's motor; the three light barriers of the code wheel are part of the motor assembly.
- `switch.wheel-opto-3.sensor.1`: the opening for the wheel's motor; the three light barriers of the code wheel are part of the motor assembly.
- `switch.left-trough.sensor.1`: the opening over the left end of the trough, through which a drained ball falls.
- `switch.sea-standup-target.sensor.1`: the standup target's share of its slot in the playfield.
- `switch.left-cheek-target.sensor.1`: the standup target's share of its slot in the playfield.
- `switch.right-cheek-target.sensor.1`: the standup target's share of its slot in the playfield.
- `switch.popeye-first-p-target.sensor.1`: the standup target's share of its slot in the playfield.
- `switch.popeye-o-target.sensor.1`: the standup target's share of its slot in the playfield.
- `switch.popeye-second-p-target.sensor.1`: the standup target's share of its slot in the playfield.
- `switch.left-outlane.sensor.1`: the slot of the rollover.
- `switch.left-flipper-lane.sensor.1`: the slot of the rollover.
- `switch.left-slingshot.sensor.1`: the two leaf switches of the slingshot, behind and in front of the kicker arm, the rear one first.
- `switch.left-slingshot.sensor.2`: the two leaf switches of the slingshot, behind and in front of the kicker arm, the rear one first.
- `switch.right-slingshot.sensor.1`: the two leaf switches of the slingshot, behind and in front of the kicker arm, the rear one first.
- `switch.right-slingshot.sensor.2`: the two leaf switches of the slingshot, behind and in front of the kicker arm, the rear one first.
- `switch.right-flipper-lane.sensor.1`: the slot of the rollover.
- `switch.right-outlane.sensor.1`: the slot of the rollover.
- `switch.shooter-lane.sensor.1`: the slot of the rollover.
- `switch.upper-shot-exit.sensor.1`: the slot of the rollover.

## Table objects that a drawing confirms

27 more placements are `validated`. The table's object and the factory drawing, carried onto the playfield by the register's controls, agree within 0.02. The second bulbs of the flashers 18, 20 and 27 stand below inserts that the register confirms.

- `lamp.island-rhino.emitter.1` (0.339, 0.644), table object Lamp21, confirmed by lamp-drawing, offset 0.0022: the insert; its bulb stands below it.
- `lamp.island-leopard.emitter.1` (0.323, 0.688), table object Lamp22, confirmed by lamp-drawing, offset 0.0032: the insert; its bulb stands below it.
- `lamp.island-eagle.emitter.1` (0.43, 0.692), table object Lamp23, confirmed by lamp-drawing, offset 0.0068: the insert; its bulb stands below it.
- `lamp.island-dolphin.emitter.1` (0.595, 0.688), table object Lamp24, confirmed by lamp-drawing, offset 0.008: the insert; its bulb stands below it.
- `lamp.item-can-opener.emitter.1` (0.697, 0.679), table object Lamp25, confirmed by lamp-drawing, offset 0.0082: the insert; its bulb stands below it.
- `lamp.item-bottle.emitter.1` (0.688, 0.651), table object Lamp26, confirmed by lamp-drawing, offset 0.0065: the insert; its bulb stands below it.
- `lamp.item-ketchup.emitter.1` (0.675, 0.624), table object Lamp27, confirmed by lamp-drawing, offset 0.0069: the insert; its bulb stands below it.
- `lamp.island-panda.emitter.1` (0.584, 0.639), table object Lamp28, confirmed by lamp-drawing, offset 0.0039: the insert; its bulb stands below it.
- `lamp.item-flower.emitter.1` (0.661, 0.597), table object Lamp38, confirmed by lamp-drawing, offset 0.0066: the insert; its bulb stands below it.
- `solenoid.ball-shooter.effect.1` (0.959, 0.951), table object Plunger, confirmed by solenoid-drawing, offset 0.0074: the ball shooter's tip at the lower end of the shooter lane.
- `solenoid.escalator-popper.effect.1` (0.906, 0.393), table object EscalatorPopper, confirmed by solenoid-drawing, offset 0.0143: the popper's hole; the coil hangs below the playfield.
- `solenoid.upper-right-flipper-power.effect.1` (0.583, 0.29), table object UpperRightFlipper, confirmed by solenoid-drawing-upper, offset 0.006: the flipper's shaft.
- `solenoid.upper-right-flipper-hold.effect.1` (0.583, 0.29), table object UpperRightFlipper, confirmed by solenoid-drawing-upper, offset 0.006: the flipper's shaft.
- `solenoid.upper-left-flipper-power.effect.1` (0.332, 0.289), table object UpperLeftFlipper, confirmed by solenoid-drawing-upper, offset 0.0017: the flipper's shaft.
- `solenoid.upper-left-flipper-hold.effect.1` (0.332, 0.289), table object UpperLeftFlipper, confirmed by solenoid-drawing-upper, offset 0.0017: the flipper's shaft.
- `switch.escalator-popper.sensor.1` (0.906, 0.393), table object EscalatorPopper, confirmed by switch-drawing, offset 0.0146: the hole of the escalator popper.
- `switch.trough-jam.sensor.1` (0.862, 0.879), table object BallRelease, confirmed by switch-drawing, offset 0.0124: the upper end of the trough, where the ball leaves it.
- `switch.escalator-exit.sensor.1` (0.74, 0.164), table object Trigger63, confirmed by switch-drawing-upper, offset 0.0015: the rollover at the escalator's upper end.
- `switch.animal-dolphin.sensor.1` (0.131, 0.594), table object gate01, confirmed by switch-drawing, offset 0.0139: a light switch gate over the animal ramp, where the ball rolls into the animal's pen.
- `switch.animal-eagle.sensor.1` (0.131, 0.533), table object gate02, confirmed by switch-drawing, offset 0.0155: a light switch gate over the animal ramp, where the ball rolls into the animal's pen.
- `switch.animal-leopard.sensor.1` (0.131, 0.454), table object gate03, confirmed by switch-drawing, offset 0.0155: a light switch gate over the animal ramp, where the ball rolls into the animal's pen.
- `switch.animal-panda.sensor.1` (0.131, 0.376), table object gate04, confirmed by switch-drawing, offset 0.019: a light switch gate over the animal ramp, where the ball rolls into the animal's pen.
- `switch.animal-rhino.sensor.1` (0.131, 0.301), table object gate05, confirmed by switch-drawing, offset 0.013: a light switch gate over the animal ramp, where the ball rolls into the animal's pen.
- `switch.upper-exit-to-wheel.sensor.1` (0.783, 0.076), table object Kicker81Up, confirmed by switch-drawing-upper, offset 0.0171: the hole in the upper playfield that drops the ball into the wheel.
- `solenoid.upper-playfield-left-flasher.emitter.1` (0.304, 0.254), register, position insert-63: the arrow insert, which the bulb lights from below beside the lamp.
- `solenoid.fight-bluto-flasher.emitter.1` (0.619, 0.254), register, position insert-14: the arrow insert, which the bulb lights from below beside the lamp.
- `solenoid.lockjaw-arrow-flasher.emitter.1` (0.457, 0.561), register, position insert-31: the arrow insert, which the bulb lights from below beside the lamp.

## Observed only

33 placements rest on one source, or on two that disagree.

- `lamp.animal-dolphin.emitter.1` (0.037, 0.579), table object Lamp62: the lamp beside the animal's pen on the animal ramp. Reason: the table and the factory drawing place it 0.055 apart.
- `lamp.animal-panda.emitter.1` (0.039, 0.36), table object Lamp67: the lamp beside the animal's pen on the animal ramp. Reason: the table and the factory drawing place it 0.048 apart.
- `lamp.animal-leopard.emitter.1` (0.037, 0.437), table object Lamp68: the lamp beside the animal's pen on the animal ramp. Reason: the table and the factory drawing place it 0.051 apart.
- `lamp.animal-rhino.emitter.1` (0.038, 0.284), table object Lamp73: the lamp beside the animal's pen on the animal ramp. Reason: the table and the factory drawing place it 0.050 apart.
- `lamp.animal-eagle.emitter.1` (0.038, 0.515), table object Lamp75: the lamp beside the animal's pen on the animal ramp. Reason: the table and the factory drawing place it 0.049 apart.
- `lamp.two-bank-upper.emitter.1` (0.326, 0.144), table object Lamp83: the lamp board beside the two-bank targets. Reason: the table and the factory drawing place it 0.038 apart.
- `lamp.two-bank-lower.emitter.1` (0.326, 0.169), table object Lamp84: the lamp board beside the two-bank targets. Reason: the table and the factory drawing place it 0.037 apart.
- `solenoid.trough-coil.effect.1` (0.862, 0.879), table object BallRelease: the exit of the trough, where the coil lifts the ball; the drawing puts the number at the trough's opening, at the other end. Reason: the table and the factory drawing place it 0.261 apart.
- `solenoid.lockup-kicker.effect.1` (0.465, 0.449), solenoid-drawing, mark-6: the place the factory drawing gives; the part sits below the playfield and no picture shows it from above. Reason: only the factory drawing gives a place.
- `solenoid.left-gate.effect.1` (0.299, 0.051), table object LeftGate: the one-way gate at the rear of the left loop. Reason: the table and the factory drawing place it 0.035 apart.
- `solenoid.right-gate.effect.1` (0.629, 0.048), table object RightGate: the one-way gate at the rear of the right loop. Reason: the table and the factory drawing place it 0.023 apart.
- `solenoid.lockup-release.effect.1` (0.465, 0.408), solenoid-drawing, mark-16: the place the factory drawing gives; the part sits below the playfield and no picture shows it from above. Reason: only the factory drawing gives a place.
- `solenoid.upper-playfield-left-flasher.emitter.2` (0.25, 0.298), solenoid-drawing-upper, mark-18: a bulb under the upper playfield's left cover, at the place the factory drawing gives. Reason: only the factory drawing gives a place.
- `solenoid.fight-bluto-flasher.emitter.2` (0.649, 0.307), solenoid-drawing-upper, mark-20: a bulb under the upper playfield's right cover, at the place the factory drawing gives. Reason: only the factory drawing gives a place.
- `solenoid.animal-ramp-flasher.emitter.1` (0.04, 0.018), table object FLamp22: the red dome at the left rear corner. Reason: the table and the factory drawing place it 0.038 apart.
- `solenoid.animal-ramp-flasher.emitter.2` (0.037, 0.602), solenoid-drawing, mark-22: the blue dome at the left edge. Reason: only the factory drawing gives a place.
- `solenoid.right-popper-flasher.emitter.1` (0.924, 0.0), solenoid-drawing, mark-24: the blue dome on the back panel, at the rear edge; the drawing's place (0.924, -0.008) is moved to the edge. Reason: only the factory drawing gives a place.
- `solenoid.lockjaw-arrow-flasher.emitter.2` (0.464, 0.363), solenoid-drawing, mark-27: the bulb in the nose of Bluto's face above the lock. Reason: only the factory drawing gives a place.
- `solenoid.escalator-flasher.emitter.1` (0.811, 0.26), solenoid-drawing, mark-28: the yellow dome beside the right loop. Reason: only the factory drawing gives a place.
- `switch.ramp-completion.sensor.1` (0.774, 0.216), table object Trigger35: the light barrier across the end of the centre ramp; the drawing does not show the number. Reason: only the table gives a place.
- `switch.wheel-exit.sensor.1` (0.917, 0.496), switch-drawing, mark-37: the light barrier at the wheel's exit. Reason: only the factory drawing gives a place.
- `switch.lockup-upper.sensor.1` (0.453, 0.385), switch-drawing, mark-43: the place the factory drawing gives; the part sits below the playfield and no picture shows it from above. Reason: only the factory drawing gives a place.
- `switch.lockup-center.sensor.1` (0.519, 0.399), switch-drawing, mark-44: the place the factory drawing gives; the part sits below the playfield and no picture shows it from above. Reason: only the factory drawing gives a place.
- `switch.lockup-lower.sensor.1` (0.524, 0.429), switch-drawing, mark-45: the place the factory drawing gives; the part sits below the playfield and no picture shows it from above. Reason: only the factory drawing gives a place.
- `switch.right-trough.sensor.1` (0.81, 0.885), switch-drawing, mark-51: a light barrier of the trough below the apron, at the place the factory drawing gives. Reason: only the factory drawing gives a place.
- `switch.trough-second.sensor.1` (0.77, 0.9), switch-drawing, mark-52: a light barrier of the trough below the apron, at the place the factory drawing gives. Reason: only the factory drawing gives a place.
- `switch.trough-third.sensor.1` (0.728, 0.913), switch-drawing, mark-53: a light barrier of the trough below the apron, at the place the factory drawing gives. Reason: only the factory drawing gives a place.
- `switch.trough-fourth.sensor.1` (0.688, 0.928), switch-drawing, mark-54: a light barrier of the trough below the apron, at the place the factory drawing gives. Reason: only the factory drawing gives a place.
- `switch.trough-fifth.sensor.1` (0.645, 0.942), switch-drawing, mark-55: a light barrier of the trough below the apron, at the place the factory drawing gives. Reason: only the factory drawing gives a place.
- `switch.upper-ramp-left.sensor.1` (0.509, 0.027), table object Trigger82: the light barrier behind the doorways of the centre ramp, between the left and the middle one. Reason: the table and the factory drawing place it 0.023 apart.
- `switch.upper-ramp-right.sensor.1` (0.587, 0.024), table object Trigger83: the light barrier behind the doorways of the centre ramp, between the middle and the right one. Reason: the table and the factory drawing place it 0.027 apart.
- `switch.animal-jackpot.sensor.1` (0.147, 0.085), table object Trigger84: the rollover where the upper playfield's upper left shot enters the animal ramp. Reason: the table and the factory drawing place it 0.085 apart.
- `switch.lockup-kicker.sensor.1` (0.409, 0.415), switch-drawing, mark-87: the place the factory drawing gives; the part sits below the playfield and no picture shows it from above. Reason: only the factory drawing gives a place.

## General illumination

Every hole is the register's, seen on the table's picture and on the unused playfield, and photographs of undersides show a socket at each. The manual names the two strings left and right, and the sockets are divided at the middle of the playfield. Those nearer than 0.1 to the middle line are `observed`, because no wire was followed there.

- `gi.left-playfield-illumination`: (0.288, 0.092), (0.42, 0.101) observed, (0.333, 0.101), (0.058, 0.132), (0.121, 0.242), (0.41, 0.301) observed, (0.051, 0.347), (0.098, 0.445), (0.096, 0.53), (0.094, 0.559), (0.066, 0.604), (0.156, 0.71), (0.193, 0.754), (0.132, 0.792), (0.251, 0.832).
- `gi.right-playfield-illumination`: (0.591, 0.101) observed, (0.506, 0.101) observed, (0.882, 0.106), (0.842, 0.242), (0.5, 0.312) observed, (0.857, 0.482), (0.888, 0.603), (0.761, 0.707), (0.725, 0.751), (0.785, 0.787), (0.667, 0.828).

The parts list counts 29 sockets of this kind and two more on a cable for the main playfield. The undersides show 26. The other five are not placed.

## Not placed

`gi.upper-playfield-illumination`: The string's sockets stand below white covers and plastics of the upper playfield. The factory drawings leave them out, the retained table has only lights for their glow, and the photographs show the sockets either hidden or hanging loose from a stripped board. Resolution path: a photograph of the upper playfield with the covers A-17648 and A-17649 taken off and the sockets still in place, or of the covers from below. The owner of a machine can take it.
