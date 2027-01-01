# The Who's Tommy Pinball Wizard (Data East 1994) spatial audit

25 switches, 52 lamps and 14 coils have one placement each, except `flasher.4r` with 2 and `flasher.7r` with 2 and `gi.general-illumination` with 21 and `lamp.outlanes` with 2 and `lamp.return-lanes` with 2, 167 in all, and every one is `validated` except `gi.general-illumination.emitter.1`, `gi.general-illumination.emitter.2`, `gi.general-illumination.emitter.3`, `coil.top-diverter.effect`, `switch.top-right-rollover.sensor`, `lamp.captain-walker-left.emitter`, `lamp.captain-walker-right.emitter`, `lamp.airplane.emitter`, `lamp.sally-simpson-left.emitter`, `lamp.sally-simpson-right.emitter`, `coil.six-ball-lockout.effect`, `coil.ball-eject.effect`, `coil.auto-ball-launch.effect`, `motor.airplane.effect.1`, `motor.airplane.effect.2`, `flasher.1r.emitter.1`, `flasher.1r.emitter.2`, `flasher.1r.emitter.3`, `flasher.1r.emitter.4`, `flasher.2r.emitter`, `flasher.2r.emitter.2`, `flasher.2r.emitter.3`, `flasher.3r.emitter.1`, `flasher.3r.emitter.2`, `flasher.5r.emitter.1`, `flasher.5r.emitter.2`, `flasher.5r.emitter.3`, `flasher.5r.emitter.4`, `flasher.6r.emitter.1`, `flasher.6r.emitter.2`, `flasher.6r.emitter.3`, `flasher.6r.emitter.4`, `flasher.8r.emitter.1`, `flasher.8r.emitter.2`, `flasher.8r.emitter.3`, `servo.blinder.effect.1`, `servo.blinder.effect.2`, `switch.trough-1-left.sensor`, `switch.trough-2.sensor`, `switch.trough-3.sensor`, `switch.trough-4.sensor`, `switch.trough-5.sensor`, `switch.trough-6.sensor`, `switch.trough-7-right.sensor`, `switch.shooter-lane.sensor`, `switch.left-3-bank-bottom.sensor`, `switch.left-3-bank-top.sensor`, `switch.mirror-up.sensor`, `switch.right-ramp-enter.sensor`, `switch.mirror-down.sensor`, `switch.right-3-bank-top.sensor`, `switch.right-3-bank-bottom.sensor`, `switch.left-spinner.sensor`, `switch.right-spinner.sensor`, `switch.left-ramp-enter.sensor`, `switch.left-ramp-exit.sensor`, `switch.right-ramp-exit.sensor`, which are `observed`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, the picture of a real board that the table lays over its playfield edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured every picture on enlarged, randomly shifted crops with a pixel grid and neutral numbers, and the three drawings on gridded tiles. They were given descriptions of the features to look for, no coordinates, no definition and no other reader's result.

The curator paired the reads with the parts through the fits of the pages. Left out are lamp-44 on board-bare (0.028 away), because another part was read there, or a socket on a bracket beside its window.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-bare` | Pinside topic 2021-tommy-resto, post 6050635: a bare replacement board from above | 130 | 0.0079 | 0.008 |
| `coil-drawing` | Operator manual, PDF page 40, flash lamp and coil locations, rendered at 300 dpi | 58 | 0.0054 | 0.0056 |
| `lamp-drawing` | Operator manual, PDF page 39, lamp locations, rendered at 300 dpi | 16 | 0.0042 | 0.0081 |
| `switch-drawing` | Operator manual, PDF page 37, switch locations, rendered at 300 dpi | 39 | 0.0088 | 0.0096 |
| `table-playfield` | The retained table's own playfield picture, Tommy_pf, as the table stores it, with the transparent windows painted magenta | frame | - | - |
| `top-a` | Pinside topic 2021-tommy-resto, post 6050628: the machine's old playfield from above, its plastics removed | 95 | 0.0083 | 0.0085 |
| `top-b` | Pinside topic 2021-tommy-resto, post 6136754: the replacement board from above while its parts go on | 56 | 0.0089 | 0.0093 |
| `under-a` | Pinside topic 2021-tommy-resto, post 6070814: the underside with its sockets and harness | 73 | 0.0065 | 0.0067 |
| `under-c` | Pinside advertisement 220514, picture 13: the middle of the underside | 22 | 0.0065 | 0.0092 |
| `under-d` | Pinside advertisement 220514, picture 14: the upper middle of the underside | 18 | 0.0075 | 0.0092 |
| `under-e` | Pinside advertisement 220514, picture 15: the rear part of the underside | 13 | 0.0059 | 0.007 |

## Projections

- `lamp.grid-christmas.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-cousin-kevin.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-holiday-camp.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-lite-extra-ball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-silver-ball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-captain-walker.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-wizard.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.skill-shot.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-smash-the-mirror.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-fiddle-about.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-acid-queen.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-theres-a-doctor.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-tommy-scoring.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.grid-sally-simpson.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.jackpot.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.double-jackpot.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-ramp-standup-left.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-ramp-standup-right.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.ramp-standup-top.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.silver-ball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-3-bank-bottom.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-3-bank-middle.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-3-bank-top.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.spinner-bonus-left.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.extra-ball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.light-union-jack-left.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.genius.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-3-bank-top.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-3-bank-middle.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-3-bank-bottom.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.mystery.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.more-time.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-tommy-t.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-tommy-o.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-tommy-m1.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-tommy-m2.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-tommy-y.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.outlanes.emitter.1`: the two outlane windows, left and right; one bulb stands below each.
- `lamp.outlanes.emitter.2`: the two outlane windows, left and right; one bulb stands below each.
- `lamp.mirror-multiball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.shoot-again.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-turbo-bumper.emitter`: the turbo bumper's opening in the board; the bulb is in the bumper's body.
- `lamp.center-turbo-bumper.emitter`: the turbo bumper's opening in the board; the bulb is in the bumper's body.
- `lamp.right-turbo-bumper.emitter`: the turbo bumper's opening in the board; the bulb is in the bumper's body.
- `lamp.spinner-bonus-right.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.lite-union-jack-right.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.holiday-camp.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.return-lanes.emitter.1`: the two return-lane windows, left and right; one bulb stands below each.
- `lamp.return-lanes.emitter.2`: the two return-lane windows, left and right; one bulb stands below each.
- `lamp.acid-queen-left.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.acid-queen-center.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.acid-queen-right.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.scoop-multiball.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.collect-union-jack.emitter`: the window in the board; the bulb stands in a socket below it.
- `coil.vuk.effect`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `coil.left-scoop.effect`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `coil.eject.effect`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `gi.general-illumination.emitter.1`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.2`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.3`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.4`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.5`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.6`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.7`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.8`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.9`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.10`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.11`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.12`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.13`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.14`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.15`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.16`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.17`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.18`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.19`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.20`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `gi.general-illumination.emitter.21`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed.
- `coil.top-diverter.effect`: the hole at the rear edge that the manual's pointer 12 ends at.
- `motor.mirror.effect`: the slot in the board out of which the mirror rises; the motor hangs below.
- `flasher.tommy.emitter`: the clear window in front of the mirror; the bulb stands on a bracket below it. The other three bulbs are in the backbox.
- `coil.top-left-turbo-bumper.effect`: the turbo bumper's opening in the board.
- `coil.top-center-turbo-bumper.effect`: the turbo bumper's opening in the board.
- `coil.top-right-turbo-bumper.effect`: the turbo bumper's opening in the board.
- `coil.left-slingshot.effect`: the slot of the kicker arm in the board.
- `coil.right-slingshot.effect`: the slot of the kicker arm in the board.
- `flasher.4r.emitter.1`: the two holes in the board at which the manual's two pointers 4R end; a photographed underside has a flash lamp's socket at the first. The other two bulbs are in the backbox.
- `flasher.4r.emitter.2`: the two holes in the board at which the manual's two pointers 4R end; a photographed underside has a flash lamp's socket at the first. The other two bulbs are in the backbox.
- `flasher.7r.emitter.1`: the two windows beside the captive ball, front and rear; one bulb stands below each. The other two bulbs are in the backbox.
- `flasher.7r.emitter.2`: the two windows beside the captive ball, front and rear; one bulb stands below each. The other two bulbs are in the backbox.
- `switch.left-slingshot.sensor`: the slot of the kicker arm in the board.
- `switch.right-slingshot.sensor`: the slot of the kicker arm in the board.
- `switch.vuk.sensor`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `switch.left-ramp-standup-left.sensor`: the opening in the board in which the target stands.
- `switch.left-ramp-standup-right.sensor`: the opening in the board in which the target stands.
- `switch.right-ramp-standup.sensor`: the opening in the board in which the target stands.
- `switch.left-scoop.sensor`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `switch.silver-ball-target.sensor`: the opening in the board in which the target stands.
- `switch.left-3-bank-middle.sensor`: the middle of the long slot in which the bank's three targets stand; this is the middle one.
- `switch.top-left-rollover.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.mirror-target.sensor`: the slot in the board out of which the mirror rises; the switch is on the mirror.
- `switch.right-3-bank-middle.sensor`: the middle of the long slot in which the bank's three targets stand; this is the middle one.
- `switch.left-return-lane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-return-lane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.middle-standup.sensor`: the opening in the board in which the target stands.
- `switch.mirror-trough.sensor`: the opening in the board through which the ball enters the trough; the switch hangs in the trough below.
- `switch.skill-trough.sensor`: the opening in the board through which the ball enters the trough; the switch hangs in the trough below.
- `switch.captive-ball-target.sensor`: the opening in the board in which the target stands.
- `switch.eject.sensor`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `switch.top-right-rollover.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.left-turbo-bumper.sensor`: the turbo bumper's opening in the board.
- `switch.center-turbo-bumper.sensor`: the turbo bumper's opening in the board.
- `switch.right-turbo-bumper.sensor`: the turbo bumper's opening in the board.
- `switch.left-outlane.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.right-outlane.sensor`: the slot in the board in which the rollover's wire stands.

## Extrapolated placements

- `lamp.skill-shot.emitter`: extrapolated from photographs of two boards that agree within 0.003 (board-bare: 0.0552 beyond its controls, 11 controls held out over 0.1952, worst error 0.0088; top-a: 0.1151 beyond its controls, 21 controls held out over 0.2474, worst error 0.0128).
- `switch.left-outlane.sensor`: extrapolated from photographs of two boards that agree within 0.0017 (board-bare: 0.0202 beyond its controls, 4 controls held out over 0.0583, worst error 0.0038; top-a: 0.0219 beyond its controls, 2 controls held out over 0.0583, worst error 0.0032).

## Unresolved

- `gi.general-illumination.emitter.1`: the two sockets in the rear left corner and the one in the rear right corner lie outside the parts that the photographs are fitted to, and the bulbs on plastics and brackets are not placed. Resolution path: photographs of the rear corners of a bare underside.
- `gi.general-illumination.emitter.2`: the two sockets in the rear left corner and the one in the rear right corner lie outside the parts that the photographs are fitted to, and the bulbs on plastics and brackets are not placed. Resolution path: photographs of the rear corners of a bare underside.
- `gi.general-illumination.emitter.3`: the two sockets in the rear left corner and the one in the rear right corner lie outside the parts that the photographs are fitted to, and the bulbs on plastics and brackets are not placed. Resolution path: photographs of the rear corners of a bare underside.
- `coil.top-diverter.effect`: only the table's picture and the manual's pointer show the hole. Resolution path: a photograph of the rear edge from above.
- `switch.top-right-rollover.sensor`: the slot lies just outside the parts that the photographs are fitted to, and the two photographs that show it are of one board. Resolution path: a photograph of another machine's rear right corner from above.
- `lamp.captain-walker-left.emitter`: the bulb stands on a ramp, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.captain-walker-right.emitter`: the bulb stands on a ramp, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.airplane.emitter`: the bulb is on the airplane above the playfield, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.sally-simpson-left.emitter`: the bulb stands on a ramp, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.sally-simpson-right.emitter`: the bulb stands on a ramp, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `coil.six-ball-lockout.effect`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat, and the manual's drawing agrees. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `coil.ball-eject.effect`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat, and the manual's drawing agrees. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `coil.auto-ball-launch.effect`: the shooter lane lies outside the parts that the photographs are fitted to, and only the table's object places it. Resolution path: a photograph of the shooter lane from above with the board's front edge.
- `motor.airplane.effect.1`: the two motors turn the propellers of the airplane above the playfield, and only the table places them. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `motor.airplane.effect.2`: the two motors turn the propellers of the airplane above the playfield, and only the table places them. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `flasher.1r.emitter.1`: the table places two bulbs under each of the two windows at the bottom arch, and the manual's drawing prints 1R at both. On the underside that shows this part the harness hides most of both windows, and one lamp holder can be read at each. Resolution path: a photograph of the front edge of an underside.
- `flasher.1r.emitter.2`: the table places two bulbs under each of the two windows at the bottom arch, and the manual's drawing prints 1R at both. On the underside that shows this part the harness hides most of both windows, and one lamp holder can be read at each. Resolution path: a photograph of the front edge of an underside.
- `flasher.1r.emitter.3`: the table places two bulbs under each of the two windows at the bottom arch, and the manual's drawing prints 1R at both. On the underside that shows this part the harness hides most of both windows, and one lamp holder can be read at each. Resolution path: a photograph of the front edge of an underside.
- `flasher.1r.emitter.4`: the table places two bulbs under each of the two windows at the bottom arch, and the manual's drawing prints 1R at both. On the underside that shows this part the harness hides most of both windows, and one lamp holder can be read at each. Resolution path: a photograph of the front edge of an underside.
- `flasher.2r.emitter`: the first place is the table's dome in the rear right corner, where an underside shows a hole with orange wires; the others are sockets. The bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's they are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below.
- `flasher.2r.emitter.2`: the first place is the table's dome in the rear right corner, where an underside shows a hole with orange wires; the others are sockets. The bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's they are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below.
- `flasher.2r.emitter.3`: the first place is the table's dome in the rear right corner, where an underside shows a hole with orange wires; the others are sockets. The bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's they are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below.
- `flasher.3r.emitter.1`: the table places the two bulbs on either side of the left scoop. The manual's drawing prints 3R once, at the rear one, and an underside has flash lamp wires in the hole between the two. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `flasher.3r.emitter.2`: the table places the two bulbs on either side of the left scoop. The manual's drawing prints 3R once, at the rear one, and an underside has flash lamp wires in the hole between the two. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `flasher.5r.emitter.1`: the bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's they are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below.
- `flasher.5r.emitter.2`: the bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's they are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below.
- `flasher.5r.emitter.3`: the bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's they are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below.
- `flasher.5r.emitter.4`: the bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's they are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below.
- `flasher.6r.emitter.1`: the four bulbs are on the back panel, and only the table places them. Resolution path: a photograph of the back panel from straight ahead.
- `flasher.6r.emitter.2`: the four bulbs are on the back panel, and only the table places them. Resolution path: a photograph of the back panel from straight ahead.
- `flasher.6r.emitter.3`: the four bulbs are on the back panel, and only the table places them. Resolution path: a photograph of the back panel from straight ahead.
- `flasher.6r.emitter.4`: the four bulbs are on the back panel, and only the table places them. Resolution path: a photograph of the back panel from straight ahead.
- `flasher.8r.emitter.1`: the bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's only the second can be read, in the same place; the others are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below.
- `flasher.8r.emitter.2`: the bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's only the second can be read, in the same place; the others are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below.
- `flasher.8r.emitter.3`: the bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's only the second can be read, in the same place; the others are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below.
- `servo.blinder.effect.1`: the places are the middles of the two blades in the table's folded pose, under the arch; the servo stands beside them. Resolution path: a photograph of the blinder from above with the arch removed.
- `servo.blinder.effect.2`: the places are the middles of the two blades in the table's folded pose, under the arch; the servo stands beside them. Resolution path: a photograph of the blinder from above with the arch removed.
- `switch.trough-1-left.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat, and the manual's drawing agrees. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-2.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat, and the manual's drawing agrees. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-3.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat, and the manual's drawing agrees. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-4.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat, and the manual's drawing agrees. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-5.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat, and the manual's drawing agrees. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-6.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat, and the manual's drawing agrees. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.trough-7-right.sensor`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat, and the manual's drawing agrees. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `switch.shooter-lane.sensor`: the shooter lane lies outside the parts that the photographs are fitted to, and only the table's object places it. Resolution path: a photograph of the shooter lane from above with the board's front edge.
- `switch.left-3-bank-bottom.sensor`: the three targets share one slot, whose middle is measured; this target's share of it is the table's, and the manual's drawing agrees. Resolution path: a photograph of the bank from above.
- `switch.left-3-bank-top.sensor`: the three targets share one slot, whose middle is measured; this target's share of it is the table's, and the manual's drawing agrees. Resolution path: a photograph of the bank from above.
- `switch.mirror-up.sensor`: the place is the number's on the manual's Switch Locations drawing, beside the mirror. The switch itself is at the mirror's drive below the board. Resolution path: a photograph of the mirror's motor bracket.
- `switch.right-ramp-enter.sensor`: the switch stands on a ramp or a wire rail, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.mirror-down.sensor`: the place is the number's on the manual's Switch Locations drawing, beside the mirror. The switch itself is at the mirror's drive below the board. Resolution path: a photograph of the mirror's motor bracket.
- `switch.right-3-bank-top.sensor`: the three targets share one slot, whose middle is measured; this target's share of it is the table's, and the manual's drawing agrees. Resolution path: a photograph of the bank from above.
- `switch.right-3-bank-bottom.sensor`: the three targets share one slot, whose middle is measured; this target's share of it is the table's, and the manual's drawing agrees. Resolution path: a photograph of the bank from above.
- `switch.left-spinner.sensor`: the spinner hangs above the board; the table places it, and the manual's drawing agrees. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.right-spinner.sensor`: the spinner hangs above the board; the table places it, and the manual's drawing agrees. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.left-ramp-enter.sensor`: the switch stands on a ramp or a wire rail, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.left-ramp-exit.sensor`: the switch stands on a ramp or a wire rail, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.right-ramp-exit.sensor`: the switch stands on a ramp or a wire rail, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.

## Places that are not measured twice

52 of the unresolved placements come from the table, from a number on the manual's drawing or from a single photograph.

| Placement | x | y | Basis |
| --- | ---: | ---: | --- |
| `lamp.captain-walker-left.emitter` | 0.185 | 0.316 | number on the manual's drawing |
| `lamp.captain-walker-right.emitter` | 0.651 | 0.327 | number on the manual's drawing |
| `lamp.airplane.emitter` | 0.499716 | 0.09382 | table object l56 |
| `lamp.sally-simpson-left.emitter` | 0.351 | 0.291 | number on the manual's drawing |
| `lamp.sally-simpson-right.emitter` | 0.689 | 0.364 | number on the manual's drawing |
| `coil.six-ball-lockout.effect` | 0.780408 | 0.895951 | table object sw14 |
| `coil.ball-eject.effect` | 0.870046 | 0.870686 | table object sw15 |
| `coil.auto-ball-launch.effect` | 0.944328 | 0.898676 | table object swPlunger |
| `motor.airplane.effect.1` | 0.235609 | 0.100231 | middle of the table's mesh Propeller1 |
| `motor.airplane.effect.2` | 0.763971 | 0.100231 | middle of the table's mesh Propeller2 |
| `flasher.1r.emitter.1` | 0.123787 | 0.829961 | table object F25B |
| `flasher.1r.emitter.2` | 0.169826 | 0.842255 | table object F25A |
| `flasher.1r.emitter.3` | 0.75255 | 0.840567 | table object F25C |
| `flasher.1r.emitter.4` | 0.79889 | 0.826842 | table object F25D |
| `flasher.2r.emitter` | 0.938444 | 0.034294 | table object Flasherbase1 |
| `flasher.2r.emitter.2` | 0.803 | 0.069 | socket on page under-e |
| `flasher.2r.emitter.3` | 0.756 | 0.039 | socket on page under-e |
| `flasher.3r.emitter.1` | 0.048729 | 0.435651 | table object F27 |
| `flasher.3r.emitter.2` | 0.04938 | 0.511549 | table object Flasherbase2 |
| `flasher.5r.emitter.1` | 0.53 | 0.096 | socket on page under-e |
| `flasher.5r.emitter.2` | 0.53 | 0.126 | socket on page under-e |
| `flasher.5r.emitter.3` | 0.529 | 0.074 | socket on page under-e |
| `flasher.5r.emitter.4` | 0.527 | 0.054 | socket on page under-e |
| `flasher.6r.emitter.1` | 0.155672 | 0.01013 | middle of the table's mesh Flasherbase3 |
| `flasher.6r.emitter.2` | 0.323739 | 0.01013 | middle of the table's mesh Flasherbase4 |
| `flasher.6r.emitter.3` | 0.676786 | 0.01013 | middle of the table's mesh Flasherbase5 |
| `flasher.6r.emitter.4` | 0.826891 | 0.01013 | middle of the table's mesh Flasherbase6 |
| `flasher.8r.emitter.1` | 0.108 | 0.048 | socket on page under-e |
| `flasher.8r.emitter.2` | 0.236 | 0.022 | socket on page under-e |
| `flasher.8r.emitter.3` | 0.315 | 0.007 | socket on page under-e |
| `servo.blinder.effect.1` | 0.619118 | 0.937835 | middle of the table's mesh BlinderP2 |
| `servo.blinder.effect.2` | 0.631618 | 0.935476 | middle of the table's mesh BlinderP1 |
| `switch.trough-1-left.sensor` | 0.493574 | 0.978799 | table object sw9 |
| `switch.trough-2.sensor` | 0.551762 | 0.96121 | table object sw10 |
| `switch.trough-3.sensor` | 0.60947 | 0.944462 | table object sw11 |
| `switch.trough-4.sensor` | 0.666303 | 0.928291 | table object sw12 |
| `switch.trough-5.sensor` | 0.723137 | 0.912314 | table object sw13 |
| `switch.trough-6.sensor` | 0.780408 | 0.895951 | table object sw14 |
| `switch.trough-7-right.sensor` | 0.870046 | 0.870686 | table object sw15 |
| `switch.shooter-lane.sensor` | 0.943809 | 0.880525 | table object sw16 |
| `switch.left-3-bank-bottom.sensor` | 0.05845 | 0.588283 | table object sw25 |
| `switch.left-3-bank-top.sensor` | 0.076045 | 0.536248 | table object sw27 |
| `switch.mirror-up.sensor` | 0.756 | 0.238 | number on the manual's drawing |
| `switch.right-ramp-enter.sensor` | 0.709329 | 0.348281 | table object sw30 |
| `switch.mirror-down.sensor` | 0.772 | 0.253 | number on the manual's drawing |
| `switch.right-3-bank-top.sensor` | 0.843762 | 0.546748 | table object sw33 |
| `switch.right-3-bank-bottom.sensor` | 0.860569 | 0.597974 | table object sw35 |
| `switch.left-spinner.sensor` | 0.081801 | 0.256475 | table object sw39 |
| `switch.right-spinner.sensor` | 0.827731 | 0.377891 | table object sw40 |
| `switch.left-ramp-enter.sensor` | 0.231913 | 0.27682 | table object sw57 |
| `switch.left-ramp-exit.sensor` | 0.364266 | 0.110539 | table object sw58 |
| `switch.right-ramp-exit.sensor` | 0.950041 | 0.120268 | table object sw62 |

## Bulbs without a placement

- `gi.general-illumination`: the illumination bulbs on plastics and on brackets, and the sockets that wires and boards hide on the photographed undersides: no two photographs locate them. Resolution path: photographs of the plastics from above and of a bare underside.
- `flasher.2r`: the fourth bulb of flash drive 2R: the manual counts four on the playfield, and two sockets and the table's dome are located. Resolution path: a photograph of the rear right corner of an underside.
- `flasher.8r`: the fourth bulb of flash drive 8R: the manual counts four on the playfield, and three sockets are located. Resolution path: a photograph of the rear left corner of an underside.
