# Back to the Future (Data East 1990) spatial audit

33 switches, 58 lamps and 25 outputs have one placement each, except `coil.driver-1` with 4, `coil.driver-14` with 2, `coil.driver-15` with 2, `coil.driver-2` with 4, `coil.driver-3` with 4, `coil.driver-6` with 4, `coil.driver-9` with 4, `coil.sol-gi` with 26, `switch.left-sling-shot` with 2 and `switch.right-sling-shot` with 2: 160 in all. 154 are `validated`. The other 6 are `observed`: `placement.solenoid-6-3`, `placement.solenoid-6-4`, `placement.solenoid-9-3`, `placement.solenoid-9-4`, `placement.solenoid-11-26`, `placement.switch-31`. `coil.driver-7` has no placement. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a picture of the whole board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Every picture was read from enlarged, gridded crops by readers who were given neutral descriptions of the features to look for, and neither the table's positions nor another reader's result.

One reader read the pictures of the board's top side, which check each other: two machines and nine photographs. Two readers read each underside from different crops, and their mean is used where both saw the part. The features that stayed unclear (the lock's cutout, the shooter lane and the front edge) were read again by two readers from new crops. A reader names only kinds of parts (insert, slot, hole, socket), so each was paired with the nearest feature of its kind on the fitted picture. A socket seen from below checks the hole that it stands in.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-a-front` | the same board, its middle and front | 42 | 0.0061 | 0.0083 |
| `bare-a-middle` | a stripped board from above, its middle | 37 | 0.0087 | 0.0106 |
| `bare-a-rear` | the same board, its rear | 46 | 0.006 | 0.0063 |
| `bare-a-targets` | the same board, the targets and the spinner | 33 | 0.007 | 0.0076 |
| `bare-b-early` | that board before its restoration | 45 | 0.009 | 0.0097 |
| `bare-b-front` | another stripped board from above, its front | 26 | 0.0059 | 0.0112 |
| `bare-b-middle` | that board, its middle | 34 | 0.0089 | 0.0117 |
| `bare-b-rear` | that board, its rear | 47 | 0.0086 | 0.0095 |
| `bare-b-whole` | that board before its restoration, from the front | 45 | 0.0087 | 0.0152 |
| `playfield-picture` | the retained table's playfield picture pf34.png | frame | - | - |
| `underside-front-a` | a wired board from below, its front half | 26 | 0.0155 | 0.0196 |
| `underside-front-b` | the board of `bare-a-middle` from below, its front half | 30 | 0.0124 | 0.0143 |
| `underside-rear-b` | the board of `bare-a-middle` from below, its rear half | 21 | 0.0105 | 0.021 |
| `underside-rear-c` | a third wired board from below, its rear half | 18 | 0.01 | 0.0136 |

## Projections

- `placement.lamp-1`: the insert; its bulb stands in a socket below it.
- `placement.lamp-2`: the insert; its bulb stands in a socket below it.
- `placement.lamp-3`: the insert; its bulb stands in a socket below it.
- `placement.lamp-4`: the insert; its bulb stands in a socket below it.
- `placement.lamp-5`: the insert; its bulb stands in a socket below it.
- `placement.lamp-6`: the insert; its bulb stands in a socket below it.
- `placement.lamp-7`: the insert; its bulb stands in a socket below it.
- `placement.lamp-8`: the insert; its bulb stands in a socket below it.
- `placement.lamp-9`: the insert; its bulb stands in a socket below it.
- `placement.lamp-10`: the insert; its bulb stands in a socket below it.
- `placement.lamp-11`: the insert; its bulb stands in a socket below it.
- `placement.lamp-12`: the insert; its bulb stands in a socket below it.
- `placement.lamp-13`: the insert; its bulb stands in a socket below it.
- `placement.lamp-14`: the insert; its bulb stands in a socket below it.
- `placement.lamp-16`: the socket of the small bulb below the large round window, seen from below.
- `placement.lamp-17`: the insert; its bulb stands in a socket below it.
- `placement.lamp-18`: the insert; its bulb stands in a socket below it.
- `placement.lamp-19`: the insert; its bulb stands in a socket below it.
- `placement.lamp-20`: the insert; its bulb stands in a socket below it.
- `placement.lamp-21`: the insert; its bulb stands in a socket below it.
- `placement.lamp-22`: the insert; its bulb stands in a socket below it.
- `placement.lamp-23`: the insert; its bulb stands in a socket below it.
- `placement.lamp-24`: the insert; its bulb stands in a socket below it.
- `placement.lamp-33`: the socket of the small bulb below the large round window, seen from below.
- `placement.lamp-40`: the insert; its bulb stands in a socket below it.
- `placement.lamp-41`: the insert; its bulb stands in a socket below it.
- `placement.lamp-42`: the insert; its bulb stands in a socket below it.
- `placement.lamp-43`: the insert; its bulb stands in a socket below it.
- `placement.lamp-44`: the insert; its bulb stands in a socket below it.
- `placement.lamp-45`: the insert; its bulb stands in a socket below it.
- `placement.lamp-49`: the insert; its bulb stands in a socket below it.
- `placement.lamp-50`: the insert; its bulb stands in a socket below it.
- `placement.lamp-51`: the insert; its bulb stands in a socket below it.
- `placement.lamp-52`: the insert; its bulb stands in a socket below it.
- `placement.lamp-53`: the insert; its bulb stands in a socket below it.
- `placement.lamp-54`: the insert; its bulb stands in a socket below it.
- `placement.lamp-55`: the insert; its bulb stands in a socket below it.
- `placement.lamp-57`: the insert; its bulb stands in a socket below it.
- `placement.lamp-58`: the insert; its bulb stands in a socket below it.
- `placement.lamp-59`: the insert; its bulb stands in a socket below it.
- `placement.lamp-61`: the insert; its bulb stands in a socket below it.
- `placement.lamp-62`: the insert; its bulb stands in a socket below it.
- `placement.lamp-63`: the insert; its bulb stands in a socket below it.
- `placement.lamp-64`: the socket on the lamp board below the insert, seen from below; it has the number 64 beside it.
- `placement.solenoid-1-1`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-1-2`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-1-3`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-1-4`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-2-1`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-2-2`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-2-3`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-2-4`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-3-1`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-3-2`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-3-3`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-3-4`: two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp.
- `placement.solenoid-4`: the hole in the board through which the wires of its amber dome pass; the dome stands above it on the plastic in front of the ball lock. The other bulbs of this drive are in the back box.
- `placement.solenoid-6-1`: the two holes in the rear left corner of the board, through which the bulbs shine, then the two bulbs on the back panel.
- `placement.solenoid-6-2`: the two holes in the rear left corner of the board, through which the bulbs shine, then the two bulbs on the back panel.
- `placement.solenoid-9-1`: the two holes in the rear right corner of the board, through which the bulbs shine, then the two bulbs on the back panel.
- `placement.solenoid-9-2`: the two holes in the rear right corner of the board, through which the bulbs shine, then the two bulbs on the back panel.
- `placement.solenoid-11-1`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-2`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-3`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-4`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-5`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-6`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-7`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-8`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-9`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-10`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-11`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-12`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-13`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-14`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-15`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-16`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-17`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-18`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-19`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-20`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-21`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-22`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-23`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-24`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-11-25`: the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs.
- `placement.solenoid-13`: the round window in front of the spinner, which the drive shares with lamp 40. The other bulbs of this drive are in the back box.
- `placement.solenoid-14-1`: the two bulbs in round tubes below the large window, on both sides of the socket of lamp 16. The other bulbs of this drive are in the back box.
- `placement.solenoid-14-2`: the two bulbs in round tubes below the large window, on both sides of the socket of lamp 16. The other bulbs of this drive are in the back box.
- `placement.solenoid-15-1`: the two bulbs in round tubes below the large window, on both sides of the socket of lamp 33. The other bulbs of this drive are in the back box.
- `placement.solenoid-15-2`: the two bulbs in round tubes below the large window, on both sides of the socket of lamp 33. The other bulbs of this drive are in the back box.
- `placement.solenoid-17`: the turbo bumper's centre; the coil is in its body below the board.
- `placement.solenoid-18`: the turbo bumper's centre; the coil is in its body below the board.
- `placement.solenoid-19`: the turbo bumper's centre; the coil is in its body below the board.
- `placement.solenoid-20`: the slot of the slingshot's arm; the coil hangs below the board.
- `placement.solenoid-21`: the slot of the slingshot's arm; the coil hangs below the board.
- `placement.solenoid-25`: the outhole, at the free end of the switch's arm; the coil beside it kicks the ball from there into the trough.
- `placement.solenoid-26`: the last position of the trough, from which the coil throws the ball into the shooter lane.
- `placement.solenoid-27`: the cutout in the board in which the lock's cam turns; the coil stands beside it below the board.
- `placement.solenoid-28`: the cup in which the ball rests; the coil stands below it.
- `placement.solenoid-29`: the cup in which the ball rests; the coil stands below it.
- `placement.solenoid-30`: the middle of the slot in which the three targets stand; the coil hangs beside the bank below the board.
- `placement.switch-10`: the free end of the switch's arm, at the outhole.
- `placement.switch-11`: the switch in the ball trough below the board.
- `placement.switch-12`: the switch in the ball trough below the board.
- `placement.switch-13`: the switch in the ball trough below the board.
- `placement.switch-14`: the rear end of the slot of the rollover's wire, in the shooter lane.
- `placement.switch-17`: the slot of the rollover's wire.
- `placement.switch-18`: the slot of the rollover's wire.
- `placement.switch-19`: the slot of the rollover's wire.
- `placement.switch-20`: the slot of the rollover's wire.
- `placement.switch-21-1`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `placement.switch-21-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `placement.switch-22-1`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `placement.switch-22-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `placement.switch-29`: the cup of the vertical up-kicker, whose switch stands at its side below the board.
- `placement.switch-45`: the cup of the clock eject, whose switch stands at its side below the board.
- `placement.switch-46`: the turbo bumper's centre.
- `placement.switch-47`: the turbo bumper's centre.
- `placement.switch-48`: the turbo bumper's centre.

## Extrapolated placements

- `placement.solenoid-2-3`: extrapolated from photographs of two boards that agree within 0.0015 (bare-a-rear: 0.0005 beyond its controls, 2 controls held out over 0.0148, worst error 0.0018; bare-b-rear: 0.0002 beyond its controls, 2 controls held out over 0.0148, worst error 0.0019).
- `placement.solenoid-2-4`: extrapolated from photographs of two boards that agree within 0.0024 (bare-a-rear: 0.0005 beyond its controls, 2 controls held out over 0.0568, worst error 0.0025; bare-b-rear: 0.0005 beyond its controls, 2 controls held out over 0.049, worst error 0.0048).
- `placement.solenoid-3-3`: extrapolated from photographs of two boards that agree within 0.0035 (bare-a-rear: 0.0103 beyond its controls, 2 controls held out over 0.054, worst error 0.0042; bare-b-rear: 0.0086 beyond its controls, 2 controls held out over 0.054, worst error 0.0093).
- `placement.solenoid-3-4`: extrapolated from photographs of two boards that agree within 0.0013 (bare-a-rear: 0 beyond its controls, largest leave-one-out error 0.0063; bare-b-rear: 0.0001 beyond its controls, 2 controls held out over 0.0008, worst error 0.0045).
- `placement.solenoid-11-1`: extrapolated from photographs of two boards that agree within 0.0032 (bare-a-rear: 0.035 beyond its controls, 4 controls held out over 0.0726, worst error 0.0023; bare-b-rear: 0.0343 beyond its controls, 4 controls held out over 0.0726, worst error 0.0045).
- `placement.solenoid-11-4`: extrapolated from photographs of two boards that agree within 0.0047 (bare-a-rear: 0.0013 beyond its controls, 2 controls held out over 0.0057, worst error 0.0023; bare-b-rear: 0.0045 beyond its controls, 3 controls held out over 0.0154, worst error 0.0035).
- `placement.solenoid-11-5`: extrapolated from photographs of two boards that agree within 0.0039 (bare-a-rear: 0.0033 beyond its controls, 3 controls held out over 0.0546, worst error 0.0039; bare-b-rear: 0.0048 beyond its controls, 3 controls held out over 0.0546, worst error 0.0082).
- `placement.solenoid-11-8`: extrapolated from photographs of two boards that agree within 0.0022 (bare-a-rear: 0.0097 beyond its controls, 2 controls held out over 0.0594, worst error 0.0017; bare-b-rear: 0.0097 beyond its controls, 2 controls held out over 0.0594, worst error 0.0099).
- `placement.solenoid-11-9`: extrapolated from photographs of two boards that agree within 0.0084 (bare-a-rear: 0.049 beyond its controls, 9 controls held out over 0.0997, worst error 0.0031; bare-b-rear: 0.049 beyond its controls, 9 controls held out over 0.0997, worst error 0.0083).
- `placement.solenoid-11-10`: extrapolated from photographs of two boards that agree within 0.0026 (bare-a-targets: 0.0473 beyond its controls, 4 controls held out over 0.1148, worst error 0.0039; bare-b-middle: 0.0313 beyond its controls, 4 controls held out over 0.0697, worst error 0.0089).
- `placement.solenoid-11-12`: extrapolated from photographs of two boards that agree within 0.0094 (bare-a-rear: 0.0759 beyond its controls, 14 controls held out over 0.2017, worst error 0.0059; bare-b-whole: 0.1025 beyond its controls, 9 controls held out over 0.2173, worst error 0.0156).
- `placement.solenoid-11-13`: extrapolated from photographs of two boards that agree within 0.0054 (bare-a-rear: 0.0896 beyond its controls, 14 controls held out over 0.2017, worst error 0.0059; bare-b-middle: 0.0605 beyond its controls, 6 controls held out over 0.128, worst error 0.0129).
- `placement.solenoid-11-21`: extrapolated from photographs of two boards that agree within 0.0006 (bare-a-middle: 0.0321 beyond its controls, 12 controls held out over 0.0678, worst error 0.005; bare-b-early: 0.0321 beyond its controls, 12 controls held out over 0.0678, worst error 0.003).
- `placement.solenoid-11-22`: extrapolated from photographs of two boards that agree within 0.0031 (bare-a-middle: 0.035 beyond its controls, 17 controls held out over 0.121, worst error 0.0073; bare-b-early: 0.035 beyond its controls, 17 controls held out over 0.121, worst error 0.0034).
- `placement.solenoid-15-2`: extrapolated from photographs of two boards that agree within 0.0035 (underside-rear-c: 0 beyond its controls, largest leave-one-out error 0.0136; underside-rear-b: 0.0017 beyond its controls, 2 controls held out over 0.0453, worst error 0.0039).
- `placement.solenoid-25`: extrapolated from photographs of two boards that agree within 0.0076 (underside-front-a: 0.02 beyond its controls, 2 controls held out over 0.1957, worst error 0.0068; underside-front-b: 0.02 beyond its controls, 2 controls held out over 0.1957, worst error 0.0078).
- `placement.solenoid-26`: extrapolated from photographs of two boards that agree within 0.0055 (underside-front-a: 0.0192 beyond its controls, 2 controls held out over 0.2424, worst error 0.0075; underside-front-b: 0.0229 beyond its controls, 2 controls held out over 0.2432, worst error 0.0057).
- `placement.switch-10`: extrapolated from photographs of two boards that agree within 0.0076 (underside-front-a: 0.02 beyond its controls, 2 controls held out over 0.1957, worst error 0.0068; underside-front-b: 0.02 beyond its controls, 2 controls held out over 0.1957, worst error 0.0078).
- `placement.switch-13`: extrapolated from photographs of two boards that agree within 0.0055 (underside-front-a: 0.0192 beyond its controls, 2 controls held out over 0.2424, worst error 0.0075; underside-front-b: 0.0229 beyond its controls, 2 controls held out over 0.2432, worst error 0.0057).
- `placement.switch-14`: extrapolated from photographs of two boards that agree within 0.0128 (bare-a-front: 0.0063 beyond its controls, 2 controls held out over 0.1599, worst error 0.0116; bare-b-whole: 0.1418 beyond its controls, 18 controls held out over 0.3027, worst error 0.0071).
- `placement.switch-17`: extrapolated from photographs of two boards that agree within 0.005 (bare-a-front: 0.0322 beyond its controls, 2 controls held out over 0.161, worst error 0.0044; bare-b-early: 0.0612 beyond its controls, 14 controls held out over 0.1667, worst error 0.0096).

## Unresolved

- `placement.solenoid-6-3`: One photograph shows the two bulbs on the rear side of the back panel, from the side. The places are estimates along the row of the letters' sockets, good to about 0.02 for the inner and 0.03 for the outer bulb. Resolution path: a photograph of the back panel's rear side from straight behind, with both ends of the board's rear edge.
- `placement.solenoid-6-4`: One photograph shows the two bulbs on the rear side of the back panel, from the side. The places are estimates along the row of the letters' sockets, good to about 0.02 for the inner and 0.03 for the outer bulb. Resolution path: a photograph of the back panel's rear side from straight behind, with both ends of the board's rear edge.
- `placement.solenoid-9-3`: One photograph shows the two bulbs on the rear side of the back panel, from the side. The places are estimates along the row of the letters' sockets, good to about 0.02 for the inner and 0.03 for the outer bulb. Resolution path: a photograph of the back panel's rear side from straight behind, with both ends of the board's rear edge.
- `placement.solenoid-9-4`: One photograph shows the two bulbs on the rear side of the back panel, from the side. The places are estimates along the row of the letters' sockets, good to about 0.02 for the inner and 0.03 for the outer bulb. Resolution path: a photograph of the back panel's rear side from straight behind, with both ends of the board's rear edge.
- `placement.solenoid-11-26`: It stands just behind the edge, outside the controls of every picture. Resolution path: a photograph of the board's rear edge from above with the back panel removed.
- `placement.switch-31`: It lies about 0.013 behind the parts of the board to which the cameras are fitted. Resolution path: two photographs of one machine from different sides that show the switch with the board's rear corners.

## Output without a place

- `coil.driver-7`: Three of its four bulbs are in the back box. The coil wiring calls the group CENTER RAMP / TOP LEFT INSERT, so the fourth belongs to the middle of the ramp, but no drawing, no photograph and no line of the retained table's script shows it. Resolution path: an owner runs the coil test of an unmodified machine and notes which bulb outside the back box flashes while the display reads FLASHER TOP CENT.

## The parts above the board and the back panel

34 placements, all `validated`, come from photographs through cameras: 11 photographs of 5 machines. A part must stay within 0.02 of its place for every mixture of the readers' reads and every lens that the controls allow; a letter on the back panel must do so along the panel.

The controls were not read by eye. Each photograph was matched to the table's playfield picture by its printed artwork, one control was kept in each cell of the board, and matches that no camera explains were removed.

The cameras use the table's own coordinates: y 0 is the rear edge of its playfield picture and y 1 the front edge. Heights are in units of the table, of which the board is 952 wide.

Every part takes the place that the photographs measure. Where the table has an object for the part, it must lie within the limit of that place. The stability figures are distances from the measured place.

The signs are the two boards at the mouths of the ramps, which the manual calls ramp shadow boxes. Their lamps stand behind the words, so the middle of each sign's text is read.

The left sign, the lock switches and the left ramp's switch have no object of their own at their place in the table: its triggers 38 to 40 lie on the ball's track and its lights for the signs on the board below.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `ad-174543-11` | the machine of Pinside advertisement 174543 | 44 | 1.3 | 3.7 |
| `ad-213493-11` | the machine of Pinside advertisement 213493 | 31 | 1.0 | 1.8 |
| `ad-213493-5` | the machine of Pinside advertisement 213493 | 48 | 1.4 | 3.6 |
| `ipdb-126-50673` | the machine of IPDB picture 50673 | 44 | 1.1 | 3.1 |
| `post-4803964-2` | the machine of the Pinside topic back-to-the-future-full-refub | 33 | 1.1 | 2.3 |
| `post-4803964-3` | the machine of the Pinside topic back-to-the-future-full-refub | 16 | 1.0 | 2.0 |
| `post-4803971-10` | the machine of the Pinside topic back-to-the-future-full-refub | 41 | 1.2 | 2.9 |
| `post-4803971-11` | the machine of the Pinside topic back-to-the-future-full-refub | 55 | 0.9 | 2.5 |
| `post-8205105-11` | the machine of the Pinside topic back-to-the-future-polishing-a-turd-again- | 32 | 1.5 | 4.2 |
| `post-8205105-12` | the machine of the Pinside topic back-to-the-future-polishing-a-turd-again- | 32 | 1.3 | 3.3 |
| `post-8205105-13` | the machine of the Pinside topic back-to-the-future-polishing-a-turd-again- | 24 | 0.9 | 2.5 |

| Part | x | y | Height | Photographs | Largest misfit, pixels | Checked by, distance | Mixed | Worst |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| dome-12 | 0.93 | 0.036 | 234 | 4 | 10.2 | f12a, 0.017 | 0.006 | 0.011 |
| dome-16 | 0.863 | 0.526 | 188 | 6 | 17.2 | f16a, 0.005 | 0.006 | 0.022 |
| dome-5 | 0.082 | 0.035 | 229 | 4 | 6.8 | f5a, 0.017 | 0.012 | 0.023 |
| dome-8 | 0.788 | 0.092 | 214 | 5 | 11.5 | - | 0.005 | 0.02 |
| letter-25 | 0.261 | 0.0 | 206 | 3 | 5.4 | - | 0.006 | 0.007 |
| letter-25-second | 0.266 | 0.0 | 230 | 2 | 1.9 | - | 0.002 | 0.003 |
| letter-26 | 0.33 | 0.0 | 206 | 3 | 6.4 | - | 0.006 | 0.009 |
| letter-26-second | 0.335 | 0.0 | 230 | 2 | 2.7 | - | 0.002 | 0.003 |
| letter-27 | 0.397 | 0.0 | 209 | 3 | 6.2 | - | 0.006 | 0.008 |
| letter-27-second | 0.402 | 0.0 | 228 | 2 | 1.7 | - | 0.001 | 0.002 |
| letter-28 | 0.465 | 0.0 | 208 | 3 | 4.5 | - | 0.006 | 0.009 |
| letter-28-second | 0.469 | 0.0 | 228 | 2 | 2.3 | - | 0.002 | 0.003 |
| letter-29 | 0.537 | 0.0 | 210 | 3 | 6.4 | - | 0.006 | 0.007 |
| letter-29-second | 0.539 | 0.0 | 223 | 2 | 3.1 | - | 0.004 | 0.009 |
| letter-30 | 0.601 | 0.0 | 209 | 3 | 5.1 | - | 0.006 | 0.01 |
| letter-30-second | 0.604 | 0.0 | 235 | 2 | 0.4 | - | 0.006 | 0.012 |
| letter-31 | 0.668 | 0.0 | 209 | 3 | 5.9 | - | 0.009 | 0.035 |
| letter-31-second | 0.671 | 0.0 | 230 | 2 | 0.1 | - | 0.005 | 0.013 |
| letter-32 | 0.737 | 0.0 | 209 | 3 | 6.4 | - | 0.006 | 0.009 |
| letter-32-second | 0.739 | 0.0 | 231 | 2 | 0.5 | - | 0.003 | 0.007 |
| lock-switch-38 | 0.077 | 0.515 | 124 | 3 | 5.9 | - | 0.015 | 0.031 |
| lock-switch-39 | 0.088 | 0.485 | 121 | 3 | 2.8 | - | 0.002 | 0.006 |
| lock-switch-40 | 0.104 | 0.463 | 130 | 3 | 2.1 | - | 0.004 | 0.009 |
| ramp-switch-30 | 0.1 | 0.077 | 228 | 5 | 18.9 | - | 0.012 | 0.04 |
| sign-15 | 0.087 | 0.299 | 195 | 5 | 24.0 | - | 0.005 | 0.01 |
| sign-46 | 0.815 | 0.261 | 174 | 4 | 2.8 | - | 0.003 | 0.009 |
| sign-47 | 0.874 | 0.264 | 173 | 4 | 5.0 | - | 0.005 | 0.01 |
| sign-48 | 0.94 | 0.269 | 173 | 4 | 6.1 | - | 0.004 | 0.011 |
| sign-56 | 0.137 | 0.282 | 183 | 6 | 14.2 | - | 0.004 | 0.019 |
| sign-60 | 0.184 | 0.264 | 167 | 6 | 16.0 | - | 0.008 | 0.017 |
| spinner-28 | 0.655 | 0.178 | 55 | 7 | 5.4 | sw28, 0.005 | 0.003 | 0.017 |
| target-25 | 0.799 | 0.505 | 28 | 5 | 8.7 | SW25, 0.011 | 0.003 | 0.016 |
| target-26 | 0.802 | 0.535 | 29 | 5 | 7.1 | SW26, 0.011 | 0.003 | 0.006 |
| target-27 | 0.802 | 0.563 | 33 | 5 | 10.9 | SW27, 0.013 | 0.003 | 0.008 |
| target-33 | 0.157 | 0.578 | 39 | 3 | 8.5 | - | 0.009 | 0.028 |
| target-34 | 0.159 | 0.55 | 32 | 5 | 18.1 | - | 0.005 | 0.012 |
| target-35 | 0.165 | 0.525 | 33 | 5 | 9.3 | SW35, 0.019 | 0.005 | 0.009 |
| target-36 | 0.169 | 0.498 | 32 | 5 | 9.9 | SW36, 0.018 | 0.002 | 0.01 |
| target-37 | 0.175 | 0.472 | 30 | 5 | 5.8 | SW37, 0.016 | 0.005 | 0.017 |
| target-41 | 0.405 | 0.261 | 29 | 5 | 2.3 | SW41, 0.003 | 0.003 | 0.006 |
| target-42 | 0.465 | 0.254 | 28 | 5 | 1.2 | SW42, 0.006 | 0.002 | 0.005 |
| target-43 | 0.522 | 0.244 | 25 | 5 | 7.1 | SW43, 0.006 | 0.003 | 0.013 |

The last two columns say how far a part can lie from its recorded place. Both try every lens. The first moves all reads the worst way at once, by the largest difference between two readers, or by one pixel where the part was read once; the second takes the readers' own points in every mixture, so a part that was read once only feels the lenses.

The focal lengths tried, in lengths of each photograph's long side: `ad-174543-11` 0.851 to 0.87; `ad-213493-5` 0.77 to 0.785; `post-8205105-13` 0.693 to 0.714; `post-4803964-3` 0.798 to 0.825; `post-4803964-2` 0.801 to 0.815; `post-4803971-11` 0.804 to 0.825; `post-4803971-10` 0.809 to 0.836; `ipdb-126-50673` 1.156 to 1.502; `ad-213493-11` 0.775 to 0.788; `post-8205105-11` 0.724 to 0.757; `post-8205105-12` 0.694 to 0.72. A range ends where the residual of the controls has grown by 10 %, or at the edge of the ordinary lenses.

### The letters of the back panel, from two sets of photographs

| Lamp | First set, x | Second set, x | Apart | Apart for every mixture of the readers |
| ---: | ---: | ---: | ---: | ---: |
| 25 | 0.261 | 0.266 | 0.005 | 0.008 |
| 26 | 0.33 | 0.335 | 0.005 | 0.007 |
| 27 | 0.397 | 0.402 | 0.005 | 0.006 |
| 28 | 0.465 | 0.469 | 0.004 | 0.005 |
| 29 | 0.537 | 0.539 | 0.002 | 0.004 |
| 30 | 0.601 | 0.604 | 0.003 | 0.006 |
| 31 | 0.668 | 0.671 | 0.003 | 0.006 |
| 32 | 0.737 | 0.739 | 0.002 | 0.005 |

No machine is in both sets.

Placements:

- `placement.lamp-15` (0.087, 0.299): the middle of the words SKILL SHOT on the box over the ramp's mouth; the bulb stands behind them; 195 units above the board, from 5 photographs through cameras; it moves by at most 0.005 with the lenses and the readers.
- `placement.lamp-25` (0.261, 0.0): the middle of the letter D, number 1 of the eight on the back panel, which the lamp lights from behind; 206 units above the board, from 3 photographs through cameras; it moves by at most 0.002 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.266 instead of 0.261. The panel stands on the rear edge of the board, so y is 0.
- `placement.lamp-26` (0.33, 0.0): the middle of the letter E, number 2 of the eight on the back panel, which the lamp lights from behind; 206 units above the board, from 3 photographs through cameras; it moves by at most 0.002 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.335 instead of 0.33. The panel stands on the rear edge of the board, so y is 0.
- `placement.lamp-27` (0.397, 0.0): the middle of the letter L, number 3 of the eight on the back panel, which the lamp lights from behind; 209 units above the board, from 3 photographs through cameras; it moves by at most 0.002 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.402 instead of 0.397. The panel stands on the rear edge of the board, so y is 0.
- `placement.lamp-28` (0.465, 0.0): the middle of the letter O, number 4 of the eight on the back panel, which the lamp lights from behind; 208 units above the board, from 3 photographs through cameras; it moves by at most 0.001 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.469 instead of 0.465. The panel stands on the rear edge of the board, so y is 0.
- `placement.lamp-29` (0.537, 0.0): the middle of the letter R, number 5 of the eight on the back panel, which the lamp lights from behind; 210 units above the board, from 3 photographs through cameras; it moves by at most 0.001 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.539 instead of 0.537. The panel stands on the rear edge of the board, so y is 0.
- `placement.lamp-30` (0.601, 0.0): the middle of the letter E, number 6 of the eight on the back panel, which the lamp lights from behind; 209 units above the board, from 3 photographs through cameras; it moves by at most 0.002 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.604 instead of 0.601. The panel stands on the rear edge of the board, so y is 0.
- `placement.lamp-31` (0.668, 0.0): the middle of the letter A, number 7 of the eight on the back panel, which the lamp lights from behind; 209 units above the board, from 3 photographs through cameras; it moves by at most 0.003 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.671 instead of 0.668. The panel stands on the rear edge of the board, so y is 0.
- `placement.lamp-32` (0.737, 0.0): the middle of the letter N, number 8 of the eight on the back panel, which the lamp lights from behind; 209 units above the board, from 3 photographs through cameras; it moves by at most 0.002 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.739 instead of 0.737. The panel stands on the rear edge of the board, so y is 0.
- `placement.lamp-46` (0.815, 0.261): the middle of the words LEFT RAMP SKILL SHOT on the box over the ramp's mouth; the bulb stands behind them; 174 units above the board, from 4 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `placement.lamp-47` (0.874, 0.264): the middle of the words TWIN 2015 JACKPOT on the box over the ramp's mouth; the bulb stands behind them; 173 units above the board, from 4 photographs through cameras; it moves by at most 0.005 with the lenses and the readers.
- `placement.lamp-48` (0.94, 0.269): the middle of the words UNLIMITED MILLIONS on the box over the ramp's mouth; the bulb stands behind them; 173 units above the board, from 4 photographs through cameras; it moves by at most 0.004 with the lenses and the readers.
- `placement.lamp-56` (0.137, 0.282): the middle of the words TWIN 1885 JACKPOT on the box over the ramp's mouth; the bulb stands behind them; 183 units above the board, from 6 photographs through cameras; it moves by at most 0.004 with the lenses and the readers.
- `placement.lamp-60` (0.184, 0.264): the middle of the words UNLIMITED MILLIONS on the box over the ramp's mouth; the bulb stands behind them; 167 units above the board, from 6 photographs through cameras; it moves by at most 0.008 with the lenses and the readers.
- `placement.solenoid-5` (0.082, 0.035): the cap of the amber dome in the rear left corner. The other bulbs of this drive are in the back box; 229 units above the board, from 4 photographs through cameras; it moves by at most 0.012 with the lenses and the readers, and the object `f5a` of the table lies 0.017 away.
- `placement.solenoid-8` (0.788, 0.092): the cap of the clear dome behind the clock tower. The other bulbs of this drive are in the back box; 214 units above the board, from 5 photographs through cameras; it moves by at most 0.005 with the lenses and the readers.
- `placement.solenoid-12` (0.93, 0.036): the cap of the red dome in the rear right corner. The other bulbs of this drive are in the back box; 234 units above the board, from 4 photographs through cameras; it moves by at most 0.006 with the lenses and the readers, and the object `f12a` of the table lies 0.017 away.
- `placement.solenoid-16` (0.863, 0.526): the cap of the red dome beside the DOC targets. The other bulbs of this drive are in the back box; 188 units above the board, from 6 photographs through cameras; it moves by at most 0.006 with the lenses and the readers, and the object `f16a` of the table lies 0.005 away.
- `placement.switch-25` (0.799, 0.505): the middle of the target's face; 28 units above the board, from 5 photographs through cameras; it moves by at most 0.003 with the lenses and the readers, and the object `SW25` of the table lies 0.011 away.
- `placement.switch-26` (0.802, 0.535): the middle of the target's face; 29 units above the board, from 5 photographs through cameras; it moves by at most 0.003 with the lenses and the readers, and the object `SW26` of the table lies 0.011 away.
- `placement.switch-27` (0.802, 0.563): the middle of the target's face; 33 units above the board, from 5 photographs through cameras; it moves by at most 0.003 with the lenses and the readers, and the object `SW27` of the table lies 0.013 away.
- `placement.switch-28` (0.655, 0.178): the middle of the spinner's plate; 55 units above the board, from 7 photographs through cameras; it moves by at most 0.003 with the lenses and the readers, and the object `sw28` of the table lies 0.005 away.
- `placement.switch-30` (0.1, 0.077): the switch on the left branch of the ramp, in the rear left corner; 228 units above the board, from 5 photographs through cameras; it moves by at most 0.012 with the lenses and the readers.
- `placement.switch-33` (0.157, 0.578): the middle of the target's face; 39 units above the board, from 3 photographs through cameras; it moves by at most 0.009 with the lenses and the readers.
- `placement.switch-34` (0.159, 0.55): the middle of the target's face; 32 units above the board, from 5 photographs through cameras; it moves by at most 0.005 with the lenses and the readers.
- `placement.switch-35` (0.165, 0.525): the middle of the target's face; 33 units above the board, from 5 photographs through cameras; it moves by at most 0.005 with the lenses and the readers, and the object `SW35` of the table lies 0.019 away.
- `placement.switch-36` (0.169, 0.498): the middle of the target's face; 32 units above the board, from 5 photographs through cameras; it moves by at most 0.002 with the lenses and the readers, and the object `SW36` of the table lies 0.018 away.
- `placement.switch-37` (0.175, 0.472): the middle of the target's face; 30 units above the board, from 5 photographs through cameras; it moves by at most 0.005 with the lenses and the readers, and the object `SW37` of the table lies 0.016 away.
- `placement.switch-38` (0.077, 0.515): the switch beside the wire ramp, at the place of one locked ball; 124 units above the board, from 3 photographs through cameras; it moves by at most 0.015 with the lenses and the readers.
- `placement.switch-39` (0.088, 0.485): the switch beside the wire ramp, at the place of one locked ball; 121 units above the board, from 3 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `placement.switch-40` (0.104, 0.463): the switch beside the wire ramp, at the place of one locked ball; 130 units above the board, from 3 photographs through cameras; it moves by at most 0.004 with the lenses and the readers.
- `placement.switch-41` (0.405, 0.261): the middle of the target's face; 29 units above the board, from 5 photographs through cameras; it moves by at most 0.003 with the lenses and the readers, and the object `SW41` of the table lies 0.003 away.
- `placement.switch-42` (0.465, 0.254): the middle of the target's face; 28 units above the board, from 5 photographs through cameras; it moves by at most 0.002 with the lenses and the readers, and the object `SW42` of the table lies 0.006 away.
- `placement.switch-43` (0.522, 0.244): the middle of the target's face; 25 units above the board, from 5 photographs through cameras; it moves by at most 0.003 with the lenses and the readers, and the object `SW43` of the table lies 0.006 away.

For comparison:

- The eight letters of the back panel are placed twice, by photographs of different machines, and the two places are compared along the panel. The table's lights `l25d` to `l32d` lie within 0.006 of the first places.

Not used:

- Reads on which the two readers differ by more than 32 pixels: the readers took different parts of the picture for the same thing.
- The reads of the left sign on `post-8205105-13`, of the right sign on `post-4803964-3`, of targets 33 to 37 on some photographs and of the two rear domes on one each: they do not meet the reads of the other photographs at one place, so they were left out.

## Places that are not confirmed

| Placement | x | y | What |
| --- | ---: | ---: | --- |
| `placement.solenoid-6-3` | 0.12 | 0.0 | the inner and the outer bulb at the left end of the back panel |
| `placement.solenoid-6-4` | 0.02 | 0.0 | the inner and the outer bulb at the left end of the back panel |
| `placement.solenoid-9-3` | 0.795 | 0.0 | the inner and the outer bulb at the right end of the back panel |
| `placement.solenoid-9-4` | 0.852 | 0.0 | the inner and the outer bulb at the right end of the back panel |
| `placement.solenoid-11-26` | 0.55 | 0.0 | the socket at the middle of the board's rear edge |
| `placement.switch-31` | 0.823 | 0.023 | the switch on the right branch of the ramp, in the rear right corner, from 4 photographs through cameras |

## What is missing

No source shows where the fourth bulb of output 7 is. The right ramp switch, four flash bulbs on the back panel and one illumination socket at the rear edge are seen, but nothing confirms their places. Resolution path: An owner's look at the bulb outside the back box that flashes in the coil test as FLASHER TOP CENT; a photograph of the back panel's rear side from straight behind; two photographs of the right ramp switch with the board's rear corners; a photograph of the board's rear edge with the back panel removed.
