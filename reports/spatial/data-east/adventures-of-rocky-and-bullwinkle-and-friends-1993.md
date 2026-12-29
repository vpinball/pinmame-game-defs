# The Adventures of Rocky and Bullwinkle and Friends (Data East 1993) spatial audit

31 switches, 46 lamps and 22 coils have one placement each, except `flasher.1r` with 3 and `flasher.2r` with 3 and `flasher.3r` with 4 and `flasher.4r` with 2 and `flasher.5r` with 2 and `flasher.6r` with 2 and `flasher.7r` with 3 and `flasher.8r` with 2 and `gi.general-illumination` with 21 and `lamp.tri-ball` with 2, 161 in all, and every one is `validated` except `lamp.pie-top-blue.emitter`, `lamp.pie-middle-blue.emitter`, `lamp.pie-bottom-blue.emitter`, `lamp.pie-top-yellow.emitter`, `lamp.pie-middle-yellow.emitter`, `lamp.pie-bottom-yellow.emitter`, `lamp.pie-bottom-red.emitter`, `lamp.pie-middle-red.emitter`, `lamp.pie-top-red.emitter`, `lamp.pie-bottom-green.emitter`, `lamp.pie-middle-green.emitter`, `lamp.pie-top-green.emitter`, `lamp.pie-tri-ball.emitter`, `lamp.spin-and-win.emitter`, `coil.outhole.effect`, `coil.trough-eject.effect`, `coil.top-control-gate.effect`, `switch.outhole.sensor`, `switch.trough-1-left.sensor`, `switch.trough-2-center.sensor`, `switch.trough-3-right.sensor`, `switch.left-ramp-exit.sensor`, `switch.right-ramp-exit.sensor`, which are `observed`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a photograph of a real bare board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured every picture on enlarged, randomly shifted crops with a pixel grid and neutral numbers. They were given descriptions of the features to look for, no coordinates, no definition and no other reader's result.

The curator paired the reads with the parts through the fits of the pages. Parts that the first crops cut off, or where the reader had taken a printed box beside the part, were read again on larger crops. Reads that a reader called uncertain or hidden are left out, and so are six reads on the manual's drawing that the fit of all others puts more than 0.009 away: a bumper, a round and a long window and three small holes.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-board-2` | A second bare board, assembled from several photographs | 166 | 0.0086 | 0.0087 |
| `bulb-drawing` | Lamp bulb drawing, printed page 34, PDF page 38 | 62 | 0.0088 | 0.0103 |
| `table-playfield` | The table's own playfield picture, a photograph of a bare board drawn edge to edge | frame | - | - |
| `under-a` | Wired underside of an owner's machine, post 9143590 | 14 | 0.0074 | 0.0096 |
| `under-b` | Wired underside, sale advertisement 207635 | 30 | 0.0095 | 0.0106 |

## Projections

- `lamp.drop-target-1.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.drop-target-2.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.drop-target-3.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.drop-target-4.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.drop-target-5.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-return-lane.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-return-lane.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-outlane.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.bomb-b-first.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.bomb-o.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.bomb-m.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.bomb-b-last.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.laser-kick-1-mil.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.laser-kick-3-mil.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.laser-kick-5-mil.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.advance-x.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.wabac.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.looping.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.instant-tri-ball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.10-million.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.lite-mystery-select.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.loose-moose.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.bomb-millions.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.super-pops.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.daisy-select-s.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.daisy-select-e-first.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.daisy-select-l.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.daisy-select-e-second.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.daisy-select-c.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.daisy-select-t.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.extra-ball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-top-lane.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.center-top-lane.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-top-lane.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.tri-ball.emitter.1`: the two windows TRI and BALL in the board; one bulb stands below each.
- `lamp.tri-ball.emitter.2`: the two windows TRI and BALL in the board; one bulb stands below each.
- `lamp.jackpot.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.lite-wabac.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.mystery-select.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.top-hat-target.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.middle-hat-target.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.bottom-hat-target.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.hat-trick.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.rhino-bonus.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.lite-laser-kick.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.special.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.shoot-again.emitter`: the window in the board; the bulb stands in a socket below it.
- `coil.playfield-vuk.effect`: the hole in the bottom of the recess into which the ball falls; the coil and the switch hang below it.
- `coil.super-vuk.effect`: the opening in the board over the kicker's cup; the coil and the switch hang below it.
- `motor.saw.effect`: the long slot in which the saw disc and the log stand; the motor is below the board.
- `gi.general-illumination.emitter.1`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.2`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.3`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.4`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.5`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.6`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.7`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.8`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.9`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.10`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.11`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.12`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.13`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.14`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.15`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.16`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.17`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.18`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.19`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.20`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `gi.general-illumination.emitter.21`: the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board.
- `coil.ramp-diverter.effect`: the hole of the diverter's shaft; the coil and its crank are below the board.
- `coil.playfield-diverter.effect`: the hole of the diverter's shaft; the coil and its crank are below the board.
- `coil.drop-target-reset.effect`: the middle of the slot of the bank that it raises.
- `coil.auto-launch.effect`: the shooter lane's slot, where the ball rests; the launcher's plunger strikes it from the front.
- `coil.left-turbo-bumper.effect`: the bumper's opening in the board.
- `coil.center-turbo-bumper.effect`: the bumper's opening in the board.
- `coil.right-turbo-bumper.effect`: the bumper's opening in the board.
- `coil.left-slingshot.effect`: the slot of the kicker arm in the board.
- `coil.right-slingshot.effect`: the slot of the kicker arm in the board.
- `coil.laser-kick.effect`: the outlane rollover's slot, where the ball lies when the kicker strikes it from the front.
- `flasher.1r.emitter.1`: the windows and socket holes of the drive's bulbs on the playfield.
- `flasher.1r.emitter.2`: the windows and socket holes of the drive's bulbs on the playfield.
- `flasher.1r.emitter.3`: the windows and socket holes of the drive's bulbs on the playfield.
- `flasher.2r.emitter.1`: the windows and socket holes of the drive's bulbs on the playfield; the long window beside the left orbit covers two bulbs, whose separate places are not measured.
- `flasher.2r.emitter.2`: the windows and socket holes of the drive's bulbs on the playfield; the long window beside the left orbit covers two bulbs, whose separate places are not measured.
- `flasher.2r.emitter.3`: the windows and socket holes of the drive's bulbs on the playfield; the long window beside the left orbit covers two bulbs, whose separate places are not measured.
- `flasher.3r.emitter`: the windows and socket holes of the drive's bulbs on the playfield.
- `flasher.3r.emitter.2`: the windows and socket holes of the drive's bulbs on the playfield.
- `flasher.3r.emitter.3`: the windows and socket holes of the drive's bulbs on the playfield.
- `flasher.3r.emitter.4`: the windows and socket holes of the drive's bulbs on the playfield.
- `flasher.4r.emitter.1`: the windows and socket holes of the drive's bulbs on the playfield; the large grey window covers two bulbs, whose separate places are not measured.
- `flasher.4r.emitter.2`: the windows and socket holes of the drive's bulbs on the playfield; the large grey window covers two bulbs, whose separate places are not measured.
- `flasher.5r.emitter.1`: the windows and socket holes of the drive's bulbs on the playfield: the two upright bulbs under the right ramp.
- `flasher.5r.emitter.2`: the windows and socket holes of the drive's bulbs on the playfield: the two upright bulbs under the right ramp.
- `flasher.6r.emitter.1`: the windows and socket holes of the drive's bulbs on the playfield; the large round window beside SAVE NELL, which the artwork covers, stands over two bulbs, whose separate places are not measured.
- `flasher.6r.emitter.2`: the windows and socket holes of the drive's bulbs on the playfield; the large round window beside SAVE NELL, which the artwork covers, stands over two bulbs, whose separate places are not measured.
- `flasher.7r.emitter.1`: the windows and socket holes of the drive's bulbs on the playfield: two round windows under the left ramp and one between the slingshots, which the artwork covers.
- `flasher.7r.emitter.2`: the windows and socket holes of the drive's bulbs on the playfield: two round windows under the left ramp and one between the slingshots, which the artwork covers.
- `flasher.7r.emitter.3`: the windows and socket holes of the drive's bulbs on the playfield: two round windows under the left ramp and one between the slingshots, which the artwork covers.
- `flasher.8r.emitter.1`: the windows and socket holes of the drive's bulbs on the playfield. The manual's bulb drawing prints two bulbs under the large window, but both photographed undersides have one socket there, and the coil drawing puts the other bulb in the rear right corner.
- `flasher.8r.emitter.2`: the windows and socket holes of the drive's bulbs on the playfield. The manual's bulb drawing prints two bulbs under the large window, but both photographed undersides have one socket there, and the coil drawing puts the other bulb in the rear right corner.
- `switch.shooter-lane.sensor`: the middle of the shooter lane's slot, in which the rollover's wire stands.
- `switch.drop-target-top.sensor`: the drop target's place in the bank's long slot, one of five equal parts.
- `switch.drop-target-top-middle.sensor`: the drop target's place in the bank's long slot, one of five equal parts.
- `switch.drop-target-middle.sensor`: the drop target's place in the bank's long slot, one of five equal parts.
- `switch.drop-target-bottom-middle.sensor`: the drop target's place in the bank's long slot, one of five equal parts.
- `switch.drop-target-bottom.sensor`: the drop target's place in the bank's long slot, one of five equal parts.
- `switch.hat-target-22.sensor`: the target's place in the bank's long slot, one of three equal parts.
- `switch.hat-target-middle.sensor`: the target's place in the bank's long slot, one of three equal parts.
- `switch.hat-target-24.sensor`: the target's place in the bank's long slot, one of three equal parts.
- `switch.bomb-target-b-first.sensor`: the opening in the board in which the stand-up target stands.
- `switch.bomb-target-o.sensor`: the opening in the board in which the stand-up target stands.
- `switch.bomb-target-m.sensor`: the opening in the board in which the stand-up target stands.
- `switch.bomb-target-b-last.sensor`: the opening in the board in which the stand-up target stands.
- `switch.super-vuk.sensor`: the opening in the board over the kicker's cup; the coil and the switch hang below it.
- `switch.left-slingshot.sensor`: the slot of the kicker arm in the board.
- `switch.left-return-lane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.left-outlane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.left-orbit-top.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-orbit-top.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-orbit-bottom.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.under-trough.sensor`: the end of the switch's lever, which stands in the under-playfield trough some 30 table units below the board; the two undersides see it from below, so its place carries their parallax.
- `switch.right-slingshot.sensor`: the slot of the kicker arm in the board.
- `switch.right-return-lane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-outlane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.left-top-lane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.center-top-lane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-top-lane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.left-turbo-bumper.sensor`: the bumper's opening in the board.
- `switch.center-turbo-bumper.sensor`: the bumper's opening in the board.
- `switch.right-turbo-bumper.sensor`: the bumper's opening in the board.
- `switch.vuk.sensor`: the hole in the bottom of the recess into which the ball falls; the coil and the switch hang below it.

## Extrapolated placements

- `coil.laser-kick.effect`: extrapolated from photographs of two boards that agree within 0.0026 (bare-board-2: 0.0166 beyond its controls, 6 controls held out over 0.0437, worst error 0.0094; under-b: 0.073 beyond its controls, 2 controls held out over 0.1573, worst error 0.0028).
- `switch.left-outlane.sensor`: extrapolated from photographs of two boards that agree within 0.0026 (bare-board-2: 0.0166 beyond its controls, 6 controls held out over 0.0437, worst error 0.0094; under-b: 0.073 beyond its controls, 2 controls held out over 0.1573, worst error 0.0028).
- `switch.under-trough.sensor`: extrapolated from photographs of two boards that agree within 0.0069 (under-b: 0 beyond its controls, largest leave-one-out error 0.0106; under-a: 0.0747 beyond its controls, 2 controls held out over 0.1557, worst error 0.0058).

## Unresolved

- `lamp.pie-top-blue.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-middle-blue.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-bottom-blue.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-top-yellow.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-middle-yellow.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-bottom-yellow.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-bottom-red.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-middle-red.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-top-red.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-bottom-green.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-middle-green.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-top-green.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.pie-tri-ball.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.spin-and-win.emitter`: the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the order of the lamps, not where the board stands. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `coil.outhole.effect`: the lever and its coil hang below the board outside the parts that the photographs are fitted to, and the table's drain lies 0.09 to the left. The place is the end of the switch's lever on the two undersides. Resolution path: a photograph of the outhole from straight below with the board's front edge.
- `coil.trough-eject.effect`: the two photographed undersides show the trough's three switches one behind the other in one row, but not which lever a ball presses where. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below without its wires, with the board's front edge and a ball on each switch.
- `coil.top-control-gate.effect`: the gate hangs over the orbit at the rear, and only the table's gate and a number on the manual's coil drawing place it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.outhole.sensor`: the lever and its coil hang below the board outside the parts that the photographs are fitted to, and the table's drain lies 0.09 to the left. The place is the end of the switch's lever on the two undersides. Resolution path: a photograph of the outhole from straight below with the board's front edge.
- `switch.trough-1-left.sensor`: the two photographed undersides show the trough's three switches one behind the other in one row, but not which lever a ball presses where. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below without its wires, with the board's front edge and a ball on each switch.
- `switch.trough-2-center.sensor`: the two photographed undersides show the trough's three switches one behind the other in one row, but not which lever a ball presses where. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below without its wires, with the board's front edge and a ball on each switch.
- `switch.trough-3-right.sensor`: the two photographed undersides show the trough's three switches one behind the other in one row, but not which lever a ball presses where. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below without its wires, with the board's front edge and a ball on each switch.
- `switch.left-ramp-exit.sensor`: the wire gate stands on a ramp, and only the table's trigger places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.right-ramp-exit.sensor`: the wire gate stands on a ramp, and only the table's trigger places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.

## Raised parts

7 photographs of three assembled machines locate three wire gates and two bulbs that stand above the board. The camera of each photograph is fitted to flat parts and printed points of the playfield, and a part stands where the lines of sight meet. The place comes from one machine and has to agree with the table's object within 0.025. Each gate is measured on a second machine by itself and has to agree with the first. Each photograph also takes every lens that its own controls allow, and every read moves by the largest distance between two independent readers, at least one pixel, all at once and each in the direction that hurts most. `Worst` is the largest distance from the place it is checked against; `mixed` takes the readers' own points in every mixture and decides nothing.

| Photograph | Machine | Controls | Largest offset, pixels |
| --- | --- | ---: | ---: |
| `a1` 226850_7.jpg | machine of advertisement 226850 | 22 | 5.0 |
| `a2` 226850_2.jpg | machine of advertisement 226850 | 60 | 6.0 |
| `b1` 207635_6.jpg | machine of advertisement 207635 | 22 | 3.9 |
| `b2` 207635_0.jpg | machine of advertisement 207635 | 68 | 5.7 |
| `c1` 223134_9.jpg | machine of advertisement 223134 | 20 | 4.7 |
| `c2` 223134_8.jpg | machine of advertisement 223134 | 32 | 4.8 |
| `c3` 223134_7.jpg | machine of advertisement 223134 | 46 | 5.6 |

The focal lengths tried, in lengths of each photograph's long side: `a1` 0.513 to 0.693; `a2` 0.81 to 0.979; `b1` 0.822 to 0.839; `b2` 0.81 to 0.846; `c1` 0.68 to 0.703; `c2` 0.689 to 0.707; `c3` 0.659 to 0.681. A range ends where the residual of the controls has grown by 10 %.

| Part | x | y | Height | Checked against | Offset | Read error, pixels | Worst | Mixed |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| `gate-left` | 0.355 | 0.386 | 107 | `Gate4` | 0.014 | 5.3 | 0.018 | 0.015 |
| `gate-left-b` | 0.349 | 0.378 | 91 | `gate-left` | 0.01 | 4.8 | 0.023 | 0.014 |
| `gate-orbit` | 0.24 | 0.446 | 84 | `Gate3` | 0.007 | 5.8 | 0.015 | 0.008 |
| `gate-orbit-a` | 0.228 | 0.444 | 74 | `gate-orbit` | 0.012 | 5.0 | 0.025 | 0.016 |
| `gate-right` | 0.702 | 0.334 | 102 | `Gate5` | 0.001 | 9.6 | 0.011 | 0.004 |
| `gate-right-b` | 0.695 | 0.332 | 121 | `gate-right` | 0.006 | 5.9 | 0.027 | 0.012 |
| `lamp-left` | 0.363 | 0.398 | 127 | `L16a` | 0.011 | 3.5 | 0.014 | 0.013 |
| `lamp-right` | 0.704 | 0.338 | 126 | `L16b` | 0.009 | 2.2 | 0.012 | 0.01 |

On the third machine the two photographs' lines of sight miss each other at the two ramp gates, so those reads are left out. Measured on the other machines by themselves, the left bulb lies 0.009 and 0.019 and the right bulb 0.013 from the places above. But each of these lies nearer to the gate beside the bulb, so none counts as a check: the two bulbs rest on the photographs of one machine and the table. The table binds the two bulbs the other way round; the ROM's names and the manual's chart decide which is lamp 16 and which is lamp 53.

## Bulbs without a placement

- `flasher.2r`: the separate places of two of the four bulbs of flash drive 2R: both stand below one long window, whose middle is placed. Resolution path: a photograph of the underside at that window without its wires.
- `flasher.4r`: the separate places of two of the three playfield bulbs of flash drive 4R: both stand below one large window, whose middle is placed. Resolution path: a photograph of the underside at that window without its wires.
- `flasher.5r`: the two bulbs of flash drive 5R under red domes at the rear left: the domes stand on the ramp and only the table's effects, at about (0.085, 0.097) and (0.129, 0.057), locate them. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `flasher.6r`: the separate places of two of the three playfield bulbs of flash drive 6R: both stand below one large window, whose middle is placed. Resolution path: a photograph of the underside at that window without its wires.
- `gi.general-illumination`: the illumination sockets at the holes h-9, h-18, h-21 and h-24 of the board: photographed machines have sockets there and the table lights them, but the manual's bulb drawing marks none, so owners may have added them. Resolution path: the factory's lamp harness drawing, or the undersides of two unaltered machines.
