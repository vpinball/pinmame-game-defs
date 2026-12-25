# Jurassic Park (Data East 1993) spatial audit

27 switches, 52 lamps and 27 coils have one placement each, except `device.flasher-1-top-middle` with 2 and `device.flasher-2-middle-right` with 3 and `device.flasher-3` with 4 and `device.flasher-4-right` with 4 and `device.flasher-5-left` with 4 and `device.flasher-6-middle-left` with 3 and `device.flasher-7` with 4 and `device.flasher-8` with 2 and `device.gi` with 31 and `lamp.outputs-1` with 2 and `lamp.outputs-10` with 2 and `lamp.outputs-19` with 2 and `lamp.outputs-28` with 2 and `lamp.outputs-55` with 2, 194 in all, and every one is `validated` except `lamp.outputs-17.emitter-l17`, `lamp.outputs-18.emitter-l18`, `device.gi.emitter-32`, `device.gi.emitter-33`, `switch.t-rex-trough.sensor-sw59`, `switch.right-scoop-trough.sensor-sw60`, which are `observed`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, which the table's author drew over a real playfield, perhaps over the retained scan (the two count as one source), so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.025 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured every picture on enlarged tiles with a pixel grid. They got the picture and a description of each part, but no table coordinates and no other reader's result. Most pages were read twice, and the seed holds the mean of two reads that agree, or the first reader's.

Every read of a part is compared with the other pages in the playfield's frame. A read that lies far from all others was looked at again on the picture. Reads that turned out to show another part, or a part that a plastic hides, were left out; the retained reads keep them. The bare board's first read of the apron hole is the small hole on the left, and one page's names of the covered holes were one off; both are corrected here.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-restored` | Bare restored playfield, post 4111079 | 151 | 0.0113 | 0.012 |
| `board-restored-lit` | The same board with its G.I. bulbs lit, post 4114361 | 106 | 0.0107 | 0.0111 |
| `board-scan` | Scan of a bare playfield | 90 | 0.0106 | 0.0108 |
| `front-no-apron` | Front of the same playfield, listing 40301 | 34 | 0.0065 | 0.007 |
| `lamp-drawing` | Lamp location drawing, PDF page 33 | 87 | 0.0103 | 0.0105 |
| `table-playfield` | The table's own playfield picture, drawn edge to edge | frame | - | - |
| `under-1` | Wired underside, whole, post 4125098 | 65 | 0.0096 | 0.01 |
| `under-2-front` | Wired underside, front, listing 32194 | 27 | 0.008 | 0.0099 |
| `under-3` | Wired underside, whole, listing 32634 | 27 | 0.0097 | 0.0106 |
| `under-4` | Wired underside, whole, listing 33488 | 72 | 0.0115 | 0.0118 |
| `whole-no-apron` | Playfield without its apron, whole, listing 40301 | 87 | 0.0083 | 0.0089 |

## Projections

- `lamp.outputs-1.emitter-l1`: the two windows in the board; one bulb stands below each.
- `lamp.outputs-1.emitter-l1a`: the two windows in the board; one bulb stands below each.
- `lamp.outputs-3.emitter-l3`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-4.emitter-l4`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-5.emitter-l5`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-6.emitter-l6`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-7.emitter-l7`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-8.emitter-l8`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-10.emitter-l10`: the window in the board, and the hole at the rear behind the captive ball, in which the second bulb stands.
- `lamp.outputs-10.emitter-l10a`: the window in the board, and the hole at the rear behind the captive ball, in which the second bulb stands.
- `lamp.outputs-11.emitter-l11`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-12.emitter-l12`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-13.emitter-l13`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-14.emitter-l14`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-15.emitter-l15`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-16.emitter-l16`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-19.emitter-l19`: the two windows in the board; one bulb stands below each.
- `lamp.outputs-19.emitter-l19a`: the two windows in the board; one bulb stands below each.
- `lamp.outputs-20.emitter-l20`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-21.emitter-l21`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-22.emitter-l22`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-23.emitter-l23`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-24.emitter-l24`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-25.emitter-l25`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-26.emitter-l26`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-27.emitter-l27`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-28.emitter-l28`: the two windows in the board; one bulb stands below each.
- `lamp.outputs-28.emitter-l28a`: the two windows in the board; one bulb stands below each.
- `lamp.outputs-29.emitter-l29`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-30.emitter-l30`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-31.emitter-l31`: the jet bumper's centre; the bulb is in the bumper's body.
- `lamp.outputs-32.emitter-l32`: the jet bumper's centre; the bulb is in the bumper's body.
- `lamp.outputs-35.emitter-l35`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-36.emitter-l36`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-37.emitter-l37`: the T-Rex window of the map, and the bulb on the T-Rex paddock's box, which stands above the board.
- `lamp.outputs-38.emitter-l38`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-39.emitter-l39`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-40.emitter-l40`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-41.emitter-l41`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-42.emitter-l42`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-43.emitter-l43`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-44.emitter-l44`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-45.emitter-l45`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-49.emitter-l49`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-50.emitter-l50`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-51.emitter-l51`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-52.emitter-l52`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-53.emitter-l53`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-54.emitter-l54`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-55.emitter-l55`: the two windows in the board; one bulb stands below each.
- `lamp.outputs-55.emitter-l55a`: the two windows in the board; one bulb stands below each.
- `lamp.outputs-56.emitter-l56`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-59.emitter-l59`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-61.emitter-l61`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-62.emitter-l62`: the jet bumper's centre; the bulb is in the bumper's body.
- `lamp.outputs-63.emitter-l63`: the window in the board; the bulb stands in a socket below it.
- `lamp.outputs-64.emitter-l64`: the wide window in the board; both bulbs stand below it.
- `device.boat-dock-eject.effect-sw56`: the ball's hole in the board; the coil and the switch hang below it.
- `device.trough-release.effect-ballrelease`: the rear right end of the ball trough, where the staged ball rests, from which the coil lifts it into the shooter lane.
- `device.autolaunch.effect-plunger1`: the front end of the shooter lane's slot, where the launcher's plunger strikes the ball.
- `device.left-scoop-eject.effect-sw35`: the ball's hole in the board; the coil and the switch hang below it.
- `device.right-vuk.effect-vuk`: the ball's hole in the board; the coil and the switch hang below it.
- `device.ramp-diverter.effect-diverter_on`: the hole of the diverter's pivot in the board.
- `device.t-rex-saucer-eject.effect-sw55`: the ball's hole in the board; the coil and the switch hang below it.
- `device.raptor-pit.effect-sw29`: the slot in the raptor pit's lane, along which the kicker strikes the ball.
- `device.gi.emitter-1`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-2`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-3`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-4`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-5`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-6`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-7`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-8`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-9`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-10`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-11`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-12`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-13`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-14`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-15`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-16`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-17`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-18`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-19`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-20`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-21`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-22`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-23`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-24`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-25`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-26`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-27`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-28`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-29`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-30`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.gi.emitter-31`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board.
- `device.t-rex-left-right-select.effect-trex-pivot`: the middle of the opening in the board in which the dinosaur stands; its switches, motors, relays and jaw coil belong to the mechanism above and below it.
- `device.t-rex-mouth.effect-trex-jaw`: the middle of the opening in the board in which the dinosaur stands; its switches, motors, relays and jaw coil belong to the mechanism above and below it.
- `device.t-rex-up-down-motor.effect-trex-pivot`: the middle of the opening in the board in which the dinosaur stands; its switches, motors, relays and jaw coil belong to the mechanism above and below it.
- `device.t-rex-left-right-motor-on-off.effect-trex-pivot`: the middle of the opening in the board in which the dinosaur stands; its switches, motors, relays and jaw coil belong to the mechanism above and below it.
- `device.trough-lockout.effect-lockout`: the coil of the Lock Ball Assembly below the board, on two photographs of one machine; the manual's coil drawing prints its number 0.01 away.
- `device.top-jet-bumper.effect-sw45`: the jet bumper's centre.
- `device.left-jet-bumper.effect-sw46`: the jet bumper's centre.
- `device.right-jet-bumper.effect-sw47`: the jet bumper's centre.
- `device.left-slingshot.effect-leftslingshot`: the slot of the kicker arm in the board.
- `device.right-slingshot.effect-rightslingshot`: the slot of the kicker arm in the board.
- `device.flasher-1-top-middle.emitter-l1r`: the two holes of the flash lamps in the raptor pit.
- `device.flasher-1-top-middle.emitter-l1ra`: the two holes of the flash lamps in the raptor pit.
- `device.flasher-2-middle-right.emitter-l2rb`: the hole at the right front, the hole of the dome on the right side and the window beside it.
- `device.flasher-2-middle-right.emitter-l2r`: the hole at the right front, the hole of the dome on the right side and the window beside it.
- `device.flasher-2-middle-right.emitter-l2ra`: the hole at the right front, the hole of the dome on the right side and the window beside it.
- `device.flasher-3.emitter-l3r`: the four windows along the two orbits.
- `device.flasher-3.emitter-l3ra`: the four windows along the two orbits.
- `device.flasher-3.emitter-l3rb`: the four windows along the two orbits.
- `device.flasher-3.emitter-l3rd`: the four windows along the two orbits.
- `device.flasher-4-right.emitter-l4r`: windows 1, 3 and 5 under the right ramp and the hole of the red dome in the rear right corner.
- `device.flasher-4-right.emitter-l4ra`: windows 1, 3 and 5 under the right ramp and the hole of the red dome in the rear right corner.
- `device.flasher-4-right.emitter-l4rb`: windows 1, 3 and 5 under the right ramp and the hole of the red dome in the rear right corner.
- `device.flasher-4-right.emitter-l4rc`: windows 1, 3 and 5 under the right ramp and the hole of the red dome in the rear right corner.
- `device.flasher-5-left.emitter-l5r`: windows 2, 4 and 6 under the right ramp and the hole of the red dome in the rear left corner.
- `device.flasher-5-left.emitter-l5ra`: windows 2, 4 and 6 under the right ramp and the hole of the red dome in the rear left corner.
- `device.flasher-5-left.emitter-l5rb`: windows 2, 4 and 6 under the right ramp and the hole of the red dome in the rear left corner.
- `device.flasher-5-left.emitter-l5rc`: windows 2, 4 and 6 under the right ramp and the hole of the red dome in the rear left corner.
- `device.flasher-6-middle-left.emitter-l6ra`: the hole at the left front, the hole of the dome on the left side and the window beside it.
- `device.flasher-6-middle-left.emitter-l6r`: the hole at the left front, the hole of the dome on the left side and the window beside it.
- `device.flasher-6-middle-left.emitter-l6rb`: the hole at the left front, the hole of the dome on the left side and the window beside it.
- `device.flasher-7.emitter-l7ra`: the hole beside the T-Rex lane and the three holes between the bumpers.
- `device.flasher-7.emitter-l7rb`: the hole beside the T-Rex lane and the three holes between the bumpers.
- `device.flasher-7.emitter-l7rc`: the hole beside the T-Rex lane and the three holes between the bumpers.
- `device.flasher-7.emitter-l7rd`: the hole beside the T-Rex lane and the three holes between the bumpers.
- `device.flasher-8.emitter-l8r`: the hole behind the captive ball's target and the hole at the rear that it shares with the second bulb of lamp 10.
- `device.flasher-8.emitter-l8ra`: the hole behind the captive ball's target and the hole at the rear that it shares with the second bulb of lamp 10.
- `switch.shooter-lane-lockout.sensor-sw15`: the rear right end of the ball trough, where the staged ball rests on the switch.
- `switch.shooter-lane.sensor-swpls`: the middle of the slot at the foot of the shooter lane, in which the rollover's wire stands.
- `switch.outer-loop-low.sensor-sw17`: the slot in the board in which the rollover's wire stands.
- `switch.outer-loop-top.sensor-sw18`: the slot in the board in which the rollover's wire stands.
- `switch.inner-loop-low.sensor-sw19`: the slot in the board in which the rollover's wire stands.
- `switch.inner-loop-top.sensor-sw20`: the slot in the board in which the rollover's wire stands.
- `switch.right-outlane.sensor-sw21`: the slot in the board in which the rollover's wire stands.
- `switch.right-return.sensor-sw22`: the slot in the board in which the rollover's wire stands.
- `switch.left-return.sensor-sw23`: the slot in the board in which the rollover's wire stands.
- `switch.left-outlane.sensor-sw24`: the slot in the board in which the rollover's wire stands.
- `switch.raptor-pit.sensor-sw29`: the slot in the raptor pit's lane, in which the switch's wire stands.
- `switch.t-rex-right.sensor-trex-pivot`: the middle of the opening in the board in which the dinosaur stands; its switches, motors, relays and jaw coil belong to the mechanism above and below it.
- `switch.t-rex-left.sensor-trex-pivot`: the middle of the opening in the board in which the dinosaur stands; its switches, motors, relays and jaw coil belong to the mechanism above and below it.
- `switch.left-scoop.sensor-sw35`: the ball's hole in the board; the coil and the switch hang below it.
- `switch.t-rex-center.sensor-trex-pivot`: the middle of the opening in the board in which the dinosaur stands; its switches, motors, relays and jaw coil belong to the mechanism above and below it.
- `switch.middle-scoop-trough.sensor-sw37`: the scoop's hole in the board; the switch hangs below it.
- `switch.left-slingshot.sensor-leftslingshot`: the slot of the kicker arm in the board.
- `switch.right-slingshot.sensor-rightslingshot`: the slot of the kicker arm in the board.
- `switch.jet-bumper-top.sensor-sw45`: the jet bumper's centre.
- `switch.jet-bumper-left.sensor-sw46`: the jet bumper's centre.
- `switch.jet-bumper-right.sensor-sw47`: the jet bumper's centre.
- `switch.mosquito-captive-ball.sensor-sw48`: the slot of the captive ball's switch in the board.
- `switch.t-rex-saucer.sensor-sw55`: the ball's hole in the board; the coil and the switch hang below it.
- `switch.boat-dock-saucer.sensor-sw56`: the ball's hole in the board; the coil and the switch hang below it.
- `switch.t-rex-top-up.sensor-trex-pivot`: the middle of the opening in the board in which the dinosaur stands; its switches, motors, relays and jaw coil belong to the mechanism above and below it.
- `switch.t-rex-forward-down.sensor-trex-pivot`: the middle of the opening in the board in which the dinosaur stands; its switches, motors, relays and jaw coil belong to the mechanism above and below it.
- `switch.right-vuk.sensor-vuk`: the ball's hole in the board; the coil and the switch hang below it.

## Extrapolated placements

- `device.ramp-diverter.effect-diverter_on`: extrapolated from photographs of two boards that agree within 0.0025 (board-scan: 0.0212 beyond its controls, 9 controls held out over 0.0832, worst error 0.0049; board-restored: 0.0216 beyond its controls, 7 controls held out over 0.0487, worst error 0.007).
- `device.gi.emitter-15`: extrapolated from photographs of two boards that agree within 0.0037 (board-scan: 0.0055 beyond its controls, 2 controls held out over 0.0673, worst error 0.0035; board-restored: 0.0043 beyond its controls, 2 controls held out over 0.039, worst error 0.0052).
- `device.gi.emitter-20`: extrapolated from photographs of two boards that agree within 0.0004 (board-scan: 0.0112 beyond its controls, 2 controls held out over 0.0585, worst error 0.005; board-restored: 0.0108 beyond its controls, 2 controls held out over 0.0493, worst error 0.0119).
- `device.gi.emitter-28`: extrapolated from photographs of two boards that agree within 0.0134 (board-scan: 0.0102 beyond its controls, 2 controls held out over 0.0493, worst error 0.0053; board-restored: 0.0095 beyond its controls, 2 controls held out over 0.0493, worst error 0.0128).
- `device.gi.emitter-29`: extrapolated from photographs of two boards that agree within 0.0076 (board-scan: 0.0177 beyond its controls, 4 controls held out over 0.0387, worst error 0.0037; board-restored: 0.0165 beyond its controls, 2 controls held out over 0.0331, worst error 0.0059).
- `device.gi.emitter-30`: extrapolated from photographs of two boards that agree within 0.0076 (board-scan: 0.0016 beyond its controls, 2 controls held out over 0.0226, worst error 0.0016; board-restored: 0.0012 beyond its controls, 2 controls held out over 0.0235, worst error 0.0091).
- `device.gi.emitter-31`: extrapolated from photographs of two boards that agree within 0.0084 (board-scan: 0.0056 beyond its controls, 4 controls held out over 0.0244, worst error 0.0049; board-restored: 0.0047 beyond its controls, 2 controls held out over 0.0112, worst error 0.0117).
- `device.flasher-4-right.emitter-l4rc`: extrapolated from photographs of two boards that agree within 0.0143 (board-scan: 0.0541 beyond its controls, 11 controls held out over 0.1537, worst error 0.0066; board-restored: 0.0493 beyond its controls, 9 controls held out over 0.1245, worst error 0.0139).
- `device.flasher-5-left.emitter-l5rc`: extrapolated from photographs of two boards that agree within 0.0065 (board-scan: 0.0141 beyond its controls, 2 controls held out over 0.0413, worst error 0.0013; board-restored: 0.0131 beyond its controls, 2 controls held out over 0.0561, worst error 0.0084).
- `switch.left-outlane.sensor-sw24`: extrapolated from photographs of two boards that agree within 0.0051 (board-restored: 0.039 beyond its controls, 11 controls held out over 0.1583, worst error 0.0136; under-4: 0.0492 beyond its controls, 3 controls held out over 0.1179, worst error 0.0066).

## Unresolved

- `lamp.outputs-17.emitter-l17`: it was measured on one machine, and it does not stand there on every machine: seen from there, the part is off by 30.8 pixels on the machine of listing 40874 and 40.2 pixels on the machine of listing 40144, more than the 14 allowed. Resolution path: photographs of the part from two sides on further machines, to say where it usually stands.
- `lamp.outputs-18.emitter-l18`: it was measured on one machine, and it does not stand there on every machine: seen from there, the part is off by 51.6 pixels on the machine of listing 40874 and 51.6 pixels on the machine of listing 40144 and 25.0 pixels on the machine of listing 40258, more than the 14 allowed. Resolution path: photographs of the part from two sides on further machines, to say where it usually stands.
- `device.gi.emitter-32`: it was measured on one machine, and it does not stand there on every machine: seen from there, the part is off by 84.1 pixels on the machine of listing 28035, more than the 14 allowed. Resolution path: photographs of the part from two sides on further machines, to say where it usually stands.
- `device.gi.emitter-33`: it was measured on one machine, and it does not stand there on every machine: seen from there, the part is off by 50.5 pixels on the machine of listing 32194 and 21.7 pixels on the machine of listing 35635, more than the 14 allowed. Resolution path: photographs of the part from two sides on further machines, to say where it usually stands.
- `switch.t-rex-trough.sensor-sw59`: two photographs of two machines show the switch, but their lines of sight meet too flatly to give its height, which therefore comes from the assembly drawing. One photograph alone can put it 0.0218 from the published place, within the 0.025 allowed, and laying the drawing over the board puts it 0.02 away. No rule yet lets a drawing's depth settle a place. Resolution path: a sharp photograph of the underside's rear half from another side, with the clear subway fitted.
- `switch.right-scoop-trough.sensor-sw60`: two photographs of two machines show the switch, but their lines of sight meet too flatly to give its height, which therefore comes from the assembly drawing. One photograph alone can put it 0.0256 from the published place, more than the 0.025 allowed, and laying the drawing over the board puts it 0.035 away. No rule yet lets a drawing's depth settle a place. Resolution path: a sharp photograph of the underside's rear half from another side, with the clear subway fitted.

## Raised parts

17 photographs locate what stands above the board or hangs below it. The camera of each is fitted to flat parts at their register positions, and a part stands where the lines of sight of two or more photographs meet. The lamps and the wire loop are seen on several photographs of one machine. The targets, the ramp exit's strap and the trough's switches are seen on one photograph each of two or three machines, which fits only parts that sit alike on all of them.

Two independent readers measured every raised part on enlarged tiles with a pixel grid, each without the other's result and without any table coordinate. The first reader's reads are in reads, the second's in second_reads. The controls are reads of one reader.

| Photograph | Machine | Controls | Largest offset, pixels |
| --- | --- | ---: | ---: |
| `D` pinside_market_32194_6db5479bf8a3.jpg | machine of listing 32194 | 14 | 8.7 |
| `D1` pinside_market_32194_3ec3d4d73441.jpg | machine of listing 32194 | 16 | 16.5 |
| `D2` pinside_market_32194_592940950398.jpg | machine of listing 32194 | 31 | 11.4 |
| `F` pinside_market_33488_7519994edaa8.jpg | machine of listing 33488 | 79 | 11.5 |
| `H1` pinside_forum_4249640_aa3e3a45696f.jpeg | machine of post 4249640 | 44 | 6.6 |
| `H2` pinside_forum_4249640_999d88fa36ee.jpeg | machine of post 4249640 | 34 | 6.6 |
| `H3` pinside_forum_4249640_e66c89217513.jpeg | machine of post 4249640 | 38 | 8.2 |
| `J1` pinside_market_40874_804d316b5c6f.jpg | machine of listing 40874 | 19 | 7.2 |
| `J2` pinside_market_40874_e205c6529226.jpg | machine of listing 40874 | 14 | 7.4 |
| `J3` pinside_market_40874_21ba763510a8.jpg | machine of listing 40874 | 44 | 7.9 |
| `J4` pinside_market_40874_56cdddb72b18.jpg | machine of listing 40874 | 12 | 17.6 |
| `K1` pinside_market_40301_1cc26058491c.jpg | machine of listing 40301 | 19 | 8.9 |
| `K2` pinside_market_40301_f20cf57d9581.jpg | machine of listing 40301 | 57 | 8.1 |
| `L` pinside_market_40144_3c042728a389.jpg | machine of listing 40144 | 37 | 5.5 |
| `M` pinside_market_40258_c1f9a87170b8.jpg | machine of listing 40258 | 38 | 8.4 |
| `N` pinside_market_28035_eed0ca5fef83.jpg | machine of listing 28035 | 17 | 8.2 |
| `O` pinside_market_35635_3ef61eabf048.jpg | machine of listing 35635 | 14 | 7.7 |

Every photograph has its own lens. The test tries every lens, with and without distortion, that the photograph's controls allow, and moves all reads of a part at once by the readers' largest difference, at least one pixel, in the directions that hurt most. A place counts when it moves by no more than 0.025. The column of mixed readers takes either reader's own read on each photograph; it decides nothing.

The focal lengths tried, in lengths of each photograph's long side: `D` 0.658 to 0.752; `D1` 0.5 to 0.782; `D2` 0.5 to 0.763; `F` 0.5 to 2.761; `H1` 0.769 to 0.818; `H2` 0.783 to 0.852; `H3` 0.799 to 0.867; `J1` 0.808 to 0.854; `J2` 0.818 to 0.943; `J3` 0.816 to 0.866; `J4` 0.785 to 1.237; `K1` 0.703 to 1.144; `K2` 0.5 to 1.091; `L` 0.706 to 0.804; `M` 0.693 to 0.763; `N` 0.796 to 0.923; `O` 0.809 to 0.933. A range ends where the residual of the controls has grown by 10 %, but for the short end of `D1` and the short end of `D2` and the short end of `F` and the short end of `K2`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0.

| Part | x | y | Height | Photographs | Table object, offset | Read error, pixels | Moves by at most | Readers mixed |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| `arch-e` | 0.069 | 0.889 | 112 | 2 | `L48`, 0.01 | 1.0 | 0.018 | 0.017 |
| `arch-r` | 0.063 | 0.87 | 111 | 2 | `L47`, 0.006 | 1.0 | 0.013 | 0.012 |
| `arch-t` | 0.062 | 0.85 | 108 | 2 | `L2`, 0.008 | 2.0 | 0.015 | 0.013 |
| `arch-x` | 0.072 | 0.907 | 115 | 2 | `L60`, 0.013 | 1.0 | 0.021 | 0.02 |
| `box-lamp` | 0.19 | 0.266 | 198 | 3 | - | 2.2 | 0.009 | 0.007 |
| `box-lamp-m2` | 0.186 | 0.263 | 187 | 3 | - | 6.1 | 0.013 | 0.008 |
| `box-spot` | 0.235 | 0.226 | 148 | 2 | - | 1.0 | 0.008 | 0.007 |
| `brachiosaurus-low` | 0.43 | 0.412 | 4 | 2 | `sw40`, 0.015 | 1.4 | 0.021 | 0.015 |
| `brachiosaurus-top` | 0.446 | 0.348 | 7 | 2 | `sw53`, 0.014 | 1.4 | 0.019 | 0.015 |
| `centre-scoop-bottom` | 0.35 | 0.52 | 132 | 3 | - | 1.4 | 0.002 | 0.001 |
| `centre-scoop-bottom-m2` | 0.351 | 0.527 | 139 | 2 | - | 2.0 | 0.009 | 0.003 |
| `centre-scoop-top` | 0.351 | 0.52 | 158 | 3 | - | 1.4 | 0.002 | 0.001 |
| `centre-scoop-top-m2` | 0.339 | 0.517 | 146 | 2 | - | 1.0 | 0.003 | 0.002 |
| `gallimimus` | 0.856 | 0.568 | 16 | 3 | `sw50`, 0.002 | 1.0 | 0.01 | 0.008 |
| `gate-lamp-left` | 0.687 | 0.219 | 293 | 3 | - | 4.1 | 0.008 | 0.006 |
| `gate-lamp-left-m2` | 0.691 | 0.216 | 290 | 2 | - | 3.0 | 0.026 | 0.018 |
| `gate-lamp-right` | 0.774 | 0.227 | 283 | 3 | - | 2.2 | 0.007 | 0.005 |
| `gate-lamp-right-m2` | 0.778 | 0.226 | 288 | 2 | - | 1.0 | 0.021 | 0.017 |
| `gate-spot` | 0.706 | 0.204 | 144 | 2 | - | 1.0 | 0.019 | 0.018 |
| `herrerasaurus-low` | 0.424 | 0.459 | 44 | 2 | `sw38`, 0.006 | 1.0 | 0.009 | 0.008 |
| `herrerasaurus-top` | 0.428 | 0.432 | 19 | 2 | `sw39`, 0.011 | 1.0 | 0.015 | 0.012 |
| `left-scoop-bottom` | 0.156 | 0.538 | 123 | 3 | - | 3.0 | 0.005 | 0.003 |
| `left-scoop-top` | 0.163 | 0.54 | 165 | 3 | - | 2.2 | 0.005 | 0.003 |
| `ramp-loop` | 0.738 | 0.213 | 113 | 2 | - | 4.0 | 0.017 | 0.012 |
| `ramp-loop-m2` | 0.744 | 0.197 | 43 | 2 | - | 1.0 | 0.01 | 0.008 |
| `ramp-strap` | 0.226 | 0.042 | 203 | 3 | - | 3.2 | 0.012 | 0.008 |
| `red-baryonyx` | 0.818 | 0.552 | 16 | 1 | `sw49`, 0.005 | 1.4 | 0.012 | 0.011 |
| `right-scoop-bottom` | 0.806 | 0.276 | 116 | 3 | - | 2.0 | 0.005 | 0.004 |
| `right-scoop-bottom-m2` | 0.816 | 0.286 | 133 | 2 | - | 5.0 | 0.009 | 0.007 |
| `right-scoop-top` | 0.806 | 0.276 | 143 | 3 | - | 1.4 | 0.005 | 0.004 |
| `right-scoop-top-m2` | 0.82 | 0.283 | 150 | 3 | - | 3.2 | 0.007 | 0.004 |
| `spitter-front` | 0.091 | 0.591 | 22 | 3 | `sw25`, 0.007 | 1.0 | 0.015 | 0.013 |
| `spitter-middle` | 0.1 | 0.563 | 21 | 3 | `sw26`, 0.005 | 1.0 | 0.013 | 0.011 |
| `spitter-rear` | 0.108 | 0.535 | 18 | 3 | `sw27`, 0.001 | 1.0 | 0.009 | 0.007 |
| `triceratops` | 0.411 | 0.475 | -1 | 2 | `sw52`, 0.015 | 1.0 | 0.018 | 0.017 |
| `trough-1` | 0.533 | 0.965 | -38 | 2 | - | 5.0 | 0.008 | 0.006 |
| `trough-2` | 0.578 | 0.956 | -49 | 2 | - | 4.1 | 0.007 | 0.006 |
| `trough-3` | 0.621 | 0.945 | -61 | 2 | - | 4.1 | 0.007 | 0.004 |
| `trough-4` | 0.667 | 0.932 | -65 | 2 | - | 5.4 | 0.007 | 0.004 |
| `trough-5` | 0.712 | 0.92 | -73 | 2 | - | 1.4 | 0.004 | 0.004 |
| `trough-6` | 0.758 | 0.907 | -82 | 2 | - | 4.2 | 0.007 | 0.004 |

The parts whose names end in `-m2` are the same parts on other machines. They are compared and decide nothing:

| Part | On other machines | Apart |
| --- | --- | ---: |
| `gate-lamp-left` | `gate-lamp-left-m2` | 0.005 |
| `gate-lamp-right` | `gate-lamp-right-m2` | 0.004 |
| `centre-scoop-top` | `centre-scoop-top-m2` | 0.012 |
| `centre-scoop-bottom` | `centre-scoop-bottom-m2` | 0.007 |
| `right-scoop-top` | `right-scoop-top-m2` | 0.016 |
| `right-scoop-bottom` | `right-scoop-bottom-m2` | 0.014 |
| `box-lamp` | `box-lamp-m2` | 0.005 |
| `ramp-loop` | `ramp-loop-m2` | 0.017 |

The two lamps of the left scoop and the two spotlights of the illumination were measured on one machine each, and other machines carry them elsewhere. The table says how far, in pixels, the measured place misses the part on photographs of other machines; 14 are allowed. These four places stay observed.

| Part | Photograph | Off by, pixels |
| --- | --- | ---: |
| `box-spot` | `D` | 50.5 |
| `box-spot` | `N` | 5.5 |
| `box-spot` | `O` | 21.7 |
| `gate-spot` | `N` | 84.1 |
| `left-scoop-top` | `J3` | 51.6 |
| `left-scoop-top` | `L` | 51.6 |
| `left-scoop-top` | `M` | 25.0 |
| `left-scoop-bottom` | `J3` | 30.8 |
| `left-scoop-bottom` | `L` | 40.2 |
| `left-scoop-bottom` | `M` | 11.8 |

On the right scoop the two machines carry the green and the clear cap the other way round, so a scoop's lamps are told apart by their height, as the names Top and Bottom say.

## The subway's switches

Switches 59 and 60 sit below the clear subway that leads from the T-Rex, with a side arm from the right scoop, to the right up-kicker. One photograph each of two machines shows them. The manual's Under Chute Assembly drawing (printed page 69) gives the channel's depth, so each photograph places the switch by itself, and the published place is the mean of both. Both switches stay observed. The wires name the switches: white-orange at 59, white-yellow at 60.

| Switch | x | y | Heights | The two photographs apart | Read errors, pixels | Farthest that one photograph alone can put it | Drawing laid over the board's holes | Apart |
| ---: | ---: | ---: | --- | ---: | --- | --- | --- | ---: |
| 59 | 0.438 | 0.173 | -62 to -79 | 0.021 | `D1` 8.1, `F` 3.0 | `D1` 0.0203, `F` 0.0218 | 0.431, 0.192 | 0.02 |
| 60 | 0.813 | 0.322 | -62 to -79 | 0.02 | `D1` 7.3, `F` 7.1 | `D1` 0.0256, `F` 0.0256 | 0.779, 0.324 | 0.035 |

The limit for one photograph alone was 0.025. Switch 60 misses it. Switch 59 keeps it only with all controls of photograph `F`: with that photograph's 21 controls of the rear half, the first set tried, it could move by 0.027. Triangulating the two photographs without the drawing's depth fails too: the place of 60 moves by up to 0.075, and 59 has no stable solution. The last two columns are a comparison only: the drawing shows the subway without the board, and its three ball holes were laid over the board's.

The table draws three of these switches elsewhere, where the photographs show no switch. Its objects are not used:

| Switch | Table object | Place | From the published place |
| ---: | --- | --- | ---: |
| 33 | `sw33` | 0.725211, 0.251536 | 0.041 |
| 34 | `sw34` | 0.201681, 0.03099 | 0.027 |
| 59 | `sw59` | 0.662034, 0.304549 | 0.26 |

Reads that were not used:

- coil of the trough release on listings 40874 and 32194: the readers named different parts.
- ramp exit switch on listing 40301 and on the pair of post 4249640 and listing 40874: both agree with the published place within 0.007 but move farther than the limit under the lenses that the controls allow.
- trough switches on listing 33488: its picture shows switches 9 to 12 only, and its lines of sight miss the other two machines' by up to 16 pixels, about 0.012.
