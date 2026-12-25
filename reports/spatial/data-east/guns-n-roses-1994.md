# Guns N' Roses (Data East 1994) spatial audit

31 switches, 55 lamps and 26 coils have one placement each, except `device.flasher-1` with 2 and `device.flasher-2` with 2 and `device.flasher-4` with 2 and `device.flasher-7` with 2 and `device.flasher-8` with 2 and `device.gi-relay` with 23 and `switch.left-slingshot` with 2 and `switch.right-slingshot` with 2 and `switch.top-slingshot` with 2, 164 in all, and every one is `validated` except `device.gi-relay.emitter-24`, `device.gi-relay.emitter-25`, `device.gi-relay.emitter-26`, `device.gi-relay.emitter-27`, `switch.g-ramp-made.sensor-1`, `device.trough-eject.effect-1`, `device.flasher-1.emitter-2`, `device.flasher-1.emitter-3`, `device.flasher-3.emitter-2`, which are `observed`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a photograph of a bare board, another board than the retained scan's, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.025 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured every picture on enlarged tiles with a pixel grid. They got the picture and a description of each part, but no table coordinate and no other reader's result. The table's picture, the two bare boards of the topic and the flat parts of the undersides were read once. The drop targets' slots, the windows whose edges the printing covers, the Laser Kick's recess and the coil drawing were read twice, and the seed holds the mean of the two reads.

Every read of a part is compared with the other pages in the playfield's frame. A read that lies far from the others was looked at again on the picture. On the undersides the bumpers, drop targets and flippers show their assemblies below the wood, not the part on the board, so those reads were left out; the retained reads keep them. The scan was read at half size, and the old board of the topic turned by 90 degrees; both are converted here.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-old` | The old playfield beside it, stripped, post 9176764 | 118 | 0.0096 | 0.0106 |
| `board-replacement` | Bare replacement playfield, post 9176764 | 136 | 0.0069 | 0.0081 |
| `board-scan` | Scan at 300 dpi of a bare, worn playfield | 145 | 0.0118 | 0.0129 |
| `coil-drawing` | The manual's Flash Lamp and Coil Locations drawing, PDF 40, printed page 36 | 64 | 0.0057 | 0.0062 |
| `table-playfield` | The table's own playfield picture, a photograph of a bare board | frame | - | - |
| `under-1` | Wired underside, whole, listing 178703 | 70 | 0.0109 | 0.0111 |
| `under-2` | Wired underside, listing 175723 | 48 | 0.0118 | 0.0123 |
| `under-3` | Wired underside, whole, listing 178290 | 35 | 0.0113 | 0.0128 |

## Projections

- `lamp.lamp-1.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-2.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-3.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-4.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-5.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-6.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-7.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-8.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-10.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-11.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-12.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-13.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-14.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-15.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-16.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-17.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-18.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-19.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-20.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-21.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-22.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-23.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-24.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-25.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-26.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-27.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-28.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-29.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-30.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-31.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-32.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-33.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-34.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-37.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-38.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-39.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-41.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-42.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-43.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-44.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-45.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-46.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-47.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-48.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-49.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-50.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-51.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-52.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-53.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-56.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-57.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-58.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-59.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-60.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lamp-61.emitter-1`: the window in the board; the bulb stands in a socket below it.
- `device.auto-fire-plunger.effect-1`: the slot at the foot of the shooter lane, where the plunger strikes the ball.
- `device.upper-left-vuk-kicker.effect-1`: the ball's hole in the board; the coil and the switch hang below it.
- `device.upper-right-vuk-kicker.effect-1`: the ball's hole in the board; the coil and the switch hang below it.
- `device.scoop-kicker.effect-1`: the ball's hole in the board; the coil and the switch hang below it.
- `device.trap-door.effect-1`: the trap door's hole, through which the ball falls from the G ramp.
- `device.reset-right-drop-targets.effect-1`: the middle of the bank that the coil lifts; the coil itself hangs below the board.
- `device.gi-relay.emitter-1`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-2`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-3`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-4`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-5`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-6`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-7`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-8`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-9`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-10`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-11`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-12`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-13`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-14`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-15`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-16`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-17`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-18`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-19`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-20`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-21`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-22`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.gi-relay.emitter-23`: the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: the undersides at hand do not show what stands in ten further holes.
- `device.reset-left-drop-targets.effect-1`: the middle of the bank that the coil lifts; the coil itself hangs below the board.
- `device.kickback.effect-1`: the body of the Laser Kick's coil, which stands above the board in the routed recess below the left outlane and strikes the ball there; a stripped board still carries it.
- `coil.address-17.effect-1`: the jet bumper's centre.
- `coil.address-18.effect-1`: the jet bumper's centre.
- `coil.address-19.effect-1`: the jet bumper's centre.
- `coil.address-20.effect-1`: the slot of the kicker arm in the board.
- `coil.address-21.effect-1`: the slot of the kicker arm in the board.
- `coil.address-22.effect-1`: the slot of the kicker arm in the board.
- `device.flasher-1.emitter-1`: the holes of the two playfield lamps at the rear corners, and the domes of the two lamps on the back panel.
- `device.flasher-1.emitter-4`: the holes of the two playfield lamps at the rear corners, and the domes of the two lamps on the back panel.
- `device.flasher-2.emitter-1`: the holes of the two domes on the right side of the playfield.
- `device.flasher-2.emitter-2`: the holes of the two domes on the right side of the playfield.
- `device.flasher-3.emitter-1`: the two holes on the left side of the playfield.
- `device.flasher-4.emitter-1`: the window behind the bumpers and the skull's window in front of the DUFF targets.
- `device.flasher-4.emitter-2`: the window behind the bumpers and the skull's window in front of the DUFF targets.
- `device.flasher-5.emitter-1`: the window in front of the R ramp, which the bank shares with lamp 34.
- `device.flasher-6.emitter-1`: the window in front of the G ramp, which the bank shares with lamp 39.
- `device.flasher-7.emitter-1`: the two white windows under the R ramp.
- `device.flasher-7.emitter-2`: the two white windows under the R ramp.
- `device.flasher-8.emitter-1`: the two yellow windows under the G ramp.
- `device.flasher-8.emitter-2`: the two yellow windows under the G ramp.
- `device.left-magnet.effect-1`: the round window in the board above the magnet's core.
- `device.middle-magnet.effect-1`: the round window in the board above the magnet's core.
- `device.right-magnet.effect-1`: the round window in the board above the magnet's core.
- `switch.shooter-lane-ball-in-plunger-lane.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.standup-target-d-duff.sensor-1`: the slot in the board through which the standup target's bracket reaches up.
- `switch.standup-target-u-duff.sensor-1`: the slot in the board through which the standup target's bracket reaches up.
- `switch.standup-target-f-duff.sensor-1`: the slot in the board through which the standup target's bracket reaches up.
- `switch.standup-target-f-duff.20.sensor-1`: the slot in the board through which the standup target's bracket reaches up.
- `switch.j-top-lane-jam.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.a-top-lane-jam.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.m-top-lane-jam.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.left-shooter-lane.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.top-bumper.sensor-1`: the jet bumper's centre.
- `switch.middle-bumper.sensor-1`: the jet bumper's centre.
- `switch.bottom-bumper.sensor-1`: the jet bumper's centre.
- `switch.right-slingshot.sensor-1`: the two openings in the board through which the leaf contacts behind the rubber are wired.
- `switch.right-slingshot.sensor-2`: the two openings in the board through which the leaf contacts behind the rubber are wired.
- `switch.left-slingshot.sensor-1`: the two openings in the board through which the leaf contacts behind the rubber are wired.
- `switch.left-slingshot.sensor-2`: the two openings in the board through which the leaf contacts behind the rubber are wired.
- `switch.top-slingshot.sensor-1`: the two openings in the board through which the leaf contacts behind the rubber are wired.
- `switch.top-slingshot.sensor-2`: the two openings in the board through which the leaf contacts behind the rubber are wired.
- `switch.left-drop-target-bottom.sensor-1`: the table's drop target, over the target's third of the bank's opening in the board.
- `switch.left-drop-target-middle.sensor-1`: the table's drop target, over the target's third of the bank's opening in the board.
- `switch.right-drop-target-middle.sensor-1`: the table's drop target, over the target's third of the bank's opening in the board.
- `switch.right-drop-target-bottom.sensor-1`: the table's drop target, over the target's third of the bank's opening in the board.
- `switch.upper-left-vuk.sensor-1`: the ball's hole in the board; the coil and the switch hang below it.
- `switch.center-scoop.sensor-1`: the ball's hole in the board; the coil and the switch hang below it.
- `switch.upper-right-vuk.sensor-1`: the ball's hole in the board; the coil and the switch hang below it.
- `switch.inner-orbit-bottom.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.left-inlane-return.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.left-outlane.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.right-outlane.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.right-inlane-return.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.right-drop-target-top.sensor-1`: the table's drop target, over the target's third of the bank's opening in the board.
- `switch.right-orbit-top.sensor-1`: the slot in the board in which the rollover's wire stands.
- `switch.left-drop-target-top.sensor-1`: the table's drop target, over the target's third of the bank's opening in the board.
- `switch.left-orbit-top.sensor-1`: the slot in the board in which the rollover's wire stands.

## Extrapolated placements

- `device.auto-fire-plunger.effect-1`: extrapolated from photographs of two boards that agree within 0.0039 (board-scan: 0.0761 beyond its controls, 2 controls held out over 0.1712, worst error 0.0039; board-replacement: 0.0784 beyond its controls, 2 controls held out over 0.1712, worst error 0.0059).
- `device.gi-relay.emitter-10`: extrapolated from photographs of two boards that agree within 0.0014 (board-scan: 0.0076 beyond its controls, 2 controls held out over 0.0715, worst error 0.0047; board-replacement: 0.0076 beyond its controls, 2 controls held out over 0.0715, worst error 0.0081).
- `device.gi-relay.emitter-12`: extrapolated from photographs of two boards that agree within 0.001 (board-scan: 0.0105 beyond its controls, 2 controls held out over 0.0422, worst error 0.0129; board-replacement: 0.013 beyond its controls, 2 controls held out over 0.0362, worst error 0.0031).
- `device.flasher-1.emitter-1`: extrapolated from photographs of two boards that agree within 0.0029 (board-scan: 0.0045 beyond its controls, 2 controls held out over 0.0304, worst error 0.0027; board-replacement: 0.0157 beyond its controls, 2 controls held out over 0.1015, worst error 0.0048).
- `device.flasher-1.emitter-4`: extrapolated from photographs of two boards that agree within 0.0043 (board-scan: 0.03 beyond its controls, 3 controls held out over 0.0638, worst error 0.0024; board-replacement: 0.0687 beyond its controls, 3 controls held out over 0.1535, worst error 0.0047).
- `switch.shooter-lane-ball-in-plunger-lane.sensor-1`: extrapolated from photographs of two boards that agree within 0.0039 (board-scan: 0.0761 beyond its controls, 2 controls held out over 0.1712, worst error 0.0039; board-replacement: 0.0784 beyond its controls, 2 controls held out over 0.1712, worst error 0.0059).
- `switch.left-shooter-lane.sensor-1`: extrapolated from photographs of two boards that agree within 0.0047 (board-scan: 0.0441 beyond its controls, 8 controls held out over 0.0948, worst error 0.006; board-replacement: 0.0484 beyond its controls, 12 controls held out over 0.1011, worst error 0.0029).

## Unresolved

- `device.gi-relay.emitter-24`: the spotlight can be turned by hand, and it was measured on one machine only; on a second one the lamps stand elsewhere, one of them 0.12 away. Under the test the place moves by up to 0.014. Resolution path: photographs of the spotlights from two sides on further machines.
- `device.gi-relay.emitter-25`: the spotlight can be turned by hand, and it was measured on one machine only; on a second one the lamps stand elsewhere, one of them 0.12 away. Under the test the place moves by up to 0.011. Resolution path: photographs of the spotlights from two sides on further machines.
- `device.gi-relay.emitter-26`: the spotlight can be turned by hand, and it was measured on one machine only; on a second one the lamps stand elsewhere, one of them 0.12 away. Under the test the place moves by up to 0.023. Resolution path: photographs of the spotlights from two sides on further machines.
- `device.gi-relay.emitter-27`: the spotlight can be turned by hand, and it was measured on one machine only; on a second one the lamps stand elsewhere, one of them 0.12 away. Under the test the place moves by up to 0.015. Resolution path: photographs of the spotlights from two sides on further machines.
- `switch.g-ramp-made.sensor-1`: it lies outside the parts of the board that the photographs' cameras are fitted to, so its place is not checked there; under the test it moves by up to 0.015. Resolution path: photographs from two sides with a flat part of the board to the left of the ramp's exit in view.
- `device.trough-eject.effect-1`: the drawing's arrow ends inside the trough's outline and draws no coil. Resolution path: a photograph of the trough with the apron off, or of the underside with the strap in front of the trough removed.
- `device.flasher-1.emitter-2`: 4 machines put the dome between 0.223 and 0.241 across, read by one person only, and the manual's coil drawing ends its arrow at another place. Resolution path: a straight view of the back panel of one machine, and a second machine that agrees within 0.02.
- `device.flasher-1.emitter-3`: 6 machines put the dome between 0.91 and 0.938 across, read by one person only, and the manual's coil drawing ends its arrow at another place. Resolution path: a straight view of the back panel of one machine, and a second machine that agrees within 0.02.
- `device.flasher-3.emitter-2`: the drawing's upper arrow for bank 3R merges with the rails beside this hole, and an underside shows a socket in it whose wires cannot be told apart, so nothing yet names the bank for it. Resolution path: a photograph of the underside that shows the wires at this socket, black and orange for bank 3R.

## Raised parts

21 photographs of assembled machines locate what stands above the board. The camera of each is fitted to flat parts at their register positions, and a part stands where the lines of sight of two or more photographs of one machine meet.

Two independent readers measured every raised part on enlarged tiles with a pixel grid, each without the other's result and without any table coordinate. The first reader's reads are in reads, the second's in second_reads. The controls are reads of one reader. The two domes on the back panel (back-dome-left and back-dome-right) were read once, by the curator, and their places stay observed.

| Photograph | Machine | Controls | Largest offset, pixels |
| --- | --- | ---: | ---: |
| `FA` pinside_market_175723_10_b0886718d365.jpg | machine of listing 175723 | 29 | 8.8 |
| `FB` pinside_market_175723_11_d0532e5af3b1.jpg | machine of listing 175723 | 23 | 8.2 |
| `FD` pinside_market_192853_14_95ba51fdf568.jpg | machine of listing 192853 | 43 | 7.2 |
| `FF` pinside_market_194506_7_dbba966f6c5f.jpg | machine of listing 194506 | 40 | 7.8 |
| `GD` pinside_market_192853_9_2fddde00004c.jpg | machine of listing 192853 | 21 | 9.5 |
| `HB` pinside_market_211913_3_8285d169f96f.jpg | machine of listing 211913 | 38 | 7.6 |
| `HC` pinside_market_175723_9_2d8329abd41c.jpg | machine of listing 175723 | 32 | 9.3 |
| `HD` pinside_market_175723_6_896f740c78a4.jpg | machine of listing 175723 | 28 | 9.5 |
| `HE` pinside_market_192853_3_5a6af5d279ef.jpg | machine of listing 192853 | 41 | 6.2 |
| `RA` pinside_market_175723_7_3f3586a52e1a.jpg | machine of listing 175723 | 15 | 7.7 |
| `RB` pinside_market_178703_8_2980bef25b03.jpg | machine of listing 178703 | 18 | 8.2 |
| `RC` pinside_market_192853_7_2748708404c4.jpg | machine of listing 192853 | 28 | 7.7 |
| `RD` pinside_market_211913_2_4dd27223e274.jpg | machine of listing 211913 | 21 | 9.3 |
| `RE` pinside_market_194506_10_eb0d1de27ec1.jpg | machine of listing 194506 | 27 | 8.4 |
| `XA` pinside_market_178290_8_04735b1de4eb.jpg | machine of listing 178290 | 34 | 9.9 |
| `XC` pinside_market_175723_8_7c229e4d9c90.jpg | machine of listing 175723 | 20 | 7.3 |
| `XE` pinside_market_192853_8_fda45a4751cf.jpg | machine of listing 192853 | 42 | 9.2 |
| `XF` pinside_market_192853_12_12155f93c977.jpg | machine of listing 192853 | 45 | 6.8 |
| `XG` pinside_market_179066_1_0e6da8fcc1c4.jpg | machine of listing 179066 | 39 | 8.2 |
| `XH` pinside_market_175723_5_aaeaafc4a634.jpg | machine of listing 175723 | 43 | 9.0 |
| `XK` pinside_market_192853_6_07e73497d4b7.jpg | machine of listing 192853 | 42 | 8.6 |

The test tries every lens, with and without distortion, that a photograph's controls allow, and moves all reads of a part at once by the readers' largest difference, at least one pixel, in the directions that hurt most. A place counts when it moves by no more than 0.025. The column of mixed readers takes either reader's own read on each photograph; it decides nothing.

The focal lengths tried, in lengths of each photograph's long side: `FA` 0.628 to 0.826; `FB` 0.699 to 0.949; `FD` 0.777 to 0.898; `FF` 0.684 to 0.76; `GD` 0.672 to 0.747; `HB` 0.768 to 0.995; `HC` 0.743 to 0.797; `HD` 0.804 to 0.946; `HE` 0.729 to 0.805; `RA` 0.704 to 0.777; `RB` 0.5 to 0.593; `RC` 0.73 to 0.773; `RD` 0.704 to 0.811; `RE` 0.728 to 0.8; `XA` 0.673 to 0.814; `XC` 0.665 to 0.707; `XE` 0.744 to 0.844; `XF` 0.726 to 0.78; `XG` 0.734 to 0.855; `XH` 0.725 to 0.785; `XK` 0.754 to 0.836. A range ends where the residual of the controls has grown by 10 %, but for the short end of `RB`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0.

| Part | x | y | Height | Photographs | Table object or hole, offset | Read error, pixels | Moves by at most | Readers mixed |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| `g-lamp-left` | 0.356 | 0.319 | 99 | 3 | - | 2.0 | 0.004 | 0.003 |
| `g-lamp-left-m2` | 0.363 | 0.313 | 104 | 2 | - | 2.2 | 0.007 | 0.004 |
| `g-lamp-left-m3` | 0.372 | 0.319 | 116 | 3 | - | 2.0 | 0.009 | 0.007 |
| `g-lamp-right` | 0.402 | 0.315 | 104 | 3 | - | 2.0 | 0.005 | 0.003 |
| `g-lamp-right-m2` | 0.399 | 0.309 | 103 | 2 | - | 1.0 | 0.005 | 0.003 |
| `g-lamp-right-m3` | 0.417 | 0.311 | 112 | 3 | - | 3.0 | 0.011 | 0.007 |
| `mystery-lamp` | 0.536 | 0.436 | 83 | 4 | `l54`, 0.009 | 3.2 | 0.017 | 0.015 |
| `mystery-lamp-m2` | 0.538 | 0.439 | 88 | 2 | `l54`, 0.008 | 3.2 | 0.013 | 0.011 |
| `r-lamp` | 0.656 | 0.423 | 105 | 4 | - | 1.4 | 0.003 | 0.002 |
| `r-lamp-m2` | 0.65 | 0.425 | 106 | 2 | - | 2.0 | 0.005 | 0.004 |
| `r-lamp-m3` | 0.665 | 0.441 | 128 | 2 | - | 3.0 | 0.007 | 0.005 |
| `r-lamp-m4` | 0.657 | 0.432 | 116 | 2 | - | 3.0 | 0.009 | 0.006 |
| `ramp-g-enter` | 0.382 | 0.294 | 102 | 2 | - | 3.2 | 0.024 | 0.017 |
| `ramp-r-enter` | 0.668 | 0.399 | 61 | 2 | - | 2.0 | 0.013 | 0.006 |
| `ramp-r-enter-m2` | 0.67 | 0.399 | 62 | 2 | - | 9.2 | 0.02 | 0.009 |
| `ramp-r-exit` | 0.824 | 0.337 | 137 | 4 | - | 1.0 | 0.005 | 0.004 |
| `ramp-r-exit-m2` | 0.826 | 0.36 | 175 | 3 | - | 1.0 | 0.009 | 0.007 |
| `ramp-r-exit-m3` | 0.828 | 0.334 | 136 | 2 | - | 1.0 | 0.008 | 0.007 |
| `side-dome` | 0.948 | 0.38 | 94 | 3 | `g2`, 0.01 | 6.3 | 0.018 | 0.013 |
| `side-dome-m2` | 0.948 | 0.389 | 106 | 2 | - | 3.6 | 0.02 | 0.016 |

The parts whose names end in `-m2` to `-m4` are the same parts on other machines. They are compared and decide nothing. `side-dome` is the dome of flash bank 2R over hole `g2`; its known place extends the ground that the cameras are checked on to the right side.

| Part | On another machine | Apart |
| --- | --- | ---: |
| `g-lamp-left` | `g-lamp-left-m2` | 0.009 |
| `g-lamp-left` | `g-lamp-left-m3` | 0.016 |
| `g-lamp-right` | `g-lamp-right-m2` | 0.007 |
| `g-lamp-right` | `g-lamp-right-m3` | 0.016 |
| `r-lamp` | `r-lamp-m2` | 0.006 |
| `r-lamp` | `r-lamp-m3` | 0.02 |
| `r-lamp` | `r-lamp-m4` | 0.009 |
| `mystery-lamp` | `mystery-lamp-m2` | 0.004 |
| `ramp-r-enter` | `ramp-r-enter-m2` | 0.002 |
| `ramp-r-exit` | `ramp-r-exit-m2` | 0.023 |
| `ramp-r-exit` | `ramp-r-exit-m3` | 0.005 |

Some parts lie outside the flat parts that the cameras are fitted to. No placement is validated by these figures. The apron's lamps and those at the shooter lanes keep the table's places, which the callout check confirms; the comparison shows how far the photographs put them from there.

| Part | x | y | Height | Read error, pixels | Moves by at most | Readers mixed | Table object, offset |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `apron-lamp-magnets` | 0.256 | 0.928 | 90 | 2.0 | 0.012 | 0.011 | `l36`, 0.024 |
| `apron-lamp-magnets-m2` | 0.258 | 0.929 | 113 | 3.2 | 0.018 | 0.015 | `l36`, 0.025 |
| `apron-lamp-shoot` | 0.257 | 0.905 | 92 | 2.2 | 0.012 | 0.011 | `l9`, 0.02 |
| `apron-lamp-shoot-m2` | 0.262 | 0.907 | 115 | 3.0 | 0.016 | 0.013 | `l9`, 0.025 |
| `lane-lamp-left` | 0.054 | 0.933 | 93 | 6.7 | 0.033 | 0.025 | `l55`, 0.018 |
| `lane-lamp-right` | 0.953 | 0.934 | 101 | 1.0 | 0.006 | 0.006 | `l62`, 0.017 |
| `ramp-g-exit` | 0.08 | 0.175 | 194 | 2.0 | 0.015 | 0.012 | - |
| `spot-left-front` | 0.314 | 0.122 | 216 | 3.2 | 0.011 | 0.006 | - |
| `spot-left-rear` | 0.314 | 0.086 | 222 | 3.6 | 0.014 | 0.01 | - |
| `spot-right-front` | 0.748 | 0.076 | 180 | 2.2 | 0.015 | 0.011 | - |
| `spot-right-rear` | 0.761 | 0.052 | 201 | 4.5 | 0.023 | 0.014 | - |

Bank 1R's two domes on the back panel were read once on each photograph. A line of sight meets the panel, which stands on the playfield's rear edge, at the place given here; the record takes the median.

| Dome | Published | On each photograph | Spread |
| --- | ---: | --- | ---: |
| left | 0.231 | `GD` 0.231, `RA` 0.241, `RE` 0.231, `XG` 0.223 | 0.018 |
| right | 0.92 | `GD` 0.91, `RA` 0.918, `RB` 0.938, `RD` 0.922, `RE` 0.915, `XA` 0.931 | 0.028 |

Reads that were not used:

- G-ramp entrance switch on listings 192853 and 211913 together: one photograph of each machine; the lines of sight miss each other by 14.4 pixels, just more than the limit, and their best meeting lies 0.014 from the published place.
- G-ramp exit switch on listing 178703: its two photographs miss each other by 20 pixels; their best meeting lies 0.009 from the published place.
- Mystery lamp 54 on listing 194506: its lamp stands 0.03 in front of and beside the other two machines' lamps, on a bracket that bends; the two that agree confirm the table's light.
- ball trough on listings 175723 and 194506: the undersides show the switches on the trough, but the trough hangs far below the board and the two views put the switches 0.04 to 0.10 apart.
- spotlights on listing 175723: the front left one stands at 0.43 across there, 0.12 from its place on listing 192853, and the reads of the two right ones miss each other by up to 19 pixels.
- the dome over hole g2 on listing 194506: the two readers differ by 14 pixels there, because black wires hide most of it.

## The manual's drawings

The callouts of three drawings (PDF 37, 39 and 40) were read without table data and compared with 113 placements; 101 lie within 0.07 under both fits of the page. The check decides only these placements, which are table objects and which no photograph settles: `switch.snake-funnel.sensor-1`, `device.ball-release-shooter-lane.effect-1`, `lamp.lamp-9.emitter-1`, `lamp.lamp-36.emitter-1`, `lamp.lamp-55.emitter-1`, `lamp.lamp-62.emitter-1`. All other placements rest on the evidence above, and an arrow that ends beside its part takes nothing from them. The placements that the callouts miss:

- `device.auto-fire-plunger.effect-1`: callout 3L, 0.0713 away.
- `device.scoop-kicker.effect-1`: callout 6L, 0.0775 away.
- `switch.a-top-lane-jam.sensor-1`: callout 22, 0.0936 away.
- `switch.j-top-lane-jam.sensor-1`: callout 21, 0.083 away.
- `switch.left-drop-target-bottom.sensor-1`: callout 33, 0.076 away.
- `switch.left-orbit-top.sensor-1`: callout 60, 0.2025 away.
- `switch.left-slingshot.sensor-1`: callout 29, 0.4425 away.
- `switch.m-top-lane-jam.sensor-1`: callout 23, 0.1125 away.
- `switch.right-drop-target-bottom.sensor-1`: callout 36, 0.1191 away.
- `switch.right-orbit-top.sensor-1`: callout 58, 0.1291 away.
- `switch.right-slingshot.sensor-1`: callout 28, 0.4347 away.
- `switch.standup-target-u-duff.sensor-1`: callout 18, 0.1023 away.

## What keeps the record partial

- `switch.1-left-ball-trough`, `switch.2-ball-trough`, `switch.3-ball-trough`, `switch.4-ball-trough`, `switch.5-ball-trough`, `switch.6-ball-trough`, `switch.trough-jam-shooter-lane`: The switches 9 to 15 sit on the ball trough, which hangs far below the board behind a steel strap. Two undersides show parts of the row, but no two photographs of one machine do, and those of two machines put a switch 0.04 to 0.10 apart. The table has no object for them and the drawing prints their numbers beside the trough only. Resolution path: A photograph of the trough from above with the apron off, or two photographs of one underside from different sides without the strap.
- `device.gi-relay`: 23 sockets of the illumination and four spotlights are placed. In 10 further holes of the board (a2, a4, a5, a6, b3, c3, d3, i2, j3, l3) the undersides show wires or parts, but no socket clearly enough to count it. Resolution path: A lit photograph of the playfield without its ramps, or a sharp underside with the harness lifted.
