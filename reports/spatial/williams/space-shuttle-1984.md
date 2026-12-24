# Space Shuttle (Williams 1984) spatial audit

35 switches, 55 lamps and 16 coils have one placement each, except `flasher.shuttle-flash-lamps` with 2 and `flasher.space-flash-lamps` with 2 and `lamp.flipper-return-lanes` with 2 and `lamp.outlane-shuttle-arrow` with 2 and `lamp.stop-score-x2-playfield` with 2 and `lamp.up-post` with 2 and `relay.general-illumination` with 29, 140 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a scan of an unused playfield that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.025 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Pixel reads by independent readers who were given the pictures, a list of parts and key pictures with their names, and saw no table or definition data. The playfield picture and the bare boards, the undersides and the assembled playfields were read separately.

Every page was fitted and every read projected onto the playfield picture. A read that had been taken for a neighbouring part was dropped, not moved: the front nut on the bare underside, one slingshot hole on the sanded board, four flat parts on the wired undersides 1, and four on underside 4. The strap bolts at the two front corners stand in the corner holes of the bare boards and serve as controls there.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-board-1-top` | advertisement 188935: the bare playfield from above | 138 | 0.007 | 0.0072 |
| `bare-board-1-underside` | advertisement 188935: the same bare board from below, a mirror view | 129 | 0.0066 | 0.0068 |
| `bare-board-2-top` | advertisement 83867: a sanded playfield from above, with some parts still mounted below it | 131 | 0.0098 | 0.01 |
| `playfield-picture` | playfield picture of the retained table, a scan of an unused playfield drawn edge to edge | frame | - | - |
| `underside-1-front` | advertisement 190647: front half of a wired underside, a mirror view with the front at the top | 30 | 0.0111 | 0.0131 |
| `underside-1-rear` | advertisement 190647: rear half of the same wired underside | 33 | 0.0053 | 0.0062 |
| `underside-2` | advertisement 218731: wired underside of the version with three bulbs behind each flash window | 37 | 0.0045 | 0.0057 |
| `underside-3` | advertisement 193004: wired underside | 28 | 0.0041 | 0.005 |
| `underside-4` | advertisement 177805: wired underside, taken from the front | 27 | 0.0083 | 0.0091 |

## Projections

- `lamp.up-post.emitter.1`: the two sockets that lie sideways below the post's bracket, each where its barrel passes under the plate.
- `lamp.up-post.emitter.2`: the two sockets that lie sideways below the post's bracket, each where its barrel passes under the plate.
- `lamp.release-multi-ball.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-multiplier-2x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-multiplier-3x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-multiplier-4x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-multiplier-5x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-multiplier-6x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-multiplier-7x.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.flipper-return-lanes.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.flipper-return-lanes.emitter.2`: the insert; its bulb stands in a socket below it.
- `lamp.left-lock.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shuttle-s.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shuttle-h.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shuttle-u.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shuttle-t-drop-target.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shuttle-t.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shuttle-l.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shuttle-e.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-lock.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-jet-bumper.emitter.1`: the jet bumper's centre; the bulb is in the bumper's body.
- `lamp.right-jet-bumper.emitter.1`: the jet bumper's centre; the bulb is in the bumper's body.
- `lamp.bottom-jet-bumper.emitter.1`: the jet bumper's centre; the bulb is in the bumper's body.
- `lamp.gate-open.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.top-lane-u.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.top-lane-s.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.top-lane-a.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-holdover.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.spinner-1-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.spinner-2-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.spinner-4-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.extra-ball-when-lit.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shoot-again-playfield.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.outlane-shuttle-arrow.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.outlane-shuttle-arrow.emitter.2`: the insert; its bulb stands in a socket below it.
- `lamp.shuttle-20-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shuttle-50-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shuttle-100-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.50-000-and-bonus-holdover.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.100-000-and-outlanes.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.extra-ball.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.scores-special.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.stop-score-x2-playfield.emitter.1`: the two sockets below the insert, the rear one first.
- `lamp.stop-score-x2-playfield.emitter.2`: the two sockets below the insert, the rear one first.
- `lamp.bonus-1-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-2-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-3-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-4-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-5-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-6-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-7-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-8-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-9-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-10-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-20-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-30-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-40-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-50-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.bonus-60-000.emitter.1`: the insert; its bulb stands in a socket below it.
- `coil.outhole-kicker.effect.1`: the lower left end of the ball trough's slot, where the outhole kicker strikes a drained ball; the coil hangs below the playfield.
- `coil.ball-ramp-release.effect.1`: the upper right end of the ball trough's slot, where the ball leaves for the shooter lane; the coil hangs below the playfield.
- `coil.left-eject-hole.effect.1`: the eject hole; the coil and its switch hang below it.
- `coil.right-eject-hole.effect.1`: the eject hole; the coil and its switch hang below it.
- `coil.t-drop-target-reset.effect.1`: the drop target that it raises; the coil hangs below the playfield.
- `coil.up-post.effect.1`: the hole of the post between the flippers, which both post coils move; the coils hang below it.
- `coil.down-post.effect.1`: the hole of the post between the flippers, which both post coils move; the coils hang below it.
- `flasher.space-flash-lamps.emitter.1`: the two clip sockets below the flash window, the rear one first.
- `flasher.space-flash-lamps.emitter.2`: the two clip sockets below the flash window, the rear one first.
- `flasher.shuttle-flash-lamps.emitter.1`: the two clip sockets below the flash window, the rear one first.
- `flasher.shuttle-flash-lamps.emitter.2`: the two clip sockets below the flash window, the rear one first.
- `relay.general-illumination.emitter.1`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.2`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.3`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.4`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.5`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.6`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.7`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.8`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.9`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.10`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.11`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.12`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.13`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.14`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.15`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.16`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.17`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.18`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.19`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.20`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.21`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.22`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.23`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.24`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.25`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.26`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.27`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.28`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `relay.general-illumination.emitter.29`: the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox.
- `coil.outlane-gate.effect.1`: the hole of the gate's shaft; the coil lies beside it below the playfield.
- `coil.left-kicker.effect.1`: the slot of the kicker arm in the playfield.
- `coil.right-kicker.effect.1`: the slot of the kicker arm in the playfield.
- `coil.left-jet-bumper.effect.1`: the jet bumper's centre, the printed ring on the playfield.
- `coil.lower-jet-bumper.effect.1`: the jet bumper's centre, the printed ring on the playfield.
- `coil.right-jet-bumper.effect.1`: the jet bumper's centre, the printed ring on the playfield.
- `switch.outhole.sensor.1`: the tip of the switch's flat lever, which lies over the lower left end of the ball trough's slot.
- `switch.ball-ramp-top-trough.sensor.1`: the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield.
- `switch.ball-ramp-middle-trough.sensor.1`: the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield.
- `switch.ball-ramp-lower-trough-release-position.sensor.1`: the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield.
- `switch.right-outlane.sensor.1`: the slot of the rollover.
- `switch.left-flipper-return-lane.sensor.1`: the slot of the rollover.
- `switch.right-flipper-return-lane.sensor.1`: the slot of the rollover.
- `switch.left-eject-hole.sensor.1`: the eject hole, over which the switch's lever ends.
- `switch.shuttle-target-s.sensor.1`: the standup target where it meets the playfield; its leaf switch stands behind it in the same slot.
- `switch.shuttle-target-h.sensor.1`: the standup target where it meets the playfield; its leaf switch stands behind it in the same slot.
- `switch.shuttle-target-u.sensor.1`: the standup target where it meets the playfield; its leaf switch stands behind it in the same slot.
- `switch.shuttle-t-drop-target.sensor.1`: the slot of the single drop target.
- `switch.shuttle-target-t.sensor.1`: the standup target where it meets the playfield; its leaf switch stands behind it in the same slot.
- `switch.shuttle-target-l.sensor.1`: the standup target where it meets the playfield; its leaf switch stands behind it in the same slot.
- `switch.shuttle-target-e.sensor.1`: the standup target where it meets the playfield; its leaf switch stands behind it in the same slot.
- `switch.right-eject-hole.sensor.1`: the eject hole, over which the switch's lever ends.
- `switch.left-jet-bumper.sensor.1`: the jet bumper's centre, the printed ring on the playfield.
- `switch.right-jet-bumper.sensor.1`: the jet bumper's centre, the printed ring on the playfield.
- `switch.lower-jet-bumper.sensor.1`: the jet bumper's centre, the printed ring on the playfield.
- `switch.left-outlane.sensor.1`: the slot of the rollover.
- `switch.top-lane-u.sensor.1`: the slot of the rollover.
- `switch.top-lane-s.sensor.1`: the slot of the rollover.
- `switch.top-lane-a.sensor.1`: the slot of the rollover.
- `switch.ball-shooter-lane.sensor.1`: the slot of the rollover.
- `switch.spinner.sensor.1`: the hole in which the spinner's crank meets the tip of the long leaf switch below the playfield; the spinner itself stands to the right of it.
- `switch.left-kicker-slingshot.sensor.1`: the slot of the kicker arm in the playfield; its leaf switches stand in the round holes in front of it and behind it.
- `switch.right-kicker-slingshot.sensor.1`: the slot of the kicker arm in the playfield; its leaf switches stand in the round holes in front of it and behind it.
- `switch.lane-change-right-flipper.sensor.1`: the clamped block of the leaf switch below the playfield, beside the right flipper's coil.
- `switch.bottom-left-standup.sensor.1`: the hole in which the leaf switch's blade stands behind the rubber.
- `switch.left-lower-standup.sensor.1`: the hole in which the leaf switch's blade stands behind the rubber.
- `switch.left-upper-standup.sensor.1`: the hole in which the leaf switch's blade stands behind the rubber.
- `switch.center-standup.sensor.1`: the hole in which the leaf switch's blade stands behind the rubber.
- `switch.upper-right-standup.sensor.1`: the hole in which the leaf switch's blade stands behind the rubber.
- `switch.lower-right-standup.sensor.1`: the hole in which the leaf switch's blade stands behind the rubber.
- `switch.playfield-tilt.sensor.1`: the middle between the two screws of the switch's bracket below the playfield; its long leaf points to the front.

## Extrapolated placements

- `relay.general-illumination.emitter.10`: extrapolated from photographs of two boards that agree within 0.0022 (bare-board-1-top: 0.0113 beyond its controls, 2 controls held out over 0.0375, worst error 0.002; bare-board-2-top: 0.01 beyond its controls, 2 controls held out over 0.0576, worst error 0.0045).
- `relay.general-illumination.emitter.11`: extrapolated from photographs of two boards that agree within 0.0009 (bare-board-1-top: 0.032 beyond its controls, 6 controls held out over 0.1345, worst error 0.0025; bare-board-2-top: 0.0329 beyond its controls, 6 controls held out over 0.1345, worst error 0.0054).
- `switch.ball-shooter-lane.sensor.1`: extrapolated from photographs of two boards that agree within 0.0033 (bare-board-1-top: 0.0591 beyond its controls, 18 controls held out over 0.1504, worst error 0.003; bare-board-2-top: 0.0732 beyond its controls, 6 controls held out over 0.1931, worst error 0.0028).

## Raised parts

7 more devices stand above the playfield or on the ramp. Each is located from two photographs of one assembled machine, whose cameras are fitted to flat parts of the playfield, and again on a second machine, which has to agree within 0.025. Posts, bumper caps, the "T" drop target and a corner screw, each above its own hole, check the cameras. All seven placements are `validated`.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `machine-1-rear-ramp` | machine of advertisement 204982 | 15 | 4.1 | 8.0 |
| `machine-1-whole` | machine of advertisement 204982 | 54 | 3.1 | 6.6 |
| `machine-2-rear` | machine of advertisement 209361 | 12 | 2.9 | 4.9 |
| `machine-2-upper` | machine of advertisement 209361 | 25 | 5.2 | 13.2 |
| `machine-3-upper` | machine of advertisement 190647 | 29 | 3.9 | 8.3 |
| `machine-3-whole` | machine of advertisement 190647 | 54 | 2.6 | 6.4 |

| Part | x | y | Checked against | Offset |
| --- | ---: | ---: | --- | ---: |
| cap-left machine 1 | 0.118 | 0.221 | bumper-left | 0.005 |
| cap-left machine 2 | 0.123 | 0.222 | bumper-left | 0.008 |
| cap-left machine 3 | 0.122 | 0.223 | bumper-left | 0.008 |
| cap-lower machine 1 | 0.223 | 0.311 | bumper-lower | 0.007 |
| cap-lower machine 3 | 0.225 | 0.311 | bumper-lower | 0.008 |
| cap-right machine 1 | 0.351 | 0.226 | bumper-right | 0.006 |
| cap-right machine 2 | 0.35 | 0.218 | bumper-right | 0.003 |
| cap-right machine 3 | 0.353 | 0.226 | bumper-right | 0.006 |
| drop-target-1 | 0.555 | 0.289 | - | - |
| drop-target-1 machine 2 | 0.553 | 0.286 | drop-target-1 | 0.003 |
| drop-target-1 machine 3 | 0.559 | 0.285 | drop-target-1 | 0.006 |
| drop-target-2 | 0.568 | 0.262 | - | - |
| drop-target-2 machine 2 | 0.568 | 0.257 | drop-target-2 | 0.005 |
| drop-target-2 machine 3 | 0.569 | 0.266 | drop-target-2 | 0.004 |
| drop-target-3 | 0.579 | 0.236 | - | - |
| drop-target-3 machine 2 | 0.582 | 0.227 | drop-target-3 | 0.009 |
| drop-target-3 machine 3 | 0.584 | 0.233 | drop-target-3 | 0.005 |
| post-b machine 1 | 0.666 | 0.341 | post-hole-b | 0.002 |
| post-b machine 2 | 0.665 | 0.338 | post-hole-b | 0.002 |
| post-b machine 3 | 0.667 | 0.339 | post-hole-b | 0.0 |
| post-l machine 2 | 0.384 | 0.323 | post-hole-l | 0.002 |
| post-r machine 1 | 0.522 | 0.327 | post-hole-r | 0.002 |
| post-r machine 2 | 0.521 | 0.323 | post-hole-r | 0.003 |
| post-r machine 3 | 0.52 | 0.327 | post-hole-r | 0.004 |
| ramp-lower-gate | 0.475 | 0.235 | - | - |
| ramp-lower-gate machine 2 | 0.471 | 0.227 | ramp-lower-gate | 0.009 |
| ramp-lower-gate machine 3 | 0.478 | 0.235 | ramp-lower-gate | 0.003 |
| ramp-target | 0.741 | 0.097 | - | - |
| ramp-target machine 3 | 0.747 | 0.093 | ramp-target | 0.007 |
| ramp-upper-bracket | 0.92 | 0.122 | - | - |
| ramp-upper-bracket machine 2 | 0.922 | 0.117 | ramp-upper-bracket | 0.005 |
| screw-rear machine 1 | 0.948 | 0.049 | post-hole-rear | 0.018 |
| screw-rear machine 2 | 0.945 | 0.048 | post-hole-rear | 0.017 |
| t-target machine 1 | 0.452 | 0.354 | t-slot | 0.002 |
| t-target machine 2 | 0.453 | 0.356 | t-slot | 0.0 |
| t-target machine 3 | 0.455 | 0.357 | t-slot | 0.002 |

- `coil.three-bank-drop-target-reset.effect.1` (0.568, 0.262): the middle one of the three drop targets that it raises; the coil hangs below the playfield.
- `switch.long-ramp-upper-switch.sensor.1` (0.92, 0.122): the middle between the two screws of the metal bracket that spans the ramp; the leaf switch and its wire gate hang from it.
- `switch.left-drop-target.sensor.1` (0.555, 0.289): the top edge of the drop target; the contact that reads it is on the target bank below the playfield.
- `switch.center-drop-target.sensor.1` (0.568, 0.262): the top edge of the drop target; the contact that reads it is on the target bank below the playfield.
- `switch.right-drop-target.sensor.1` (0.579, 0.236): the top edge of the drop target; the contact that reads it is on the target bank below the playfield.
- `switch.ramp-bull-s-eye-target.sensor.1` (0.741, 0.097): the centre of the bull's-eye target.
- `switch.long-ramp-lower-switch.sensor.1` (0.475, 0.235): the middle of the wire gate's axle in the toy shuttle's nose; the microswitch that the gate works is screwed into the shuttle's underside.

Not used: screw-rear on machine 3: its two photographs place the screw 0.034 from the hole of its post, over the limit, so machine 3 measures nothing in the rear right corner; its reads would put the bracket of the upper ramp switch at 0.930, 0.112.
