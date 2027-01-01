# Tee'd Off (Gottlieb 1993) spatial audit

Coverage is **partial**. Not promoted: No source settles the place of switch 80, the optical switch of the right ramp. The manual's drawings print its number on the ramp's channel without a leader and without the part, and such labels stand up to 0.15 away from their parts on the same drawings. No retained photograph shows the opto: two complete machines show a metal bracket with a round fitting on the outer flange of the ramp at the right end of the billboard, which may or may not be its bracket. The placement keeps the table's sw80. A photograph of the ramp from the rear, or with the billboard taken off and the bracket in place, would settle it. Every other placement is validated, and no used playfield device is unplaced.

The definition holds 170 validated placements, 1 observed placement and 90 controlled not-applicable records.

## Frame and method

The frame is the retained table: 952 × 2162 units, SHA-256 `3f8d75c48c84bf6b30fbbc779c9d2a4195ff962aa25eb390eb1642cba9428a60`, extraction manifest `1af01aff73ec4374f50765da7024b971111bd1ae10741ec71e5b40ba676ee629` over 852 files. Table objects: x=raw_x/952, y=raw_y/2162, rounded to six decimal places. Register positions: photographs and the manual's drawings fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron. Parts above or below the board: the manual's drawing, or photographs solved as cameras.
[Pictures, reads and fits](../../../evidence/excerpts/gottlieb.tee-d-off.1993/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| bare-playfield | `photo.tee-d-off.bare-playfield` | 64 | 0.0059 | 0.0061 |
| manual-lamp-drawing | `manual.gottlieb.tee-d-off.1993` | 42 | 0.0063 | 0.0097 |
| manual-parts-drawing | `manual.gottlieb.tee-d-off.1993` | 38 | 0.005 | 0.0057 |
| manual-switch-drawing | `manual.gottlieb.tee-d-off.1993` | 35 | 0.005 | 0.0057 |
| overhead-1 | `photo.tee-d-off.overhead-1` | 55 | 0.0059 | 0.0075 |
| rear-left-1 | `photo.tee-d-off.rear-left-1` | 9 | 0.0024 | 0.0133 |
| right-lane-1 | `photo.tee-d-off.right-lane-1` | 11 | 0.0029 | 0.0036 |
| right-lane-2 | `photo.tee-d-off.right-lane-2` | 7 | 0.0016 | 0.0078 |
| underside-1 | `photo.tee-d-off.underside-1` | 21 | 0.0074 | 0.009 |
| underside-2 | `photo.tee-d-off.underside-2` | 35 | 0.0079 | 0.0093 |

The table objects used lie at most 0.013 from the measured parts. Every check stays within 0.02.

These placements lie outside the controls of their photographs. The photographs of two boards agree on each:

- `switch.matrix-14.sensor`: 0.0056 apart; underside-1: 0.099 beyond its controls, 7 controls held out over 0.2078, worst error 0.0123; underside-2: 0.1225 beyond its controls, 10 controls held out over 0.2921, worst error 0.0097.
- `switch.matrix-24.sensor`: 0.0058 apart; underside-1: 0.1104 beyond its controls, 8 controls held out over 0.2731, worst error 0.0132; underside-2: 0.1843 beyond its controls, 17 controls held out over 0.4148, worst error 0.0141.
- `switch.matrix-34.sensor`: 0.0058 apart; underside-1: 0.1568 beyond its controls, 10 controls held out over 0.3363, worst error 0.0139; underside-2: 0.1738 beyond its controls, 10 controls held out over 0.3729, worst error 0.0142.
- `device.top-right-flasher-1.emitter`: 0.0025 apart; bare-playfield: 0.0397 beyond its controls, 2 controls held out over 0.2066, worst error 0.0079; underside-2: 0.122 beyond its controls, 10 controls held out over 0.3203, worst error 0.016.
- `device.ball-release.effect`: 0.0063 apart; underside-1: 0.2063 beyond its controls, 11 controls held out over 0.4201, worst error 0.0169; underside-2: 0.2105 beyond its controls, 11 controls held out over 0.4388, worst error 0.018.
- `device.outhole-kicker.effect`: 0.0069 apart; underside-1: 0.1535 beyond its controls, 9 controls held out over 0.3127, worst error 0.013; underside-2: 0.1962 beyond its controls, 17 controls held out over 0.4148, worst error 0.0141.

## Parts above and below the board

Thirteen photographs are solved as cameras. They place the six round spot targets, which the table's objects confirm, and the four lamps of the gopher wheel. The last two columns say how far a part can lie from its recorded place, which is the table's or the drawing's where the camera seed names one. Both try every lens. The first moves all reads the worst way at once, by the largest difference between two readers, or by one pixel where the part was read once; the second takes the readers' own points in every mixture, so a part that was read once only feels the lenses. These ten parts stay within 0.02 with the readers' own points.

The golf balls and the cardholder letters are placed by the manual's lamp drawing, which draws them. The photographs agree with it within the limit, but for the five golf balls and the letter of lamp 2 the lenses alone leave more room than that, so these rest on the drawing.

| Part | Measured | Height | From table or drawing | Farthest from its place | With the readers' own points |
| --- | --- | ---: | ---: | ---: | ---: |
| center-target-front | (0.579, 0.368) | 26 | 0.013 | 0.02 | 0.016 |
| center-target-middle | (0.589, 0.345) | 26 | 0.012 | 0.016 | 0.013 |
| center-target-rear | (0.6, 0.32) | 27 | 0.011 | 0.018 | 0.012 |
| golf-ball-1 | (0.404, 0.126) | 248 | 0.01 | 0.028 | 0.026 |
| golf-ball-2 | (0.488, 0.129) | 250 | 0.007 | 0.026 | 0.024 |
| golf-ball-3 | (0.572, 0.117) | 235 | 0.019 | 0.049 | 0.047 |
| golf-ball-4 | (0.653, 0.122) | 242 | 0.014 | 0.044 | 0.042 |
| golf-ball-5 | (0.74, 0.116) | 235 | 0.02 | 0.053 | 0.049 |
| led-12 | (0.534, 0.912) | 100 | 0.006 | 0.008 | 0.008 |
| led-13 | (0.577, 0.901) | 106 | 0.006 | 0.009 | 0.009 |
| led-14 | (0.621, 0.89) | 110 | 0.005 | 0.009 | 0.008 |
| led-15 | (0.665, 0.879) | 115 | 0.004 | 0.008 | 0.007 |
| led-16 | (0.707, 0.868) | 120 | 0.004 | 0.009 | 0.007 |
| led-17 | (0.75, 0.857) | 124 | 0.004 | 0.008 | 0.008 |
| led-2 | (0.072, 0.882) | 92 | 0.019 | 0.022 | 0.021 |
| led-3 | (0.104, 0.882) | 94 | 0.016 | 0.019 | 0.018 |
| led-4 | (0.136, 0.882) | 94 | 0.015 | 0.017 | 0.017 |
| led-5 | (0.168, 0.882) | 97 | 0.013 | 0.017 | 0.015 |
| led-6 | (0.2, 0.883) | 97 | 0.012 | 0.015 | 0.014 |
| led-7 | (0.232, 0.883) | 99 | 0.008 | 0.012 | 0.011 |
| left-target-blue | (0.122, 0.517) | 22 | 0.006 | 0.008 | 0.007 |
| left-target-green | (0.121, 0.568) | 26 | 0.006 | 0.01 | 0.008 |
| left-target-yellow | (0.123, 0.542) | 24 | 0.006 | 0.009 | 0.008 |
| wheel-lamp-front-left | (0.296, 0.644) | -26 |  | 0.019 | 0.007 |
| wheel-lamp-front-right | (0.584, 0.659) | -12 |  | 0.026 | 0.01 |
| wheel-lamp-rear-left | (0.296, 0.582) | -38 |  | 0.016 | 0.011 |
| wheel-lamp-rear-right | (0.605, 0.587) | -30 |  | 0.038 | 0.017 |

The focal lengths tried, in lengths of each photograph's long side: `center-targets-1` 1.027 to 1.071; `center-targets-2` 0.957 to 1.014; `center-targets-3` 1.178 to 1.23; `front-view-1` 0.698 to 0.739; `front-view-2` 0.698 to 0.739; `left-targets-1` 0.671 to 0.728; `left-targets-2` 0.697 to 0.718; `overhead-1` 0.674 to 0.745; `overhead-2` 0.695 to 0.73; `overhead-3` 0.65 to 0.678; `overhead-4` 0.912 to 0.949; `underside-1` 0.705 to 0.87; `underside-2` 0.5 to 1.483. A range ends where the residual of the controls has grown by 10 %, but for the short end of `underside-2`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0.

## Unsettled placements

- `switch.matrix-80.sensor` at (0.630849, 0.070604), the place of the table's `sw80`. No source settles the place of switch 80, the optical switch of the right ramp. The manual's drawings print its number on the ramp's channel without a leader and without the part, and such labels stand up to 0.15 away from their parts on the same drawings. No retained photograph shows the opto: two complete machines show a metal bracket with a round fitting on the outer flange of the ramp at the right end of the billboard, which may or may not be its bracket. The placement keeps the table's sw80. A photograph of the ramp from the rear, or with the billboard taken off and the bracket in place, would settle it.

## General illumination

20 bulbs: Each stands in a hole of its own; the lightbox has 42 more, on relay A. [Count and wiring](../../../evidence/excerpts/gottlieb.tee-d-off.1993/general-illumination.md)

## Projection disclosures

- A part that the table has as an object takes the object's place when the measured one lies within 0.005 of it, and the measured place otherwise. The six round spot targets take the object's place in any case: they stand above the board, and the cameras that measure them leave 0.007 to 0.016 of room.
- Drop target #1 is placed at its own slot, #3 to #5 at a sixth, a half and five sixths of the long slot that they share. The coil that raises the bank is placed at the mean of the table's four targets.
- A coil is placed where it acts on the ball: an upkicker and the top hole at the centre of the hole, a kicking rubber at the slot of its arm, the pop bumper at its centre, the plunger gate at the hole of its post. The ball release and the outhole kicker are placed where they meet the edge of the trough and the outhole, seen from below.
- The twelve switches of the gopher wheel turn with it. All have the placement of its centre, as does its motor.
- The inner and the outer target of a bullseye share one placement, and the lamp of the pop bumper has that of its bumper.
- Feature lamps are placed on their inserts, the general illumination and the flash lamps on their holes. The bulbs stand on brackets below.
- The general illumination has no output of its own. Its twenty bulbs are the placements of relay T, which turns them off.
- The five golf balls of the billboard stand about 240 units above the board, and the twelve LED letters on the cardholders above the apron. They are placed by the manual's lamp drawing, a view from above that draws them.
- The four lamps of the gopher wheel hang below the window. Two undersides solved as cameras place them.
- The lightbox with its lamps and its gopher, the relays and the knocker have no place on the playfield.
