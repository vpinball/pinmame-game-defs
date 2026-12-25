# Baywatch (Sega 1995) spatial audit

48 switches, 61 lamps and 27 coils have one placement each, except `coil.upper-left-and-right-flippers` with 2 and `flasher.shark-bank-and-slings-flashers` with 2 and `flasher.turbo-bumper-flashers` with 3 and `flasher.upper-vuk-flashers` with 2 and `gi.general-illumination-relay` with 37 and `lamp.special-left-and-right-outlanes` with 2, 184 in all, and every one is `validated` except `lamp.shark-super-scoop-sign.emitter.1`, which is `observed`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, which is redrawn from a real board edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

The table draws the board edge to edge. Every insert, hole and slot was measured on that picture, and the same feature was found on each board photograph by matching the picture around it; reads with a weak match, or that a fit of all reads puts elsewhere, are left out. The lever of switch 55 was read on enlarged tiles with a pixel grid.

The curator looked at the matched pictures side by side. The location drawing was read by hand on the page's scan. A second reader, who saw neither the first reads nor any coordinate, read the parts that stand above or below the board.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-a` | Unused bare board, whole, seen from its left side | 145 | 0.0074 | 0.0086 |
| `board-b` | Unused bare board, whole | 136 | 0.0052 | 0.006 |
| `board-stripped` | Playfield of a stripped machine, whole | 135 | 0.0044 | 0.005 |
| `coil-drawing` | Coil location drawing, printed page 39, PDF page 43, left half | 45 | 0.0034 | 0.0039 |
| `parts-drawing` | Playfield parts drawing, printed page 49, PDF page 53, right half | 29 | 0.0024 | 0.0028 |
| `switch-drawing` | Switch location drawing, printed page 35, PDF page 39, left half | 21 | 0.0031 | 0.0036 |
| `table-playfield` | The playfield picture of the table, a redrawn board edge to edge | frame | - | - |
| `under-a` | Wired underside, left middle | 21 | 0.0105 | 0.0191 |
| `under-b` | Wired underside, left middle | 14 | 0.0072 | 0.0138 |

## Projections

- `lamp.10-million-video-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.20-million-laser-kick.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.30-million-shark.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.50-million-light-extra-ball.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.100-million-earthquake.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shoot-again.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-turbo-bumper.emitter.1`: the middle of the pop bumper's cut-out; the bulb is in the bumper's body.
- `lamp.shark-flip.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.laser-target.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.kick-target.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shark-s.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shark-h.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shark-a.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shark-r.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shark-k.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.light-lock.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.lock.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.squid-pops.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.special-left-and-right-outlanes.emitter.1`: the two outlane inserts, left then right; one bulb stands below each.
- `lamp.special-left-and-right-outlanes.emitter.2`: the two outlane inserts, left then right; one bulb stands below each.
- `lamp.laser-kick.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shark-jackpot.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.ramp-jackpot.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.helicopter.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.extra-ball-upper-vuk.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.wave-runner.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.scarab.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.atv.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.rescue-truck.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.spf-s-left.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.spf-p-middle.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.spf-f-right.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.guard-g.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.mitch.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.cpr.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.surfboard-left-ramp.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.guard-u.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.matt.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.copter-rescue.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.surfboard-center-ramp.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.guard-a.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.cj.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.diver-trapped.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.surfboard-upper-vuk.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.guard-r.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.caroline.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.shark-cove.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.surfboard-right-ramp.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.guard-d.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.stephanie.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.tidal-wave.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.surfboard-spinner.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.tidal-wave-left-orbit.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.earthquake-upper-vuk.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.tidal-wave-spinner.emitter.1`: the insert; its bulb stands in a socket below it.
- `coil.trough-lock-ball.effect.1`: the notch in the front edge of the trough's cut-out in which the bracket of the lock ball assembly shows on two photographs and to which the coil drawing's arrow 1L points; the coil hangs below it, and its cam holds the ball back beside it.
- `coil.upper-vuk.effect.1`: the hole of the rear up-kicker.
- `coil.lower-super-vuk.effect.1`: the square hole of the up-kicker under the apron.
- `coil.shark-super-scoop.effect.1`: the middle of the scoop's cut-out.
- `coil.upper-control-gate.effect.1`: the cut-out of the gate; its blade hangs about 0.02 nearer the rear.
- `gi.general-illumination-relay.emitter.1`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.2`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.3`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.4`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.5`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.6`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.7`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.8`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.9`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.10`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.11`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.12`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.13`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.14`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.15`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.16`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.17`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.18`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.19`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.20`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.21`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.22`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.23`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.24`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.25`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.26`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.27`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.28`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.29`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.30`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.31`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.32`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.33`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.34`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.35`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.36`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.37`: the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield.
- `coil.tower-lock-trapdoor.effect.1`: the opening in the board through which the ball falls when the trapdoor in the ramp above it opens; the coil stands on the ramp.
- `coil.upper-left-and-right-flippers.effect.1`: the shafts of the upper flippers, left then right.
- `coil.upper-left-and-right-flippers.effect.2`: the shafts of the upper flippers, left then right.
- `coil.drop-bank-reset.effect.1`: the middle of the slot of the three drop targets, which the reset coil below it lifts.
- `coil.left-turbo-bumper.effect.1`: the middle of the pop bumper's cut-out.
- `coil.bottom-turbo-bumper.effect.1`: the middle of the pop bumper's cut-out.
- `coil.right-turbo-bumper.effect.1`: the middle of the pop bumper's cut-out.
- `coil.left-slingshot.effect.1`: the slot of the slingshot's kicking arm.
- `coil.right-slingshot.effect.1`: the slot of the slingshot's kicking arm.
- `flasher.shark-bank-and-slings-flashers.emitter.1`: the red bar on the rescue truck's roof and the slot between the S and H targets, both lit from below.
- `flasher.shark-bank-and-slings-flashers.emitter.2`: the red bar on the rescue truck's roof and the slot between the S and H targets, both lit from below.
- `flasher.upper-right-flipper-flashers.emitter.1`: the first is the round hole right of the spinner lane, the second the top of the dome beside the upper right flipper.
- `flasher.upper-left-flipper-and-ramp-flashers.emitter.4`: the tops of the front and of the rear dome on the left side, and the slot in the board below the left ramp, which is the last.
- `flasher.upper-vuk-flashers.emitter.1`: the second bulb inside the EARTHQUAKE insert of lamp 62 and the one inside the TIDAL WAVE insert of lamp 61.
- `flasher.upper-vuk-flashers.emitter.2`: the second bulb inside the EARTHQUAKE insert of lamp 62 and the one inside the TIDAL WAVE insert of lamp 61.
- `flasher.spinner-entrance-flashers.emitter.2`: the top of the dome beside the spinner, then the second bulb inside the TIDAL WAVE insert of lamp 63.
- `flasher.turbo-bumper-flashers.emitter.1`: the oval hole between the bumpers and the front and the rear clear disc, in this order.
- `flasher.turbo-bumper-flashers.emitter.2`: the oval hole between the bumpers and the front and the rear clear disc, in this order.
- `flasher.turbo-bumper-flashers.emitter.3`: the oval hole between the bumpers and the front and the rear clear disc, in this order.
- `flasher.right-sling-and-ramp-flashers.emitter.1`: the yellow bar on the lifeguard station's roof, lit from below, and the top of the dome in the middle of the ramps.
- `switch.right-ramp-stand-up-right.sensor.1`: the square hole in the board below the stand-up target, which stands above it on the ramp's side.
- `switch.left-return-lane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.left-ramp-stand-up-left.sensor.1`: the square hole in the board below the stand-up target, which stands above it on the ramp's side.
- `switch.left-ramp-stand-up-right.sensor.1`: the square hole in the board below the stand-up target, which stands above it on the ramp's side.
- `switch.top-lane-left.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.top-lane-middle.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.top-lane-right.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.left-turbo-bumper.sensor.1`: the middle of the pop bumper's cut-out.
- `switch.bottom-turbo-bumper.sensor.1`: the middle of the pop bumper's cut-out.
- `switch.right-turbo-bumper.sensor.1`: the middle of the pop bumper's cut-out.
- `switch.upper-vuk.sensor.1`: the hole of the rear up-kicker.
- `switch.left-orbit-rollover.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.lower-super-vuk.sensor.1`: the square hole of the up-kicker under the apron.
- `switch.center-ramp-stand-up.sensor.1`: the square hole in the board below the stand-up target, which stands above it on the ramp's side.
- `switch.shark-fin-flipper-rollover.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.under-playfield-ramp-enter.sensor.1`: the end of the switch's lever, seen on two undersides; the ball rolls over it in the ramp below the playfield.
- `switch.shark-super-scoop.sensor.1`: the middle of the scoop's cut-out.
- `switch.left-outlane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-outlane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-outer-return-lane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-inner-return-lane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.left-slingshot.sensor.1`: the slot of the slingshot's kicking arm; two leaf switches on this one address stand behind the rubber, one on each side of the arm.
- `switch.right-slingshot.sensor.1`: the slot of the slingshot's kicking arm; two leaf switches on this one address stand behind the rubber, one on each side of the arm.

## Unresolved

- `lamp.shark-super-scoop-sign.emitter.1`: One rivet holds the socket of lamp 11 to the bracket of its sign, so the bulb can be turned. The middle of the bulb's round end lies at 0.106, 0.496 on the first machine, where it points to the front, and at 0.095, 0.458 on the second, where it points to the rear: 0.04 apart, more than the limit of 0.035. The playfield parts drawing (PDF 53 / printed 49, item 9) has the bulb at 0.087, 0.464 and the table at 0.100, 0.462, both like the second machine. The fixed mounting differs less: the middle of the socket's sleeve lies at 0.103, 0.477 and 0.096, 0.459, 0.019 apart, and the rivet, which only the second machine shows, at 0.104, 0.46.

## Parts above and below the board

Signs, domes, targets, gates and wires stand above the board and the trough hangs below it. The camera of each photograph is fitted to features of the board, and a part stands where the lines of sight of photographs of one machine meet. A second reader read every part again on new enlargements without knowing the first reading, the place or the result. `tools/photo_camera_stability.py` then solves every camera with all the lenses that its controls allow and moves the reads by the largest distance between the two readings, all at once in the worst directions (`strict`), or takes every mixture of the two readings (`mixed`). A placement counts only when its second source stays within 0.035 at worst.

The one exception is lamp 11, which can be turned; see Unresolved. Its row compares the socket's sleeve with the table's bulb, and its place stays `observed`.

The second source is the table's object, a second machine, or for the trough switches the rivets of the same switches seen from below on two other machines. A part with a table object keeps the table's coordinate; the others have the coordinate that the first machine gives.

| Placement | x | y | Seen at | Second source and largest distance |
| --- | ---: | ---: | --- | --- |
| `lamp.search-and-rescue-sign.emitter.1` | 0.85 | 0.453 | 0.85, 0.453 | a second machine 0.016 |
| `lamp.shark-super-scoop-sign.emitter.1` | 0.099842 | 0.462153 | 0.103, 0.477 | the table's `BulboF11` 0.019; the table's `BulboF11`, second machine 0.008 |
| `lamp.tourist-season-sign.emitter.1` | 0.789 | 0.332 | 0.789, 0.332 | a second machine 0.01 |
| `lamp.ironman-sign.emitter.1` | 0.674 | 0.285 | 0.674, 0.285 | a second machine 0.02 |
| `lamp.tower-lock-1.emitter.1` | 0.14 | 0.118 | 0.14, 0.118 | a second machine 0.023 |
| `lamp.tower-lock-2.emitter.1` | 0.172 | 0.116 | 0.172, 0.116 | a second machine 0.031 |
| `lamp.tower-lock-3.emitter.1` | 0.202 | 0.114 | 0.202, 0.114 | a second machine 0.024 |
| `coil.trough-up-kicker.effect.1` | 0.878676 | 0.871415 | 0.85, 0.883 | the table's `BallRelease` 0.034 |
| `coil.auto-ball-launch.effect.1` | 0.959034 | 0.881591 | 0.974, 0.887 | the table's `sw16` 0.022 |
| `coil.upper-ball-launch.effect.1` | 0.968487 | 0.607771 | 0.972, 0.611 | the table's `sw47` 0.009 |
| `coil.lower-control-gate.effect.1` | 0.967962 | 0.535153 | 0.966, 0.563 | the table's `LowerGate` 0.034 |
| `coil.laser-kick.effect.1` | 0.032563 | 0.841813 | 0.04, 0.846 | the table's `LaserKick` 0.016 |
| `flasher.rear-panel-and-backbox-flashers.emitter.1` | 0.607 | 0.048 | 0.607, 0.048 | a second machine 0.035 |
| `flasher.rear-panel-and-backbox-flashers.emitter.2` | 0.733 | 0.046 | 0.733, 0.046 | a second machine 0.034 |
| `flasher.upper-right-flipper-flashers.emitter.2` | 0.936 | 0.579 | 0.936, 0.579 | a second machine 0.022 |
| `flasher.upper-left-flipper-and-ramp-flashers.emitter.2` | 0.09 | 0.504 | 0.09, 0.504 | a second machine 0.031 |
| `flasher.upper-left-flipper-and-ramp-flashers.emitter.3` | 0.068 | 0.3 | 0.068, 0.3 | a second machine 0.03 |
| `flasher.spinner-entrance-flashers.emitter.1` | 0.868 | 0.53 | 0.868, 0.53 | a second machine 0.021 |
| `flasher.right-sling-and-ramp-flashers.emitter.2` | 0.643 | 0.435 | 0.643, 0.435 | a second machine 0.011 |
| `switch.2-bank-stand-up-top.sensor.1` | 0.817489 | 0.547525 | 0.81, 0.546 | the table's `sw9` 0.013 |
| `switch.trough-ball-1-left.sensor.1` | 0.58 | 0.956 | 0.58, 0.956 | other machines, from below 0.022 |
| `switch.trough-ball-2.sensor.1` | 0.623 | 0.945 | 0.623, 0.945 | other machines, from below 0.023 |
| `switch.trough-ball-3.sensor.1` | 0.668 | 0.934 | 0.668, 0.934 | other machines, from below 0.028 |
| `switch.trough-ball-4.sensor.1` | 0.712 | 0.922 | 0.712, 0.922 | other machines, from below 0.032 |
| `switch.trough-ball-5-right.sensor.1` | 0.757 | 0.911 | 0.757, 0.911 | other machines, from below 0.027 |
| `switch.trough-vuk-opto.sensor.1` | 0.878676 | 0.871415 | 0.85, 0.883 | the table's `BallRelease` 0.034 |
| `switch.shooter-lane.sensor.1` | 0.959034 | 0.881591 | 0.974, 0.887 | the table's `sw16` 0.022 |
| `switch.shark-s-bottom.sensor.1` | 0.072225 | 0.585055 | 0.072, 0.588 | the table's `sw17` 0.01 |
| `switch.shark-h.sensor.1` | 0.090259 | 0.569534 | 0.095, 0.57 | the table's `sw18` 0.007 |
| `switch.shark-a.sensor.1` | 0.106161 | 0.553508 | 0.111, 0.554 | the table's `sw19` 0.008 |
| `switch.shark-r.sensor.1` | 0.117801 | 0.537265 | 0.124, 0.537 | the table's `sw20` 0.01 |
| `switch.shark-k-top.sensor.1` | 0.125507 | 0.520445 | 0.127, 0.516 | the table's `sw21` 0.01 |
| `switch.drop-target-top.sensor.1` | 0.552962 | 0.382393 | 0.555, 0.381 | the table's `sw22` 0.008 |
| `switch.drop-target-middle.sensor.1` | 0.570851 | 0.407885 | 0.574, 0.406 | the table's `sw23` 0.006 |
| `switch.drop-target-bottom.sensor.1` | 0.588712 | 0.433395 | 0.591, 0.433 | the table's `sw24` 0.005 |
| `switch.left-ramp-enter.sensor.1` | 0.186502 | 0.261448 | 0.188, 0.269 | the table's `Gate25` 0.017 |
| `switch.left-ramp-exit.sensor.1` | 0.537 | 0.043 | 0.537, 0.043 | a second machine 0.01 |
| `switch.right-ramp-enter.sensor.1` | 0.802626 | 0.317114 | 0.789, 0.325 | the table's `Gate28` 0.028 |
| `switch.right-ramp-exit.sensor.1` | 0.763 | 0.023 | 0.763, 0.023 | a second machine 0.016 |
| `switch.right-ramp-stand-up-left.sensor.1` | 0.620701 | 0.458849 | 0.625, 0.461 | the table's `sw31` 0.012 |
| `switch.upper-ball-launch-rollover.sensor.1` | 0.968487 | 0.607771 | 0.972, 0.611 | the table's `sw47` 0.009 |
| `switch.center-ramp-exit.sensor.1` | 0.067227 | 0.04793 | 0.097, 0.051 | the table's `sw49` 0.033 |
| `switch.spinner.sensor.1` | 0.829659 | 0.469207 | 0.833, 0.472 | the table's `sw52` 0.008 |
| `switch.2-bank-stand-up-bottom.sensor.1` | 0.815651 | 0.573083 | 0.806, 0.573 | the table's `sw53` 0.014 |

### From above

The focal lengths tried, in lengths of each photograph's long side: `3ad7` 0.797 to 0.821; `3ce0` 0.635 to 0.738; `3f0a` 0.816 to 0.825; `43e9` 0.803 to 0.842; `46fe` 0.784 to 0.819; `4897` 0.792 to 0.828; `4951` 0.794 to 0.829; `5393` 0.804 to 0.835; `64e3` 0.708 to 0.793; `697e` 0.746 to 0.762; `73da` 0.794 to 0.833; `8fb7` 0.762 to 0.816; `b644` 0.815 to 0.885; `bf4d` 0.915 to 0.991; `c043` 0.74 to 0.758; `c8f7` 0.783 to 0.812; `ceb8` 0.731 to 0.784; `cecb` 0.788 to 0.825; `d0f4` 0.788 to 0.816; `d364` 0.801 to 0.83; `eb23` 0.776 to 0.833; `ef94` 0.763 to 0.815; `f3e0` 0.748 to 0.802; `fc45` 0.798 to 0.832; `fe1a` 0.785 to 0.813; `ff18` 0.905 to 1.013. A range ends where the residual of the controls has grown by 10 %.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `3ad7` | first, market listing 43915 | 26 | 1.5 | 4.2 |
| `3ce0` | second, market listing 91952 | 26 | 1.6 | 3.5 |
| `3f0a` | third, market listing 97307 | 26 | 0.9 | 1.6 |
| `43e9` | first, market listing 43915 | 26 | 1.7 | 4.1 |
| `46fe` | fourth, market listing 99385 | 14 | 0.9 | 1.5 |
| `4897` | first, market listing 43915 | 26 | 1.5 | 3.3 |
| `4951` | first, market listing 43915 | 26 | 1.4 | 2.6 |
| `5393` | first, market listing 43915 | 26 | 1.5 | 2.5 |
| `64e3` | second, market listing 91952 | 26 | 1.9 | 3.2 |
| `697e` | second, market listing 91952 | 26 | 1.5 | 4.2 |
| `73da` | first, market listing 43915 | 15 | 1.6 | 2.6 |
| `8fb7` | first, market listing 43915 | 16 | 1.6 | 2.5 |
| `b644` | first, market listing 43915 | 26 | 2.0 | 4.4 |
| `bf4d` | sixth, topic 2648410 | 12 | 1.6 | 3.5 |
| `c043` | second, market listing 91952 | 26 | 1.2 | 3.3 |
| `c8f7` | first, market listing 43915 | 28 | 1.7 | 3.9 |
| `ceb8` | second, market listing 91952 | 14 | 1.3 | 2.8 |
| `cecb` | first, market listing 43915 | 26 | 1.3 | 2.7 |
| `d0f4` | first, market listing 43915 | 26 | 1.7 | 3.1 |
| `d364` | third, market listing 97307 | 24 | 1.7 | 3.9 |
| `eb23` | third, market listing 97307 | 26 | 1.1 | 3.5 |
| `ef94` | first, market listing 43915 | 28 | 2.2 | 4.4 |
| `f3e0` | fourth, market listing 99385 | 12 | 1.2 | 2.2 |
| `fc45` | first, market listing 43915 | 26 | 2.1 | 3.9 |
| `fe1a` | first, market listing 43915 | 26 | 1.8 | 3.8 |
| `ff18` | sixth, topic 2648410 | 23 | 1.7 | 3.5 |

| Part | Photographs | x | y | Height | Read error, pixels | Compared with | Strict | Mixed |
| --- | --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| `coil-14` | c8f7, fe1a | 0.966 | 0.563 | 87 | 1.1 | `LowerGate` | 0.034 | 0.032 |
| `coil-2` | b644, c8f7, ef94 | 0.85 | 0.883 | -114 | 1.0 | `BallRelease` | 0.034 | 0.033 |
| `coil-22` | c8f7, ef94, fe1a | 0.04 | 0.846 | 36 | 2.3 | `LaserKick` | 0.016 | 0.012 |
| `dome-c` | 4951, 73da, cecb | 0.643 | 0.435 | 249 | 3.9 | its own place | 0.003 | 0.002 |
| `dome-c-b` | 3ce0, 64e3, 697e | 0.648 | 0.433 | 228 | 3.0 | `dome-c` | 0.011 | 0.008 |
| `dome-lm` | 3ce0, 697e, c043 | 0.09 | 0.504 | 199 | 3.6 | its own place | 0.009 | 0.007 |
| `dome-lm-b` | 3f0a, d364, eb23 | 0.078 | 0.504 | 206 | 7.4 | `dome-lm` | 0.031 | 0.017 |
| `dome-lr` | 4951, 73da, cecb | 0.068 | 0.3 | 209 | 3.7 | its own place | 0.008 | 0.003 |
| `dome-lr-b` | 64e3, 697e, c043 | 0.079 | 0.296 | 184 | 6.6 | `dome-lr` | 0.03 | 0.021 |
| `dome-r1` | 64e3, 697e, c043 | 0.868 | 0.53 | 225 | 5.6 | its own place | 0.007 | 0.004 |
| `dome-r1-b` | 3f0a, eb23 | 0.86 | 0.536 | 240 | 3.5 | `dome-r1` | 0.021 | 0.013 |
| `dome-r2` | 3ad7, 4897 | 0.936 | 0.579 | 225 | 1.1 | its own place | 0.013 | 0.009 |
| `dome-r2-b` | 3f0a, eb23 | 0.931 | 0.581 | 228 | 4.1 | `dome-r2` | 0.022 | 0.014 |
| `gate-hole` | 64e3, ceb8 | 0.737 | 0.322 | 132 | 2.3 | `gate-screw` | 0.02 | 0.014 |
| `gate-screw` | 4951, cecb | 0.731 | 0.323 | 149 | 1.7 | its own place | 0.012 | 0.005 |
| `lamp-11` | 3ad7, 4897, 5393, cecb | 0.103 | 0.477 | 118 | 2.1 | `BulboF11` | 0.019 | 0.017 |
| `lamp-11-b` | 64e3, 697e, c043 | 0.096 | 0.459 | 125 | 2.2 | `BulboF11` | 0.008 | 0.006 |
| `lamp-11-bulb` | 3ce0, 697e, c043 | 0.095 | 0.458 | 167 | 4.6 | `BulboF11` | 0.017 | 0.01 |
| `lamp-11-bulb-front` | 4897, 4951, cecb | 0.106 | 0.496 | 112 | 2.8 | its own place | 0.006 | 0.003 |
| `lamp-11-rivet` | 3ce0, 64e3 | 0.104 | 0.46 | 121 | 1.0 | its own place | 0.005 | 0.004 |
| `lamp-12` | 4951, 73da, cecb | 0.789 | 0.332 | 266 | 2.8 | its own place | 0.003 | 0.002 |
| `lamp-12-b` | 3f0a, eb23 | 0.785 | 0.33 | 260 | 1.7 | `lamp-12` | 0.01 | 0.007 |
| `lamp-12-moved` | 64e3, 697e, c043 | 0.698 | 0.437 | 192 | 4.5 | its own place | 0.005 | 0.003 |
| `lamp-13` | 4951, 73da, cecb | 0.674 | 0.285 | 240 | 4.8 | its own place | 0.004 | 0.003 |
| `lamp-13-b` | 64e3, 697e, ceb8 | 0.679 | 0.282 | 228 | 9.9 | `lamp-13` | 0.02 | 0.009 |
| `lamp-33` | 4951, 73da, cecb | 0.14 | 0.118 | 343 | 1.8 | its own place | 0.005 | 0.003 |
| `lamp-33-b` | 697e, c043, ceb8 | 0.133 | 0.108 | 328 | 1.5 | `lamp-33` | 0.023 | 0.019 |
| `lamp-34` | 4951, 73da, cecb | 0.172 | 0.116 | 343 | 1.2 | its own place | 0.004 | 0.002 |
| `lamp-34-b` | 697e, c043, ceb8 | 0.164 | 0.106 | 326 | 5.0 | `lamp-34` | 0.031 | 0.021 |
| `lamp-35` | 4951, 73da, cecb | 0.202 | 0.114 | 343 | 1.5 | its own place | 0.005 | 0.003 |
| `lamp-35-b` | 697e, c043, ceb8 | 0.195 | 0.103 | 324 | 1.5 | `lamp-35` | 0.024 | 0.021 |
| `lamp-6` | 4897, 73da, cecb | 0.85 | 0.453 | 204 | 3.0 | its own place | 0.004 | 0.003 |
| `lamp-6-b` | 3ce0, 64e3, 697e | 0.841 | 0.449 | 196 | 1.9 | `lamp-6` | 0.016 | 0.014 |
| `panel-1` | 4951, 73da, 8fb7, cecb | 0.607 | 0.048 | 283 | 2.5 | its own place | 0.004 | 0.003 |
| `panel-1-b` | 697e, ceb8 | 0.619 | 0.035 | 265 | 2.6 | `panel-1` | 0.035 | 0.03 |
| `panel-2` | 4951, 8fb7, cecb | 0.733 | 0.046 | 282 | 1.1 | its own place | 0.006 | 0.004 |
| `panel-2-b` | 697e, ceb8 | 0.744 | 0.038 | 272 | 3.0 | `panel-2` | 0.034 | 0.027 |
| `rivet-10` | c8f7, ef94 | 0.58 | 0.956 | -66 | 1.0 | its own place | 0.004 | 0.003 |
| `rivet-11` | c8f7, ef94 | 0.623 | 0.945 | -76 | 1.0 | its own place | 0.006 | 0.004 |
| `rivet-12` | c8f7, ef94 | 0.668 | 0.934 | -82 | 1.0 | its own place | 0.007 | 0.005 |
| `rivet-13` | c8f7, ef94 | 0.712 | 0.922 | -89 | 1.0 | its own place | 0.008 | 0.005 |
| `rivet-14` | c8f7, ef94 | 0.757 | 0.911 | -98 | 1.0 | its own place | 0.009 | 0.007 |
| `switch-10` | c8f7, ef94 | 0.59 | 0.949 | -46 | 1.5 | its own place | 0.004 | 0.003 |
| `switch-11` | c8f7, ef94 | 0.635 | 0.937 | -56 | 3.2 | its own place | 0.009 | 0.004 |
| `switch-12` | c8f7, ef94 | 0.677 | 0.926 | -53 | 1.8 | its own place | 0.008 | 0.005 |
| `switch-13` | c8f7, ef94 | 0.725 | 0.915 | -75 | 1.8 | its own place | 0.01 | 0.005 |
| `switch-14` | c8f7, ef94 | 0.766 | 0.904 | -73 | 1.4 | its own place | 0.009 | 0.006 |
| `switch-16` | b644, c8f7 | 0.974 | 0.887 | 96 | 2.5 | `sw16` | 0.022 | 0.02 |
| `switch-17` | c8f7, d0f4, ef94, fe1a | 0.072 | 0.588 | 23 | 2.9 | `sw17` | 0.01 | 0.004 |
| `switch-18` | 43e9, c8f7, d0f4, ef94, fe1a | 0.095 | 0.57 | 24 | 1.1 | `sw18` | 0.007 | 0.006 |
| `switch-19` | 43e9, c8f7, d0f4, ef94, fe1a | 0.111 | 0.554 | 25 | 1.5 | `sw19` | 0.008 | 0.006 |
| `switch-20` | 43e9, c8f7, d0f4, ef94, fe1a | 0.124 | 0.537 | 24 | 2.7 | `sw20` | 0.01 | 0.007 |
| `switch-21` | c8f7, d0f4, ef94, fe1a | 0.127 | 0.516 | 11 | 2.6 | `sw21` | 0.01 | 0.006 |
| `switch-22` | c8f7, d0f4, fe1a | 0.555 | 0.381 | -3 | 1.9 | `sw22` | 0.008 | 0.005 |
| `switch-23` | c8f7, ef94, fc45 | 0.574 | 0.406 | -6 | 3.4 | `sw23` | 0.006 | 0.004 |
| `switch-24` | c8f7, ef94, fc45 | 0.591 | 0.433 | -2 | 2.9 | `sw24` | 0.005 | 0.003 |
| `switch-25` | 3ad7, 4897, 4951, 73da, cecb | 0.188 | 0.269 | 37 | 4.5 | `Gate25` | 0.017 | 0.009 |
| `switch-26` | 4951, 73da, 8fb7, cecb | 0.537 | 0.043 | 255 | 1.0 | its own place | 0.003 | 0.002 |
| `switch-26-b` | 46fe, f3e0 | 0.542 | 0.044 | 253 | 1.0 | `switch-26` | 0.01 | 0.008 |
| `switch-28` | 4897, 4951, cecb | 0.789 | 0.325 | 151 | 3.0 | `Gate28` | 0.028 | 0.02 |
| `switch-30` | 4951, 8fb7 | 0.763 | 0.023 | 160 | 2.6 | its own place | 0.009 | 0.007 |
| `switch-30-b` | ceb8, ff18 | 0.765 | 0.022 | 154 | 1.1 | `switch-30` | 0.016 | 0.009 |
| `switch-31` | c8f7, fe1a | 0.625 | 0.461 | 19 | 1.1 | `sw31` | 0.012 | 0.009 |
| `switch-47` | b644, c8f7, fe1a | 0.972 | 0.611 | 56 | 1.0 | `sw47` | 0.009 | 0.008 |
| `switch-49` | bf4d, ff18 | 0.097 | 0.051 | 128 | 1.1 | `sw49` | 0.033 | 0.032 |
| `switch-52` | cecb, fe1a | 0.833 | 0.472 | 67 | 1.4 | `sw52` | 0.008 | 0.005 |
| `switch-53` | c8f7, d0f4, ef94, fe1a | 0.806 | 0.573 | 29 | 1.4 | `sw53` | 0.014 | 0.012 |
| `switch-9` | c8f7, d0f4, ef94, fe1a | 0.81 | 0.546 | 29 | 1.7 | `sw9` | 0.013 | 0.011 |

### From below

The focal lengths tried, in lengths of each photograph's long side: `8ce4` 0.5 to 1.467; `fde4` 0.754 to 0.893. A range ends where the residual of the controls has grown by 10 %, but for the short end of `8ce4`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `8ce4` | eighth, market listing 167965 | 14 | 3.8 | 8.9 |
| `fde4` | seventh, market listing 145330 | 12 | 3.9 | 5.7 |

| Part | Photographs | x | y | Height | Read error, pixels | Compared with | Strict | Mixed |
| --- | --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| `rivet-10-below` | 8ce4, fde4 | 0.573 | 0.95 | -51 | 1.4 | `above-rivet-10` | 0.022 | 0.02 |
| `rivet-11-below` | 8ce4, fde4 | 0.618 | 0.939 | -59 | 1.0 | `above-rivet-11` | 0.023 | 0.022 |
| `rivet-12-below` | 8ce4, fde4 | 0.663 | 0.927 | -70 | 1.0 | `above-rivet-12` | 0.028 | 0.027 |
| `rivet-13-below` | 8ce4, fde4 | 0.709 | 0.916 | -81 | 1.0 | `above-rivet-13` | 0.032 | 0.031 |
| `rivet-14-below` | fde4 | 0.761 | 0.907 | -81 | 1.0 | `above-rivet-14` | 0.027 | 0.025 |

What the figures do not say:

- The domes of the back panel stand at the upper edge of some photographs, far behind their rearmost control. Two more photographs of the first machine (`4897`, `3ad7`) put them 15 to 17 pixels from where the others see them and are left out for that reason. The domes hang about 0.04 in front of the board's rear edge, so they are judged in the plane of the board like any raised part. The coil drawing (PDF 43) prints them at 0.62 and 0.736 across.
- Lamp 12 and switch 28: on the second machine the whole entry gate of the right ramp, with its micro switch and the TOURIST SEASON sign, stands lower on the ramp, the bulb at 0.698, 0.437. The gate was moved there. The ramp's flange still has an empty screw hole at 0.737, 0.322, and on the first machine the gate's left screw sits at 0.731, 0.323, at most 0.02 from it with every lens and read. The switch drawing (PDF 39 / printed 35) has that screw at 0.737, 0.324, and the ramp's assembly drawing (PDF 78 / printed 74, item 4) shows the gate just behind the paired screws of the side ramp's guard, as on the first machine. The lamp drawing (PDF 41 / printed 37) prints the socket at 0.723, 0.419, nearer to the lower place, but it moves the tower's lamps to the front as well. Two measured machines carry the sign at the recorded place, and so does a third (listing 71518).
- The bulbs of the signs on some machines are LED bulbs or carry coloured caps. They stand in the factory's own sockets; the read is the bulb's round end, and the two machines still agree within the limit.
- `rivet-14-below` shows on one photograph only and takes its height from its neighbour `rivet-13-below`.
