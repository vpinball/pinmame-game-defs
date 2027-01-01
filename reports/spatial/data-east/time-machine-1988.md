# Time Machine (Data East 1988) spatial audit

18 switches, 49 lamps and 19 coils have one placement each, except `coil.driver-11` with 31 and `coil.driver-12` with 2 and `coil.driver-13` with 2 and `coil.driver-14` with 2 and `coil.driver-15` with 2 and `coil.driver-5` with 4 and `coil.driver-6` with 4 and `coil.driver-7` with 4 and `coil.driver-8` with 2 and `coil.driver-9` with 2 and `switch.matrix-21` with 2 and `switch.matrix-22` with 2, 133 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a picture of the whole board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Every picture was read from enlarged, gridded tiles by readers who were given neutral names and descriptions of the features to look for, and neither the table positions nor another reader's result.

The features were first read once on each picture. Those that this census did not settle (the front end of the board, the trough, the sockets below the hot dog inserts, the holes in the corners, the cup of the Super VUK, the lock coil and the lamp holes that wires cover) were read again by two readers from new crops, whose middle was moved at random; their mean is used where they agree. On the undersides the census names only kinds of parts (window, slot, hole), so each was paired with the nearest feature of its kind on the fitted picture. Inserts 19, 45, 57 and 58 are measured on photographs and not on the table's playfield picture, because the picture shows no clean edge for them or a read of it took a neighbour. The windows of inserts 44 and 47 are long, so their three sockets are read one by one from below.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-top-a` | a bare board from above, the whole of it | 55 | 0.0059 | 0.0063 |
| `bare-top-b` | another bare board from above | 46 | 0.0058 | 0.0064 |
| `bare-top-c` | the middle and front of a third bare board from above, a smaller picture | 38 | 0.0054 | 0.0058 |
| `playfield-picture` | the retained table's playfield picture TMPlayfield.webp | frame | - | - |
| `underside-a` | a wired board from below | 26 | 0.006 | 0.0065 |
| `underside-b` | another wired board from below | 28 | 0.0055 | 0.009 |
| `underside-c` | the board of `bare-top-a` from below | 26 | 0.0063 | 0.0088 |

## Projections

- `lamp.matrix-9.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-10.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-11.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-12.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-13.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-14.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-15.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-16.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-17.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-18.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-19.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-20.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-21.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-22.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-23.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-24.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-31.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-32.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-33.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-34.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-35.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-36.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-37.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-38.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-39.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-40.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-41.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-42.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-43.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-44.placement-1`: the middle one of the three sockets below the long hot dog insert.
- `lamp.matrix-45.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-46.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-47.placement-1`: the middle one of the three sockets below the long hot dog insert.
- `lamp.matrix-48.placement-1`: the large insert; its two bulbs stand in sockets below it.
- `lamp.matrix-49.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-50.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-51.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-52.placement-1`: the pop bumper's centre; the bulb is under its cap.
- `lamp.matrix-53.placement-1`: the pop bumper's centre; the bulb is under its cap.
- `lamp.matrix-54.placement-1`: the pop bumper's centre; the bulb is under its cap.
- `lamp.matrix-55.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-56.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-57.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-58.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-59.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-60.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-61.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-63.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-64.placement-1`: the insert; its bulb stands in a socket below it.
- `coil.driver-5.placement-1`: three lamps of the row of ten below the floor of the centre ramp, counted from the rear (3, 6 and 9), then the STARWARP insert, which it shares with lamp 48 and output 6.
- `coil.driver-5.placement-2`: three lamps of the row of ten below the floor of the centre ramp, counted from the rear (3, 6 and 9), then the STARWARP insert, which it shares with lamp 48 and output 6.
- `coil.driver-5.placement-3`: three lamps of the row of ten below the floor of the centre ramp, counted from the rear (3, 6 and 9), then the STARWARP insert, which it shares with lamp 48 and output 6.
- `coil.driver-5.placement-4`: three lamps of the row of ten below the floor of the centre ramp, counted from the rear (3, 6 and 9), then the STARWARP insert, which it shares with lamp 48 and output 6.
- `coil.driver-6.placement-1`: three lamps of the row of ten below the floor of the centre ramp, counted from the rear (2, 5 and 8), then the STARWARP insert, which it shares with lamp 48 and output 5.
- `coil.driver-6.placement-2`: three lamps of the row of ten below the floor of the centre ramp, counted from the rear (2, 5 and 8), then the STARWARP insert, which it shares with lamp 48 and output 5.
- `coil.driver-6.placement-3`: three lamps of the row of ten below the floor of the centre ramp, counted from the rear (2, 5 and 8), then the STARWARP insert, which it shares with lamp 48 and output 5.
- `coil.driver-6.placement-4`: three lamps of the row of ten below the floor of the centre ramp, counted from the rear (2, 5 and 8), then the STARWARP insert, which it shares with lamp 48 and output 5.
- `coil.driver-7.placement-1`: four lamps of the row of ten below the floor of the centre ramp, counted from the rear (1, 4, 7 and 10).
- `coil.driver-7.placement-2`: four lamps of the row of ten below the floor of the centre ramp, counted from the rear (1, 4, 7 and 10).
- `coil.driver-7.placement-3`: four lamps of the row of ten below the floor of the centre ramp, counted from the rear (1, 4, 7 and 10).
- `coil.driver-7.placement-4`: four lamps of the row of ten below the floor of the centre ramp, counted from the rear (1, 4, 7 and 10).
- `coil.driver-8.placement-1`: the two sockets at the ends of the long hot dog insert, the rear one first; lamp 47 stands between them.
- `coil.driver-8.placement-2`: the two sockets at the ends of the long hot dog insert, the rear one first; lamp 47 stands between them.
- `coil.driver-9.placement-1`: the two sockets at the ends of the long hot dog insert, the rear one first; lamp 44 stands between them.
- `coil.driver-9.placement-2`: the two sockets at the ends of the long hot dog insert, the rear one first; lamp 44 stands between them.
- `coil.driver-11.placement-1`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-2`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-3`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-4`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-5`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-6`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-7`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-8`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-9`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-10`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-11`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-12`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-13`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-14`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-15`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-16`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-17`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-18`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-19`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-20`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-21`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-22`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-23`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-24`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-25`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-26`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-27`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-28`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-29`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-30`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-11.placement-31`: the 31 holes in the board that carry a socket of the general illumination.
- `coil.driver-12.placement-1`: the inserts of lamps 63 and 39, in that order; below each the socket of the flash lamp stands beside the one of the lamp on a printed board.
- `coil.driver-12.placement-2`: the inserts of lamps 63 and 39, in that order; below each the socket of the flash lamp stands beside the one of the lamp on a printed board.
- `coil.driver-13.placement-1`: the inserts of lamps 64 and 40, in that order; below each the socket of the flash lamp stands beside the one of the lamp on a printed board.
- `coil.driver-13.placement-2`: the inserts of lamps 64 and 40, in that order; below each the socket of the flash lamp stands beside the one of the lamp on a printed board.
- `coil.driver-14.placement-1`: the inserts of lamps 56 and 32, in that order; below each the socket of the flash lamp stands beside the one of the lamp on a printed board.
- `coil.driver-14.placement-2`: the inserts of lamps 56 and 32, in that order; below each the socket of the flash lamp stands beside the one of the lamp on a printed board.
- `coil.driver-15.placement-1`: the inserts of lamps 55 and 31, in that order; below each the socket of the flash lamp stands beside the one of the lamp on a printed board.
- `coil.driver-15.placement-2`: the inserts of lamps 55 and 31, in that order; below each the socket of the flash lamp stands beside the one of the lamp on a printed board.
- `coil.driver-16.placement-1`: the slot of the lane's rollover. The kickback stands in front of it, at the foot of the lane, and throws the ball back up the lane over it.
- `coil.driver-17.placement-1`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-18.placement-1`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-19.placement-1`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-20.placement-1`: the slot of the slingshot's arm; the coil hangs below the board.
- `coil.driver-21.placement-1`: the slot of the slingshot's arm; the coil hangs below the board.
- `coil.driver-26.placement-1`: the front position of the trough, from which the coil throws the ball into the shooter lane.
- `coil.driver-27.placement-1`: the cup in which the ball rests; the coil stands below it.
- `coil.driver-28.placement-1`: the coil of the ball lock, which stands at the left edge beside the wireform.
- `switch.matrix-11.placement-1`: the switch in the ball trough below the board.
- `switch.matrix-12.placement-1`: the switch in the ball trough below the board.
- `switch.matrix-13.placement-1`: the switch in the ball trough below the board.
- `switch.matrix-14.placement-1`: the slot of the rollover's wire.
- `switch.matrix-17.placement-1`: the slot of the rollover's wire.
- `switch.matrix-18.placement-1`: the slot of the rollover's wire.
- `switch.matrix-19.placement-1`: the slot of the rollover's wire.
- `switch.matrix-20.placement-1`: the slot of the rollover's wire.
- `switch.matrix-21.placement-1`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-21.placement-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-22.placement-1`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-22.placement-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-25.placement-1`: the slot of the rollover's wire.
- `switch.matrix-26.placement-1`: the slot of the rollover's wire.
- `switch.matrix-27.placement-1`: the slot of the rollover's wire.
- `switch.matrix-31.placement-1`: the round hole of the star rollover, whose button stands in it.
- `switch.matrix-45.placement-1`: the cup of the Super Vertical Up Kicker, whose switch stands at its side below the board.
- `switch.matrix-46.placement-1`: the pop bumper's centre.
- `switch.matrix-47.placement-1`: the pop bumper's centre.
- `switch.matrix-48.placement-1`: the pop bumper's centre.

## Extrapolated placements

- `lamp.matrix-36.placement-1`: extrapolated from photographs of two boards that agree within 0.0004 (bare-top-a: 0.0091 beyond its controls, 3 controls held out over 0.0268, worst error 0.0031; bare-top-b: 0.0095 beyond its controls, 3 controls held out over 0.0268, worst error 0.0066).
- `lamp.matrix-49.placement-1`: extrapolated from photographs of two boards that agree within 0.0035 (bare-top-a: 0.0162 beyond its controls, 3 controls held out over 0.0806, worst error 0.0066; bare-top-b: 0.0687 beyond its controls, 3 controls held out over 0.1528, worst error 0.0062).
- `lamp.matrix-50.placement-1`: extrapolated from photographs of two boards that agree within 0.0034 (bare-top-a: 0.0119 beyond its controls, 2 controls held out over 0.0792, worst error 0.0063; bare-top-b: 0.0754 beyond its controls, 3 controls held out over 0.1528, worst error 0.0062).
- `lamp.matrix-51.placement-1`: extrapolated from photographs of two boards that agree within 0.0057 (bare-top-a: 0.0574 beyond its controls, 2 controls held out over 0.1698, worst error 0.0072; bare-top-b: 0.0853 beyond its controls, 6 controls held out over 0.1754, worst error 0.0081).
- `lamp.matrix-57.placement-1`: extrapolated from photographs of two boards that agree within 0.005 (bare-top-a: 0 beyond its controls, largest leave-one-out error 0.0063; underside-a: 0.1139 beyond its controls, 3 controls held out over 0.2366, worst error 0.0062).
- `coil.driver-6.placement-1`: extrapolated from photographs of two boards that agree within 0.0035 (bare-top-a: 0.0154 beyond its controls, 2 controls held out over 0.0816, worst error 0.0017; bare-top-b: 0.0154 beyond its controls, 2 controls held out over 0.0868, worst error 0.0048).
- `coil.driver-7.placement-1`: extrapolated from photographs of two boards that agree within 0.0046 (bare-top-a: 0.0236 beyond its controls, 3 controls held out over 0.0818, worst error 0.0069; bare-top-b: 0.0301 beyond its controls, 2 controls held out over 0.1122, worst error 0.0068).
- `coil.driver-11.placement-1`: extrapolated from photographs of two boards that agree within 0.0046 (bare-top-a: 0.054 beyond its controls, 4 controls held out over 0.1132, worst error 0.0031; bare-top-b: 0.054 beyond its controls, 4 controls held out over 0.1509, worst error 0.0075).
- `coil.driver-11.placement-2`: extrapolated from photographs of two boards that agree within 0.0053 (bare-top-a: 0.0491 beyond its controls, 8 controls held out over 0.1208, worst error 0.0072; bare-top-b: 0.0575 beyond its controls, 3 controls held out over 0.1528, worst error 0.0062).
- `coil.driver-11.placement-3`: extrapolated from photographs of two boards that agree within 0.0044 (bare-top-a: 0.0409 beyond its controls, 4 controls held out over 0.0818, worst error 0.0069; bare-top-b: 0.0653 beyond its controls, 3 controls held out over 0.1528, worst error 0.0062).
- `coil.driver-11.placement-4`: extrapolated from photographs of two boards that agree within 0.004 (bare-top-a: 0.0739 beyond its controls, 10 controls held out over 0.1784, worst error 0.0037; bare-top-b: 0.0739 beyond its controls, 6 controls held out over 0.1509, worst error 0.0074).
- `coil.driver-11.placement-5`: extrapolated from photographs of two boards that agree within 0.0022 (bare-top-a: 0.0604 beyond its controls, 8 controls held out over 0.1469, worst error 0.003; bare-top-b: 0.0604 beyond its controls, 7 controls held out over 0.1509, worst error 0.0078).
- `coil.driver-11.placement-6`: extrapolated from photographs of two boards that agree within 0.0025 (bare-top-a: 0.0396 beyond its controls, 5 controls held out over 0.1044, worst error 0.0032; bare-top-b: 0.0396 beyond its controls, 5 controls held out over 0.1044, worst error 0.0069).
- `coil.driver-11.placement-7`: extrapolated from photographs of two boards that agree within 0.0011 (bare-top-a: 0.0125 beyond its controls, 3 controls held out over 0.0259, worst error 0.0031; bare-top-b: 0.0131 beyond its controls, 4 controls held out over 0.0268, worst error 0.0066).
- `coil.driver-11.placement-8`: extrapolated from photographs of two boards that agree within 0.001 (bare-top-a: 0.0743 beyond its controls, 10 controls held out over 0.1784, worst error 0.0037; bare-top-b: 0.075 beyond its controls, 7 controls held out over 0.1509, worst error 0.0078).
- `coil.driver-11.placement-14`: extrapolated from photographs of two boards that agree within 0.0066 (bare-top-a: 0 beyond its controls, largest leave-one-out error 0.0063; bare-top-b: 0.0508 beyond its controls, 2 controls held out over 0.1409, worst error 0.0055).
- `coil.driver-11.placement-15`: extrapolated from photographs of two boards that agree within 0.0058 (bare-top-a: 0.0239 beyond its controls, 2 controls held out over 0.1698, worst error 0.0061; bare-top-b: 0.0989 beyond its controls, 8 controls held out over 0.2852, worst error 0.011).
- `coil.driver-11.placement-16`: extrapolated from photographs of two boards that agree within 0.0058 (bare-top-a: 0.0561 beyond its controls, 2 controls held out over 0.1698, worst error 0.0061; bare-top-b: 0.1573 beyond its controls, 9 controls held out over 0.3256, worst error 0.0165).
- `coil.driver-11.placement-17`: extrapolated from photographs of two boards that agree within 0.0049 (bare-top-a: 0.0245 beyond its controls, 2 controls held out over 0.1698, worst error 0.0061; bare-top-b: 0.1303 beyond its controls, 8 controls held out over 0.2852, worst error 0.011).
- `coil.driver-11.placement-18`: extrapolated from photographs of two boards that agree within 0.0061 (bare-top-a: 0.0029 beyond its controls, 2 controls held out over 0.1698, worst error 0.0061; bare-top-b: 0.1384 beyond its controls, 8 controls held out over 0.2852, worst error 0.011).
- `coil.driver-11.placement-21`: extrapolated from photographs of two boards that agree within 0.0032 (bare-top-a: 0 beyond its controls, largest leave-one-out error 0.0063; bare-top-b: 0.0613 beyond its controls, 5 controls held out over 0.1829, worst error 0.0078).
- `coil.driver-11.placement-22`: extrapolated from photographs of two boards that agree within 0.0017 (bare-top-a: 0.024 beyond its controls, 5 controls held out over 0.1044, worst error 0.0032; bare-top-b: 0.0246 beyond its controls, 5 controls held out over 0.1044, worst error 0.0069).
- `coil.driver-11.placement-23`: extrapolated from photographs of two boards that agree within 0.0028 (bare-top-a: 0.018 beyond its controls, 5 controls held out over 0.1044, worst error 0.0032; bare-top-b: 0.0203 beyond its controls, 5 controls held out over 0.1044, worst error 0.0069).
- `coil.driver-11.placement-24`: extrapolated from photographs of two boards that agree within 0.002 (bare-top-a: 0 beyond its controls, largest leave-one-out error 0.0063; bare-top-b: 0.0302 beyond its controls, 3 controls held out over 0.0725, worst error 0.0061).
- `coil.driver-11.placement-25`: extrapolated from photographs of two boards that agree within 0.0013 (bare-top-a: 0 beyond its controls, largest leave-one-out error 0.0063; bare-top-b: 0.0039 beyond its controls, 2 controls held out over 0.0405, worst error 0.0043).
- `coil.driver-11.placement-31`: extrapolated from photographs of two boards that agree within 0.0112 (bare-top-a: 0.0249 beyond its controls, 2 controls held out over 0.0771, worst error 0.0043; bare-top-b: 0.0249 beyond its controls, 2 controls held out over 0.0771, worst error 0.0058).
- `coil.driver-16.placement-1`: extrapolated from photographs of two boards that agree within 0.0005 (bare-top-a: 0.0939 beyond its controls, 11 controls held out over 0.1989, worst error 0.0075; bare-top-b: 0.0941 beyond its controls, 11 controls held out over 0.1989, worst error 0.0066).
- `coil.driver-26.placement-1`: extrapolated from photographs of two boards that agree within 0.0067 (underside-a: 0.1372 beyond its controls, 10 controls held out over 0.2916, worst error 0.0143; underside-b: 0.1395 beyond its controls, 6 controls held out over 0.4293, worst error 0.006).
- `coil.driver-27.placement-1`: extrapolated from photographs of two boards that agree within 0.0053 (underside-b: 0.0452 beyond its controls, 3 controls held out over 0.2666, worst error 0.0042; bare-top-a: 0 beyond its controls, largest leave-one-out error 0.0063).
- `coil.driver-28.placement-1`: extrapolated from photographs of two boards that agree within 0.0114 (bare-top-c: 0.1206 beyond its controls, 13 controls held out over 0.3073, worst error 0.0078; bare-top-a: 0.0333 beyond its controls, 5 controls held out over 0.1044, worst error 0.0032).
- `switch.matrix-11.placement-1`: extrapolated from photographs of two boards that agree within 0.0068 (underside-a: 0.1426 beyond its controls, 10 controls held out over 0.2916, worst error 0.0143; underside-b: 0.1444 beyond its controls, 6 controls held out over 0.4293, worst error 0.006).
- `switch.matrix-12.placement-1`: extrapolated from photographs of two boards that agree within 0.0046 (underside-a: 0.1294 beyond its controls, 10 controls held out over 0.2916, worst error 0.0143; underside-b: 0.1339 beyond its controls, 6 controls held out over 0.4293, worst error 0.006).
- `switch.matrix-13.placement-1`: extrapolated from photographs of two boards that agree within 0.0067 (underside-a: 0.1372 beyond its controls, 10 controls held out over 0.2916, worst error 0.0143; underside-b: 0.1395 beyond its controls, 6 controls held out over 0.4293, worst error 0.006).
- `switch.matrix-14.placement-1`: extrapolated from photographs of two boards that agree within 0.0044 (bare-top-a: 0.1707 beyond its controls, 16 controls held out over 0.3715, worst error 0.0063; bare-top-b: 0.1719 beyond its controls, 15 controls held out over 0.3929, worst error 0.0066).
- `switch.matrix-17.placement-1`: extrapolated from photographs of two boards that agree within 0.0005 (bare-top-a: 0.0939 beyond its controls, 11 controls held out over 0.1989, worst error 0.0075; bare-top-b: 0.0941 beyond its controls, 11 controls held out over 0.1989, worst error 0.0066).
- `switch.matrix-19.placement-1`: extrapolated from photographs of two boards that agree within 0.0058 (bare-top-a: 0.0613 beyond its controls, 2 controls held out over 0.1639, worst error 0.0041; bare-top-b: 0.0626 beyond its controls, 2 controls held out over 0.1897, worst error 0.0047).
- `switch.matrix-45.placement-1`: extrapolated from photographs of two boards that agree within 0.0053 (underside-b: 0.0452 beyond its controls, 3 controls held out over 0.2666, worst error 0.0042; bare-top-a: 0 beyond its controls, largest leave-one-out error 0.0063).

## The outhole, the parts above and below the board, and the back panel

29 more placements, all `validated`. Two are at the outhole, which the register measures just beyond the board's front edge. The others come from photographs through cameras: 26 photographs of 18 machines. A part must stay within 0.02 of its place for every mixture of the readers' reads and every lens that the controls allow; a legend on the back panel must do so along the panel.

The controls were not read by eye. Each photograph from above was matched to the table's playfield picture by its printed artwork, one control was kept in each cell of the board, and matches that no camera explains were removed. The three undersides take the controls of the photo register.

The cameras use the table's own coordinates: y 0 is the rear edge of its playfield picture and y 1 the front edge. Heights are in units of a thousandth of the board's width, and a negative height is below the board.

Every part takes the place that the photographs measure. Where the table or the photo register has an object for the part, it must lie within the limit of that place. The stability figures are distances from the measured place.

The two rear domes stand over holes in the corners of the board. The register measures these holes, at (0.066, 0.033) below the red dome and (0.937, 0.030) below the yellow one, and they check the cameras. The table's flashers of the same two domes lie farther off: `Flasherlight3` at (0.041, 0.032) and `Flasherlight1` at (0.959, 0.023).

The three switches of the ball lock are read at their black bodies on the bracket at the left edge. The table's triggers 36 to 38 lie about 0.05 to the right, on the ball's track, where the levers reach.

Switch 44 hangs on the wireform below the board and is seen from below on all three undersides. They are taken from close by, so each alone fixes it poorly; any two of them put it between (0.370, 0.279) and (0.392, 0.312). The table has its trigger at (0.508, 0.318), a stand-in on the ball's way to the up-kicker.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `ad-178908-12` | machine of advertisement 178908 | 105 | 3.3 | 9.4 |
| `ad-190963-7` | machine of advertisement 190963 | 191 | 6.6 | 14.8 |
| `ad-192608-14` | machine of advertisement 192608 | 31 | 10.4 | 21.8 |
| `ad-210404-19` | machine of advertisement 210404 | 28 | 7.0 | 13.1 |
| `ad-210404-25` | machine of advertisement 210404 | 35 | 7.7 | 15.8 |
| `ad-210404-9` | machine of advertisement 210404 | 93 | 3.8 | 8.7 |
| `ad-211944-4` | machine of advertisement 211944 | 44 | 2.9 | 6.7 |
| `ad-221839-1` | machine of advertisement 221839 | 37 | 6.2 | 14.9 |
| `ad-221839-11` | machine of advertisement 221839 | 22 | 6.3 | 15.5 |
| `ad-221839-12` | machine of advertisement 221839 | 31 | 7.7 | 13.9 |
| `archive-1d1254e6cacc` | machine of gallery picture 1d12 | 17 | 3.0 | 5.6 |
| `archive-5ce71c6758b7` | machine of gallery picture 5ce7 | 73 | 2.9 | 7.1 |
| `archive-fbb1ead4bfbe` | machine of gallery picture fbb1 | 28 | 2.4 | 5.1 |
| `ipdb-2565-9656` | machine of IPDB picture 9656 | 45 | 0.9 | 2.5 |
| `post-3107898-944d` | machine of post 3107898 | 182 | 3.9 | 9.1 |
| `post-3107898-ef2e` | machine of post 3107898 | 37 | 4.5 | 9.7 |
| `post-3466499` | machine of post 3466499 | 26 | 6.5 | 10.7 |
| `post-6149642-2` | machine of post 6149642 | 66 | 1.8 | 4.1 |
| `post-6149642-3` | machine of post 6149642 | 26 | 6.3 | 13.6 |
| `post-6732280-8` | machine of post 6732280 | 103 | 3.3 | 7.9 |
| `post-6777693` | machine of post 6777693 | 108 | 2.9 | 6.9 |
| `post-6916161-5376` | machine of post 6916161 | 25 | 2.9 | 5.7 |
| `post-6916161-55d6` | machine of post 6916161 | 59 | 2.2 | 4.8 |
| `post-6916161-dfa2` | machine of post 6916161 | 172 | 3.6 | 8.4 |
| `post-8162608-1` | machine of post 8162608 | 38 | 2.9 | 6.8 |
| `post-8712787` | machine of post 8712787 | 61 | 3.0 | 7.4 |

| Part | x | y | Height | Photographs | Largest misfit, pixels | Checked by, distance | Mixed | Worst |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| dome-blue | 0.828 | 0.519 | 168 | 6 | 6.6 | Flasherlight2, 0.009 | 0.007 | 0.015 |
| dome-green | 0.08 | 0.515 | 135 | 7 | 7.9 | Flasherlight4, 0.008 | 0.01 | 0.03 |
| dome-red | 0.074 | 0.02 | 219 | 3 | 6.6 | red-dome-plug, 0.015 | 0.014 | 0.024 |
| dome-yellow | 0.924 | 0.026 | 233 | 3 | 5.8 | yellow-dome-hole, 0.013 | 0.013 | 0.016 |
| legend-100k | 0.642 | 0.0 | 157 | 3 | 3.0 | - | 0.009 | 0.018 |
| legend-100k-second | 0.637 | 0.0 | 183 | 6 | 7.5 | - | 0.011 | 0.015 |
| legend-25k | 0.527 | 0.0 | 155 | 3 | 4.4 | - | 0.012 | 0.029 |
| legend-25k-second | 0.522 | 0.0 | 186 | 3 | 3.8 | - | 0.05 | 0.079 |
| legend-50k | 0.582 | 0.0 | 156 | 3 | 4.3 | - | 0.009 | 0.018 |
| legend-50k-second | 0.571 | 0.0 | 174 | 4 | 8.4 | - | 0.021 | 0.044 |
| legend-bonus | 0.704 | 0.0 | 153 | 3 | 2.0 | - | 0.008 | 0.02 |
| legend-bonus-second | 0.697 | 0.0 | 184 | 5 | 5.6 | - | 0.011 | 0.017 |
| legend-double | 0.813 | 0.0 | 138 | 2 | 0.3 | - | 0.012 | 0.019 |
| legend-double-second | 0.803 | 0.0 | 172 | 4 | 8.8 | - | 0.018 | 0.041 |
| legend-extra | 0.755 | 0.0 | 153 | 3 | 2.3 | - | 0.008 | 0.019 |
| legend-extra-second | 0.748 | 0.0 | 192 | 5 | 5.4 | - | 0.028 | 0.038 |
| lock-switch-36 | 0.049 | 0.435 | 124 | 3 | 25.9 | - | 0.005 | 0.006 |
| lock-switch-37 | 0.042 | 0.415 | 96 | 3 | 23.0 | - | 0.005 | 0.006 |
| lock-switch-38 | 0.03 | 0.387 | 93 | 3 | 21.5 | - | 0.005 | 0.006 |
| ramp-switch-center | 0.387 | 0.097 | 135 | 3 | 2.3 | - | 0.016 | 0.03 |
| ramp-switch-left | 0.47 | 0.109 | 184 | 5 | 24.2 | - | 0.009 | 0.017 |
| ramp-switch-right | 0.869 | 0.103 | 176 | 2 | 5.9 | - | 0.01 | 0.011 |
| screw-left | 0.01 | 0.476 | 49 | 4 | 12.8 | vis8, 0.007 | 0.015 | 0.021 |
| screw-rear | 0.008 | 0.315 | 56 | 3 | 10.6 | vis30, 0.009 | 0.005 | 0.005 |
| star-32 | 0.938 | 0.251 | 6 | 5 | 18.6 | Switch32, 0.002 | 0.002 | 0.003 |
| target-33 | 0.1 | 0.571 | 14 | 2 | 3.2 | sw33, 0.008 | 0.004 | 0.006 |
| target-34 | 0.118 | 0.539 | 17 | 6 | 4.3 | sw34, 0.007 | 0.009 | 0.017 |
| target-35 | 0.141 | 0.515 | 34 | 3 | 3.8 | sw35, 0.003 | 0.009 | 0.012 |
| target-41 | 0.48 | 0.366 | 29 | 6 | 4.5 | sw41, 0.008 | 0.003 | 0.004 |
| target-42 | 0.527 | 0.385 | 28 | 6 | 4.9 | sw42, 0.008 | 0.002 | 0.003 |
| target-43 | 0.574 | 0.401 | 24 | 5 | 4.8 | sw43, 0.009 | 0.002 | 0.003 |
| target-49 | 0.777 | 0.508 | 23 | 6 | 3.8 | sw49, 0.01 | 0.002 | 0.004 |
| target-50 | 0.789 | 0.541 | 26 | 7 | 9.2 | sw50, 0.011 | 0.005 | 0.02 |
| target-51 | 0.811 | 0.565 | 13 | 6 | 5.4 | sw51, 0.007 | 0.011 | 0.035 |
| wireform-switch | 0.38 | 0.304 | -109 | 3 | 20.6 | - | 0.015 | 0.016 |

The columns Mixed and Worst say how far a part can lie from its recorded place, which is the table's or the drawing's where the camera seed names one. Both try every lens. Mixed takes the readers' own points in every mixture, so a part that was read once only feels the lenses. Worst moves all reads the worst way at once, by the largest difference between two readers, or by one pixel where the part was read once.

The focal lengths tried, in lengths of each photograph's long side: `ad-210404-9` 0.626 to 0.681; `post-3107898-944d` 0.757 to 0.816; `post-6916161-dfa2` 0.672 to 0.738; `post-6777693` 0.687 to 0.736; `post-6732280-8` 0.674 to 0.727; `post-3107898-ef2e` 0.818 to 0.849; `ad-221839-1` 1.068 to 1.191; `post-8712787` 0.628 to 0.689; `ad-178908-12` 0.697 to 0.755; `archive-fbb1ead4bfbe` 0.678 to 0.8; `ad-211944-4` 0.611 to 0.709; `post-8162608-1` 0.693 to 0.788; `archive-5ce71c6758b7` 0.957 to 1.058; `post-6916161-5376` 0.739 to 0.803; `ad-192608-14` 0.601 to 0.837; `ad-210404-25` 0.711 to 0.922; `ad-221839-11` 0.618 to 0.753; `ad-221839-12` 0.642 to 0.763; `archive-1d1254e6cacc` 0.707 to 0.812; `ipdb-2565-9656` 1.047 to 1.104; `post-6149642-2` 0.5 to 0.593; `post-6916161-55d6` 0.95 to 1.102; `ad-190963-7` 0.5 to 0.602; `post-6149642-3` 0.5 to 1.299; `ad-210404-19` 0.5 to 0.994; `post-3466499` 0.5 to 1.061. A range ends where the residual of the controls has grown by 10 %, or at the edge of the ordinary lenses.

### The legends of the back panel, from two sets of photographs

| Lamp | First set, x | Second set, x | Apart | Apart for every mixture of the readers |
| ---: | ---: | ---: | ---: | ---: |
| 25 | 0.813 | 0.803 | 0.01 | 0.019 |
| 26 | 0.755 | 0.748 | 0.007 | 0.02 |
| 27 | 0.704 | 0.697 | 0.007 | 0.015 |
| 28 | 0.642 | 0.637 | 0.005 | 0.012 |
| 29 | 0.582 | 0.571 | 0.011 | 0.018 |
| 30 | 0.527 | 0.522 | 0.005 | 0.008 |

No machine is in both sets. The two sets differ more in depth and height, which the recorded place does not use.

Placements:

- `lamp.matrix-25.placement-1` (0.813, 0.0): the middle of the legend ALL SCORES DOUBLE on the back panel, which the lamp lights from behind, 138 units above the board, from 2 photographs through cameras; it moves by at most 0.007 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.803 instead of 0.813, 0.01 apart and at most 0.019 for every mixture of the readers. The panel stands on the rear edge of the board, so y is 0.
- `lamp.matrix-26.placement-1` (0.755, 0.0): the middle of the legend EXTRA BALL on the back panel, which the lamp lights from behind, 153 units above the board, from 3 photographs through cameras; it moves by at most 0.005 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.748 instead of 0.755, 0.007 apart and at most 0.02 for every mixture of the readers. The panel stands on the rear edge of the board, so y is 0.
- `lamp.matrix-27.placement-1` (0.704, 0.0): the middle of the legend BONUS HOLD on the back panel, which the lamp lights from behind, 153 units above the board, from 3 photographs through cameras; it moves by at most 0.005 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.697 instead of 0.704, 0.007 apart and at most 0.015 for every mixture of the readers. The panel stands on the rear edge of the board, so y is 0.
- `lamp.matrix-28.placement-1` (0.642, 0.0): the middle of the legend 100K on the back panel, which the lamp lights from behind, 157 units above the board, from 3 photographs through cameras; it moves by at most 0.006 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.637 instead of 0.642, 0.005 apart and at most 0.012 for every mixture of the readers. The panel stands on the rear edge of the board, so y is 0.
- `lamp.matrix-29.placement-1` (0.582, 0.0): the middle of the legend 50K on the back panel, which the lamp lights from behind, 156 units above the board, from 3 photographs through cameras; it moves by at most 0.005 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.571 instead of 0.582, 0.011 apart and at most 0.018 for every mixture of the readers. The panel stands on the rear edge of the board, so y is 0.
- `lamp.matrix-30.placement-1` (0.527, 0.0): the middle of the legend 25K on the back panel, which the lamp lights from behind, 155 units above the board, from 3 photographs through cameras; it moves by at most 0.005 along the panel with the lenses and the readers. Photographs of other machines put it at x 0.522 instead of 0.527, 0.005 apart and at most 0.008 for every mixture of the readers. The panel stands on the rear edge of the board, so y is 0.
- `coil.driver-8.placement-3` (0.074, 0.02): the cap of the red dome in the rear left corner, 219 units above the board, from 3 photographs through cameras; it moves by at most 0.014 with the lenses and the readers, and the hole below it in the corner of the board lies 0.015 away.
- `coil.driver-8.placement-4` (0.08, 0.515): the cap of the green dome at the left edge, 135 units above the board, from 7 photographs through cameras; it moves by at most 0.01 with the lenses and the readers, and the object `Flasherlight4` of the table lies 0.008 away.
- `coil.driver-9.placement-3` (0.924, 0.026): the cap of the yellow dome in the rear right corner, 233 units above the board, from 3 photographs through cameras; it moves by at most 0.013 with the lenses and the readers, and the hole below it in the corner of the board lies 0.013 away.
- `coil.driver-9.placement-4` (0.828, 0.519): the cap of the blue dome at the right edge, 168 units above the board, from 6 photographs through cameras; it moves by at most 0.007 with the lenses and the readers, and the object `Flasherlight2` of the table lies 0.009 away.
- `coil.driver-25.placement-1` (0.533, 1.0): the outhole, at the free end of the switch's blade; the coil below it kicks the ball from there into the trough, clamped to the board's front edge: the photographs put it at y 1.015, just in front of the board, where the manual's drawings have it as well; extrapolated from photographs of two boards that agree within 0.0109 (bare-top-b: 0.1101 beyond its controls, 5 controls held out over 0.2375, worst error 0.0081; underside-b: 0.172 beyond its controls, 6 controls held out over 0.4293, worst error 0.006).
- `switch.matrix-10.placement-1` (0.533, 1.0): the free end of the switch's blade, at the outhole, clamped to the board's front edge: the photographs put it at y 1.015, just in front of the board, where the manual's drawings have it as well; extrapolated from photographs of two boards that agree within 0.0109 (bare-top-b: 0.1101 beyond its controls, 5 controls held out over 0.2375, worst error 0.0081; underside-b: 0.172 beyond its controls, 6 controls held out over 0.4293, worst error 0.006).
- `switch.matrix-28.placement-1` (0.47, 0.109): the switch at the end of the ramp, 184 units above the board, from 5 photographs through cameras; it moves by at most 0.009 with the lenses and the readers.
- `switch.matrix-29.placement-1` (0.387, 0.097): the switch at the end of the ramp, 135 units above the board, from 3 photographs through cameras; it moves by at most 0.016 with the lenses and the readers.
- `switch.matrix-30.placement-1` (0.869, 0.103): the switch at the end of the ramp, 176 units above the board, from 2 photographs through cameras; it moves by at most 0.01 with the lenses and the readers.
- `switch.matrix-32.placement-1` (0.938, 0.251): the star rollover's button, 6 units above the board, from 5 photographs through cameras; it moves by at most 0.002 with the lenses and the readers, and the object `Switch32` of the table lies 0.002 away.
- `switch.matrix-33.placement-1` (0.1, 0.571): the middle of the target's face, 14 units above the board, from 2 photographs through cameras; it moves by at most 0.004 with the lenses and the readers, and the object `sw33` of the table lies 0.008 away.
- `switch.matrix-34.placement-1` (0.118, 0.539): the middle of the target's face, 17 units above the board, from 6 photographs through cameras; it moves by at most 0.009 with the lenses and the readers, and the object `sw34` of the table lies 0.007 away.
- `switch.matrix-35.placement-1` (0.141, 0.515): the middle of the target's face, 34 units above the board, from 3 photographs through cameras; it moves by at most 0.009 with the lenses and the readers, and the object `sw35` of the table lies 0.003 away.
- `switch.matrix-36.placement-1` (0.049, 0.435): the body of the switch on its bracket at the left edge; its lever reaches the wireform's track about 0.05 to the right, 124 units above the board, from 3 photographs through cameras; it moves by at most 0.005 with the lenses and the readers.
- `switch.matrix-37.placement-1` (0.042, 0.415): the body of the switch on its bracket at the left edge; its lever reaches the wireform's track about 0.05 to the right, 96 units above the board, from 3 photographs through cameras; it moves by at most 0.005 with the lenses and the readers.
- `switch.matrix-38.placement-1` (0.03, 0.387): the body of the switch on its bracket at the left edge; its lever reaches the wireform's track about 0.05 to the right, 93 units above the board, from 3 photographs through cameras; it moves by at most 0.005 with the lenses and the readers.
- `switch.matrix-41.placement-1` (0.48, 0.366): the middle of the target's face, 29 units above the board, from 6 photographs through cameras; it moves by at most 0.003 with the lenses and the readers, and the object `sw41` of the table lies 0.008 away.
- `switch.matrix-42.placement-1` (0.527, 0.385): the middle of the target's face, 28 units above the board, from 6 photographs through cameras; it moves by at most 0.002 with the lenses and the readers, and the object `sw42` of the table lies 0.008 away.
- `switch.matrix-43.placement-1` (0.574, 0.401): the middle of the target's face, 24 units above the board, from 5 photographs through cameras; it moves by at most 0.002 with the lenses and the readers, and the object `sw43` of the table lies 0.009 away.
- `switch.matrix-44.placement-1` (0.38, 0.304): the switch on the lower wire ramp, 109 units below the board, from 3 photographs through cameras; it moves by at most 0.015 with the lenses and the readers.
- `switch.matrix-49.placement-1` (0.777, 0.508): the middle of the target's face, 23 units above the board, from 6 photographs through cameras; it moves by at most 0.002 with the lenses and the readers, and the object `sw49` of the table lies 0.01 away.
- `switch.matrix-50.placement-1` (0.789, 0.541): the middle of the target's face, 26 units above the board, from 7 photographs through cameras; it moves by at most 0.005 with the lenses and the readers, and the object `sw50` of the table lies 0.011 away.
- `switch.matrix-51.placement-1` (0.811, 0.565): the middle of the target's face, 13 units above the board, from 6 photographs through cameras; it moves by at most 0.011 with the lenses and the readers, and the object `sw51` of the table lies 0.007 away.

For comparison:

- The six legends of the back panel are placed twice, by photographs of different machines, and the two places are compared along the panel. The table's lights `l25cLegends` to `l30cLegends` lie within 0.004 of the first places.
- With `post-6732280-8`, `post-6149642-2` and `post-6916161-55d6`, as for the two others, the front lock switch lies at (0.053, 0.443), but one read is then 33 pixels off.

Not used:

- The left screw of the plastic on `archive-5ce71c6758b7` and `ad-210404-9`: one reader exchanged the two pictures.
- The left screw of the plastic on `post-3107898-944d`: only one reader found it.
- The photograph ad-178908-14: too few of its matches to the playfield picture agree on one camera.
- The photograph archive-2a05: it is a cropped copy.
