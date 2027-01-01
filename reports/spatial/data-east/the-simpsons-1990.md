# The Simpsons (Data East 1990) spatial audit

35 switches, 57 lamps and 27 outputs have one placement each, except `coil.driver-12` with 3 and `coil.driver-14` with 3 and `coil.driver-15` with 4 and `coil.driver-2` with 2 and `coil.driver-3` with 4 and `coil.driver-4` with 3 and `coil.driver-5` with 2 and `coil.driver-6` with 2 and `coil.driver-7` with 3 and `coil.driver-8` with 2 and `coil.driver-9` with 3 and `coil.pfgi` with 28 and `switch.left-sling-shot` with 2 and `switch.right-sling-shot` with 2: 168 in all. 138 are `validated`. The other 30 are `observed`: `placement.lamp-4`, `placement.lamp-17`, `placement.lamp-18`, `placement.lamp-19`, `placement.lamp-20`, `placement.lamp-21`, `placement.lamp-22`, `placement.lamp-23`, `placement.lamp-24`, `placement.lamp-49`, `placement.lamp-51`, `placement.solenoid-3-3`, `placement.solenoid-3-4`, `placement.solenoid-4-3`, `placement.solenoid-5-2`, `placement.solenoid-6-2`, `placement.solenoid-7-3`, `placement.solenoid-14-3`, `placement.solenoid-16`, `placement.solenoid-25`, `placement.solenoid-26`, `placement.switch-10`, `placement.switch-11`, `placement.switch-12`, `placement.switch-13`, `placement.switch-14`, `placement.switch-30`, `placement.switch-36`, `placement.switch-38`, `placement.switch-39`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, the picture of a real board that the table lays over its playfield edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured every picture on enlarged, randomly shifted crops or on tiles with a pixel grid, and the three drawings on gridded tiles. They were given descriptions of the features to look for, no coordinates, no definition and no other reader's result.

The curator paired the reads with the parts through the fits of the pages. Left out are flash-3a-1 on under-b (0.0259 away); flash-3a-2 on under-b (0.0204 away); hole-25 on under-e (0.0256 away); hole-26 on under-b (0.0229 away); hole-37 on under-d (0.0235 away); lamp-11 on under-b (0.025 away); lamp-5 on under-a (0.031 away); lamp-6 on under-a (0.0262 away); lamp-8 on under-d (0.0205 away); socket-39 on under-b (0.033 away), because another part was read there, or because the pages disagree.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-d` | Pinside topic data-east-simpsons-club-ay-caramba, post 5506390: a bare board from above | 96 | 0.0092 | 0.0094 |
| `board-nos` | Pinside topic data-east-simpsons-club-ay-caramba, post 6893754: a new, never populated board from above | 95 | 0.0077 | 0.0079 |
| `board-scan` | Flatbed scan of a bare board with its small lamp holders in place, at half its size | 103 | 0.0092 | 0.0094 |
| `board-stripped` | IPDB machine 2158, image 77805: a stripped board from above | 99 | 0.0076 | 0.0079 |
| `coil-drawing` | Operator manual, PDF page 30, coil and flash lamp locations, rendered at 300 dpi | 14 | 0.0048 | 0.0086 |
| `lamp-drawing` | Operator manual, PDF page 29, lamp locations, rendered at 300 dpi | 38 | 0.009 | 0.0096 |
| `switch-drawing` | Operator manual, PDF page 27, switch locations, rendered at 300 dpi | 12 | 0.0043 | 0.0057 |
| `table-playfield` | The retained table's own playfield picture, images/Playfield.png, its transparent windows painted over one flat colour | frame | - | - |
| `top-a` | Pinside advertisement 194357: the rear half of a wired playfield from above | 40 | 0.0094 | 0.0098 |
| `under-a` | Pinside advertisement 194357, picture 1: the whole underside | 28 | 0.0086 | 0.0099 |
| `under-b` | Pinside advertisement 225730, picture 1: the whole underside of another machine | 12 | 0.0046 | 0.0064 |
| `under-d` | Pinside advertisement 207313, picture 29: the front part of a third underside | 11 | 0.0055 | 0.0084 |
| `under-e` | Pinside advertisement 207313, picture 30: the middle of the same underside | 13 | 0.0077 | 0.0094 |
| `under-f` | Pinside advertisement 207313, picture 31: the rear middle of the same underside | 8 | 0.0023 | 0.0064 |

## Projections

- `placement.lamp-1`: the bumper's opening in the board; the bulb is in the bumper's body.
- `placement.lamp-2`: the bumper's opening in the board; the bulb is in the bumper's body.
- `placement.lamp-3`: the bumper's opening in the board; the bulb is in the bumper's body.
- `placement.lamp-4`: the socket on the lamp board below the Mystery panel, seen from below.
- `placement.lamp-5`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-6`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-7`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-8`: the middle between Bart's two eyes, which are the window's two openings; the bulb stands in a socket below.
- `placement.lamp-9`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-10`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-11`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-13`: the socket on the lamp board below the Mystery panel, seen from below.
- `placement.lamp-14`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-15`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-16`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-25`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-26`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-27`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-28`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-29`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-30`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-31`: the socket on the lamp board below the Mystery panel, seen from below.
- `placement.lamp-32`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-33`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-34`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-35`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-36`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-37`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-38`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-39`: the socket below the window of Marge's hair, seen from below.
- `placement.lamp-40`: the socket on the lamp board below the Mystery panel, seen from below.
- `placement.lamp-41`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-42`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-43`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-44`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-50`: the socket on the lamp board below the Mystery panel, seen from below.
- `placement.lamp-52`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-55`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-56`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-57`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-58`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-59`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-60`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-61`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-62`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-63`: the window in the board; the bulb stands in a socket below it.
- `placement.lamp-64`: the window in the board; the bulb stands in a socket below it.
- `placement.solenoid-1-1`: the Shoot Again window, which the drive shares with lamp 8. Further bulbs of this drive are in the backbox.
- `placement.solenoid-2-1`: the two bulbs below the long window above the flippers. Further bulbs of this drive are in the backbox.
- `placement.solenoid-2-2`: the two bulbs below the long window above the flippers. Further bulbs of this drive are in the backbox.
- `placement.solenoid-3-1`: the two bulbs below Homer's window.
- `placement.solenoid-3-2`: the two bulbs below Homer's window.
- `placement.solenoid-4-1`: the window of Marge, and the large hole in the rear right corner at which the manual's drawing prints the drive's number.
- `placement.solenoid-4-2`: the window of Marge, and the large hole in the rear right corner at which the manual's drawing prints the drive's number.
- `placement.solenoid-5-1`: the window of Lisa. Further bulbs of this drive are in the backbox.
- `placement.solenoid-6-1`: the window of Maggie. Further bulbs of this drive are in the backbox.
- `placement.solenoid-7-1`: the two bulbs below Bart's window. Further bulbs of this drive are in the backbox.
- `placement.solenoid-7-2`: the two bulbs below Bart's window. Further bulbs of this drive are in the backbox.
- `placement.solenoid-8-1`: the front and the rear bulb below the window of Marge's hair. Further bulbs of this drive are in the backbox.
- `placement.solenoid-8-2`: the front and the rear bulb below the window of Marge's hair. Further bulbs of this drive are in the backbox.
- `placement.solenoid-9-1`: the Jackpot window, which the drive shares with lamp 55, and two windows of the left column. Further bulbs of this drive are in the backbox.
- `placement.solenoid-9-2`: the Jackpot window, which the drive shares with lamp 55, and two windows of the left column. Further bulbs of this drive are in the backbox.
- `placement.solenoid-9-3`: the Jackpot window, which the drive shares with lamp 55, and two windows of the left column. Further bulbs of this drive are in the backbox.
- `placement.solenoid-11-1`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-2`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-3`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-4`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-5`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-6`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-7`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-8`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-9`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-10`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-11`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-12`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-13`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-14`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-15`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-16`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-17`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-18`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-19`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-20`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-21`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-22`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-23`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-24`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-25`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-26`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-27`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-11-28`: the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed.
- `placement.solenoid-12-1`: the Krusty window, which the drive shares with lamp 52, and two windows of the left column. Further bulbs of this drive are in the backbox.
- `placement.solenoid-12-2`: the Krusty window, which the drive shares with lamp 52, and two windows of the left column. Further bulbs of this drive are in the backbox.
- `placement.solenoid-12-3`: the Krusty window, which the drive shares with lamp 52, and two windows of the left column. Further bulbs of this drive are in the backbox.
- `placement.solenoid-13-1`: the window in front of the right bank, which the drive shares with lamp 56. Further bulbs of this drive are in the backbox.
- `placement.solenoid-14-1`: two windows of the left column. Further bulbs of this drive are in the backbox.
- `placement.solenoid-14-2`: two windows of the left column. Further bulbs of this drive are in the backbox.
- `placement.solenoid-15-1`: the four windows of the arc in the rear left corner.
- `placement.solenoid-15-2`: the four windows of the arc in the rear left corner.
- `placement.solenoid-15-3`: the four windows of the arc in the rear left corner.
- `placement.solenoid-15-4`: the four windows of the arc in the rear left corner.
- `placement.solenoid-17`: the bumper's opening in the board.
- `placement.solenoid-18`: the bumper's opening in the board.
- `placement.solenoid-19`: the bumper's opening in the board.
- `placement.solenoid-20`: the slot of the kicker arm in the board.
- `placement.solenoid-21`: the slot of the kicker arm in the board.
- `placement.solenoid-27`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `placement.solenoid-28`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `placement.solenoid-30`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `placement.switch-17`: the slot in the board in which the rollover's wire stands.
- `placement.switch-18`: the slot in the board in which the rollover's wire stands.
- `placement.switch-19`: the slot in the board in which the rollover's wire stands.
- `placement.switch-20`: the slot in the board in which the rollover's wire stands.
- `placement.switch-21-1`: the two holes in the board through which the slingshot's two leaf switches stand.
- `placement.switch-21-2`: the two holes in the board through which the slingshot's two leaf switches stand.
- `placement.switch-22-1`: the two holes in the board through which the slingshot's two leaf switches stand.
- `placement.switch-22-2`: the two holes in the board through which the slingshot's two leaf switches stand.
- `placement.switch-28`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `placement.switch-29`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `placement.switch-37`: the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it.
- `placement.switch-46`: the bumper's opening in the board.
- `placement.switch-47`: the bumper's opening in the board.
- `placement.switch-48`: the bumper's opening in the board.
- `placement.switch-49`: the slot in the board in which the rollover's wire stands.
- `placement.switch-50`: the slot in the board in which the rollover's wire stands.
- `placement.switch-51`: the slot in the board in which the rollover's wire stands.
- `placement.switch-27`: target 1 of 3, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.switch-26`: target 2 of 3, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.switch-25`: target 3 of 3, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.switch-33`: target 1 of 3, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.switch-34`: target 2 of 3, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.switch-35`: target 3 of 3, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.solenoid-31`: the middle of the slot in which the bank's targets stand, of which both ends are measured; the reset coil hangs below.
- `placement.switch-41`: target 1 of 5, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.switch-42`: target 2 of 5, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.switch-43`: target 3 of 5, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.switch-44`: target 4 of 5, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.switch-45`: target 5 of 5, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured.
- `placement.solenoid-22`: the middle of the slot in which the bank's targets stand, of which both ends are measured; the reset coil hangs below.

## Extrapolated placements

- `placement.lamp-41`: extrapolated from photographs of two boards that agree within 0.0029 (board-scan: 0.0231 beyond its controls, 3 controls held out over 0.0798, worst error 0.0061; board-nos: 0.0018 beyond its controls, 2 controls held out over 0.0663, worst error 0.004).
- `placement.solenoid-4-2`: extrapolated from photographs of two boards that agree within 0.0014 (board-scan: 0.0143 beyond its controls, 2 controls held out over 0.0979, worst error 0.0041; board-nos: 0.0143 beyond its controls, 2 controls held out over 0.1354, worst error 0.0054).
- `placement.solenoid-8-2`: extrapolated from photographs of two boards that agree within 0.0068 (under-a: 0 beyond its controls, largest leave-one-out error 0.0099; under-e: 0.0037 beyond its controls, 2 controls held out over 0.0896, worst error 0.0073).
- `placement.solenoid-11-1`: extrapolated from photographs of two boards that agree within 0.0032 (board-scan: 0.054 beyond its controls, 6 controls held out over 0.1114, worst error 0.0049; board-stripped: 0.0516 beyond its controls, 6 controls held out over 0.1114, worst error 0.0036).
- `placement.solenoid-11-10`: extrapolated from photographs of two boards that agree within 0.0016 (board-scan: 0.0054 beyond its controls, 2 controls held out over 0.0501, worst error 0.0046; board-nos: 0.0064 beyond its controls, 2 controls held out over 0.0228, worst error 0.0035).
- `placement.solenoid-11-11`: extrapolated from photographs of two boards that agree within 0.0014 (board-scan: 0.0125 beyond its controls, 2 controls held out over 0.0899, worst error 0.0047; board-nos: 0.0227 beyond its controls, 2 controls held out over 0.0618, worst error 0.0059).
- `placement.switch-17`: extrapolated from photographs of two boards that agree within 0.0047 (board-nos: 0.0538 beyond its controls, 9 controls held out over 0.1101, worst error 0.0044; top-a: 0.0787 beyond its controls, 11 controls held out over 0.181, worst error 0.0164).

## Unresolved

- `placement.lamp-4`: one photograph of an underside shows the socket, at its edge. Resolution path: a photograph of the right end of the lamp board below the Mystery panel from straight below.
- `placement.lamp-17`: the bulb is on the back panel, and only the table's object places it. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge.
- `placement.lamp-18`: the bulb is on the back panel, and only the table's object places it. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge.
- `placement.lamp-19`: the bulb is on the back panel, and only the table's object places it. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge.
- `placement.lamp-20`: the bulb is on the back panel, and only the table's object places it. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge.
- `placement.lamp-21`: the bulb is on the back panel, and only the table's object places it. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge.
- `placement.lamp-22`: the bulb is on the back panel, and only the table's object places it. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge.
- `placement.lamp-23`: the bulb is on the back panel, and only the table's object places it. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge.
- `placement.lamp-24`: the bulb is on the back panel, and only the table's object places it. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge.
- `placement.lamp-49`: it stands on the ramp, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.
- `placement.lamp-51`: it stands on the ramp, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.
- `placement.solenoid-3-3`: the third place is the ramp bulb's in the table, the fourth the number on the manual's drawing for the bulb on the back panel. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.
- `placement.solenoid-3-4`: the third place is the ramp bulb's in the table, the fourth the number on the manual's drawing for the bulb on the back panel. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.
- `placement.solenoid-4-3`: the third place is the number on the manual's drawing for the bulb on the back panel. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge.
- `placement.solenoid-5-2`: the second bulb stands at the ramp, and only the table's object and the manual's number place it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.
- `placement.solenoid-6-2`: the second bulb stands above the right lane, and only the table's object and the manual's number place it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.
- `placement.solenoid-7-3`: the third bulb stands beside the right bank, and only the table's object and the manual's number place it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.
- `placement.solenoid-14-3`: the third place is the number on the manual's drawing for the bulb on the back panel. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge.
- `placement.solenoid-16`: the kicker stands at the lower end of the left outlane below the apron, and only the table's object and the manual's number place it. Resolution path: a photograph of the outlane with the apron removed.
- `placement.solenoid-25`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `placement.solenoid-26`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `placement.switch-10`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `placement.switch-11`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `placement.switch-12`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `placement.switch-13`: the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. Resolution path: a photograph of the trough from straight below with the board's front edge.
- `placement.switch-14`: the shooter lane lies outside the parts that the photographs are fitted to. Resolution path: a photograph of the shooter lane from above with the board's front edge.
- `placement.switch-30`: the switch is at the top of the center lock's tube above the board, and only the table's object and the manual's number place it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.
- `placement.switch-36`: the spinner hangs above the board, and only the table's object and the manual's number place it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.
- `placement.switch-38`: it stands on the ramp, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.
- `placement.switch-39`: it stands on the ramp, and only the table's object places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it.

## Targets of the three banks

13 placements lie in three slots of which both ends are measured on photographs of several boards: each target at the middle of its equal share, each reset coil at the slot's middle. Generation fails when a target lies farther than the limit from the table's.

| Placement | x | y |
| --- | ---: | ---: |
| `placement.switch-27` | 0.123 | 0.503 |
| `placement.switch-26` | 0.112 | 0.532 |
| `placement.switch-25` | 0.101 | 0.561 |
| `placement.switch-33` | 0.449 | 0.365 |
| `placement.switch-34` | 0.507 | 0.379 |
| `placement.switch-35` | 0.566 | 0.393 |
| `placement.solenoid-31` | 0.507 | 0.379 |
| `placement.switch-41` | 0.877 | 0.373 |
| `placement.switch-42` | 0.877 | 0.402 |
| `placement.switch-43` | 0.877 | 0.432 |
| `placement.switch-44` | 0.877 | 0.462 |
| `placement.switch-45` | 0.877 | 0.491 |
| `placement.solenoid-22` | 0.877 | 0.432 |

## Places that are not measured

29 of the unresolved placements come from the table or from a number on the manual's drawing.

| Placement | x | y | Basis |
| --- | ---: | ---: | --- |
| `placement.lamp-17` | 0.319504 | 0.052346 | table object F17 |
| `placement.lamp-18` | 0.362827 | 0.052834 | table object F18 |
| `placement.lamp-19` | 0.413091 | 0.052671 | table object F19 |
| `placement.lamp-20` | 0.469245 | 0.052671 | table object F20 |
| `placement.lamp-21` | 0.526524 | 0.052696 | table object F21 |
| `placement.lamp-22` | 0.585317 | 0.052996 | table object F22 |
| `placement.lamp-23` | 0.63468 | 0.052996 | table object F23 |
| `placement.lamp-24` | 0.675734 | 0.052996 | table object F24 |
| `placement.lamp-49` | 0.144147 | 0.297959 | table object F49 |
| `placement.lamp-51` | 0.20271 | 0.293068 | table object F51 |
| `placement.solenoid-3-3` | 0.188531 | 0.079386 | table object S103a |
| `placement.solenoid-3-4` | 0.239 | 0.044 | number on the manual's drawing |
| `placement.solenoid-4-3` | 0.747 | 0.04 | number on the manual's drawing |
| `placement.solenoid-5-2` | 0.737731 | 0.185288 | table object S105a |
| `placement.solenoid-6-2` | 0.94475 | 0.341414 | table object S106a |
| `placement.solenoid-7-3` | 0.947491 | 0.567334 | table object S107a |
| `placement.solenoid-14-3` | 0.494 | 0.037 | number on the manual's drawing |
| `placement.solenoid-16` | 0.053798 | 0.872881 | table object Plunger1 |
| `placement.solenoid-25` | 0.497 | 0.987 | number on the manual's drawing |
| `placement.solenoid-26` | 0.868 | 0.887 | number on the manual's drawing |
| `placement.switch-10` | 0.458623 | 0.972388 | table object Drain |
| `placement.switch-11` | 0.738 | 0.923 | number on the manual's drawing |
| `placement.switch-12` | 0.816 | 0.904 | number on the manual's drawing |
| `placement.switch-13` | 0.892 | 0.881 | number on the manual's drawing |
| `placement.switch-14` | 0.950503 | 0.888952 | table object sw14 |
| `placement.switch-30` | 0.065853 | 0.289705 | table object Sw30 |
| `placement.switch-36` | 0.281827 | 0.164429 | table object Sw36 |
| `placement.switch-38` | 0.162815 | 0.265842 | table object Sw38 |
| `placement.switch-39` | 0.864048 | 0.052199 | table object Sw39 |

## What is missing

The parts on the ramp, on the back panel, in the trough and above the board have no second source that shows their place, and the bulbs of the general illumination on plastics and on the back panel are not counted. Resolution path: Two sharp photographs of one machine from different sides with the ramp in place, a photograph of the back panel from straight ahead, and photographs of the trough and the shooter lane with the board's front edge.
