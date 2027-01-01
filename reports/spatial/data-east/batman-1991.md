# Batman (Data East 1991) spatial audit

23 switches, 50 lamps and 24 coils have one placement each, except `coil.driver-11` with 24 and `coil.driver-13` with 2 and `flasher.driver-1-right` with 2 and `flasher.driver-5-right` with 4 and `flasher.driver-6-right` with 3 and `flasher.driver-7-right` with 3 and `lamp.matrix-38` with 2 and `switch.matrix-47` with 2 and `switch.matrix-48` with 2, 132 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a scan of a real bare board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers listed every window, hole, slot and socket of the scan, of three photographs of bare boards and of four photographs of undersides on enlarged, randomly shifted tiles with a pixel grid, one reader for each picture. Two more readers each read the bumper openings, the two openings of the museum, the letters, the red wedges, the bonus windows, the sockets of the long amber window, the yellow rings, the large round windows, the shooter lane, the trough, the diverter's shaft and the switches of the bat bar's motor. They were given descriptions of the kinds of parts, no coordinates, no definition and no other reader's result.

The curator paired the reads through rough first fits. A control stays out of its page's fit where the other controls miss it by more than 0.018: none. Checks left out because the pages disagree: none. The undersides show two machines: 97835 and 165834 are one, 163820 is another. The steep picture of the rear of the underside shows the switches beside the bat bar's motor up to 0.03 beside the two others, because they stand away from the board; they are measured on the two pictures taken from straight below.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-board-a` | Pinside advertisement 93579, picture 1: a bare board from above | 106 | 0.009 | 0.0093 |
| `bare-board-b` | Pinside post 6159595: a bare board from above | 93 | 0.0137 | 0.0142 |
| `bare-board-c` | IPDB 195, picture 59100: a bare board from above, without its front end | 81 | 0.0053 | 0.0056 |
| `board-scan` | a flat scan of a bare board, straightened to the bounds of the retained table | frame | - | - |
| `underside-front` | Pinside advertisement 97835, picture 12: the front of the underside | 30 | 0.0092 | 0.0108 |
| `underside-other` | Pinside advertisement 163820, picture 7: the whole underside | 50 | 0.0145 | 0.0165 |
| `underside-rear` | Pinside advertisement 97835, picture 13: the rear of the underside | 35 | 0.0079 | 0.0087 |
| `underside-whole` | Pinside advertisement 165834, picture 12: the whole underside | 44 | 0.0137 | 0.0169 |

## Projections

- `lamp.matrix-1.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-2.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-3.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-4.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-5.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-6.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-7.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-8.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-9.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-10.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-11.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-12.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-13.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-14.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-15.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-16.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-17.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-18.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-19.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-20.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-21.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-22.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-23.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-24.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-30.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-31.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-32.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-33.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-34.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-35.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-38.emitter`: the open ends of the two sockets in the middle of the long amber window, the rear one first.
- `lamp.matrix-38.emitter-2`: the open ends of the two sockets in the middle of the long amber window, the rear one first.
- `lamp.matrix-39.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-40.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-41.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-42.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-43.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-44.emitter`: the pop bumper's centre; the bulb stands under the cap.
- `lamp.matrix-45.emitter`: the pop bumper's centre; the bulb stands under the cap.
- `lamp.matrix-46.emitter`: the pop bumper's centre; the bulb stands under the cap.
- `lamp.matrix-47.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-48.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-56.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-57.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-58.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-59.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-60.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-61.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-62.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-63.emitter`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-64.emitter`: the insert; its bulb stands in a socket below it.
- `coil.driver-1.effect`: the outhole, at the free end of the switch's arm; the coil below it kicks the ball into the trough.
- `coil.driver-2.effect`: the right end of the trough's opening, where the ball rests that the coil throws into the shooter lane.
- `coil.driver-3.effect`: the hole; the coil hangs below it.
- `coil.driver-4.effect`: the slot of the shooter lane's rollover. The kicker stands in front of it and shoots the ball that rests there.
- `coil.driver-6.effect`: the slanted opening of the museum, below which the ball rests; the coil hangs there.
- `coil.driver-9.emitter`: the round window of lamp 32, with a flash lamp beside the lamp below it.
- `coil.driver-11.emitter`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-2`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-3`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-4`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-5`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-6`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-7`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-8`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-9`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-10`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-11`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-12`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-13`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-14`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-15`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-16`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-17`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-18`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-19`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-20`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-21`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-22`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-23`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-11.emitter-24`: the 24 sockets of the general illumination in holes of the board, counted from the rear.
- `coil.driver-12.emitter`: the insert of lamp 47, with a flash lamp beside the lamp below it.
- `coil.driver-13.emitter`: the sockets of the flash lamps at the two ends of the long amber window, the rear one first; the two lamps 38 stand between them.
- `coil.driver-13.emitter-2`: the sockets of the flash lamps at the two ends of the long amber window, the rear one first; the two lamps 38 stand between them.
- `coil.driver-14.emitter`: the insert of lamp 56, with a flash lamp beside the lamp below it.
- `coil.driver-16.effect`: the middle of the slanted opening in which the bar moves; the motor hangs beside it below the board.
- `coil.driver-17.effect`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-18.effect`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-19.effect`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-20.effect`: the slot of the slingshot's arm; the coil hangs below the board.
- `coil.driver-21.effect`: the slot of the slingshot's arm; the coil hangs below the board.
- `coil.driver-22.effect`: the hole for the diverter's shaft; the coil with its crank hangs below it.
- `flasher.driver-1-right.emitter`: the inserts of Batman's head and chest, lamps 15 and 16; two flash lamps stand beside the lamp below the head and one below the chest.
- `flasher.driver-1-right.emitter-2`: the inserts of Batman's head and chest, lamps 15 and 16; two flash lamps stand beside the lamp below the head and one below the chest.
- `flasher.driver-2-right.emitter`: the moon, the insert of lamp 20, with a flash lamp beside the lamp below it.
- `flasher.driver-3-right.emitter`: the yellow round window of lamp 40; both flash lamps stand beside the lamp below it.
- `flasher.driver-4-right.emitter`: the yellow round window of lamp 48; both flash lamps stand beside the lamp below it.
- `flasher.driver-5-right.emitter`: the four holes along the left edge, from the rear to the front, with a flash lamp in each.
- `flasher.driver-5-right.emitter-2`: the four holes along the left edge, from the rear to the front, with a flash lamp in each.
- `flasher.driver-5-right.emitter-3`: the four holes along the left edge, from the rear to the front, with a flash lamp in each.
- `flasher.driver-5-right.emitter-4`: the four holes along the left edge, from the rear to the front, with a flash lamp in each.
- `flasher.driver-6-right.emitter`: the three holes at the left rear corner, below the Joker's ramp, with a flash lamp in each.
- `flasher.driver-6-right.emitter-2`: the three holes at the left rear corner, below the Joker's ramp, with a flash lamp in each.
- `flasher.driver-6-right.emitter-3`: the three holes at the left rear corner, below the Joker's ramp, with a flash lamp in each.
- `flasher.driver-7-right.emitter`: the three starburst inserts at the left rear, with a flash lamp below each.
- `flasher.driver-7-right.emitter-2`: the three starburst inserts at the left rear, with a flash lamp below each.
- `flasher.driver-7-right.emitter-3`: the three starburst inserts at the left rear, with a flash lamp below each.
- `switch.matrix-10.sensor`: the free end of the switch's arm, at the outhole.
- `switch.matrix-11.sensor`: the wire of the switch in the ball trough below the board, where it comes up through the trough's opening.
- `switch.matrix-12.sensor`: the wire of the switch in the ball trough below the board, where it comes up through the trough's opening.
- `switch.matrix-13.sensor`: the right end of the trough's opening, where the ball rests that the coil ejects next; the wire of the switch comes up 0.03 to the left of it, below that ball.
- `switch.matrix-14.sensor`: the middle of the slot of the shooter lane's rollover.
- `switch.matrix-17.sensor`: the middle of the slot of the rollover's wire.
- `switch.matrix-18.sensor`: the middle of the slot of the rollover's wire.
- `switch.matrix-19.sensor`: the middle of the slot of the rollover's wire.
- `switch.matrix-21.sensor`: the middle of the slot of the rollover's wire.
- `switch.matrix-22.sensor`: the middle of the slot of the rollover's wire.
- `switch.matrix-23.sensor`: the middle of the slot of the rollover's wire.
- `switch.matrix-24.sensor`: the middle of the slot of the rollover's wire.
- `switch.matrix-39.sensor`: the hole at the left edge, at whose foot the ball rests on the switch.
- `switch.matrix-47.sensor`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-47.sensor-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-48.sensor`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-48.sensor-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-49.sensor`: the middle of the slanted opening in which the bar moves up and down; its one wide target plate sits on the bar's front.
- `switch.matrix-50.sensor`: the switch to the right of the motor's cam, below the board.
- `switch.matrix-51.sensor`: the switch to the left of the motor's cam, below the board.
- `switch.matrix-52.sensor`: the slanted opening of the museum, below which the ball rests; the lower switch of the vertical kicker, beside its coil.
- `switch.matrix-53.sensor`: the slanted opening of the museum, below which the ball rests; the upper switch of the vertical kicker, just below the board.
- `switch.matrix-54.sensor`: the pop bumper's centre.
- `switch.matrix-55.sensor`: the pop bumper's centre.
- `switch.matrix-56.sensor`: the pop bumper's centre.

## Extrapolated placements

- `lamp.matrix-32.emitter`: extrapolated from photographs of two boards that agree within 0.0098 (underside-front: 0.0247 beyond its controls, 2 controls held out over 0.0835, worst error 0.0102; underside-other: 0 beyond its controls, largest leave-one-out error 0.0165).
- `coil.driver-1.effect`: extrapolated from photographs of two boards that agree within 0.0074 (underside-front: 0.0212 beyond its controls, 2 controls held out over 0.1889, worst error 0.0043; underside-other: 0.0212 beyond its controls, 2 controls held out over 0.1125, worst error 0.0067).
- `coil.driver-2.effect`: extrapolated from photographs of two boards that agree within 0.0018 (bare-board-a: 0.0523 beyond its controls, 4 controls held out over 0.1632, worst error 0.0064; bare-board-b: 0.0523 beyond its controls, 11 controls held out over 0.1159, worst error 0.0049).
- `coil.driver-4.effect`: extrapolated from photographs of two boards that agree within 0.0052 (bare-board-a: 0.0494 beyond its controls, 3 controls held out over 0.1188, worst error 0.0063; bare-board-b: 0.0494 beyond its controls, 3 controls held out over 0.1188, worst error 0.0042).
- `coil.driver-9.emitter`: extrapolated from photographs of two boards that agree within 0.0098 (underside-front: 0.0247 beyond its controls, 2 controls held out over 0.0835, worst error 0.0102; underside-other: 0 beyond its controls, largest leave-one-out error 0.0165).
- `coil.driver-11.emitter-2`: extrapolated from photographs of two boards that agree within 0.0068 (bare-board-a: 0.1668 beyond its controls, 33 controls held out over 0.3377, worst error 0.0066; bare-board-c: 0.1435 beyond its controls, 20 controls held out over 0.2875, worst error 0.0057).
- `flasher.driver-6-right.emitter`: extrapolated from photographs of two boards that agree within 0.0026 (bare-board-a: 0.0169 beyond its controls, 5 controls held out over 0.088, worst error 0.0026; bare-board-c: 0.0156 beyond its controls, 5 controls held out over 0.088, worst error 0.0046).
- `flasher.driver-6-right.emitter-3`: extrapolated from photographs of two boards that agree within 0.0031 (bare-board-a: 0.0305 beyond its controls, 5 controls held out over 0.0676, worst error 0.0017; bare-board-c: 0.0305 beyond its controls, 5 controls held out over 0.0676, worst error 0.0039).
- `switch.matrix-10.sensor`: extrapolated from photographs of two boards that agree within 0.0074 (underside-front: 0.0212 beyond its controls, 2 controls held out over 0.1889, worst error 0.0043; underside-other: 0.0212 beyond its controls, 2 controls held out over 0.1125, worst error 0.0067).
- `switch.matrix-13.sensor`: extrapolated from photographs of two boards that agree within 0.0018 (bare-board-a: 0.0523 beyond its controls, 4 controls held out over 0.1632, worst error 0.0064; bare-board-b: 0.0523 beyond its controls, 11 controls held out over 0.1159, worst error 0.0049).
- `switch.matrix-14.sensor`: extrapolated from photographs of two boards that agree within 0.0052 (bare-board-a: 0.0494 beyond its controls, 3 controls held out over 0.1188, worst error 0.0063; bare-board-b: 0.0494 beyond its controls, 3 controls held out over 0.1188, worst error 0.0042).
- `switch.matrix-23.sensor`: extrapolated from photographs of two boards that agree within 0.002 (underside-front: 0.0594 beyond its controls, 4 controls held out over 0.1714, worst error 0.012; underside-other: 0.0581 beyond its controls, 6 controls held out over 0.1714, worst error 0.0073).

## The parts above the board and on the back panel

24 more placements, all `validated`. They come from photographs through cameras, 20 photographs of 8 machines, except 4 parts of the clear ramp, which the manual's drawing places. A part must stay within 0.02 of its place for every mixture of the readers' reads and every lens that the controls allow.

The controls were not read by eye. Each photograph was matched to the scan of the bare board by the printed artwork, one control was kept in each cell of the board, and matches that no camera explains were removed.

The cameras use the retained table's coordinates: y 0 is the rear edge of its playfield picture and y 1 the front edge. Heights are in the table's units, 952 of which are the board's width.

Every part takes the place that the photographs measure; no object of the table supplies or checks one.

The five domes stand on the panel across the rear of the board. Lamps 36 and 37 stand behind the two caps on the Joker's hat. Lamp 49 stands under the cap on the clear ramp.

The targets of the two banks are read at the middle of their faces. The front target of the right bank shows on one photograph only and takes the height of the target beside it; the retained table's target of that switch checks it.

One reader numbered the targets of the left bank from the front on picture 11 of advertisement 222389; the order was turned before the two readers were compared.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `ad-193959-28` | machine of advertisement 193959 | 28 | 1.5 | 4.4 |
| `ad-193959-29` | machine of advertisement 193959 | 22 | 1.6 | 3.7 |
| `ad-193959-30` | machine of advertisement 193959 | 29 | 1.3 | 3.1 |
| `ad-193959-31` | machine of advertisement 193959 | 37 | 1.8 | 5.3 |
| `ad-193959-41` | machine of advertisement 193959 | 26 | 1.4 | 3.2 |
| `ad-197286-10` | machine of advertisement 197286 | 45 | 5.4 | 11.1 |
| `ad-197286-11` | machine of advertisement 197286 | 23 | 1.8 | 4.0 |
| `ad-197286-6` | machine of advertisement 197286 | 48 | 1.7 | 4.3 |
| `ad-212187-4` | machine of advertisement 212187 | 18 | 1.1 | 2.8 |
| `ad-222389-10` | machine of advertisement 222389 | 37 | 1.1 | 2.1 |
| `ad-222389-11` | machine of advertisement 222389 | 56 | 0.6 | 1.6 |
| `ad-222389-13` | machine of advertisement 222389 | 29 | 0.8 | 2.2 |
| `ipdb-14226` | machine of IPDB picture 14226 | 55 | 0.8 | 2.0 |
| `ipdb-35838` | machine of the IPDB pictures 35837 to 35847 | 50 | 0.7 | 2.1 |
| `ipdb-35839` | machine of the IPDB pictures 35837 to 35847 | 30 | 0.5 | 1.3 |
| `ipdb-35840` | machine of the IPDB pictures 35837 to 35847 | 49 | 0.5 | 1.8 |
| `ipdb-35844` | machine of the IPDB pictures 35837 to 35847 | 21 | 0.3 | 0.9 |
| `ipdb-35847` | machine of the IPDB pictures 35837 to 35847 | 41 | 0.8 | 2.2 |
| `ipdb-46893` | machine of IPDB picture 46893 | 51 | 1.1 | 2.5 |
| `post-6740665-4` | machine of Pinside post 6740665 | 51 | 1.7 | 5.4 |

| Part | x | y | Height | Photographs | Largest misfit, pixels | Mixed | Worst |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cap-36 | 0.043 | 0.055 | 279 | 4 | 19.3 | 0.011 | 0.027 |
| cap-37 | 0.128 | 0.05 | 274 | 4 | 19.4 | 0.01 | 0.022 |
| cap-49 | 0.881 | 0.556 | 161 | 5 | 7.8 | 0.004 | 0.008 |
| cap-49-foot | 0.88 | 0.556 | 127 | 5 | 9.2 | 0.003 | 0.006 |
| dome-25 | 0.359 | 0.0 | 223 | 11 | 15.1 | 0.003 | 0.007 |
| dome-26 | 0.466 | 0.0 | 221 | 11 | 12.8 | 0.003 | 0.013 |
| dome-27 | 0.571 | 0.0 | 221 | 11 | 10.1 | 0.003 | 0.016 |
| dome-28 | 0.678 | 0.0 | 222 | 11 | 12.4 | 0.004 | 0.024 |
| dome-29 | 0.781 | 0.0 | 227 | 9 | 10.5 | 0.005 | 0.021 |
| emblem | 0.737 | 0.142 | 186 | 12 | 25.8 | 0.001 | 0.001 |
| eye-36 | 0.066 | 0.105 | 126 | 6 | 13.3 | 0.006 | 0.015 |
| eye-37 | 0.138 | 0.094 | 115 | 6 | 8.6 | 0.004 | 0.016 |
| flap-left-front | 0.392 | 0.459 | 4 | 5 | 2.3 | 0.001 | 0.002 |
| flap-left-rear | 0.39 | 0.45 | 6 | 5 | 2.6 | 0.001 | 0.002 |
| flap-right-front | 0.489 | 0.452 | 3 | 6 | 2.6 | 0.001 | 0.002 |
| flap-right-rear | 0.488 | 0.444 | 8 | 6 | 2.8 | 0.001 | 0.002 |
| gate-screw-left | 0.293 | 0.251 | 172 | 3 | 26.3 | 0.003 | 0.003 |
| gate-screw-right | 0.416 | 0.232 | 168 | 4 | 24.3 | 0.001 | 0.002 |
| mouth-38 | 0.118 | 0.152 | 73 | 6 | 7.3 | 0.003 | 0.008 |
| ring-1 | 0.369 | 0.076 | 125 | 7 | 14.9 | 0.003 | 0.007 |
| ring-2 | 0.472 | 0.073 | 128 | 7 | 14.1 | 0.003 | 0.012 |
| ring-3 | 0.575 | 0.072 | 127 | 7 | 11.3 | 0.002 | 0.007 |
| ring-post-1 | 0.418 | 0.067 | 168 | 8 | 11.8 | 0.002 | 0.004 |
| ring-post-2 | 0.523 | 0.064 | 167 | 8 | 7.6 | 0.002 | 0.004 |
| sign | 0.923 | 0.115 | 206 | 9 | 14.0 | 0.002 | 0.003 |
| strip-29-corner | 0.96 | 0.077 | 209 | 2 | 4.1 | 0.003 | 0.005 |
| switch-28 | 0.353 | 0.241 | 193 | 4 | 31.8 | 0.002 | 0.004 |
| target-33 | 0.126 | 0.465 | 30 | 4 | 9.1 | 0.002 | 0.007 |
| target-34 | 0.12 | 0.495 | 29 | 4 | 6.4 | 0.002 | 0.006 |
| target-35 | 0.111 | 0.523 | 27 | 4 | 7.4 | 0.002 | 0.004 |
| target-41 | 0.788 | 0.467 | 33 | 3 | 7.4 | 0.006 | 0.012 |
| target-42 | 0.801 | 0.493 | 28 | 3 | 3.3 | 0.005 | 0.011 |
| target-43 | 0.807 | 0.523 | 28 | 1 | 0.0 | 0.007 | 0.012 |

The columns Mixed and Worst say how far a part can lie from its recorded place. Both try every lens. Mixed takes the readers' own points in every mixture. Worst moves all reads the worst way at once, by the largest difference between two readers.

The focal lengths tried, in lengths of each photograph's long side: `ipdb-14226` 1.073 to 1.117; `ipdb-46893` 1.237 to 1.269; `ipdb-35838` 1.072 to 1.092; `ipdb-35839` 1.114 to 1.146; `ipdb-35840` 1.086 to 1.099; `ipdb-35844` 1.075 to 1.093; `ipdb-35847` 1.073 to 1.107; `ad-193959-28` 0.742 to 0.77; `ad-193959-29` 0.792 to 0.838; `ad-193959-30` 0.753 to 0.773; `ad-193959-31` 0.714 to 0.739; `ad-193959-41` 0.752 to 0.767; `ad-197286-6` 0.839 to 0.857; `ad-197286-10` 0.812 to 0.851; `ad-197286-11` 0.805 to 0.828; `ad-222389-10` 0.768 to 0.814; `ad-222389-11` 0.748 to 0.759; `ad-222389-13` 0.717 to 0.731; `ad-212187-4` 0.606 to 0.639; `post-6740665-4` 0.786 to 0.796. A range ends where the residual of the controls has grown by 10 %.

### The domes on the back panel, machine by machine

No control surrounds a part on the panel, so each machine has its own fit here. The five photographs of one machine cross their sight lines. Each of the others has one photograph, whose sight line is cut with the panel's face at the rear edge. The columns give x along the panel.

| Dome | machine of IPDB picture 14226 | machine of IPDB picture 46893 | machine of Pinside post 6740665 | machine of advertisement 193959 | machine of advertisement 197286 | machine of advertisement 222389 | machine of the IPDB pictures 35837 to 35847 | Largest difference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dome-25 | 0.364 | 0.371 | 0.369 | 0.358 | 0.368 | 0.351 | 0.358 | 0.02 |
| dome-26 | 0.47 | 0.479 | 0.48 | 0.465 | 0.476 | 0.463 | 0.47 | 0.017 |
| dome-27 | 0.575 | 0.584 | 0.587 | 0.57 | 0.582 | 0.574 | 0.576 | 0.017 |
| dome-28 | 0.681 | 0.689 | 0.693 | 0.675 | 0.689 | 0.685 | 0.682 | 0.018 |
| dome-29 | 0.786 | 0.795 | not read | 0.778 | 0.794 | 0.794 | 0.79 | 0.017 |

### The drawing of the clear ramp

The operator manual, PDF page 67: the plastic ramp assembly 500-5385-00, drawn in full size. The PDF page stretches the scanned sheet by a tenth, so that its circles are higher than wide; the factors 1.451126 and 1.322581 undo that. 13 of its parts lay it over the board with a residual of 0.0073: the three rings, the two posts between them, the foot of lamp 49, the four fasteners of the metal flap at the ramp's foot, the two screws of the entrance gate's strip and the bend at the end of the exit gate's strip. They enclose every part that the drawing places. Each of them, left out, lies at most 0.009 from where the others put it. Two reads of every part agree within 0.005. Four places rest on this one factory drawing alone: the middle of the exit gate, which the SKILL SHOT sign and the museum hide on every photograph, and the three flash lamps below the ramp. No hole, photograph or table object contradicts them.

Placements:

- `lamp.matrix-25.emitter` (0.359, 0.0): the dome on the back panel, whose bulb stands behind it, 223 units above the board, from 11 photographs through cameras; 7 machines, each by itself, show it within 0.02 along the panel; it moves by at most 0.003 with the lenses and the readers.
- `lamp.matrix-26.emitter` (0.466, 0.0): the dome on the back panel, whose bulb stands behind it, 221 units above the board, from 11 photographs through cameras; 7 machines, each by itself, show it within 0.017 along the panel; it moves by at most 0.003 with the lenses and the readers.
- `lamp.matrix-27.emitter` (0.571, 0.0): the dome on the back panel, whose bulb stands behind it, 221 units above the board, from 11 photographs through cameras; 7 machines, each by itself, show it within 0.017 along the panel; it moves by at most 0.003 with the lenses and the readers.
- `lamp.matrix-28.emitter` (0.678, 0.0): the dome on the back panel, whose bulb stands behind it, 222 units above the board, from 11 photographs through cameras; 7 machines, each by itself, show it within 0.018 along the panel; it moves by at most 0.004 with the lenses and the readers.
- `lamp.matrix-29.emitter` (0.781, 0.0): the dome on the back panel, whose bulb stands behind it, 227 units above the board, from 9 photographs through cameras; 6 machines, each by itself, show it within 0.017 along the panel; it moves by at most 0.005 with the lenses and the readers.
- `lamp.matrix-36.emitter` (0.043, 0.055): the coloured cap over the bulb, above the Joker's eye, 279 units above the board, from 4 photographs through cameras; it moves by at most 0.011 with the lenses and the readers.
- `lamp.matrix-37.emitter` (0.128, 0.05): the coloured cap over the bulb, above the Joker's eye, 274 units above the board, from 4 photographs through cameras; it moves by at most 0.01 with the lenses and the readers.
- `lamp.matrix-49.emitter` (0.881, 0.556): the red cap over the bulb on the clear ramp, at the diverter, 161 units above the board, from 5 photographs through cameras; it moves by at most 0.004 with the lenses and the readers.
- `lamp.matrix-55.emitter` (0.737, 0.142): the bat emblem on the roof of the museum, which the lamp lights from behind, 186 units above the board, from 12 photographs through cameras; it moves by at most 0.001 with the lenses and the readers.
- `coil.driver-9.emitter-2` (0.422, 0.363): the flash lamp below the clear ramp that points to the front. This place rests on one factory drawing alone, the manual's drawing of the ramp, which draws the part itself. 13 parts that the cameras place lay the drawing over the board and enclose the part; the largest residual is 0.0073, and a control that is left out lies at most 0.009 from where the others put it.
- `flasher.driver-2-right.emitter-2` (0.363, 0.305): the left one of the two flash lamps below the clear ramp that point to the rear. This place rests on one factory drawing alone, the manual's drawing of the ramp, which draws the part itself. 13 parts that the cameras place lay the drawing over the board and enclose the part; the largest residual is 0.0073, and a control that is left out lies at most 0.009 from where the others put it.
- `flasher.driver-2-right.emitter-3` (0.424, 0.299): the right one of the two. This place rests on one factory drawing alone, the manual's drawing of the ramp, which draws the part itself. 13 parts that the cameras place lay the drawing over the board and enclose the part; the largest residual is 0.0073, and a control that is left out lies at most 0.009 from where the others put it.
- `flasher.driver-8-right.emitter` (0.737, 0.142): the bat emblem on the roof of the museum; two of the flash lamps stand behind it, 186 units above the board, from 12 photographs through cameras; it moves by at most 0.001 with the lenses and the readers.
- `switch.matrix-28.sensor` (0.353, 0.241): the middle of the gate at the entrance of the clear ramp, halfway between the ends of its strip, 193 units above the board, from 4 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `switch.matrix-29.sensor` (0.913, 0.086): the middle of the gate at the exit of the clear ramp, halfway between the ends of its strip. This place rests on one factory drawing alone, the manual's drawing of the ramp, which draws the part itself. 13 parts that the cameras place lay the drawing over the board and enclose the part; the largest residual is 0.0073, and a control that is left out lies at most 0.009 from where the others put it.
- `switch.matrix-33.sensor` (0.126, 0.465): the middle of the target's face, 30 units above the board, from 4 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `switch.matrix-34.sensor` (0.12, 0.495): the middle of the target's face, 29 units above the board, from 4 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `switch.matrix-35.sensor` (0.111, 0.523): the middle of the target's face, 27 units above the board, from 4 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `switch.matrix-36.sensor` (0.066, 0.105): the Joker's left eye, the opening through which the ball falls onto the switch, 126 units above the board, from 6 photographs through cameras; it moves by at most 0.006 with the lenses and the readers.
- `switch.matrix-37.sensor` (0.138, 0.094): the Joker's right eye, the opening through which the ball falls onto the switch, 115 units above the board, from 6 photographs through cameras; it moves by at most 0.004 with the lenses and the readers.
- `switch.matrix-38.sensor` (0.118, 0.152): the Joker's mouth, the opening through which the ball falls onto the switch, 73 units above the board, from 6 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `switch.matrix-41.sensor` (0.788, 0.467): the middle of the target's face, 33 units above the board, from 3 photographs through cameras; it moves by at most 0.006 with the lenses and the readers.
- `switch.matrix-42.sensor` (0.801, 0.493): the middle of the target's face, 28 units above the board, from 3 photographs through cameras; it moves by at most 0.005 with the lenses and the readers.
- `switch.matrix-43.sensor` (0.807, 0.523): the middle of the target's face, 28 units above the board, from one photograph through a camera, at the height of the target beside it; the retained table's Wall.Sw43, 0.014 away, agrees; it moves by at most 0.007 with the lenses and the readers.

Not used:

- strip-29 on four of the six photographs: both readers could not see the end of the strip there
- the other photographs that the readers saw: fewer than twelve matches with the printed artwork, or parts that are cut off or blurred
- the sign's holder: a strip with a screw in front of the SKILL SHOT sign, first read as the front end of the exit gate's strip; the drawing shows that the gate stands elsewhere
