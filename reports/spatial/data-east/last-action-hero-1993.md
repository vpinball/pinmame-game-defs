# Last Action Hero (Data East 1993) spatial audit

29 switches, 48 lamps and 18 coils have one placement each, except `flasher.2r` with 3 and `flasher.6r` with 2 and `gi.general-illumination` with 22 and `lamp.captive-balls-x2` with 2 and `lamp.outlanes-x2` with 2 and `lamp.return-lanes-x2` with 2, 164 in all, and every one is `validated` except `coil.ball-launch.effect`, `gi.general-illumination.emitter.22`, `switch.shooter-lane.sensor`, `switch.right-stand-up-top.sensor`, `lamp.left-ramp.emitter`, `lamp.right-scoop.emitter`, `lamp.lock-bottom-right.emitter`, `lamp.lock-top-left.emitter`, `lamp.middle-scoop-left.emitter`, `lamp.middle-scoop-mid-left.emitter`, `lamp.middle-scoop-mid-right.emitter`, `lamp.middle-scoop-right.emitter`, `lamp.smart-missile.emitter`, `lamp.ripper-r-first.emitter`, `lamp.ripper-i.emitter`, `lamp.ripper-p-first.emitter`, `lamp.ripper-p-second.emitter`, `lamp.ripper-e.emitter`, `lamp.ripper-r-last.emitter`, `coil.trough-lockout.effect`, `coil.ball-release.effect`, `coil.ball-lock.effect`, `flasher.3r.emitter`, `flasher.4r.emitter`, `magnet.magnet-2.effect`, `magnet.magnet-1.effect`, `magnet.magnet-3.effect`, `switch.trough-1-left.sensor`, `switch.trough-2.sensor`, `switch.trough-3.sensor`, `switch.trough-4.sensor`, `switch.trough-5.sensor`, `switch.trough-6.sensor`, `switch.trough-7-right.sensor`, `switch.drop-target-c.sensor`, `switch.drop-target-r.sensor`, `switch.drop-target-n.sensor`, `switch.drop-target-e.sensor`, `switch.left-lock-top.sensor`, `switch.left-lock-bottom.sensor`, `switch.animated-cat-target.sensor`, `switch.left-ramp-exit.sensor`, `switch.left-ramp-entrance.sensor`, `switch.scoop-spinner.sensor`, `switch.crane-left-limit.sensor`, `switch.crane-right-limit.sensor`, which are `observed`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, the picture of a real board on the table's playfield mesh, drawn from straight above, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured every picture on enlarged, randomly shifted crops with a pixel grid and neutral numbers, and the three drawings on gridded tiles. They were given descriptions of the features to look for, no coordinates, no definition and no other reader's result.

The curator paired the reads with the parts through the fits of the pages. Left out are lamp-46 on lamp-drawing (0.0204 away), because the socket's barrel or a hidden edge was read there and not the part itself, and one read of the ramp diverter's crank as a lamp socket.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-bare` | Pinside topic fubar-a-last-action-hero-resto, post 8930470: the machine's own board, stripped bare, from above | 127 | 0.0078 | 0.008 |
| `board-bare-2` | Pinside topic fubar-a-last-action-hero-resto, post 8930511: the same bare board after its clear coat, from its front | 10 | 0.0038 | 0.0072 |
| `coil-drawing` | Operator manual, printed page 32, Flash Lamp / Coil Tests, rendered at 300 dpi | 63 | 0.0078 | 0.0084 |
| `lamp-drawing` | Operator manual, printed page 31, Lamp Locations, rendered at 300 dpi | 46 | 0.0061 | 0.0064 |
| `switch-drawing` | Operator manual, printed page 29, Switch Locations, rendered at 300 dpi | 63 | 0.0083 | 0.0089 |
| `table-playfield` | Straight-down render, three pixels to a table unit, of the retained table's playfield mesh with its own texture; render_playfield.py made it | frame | - | - |
| `top-a` | Pinside topic fubar-a-last-action-hero-resto, post 8930458: the same playfield before it was taken apart, without its apron | 31 | 0.0073 | 0.0078 |
| `top-b` | Pinside topic fubar-a-last-action-hero-resto, post 8930624: the finished machine | 18 | 0.0039 | 0.0063 |
| `under-a` | Pinside advertisement 220539: the wired underside | 43 | 0.0091 | 0.0098 |
| `under-b` | Pinside advertisement 208672: the wired underside | 45 | 0.0084 | 0.0095 |

## Projections

- `lamp.grid-find-benedict.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-last.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-action.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-hero.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-super-crane.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-turbo-bumper.emitter`: the turbo bumper's opening in the board; the bulb is in the bumper's body.
- `lamp.bottom-turbo-bumper.emitter`: the turbo bumper's opening in the board; the bulb is in the bumper's body.
- `lamp.right-turbo-bumper.emitter`: the turbo bumper's opening in the board; the bulb is in the bumper's body.
- `lamp.grid-fast-scoring.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-go-to-the-movies.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-save-danny.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-light-extra-ball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-cat-millions.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-to-the-roof.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-red-eye.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-big-mistake.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.crane-c.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.crane-r.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.crane-a.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.crane-n.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.crane-e.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.animated-cat-target.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.wild-card.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.benedicts-eyeball-top.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.benedicts-eyeball-middle.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.benedicts-eyeball-bottom.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.top-rollover-left.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.top-rollover-middle.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.top-rollover-right.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.captive-balls-x2.emitter.1`: the two windows at the captive balls, left and right; one bulb stands below each.
- `lamp.captive-balls-x2.emitter.2`: the two windows at the captive balls, left and right; one bulb stands below each.
- `lamp.ticket.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.shield-left.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.shield-left-center.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.shield-right-center.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.shield-right.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.more-time.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.extra-ball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.m-ball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.return-lanes-x2.emitter.1`: the two return-lane windows, left and right; one bulb stands below each.
- `lamp.return-lanes-x2.emitter.2`: the two return-lane windows, left and right; one bulb stands below each.
- `lamp.spinner.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.chicken.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.outlanes-x2.emitter.1`: the two outlane windows, left and right; one bulb stands below each.
- `lamp.outlanes-x2.emitter.2`: the two outlane windows, left and right; one bulb stands below each.
- `lamp.the-roof.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.jackpot.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.ripper.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.save-danny.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.shoot-again.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.shoot-the-crane.emitter`: the window in the board; the bulb stands in a socket below it.
- `coil.ball-launch.effect`: the shooter lane's slot, where the ball rests; the launcher strikes it from the front.
- `coil.vuk.effect`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `coil.right-scoop.effect`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `gi.general-illumination.emitter.1`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.2`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.3`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.4`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.5`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.6`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.7`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.8`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.9`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.10`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.11`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.12`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.13`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.14`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.15`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.16`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.17`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.18`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.19`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.20`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.21`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `gi.general-illumination.emitter.22`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed.
- `coil.ramp-diverter.effect`: the hole of the diverter's shaft; the coil and its crank hang below.
- `coil.drop-target-reset.effect`: the middle of the drop targets' slot; the coil hangs below it and raises all five.
- `motor.crane.effect`: the opening in the board through which the crane's shaft rises; the motor hangs below.
- `coil.middle-scoop.effect`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `coil.left-turbo-bumper.effect`: the turbo bumper's opening in the board.
- `coil.center-turbo-bumper.effect`: the turbo bumper's opening in the board.
- `coil.right-turbo-bumper.effect`: the turbo bumper's opening in the board.
- `coil.left-slingshot.effect`: the slot of the kicker arm in the board.
- `coil.right-slingshot.effect`: the slot of the kicker arm in the board.
- `coil.ripper-kickback.effect`: the switch's slot in the Ripper lane; the kicker stands behind it at the lane's end.
- `flasher.2r.emitter.1`: the three windows in front of the left ramp's entrance.
- `flasher.2r.emitter.2`: the three windows in front of the left ramp's entrance.
- `flasher.2r.emitter.3`: the three windows in front of the left ramp's entrance.
- `flasher.5r.emitter`: the window between the top lanes and the bumpers; it shows where the group's light comes up.
- `flasher.6r.emitter.1`: the window beside the right captive ball's lane and the one under the castle's explosion; the two bulbs on the right side of the playfield are not placed.
- `flasher.6r.emitter.2`: the window beside the right captive ball's lane and the one under the castle's explosion; the two bulbs on the right side of the playfield are not placed.
- `flasher.8r.emitter`: the hole in the board beside which the manual's drawing prints 8R; both photographed undersides have a flash lamp's socket at it.
- `switch.shooter-lane.sensor`: the middle of the shooter lane's slot, in which the rollover's wire stands.
- `switch.drop-target-a.sensor`: the middle of the long slot in which the five drop targets stand; this is the middle one.
- `switch.single-left-rollover.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-stand-up-top.sensor`: the target's face where it stands in the board.
- `switch.right-stand-up-middle.sensor`: the target's face where it stands in the board.
- `switch.right-stand-up-bottom.sensor`: the target's face where it stands in the board.
- `switch.top-rollover-left.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.top-rollover-middle.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.top-rollover-right.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-scoop.sensor`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `switch.left-turbo-bumper.sensor`: the turbo bumper's opening in the board.
- `switch.bottom-turbo-bumper.sensor`: the turbo bumper's opening in the board.
- `switch.right-turbo-bumper.sensor`: the turbo bumper's opening in the board.
- `switch.left-slingshot.sensor`: the slot of the kicker arm in the board.
- `switch.right-slingshot.sensor`: the slot of the kicker arm in the board.
- `switch.right-scoop-rollover.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.left-captive-rollover.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.left-captive-target.sensor`: the face of the captive ball's target where it stands in the board.
- `switch.left-return-lane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-return-lane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.left-outlane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-outlane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.vuk.sensor`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `switch.ripper-kickback.sensor`: the slot in the Ripper lane in which the switch's wire stands.
- `switch.drop-target-bar.sensor`: the middle of the drop targets' slot; the bar stands behind the targets, and its two switches hang below the two short arms of the slot.
- `switch.right-captive-rollover.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-captive-target.sensor`: the face of the captive ball's target where it stands in the board.
- `switch.middle-scoop-left.sensor`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `switch.middle-scoop-right.sensor`: the right middle scoop's opening in the board, from which the ball runs over the switch in the trough below.

## Extrapolated placements

- `switch.left-outlane.sensor`: extrapolated from photographs of two boards that agree within 0.0117 (board-bare: 0.0401 beyond its controls, 5 controls held out over 0.0817, worst error 0.0029; under-a: 0.0773 beyond its controls, 3 controls held out over 0.1664, worst error 0.0092).
- `switch.right-outlane.sensor`: extrapolated from photographs of two boards that agree within 0.0015 (board-bare: 0.0382 beyond its controls, 4 controls held out over 0.0802, worst error 0.0029; under-b: 0.0788 beyond its controls, 10 controls held out over 0.1763, worst error 0.01).

## Unresolved

- `coil.ball-launch.effect`: one photograph of the bare board shows the slot, but too near the board's edge for the parts it is fitted to. Resolution path: a photograph of the shooter lane from above with the board's front edge.
- `gi.general-illumination.emitter.22`: one of the sockets, at the right slingshot, lies just outside the parts that the photographs are fitted to, and the bulbs on plastics are not placed. Resolution path: a photograph of the right slingshot's underside.
- `switch.shooter-lane.sensor`: one photograph of the bare board shows the slot, but too near the board's edge for the parts it is fitted to. Resolution path: a photograph of the shooter lane from above with the board's front edge.
- `switch.right-stand-up-top.sensor`: the target stands just outside the parts that the photographs are fitted to. Resolution path: a photograph of the right side of the playfield from above.
- `lamp.left-ramp.emitter`: the bulb stands on a raised part, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.right-scoop.emitter`: the bulb stands on a raised part, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.lock-bottom-right.emitter`: the bulb stands on a raised part, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.lock-top-left.emitter`: the bulb stands on a raised part, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.middle-scoop-left.emitter`: the bulb stands on a raised part, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.middle-scoop-mid-left.emitter`: the bulb stands on a raised part, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.middle-scoop-mid-right.emitter`: the bulb stands on a raised part, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.middle-scoop-right.emitter`: the bulb stands on a raised part, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.smart-missile.emitter`: the cap is on the card holder, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: a photograph of the card holder from straight above with the board's side edges.
- `lamp.ripper-r-first.emitter`: the cap is on the card holder, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: a photograph of the card holder from straight above with the board's side edges.
- `lamp.ripper-i.emitter`: the cap is on the card holder, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: a photograph of the card holder from straight above with the board's side edges.
- `lamp.ripper-p-first.emitter`: the cap is on the card holder, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: a photograph of the card holder from straight above with the board's side edges.
- `lamp.ripper-p-second.emitter`: the cap is on the card holder, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: a photograph of the card holder from straight above with the board's side edges.
- `lamp.ripper-e.emitter`: the cap is on the card holder, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: a photograph of the card holder from straight above with the board's side edges.
- `lamp.ripper-r-last.emitter`: the cap is on the card holder, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: a photograph of the card holder from straight above with the board's side edges.
- `coil.trough-lockout.effect`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `coil.ball-release.effect`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `coil.ball-lock.effect`: the coil stands in the raised lock on the left side, and the place is the middle of the table's lock post. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `flasher.3r.emitter`: the manual's drawing prints 3R beside this hole at the rear left corner, photographs show a red dome above it, and the lamp's wires pass through it. The bulb stands above the board. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `flasher.4r.emitter`: the manual's drawing prints 4R beside this hole at the rear right corner, photographs show a red dome above it, and the lamp's wires pass through it. The bulb stands above the board. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `magnet.magnet-2.effect`: undersides of two machines show a magnet here, and the place is measured there; which of the three it is rests on the names in the retained table's script, center for 38, left for 37 and right for 39. The magnets' wires are all black, and the letters an owner wrote beside them do not settle it. Resolution path: the Magnet Test on a machine, or a trace of each magnet's wire to pins 3, 4 and 7 of the magnet board's J2.
- `magnet.magnet-1.effect`: undersides of two machines show a magnet here, and the place is measured there; which of the three it is rests on the names in the retained table's script, center for 38, left for 37 and right for 39. The magnets' wires are all black, and the letters an owner wrote beside them do not settle it. Resolution path: the Magnet Test on a machine, or a trace of each magnet's wire to pins 3, 4 and 7 of the magnet board's J2.
- `magnet.magnet-3.effect`: undersides of two machines show a magnet here, and the place is measured there; which of the three it is rests on the names in the retained table's script, center for 38, left for 37 and right for 39. The magnets' wires are all black, and the letters an owner wrote beside them do not settle it. Resolution path: the Magnet Test on a machine, or a trace of each magnet's wire to pins 3, 4 and 7 of the magnet board's J2.
- `switch.trough-1-left.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-2.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-3.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-4.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-5.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-6.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-7-right.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.drop-target-c.sensor`: the five targets share one slot, whose middle is measured; this target's share of it is the table's. Resolution path: a photograph of the standing bank from above.
- `switch.drop-target-r.sensor`: the five targets share one slot, whose middle is measured; this target's share of it is the table's. Resolution path: a photograph of the standing bank from above.
- `switch.drop-target-n.sensor`: the five targets share one slot, whose middle is measured; this target's share of it is the table's. Resolution path: a photograph of the standing bank from above.
- `switch.drop-target-e.sensor`: the five targets share one slot, whose middle is measured; this target's share of it is the table's. Resolution path: a photograph of the standing bank from above.
- `switch.left-lock-top.sensor`: the switch stands on a ramp or in the raised lock, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.left-lock-bottom.sensor`: the switch stands on a ramp or in the raised lock, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.animated-cat-target.sensor`: only the table places the cat's target; photographs show its figure, not where the target meets the board. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.left-ramp-exit.sensor`: the switch stands on a ramp or in the raised lock, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.left-ramp-entrance.sensor`: the switch stands on a ramp or in the raised lock, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.scoop-spinner.sensor`: the spinner hangs above the board, and only the table places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.crane-left-limit.sensor`: the place is the number's on the manual's Switch Locations drawing, which prints 60 at the left ramp's entrance and 61 at the up-kicker, the two ends of the boom's sweep. The switch itself is at the crane's drive. Resolution path: a photograph of the crane's motor bracket.
- `switch.crane-right-limit.sensor`: the place is the number's on the manual's Switch Locations drawing, which prints 60 at the left ramp's entrance and 61 at the up-kicker, the two ends of the boom's sweep. The switch itself is at the crane's drive. Resolution path: a photograph of the crane's motor bracket.

## Places that are not measured

42 of the unresolved placements do not come from the register, or, for the magnets, lack a source that says which magnet is which.

| Placement | x | y | Basis |
| --- | ---: | ---: | --- |
| `lamp.left-ramp.emitter` | 0.126 | 0.138 | number on the manual's drawing |
| `lamp.right-scoop.emitter` | 0.855 | 0.518 | number on the manual's drawing |
| `lamp.lock-bottom-right.emitter` | 0.104 | 0.273 | number on the manual's drawing |
| `lamp.lock-top-left.emitter` | 0.032 | 0.25 | number on the manual's drawing |
| `lamp.middle-scoop-left.emitter` | 0.434 | 0.347 | number on the manual's drawing |
| `lamp.middle-scoop-mid-left.emitter` | 0.498 | 0.346 | number on the manual's drawing |
| `lamp.middle-scoop-mid-right.emitter` | 0.611 | 0.342 | number on the manual's drawing |
| `lamp.middle-scoop-right.emitter` | 0.682 | 0.339 | number on the manual's drawing |
| `lamp.smart-missile.emitter` | 0.856 | 0.851 | number on the manual's drawing |
| `lamp.ripper-r-first.emitter` | 0.051 | 0.839 | number on the manual's drawing |
| `lamp.ripper-i.emitter` | 0.104 | 0.854 | number on the manual's drawing |
| `lamp.ripper-p-first.emitter` | 0.145 | 0.87 | number on the manual's drawing |
| `lamp.ripper-p-second.emitter` | 0.195 | 0.883 | number on the manual's drawing |
| `lamp.ripper-e.emitter` | 0.245 | 0.9 | number on the manual's drawing |
| `lamp.ripper-r-last.emitter` | 0.296 | 0.914 | number on the manual's drawing |
| `coil.trough-lockout.effect` | 0.813464 | 0.881261 | table object sw14 |
| `coil.ball-release.effect` | 0.880382 | 0.863238 | table object sw15 |
| `coil.ball-lock.effect` | 0.061822 | 0.4328 | middle of the table's mesh blockPost_BM_Room |
| `flasher.3r.emitter` | 0.119 | 0.023 | hole-2 in the table's playfield picture |
| `flasher.4r.emitter` | 0.941 | 0.105 | hole-18 in the table's playfield picture |
| `magnet.magnet-2.effect` | 0.392 | 0.633 | register position magnet-left |
| `magnet.magnet-1.effect` | 0.473 | 0.571 | register position magnet-rear |
| `magnet.magnet-3.effect` | 0.552 | 0.635 | register position magnet-right |
| `switch.trough-1-left.sensor` | 0.524333 | 0.95465 | table object sw9 |
| `switch.trough-2.sensor` | 0.608068 | 0.934108 | table object sw10 |
| `switch.trough-3.sensor` | 0.660452 | 0.921149 | table object sw11 |
| `switch.trough-4.sensor` | 0.709831 | 0.907794 | table object sw12 |
| `switch.trough-5.sensor` | 0.761627 | 0.894465 | table object sw13 |
| `switch.trough-6.sensor` | 0.813464 | 0.881261 | table object sw14 |
| `switch.trough-7-right.sensor` | 0.880382 | 0.863238 | table object sw15 |
| `switch.drop-target-c.sensor` | 0.151425 | 0.526567 | table object sw17 |
| `switch.drop-target-r.sensor` | 0.158144 | 0.50064 | table object sw18 |
| `switch.drop-target-n.sensor` | 0.171879 | 0.447671 | table object sw20 |
| `switch.drop-target-e.sensor` | 0.178678 | 0.421427 | table object sw21 |
| `switch.left-lock-top.sensor` | 0.060739 | 0.395881 | table object sw22 |
| `switch.left-lock-bottom.sensor` | 0.060726 | 0.419459 | table object sw23 |
| `switch.animated-cat-target.sensor` | 0.278254 | 0.307854 | table object Sw32 |
| `switch.left-ramp-exit.sensor` | 0.200315 | 0.036509 | table object Sw45 |
| `switch.left-ramp-entrance.sensor` | 0.123397 | 0.180013 | table object Sw46 |
| `switch.scoop-spinner.sensor` | 0.548139 | 0.328067 | table object Sw59 |
| `switch.crane-left-limit.sensor` | 0.042 | 0.314 | number on the manual's drawing |
| `switch.crane-right-limit.sensor` | 0.848 | 0.064 | number on the manual's drawing |

## Devices and bulbs without a placement

- `coil.crane-lock`: the crane lock's coil: it rides under the swinging boom and has no fixed place. Resolution path: a rule for parts that move over the playfield.
- `flasher.crane-and-insert`: the two bulbs in the crane's cab and the two behind the backglass: the cab turns with the boom, and the other two are in the backbox. Resolution path: a rule for parts that move over the playfield.
- `gi.general-illumination`: the illumination bulbs on plastics, and the sockets that wires and brackets hide on both photographed undersides: no two photographs locate them. Resolution path: photographs of the plastics from above and of a bare underside.
- `flasher.3r`: the second playfield bulb of flash drive 3R: the manual's drawing prints 3R a second time at about (0.04, 0.25), beside the raised lock, and no photograph shows a bulb there. Resolution path: a photograph of the lock's left side.
- `flasher.4r`: the second playfield bulb of flash drive 4R: the manual's drawing prints 4R a second time above the right end of the board's rear edge, where the back panel stands. Resolution path: a photograph of the back panel from straight ahead.
- `flasher.5r`: the separate places of the three bulbs of flash drive 5R: the wiring drawings count three on the playfield, the location drawing prints two numbers, and one window is measured. Resolution path: a photograph of the underside behind the bumpers without the wires.
- `flasher.6r`: the two bulbs of flash drive 6R on the right side: the manual's drawing prints them at about (0.93, 0.55) and (0.98, 0.59), beside the right ramp, and no photograph shows them clearly. Resolution path: a photograph of the right side from above.
