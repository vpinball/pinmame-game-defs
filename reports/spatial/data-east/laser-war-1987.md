# Laser War (Data East 1987) spatial audit

29 switches, 58 lamps and 18 coils have one placement each, except `coil.driver-11` with 29 and `lamp.matrix-41` with 2 and `switch.matrix-14` with 2 and `switch.matrix-15` with 2 and `switch.matrix-21` with 2, 137 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a redrawn picture of the whole board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.0125 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Every picture was read from enlarged, gridded tiles by readers who were given neutral names and descriptions of the features to look for, and neither the table positions nor another reader's result.

Two readers read the features that the first census did not settle, the front end of the board and the trough from new crops, whose middle was moved at random; their mean is used where they agree. The drawing was read once. On the two undersides the census names only kinds of parts (window, slot, hole), so each was paired with the nearest feature of its kind on the fitted picture, and only pairs that fit within 0.0045 became controls. On `underside-a` both readers saw two short wires beside the middle trough switch and differed on which one belongs to it; the upper one is taken, because its end lies 0.006 from the end of that switch's wire on the other board, and the lower one 0.04.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `playfield-picture` | the retained table's playfield picture Playfield.png | frame | - | - |
| `bare-top-a` | a stripped board from above, the whole of it | 121 | 0.0084 | 0.0086 |
| `bare-top-b` | another stripped board from above, its middle and front; the picture is smaller | 13 | 0.0082 | 0.014 |
| `bare-top-c` | a third stripped board from above | 111 | 0.0065 | 0.0066 |
| `bare-top-d` | a fourth stripped board from above, whose front end is not in the picture | 59 | 0.0066 | 0.0071 |
| `underside-a` | a wired board from below | 27 | 0.0043 | 0.0058 |
| `underside-b` | another wired board from below | 19 | 0.0039 | 0.0052 |
| `drawing` | manual PDF page 24 (printed 22): the playfield drawing of the coil location illustration | 75 | 0.0073 | 0.0075 |

## Projections

- `lamp.matrix-3.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-4.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-5.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-6.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-7.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-8.placement-1`: the large insert in the middle of the board, which it shares with the four lamps of the explosion flash, output 1.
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
- `lamp.matrix-41.placement-1`: the two inserts, the left one first; a bulb stands below each.
- `lamp.matrix-41.placement-2`: the two inserts, the left one first; a bulb stands below each.
- `lamp.matrix-42.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-43.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-44.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-45.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-46.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-47.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-48.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-50.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-51.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-52.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-53.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-54.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-55.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-56.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-57.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-58.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-59.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-60.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-61.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-62.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-63.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.matrix-64.placement-1`: the insert; its bulb stands in a socket below it.
- `coil.driver-1.placement-1`: the large insert in the middle of the board, which it shares with lamp 8. Its sleeved sockets stand on brackets below it that can be bent, and they stand elsewhere on each machine photographed, so the lamps take the insert's place.
- `coil.driver-2.placement-1`: the hot dog insert, which it shares with lamp 19. Its sleeved sockets stand on brackets below it that can be bent, and they stand elsewhere on each machine photographed, so the lamps take the insert's place.
- `coil.driver-3.placement-1`: the hot dog insert, which it shares with lamp 27. Its sleeved sockets stand on brackets below it that can be bent, and they stand elsewhere on each machine photographed, so the lamps take the insert's place.
- `coil.driver-4.placement-1`: the hot dog insert, which it shares with lamp 35. Its sleeved sockets stand on brackets below it that can be bent, and they stand elsewhere on each machine photographed, so the lamps take the insert's place.
- `coil.driver-9.placement-1`: the slot through which the arm lifts the ball out of the trough into the shooter lane; the coil hangs below the board.
- `coil.driver-11.placement-1`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-2`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-3`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-4`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-5`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-6`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-7`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-8`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-9`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-10`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-11`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-12`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-13`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-14`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-15`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-16`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-17`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-18`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-19`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-20`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-21`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-22`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-23`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-24`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-25`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-26`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-27`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-28`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-11.placement-29`: the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper.
- `coil.driver-12.placement-1`: the eject hole, where the coil's arm strikes the ball; the coil hangs below the board.
- `coil.driver-13.placement-1`: the eject hole, where the coil's arm strikes the ball; the coil hangs below the board.
- `coil.driver-14.placement-1`: the eject hole, where the coil's arm strikes the ball; the coil hangs below the board.
- `coil.driver-15.placement-1`: the slot of the lane's rollover. The relay is on a small board below the playfield; the kickback coil that it fires stands at the foot of the lane, in front of the slot, and throws the ball back up the lane over it.
- `coil.driver-16.placement-1`: the outhole, at the end of the switch's blade; the coil below it kicks the ball from there into the trough.
- `coil.driver-17.placement-1`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-18.placement-1`: the slot of the slingshot's arm; the coil hangs below the board.
- `coil.driver-19.placement-1`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-21.placement-1`: the slot of the slingshot's arm; the coil hangs below the board.
- `coil.driver-22.placement-1`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-25.placement-1`: for the front lamp, the Ramp Multiplier insert, which it shares with lamp 7.
- `coil.driver-26.placement-1`: for the front lamp, the Green Shield insert, which it shares with lamp 12.
- `switch.matrix-10.placement-1`: the point where the switch's wire enters the ball trough; the switch stands beside it below the board.
- `switch.matrix-11.placement-1`: the point where the switch's wire enters the ball trough; the switch stands beside it below the board.
- `switch.matrix-12.placement-1`: the point where the switch's wire enters the ball trough; the switch stands beside it below the board.
- `switch.matrix-13.placement-1`: the free end of the switch's blade, which reaches over the outhole.
- `switch.matrix-14.placement-1`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-14.placement-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-15.placement-1`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-15.placement-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.matrix-17.placement-1`: the slot of the rollover's wire.
- `switch.matrix-18.placement-1`: the slot of the rollover's wire.
- `switch.matrix-19.placement-1`: the slot of the rollover's wire.
- `switch.matrix-20.placement-1`: the slot of the rollover's wire.
- `switch.matrix-21.placement-1`: the two round holes through which the wires of the two switches pass, the front one first; each switch stands on the board beside its hole, behind a rubber.
- `switch.matrix-21.placement-2`: the two round holes through which the wires of the two switches pass, the front one first; each switch stands on the board beside its hole, behind a rubber.
- `switch.matrix-25.placement-1`: the eject hole; the switch's arm reaches into it from the assembly below the board.
- `switch.matrix-26.placement-1`: the round hole of the star rollover, whose button stands in it.
- `switch.matrix-27.placement-1`: the hole through which the spinner's wire works the switch below the board; the vane hangs about 0.05 of the board's width to the side.
- `switch.matrix-33.placement-1`: the eject hole; the switch's arm reaches into it from the assembly below the board.
- `switch.matrix-34.placement-1`: the round hole of the star rollover, whose button stands in it.
- `switch.matrix-38.placement-1`: the eject hole; the switch's arm reaches into it from the assembly below the board.
- `switch.matrix-39.placement-1`: the round hole of the star rollover, whose button stands in it.
- `switch.matrix-40.placement-1`: the slot of the rollover's wire.
- `switch.matrix-41.placement-1`: the slot of the rollover's wire.
- `switch.matrix-42.placement-1`: the slot of the rollover's wire.
- `switch.matrix-43.placement-1`: the pop bumper's centre.
- `switch.matrix-44.placement-1`: the pop bumper's centre.
- `switch.matrix-45.placement-1`: the pop bumper's centre.
- `switch.matrix-48.placement-1`: the round hole of the star rollover, whose button stands in it.
- `switch.matrix-49.placement-1`: the round hole of the star rollover, whose button stands in it.
- `switch.matrix-50.placement-1`: the round hole of the star rollover, whose button stands in it.
- `switch.matrix-51.placement-1`: the hole through which the spinner's wire works the switch below the board; the vane hangs about 0.05 of the board's width to the side.
- `switch.matrix-52.placement-1`: the slot of the rollover's wire.

## Extrapolated placements

- `coil.driver-11.placement-8`: extrapolated from photographs of two boards that agree within 0.0023 (bare-top-a: 0.0146 beyond its controls, 2 controls held out over 0.0652, worst error 0.0013; bare-top-c: 0.0166 beyond its controls, 2 controls held out over 0.0652, worst error 0.006).
- `coil.driver-11.placement-17`: extrapolated from photographs of two boards that agree within 0.0047 (bare-top-a: 0.0513 beyond its controls, 6 controls held out over 0.1142, worst error 0.0026; bare-top-c: 0.056 beyond its controls, 6 controls held out over 0.1405, worst error 0.0047).
- `coil.driver-11.placement-20`: extrapolated from photographs of two boards that agree within 0.0014 (bare-top-a: 0.0151 beyond its controls, 2 controls held out over 0.0499, worst error 0.0081; bare-top-c: 0.0164 beyond its controls, 2 controls held out over 0.0573, worst error 0.0067).
- `coil.driver-12.placement-1`: extrapolated from photographs of two boards that agree within 0.0044 (bare-top-a: 0.0663 beyond its controls, 9 controls held out over 0.1335, worst error 0.0024; bare-top-c: 0.0707 beyond its controls, 10 controls held out over 0.1497, worst error 0.0081).
- `coil.driver-13.placement-1`: extrapolated from photographs of two boards that agree within 0.0023 (bare-top-a: 0.0276 beyond its controls, 2 controls held out over 0.0754, worst error 0.0059; bare-top-c: 0.0285 beyond its controls, 2 controls held out over 0.0754, worst error 0.0057).
- `coil.driver-15.placement-1`: extrapolated from photographs of two boards that agree within 0.0055 (bare-top-a: 0.0015 beyond its controls, 2 controls held out over 0.2091, worst error 0.0055; bare-top-c: 0.0434 beyond its controls, 5 controls held out over 0.1017, worst error 0.0064).
- `coil.driver-16.placement-1`: extrapolated from photographs of two boards that agree within 0.0075 (underside-a: 0.1827 beyond its controls, 18 controls held out over 0.3997, worst error 0.0123; underside-b: 0.1816 beyond its controls, 11 controls held out over 0.4084, worst error 0.0103).
- `switch.matrix-10.placement-1`: extrapolated from photographs of two boards that agree within 0.004 (underside-a: 0.1423 beyond its controls, 18 controls held out over 0.3997, worst error 0.0123; underside-b: 0.1419 beyond its controls, 11 controls held out over 0.4084, worst error 0.0103).
- `switch.matrix-11.placement-1`: extrapolated from photographs of two boards that agree within 0.0063 (underside-a: 0.1266 beyond its controls, 11 controls held out over 0.2599, worst error 0.0063; underside-b: 0.1264 beyond its controls, 9 controls held out over 0.2625, worst error 0.012).
- `switch.matrix-12.placement-1`: extrapolated from photographs of two boards that agree within 0.0118 (underside-a: 0.1206 beyond its controls, 8 controls held out over 0.2519, worst error 0.0049; underside-b: 0.1206 beyond its controls, 10 controls held out over 0.2625, worst error 0.0117).
- `switch.matrix-13.placement-1`: extrapolated from photographs of two boards that agree within 0.0075 (underside-a: 0.1827 beyond its controls, 18 controls held out over 0.3997, worst error 0.0123; underside-b: 0.1816 beyond its controls, 11 controls held out over 0.4084, worst error 0.0103).
- `switch.matrix-17.placement-1`: extrapolated from photographs of two boards that agree within 0.0055 (bare-top-a: 0.0015 beyond its controls, 2 controls held out over 0.2091, worst error 0.0055; bare-top-c: 0.0434 beyond its controls, 5 controls held out over 0.1017, worst error 0.0064).
- `switch.matrix-25.placement-1`: extrapolated from photographs of two boards that agree within 0.0044 (bare-top-a: 0.0663 beyond its controls, 9 controls held out over 0.1335, worst error 0.0024; bare-top-c: 0.0707 beyond its controls, 10 controls held out over 0.1497, worst error 0.0081).
- `switch.matrix-33.placement-1`: extrapolated from photographs of two boards that agree within 0.0023 (bare-top-a: 0.0276 beyond its controls, 2 controls held out over 0.0754, worst error 0.0059; bare-top-c: 0.0285 beyond its controls, 2 controls held out over 0.0754, worst error 0.0057).
- `switch.matrix-52.placement-1`: extrapolated from photographs of two boards that agree within 0.0094 (bare-top-a: 0.0363 beyond its controls, 2 controls held out over 0.1459, worst error 0.006; bare-top-c: 0.0583 beyond its controls, 2 controls held out over 0.1454, worst error 0.0067).

## Parts above the board and on the back panel

23 more placements, all `validated`, come from photographs through cameras: 15 photographs of 9 machines, read by two readers who did not see each other's reads. A part must stay within 0.02 of its place for every mixture of the two readers' reads and every lens that the controls allow.

The controls were not read by eye. Each photograph was matched to the table's playfield picture by its printed artwork, one control was kept in each cell of the board together with those at the outline, and matches that no camera explains were removed.

The cameras use the table's own coordinates: y 0 is the rear edge of its playfield picture and y 1 the front edge. The picture is stretched in length. The controls of the photographs fit best, and the near-square views fit without leaving several pixels, when 964 units of width go with 2108 units of length and not with the table's 2162; the cameras are fitted in those units, and heights are in units of the width.

Every part takes the place that the photographs measure. Where the table has an object for the part, it must lie within the limit of that place; only the rear yellow dome has none that fits, and it lies inside the controls and the checked parts. The stability figures are distances from the measured place.

The two rear domes stand upright on one plate of the ramp and carry the same cap. All photographs look at them from the front, so they fix the depth of the red one, at the corner, only together with a height. That height is taken from the yellow dome, and three photographs of three machines then give the red dome one by one. The coil location drawing agrees: it has the red dome at (0.049, 0.079) and the yellow one at (0.352, 0.078).

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `ad-195043-21` | machine of advertisement 195043 | 30 | 2.3 | 5.0 |
| `ad-162015-3` | machine of advertisement 162015 | 57 | 2.8 | 5.4 |
| `ad-140894-3` | machine of advertisement 140894 | 40 | 2.9 | 5.2 |
| `archive-254e2675a91c` | machine of gallery picture 254e2675a91c | 33 | 2.1 | 3.8 |
| `ad-195043-19` | machine of advertisement 195043 | 62 | 2.8 | 6.9 |
| `archive-5e4d6e68ccb6` | machine of gallery picture 5e4d6e68ccb6 | 52 | 2.1 | 4.7 |
| `archive-c3e3ddf88116` | machine of gallery picture c3e3ddf88116 | 48 | 2.6 | 6.1 |
| `ad-200502-5` | machine of advertisement 200502 | 40 | 2.2 | 5.6 |
| `ad-226602-4` | machine of advertisement 226602 | 46 | 2.0 | 5.7 |
| `ad-162015-2` | machine of advertisement 162015 | 49 | 2.8 | 6.3 |
| `ad-195043-20` | machine of advertisement 195043 | 54 | 3.4 | 6.7 |
| `ad-195043-22` | machine of advertisement 195043 | 26 | 3.1 | 6.2 |
| `ad-195043-31` | machine of advertisement 195043 | 22 | 2.8 | 4.0 |
| `ad-195043-32` | machine of advertisement 195043 | 22 | 2.9 | 4.3 |
| `post-2937701` | machine of post 2937701 | 20 | 2.4 | 5.2 |

| Part | x | y | Height | Photographs | Largest misfit, pixels | Table object, distance | Mixed | Worst | Drawing |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | --- |
| dome-red-left | 0.058 | 0.423 | 91 | 6 | 19.0 | Flasherlight7, 0.014 | 0.007 | 0.013 | (0.067, 0.428) |
| dome-yellow-front | 0.445 | 0.149 | 111 | 4 | 12.6 | Flasherlight6, 0.01 | 0.004 | 0.008 | (0.444, 0.15) |
| dome-yellow-rear | 0.37 | 0.078 | 168 | 3 | 18.4 | - | 0.004 | 0.009 | (0.352, 0.078) |
| dome-red-rear | 0.043 | 0.079 | 168 | 1 | 0.0 | Flasherlight4, 0.013 | 0.005 | 0.016 | (0.049, 0.079) |
| dome-red-rear-second | 0.044 | 0.08 | 168 | 1 | 0.0 | Flasherlight4, 0.014 | 0.007 | 0.018 | - |
| dome-red-rear-third | 0.044 | 0.069 | 168 | 1 | 0.0 | Flasherlight4, 0.008 | 0.01 | 0.022 | - |
| dome-blue-right | 0.869 | 0.383 | 107 | 4 | 8.6 | Flasherlight8, 0.004 | 0.014 | 0.02 | (0.869, 0.382) |
| lens-left | 0.564 | 0.045 | 100 | 3 | 19.2 | Flasherlight1, 0.013 | 0.004 | 0.006 | - |
| lens-middle | 0.686 | 0.039 | 84 | 2 | 10.0 | Flasherlight2, 0.019 | 0.003 | 0.004 | - |
| lens-right | 0.813 | 0.037 | 83 | 3 | 25.1 | Flasherlight3, 0.017 | 0.008 | 0.018 | - |
| ramp-switch | 0.299 | 0.098 | 95 | 4 | 13.2 | sw29, 0.006 | 0.003 | 0.005 | - |
| cannon-cover | 0.208 | 0.15 | 184 | 4 | 13.1 | l9k, 0.012 | 0.007 | 0.011 | (0.193, 0.157) |
| target-22 | 0.136 | 0.563 | 23 | 5 | 9.8 | sw22, 0.006 | 0.002 | 0.007 | - |
| target-23 | 0.16 | 0.533 | 26 | 5 | 9.6 | sw23, 0.01 | 0.002 | 0.006 | - |
| target-24 | 0.181 | 0.507 | 28 | 4 | 9.6 | sw24, 0.014 | 0.005 | 0.017 | - |
| target-30 | 0.491 | 0.357 | 19 | 5 | 15.8 | sw30, 0.013 | 0.006 | 0.014 | - |
| target-31 | 0.535 | 0.37 | 17 | 5 | 8.8 | sw31, 0.014 | 0.004 | 0.008 | - |
| target-32 | 0.58 | 0.385 | 15 | 5 | 13.7 | sw32, 0.016 | 0.003 | 0.01 | - |
| target-35 | 0.754 | 0.448 | 44 | 3 | 9.0 | sw35, 0.013 | 0.007 | 0.033 | - |
| target-36 | 0.759 | 0.475 | 38 | 3 | 8.3 | sw36, 0.017 | 0.005 | 0.019 | - |
| target-37 | 0.772 | 0.498 | 26 | 3 | 6.1 | sw37, 0.011 | 0.006 | 0.018 | - |

The last two columns say how far a part can lie from its recorded place, which is the table's or the drawing's where the camera seed names one. Both try every lens. The first moves all reads the worst way at once, by the largest difference between two readers, or by one pixel where the part was read once; the second takes the readers' own points in every mixture, so a part that was read once only feels the lenses.

The focal lengths tried, in lengths of each photograph's long side: `ad-195043-21` 0.762 to 0.83; `ad-162015-3` 0.5 to 0.803; `ad-140894-3` 0.758 to 0.86; `archive-254e2675a91c` 0.83 to 0.892; `ad-195043-19` 0.81 to 0.857; `archive-5e4d6e68ccb6` 0.885 to 0.934; `archive-c3e3ddf88116` 0.845 to 0.879; `ad-200502-5` 0.732 to 0.755; `ad-226602-4` 0.913 to 0.96; `ad-162015-2` 0.5 to 1.166; `ad-195043-20` 0.822 to 0.884; `ad-195043-22` 0.687 to 0.79; `ad-195043-31` 0.768 to 0.82; `ad-195043-32` 0.716 to 0.784; `post-2937701` 0.711 to 0.753. A range ends where the residual of the controls has grown by 10 %, or at the edge of the ordinary lenses.

### The lenses of the back panel, machine by machine

Each machine places the three lenses by itself. Two readers read where the back panel stands on the board, beside the lenses; the photograph's own camera turns these points, at the height of the board, into the depth of the panel, and then the foot of each lens, which sits on the panel, into its place along the panel. Neither a height nor a depth comes from another photograph.

| Photograph | Machine | Controls | Depth of the panel | lens-left, x | from the recorded place | lens-middle, x | from the recorded place | lens-right, x | from the recorded place |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `ad-140894-3` | machine of advertisement 140894 | 40 | 0.042 | 0.567 | 0.003 | 0.689 | 0.003 | 0.807 | 0.006 |
| `archive-254e2675a91c` | machine of gallery picture 254e2675a91c | 33 | 0.035 | 0.571 | 0.007 | 0.696 | 0.01 | 0.816 | 0.003 |
| `ad-195043-21` | machine of advertisement 195043 | 30 | 0.037 | 0.569 | 0.005 | 0.689 | 0.003 | 0.808 | 0.005 |
| `ad-162015-3` | machine of advertisement 162015 | 57 | 0.041 | 0.568 | 0.004 | 0.689 | 0.003 | 0.81 | 0.003 |
| `post-2937701`, settles nothing | machine of post 2937701 | 20 | 0.033 | 0.549 | 0.015 | 0.682 | 0.004 | 0.813 | 0.0 |
| `ad-195043-31`, settles nothing | machine of advertisement 195043 | 22 | 0.034 | 0.579 | 0.015 | 0.707 | 0.021 | 0.837 | 0.024 |
| `ad-195043-32`, settles nothing | machine of advertisement 195043 | 22 | 0.03 | 0.569 | 0.005 | 0.7 | 0.014 | 0.833 | 0.02 |

The limit along the panel is 0.02. Over every lens that the controls allow and every mixture of the two readers, the 4 machines stand at most 0.007 apart on lens-left (0.008 from its recorded place), 0.013 apart on lens-middle (0.011 from its recorded place), 0.016 apart on lens-right (0.01 from its recorded place).

One photograph per machine was chosen, the one with the most controls. Three more show the lenses but have only 20 to 22 controls. The machine of post 2937701 agrees on the middle and the right lens and has the left one farther to the left; two more photographs of advertisement 195043's machine have the lenses farther to the right, most of all the right one. They settle nothing.

### The cannon, machine by machine

| Machine | Tip of the barrel | Rear screw of the cover |
| --- | --- | --- |
| 140894 | (0.242, 0.2) | (0.214, 0.151) |
| 195043 | (0.295, 0.185) | (0.205, 0.151) |
| 254e2675a91c | (0.205, 0.197) | (0.21, 0.147) |
| c3e3ddf88116 | (0.248, 0.19) | - |

Placements:

- `lamp.matrix-9.placement-1` (0.208, 0.15): the rear screw of the cannon's cover; the bulbs stand below the cover around it, 184 units above the board, from 4 photographs through cameras; it moves by at most 0.007 with the lenses and the readers, and the table's `l9k` lies 0.012 away; the coil location drawing has it at (0.193, 0.157).
- `lamp.matrix-10.placement-1` (0.208, 0.15): the rear screw of the cannon's cover; the bulbs stand below the cover around it, 184 units above the board, from 4 photographs through cameras; it moves by at most 0.007 with the lenses and the readers, and the table's `l9k` lies 0.012 away; the coil location drawing has it at (0.193, 0.157).
- `lamp.matrix-11.placement-1` (0.208, 0.15): the rear screw of the cannon's cover; the bulbs stand below the cover around it, 184 units above the board, from 4 photographs through cameras; it moves by at most 0.007 with the lenses and the readers, and the table's `l9k` lies 0.012 away; the coil location drawing has it at (0.193, 0.157).
- `lamp.matrix-49.placement-1` (0.21, 0.15): Lamp 49, in the tip of the cannon's barrel: the round cover carries the barrel and turns with it by hand. It stands differently on 4 machines, up to 0.097 apart by the second reader and 0.091 by the first; the limit is 0.02. The bulb at (0.247, 0.193) is the middle of these machines, and they stand 0.009 (machine 140894), 0.049 (machine 195043), 0.042 (machine 254e2675a91c), 0.003 (machine c3e3ddf88116) from it. The placement is therefore not the bulb but the lamp's fixed mounting, a projection of the emitter: the rear of the two screws in the middle of the cannon's cover, at (0.21, 0.15), which doesn't move when the lamp is turned. Two readers put it up to 0.009 apart on 3 machines. Over every lens that the photographs' controls allow it lies up to 0.008 from the placement with the two readers' own points, which decides, and up to 0.011 with all reads moved the worst way at once. At any height from 170 to 200 VPX units the machines are at most 0.014 apart and 0.011 from the placement, which is taken at 186. The bulb lies 0.059 (machine 140894), 0.092 (machine 195043), 0.047 (machine 254e2675a91c), 0.055 (machine c3e3ddf88116) from the placement. The screw stands close to the middle about which the cover turns: on the machine of advertisement 195043 the barrel points far more to the right than on the others, and its screw is still where theirs are. Lamps 9, 10 and 11 and flash output 5 are placed by the same screw.
- `coil.driver-5.placement-1` (0.208, 0.15): the rear screw of the cannon's cover; the bulbs stand below the cover around it, 184 units above the board, from 4 photographs through cameras; it moves by at most 0.007 with the lenses and the readers, and the table's `l9k` lies 0.012 away; the coil location drawing has it at (0.193, 0.157).
- `coil.driver-6.placement-1` (0.37, 0.078): the cap of the yellow dome at the rear, 168 units above the board, from 3 photographs through cameras; it moves by at most 0.004 with the lenses and the readers; the coil location drawing has it at (0.352, 0.078).
- `coil.driver-6.placement-2` (0.445, 0.149): the cap of the yellow dome beside the W lane, 111 units above the board, from 4 photographs through cameras; it moves by at most 0.004 with the lenses and the readers, and the table's `Flasherlight6` lies 0.01 away; the coil location drawing has it at (0.444, 0.15).
- `coil.driver-7.placement-1` (0.043, 0.079): the cap of the red dome in the rear corner, 168 units above the board, from 3 photographs through cameras; it moves by at most 0.005 with the lenses and the readers, and the table's `Flasherlight4` lies 0.013 away; the coil location drawing has it at (0.049, 0.079).
- `coil.driver-7.placement-2` (0.058, 0.423): the cap of the red dome at the left edge, 91 units above the board, from 6 photographs through cameras; it moves by at most 0.007 with the lenses and the readers, and the table's `Flasherlight7` lies 0.014 away; the coil location drawing has it at (0.067, 0.428).
- `coil.driver-8.placement-1` (0.869, 0.383): the cap of the blue dome at the right edge, 107 units above the board, from 4 photographs through cameras; it moves by at most 0.014 with the lenses and the readers, and the table's `Flasherlight8` lies 0.004 away; the coil location drawing has it at (0.869, 0.382).
- `coil.driver-8.placement-2` (0.813, 0.037): the foot of the right lens on the back panel, 83 units above the board, from 3 photographs through cameras; it moves by at most 0.008 with the lenses and the readers, and the table's `Flasherlight3` lies 0.017 away; taken one by one, each with its own camera and its own depth of the panel, 4 machines put it along the panel at 0.807 (machine of advertisement 140894), 0.816 (machine of gallery picture 254e2675a91c), 0.808 (machine of advertisement 195043), 0.81 (machine of advertisement 162015), at most 0.016 apart for every lens and reader.
- `coil.driver-25.placement-2` (0.686, 0.039): the foot of the middle lens on the back panel, 84 units above the board, from 2 photographs through cameras; it moves by at most 0.003 with the lenses and the readers, and the table's `Flasherlight2` lies 0.019 away; taken one by one, each with its own camera and its own depth of the panel, 4 machines put it along the panel at 0.689 (machine of advertisement 140894), 0.696 (machine of gallery picture 254e2675a91c), 0.689 (machine of advertisement 195043), 0.689 (machine of advertisement 162015), at most 0.013 apart for every lens and reader.
- `coil.driver-26.placement-2` (0.564, 0.045): the foot of the left lens on the back panel, 100 units above the board, from 3 photographs through cameras; it moves by at most 0.004 with the lenses and the readers, and the table's `Flasherlight1` lies 0.013 away; taken one by one, each with its own camera and its own depth of the panel, 4 machines put it along the panel at 0.567 (machine of advertisement 140894), 0.571 (machine of gallery picture 254e2675a91c), 0.569 (machine of advertisement 195043), 0.568 (machine of advertisement 162015), at most 0.007 apart for every lens and reader.
- `switch.matrix-22.placement-1` (0.136, 0.563): the middle of the target's face, 23 units above the board, from 5 photographs through cameras; it moves by at most 0.002 with the lenses and the readers, and the table's `sw22` lies 0.006 away.
- `switch.matrix-23.placement-1` (0.16, 0.533): the middle of the target's face, 26 units above the board, from 5 photographs through cameras; it moves by at most 0.002 with the lenses and the readers, and the table's `sw23` lies 0.01 away.
- `switch.matrix-24.placement-1` (0.181, 0.507): the middle of the target's face, 28 units above the board, from 4 photographs through cameras; it moves by at most 0.005 with the lenses and the readers, and the table's `sw24` lies 0.014 away.
- `switch.matrix-29.placement-1` (0.299, 0.098): the slot in the ramp through which the switch's wire reaches, 95 units above the board, from 4 photographs through cameras; it moves by at most 0.003 with the lenses and the readers, and the table's `sw29` lies 0.006 away.
- `switch.matrix-30.placement-1` (0.491, 0.357): the middle of the target's face, 19 units above the board, from 5 photographs through cameras; it moves by at most 0.006 with the lenses and the readers, and the table's `sw30` lies 0.013 away.
- `switch.matrix-31.placement-1` (0.535, 0.37): the middle of the target's face, 17 units above the board, from 5 photographs through cameras; it moves by at most 0.004 with the lenses and the readers, and the table's `sw31` lies 0.014 away.
- `switch.matrix-32.placement-1` (0.58, 0.385): the middle of the target's face, 15 units above the board, from 5 photographs through cameras; it moves by at most 0.003 with the lenses and the readers, and the table's `sw32` lies 0.016 away.
- `switch.matrix-35.placement-1` (0.754, 0.448): the middle of the target's face, 44 units above the board, from 3 photographs through cameras; it moves by at most 0.007 with the lenses and the readers, and the table's `sw35` lies 0.013 away.
- `switch.matrix-36.placement-1` (0.759, 0.475): the middle of the target's face, 38 units above the board, from 3 photographs through cameras; it moves by at most 0.005 with the lenses and the readers, and the table's `sw36` lies 0.017 away.
- `switch.matrix-37.placement-1` (0.772, 0.498): the middle of the target's face, 26 units above the board, from 3 photographs through cameras; it moves by at most 0.006 with the lenses and the readers, and the table's `sw37` lies 0.011 away.

For comparison:

- Of the front yellow dome only advertisement 195043's machine shows the cap clearly. Its foot, read on the photographs of other machines, lies at (0.449, 0.143).

Not used:

- The reads of the blue targets on `ad-226602-4`: the two readers differ by up to 25 pixels.
- The reads of the rear yellow dome on `ad-195043-31`: the two readers took points of the cap that lie 10 pixels apart.
- The photograph ad-178824-5: too few of its matches to the playfield picture survive for a camera.
- The photograph post-3008387: its reads of the front yellow dome miss the common point by more than 50 pixels.
