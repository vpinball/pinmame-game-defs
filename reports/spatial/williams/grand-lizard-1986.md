# Grand Lizard (Williams 1986) spatial audit

36 switches, 57 lamps and 14 coils have one placement each, except `solenoid.12` with 2 and `solenoid.19` with 2 and `solenoid.6` with 2 and `solenoid.7` with 2, 111 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a flat picture of a bare playfield that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.025 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Pixel reads by independent readers who were given the pictures, a list of parts and key pictures with their names, and saw no table or definition data. The playfield picture and the boards from above, the undersides, and the assembled playfields were read separately.

Every page was fitted and every read projected onto the playfield picture. A read that had been taken for a neighbouring part, or that is hidden on its page, was dropped, not moved: one bulb hole on each of three undersides, the lane-change switch on underside 3, one post on the rear field and the standing targets on the partly assembled board.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-board-1-repainted` | post 954654: the same bare playfield after its repair, lying on its side | 135 | 0.0117 | 0.012 |
| `bare-board-1-top` | post 954654: a bare playfield from above | 135 | 0.0069 | 0.0071 |
| `bare-board-2-top` | post 9168105: a used, stripped playfield from above, at the left of the picture | 135 | 0.0111 | 0.0113 |
| `bare-board-3-top` | post 9168105: a bare playfield from above, at the right of the same picture | 135 | 0.0077 | 0.008 |
| `numbered-board` | post 7612910: a sanded playfield from above with bulb numbers written beside the lamp holes | 134 | 0.0149 | 0.0156 |
| `partly-assembled-board` | post 4263457: a playfield with its plastics off, bulbs in their holes and all drop targets lowered | 109 | 0.0122 | 0.0127 |
| `playfield-picture` | playfield picture of the retained table, drawn edge to edge | frame | - | - |
| `rear-field` | post 3091753: the rear playfield of a machine without its ramps, head and rear plastics, all drop targets raised | 27 | 0.004 | 0.0045 |
| `underside-1-front` | advertisement 158113: front third of a wired underside, a mirror view with the front at the top | 20 | 0.0052 | 0.0065 |
| `underside-1-middle` | advertisement 158113: middle of the same wired underside | 15 | 0.0032 | 0.0055 |
| `underside-1-rear` | advertisement 158113: rear third of the same wired underside | 13 | 0.006 | 0.0095 |
| `underside-2-front` | advertisement 139469: front half of a wired underside | 35 | 0.0147 | 0.0172 |
| `underside-2-rear` | advertisement 139469: rear half of the same wired underside | 20 | 0.0101 | 0.0114 |
| `underside-3` | advertisement 209419: a wired underside | 40 | 0.0083 | 0.0087 |

## Projections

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
- `lamp.matrix-52.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-53.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-54.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-55.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-56.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-57.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-58.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-59.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-60.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-61.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-62.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-63.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-64.emitter.1`: the insert; its bulb stands in a socket below it.
- `solenoid.1.effect.1`: the lower left end of the ball trough's slot, where the outhole kicker strikes a drained ball; the coil hangs below the playfield.
- `solenoid.2.effect.1`: the middle one of the three drop targets that it raises; the coil hangs below the playfield.
- `solenoid.3.effect.1`: the seam between the two drop targets that it raises; the coil hangs below the playfield.
- `solenoid.4.effect.1`: the seam between the two drop targets that it raises; the coil hangs below the playfield.
- `solenoid.5.effect.1`: the eject hole at the end of the lock lane; the coil hangs below the playfield.
- `solenoid.6.emitter.1`: the two lamp holes beside the lock lane under the left ramp, the rear one first.
- `solenoid.6.emitter.2`: the two lamp holes beside the lock lane under the left ramp, the rear one first.
- `solenoid.7.emitter.1`: the lamp hole behind the L-I-Z targets and the one beside the left return lane.
- `solenoid.7.emitter.2`: the lamp hole behind the L-I-Z targets and the one beside the left return lane.
- `solenoid.8.effect.1`: the upper right end of the ball trough's slot, where the ball leaves for the shooter lane; the coil hangs below the playfield.
- `solenoid.9.effect.1`: the ring printed over the middle of the magnet, where it holds the ball; the relay that switches it is below the playfield.
- `solenoid.10.effect.1`: the ring printed over the middle of the magnet, where it holds the ball; the relay that switches it is below the playfield.
- `solenoid.12.emitter.1`: the lamp hole in the rear left corner and the one in front of the three drop targets.
- `solenoid.12.emitter.2`: the lamp hole in the rear left corner and the one in front of the three drop targets.
- `solenoid.17.effect.1`: the slot of the kicker arm in the playfield.
- `solenoid.18.effect.1`: the slot of the kicker arm in the playfield.
- `solenoid.19.emitter.1`: the lamp socket behind the right standup target and the lamp hole beside the right return lane.
- `solenoid.19.emitter.2`: the lamp socket behind the right standup target and the lamp hole beside the right return lane.
- `switch.matrix-9.sensor.1`: the weight at the end of the tilt switch's long leaf, below the playfield.
- `switch.matrix-10.sensor.1`: the tip of the switch's flat lever, which lies over the lower left end of the ball trough's slot.
- `switch.matrix-11.sensor.1`: the slot of the rollover.
- `switch.matrix-12.sensor.1`: the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield.
- `switch.matrix-13.sensor.1`: the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield.
- `switch.matrix-14.sensor.1`: the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield.
- `switch.matrix-15.sensor.1`: the slot of the rollover.
- `switch.matrix-16.sensor.1`: the slot of the rollover.
- `switch.matrix-17.sensor.1`: the slot of the rollover.
- `switch.matrix-18.sensor.1`: the slot of the rollover.
- `switch.matrix-19.sensor.1`: the slot of the rollover.
- `switch.matrix-20.sensor.1`: the top edge of the lowered drop target; the lever of its microswitch is below the playfield.
- `switch.matrix-21.sensor.1`: the top edge of the lowered drop target; the lever of its microswitch is below the playfield.
- `switch.matrix-22.sensor.1`: the top edge of the lowered drop target; the lever of its microswitch is below the playfield.
- `switch.matrix-23.sensor.1`: the top edge of the lowered drop target; the lever of its microswitch is below the playfield.
- `switch.matrix-24.sensor.1`: the slot of the standup target.
- `switch.matrix-25.sensor.1`: the top edge of the lowered drop target; the lever of its microswitch is below the playfield.
- `switch.matrix-26.sensor.1`: the top edge of the lowered drop target; the lever of its microswitch is below the playfield.
- `switch.matrix-27.sensor.1`: the top edge of the lowered drop target; the lever of its microswitch is below the playfield.
- `switch.matrix-28.sensor.1`: the slot at the spinner in which the pusher of its leaf switch stands.
- `switch.matrix-29.sensor.1`: the slot beside the gate at the front end of the ramp, in which the pusher of its leaf switch stands.
- `switch.matrix-30.sensor.1`: the slot beside the right chute, below the bracket that holds a flag over the lane; the pusher of its leaf switch stands in it.
- `switch.matrix-31.sensor.1`: the slot beside the gate at the front end of the ramp, in which the pusher of its leaf switch stands.
- `switch.matrix-32.sensor.1`: the point where the microswitch's bent wire reaches the slot of the lock lane.
- `switch.matrix-33.sensor.1`: the point where the microswitch's bent wire reaches the slot of the lock lane.
- `switch.matrix-34.sensor.1`: the tip of the switch's flat lever over the eject hole at the end of the lock lane.
- `switch.matrix-35.sensor.1`: the standup target's leaf switch in its slot.
- `switch.matrix-36.sensor.1`: the standup target's leaf switch in its slot.
- `switch.matrix-37.sensor.1`: the standup target's leaf switch in its slot.
- `switch.matrix-38.sensor.1`: the standup target's leaf switch in its slot.
- `switch.matrix-39.sensor.1`: the standup target's leaf switch in its slot.
- `switch.matrix-40.sensor.1`: the standup target's leaf switch in its slot.
- `switch.matrix-41.sensor.1`: the standup target's leaf switch in its slot.
- `switch.matrix-43.sensor.1`: the slot of the kicker arm in the playfield; its leaf switches stand in the round holes beside it.
- `switch.matrix-44.sensor.1`: the slot of the kicker arm in the playfield; its leaf switches stand in the round holes beside it.
- `switch.matrix-48.sensor.1`: the blades of the leaf switch on the lower right flipper's bracket below the playfield.

## Extrapolated placements

- `solenoid.12.emitter.1`: extrapolated from photographs of two boards that agree within 0.0059 (bare-board-1-top: 0.0785 beyond its controls, 18 controls held out over 0.1672, worst error 0.0059; bare-board-2-top: 0.0775 beyond its controls, 18 controls held out over 0.1672, worst error 0.0047).
- `solenoid.19.emitter.1`: extrapolated from photographs of two boards that agree within 0.0029 (underside-1-middle: 0.0289 beyond its controls, 2 controls held out over 0.1489, worst error 0.0021; underside-2-front: 0.0315 beyond its controls, 2 controls held out over 0.1065, worst error 0.0044).
- `switch.matrix-11.sensor.1`: extrapolated from photographs of two boards that agree within 0.0025 (bare-board-1-top: 0.0573 beyond its controls, 14 controls held out over 0.1534, worst error 0.0033; bare-board-2-top: 0.0572 beyond its controls, 14 controls held out over 0.1534, worst error 0.0069).
- `switch.matrix-18.sensor.1`: extrapolated from photographs of two boards that agree within 0.0022 (bare-board-1-top: 0.0201 beyond its controls, 5 controls held out over 0.2291, worst error 0.0043; bare-board-2-top: 0.0223 beyond its controls, 5 controls held out over 0.2291, worst error 0.0039).
- `switch.matrix-32.sensor.1`: extrapolated from photographs of two boards that agree within 0.0012 (underside-2-rear: 0.0085 beyond its controls, 2 controls held out over 0.256, worst error 0.0044; underside-3: 0.0062 beyond its controls, 2 controls held out over 0.2559, worst error 0.0054).
- `switch.matrix-33.sensor.1`: extrapolated from photographs of two boards that agree within 0.0003 (underside-2-rear: 0.0034 beyond its controls, 2 controls held out over 0.256, worst error 0.0044; underside-3: 0 beyond its controls, largest leave-one-out error 0.0087).
- `switch.matrix-34.sensor.1`: extrapolated from photographs of two boards that agree within 0.0147 (underside-1-rear: 0.1671 beyond its controls, 3 controls held out over 0.394, worst error 0.0203; underside-2-rear: 0 beyond its controls, largest leave-one-out error 0.0114).

## Lizard head

The two eyes and the ramp-tongue switch stand above the playfield. Each part is located from two photographs of one assembled machine, whose cameras are fitted to flat parts of the playfield, and again on a second machine, which has to agree within 0.025. The bolt of the right ramp, above the hole of its post, checks the cameras. All three placements are `validated`.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `machine-1-close` | machine of advertisement 216276 | 16 | 1.9 | 4.0 |
| `machine-1-whole` | machine of advertisement 216276 | 56 | 2.1 | 5.3 |
| `machine-2-head` | machine of advertisement 139469 | 12 | 4.1 | 9.6 |
| `machine-2-upper` | machine of advertisement 139469 | 16 | 6.9 | 11.9 |

| Part | x | y | Checked against | Offset |
| --- | ---: | ---: | --- | ---: |
| left-eye | 0.431 | 0.079 | - | - |
| left-eye machine 2 | 0.426 | 0.074 | left-eye | 0.007 |
| post-rear-right machine 2 | 0.864 | 0.048 | post-hole-rear-right | 0.011 |
| ramp-tab-left | 0.338 | 0.069 | - | - |
| ramp-tab-left machine 2 | 0.343 | 0.069 | ramp-tab-left | 0.005 |
| ramp-tab-right | 0.754 | 0.072 | - | - |
| ramp-tab-right machine 2 | 0.76 | 0.065 | ramp-tab-right | 0.009 |
| right-eye | 0.665 | 0.081 | - | - |
| right-eye machine 2 | 0.663 | 0.074 | right-eye | 0.008 |
| tongue-fork | 0.553 | 0.138 | - | - |
| tongue-fork machine 2 | 0.558 | 0.136 | tongue-fork | 0.005 |

- `switch.matrix-42.sensor.1` (0.546, 0.098): the middle of the switch's actuator wire, which lies across the line where the tongue is riveted to the two ramps. The lizard head hides it. Both ends of the frame were located by cameras, the two lugs inside the ramps and the inner end of the tongue's slit, and the manual's drawing says how far between them the wire lies.
- `solenoid.13.emitter.1` (0.431, 0.079): the pupil of each of the lizard's eyes; the two flash bulbs stand behind the eyes on the sides of the bracket below the head.
- `solenoid.13.emitter.2` (0.665, 0.081): the pupil of each of the lizard's eyes; the two flash bulbs stand behind the eyes on the sides of the bracket below the head.

The manual's drawing puts the tongue switch's wire 0.403 of the way from the lugs to the slit. The second machine gives a point 0.006 away, and the table's own trigger lies 0.017 away.

A second reader read the pupils again on all four photographs, without the first reads. Every lens that the controls of each photograph allow was tried. "Mixed" takes every mixture of the two readers' reads and decides; "worst" moves all reads in the worst directions at once. The limit is 0.025. The focal lengths tried, in lengths of each photograph's long side: `machine-1-close` 0.685 to 0.751; `machine-1-whole` 0.711 to 0.76; `machine-2-head` 0.787 to 1.459; `machine-2-upper` 1.167 to 1.315. A range ends where the residual of the controls has grown by 10 %.

| Eye | Read error, pixels | Moves, mixed | Moves, worst | Machines apart, mixed | Machines apart, worst |
| --- | ---: | ---: | ---: | ---: | ---: |
| left-eye | 1.1 | 0.004 | 0.006 | - | - |
| left-eye machine 2 | 5.3 | 0.005 | 0.01 | 0.016 | 0.022 |
| right-eye | 9.8 | 0.008 | 0.022 | - | - |
| right-eye machine 2 | 8.5 | 0.005 | 0.013 | 0.017 | 0.041 |

Not used: mouth, fangs and tongue tips: the head's mouth lies in front of the actuator wire of switch 42 and the prongs of the tongue move, so neither places the switch.

## Unswitched general illumination

The playfield's 27 general-illumination sockets are always lit while the machine is on. No controller output reaches them, so the definition has no device for them. They were measured with the other lamp holes and every one is confirmed.

| Socket | x | y |
| --- | ---: | ---: |
| gi-g01 | 0.414 | 0.038 |
| gi-g02 | 0.729 | 0.044 |
| gi-g03 | 0.872 | 0.037 |
| gi-g04 | 0.531 | 0.062 |
| gi-g05 | 0.651 | 0.072 |
| gi-g06 | 0.172 | 0.079 |
| gi-g07 | 0.15 | 0.11 |
| gi-g08 | 0.853 | 0.119 |
| gi-g09 | 0.916 | 0.159 |
| gi-g10 | 0.076 | 0.171 |
| gi-g12 | 0.194 | 0.221 |
| gi-g14 | 0.774 | 0.256 |
| gi-g15 | 0.857 | 0.28 |
| gi-g16 | 0.84 | 0.329 |
| gi-g17 | 0.674 | 0.334 |
| gi-g18 | 0.121 | 0.34 |
| gi-g20 | 0.447 | 0.375 |
| gi-g21 | 0.374 | 0.389 |
| gi-g22 | 0.639 | 0.381 |
| gi-g23 | 0.783 | 0.41 |
| gi-g24 | 0.441 | 0.439 |
| gi-g25 | 0.067 | 0.441 |
| gi-g27 | 0.862 | 0.561 |
| gi-g28 | 0.182 | 0.67 |
| gi-g29 | 0.216 | 0.738 |
| gi-g30 | 0.729 | 0.67 |
| gi-g31 | 0.696 | 0.739 |
