# Star Trek (Data East 1991) spatial audit

38 switches, 58 lamps and 29 coils, flash circuits and illumination have 167 placements: 141 are `validated`, 26 are `observed`. The three chase circuits have none. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a cleaned-up picture whose holes, slots and windows lie where two bare boards have them, with a median difference of 0.003, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.025 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured every picture on enlarged tiles with a pixel grid, one reader for each picture and one for the target openings on the five pictures of bare boards. They got the picture and a description of each part, but no table coordinate and no other reader's result. The switch, lamp and coil drawings are pages of one manual and count as one source.

Every read of a part is compared with the other pages in the playfield's frame, and a read that lies far from the others was looked at again on the picture. The four quarters of a drop-target opening stand for its four targets. On two front-end undersides the lamp boards hang below the windows of lamps 6, 23, 37 and 49, so the reads of those four windows were left out there; the retained reads keep them.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `coil-drawing` | The manual's coil and flash lamp drawing, PDF 9, printed page 28 | 67 | 0.0108 | 0.014 |
| `lamp-drawing` | The manual's Lamp Locations drawing, PDF 8, printed page 27 | 55 | 0.0109 | 0.0113 |
| `new-board-top` | Unused replacement playfield, seen from above, listing 195721 | 97 | 0.0078 | 0.0088 |
| `new-board-under` | The same unused playfield, underside, listing 195721 | 96 | 0.0088 | 0.0108 |
| `old-board-top` | Stripped old playfield, seen from above, post 9107315 | 97 | 0.0087 | 0.0106 |
| `old-board-under` | The same stripped old playfield, underside, post 9107315 | 96 | 0.0081 | 0.0093 |
| `switch-drawing` | The manual's Switch Locations drawing, PDF 6, printed page 25 | 70 | 0.0093 | 0.0114 |
| `table-playfield` | The table's own playfield picture, whose parts lie where the unused board has them | frame | - | - |
| `under-1` | Wired underside, rear end, listing 198502 | 52 | 0.0111 | 0.0119 |
| `under-1-front` | Wired underside of the same machine, front end, listing 198502 | 29 | 0.0098 | 0.0119 |
| `under-2` | Wired underside, listing 213856 | 32 | 0.0092 | 0.0098 |
| `under-3` | Wired underside of the old playfield before it was stripped, post 9096736 | 24 | 0.0103 | 0.0116 |

## Projections

- `lamp.2x.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.4x.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.6x.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.8x.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.10x.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.ice-planet-extra-ball.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-crystal-7.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-phaser-1.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-phaser-2.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-phaser-3.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-phaser-4.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-phaser-5.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-crystal-3.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-crystal-5.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-phaser-1.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-phaser-2.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-phaser-3.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-phaser-4.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-phaser-5.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.ice-planet-10-mil.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-crystal-8.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.extra-ball-arrow.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-crystal-2.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-crystal-1.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.re-lite-laser-kick.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-top-lane.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.center-top-lane.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-top-lane.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.ship-s-body.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.laser-kick.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-crystal-6.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-shields-on.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.ship-s-left-engine.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.ship-s-right-engine.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.jackpot-arrow.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lite-scanner-arrow.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-crystal-9.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-shields-on.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.shoot-again.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-and-right-turbo-bumper.p1`: the centres of the left and the right jet bumper, whose caps the two bulbs light.
- `lamp.left-and-right-turbo-bumper.p2`: the centres of the left and the right jet bumper, whose caps the two bulbs light.
- `lamp.unlimited-millions.p1`: the window in the board; the bulb stands in a socket below it.
- `lamp.playfield-crystal-4-l.p1`: the window in the board; the bulb stands in a socket below it, beside the one of lamp 62.
- `lamp.playfield-crystal-4-r.p1`: the window in the board; the bulb stands in a socket below it, beside the one of lamp 52.
- `coil.trough-eject.p1`: the upper right end of the trough's opening, into which the coil's lever kicks.
- `coil.turbo-ball-launch.p1`: the slot at the foot of the shooter lane, where the plunger strikes the ball.
- `coil.left-drop-target-reset.p1`: the middle of the opening of the bank that the coil lifts; the coil itself hangs below the board.
- `coil.transporter-ramp-raise.p1`: the square opening at the left edge of the board, under which both ramp coils, the latch and the Ramp Up switch hang on one bracket.
- `coil.transporter-ramp-lower.p1`: the square opening at the left edge of the board, under which both ramp coils, the latch and the Ramp Up switch hang on one bracket.
- `coil.right-drop-target-reset.p1`: the middle of the opening of the bank that the coil lifts; the coil itself hangs below the board.
- `flasher.flasher-circuit-09.p3`: the window that the third bulb shares with lamp 51; the first two stand behind the swinging target.
- `gi.general-illumination.p1`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p2`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p3`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p4`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p5`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p6`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p7`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p8`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p9`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p10`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p11`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p12`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p13`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p14`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p15`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p16`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p17`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p18`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p19`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p21`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p22`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p23`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p24`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p25`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p26`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p27`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `gi.general-illumination.p28`: the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables.
- `flasher.flasher-circuit-12.p3`: the two round windows in the lane under the Transporter ramp; the other two bulbs stand on the back panel.
- `flasher.flasher-circuit-12.p4`: the two round windows in the lane under the Transporter ramp; the other two bulbs stand on the back panel.
- `coil.right-vuk-eject.p1`: the ball's opening in the board; the coil and the switch hang below it.
- `motor.swinging-target-motor.p1`: the middle of the target's sweep, at the front edge of its opening; the motor hangs below it.
- `coil.left-turbo-bumper.p1`: the jet bumper's centre.
- `coil.center-turbo-bumper.p1`: the jet bumper's centre.
- `coil.right-turbo-bumper.p1`: the jet bumper's centre.
- `coil.left-slingshot.p1`: the opening of the kicker arm in the board.
- `coil.right-slingshot.p1`: the opening of the kicker arm in the board.
- `flasher.circuit-1b.p1`: the windows of the ship's two engines, which the first two bulbs share with lamps 41 and 42, and the two sockets on the lamp board below the ship's body.
- `flasher.circuit-1b.p2`: the windows of the ship's two engines, which the first two bulbs share with lamps 41 and 42, and the two sockets on the lamp board below the ship's body.
- `flasher.circuit-1b.p3`: the windows of the ship's two engines, which the first two bulbs share with lamps 41 and 42, and the two sockets on the lamp board below the ship's body.
- `flasher.circuit-1b.p4`: the windows of the ship's two engines, which the first two bulbs share with lamps 41 and 42, and the two sockets on the lamp board below the ship's body.
- `flasher.circuit-3b.p1`: the holes of the two bulbs under the right ramp.
- `flasher.circuit-3b.p2`: the holes of the two bulbs under the right ramp.
- `flasher.circuit-4b.p1`: the holes of the two bulbs under the right ramp.
- `flasher.circuit-4b.p2`: the holes of the two bulbs under the right ramp.
- `flasher.circuit-7b.p1`: the window that the bulb shares with lamp 6.
- `flasher.circuit-8b.p1`: the window that the bulb shares with lamp 23.
- `solenoid.right-flipper.p1`: the flipper's pivot.
- `solenoid.left-flipper.p1`: the flipper's pivot.
- `switch.left-trough.p1`: the body of the switch under the board, on the trough's plate.
- `switch.center-trough.p1`: the body of the switch under the board, on the trough's plate.
- `switch.right-trough.p1`: the body of the switch under the board, on its own bracket beside the trough.
- `switch.shooter-lane.p1`: the slot at the foot of the shooter lane, in which the switch's wire stands.
- `switch.left-outlane.p1`: the slot in the board in which the rollover's wire stands.
- `switch.left-return-lane.p1`: the slot in the board in which the rollover's wire stands.
- `switch.left-slingshot.p1`: the two openings in the board behind the rubber, through which the contacts' blades reach up.
- `switch.left-slingshot.p2`: the two openings in the board behind the rubber, through which the contacts' blades reach up.
- `switch.left-bottom-drop-target.p1`: the table's drop target, over the target's quarter of the bank's opening in the board.
- `switch.left-drop-target-2.p1`: the table's drop target, over the target's quarter of the bank's opening in the board.
- `switch.left-drop-target-3.p1`: the table's drop target, over the target's quarter of the bank's opening in the board.
- `switch.left-top-drop-target.p1`: the table's drop target, over the target's quarter of the bank's opening in the board.
- `switch.left-stand-up-target.p1`: the rounded foot of the centre opening, through which the standup target reaches up.
- `switch.moving-target.p1`: the middle of the target's sweep, at the front edge of its opening.
- `switch.right-stand-up-target.p1`: the rounded foot of the centre opening, through which the standup target reaches up.
- `switch.lower-left-hole.p1`: the ball's opening in the board; the switch sits on the chute below it.
- `switch.upper-left-hole-top.p1`: the ball's opening in the board; the switch sits on the chute below it.
- `switch.moving-target-hole.p1`: the ball's opening in the board; the switch sits on the chute below it.
- `switch.left-turbo-bumper.p1`: the jet bumper's centre.
- `switch.center-turbo-bumper.p1`: the jet bumper's centre.
- `switch.right-turbo-bumper.p1`: the jet bumper's centre.
- `switch.transporter-ramp-up-limit.p1`: the square opening at the left edge of the board, under which both ramp coils, the latch and the Ramp Up switch hang on one bracket.
- `switch.right-vuk.p1`: the ball's opening in the board; the coil and the switch hang below it.
- `switch.left-top-lane.p1`: the slot in the board in which the rollover's wire stands.
- `switch.center-top-lane.p1`: the slot in the board in which the rollover's wire stands.
- `switch.right-top-lane.p1`: the slot in the board in which the rollover's wire stands.
- `switch.right-top-drop-target.p1`: the table's drop target, over the target's quarter of the bank's opening in the board.
- `switch.right-drop-target-2.p1`: the table's drop target, over the target's quarter of the bank's opening in the board.
- `switch.right-drop-target-3.p1`: the table's drop target, over the target's quarter of the bank's opening in the board.
- `switch.right-bottom-drop-target.p1`: the table's drop target, over the target's quarter of the bank's opening in the board.
- `switch.top-right-rollover.p1`: the slot in the board in which the rollover's wire stands.
- `switch.right-outlane.p1`: the slot in the board in which the rollover's wire stands.
- `switch.right-return-lane.p1`: the slot in the board in which the rollover's wire stands.
- `switch.right-slingshot.p1`: the two openings in the board behind the rubber, through which the contacts' blades reach up.
- `switch.right-slingshot.p2`: the two openings in the board behind the rubber, through which the contacts' blades reach up.

## Extrapolated placements

- `lamp.shoot-again.p1`: extrapolated from photographs of two boards that agree within 0.0015 (new-board-top: 0.0314 beyond its controls, 14 controls held out over 0.0874, worst error 0.0067; old-board-top: 0.0314 beyond its controls, 14 controls held out over 0.0874, worst error 0.0071).
- `coil.trough-eject.p1`: extrapolated from photographs of two boards that agree within 0.0007 (new-board-top: 0.0988 beyond its controls, 21 controls held out over 0.2162, worst error 0.0076; old-board-top: 0.0988 beyond its controls, 21 controls held out over 0.2162, worst error 0.0065).
- `coil.turbo-ball-launch.p1`: extrapolated from photographs of two boards that agree within 0.003 (new-board-top: 0.1447 beyond its controls, 24 controls held out over 0.3239, worst error 0.0069; old-board-top: 0.1466 beyond its controls, 24 controls held out over 0.3239, worst error 0.0062).
- `coil.transporter-ramp-raise.p1`: extrapolated from photographs of two boards that agree within 0.0025 (new-board-top: 0.0047 beyond its controls, 2 controls held out over 0.0273, worst error 0.0037; old-board-top: 0.0068 beyond its controls, 2 controls held out over 0.0273, worst error 0.0048).
- `coil.transporter-ramp-lower.p1`: extrapolated from photographs of two boards that agree within 0.0025 (new-board-top: 0.0047 beyond its controls, 2 controls held out over 0.0273, worst error 0.0037; old-board-top: 0.0068 beyond its controls, 2 controls held out over 0.0273, worst error 0.0048).
- `gi.general-illumination.p4`: extrapolated from photographs of two boards that agree within 0.0004 (new-board-top: 0.0007 beyond its controls, 2 controls held out over 0.0587, worst error 0.0044; old-board-top: 0.0007 beyond its controls, 2 controls held out over 0.0587, worst error 0.0047).
- `gi.general-illumination.p6`: extrapolated from photographs of two boards that agree within 0.001 (new-board-top: 0.0006 beyond its controls, 2 controls held out over 0.0056, worst error 0.0018; old-board-top: 0.0016 beyond its controls, 2 controls held out over 0.0056, worst error 0.0022).
- `gi.general-illumination.p8`: extrapolated from photographs of two boards that agree within 0.0019 (new-board-top: 0.0011 beyond its controls, 2 controls held out over 0.0627, worst error 0.0088; old-board-top: 0.0011 beyond its controls, 2 controls held out over 0.0627, worst error 0.0105).
- `gi.general-illumination.p10`: extrapolated from photographs of two boards that agree within 0.0021 (new-board-top: 0.0056 beyond its controls, 5 controls held out over 0.0183, worst error 0.0047; old-board-top: 0.0056 beyond its controls, 5 controls held out over 0.0183, worst error 0.0059).
- `gi.general-illumination.p15`: extrapolated from photographs of two boards that agree within 0.0018 (new-board-top: 0.0714 beyond its controls, 5 controls held out over 0.1546, worst error 0.0069; old-board-top: 0.0732 beyond its controls, 5 controls held out over 0.1546, worst error 0.008).
- `gi.general-illumination.p19`: extrapolated from photographs of two boards that agree within 0.0013 (new-board-top: 0.0289 beyond its controls, 2 controls held out over 0.0814, worst error 0.0021; old-board-top: 0.0277 beyond its controls, 2 controls held out over 0.0814, worst error 0.0024).
- `solenoid.right-flipper.p1`: extrapolated from photographs of two boards that agree within 0.0009 (new-board-top: 0.0069 beyond its controls, 2 controls held out over 0.04, worst error 0.006; old-board-top: 0.0071 beyond its controls, 2 controls held out over 0.04, worst error 0.0049).
- `solenoid.left-flipper.p1`: extrapolated from photographs of two boards that agree within 0.0016 (new-board-top: 0.0032 beyond its controls, 2 controls held out over 0.0587, worst error 0.0058; old-board-top: 0.0037 beyond its controls, 2 controls held out over 0.0587, worst error 0.0048).
- `switch.center-trough.p1`: extrapolated from photographs of two boards that agree within 0.0095 (under-1-front: 0.1048 beyond its controls, 13 controls held out over 0.3622, worst error 0.0178; under-3: 0.1327 beyond its controls, 6 controls held out over 0.2896, worst error 0.0158).
- `switch.shooter-lane.p1`: extrapolated from photographs of two boards that agree within 0.003 (new-board-top: 0.1447 beyond its controls, 24 controls held out over 0.3239, worst error 0.0069; old-board-top: 0.1466 beyond its controls, 24 controls held out over 0.3239, worst error 0.0062).
- `switch.left-outlane.p1`: extrapolated from photographs of two boards that agree within 0.0026 (new-board-top: 0.0624 beyond its controls, 14 controls held out over 0.1358, worst error 0.0102; old-board-top: 0.0603 beyond its controls, 12 controls held out over 0.1228, worst error 0.0117).
- `switch.transporter-ramp-up-limit.p1`: extrapolated from photographs of two boards that agree within 0.0025 (new-board-top: 0.0047 beyond its controls, 2 controls held out over 0.0273, worst error 0.0037; old-board-top: 0.0068 beyond its controls, 2 controls held out over 0.0273, worst error 0.0048).
- `switch.right-outlane.p1`: extrapolated from photographs of two boards that agree within 0.0015 (new-board-top: 0.0355 beyond its controls, 7 controls held out over 0.0767, worst error 0.0023; old-board-top: 0.0346 beyond its controls, 6 controls held out over 0.0693, worst error 0.0027).

## Unresolved

- `switch.left-trough.p1`: the two undersides that show the switch put it 0.014 apart, but it lies outside the parts of the board that they are fitted to, and one of them has no controls to prove a fit over that distance. Resolution path: a photograph of another machine's underside, front end, square on, with the board's front corners in view.
- `switch.right-trough.p1`: the two undersides that show the switch put it 0.020 apart, but it lies outside the parts of the board that they are fitted to, and one of them has no controls to prove a fit over that distance. Resolution path: a photograph of another machine's underside, front end, square on, with the board's front corners in view.
- `switch.outhole.p1`: the place is the front left end of the trough's opening, where the drained ball comes to rest. The body of the switch was read on two undersides 0.07 apart, at 0.604, 0.967 and at 0.673, 0.939, so the switch may be mounted differently. Resolution path: a photograph of another machine's underside, front end, square on, with the board's front corners in view.
- `switch.enter-left-ramp.p1`: it is the table's gate on the ramp, and no photograph or drawing at hand measures the switch. Resolution path: photographs of the ramp's switch bracket from two sides with flat parts of the board around it in view.
- `switch.exit-center-ramp.p1`: it is the table's gate on the ramp, and no photograph or drawing at hand measures the switch. Resolution path: photographs of the ramp's switch bracket from two sides with flat parts of the board around it in view.
- `switch.enter-right-ramp.p1`: it is the table's gate on the ramp, and no photograph or drawing at hand measures the switch. Resolution path: photographs of the ramp's switch bracket from two sides with flat parts of the board around it in view.
- `switch.upper-left-hole-bottom.p1`: the place is the switch drawing's number. A photograph of the underside shows the switch on the chute in front of switch 28 but no part that fixes its place. Resolution path: an underside photograph of the rear left corner with the harness lifted.
- `coil.outhole-kicker.p1`: the place is the front left end of the trough's opening, where the drained ball comes to rest; the coil drawing prints the number near it and draws no coil. Resolution path: a photograph of another machine's underside, front end, square on, with the board's front corners in view.
- `flasher.flasher-circuit-09.p1`: the bulbs 1 and 2 stand behind the swinging target, and only the coil drawing's two numbers mark their places. Resolution path: a photograph of the opening with the crystal bank removed.
- `flasher.flasher-circuit-09.p2`: the bulbs 1 and 2 stand behind the swinging target, and only the coil drawing's two numbers mark their places. Resolution path: a photograph of the opening with the crystal bank removed.
- `flasher.flasher-circuit-12.p1`: the bulbs 1 and 2 stand on the upright back panel, and only the coil drawing's two numbers mark their places along it. Resolution path: a straight view of the back panel, and a second machine that agrees within 0.02.
- `flasher.flasher-circuit-12.p2`: the bulbs 1 and 2 stand on the upright back panel, and only the coil drawing's two numbers mark their places along it. Resolution path: a straight view of the back panel, and a second machine that agrees within 0.02.
- `coil.laser-kickback.p1`: it is the table's plunger. A photograph shows the coil above the board at the left front, but no part around it fixes its place. Resolution path: a photograph from above with the apron off.
- `coil.upper-ramp-gate-lift.p1`: it is the table's gate. Resolution path: a photograph of the gate and its coil with the plastics removed.
- `flasher.circuit-2b.p1`: the places are the table's domes, which stand on the raised ramps; the coil drawing prints the circuit's number beside them only. Resolution path: photographs of the domes from two sides on one machine. The lamp drawing draws a plain circle for the right one at 0.870, 0.399, which is 0.06 from the table's dome.
- `flasher.circuit-2b.p2`: the places are the table's domes, which stand on the raised ramps; the coil drawing prints the circuit's number beside them only. Resolution path: photographs of the domes from two sides on one machine. The lamp drawing draws a plain circle for the right one at 0.870, 0.399, which is 0.06 from the table's dome.
- `flasher.circuit-5b.p1`: the places are the table's domes, which stand on the raised ramps; the coil drawing prints the circuit's number beside them only. Resolution path: photographs of the domes from two sides on one machine.
- `flasher.circuit-5b.p2`: the places are the table's domes, which stand on the raised ramps; the coil drawing prints the circuit's number beside them only. Resolution path: photographs of the domes from two sides on one machine.
- `flasher.circuit-6b.p1`: the places are the table's domes, which stand on the raised ramps; the coil drawing prints the circuit's number beside them only. Resolution path: photographs of the domes from two sides on one machine.
- `flasher.circuit-6b.p2`: the places are the table's domes, which stand on the raised ramps; the coil drawing prints the circuit's number beside them only. Resolution path: photographs of the domes from two sides on one machine.
- `lamp.right-scoop.p1`: the lamp stands in the raised COLLECT SCANNER VALUE sign over the right scoop, and only the lamp drawing's number marks it. Resolution path: photographs of the sign from two sides on one machine.
- `lamp.backbox-5.p1`: it is the table's lamp in the raised TRANSPORTER arch; the backbox bulb of the same circuit has no playfield place. Resolution path: photographs of the arch from two sides on one machine.
- `lamp.left-ramp-red.p1`: the lens stands on the upright back panel, and only the lamp drawing's number marks its place along it. Resolution path: a straight view of the back panel, and a second machine that agrees within 0.02.
- `lamp.left-million-green.p1`: the lens stands on the upright back panel, and only the lamp drawing's number marks its place along it. Resolution path: a straight view of the back panel, and a second machine that agrees within 0.02.
- `lamp.right-million-green.p1`: the lens stands on the upright back panel, and only the lamp drawing's number marks its place along it. Resolution path: a straight view of the back panel, and a second machine that agrees within 0.02.
- `lamp.right-ramp-red.p1`: the lens stands on the upright back panel, and only the lamp drawing's number marks its place along it. Resolution path: a straight view of the back panel, and a second machine that agrees within 0.02.

## Placements that rest on one drawing alone

The nine lamps of the crystal bank take the centre of the lamp's diamond on the manual's lamp drawing, which rests on that one drawing alone. The bank is raised and sloped, so this is the place seen from straight above. The table's glow for each lamp lies within 0.022 of it, but a glow marks no bulb. The page's controls surround them, and photographs of the bank on two machines show the same nine lenses in the same rows of two, three and four; they were not measured.

| Placement | x | y |
| --- | ---: | ---: |
| `lamp.crystal-bank-1.p1` | 0.437 | 0.363 |
| `lamp.crystal-bank-2.p1` | 0.5 | 0.363 |
| `lamp.crystal-bank-3.p1` | 0.405 | 0.386 |
| `lamp.crystal-bank-4.p1` | 0.47 | 0.386 |
| `lamp.crystal-bank-5.p1` | 0.535 | 0.385 |
| `lamp.crystal-bank-6.p1` | 0.379 | 0.409 |
| `lamp.crystal-bank-7.p1` | 0.442 | 0.409 |
| `lamp.crystal-bank-8.p1` | 0.505 | 0.409 |
| `lamp.crystal-bank-9.p1` | 0.568 | 0.409 |

## Withdrawn

- `gi.general-illumination.p20` (0.09845, 0.060381): The table draws a bulb there. It is a large round hole without a socket on every underside at hand, and leads pass through it.

## What keeps the record partial

- `lamp.ramp-chase-phase-1`, `lamp.ramp-chase-phase-2`, `lamp.ramp-chase-phase-3`: Three circuits light every third bulb of two tubes that are strapped along the ramps. One owner who repaired them counts 12 bulbs in each tube; no second source confirms the count. The bulbs hang on loose wires inside the tubes, and no source gives a place for them. Resolution path: Photographs of an original pair of tubes on the ramps with each circuit lit in turn, on two machines. They also settle the count.
- `lamp.right-scoop`, `lamp.backbox-5`, `lamp.left-ramp-red`, `lamp.left-million-green`, `lamp.right-million-green`, `lamp.right-ramp-red`, `coil.outhole-kicker`, `flasher.flasher-circuit-09`, `flasher.flasher-circuit-12`, `coil.laser-kickback`, `coil.upper-ramp-gate-lift`, `flasher.circuit-2b`, `flasher.circuit-5b`, `flasher.circuit-6b`, `switch.outhole`, `switch.left-trough`, `switch.right-trough`, `switch.enter-left-ramp`, `switch.exit-center-ramp`, `switch.enter-right-ramp`, `switch.upper-left-hole-bottom`: Their placements, or some of them, are observed only; the list of unresolved placements gives the reason for each. Resolution path: As named there for each placement.

## Flasher bulb accounting

The backbox counts are physical lamps on the same circuit. They are exempt from playfield coordinates. Rear-panel bulbs over the playfield count as playfield placements.

| Public output | Total bulbs | Backbox | Playfield located | Playfield pending |
| --- | --- | --- | --- | --- |
| 9 | 4 | 1 | 3 | 0 |
| 12 | 4 | 0 | 4 | 0 |
| 25 | 4 | 0 | 4 | 0 |
| 26 | 4 | 2 | 2 | 0 |
| 27 | 4 | 2 | 2 | 0 |
| 28 | 4 | 2 | 2 | 0 |
| 29 | 4 | 2 | 2 | 0 |
| 30 | 4 | 2 | 2 | 0 |
| 31 | 4 | 3 | 1 | 0 |
| 32 | 4 | 3 | 1 | 0 |
