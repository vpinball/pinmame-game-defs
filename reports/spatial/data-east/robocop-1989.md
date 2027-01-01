# RoboCop (Data East 1989) spatial audit

28 switches, 58 lamps and 24 coils have one placement each, except `coil.driver-11` with 29 and `coil.driver-12` with 2 and `coil.driver-13` with 2 and `coil.driver-14` with 3 and `coil.driver-15` with 3 and `coil.driver-9` with 2 and `switch.matrix-21` with 2 and `switch.matrix-22` with 2, 147 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a redrawn picture of the whole board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.0125 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Every picture was read from enlarged, gridded tiles by readers who were given neutral names and descriptions of the features to look for, and neither the table positions nor another reader's result.

Parts that the first census did not settle, the trough, the shooter lane and the calibration points of three undersides were read by two readers, from new crops whose middle was moved at random; their mean is used where they agree. Each fitted part was then resampled from every photograph into the playfield frame and looked at beside its read.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `playfield-picture` | the retained table's playfield picture pf.png | frame | - | - |
| `bare-top-a` | Pinside image 2367794: a stripped board from above | 115 | 0.0114 | 0.0122 |
| `bare-top-b` | Pinside image 4657083: another stripped board from above | 112 | 0.0088 | 0.0095 |
| `bare-top-c` | Pinside image 3888360: a third stripped board from above, its rear half large | 113 | 0.0096 | 0.0099 |
| `drawing` | manual PDF page 32: the rubber parts page, whose playfield drawing is the largest clean copy of the one the manual prints on its lamp, coil and rubber pages | 74 | 0.011 | 0.0112 |
| `underside-a-front` | Pinside image 2216074: the front two thirds of a wired board from below | 20 | 0.0036 | 0.0045 |
| `underside-a-rear` | Pinside image 2216076: the rear half of the same board from below | 45 | 0.0102 | 0.0117 |
| `underside-a-whole` | Pinside image 2219007: the same board from below, the whole of it | 27 | 0.0076 | 0.008 |
| `underside-b` | Pinside image 650985: another wired board from below | 18 | 0.0033 | 0.0057 |
| `underside-c` | Pinside image 2132692: a third wired board from below, some of its lamp sockets taken out | 43 | 0.0104 | 0.0135 |
| `underside-d` | Pinside image 5042963: a fourth wired board from below | 26 | 0.0049 | 0.0076 |

## Projections

- `lamp.matrix-1.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-2.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-3.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-4.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-5.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-6.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-7.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-8.placement-1`: the insert; its bulb stands in a socket below it.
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
- `lamp.matrix-25.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-26.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-27.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-28.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-29.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-30.placement-1`: the insert; its bulb stands in a socket below it.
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
- `lamp.matrix-44.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-45.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-46.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-47.placement-1`: the one insert that lamps 47 and 48 share. Each has a socket of its own on a bracket below it, one green and one orange; the brackets can be bent, and their bulbs stand elsewhere on each machine photographed, so both lamps take the insert's place.
- `lamp.matrix-48.placement-1`: the one insert that lamps 47 and 48 share. Each has a socket of its own on a bracket below it, one green and one orange; the brackets can be bent, and their bulbs stand elsewhere on each machine photographed, so both lamps take the insert's place.
- `lamp.matrix-49.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-50.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-51.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-52.placement-1`: the hole in the board in which the bulb stands below the ball guide.
- `lamp.matrix-53.placement-1`: the hole in the board in which the bulb stands below the ball guide.
- `lamp.matrix-54.placement-1`: the hole in the board in which the bulb stands below the ball guide.
- `lamp.matrix-55.placement-1`: the hole in the board in which the bulb stands below the ball guide.
- `lamp.matrix-57.placement-1`: the socket on the bracket below the board, beside the flash lamp of the same step, under one insert.
- `lamp.matrix-58.placement-1`: the socket on the bracket below the board, beside the flash lamp of the same step, under one insert.
- `lamp.matrix-59.placement-1`: the socket on the bracket below the board, beside the flash lamp of the same step, under one insert.
- `lamp.matrix-60.placement-1`: the socket on the bracket below the board, beside the flash lamp of the same step, under one insert.
- `lamp.matrix-61.placement-1`: the socket on the bracket below the board, beside the flash lamp of the same step, under one insert.
- `lamp.matrix-62.placement-1`: the socket on the bracket below the board, beside the flash lamp of the same step, under one insert.
- `coil.driver-1.placement-1`: the socket on the bracket below the board, beside the matrix lamp of the same step, under one insert.
- `coil.driver-2.placement-1`: the socket on the bracket below the board, beside the matrix lamp of the same step, under one insert.
- `coil.driver-3.placement-1`: the socket on the bracket below the board, beside the matrix lamp of the same step, under one insert.
- `coil.driver-4.placement-1`: the socket on the bracket below the board, beside the matrix lamp of the same step, under one insert.
- `coil.driver-5.placement-1`: the socket on the bracket below the board, beside the matrix lamp of the same step, under one insert.
- `coil.driver-6.placement-1`: the socket on the bracket below the board, beside the matrix lamp of the same step, under one insert.
- `coil.driver-9.socket-1`: the flash lamp's socket on the bracket below the board, under the insert, the rear lamp first.
- `coil.driver-9.socket-2`: the flash lamp's socket on the bracket below the board, under the insert, the rear lamp first.
- `coil.driver-11.socket-1`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-2`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-3`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-4`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-5`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-6`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-7`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-8`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-9`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-10`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-11`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-12`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-13`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-14`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-15`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-16`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-17`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-18`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-19`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-20`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-21`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-22`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-23`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-24`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-25`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-26`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-27`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-28`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-11.socket-29`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper.
- `coil.driver-12.socket-1`: the flash lamp's socket on the bracket below the board, under the insert, the left lamp first.
- `coil.driver-12.socket-2`: the flash lamp's socket on the bracket below the board, under the insert, the left lamp first.
- `coil.driver-13.socket-1`: the flash lamp's socket on the bracket below the board, under the insert, the right lamp first.
- `coil.driver-13.socket-2`: the flash lamp's socket on the bracket below the board, under the insert, the right lamp first.
- `coil.driver-14.placement-1`: the three red inserts in front of the right ramp, the front one first; a bulb stands below each.
- `coil.driver-14.placement-2`: the three red inserts in front of the right ramp, the front one first; a bulb stands below each.
- `coil.driver-14.placement-3`: the three red inserts in front of the right ramp, the front one first; a bulb stands below each.
- `coil.driver-15.placement-1`: the three blue inserts in front of the right ramp, the front one first; a bulb stands below each.
- `coil.driver-15.placement-2`: the three blue inserts in front of the right ramp, the front one first; a bulb stands below each.
- `coil.driver-15.placement-3`: the three blue inserts in front of the right ramp, the front one first; a bulb stands below each.
- `coil.driver-16.placement-1`: the slot of the lane's rollover. The coil stands behind the foot of the lane, about 0.05 of the board's length in front of the slot, and throws the ball back up the lane over it.
- `coil.driver-17.placement-1`: the turbo bumper's centre; the coil is in its body below the board.
- `coil.driver-18.placement-1`: the turbo bumper's centre; the coil is in its body below the board.
- `coil.driver-19.placement-1`: the turbo bumper's centre; the coil is in its body below the board.
- `coil.driver-20.placement-1`: the slot of the slingshot's arm; the coil hangs below the board.
- `coil.driver-21.placement-1`: the slot of the slingshot's arm; the coil hangs below the board.
- `coil.driver-25.placement-1`: the outhole, at the end of the switch's blade; the coil below it kicks the ball from there into the trough.
- `coil.driver-26.placement-1`: the end of the arm that lifts the ball out of the trough into the shooter lane; the coil hangs below the board.
- `coil.driver-27.placement-1`: the eject hole, where the coil's arm strikes the ball; the coil hangs below the board.
- `coil.driver-28.placement-1`: the eject hole, where the coil's arm strikes the ball; the coil hangs below the board.
- `coil.driver-29.placement-1`: the eject hole, where the coil's arm strikes the ball; the coil hangs below the board.
- `coil.driver-30.placement-1`: the kicker hole, from which the coil drives the ball upwards.
- `switch.matrix-10.placement-1`: the free end of the switch's blade, which reaches over the outhole.
- `switch.matrix-11.placement-1`: the point where the switch's wire enters the ball trough; the switch stands beside it below the board.
- `switch.matrix-12.placement-1`: the point where the switch's wire enters the ball trough; the switch stands beside it below the board.
- `switch.matrix-13.placement-1`: the point where the switch's wire enters the ball trough; the switch stands beside it below the board.
- `switch.matrix-14.placement-1`: the slot of the rollover's wire.
- `switch.matrix-17.placement-1`: the slot of the rollover's wire.
- `switch.matrix-18.placement-1`: the slot of the rollover's wire.
- `switch.matrix-19.placement-1`: the slot of the rollover's wire.
- `switch.matrix-20.placement-1`: the slot of the rollover's wire.
- `switch.matrix-21.sensor-1`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-21.sensor-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-22.sensor-1`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-22.sensor-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-23.placement-1`: the slot of the target; its contacts stand behind it.
- `switch.matrix-25.placement-1`: the slot of the rollover's wire.
- `switch.matrix-26.placement-1`: the slot of the rollover's wire.
- `switch.matrix-27.placement-1`: the slot of the rollover's wire.
- `switch.matrix-28.placement-1`: the eject hole; the switch's arm reaches into it from the assembly below the board.
- `switch.matrix-29.placement-1`: the eject hole; the switch's arm reaches into it from the assembly below the board.
- `switch.matrix-30.placement-1`: the eject hole; the switch's arm reaches into it from the assembly below the board.
- `switch.matrix-37.placement-1`: the round hole through which the switch's wires pass; the two-leaf standup stands on the board beside it.
- `switch.matrix-38.placement-1`: the round hole through which the switch's wires pass; the two-leaf standup stands on the board beside it.
- `switch.matrix-41.placement-1`: the two rivets that hold the target in its bank, seen from below; the face stands just in front of them.
- `switch.matrix-42.placement-1`: the two rivets that hold the target in its bank, seen from below; the face stands just in front of them.
- `switch.matrix-43.placement-1`: the two rivets that hold the target in its bank, seen from below; the face stands just in front of them.
- `switch.matrix-44.placement-1`: the hole through which the spinner's wire works the switch below the board.
- `switch.matrix-45.placement-1`: the kicker hole; the switch's arm reaches into it from below.
- `switch.matrix-46.placement-1`: the turbo bumper's centre.
- `switch.matrix-47.placement-1`: the turbo bumper's centre.
- `switch.matrix-48.placement-1`: the turbo bumper's centre.

## Extrapolated placements

- `lamp.matrix-9.placement-1`: extrapolated from photographs of two boards that agree within 0.003 (underside-b: 0.0367 beyond its controls, 5 controls held out over 0.2105, worst error 0.0082; underside-a-whole: 0 beyond its controls, largest leave-one-out error 0.008).
- `lamp.matrix-11.placement-1`: extrapolated from photographs of two boards that agree within 0.0027 (underside-b: 0.081 beyond its controls, 5 controls held out over 0.2105, worst error 0.0082; underside-a-whole: 0 beyond its controls, largest leave-one-out error 0.008).
- `coil.driver-11.socket-17`: extrapolated from photographs of two boards that agree within 0.0023 (bare-top-c: 0.0274 beyond its controls, 5 controls held out over 0.0621, worst error 0.0043; bare-top-b: 0.0179 beyond its controls, 2 controls held out over 0.0414, worst error 0.0063).
- `coil.driver-11.socket-26`: extrapolated from photographs of two boards that agree within 0.0005 (bare-top-a: 0.0057 beyond its controls, 2 controls held out over 0.06, worst error 0.0021; bare-top-c: 0.0059 beyond its controls, 2 controls held out over 0.0372, worst error 0.0075).
- `coil.driver-25.placement-1`: extrapolated from photographs of two boards that agree within 0.005 (underside-a-whole: 0.0977 beyond its controls, 7 controls held out over 0.2828, worst error 0.0079; underside-b: 0.0977 beyond its controls, 7 controls held out over 0.4392, worst error 0.0063).
- `coil.driver-26.placement-1`: extrapolated from photographs of two boards that agree within 0.0034 (underside-b: 0.0959 beyond its controls, 7 controls held out over 0.4392, worst error 0.0063; underside-a-front: 0.1082 beyond its controls, 9 controls held out over 0.4077, worst error 0.0069).
- `switch.matrix-10.placement-1`: extrapolated from photographs of two boards that agree within 0.005 (underside-a-whole: 0.0977 beyond its controls, 7 controls held out over 0.2828, worst error 0.0079; underside-b: 0.0977 beyond its controls, 7 controls held out over 0.4392, worst error 0.0063).
- `switch.matrix-11.placement-1`: extrapolated from photographs of two boards that agree within 0.0057 (underside-d: 0.1007 beyond its controls, 8 controls held out over 0.3024, worst error 0.0057; underside-a-front: 0.1048 beyond its controls, 9 controls held out over 0.4077, worst error 0.0069).
- `switch.matrix-12.placement-1`: extrapolated from photographs of two boards that agree within 0.0042 (underside-a-front: 0.0928 beyond its controls, 9 controls held out over 0.4077, worst error 0.0069; underside-d: 0.0933 beyond its controls, 8 controls held out over 0.3024, worst error 0.0057).
- `switch.matrix-13.placement-1`: extrapolated from photographs of two boards that agree within 0.0031 (underside-a-whole: 0.0988 beyond its controls, 7 controls held out over 0.2828, worst error 0.0079; underside-b: 0.1005 beyond its controls, 7 controls held out over 0.4392, worst error 0.0063).
- `switch.matrix-14.placement-1`: extrapolated from photographs of two boards that agree within 0.0013 (underside-d: 0.1488 beyond its controls, 8 controls held out over 0.3024, worst error 0.0057; underside-b: 0.1492 beyond its controls, 6 controls held out over 0.4024, worst error 0.0057).
- `switch.matrix-19.placement-1`: extrapolated from photographs of two boards that agree within 0.0007 (underside-d: 0.0641 beyond its controls, 4 controls held out over 0.1325, worst error 0.0077; underside-a-whole: 0.0641 beyond its controls, 4 controls held out over 0.1333, worst error 0.0072).

## Parts above the board and on the back panel

11 more placements, all `validated`, come from photographs through cameras: 14 photographs of 6 machines, read by two readers who did not see each other's reads. A part has to lie inside the controls and stay within 0.02 of its place.

The controls were not read by eye, except two. Each photograph was matched to the retained table's playfield picture by its printed artwork, one control was kept in each cell of the board together with those at the outline, and matches that no camera explains were removed. The table's picture is redrawn, so its artwork lies up to 0.015 of the width, 0.003 on average, from where the photographs put it; one smooth correction, fitted to the matches of 31 photographs of the game at once, was added to all controls. The two read by eye are the lower left corner of the grey lane at the left kicker ring, read twice on two photographs, and the corner where the red line of the right lane meets the ring, read once on photograph 2227838.

The rear edge of the board lies at y 0.052 of the table. The cameras count from there: y here plus 0.052 is y of the table, and a unit is as long in y as in x over 952 by 2018.24.

The cap of the red dome, the faces of the four green targets, the tips of the two guns and the black switch at the exit of the right ramp, where its wire comes out, were read on up to thirteen photographs of six machines.

On photograph 4754748 the corner at the left kicker ring lies 28 pixels from where the camera puts it, about 0.014 of the width; it is kept, because the red dome needs a control on its rear left.

The lamps of the back panel stand on the panel, which no control surrounds. Three machines with three separate fits give their place along it: photographs of Lostcause's machine, of hbpinball's and of the one in Coolpinballdino's advertisement 30. The recorded place is that of Lostcause's machine, which lies between the other two. The other two lie 0.008 and 0.006 from it for the green lamp, 0.003 and 0.009 for the yellow one and 0.003 and 0.008 for the red one. The y of the recorded place is the rear edge of the board.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `2227838` | Lostcause | 23 | 2.6 | 6.5 |
| `2240234` | Lostcause | 135 | 2.0 | 5.5 |
| `2318720` | Lostcause | 128 | 1.6 | 4.9 |
| `3081085` | gregcube | 144 | 1.2 | 4.3 |
| `4616107` | Coolpinballdino, sale advertisement 30 | 106 | 1.1 | 3.1 |
| `4616108` | Coolpinballdino, sale advertisement 30 | 72 | 1.7 | 4.9 |
| `4663550` | tatman9999 | 66 | 2.3 | 6.9 |
| `4663553` | tatman9999 | 141 | 2.2 | 14.6 |
| `4663555` | tatman9999 | 122 | 1.4 | 4.4 |
| `4754743` | hbpinball | 93 | 1.6 | 3.9 |
| `4754746` | hbpinball | 100 | 2.0 | 5.2 |
| `4754748` | hbpinball | 101 | 3.9 | 28.2 |
| `5080599` | Coolpinballdino, sale advertisement 34 | 111 | 1.6 | 4.4 |
| `5080601` | Coolpinballdino, sale advertisement 34 | 65 | 3.5 | 9.7 |

| Part | x | y of the table | Height | Photographs | Largest misfit, pixels | Worst | Mixed | Worst along the panel |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| green-target-33 | 0.164 | 0.537 | 22 | 9 | 3.8 | 0.003 | 0.002 | - |
| green-target-34 | 0.181 | 0.509 | 23 | 9 | 4.5 | 0.003 | 0.002 | - |
| green-target-35 | 0.197 | 0.481 | 23 | 9 | 3.4 | 0.004 | 0.002 | - |
| green-target-36 | 0.214 | 0.453 | 23 | 9 | 5.2 | 0.003 | 0.002 | - |
| left-gun-tip | 0.181 | 0.263 | 65 | 9 | 7.0 | 0.005 | 0.002 | - |
| left-ramp-dome | 0.101 | 0.464 | 108 | 10 | 6.2 | 0.003 | 0.002 | - |
| panel-green | 0.094 | 0.052 | 181 | 3 | 8.6 | 0.017 | 0.01 | 0.012 |
| panel-green-machine-2 | 0.102 | 0.052 | 181 | 3 | 1.5 | 0.012 | 0.008 | 0.007 |
| panel-green-machine-3 | 0.088 | 0.052 | 167 | 2 | 1.2 | 0.005 | 0.003 | 0.004 |
| panel-red | 0.295 | 0.052 | 180 | 3 | 8.3 | 0.007 | 0.005 | 0.004 |
| panel-red-machine-2 | 0.298 | 0.052 | 183 | 3 | 3.6 | 0.008 | 0.005 | 0.004 |
| panel-red-machine-3 | 0.287 | 0.052 | 170 | 2 | 0.6 | 0.004 | 0.003 | 0.003 |
| panel-yellow | 0.197 | 0.052 | 182 | 3 | 6.7 | 0.009 | 0.007 | 0.006 |
| panel-yellow-machine-2 | 0.2 | 0.052 | 184 | 3 | 3.3 | 0.014 | 0.005 | 0.007 |
| panel-yellow-machine-3 | 0.188 | 0.052 | 167 | 2 | 1.3 | 0.004 | 0.003 | 0.003 |
| right-gun-tip | 0.292 | 0.218 | 70 | 13 | 13.4 | 0.004 | 0.002 | - |
| right-ramp-switch | 0.728 | 0.086 | 178 | 12 | 16.9 | 0.007 | 0.005 | - |

"Worst" is the largest distance of a part from its place when its reads all move by the largest difference between the two readers, and every photograph takes any lens that its controls allow. "Mixed" is the same over every mixture of the two readers' reads. Worst stays within 0.007 for every part above the board. For a lamp of the back panel only the way along the panel counts; there it stays within 0.012.

The focal lengths tried, in lengths of each photograph's long side: `4616107` 0.626 to 0.64; `4616108` 0.691 to 0.713; `3081085` 0.66 to 0.679; `5080599` 0.63 to 0.679; `5080601` 0.63 to 0.679; `2240234` 0.696 to 0.719; `2318720` 0.691 to 0.715; `2227838` 0.684 to 0.733; `4663553` 0.637 to 0.672; `4663555` 0.689 to 0.704; `4663550` 0.686 to 0.707; `4754743` 0.788 to 0.85; `4754746` 0.788 to 0.85; `4754748` 0.788 to 0.85. A range ends where the residual of the controls has grown by 10 %.

Placements:

- `lamp.matrix-41.placement-1` (0.295, 0.052): the red lens on the upright panel behind the board, whose rear edge gives y, 180 units above the board. Photographs of three machines with separate fits put it at x 0.295, 0.298 and 0.287, 0.003 and 0.008 from the recorded place.
- `lamp.matrix-42.placement-1` (0.197, 0.052): the yellow lens on the upright panel behind the board, whose rear edge gives y, 182 units above the board. Photographs of three machines with separate fits put it at x 0.197, 0.2 and 0.188, 0.003 and 0.009 from the recorded place.
- `lamp.matrix-43.placement-1` (0.094, 0.052): the green lens on the upright panel behind the board, whose rear edge gives y, 181 units above the board. Photographs of three machines with separate fits put it at x 0.094, 0.102 and 0.088, 0.008 and 0.006 from the recorded place.
- `lamp.matrix-63.placement-1` (0.181, 0.263): the tip of ED-209's gun on the left, 65 units above the board, from 9 photographs through cameras; it moves by at most 0.005 with the lens and the readers.
- `lamp.matrix-64.placement-1` (0.292, 0.218): the tip of ED-209's gun on the right, 70 units above the board, from 13 photographs through cameras; it moves by at most 0.004 with the lens and the readers.
- `coil.driver-7.socket-1` (0.101, 0.464): the cap of the red dome over the bulb, 108 units above the board, from 10 photographs through cameras; it moves by at most 0.003 with the lens and the readers.
- `switch.matrix-32.placement-1` (0.728, 0.086): the black switch at the exit of the plastic ramp, where its wire comes out, 178 units above the board, from 12 photographs through cameras; it moves by at most 0.007 with the lens and the readers.
- `switch.matrix-33.placement-1` (0.164, 0.537): the middle of the target's face, 22 units above the board, from 9 photographs through cameras; it moves by at most 0.003 with the lens and the readers.
- `switch.matrix-34.placement-1` (0.181, 0.509): the middle of the target's face, 23 units above the board, from 9 photographs through cameras; it moves by at most 0.003 with the lens and the readers.
- `switch.matrix-35.placement-1` (0.197, 0.481): the middle of the target's face, 23 units above the board, from 9 photographs through cameras; it moves by at most 0.004 with the lens and the readers.
- `switch.matrix-36.placement-1` (0.214, 0.453): the middle of the target's face, 23 units above the board, from 9 photographs through cameras; it moves by at most 0.003 with the lens and the readers.

Other sets of photographs, for comparison:

- Against the table's picture as it is, without the correction: every part above the board stays within 0.003 of its place, and worst is 0.009. The panel lamps lie at x 0.086, 0.190 and 0.290 on Lostcause's machine and at 0.079, 0.181 and 0.282 on advertisement 30's.
- With two corrections that share no photograph, one from advertisements 30 and 34 and gregcube's machine and one from Lostcause's, hbpinball's and tatman9999's, the panel lamps lie at x 0.084, 0.184 and 0.285 on advertisement 30's machine, at 0.091, 0.195 and 0.294 on Lostcause's and at 0.099, 0.197 and 0.296 on hbpinball's.
- The yellow lamp on advertisement 34's machine: x 0.202. The red one there: 0.298; on tatman9999's: 0.293. Two photographs each.
- All 14 photographs together put the three lamps at x 0.099, 0.198 and 0.296.
- The switch at the exit of the left ramp, where its wire comes out, was read on ten photographs: (0.085, 0.164), at most 0.005 at worst. It lies outside the controls and has no second measure, so it is not used.

Not used: 1525065: it is blurred: both readers could read nothing on it but the switch of the left ramp.

Not used: 5080600: its controls ask for a lens of 0.74 to 0.76 of the long side, against 0.63 to 0.68 for the other two photographs of the same machine; it is cropped or zoomed.

Not used: 655857: its controls end at y 0.42. With it, the switch of the right ramp moves to (0.726, 0.083), but its reads then miss their common point by 31.7 pixels, above the limit.

## Blockers

The machine stays `partial` for two placements, both `observed`.

### `coil.driver-8`

At (0.178571, 0.121011): the lamp stands on the plastic left ramp, behind the decal of the police car. On an owner's loose ramp the socket is riveted there, and its wires are brown and violet with a grey stripe: the BRN +32VL and the VIO-GRY of PPB connector J9 pin 12 that the coil schematic leads to Top Left. The same decal stands on all six machines photographed. By eye, its place on them puts the socket at about (0.17, 0.115), 0.01 from the table's light, but no flat part of the board shows to the left of or behind it, so no control encloses it. Some machines carry another flash socket on the blue plastic below ED-209, whose wiring no photograph shows. The recorded place is the light of the retained table.

Would resolve: The same photograph or drawing as for switch 31, with the socket or the decal read on it.

### `switch.matrix-31`

At (0.112395, 0.165115): the switch stands at the exit of the plastic left ramp. On ten photographs, through cameras, its wire comes out at (0.085, 0.164), 0.027 to the left of the table's trigger. That point lies left of and behind every flat part that the photographs show, so no control encloses it, and nothing else measures it. The recorded place is the trigger of the retained table.

Would resolve: A photograph of the fitted left ramp that also shows flat parts of the board to the left of and behind its exit, or a dimensioned drawing of the ramp.
