# Phantom of the Opera (Data East 1990) spatial audit

145 placements: 125 are `validated` and 20 are `observed`. 9 used devices have no place. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a drawing over a scan of a real board that matches the bare boards of two machines, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.025 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

The windows, slots and holes were read on gridded enlargements of the table's picture and of each photograph. On the two photographs from above, most windows were placed by matching the artwork around each window, and every result was looked at on the picture. The sockets of the illumination were read as the holes in which they stand. On the wired undersides and on the drawing a window is read as the middle of its lamp socket or outline.

Every picture was then fitted to the board on its own, and all reads were compared: no control on any page lies more than 0.02 from its place. The photograph of the third machine is not used for the slingshots, which lie outside its controls.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `playfield` | The table's playfield picture | frame | - | - |
| `top-1` | Bare original playfield from above, first machine | 81 | 0.0103 | 0.0105 |
| `top-2` | Bare original playfield from above, second machine | 79 | 0.009 | 0.0097 |
| `underside-1` | Bare original playfield from below, first machine | 55 | 0.0136 | 0.014 |
| `underside-2` | Bare original playfield from below, second machine; lamp sockets of the illumination still riveted | 57 | 0.0115 | 0.0118 |
| `underside-3` | Playfield from below with its lamp boards and sockets, third machine | 44 | 0.013 | 0.0145 |
| `wired-1` | Wired playfield from below, first machine | 41 | 0.0188 | 0.0231 |
| `wired-4` | Wired playfield from below, fourth machine | 42 | 0.0161 | 0.0195 |
| `switch-drawing` | Manual, printed page 23: switch locations | 58 | 0.0119 | 0.0145 |

## Projections

- `lamp.matrix-1.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-2.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-3.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-4.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-5.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-6.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-7.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-8.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-9.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-10.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-11.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-12.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-13.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-14.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-15.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-16.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-17.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-18.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-19.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-20.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-21.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-22.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-23.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-24.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-25.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-26.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-27.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-28.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-29.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-30.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-31.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-32.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-33.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-34.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-35.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-36.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-37.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-38.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-41.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-42.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-43.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-44.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-45.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-46.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-57.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-58.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-59.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-60.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-61.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-62.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-63.placement-1`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-64.placement-1`: the window in the board; the bulb stands in a socket below it.
- `coil.driver-2.placement-1`: the window in the candelabra and the round window in front of it, with one socket below each; the third bulb of this side stands behind the back panel.
- `coil.driver-2.placement-2`: the window in the candelabra and the round window in front of it, with one socket below each; the third bulb of this side stands behind the back panel.
- `coil.driver-3.placement-1`: the Phantom's face in the middle of the board, with four sockets below it around lamp 19.
- `coil.driver-4.placement-1`: the window in the candelabra and the round window in front of it, with one socket below each.
- `coil.driver-4.placement-2`: the window in the candelabra and the round window in front of it, with one socket below each.
- `coil.driver-5.placement-1`: the Double Score window, with one socket below it beside lamp 36.
- `coil.driver-7.placement-1`: the Jackpot window and the window of the box, each with one socket below it beside the matrix lamp.
- `coil.driver-7.placement-2`: the Jackpot window and the window of the box, each with one socket below it beside the matrix lamp.
- `coil.driver-9.placement-1`: the second and the third of the four windows in the right rear corner, and the two bulbs on brackets below the organ's trap door.
- `coil.driver-9.placement-2`: the second and the third of the four windows in the right rear corner, and the two bulbs on brackets below the organ's trap door.
- `coil.driver-11.placement-1`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-2`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-3`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-4`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-5`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-6`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-7`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-8`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-10`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-11`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-12`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-13`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-14`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-15`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-16`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-17`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-18`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-19`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-20`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-11.placement-21`: the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board.
- `coil.driver-12.placement-1`: the first, third, fifth and seventh hole from the rear in the row under the left ramp.
- `coil.driver-12.placement-2`: the first, third, fifth and seventh hole from the rear in the row under the left ramp.
- `coil.driver-12.placement-3`: the first, third, fifth and seventh hole from the rear in the row under the left ramp.
- `coil.driver-12.placement-4`: the first, third, fifth and seventh hole from the rear in the row under the left ramp.
- `coil.driver-13.placement-1`: the second, fourth and sixth hole from the rear in the row under the left ramp, and the amber dome in the left rear corner.
- `coil.driver-13.placement-2`: the second, fourth and sixth hole from the rear in the row under the left ramp, and the amber dome in the left rear corner.
- `coil.driver-13.placement-3`: the second, fourth and sixth hole from the rear in the row under the left ramp, and the amber dome in the left rear corner.
- `coil.driver-15.placement-1`: the hole on the left side in which the red dome's socket stands, and the amber dome in the right rear corner.
- `coil.driver-17.placement-1`: the jet bumper's centre.
- `coil.driver-18.placement-1`: the slot of the kicker arm in the board.
- `coil.driver-19.placement-1`: the jet bumper's centre.
- `coil.driver-21.placement-1`: the slot of the kicker arm in the board.
- `coil.driver-22.placement-1`: the jet bumper's centre.
- `coil.driver-25.placement-1`: the front end of the ball trough, where the outhole kicker strikes the drained ball.
- `coil.driver-26.placement-1`: the rear end of the ball trough's slot, from which the coil lifts the ball into the shooter lane.
- `coil.driver-27.placement-1`: the ball's hole in the board; the coil hangs below it.
- `coil.driver-28.placement-1`: the ball's hole in the board; the coil hangs below it.
- `coil.driver-29.placement-1`: the ball's hole in the board; the coil hangs below it.
- `switch.matrix-10.placement-1`: the front end of the ball trough, where a drained ball rests on the outhole switch.
- `switch.matrix-11.placement-1`: the switch's body below the board, beside the ball trough.
- `switch.matrix-12.placement-1`: the switch's body below the board, beside the ball trough.
- `switch.matrix-13.placement-1`: the switch's body below the board, beside the ball trough.
- `switch.matrix-14.placement-1`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-17.placement-1`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-18.placement-1`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-19.placement-1`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-20.placement-1`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-21.placement-1`: the slot of the kicker arm in the board.
- `switch.matrix-22.placement-1`: the slot of the kicker arm in the board.
- `switch.matrix-25.placement-1`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-26.placement-1`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-27.placement-1`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-28.placement-1`: the ball's hole in the board, at which the manual's switch drawing puts this switch and switch 29; both sit on the assembly below it.
- `switch.matrix-29.placement-1`: the ball's hole in the board, at which the manual's switch drawing puts this switch and switch 28; both sit on the assembly below it.
- `switch.matrix-33.placement-1`: the middle of the front third of the slot in the board in which the bank's three targets stand.
- `switch.matrix-34.placement-1`: the middle of the middle third of the slot in the board in which the bank's three targets stand.
- `switch.matrix-35.placement-1`: the middle of the rear third of the slot in the board in which the bank's three targets stand.
- `switch.matrix-36.placement-1`: the ball's hole in the board; the switch sits on the assembly below it.
- `switch.matrix-44.placement-1`: the ball's hole in the board; the switch sits on the assembly below it.
- `switch.matrix-46.placement-1`: the jet bumper's centre.
- `switch.matrix-47.placement-1`: the jet bumper's centre.
- `switch.matrix-48.placement-1`: the jet bumper's centre.
- `switch.matrix-49.placement-1`: the middle of the rear third of the slot in the board in which the bank's three targets stand.
- `switch.matrix-50.placement-1`: the middle of the middle third of the slot in the board in which the bank's three targets stand.
- `switch.matrix-51.placement-1`: the middle of the front third of the slot in the board in which the bank's three targets stand.

## Extrapolated placements

- `coil.driver-25.placement-1`: extrapolated from photographs of two boards that agree within 0.0033 (top-1: 0.0627 beyond its controls, 9 controls held out over 0.1472, worst error 0.0082; underside-2: 0.1382 beyond its controls, 19 controls held out over 0.2896, worst error 0.018).
- `coil.driver-26.placement-1`: extrapolated from photographs of two boards that agree within 0.0067 (top-1: 0.0495 beyond its controls, 4 controls held out over 0.1442, worst error 0.0099; underside-2: 0.1198 beyond its controls, 12 controls held out over 0.2776, worst error 0.0093).
- `switch.matrix-10.placement-1`: extrapolated from photographs of two boards that agree within 0.0033 (top-1: 0.0627 beyond its controls, 9 controls held out over 0.1472, worst error 0.0082; underside-2: 0.1382 beyond its controls, 19 controls held out over 0.2896, worst error 0.018).
- `switch.matrix-14.placement-1`: extrapolated from photographs of two boards that agree within 0.0034 (top-1: 0.0923 beyond its controls, 5 controls held out over 0.2219, worst error 0.0103; underside-2: 0.1659 beyond its controls, 15 controls held out over 0.3573, worst error 0.0104).

## Unresolved

- `switch.matrix-11.placement-1`: read on photographs of two wired machines, but beyond the parts that both could be fitted to, and the fits miss held-out parts there by more than the limit. Resolution path: a photograph of a wired playfield from below, square to its front right corner.
- `switch.matrix-12.placement-1`: read on photographs of two wired machines, but beyond the parts that both could be fitted to, and the fits miss held-out parts there by more than the limit. Resolution path: a photograph of a wired playfield from below, square to its front right corner.
- `switch.matrix-13.placement-1`: read on photographs of two wired machines, but beyond the parts that both could be fitted to, and the fits miss held-out parts there by more than the limit. Resolution path: a photograph of a wired playfield from below, square to its front right corner.
- `coil.driver-6.placement-1`: the bulb stands on a bracket below the board, and two machines photographed from different sides show it 0.05 or more apart. Resolution path: a photograph square to this part.
- `coil.driver-6.placement-2`: the bulb stands on a bracket below the board, and two machines photographed from different sides show it 0.05 or more apart. Resolution path: a photograph square to this part.
- `coil.driver-8.placement-1`: it stands above the board, and only the table places it. Resolution path: two sharp photographs of it on each of two machines, from different sides.
- `coil.driver-8.placement-2`: it stands above the board, and only the table places it. Resolution path: two sharp photographs of it on each of two machines, from different sides.
- `coil.driver-9.placement-3`: the bulb stands on a long bracket below the board, and one photograph shows it clearly. Resolution path: a second machine's playfield from below, square to this part.
- `coil.driver-9.placement-4`: the bulb stands on a long bracket below the board, and one photograph shows it clearly. Resolution path: a second machine's playfield from below, square to this part.
- `coil.driver-13.placement-4`: it stands above the board, and only the table places it. Resolution path: two sharp photographs of it on each of two machines, from different sides.
- `coil.driver-14.placement-1`: the motor hangs below the board, and only one photograph shows its body. Resolution path: a second machine's playfield from below, square to this part.
- `coil.driver-15.placement-2`: it stands above the board, and only the table places it. Resolution path: two sharp photographs of it on each of two machines, from different sides.
- `coil.driver-16.placement-1`: only the manual's switch drawing draws the kicker, at the edge of the parts it is fitted to. Resolution path: a photograph of the left outlane's front end from above.
- `switch.matrix-30.placement-1`: it stands on the ramp, and only the table places it. Resolution path: two sharp photographs of the ramp on each of two machines, from different sides.
- `switch.matrix-31.placement-1`: it stands on the ramp, and only the table places it. Resolution path: two sharp photographs of the ramp on each of two machines, from different sides.
- `switch.matrix-37.placement-1`: it hangs on the ball's channel below the board and one photograph shows it. Resolution path: a second machine's playfield from below.
- `switch.matrix-41.placement-1`: it stands on the moving organ, and only the table places it. Resolution path: two sharp photographs of the closed organ on each of two machines, from different sides.
- `switch.matrix-42.placement-1`: it stands on the moving organ, and only the table places it. Resolution path: two sharp photographs of the closed organ on each of two machines, from different sides.
- `switch.matrix-43.placement-1`: it stands on the moving organ, and only the table places it. Resolution path: two sharp photographs of the closed organ on each of two machines, from different sides.
- `switch.matrix-45.placement-1`: it hangs on the ball's channel below the board; of three machines two agree within 0.012 and the third lies 0.03 away, because it was photographed from another side. Resolution path: a photograph square to this part.

## Parts outside the register

The spinner is the table's object at 0.820801, 0.310704. The manual's switch drawing, fitted to the board through its windows and slots without those near the part, draws it at 0.828, 0.32, 0.0117 away. The parts below have one source each and stay `observed`.

| Placement | x | y | Source |
| --- | ---: | ---: | --- |
| `coil.driver-6.placement-1` | 0.457 | 0.371 | `underside-3/mirror-bulb-rear` |
| `coil.driver-6.placement-2` | 0.472 | 0.394 | `underside-3/mirror-bulb-front` |
| `coil.driver-8.placement-1` | 0.712645 | 0.095944 | `Flasherbase4` |
| `coil.driver-8.placement-2` | 0.805883 | 0.107078 | `Flasherbase5` |
| `coil.driver-9.placement-3` | 0.698 | 0.176 | `underside-3/trap-bulb-left` |
| `coil.driver-9.placement-4` | 0.758 | 0.179 | `underside-3/trap-bulb-right` |
| `coil.driver-13.placement-4` | 0.065064 | 0.029421 | `Flasherbase1` |
| `coil.driver-14.placement-1` | 0.92 | 0.183 | `wired-1/motor` |
| `coil.driver-15.placement-2` | 0.932981 | 0.032559 | `Flasherbase3` |
| `coil.driver-16.placement-1` | 0.049 | 0.819 | `switch-drawing/kicker-front` |
| `switch.matrix-30.placement-1` | 0.23792 | 0.031048 | `sw30` |
| `switch.matrix-31.placement-1` | 0.173442 | 0.243636 | `sw31` |
| `switch.matrix-37.placement-1` | 0.519 | 0.119 | `underside-3/subway-switch-organ` |
| `switch.matrix-41.placement-1` | 0.679773 | 0.120362 | `sw41` |
| `switch.matrix-42.placement-1` | 0.739547 | 0.126702 | `sw42` |
| `switch.matrix-43.placement-1` | 0.802849 | 0.13334 | `sw43` |
| `switch.matrix-45.placement-1` | 0.624 | 0.325 | `wired-1/subway-switch-mirror` |

## Devices without a place

- `switch.matrix-52`: the two limit switches sit on the plate of the organ's motor, near (0.885, 0.12) and (0.865, 0.17) on the first machine, and no picture shows which is which. Resolution path: a photograph of the organ's motor plate with the wire colours of both switches readable.
- `switch.matrix-53`: the two limit switches sit on the plate of the organ's motor, near (0.885, 0.12) and (0.865, 0.17) on the first machine, and no picture shows which is which. Resolution path: a photograph of the organ's motor plate with the wire colours of both switches readable.
- `lamp.matrix-49`: the seven letters stand in the back panel, and only the table places them. The manual's drawing of the panel is schematic. Resolution path: a photograph of the back panel from the front and one from the rear on one machine, and one of either on a second.
- `lamp.matrix-50`: the seven letters stand in the back panel, and only the table places them. The manual's drawing of the panel is schematic. Resolution path: a photograph of the back panel from the front and one from the rear on one machine, and one of either on a second.
- `lamp.matrix-51`: the seven letters stand in the back panel, and only the table places them. The manual's drawing of the panel is schematic. Resolution path: a photograph of the back panel from the front and one from the rear on one machine, and one of either on a second.
- `lamp.matrix-52`: the seven letters stand in the back panel, and only the table places them. The manual's drawing of the panel is schematic. Resolution path: a photograph of the back panel from the front and one from the rear on one machine, and one of either on a second.
- `lamp.matrix-53`: the seven letters stand in the back panel, and only the table places them. The manual's drawing of the panel is schematic. Resolution path: a photograph of the back panel from the front and one from the rear on one machine, and one of either on a second.
- `lamp.matrix-54`: the seven letters stand in the back panel, and only the table places them. The manual's drawing of the panel is schematic. Resolution path: a photograph of the back panel from the front and one from the rear on one machine, and one of either on a second.
- `lamp.matrix-55`: the seven letters stand in the back panel, and only the table places them. The manual's drawing of the panel is schematic. Resolution path: a photograph of the back panel from the front and one from the rear on one machine, and one of either on a second.

## What is missing

The parts in the list of unresolved placements have one source each. The organ's two limit switches and the seven PHANTOM lamps have no place. One bulb of flash circuit 2 and an unknown number of general illumination bulbs stand behind the back panel, and more on the organ's hood. Resolution path: A photograph of the rear of the back panel with its wires on any machine; two sharp photographs from different sides of the ramp, the closed organ and the corner domes on each of two machines; photographs of a wired playfield from below, square to the front right corner, to the organ motor and to the mirror.
