# Teenage Mutant Ninja Turtles (Data East 1991) spatial audit

18 switches, 42 lamps and 23 coils have one placement each, except `coil.driver-14` with 4 and `coil.driver-25` with 2 and `coil.driver-26` with 2 and `coil.driver-27` with 2 and `coil.driver-28` with 2 and `coil.driver-31` with 3 and `coil.driver-32` with 4 and `coil.sol-gi` with 25 and `lamp.l51` with 2 and `switch.left-sling-shot` with 2 and `switch.right-sling-shot` with 2, 122 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a redrawn picture of the whole board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.02 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers listed every insert window, hole and slot of the playfield picture and of two photographs of bare boards on enlarged, randomly shifted tiles with a pixel grid, one reader for each picture. Two more readers each read the turtle heads, the oval windows, the bumper openings, the disc's opening, two drilled holes beside their printed circles, the lane slots, the trough and the undersides. They were given descriptions of the kinds of parts, no coordinates, no definition and no other reader's result.

The curator paired the reads through rough first fits. A control stays out of its page's fit where the other controls miss it by more than 0.018: lamp 21's insert on bare-board-b. Checks left out because the pages disagree: trough-wire-11 on underside-b (0.0227 away). The playfield picture is a redrawn one: its front apron lies up to 0.016 beside the printed boards, so the outhole and the trough switches are measured on photographs.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-board-a` | IPDB 2509, picture 76103: a bare board from above | 104 | 0.0168 | 0.0171 |
| `bare-board-b` | Pinside machine gallery, picture dacd5f5457af: a bare board from above | 101 | 0.0171 | 0.0173 |
| `playfield-picture` | the playfield picture of the retained table: a redrawn picture of a bare board | frame | - | - |
| `stripped-board` | Pinside post 8233585: a board from above, stripped on top and still wired below | 40 | 0.0116 | 0.0128 |
| `underside-a` | Pinside advertisement 215843, picture 11: the whole underside | 23 | 0.0129 | 0.0156 |
| `underside-b` | Pinside advertisement 173169, picture 3: the front of the underside | 11 | 0.0035 | 0.0127 |
| `underside-c` | Pinside advertisement 181204, picture 12: the front of the underside | 13 | 0.0082 | 0.0177 |

## Projections

- `lamp.l1.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l2.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l3.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l4.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l5.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l6.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l7.placement-1`: the round window in the turtle's head; the bulb stands below it, beside the flash lamp of output 32.
- `lamp.l8.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l16.placement-1`: the round window in the turtle's head; the bulb stands below it, beside the flash lamp of output 32.
- `lamp.l17.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l18.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l19.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l20.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l21.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l22.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l23.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l24.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l25.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l26a.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l27.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l28.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l29a.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l30.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l33.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l34a.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l35.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l36.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l37a.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l38.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l41.placement-1`: the round window in the turtle's head; the bulb stands below it, beside the flash lamp of output 32.
- `lamp.l42.placement-1`: the round window in the turtle's head; the bulb stands below it, beside the flash lamp of output 32.
- `lamp.l49.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l50.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l51.placement-1`: the two inserts 30K and 40K, in that order; below each stands one bulb.
- `lamp.l51.placement-2`: the two inserts 30K and 40K, in that order; below each stands one bulb.
- `lamp.l52.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l55.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l56.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l57.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l58.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l59.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l60.placement-1`: the insert; its bulb stands in a socket below it.
- `lamp.l61.placement-1`: the insert; its bulb stands in a socket below it.
- `coil.kisort.placement-1`: the outhole, at the free end of the switch's blade; the coil below it kicks the ball into the trough.
- `coil.kick-ball-to-lane.placement-1`: the last ball of the trough, which the coil throws into the shooter lane.
- `coil.sol-autofire.placement-1`: the slot of the shooter lane's rollover. The kicker stands in front of it and shoots the ball that rests there.
- `coil.sewer-up-kick.placement-1`: the hole; the coil hangs below it.
- `coil.driver-9.placement-1`: the middle of the oval window in the board, below which two of the flash lamps stand.
- `coil.sol-gi.placement-1`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-2`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-3`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-4`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-5`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-6`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-7`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-8`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-9`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-10`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-11`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-12`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-13`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-14`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-15`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-16`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-17`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-18`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-19`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-20`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-21`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-22`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-23`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-24`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.sol-gi.placement-25`: the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper.
- `coil.driver-12.placement-1`: the middle of the oval window in the board, below which two of the flash lamps stand.
- `coil.driver-13.placement-1`: the middle of the oval window in the board, below which two of the flash lamps stand.
- `coil.driver-14.placement-1`: the inserts of lamps 58, 59 and 60, in that order, and the hole at the right edge; a flash lamp stands below each, at the inserts beside the lamp.
- `coil.driver-14.placement-2`: the inserts of lamps 58, 59 and 60, in that order, and the hole at the right edge; a flash lamp stands below each, at the inserts beside the lamp.
- `coil.driver-14.placement-3`: the inserts of lamps 58, 59 and 60, in that order, and the hole at the right edge; a flash lamp stands below each, at the inserts beside the lamp.
- `coil.driver-14.placement-4`: the inserts of lamps 58, 59 and 60, in that order, and the hole at the right edge; a flash lamp stands below each, at the inserts beside the lamp.
- `coil.sewer-open.placement-1`: the hole whose cover the coil opens.
- `coil.driver-17.placement-1`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-18.placement-1`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-19.placement-1`: the pop bumper's centre; the coil is in its body below the board.
- `coil.driver-20.placement-1`: the slot of the slingshot's arm; the coil hangs below the board.
- `coil.driver-21.placement-1`: the slot of the slingshot's arm; the coil hangs below the board.
- `coil.sol-pizza-spin.placement-1`: the middle of the round opening that the disc fills; the motor hangs below it.
- `coil.driver-25.placement-1`: two of the eight inserts in the two rows of round windows that lead to the ramp, the rear one first.
- `coil.driver-25.placement-2`: two of the eight inserts in the two rows of round windows that lead to the ramp, the rear one first.
- `coil.driver-26.placement-1`: two of the eight inserts in the two rows of round windows that lead to the ramp, the rear one first.
- `coil.driver-26.placement-2`: two of the eight inserts in the two rows of round windows that lead to the ramp, the rear one first.
- `coil.driver-27.placement-1`: two of the eight inserts in the two rows of round windows that lead to the ramp, the rear one first.
- `coil.driver-27.placement-2`: two of the eight inserts in the two rows of round windows that lead to the ramp, the rear one first.
- `coil.driver-28.placement-1`: two of the eight inserts in the two rows of round windows that lead to the ramp, the rear one first.
- `coil.driver-28.placement-2`: two of the eight inserts in the two rows of round windows that lead to the ramp, the rear one first.
- `coil.driver-29.placement-1`: the hole at the left edge, with a flash lamp below it.
- `coil.driver-31.placement-1`: the inserts of lamps 56 and 61, each with a flash lamp beside the lamp, and the round window at the right edge in front of the skill shot.
- `coil.driver-31.placement-2`: the inserts of lamps 56 and 61, each with a flash lamp beside the lamp, and the round window at the right edge in front of the skill shot.
- `coil.driver-31.placement-3`: the inserts of lamps 56 and 61, each with a flash lamp beside the lamp, and the round window at the right edge in front of the skill shot.
- `coil.driver-32.placement-1`: the round windows in the heads of Leonardo, Raphael, Donatello and Michelangelo, in that order; below each a flash lamp stands beside the lamp.
- `coil.driver-32.placement-2`: the round windows in the heads of Leonardo, Raphael, Donatello and Michelangelo, in that order; below each a flash lamp stands beside the lamp.
- `coil.driver-32.placement-3`: the round windows in the heads of Leonardo, Raphael, Donatello and Michelangelo, in that order; below each a flash lamp stands beside the lamp.
- `coil.driver-32.placement-4`: the round windows in the heads of Leonardo, Raphael, Donatello and Michelangelo, in that order; below each a flash lamp stands beside the lamp.
- `switch.drain.placement-1`: the free end of the switch's blade, at the outhole.
- `switch.creat-balls.placement-1`: the wire of the switch in the ball trough below the board, where it comes up through the trough's slot.
- `switch.creat-balls-12.placement-1`: the wire of the switch in the ball trough below the board, where it comes up through the trough's slot.
- `switch.creat-balls-13.placement-1`: the wire of the switch in the ball trough below the board, where it comes up through the trough's slot.
- `switch.sw14.placement-1`: the slot of the rollover's wire.
- `switch.sw17.placement-1`: the slot of the rollover's wire.
- `switch.sw18.placement-1`: the slot of the rollover's wire.
- `switch.sw19.placement-1`: the slot of the rollover's wire.
- `switch.sw20.placement-1`: the slot of the rollover's wire.
- `switch.left-sling-shot.placement-1`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.left-sling-shot.placement-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.right-sling-shot.placement-1`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.right-sling-shot.placement-2`: the two holes for the leaf switches behind the slingshot's rubber, the rear one first.
- `switch.sewer-up-kick.placement-1`: the hole that the manhole cover closes; the switch stands at the foot of the kicker below it.
- `switch.bumper2.placement-1`: the pop bumper's centre.
- `switch.bumper1.placement-1`: the pop bumper's centre.
- `switch.bumper3.placement-1`: the pop bumper's centre.
- `switch.t49.placement-1`: the hole for the target's switch at the end of the captive ball's lane.
- `switch.sw50.placement-1`: the star rollover.
- `switch.t55.placement-1`: the slot in which the target stands.

## Extrapolated placements

- `lamp.l51.placement-1`: extrapolated from photographs of two boards that agree within 0.0023 (bare-board-a: 0.0027 beyond its controls, 3 controls held out over 0.0142, worst error 0.0053; bare-board-b: 0.0027 beyond its controls, 3 controls held out over 0.0142, worst error 0.0045).
- `lamp.l51.placement-2`: extrapolated from photographs of two boards that agree within 0.0016 (bare-board-a: 0.0008 beyond its controls, 2 controls held out over 0.0114, worst error 0.0017; bare-board-b: 0.0008 beyond its controls, 2 controls held out over 0.0114, worst error 0.0026).
- `lamp.l52.placement-1`: extrapolated from photographs of two boards that agree within 0.0017 (bare-board-a: 0.0013 beyond its controls, 2 controls held out over 0.0664, worst error 0.0024; bare-board-b: 0.0007 beyond its controls, 2 controls held out over 0.0664, worst error 0.0036).
- `coil.kisort.placement-1`: extrapolated from photographs of two boards that agree within 0.0078 (underside-a: 0.0081 beyond its controls, 2 controls held out over 0.0518, worst error 0.0116; underside-c: 0.0122 beyond its controls, 2 controls held out over 0.069, worst error 0.0085).
- `coil.sol-autofire.placement-1`: extrapolated from photographs of two boards that agree within 0.0099 (bare-board-a: 0.0573 beyond its controls, 5 controls held out over 0.1179, worst error 0.012; bare-board-b: 0.0573 beyond its controls, 5 controls held out over 0.1343, worst error 0.0161).
- `coil.sol-gi.placement-1`: extrapolated from photographs of two boards that agree within 0.0021 (bare-board-a: 0.0061 beyond its controls, 2 controls held out over 0.0559, worst error 0.0026; bare-board-b: 0.0065 beyond its controls, 2 controls held out over 0.0559, worst error 0.0044).
- `coil.sol-gi.placement-2`: extrapolated from photographs of two boards that agree within 0.0021 (bare-board-a: 0.0002 beyond its controls, 2 controls held out over 0.0117, worst error 0.004; bare-board-b: 0.0006 beyond its controls, 2 controls held out over 0.0117, worst error 0.0064).
- `coil.sol-gi.placement-3`: extrapolated from photographs of two boards that agree within 0.0023 (bare-board-a: 0.0001 beyond its controls, 2 controls held out over 0.0117, worst error 0.004; bare-board-b: 0.0005 beyond its controls, 2 controls held out over 0.0117, worst error 0.0064).
- `coil.sol-gi.placement-4`: extrapolated from photographs of two boards that agree within 0.0023 (bare-board-a: 0.0864 beyond its controls, 8 controls held out over 0.2049, worst error 0.0061; bare-board-b: 0.0864 beyond its controls, 8 controls held out over 0.2049, worst error 0.01).
- `coil.sol-gi.placement-8`: extrapolated from photographs of two boards that agree within 0.0034 (bare-board-a: 0.0488 beyond its controls, 3 controls held out over 0.1471, worst error 0.0054; bare-board-b: 0.0514 beyond its controls, 3 controls held out over 0.1471, worst error 0.0079).
- `coil.sol-gi.placement-11`: extrapolated from photographs of two boards that agree within 0.0009 (bare-board-a: 0.003 beyond its controls, 2 controls held out over 0.0125, worst error 0.0011; bare-board-b: 0.0021 beyond its controls, 2 controls held out over 0.0125, worst error 0.0022).
- `coil.sol-gi.placement-14`: extrapolated from photographs of two boards that agree within 0.0009 (bare-board-a: 0.0052 beyond its controls, 2 controls held out over 0.0317, worst error 0.0053; bare-board-b: 0.0052 beyond its controls, 2 controls held out over 0.0268, worst error 0.0046).
- `coil.driver-31.placement-3`: extrapolated from photographs of two boards that agree within 0.0022 (bare-board-a: 0.036 beyond its controls, 2 controls held out over 0.0864, worst error 0.0141; bare-board-b: 0.0366 beyond its controls, 2 controls held out over 0.0864, worst error 0.0157).
- `switch.drain.placement-1`: extrapolated from photographs of two boards that agree within 0.0078 (underside-a: 0.0081 beyond its controls, 2 controls held out over 0.0518, worst error 0.0116; underside-c: 0.0122 beyond its controls, 2 controls held out over 0.069, worst error 0.0085).
- `switch.sw14.placement-1`: extrapolated from photographs of two boards that agree within 0.0099 (bare-board-a: 0.0573 beyond its controls, 5 controls held out over 0.1179, worst error 0.012; bare-board-b: 0.0573 beyond its controls, 5 controls held out over 0.1343, worst error 0.0161).
- `switch.sw17.placement-1`: extrapolated from photographs of two boards that agree within 0.0028 (bare-board-a: 0.0319 beyond its controls, 2 controls held out over 0.0843, worst error 0.0095; bare-board-b: 0.0268 beyond its controls, 3 controls held out over 0.1204, worst error 0.01).
- `switch.t49.placement-1`: extrapolated from photographs of two boards that agree within 0.0025 (bare-board-a: 0.0583 beyond its controls, 11 controls held out over 0.1271, worst error 0.0042; bare-board-b: 0.058 beyond its controls, 11 controls held out over 0.1271, worst error 0.0065).

## The parts above the board and on the back panel

30 more placements, all `validated`. They come from photographs through cameras, 16 photographs of 6 machines, except one lamp on the ramp, which the manual's drawing places. A part must stay within 0.02 of its place for every mixture of the readers' reads and every lens that the controls allow; a part of the back panel must do so along the panel.

The controls were not read by eye. Each photograph was matched to the table's playfield picture by the printed artwork, one control was kept in each cell of the board, and matches that no camera explains were removed.

The cameras use the retained table's coordinates: y 0 is the rear edge of its playfield picture and y 1 the front edge. Heights are in the table's units, 952 of which are the board's width.

Every part takes the place that the photographs measure; no object of the table supplies or checks one.

The seven letters and the two domes stand on the sign that crosses the board above its rear part. The four caps stand on the sign at the entrance of the ramp, over the left part of the board. Those bulbs light a cap or a letter from behind, so the cap or the letter is recorded.

The left exit switch of the ramp is hidden behind the clear plastic on most photographs. Only the two that show its blade were used, and they are of two machines.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `ad-171398-8` | machine of advertisement 171398 | 45 | 6.8 | 15.1 |
| `ad-173169-18` | machine of advertisement 173169 | 42 | 6.3 | 13.5 |
| `gallery-05c006441dc0` | first machine of the Pinside gallery | 14 | 1.1 | 1.9 |
| `gallery-3f822943a20b` | first machine of the Pinside gallery | 19 | 2.8 | 5.6 |
| `gallery-4106b47b3840` | first machine of the Pinside gallery | 28 | 3.5 | 6.8 |
| `gallery-54eb7d92623f` | second machine of the Pinside gallery | 12 | 1.5 | 2.4 |
| `gallery-7155e421fe1c` | second machine of the Pinside gallery | 12 | 1.0 | 1.8 |
| `gallery-86ce0bafd23e` | first machine of the Pinside gallery | 21 | 4.2 | 8.0 |
| `gallery-ac9b40b1dee9` | first machine of the Pinside gallery | 16 | 2.7 | 4.8 |
| `gallery-aedd33c8800f` | first machine of the Pinside gallery | 22 | 4.0 | 8.9 |
| `gallery-af774e22fe00` | first machine of the Pinside gallery | 26 | 3.8 | 7.3 |
| `ipdb-45824` | machine of the IPDB pictures 45824 to 45831 | 42 | 3.7 | 8.8 |
| `ipdb-45825` | machine of the IPDB pictures 45824 to 45831 | 25 | 3.4 | 7.3 |
| `ipdb-45826` | machine of the IPDB pictures 45824 to 45831 | 21 | 3.6 | 6.9 |
| `ipdb-45827` | machine of the IPDB pictures 45824 to 45831 | 22 | 4.5 | 9.6 |
| `ipdb-9798` | machine of the IPDB pictures 9797 and 9798 | 39 | 2.8 | 6.0 |

| Part | x | y | Height | Photographs | Largest misfit, pixels | Mixed | Worst |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| explosion-left | 0.092 | 0.0 | 153 | 2 | 4.4 | 0.005 | 0.011 |
| explosion-middle | 0.131 | 0.0 | 150 | 2 | 2.2 | 0.004 | 0.005 |
| explosion-ray | 0.092 | 0.0 | 149 | 2 | 2.9 | 0.004 | 0.006 |
| explosion-right | 0.172 | 0.0 | 154 | 3 | 5.4 | 0.004 | 0.017 |
| ramp-screw-front-left | 0.903 | 0.246 | 131 | 6 | 17.1 | 0.004 | 0.006 |
| ramp-screw-front-right | 0.982 | 0.247 | 129 | 6 | 19.3 | 0.006 | 0.008 |
| ramp-screw-rear-left | 0.906 | 0.159 | 139 | 6 | 26.2 | 0.006 | 0.008 |
| ramp-screw-rear-right | 0.985 | 0.16 | 143 | 6 | 17.8 | 0.008 | 0.012 |
| ramp-switch-32 | 0.772 | 0.123 | 92 | 6 | 9.5 | 0.006 | 0.016 |
| ramp-switch-40 | 0.689 | 0.143 | 146 | 2 | 2.4 | 0.011 | 0.014 |
| sign-dome-left | 0.258 | 0.137 | 236 | 6 | 15.2 | 0.01 | 0.038 |
| sign-dome-right | 0.707 | 0.136 | 229 | 8 | 27.8 | 0.005 | 0.016 |
| sign-letter-10 | 0.384 | 0.125 | 225 | 7 | 12.2 | 0.002 | 0.004 |
| sign-letter-11 | 0.434 | 0.124 | 224 | 8 | 13.8 | 0.003 | 0.005 |
| sign-letter-12 | 0.484 | 0.124 | 222 | 8 | 12.1 | 0.003 | 0.005 |
| sign-letter-13 | 0.53 | 0.126 | 223 | 8 | 17.3 | 0.003 | 0.006 |
| sign-letter-14 | 0.58 | 0.127 | 225 | 8 | 17.6 | 0.002 | 0.004 |
| sign-letter-15 | 0.629 | 0.127 | 224 | 8 | 17.9 | 0.002 | 0.003 |
| sign-letter-9 | 0.333 | 0.125 | 225 | 6 | 13.0 | 0.003 | 0.009 |
| skill-shot-cap-31 | 0.161 | 0.214 | 170 | 6 | 10.1 | 0.003 | 0.009 |
| skill-shot-cap-32 | 0.186 | 0.209 | 165 | 7 | 15.2 | 0.003 | 0.007 |
| skill-shot-cap-39 | 0.252 | 0.199 | 164 | 7 | 12.5 | 0.003 | 0.006 |
| skill-shot-cap-40 | 0.283 | 0.196 | 165 | 7 | 10.8 | 0.003 | 0.007 |
| spinner | 0.812 | 0.373 | 100 | 5 | 5.1 | 0.003 | 0.009 |
| target-25 | 0.09 | 0.414 | 24 | 5 | 4.9 | 0.004 | 0.005 |
| target-26 | 0.086 | 0.44 | 21 | 5 | 6.7 | 0.003 | 0.005 |
| target-27 | 0.085 | 0.468 | 20 | 5 | 3.4 | 0.003 | 0.004 |
| target-28 | 0.086 | 0.495 | 22 | 5 | 5.0 | 0.003 | 0.004 |
| target-29 | 0.084 | 0.523 | 21 | 3 | 2.9 | 0.006 | 0.01 |
| target-30 | 0.079 | 0.55 | 18 | 3 | 4.5 | 0.006 | 0.008 |
| target-33 | 0.481 | 0.34 | 23 | 8 | 2.9 | 0.001 | 0.003 |
| target-34 | 0.539 | 0.329 | 24 | 8 | 5.9 | 0.001 | 0.003 |
| target-35 | 0.595 | 0.316 | 22 | 9 | 7.9 | 0.002 | 0.004 |
| target-36 | 0.818 | 0.468 | 22 | 5 | 9.6 | 0.002 | 0.004 |
| target-37 | 0.825 | 0.495 | 21 | 4 | 12.8 | 0.002 | 0.003 |
| target-38 | 0.832 | 0.52 | 20 | 3 | 11.4 | 0.002 | 0.003 |

The columns Mixed and Worst say how far a part can lie from its recorded place. Both try every lens. Mixed takes the readers' own points in every mixture. Worst moves all reads the worst way at once, by the largest difference between two readers.

The focal lengths tried, in lengths of each photograph's long side: `ipdb-45824` 1.127 to 1.236; `ipdb-45825` 1.083 to 1.142; `ipdb-45826` 1.078 to 1.131; `ipdb-45827` 1.041 to 1.098; `ipdb-9798` 1.433 to 1.581; `gallery-af774e22fe00` 1.08 to 1.132; `gallery-ac9b40b1dee9` 1.067 to 1.109; `gallery-05c006441dc0` 1.135 to 1.151; `gallery-4106b47b3840` 1.101 to 1.161; `gallery-3f822943a20b` 1.104 to 1.143; `gallery-aedd33c8800f` 1.116 to 1.179; `gallery-86ce0bafd23e` 1.093 to 1.144; `gallery-7155e421fe1c` 2.046 to 2.289; `gallery-54eb7d92623f` 2.556 to 3.0; `ad-173169-18` 0.747 to 0.799; `ad-171398-8` 0.688 to 0.747. A range ends where the residual of the controls has grown by 10 %, but for the long end of `gallery-54eb7d92623f`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0.

### The explosion on the back panel

Photographs of one machine place the left end, the middle and the right end of its window at x 0.092, 0.131 and 0.172, and the inner end of the level white ray at 0.092. The photographs of two other machines look along each other too closely to give a place on their own. The face of the panel is known, however: it is the rear edge of the board. So each of them gives x and the height by itself:

| Photograph | Machine | x, smallest and largest | Height, smallest and largest |
| --- | --- | --- | --- |
| `ad-173169-18` | machine of advertisement 173169 | 0.09 to 0.094 | 145 to 156 |
| `ipdb-45824` | machine of the IPDB pictures 45824 to 45831 | 0.097 to 0.109 | 115 to 130 |
| `ipdb-45825` | machine of the IPDB pictures 45824 to 45831 | 0.084 to 0.089 | 147 to 149 |

### The drawing of the ramp

The operator manual, PDF page 86: the plastic ramp assembly 500-5337-00, scale 1:1. Four screws of the ramp's clear plastic, placed by the cameras, lay it over the board with a residual of 0.0009. It puts the lamp below the arrow at (0.868, 0.192). With every lens and reader the line of sight to the lit lamp on `ad-171398-8` passes 0.01 to 0.012 beside that place, at a height of 130. The drawing ends the blades of the exit switches 32 and 40 at (0.785, 0.125) and (0.701, 0.121), 0.013 and 0.025 from where the cameras see them on two machines. They are long strips that are bent by hand to meet the ball; the cameras' places are recorded.

Placements:

- `lamp.l9.placement-1` (0.333, 0.125): the middle of the letter T on the TURTLES sign above the rear of the board; the bulb stands behind it, 225 units above the board, from 6 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `lamp.l10.placement-1` (0.384, 0.125): the middle of the letter U on the TURTLES sign above the rear of the board; the bulb stands behind it, 225 units above the board, from 7 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `lamp.l11.placement-1` (0.434, 0.124): the middle of the letter R on the TURTLES sign above the rear of the board; the bulb stands behind it, 224 units above the board, from 8 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `lamp.l12.placement-1` (0.484, 0.124): the middle of the letter T on the TURTLES sign above the rear of the board; the bulb stands behind it, 222 units above the board, from 8 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `lamp.l13.placement-1` (0.53, 0.126): the middle of the letter L on the TURTLES sign above the rear of the board; the bulb stands behind it, 223 units above the board, from 8 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `lamp.l14.placement-1` (0.58, 0.127): the middle of the letter E on the TURTLES sign above the rear of the board; the bulb stands behind it, 225 units above the board, from 8 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `lamp.l15.placement-1` (0.629, 0.127): the middle of the letter S on the TURTLES sign above the rear of the board; the bulb stands behind it, 224 units above the board, from 8 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `lamp.l31.placement-1` (0.161, 0.214): the cap of the lamp on the ramp entrance sign, which the lamp lights, 170 units above the board, from 6 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `lamp.l32.placement-1` (0.186, 0.209): the cap of the lamp on the ramp entrance sign, which the lamp lights, 165 units above the board, from 7 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `lamp.l39.placement-1` (0.252, 0.199): the cap of the lamp on the ramp entrance sign, which the lamp lights, 164 units above the board, from 7 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `lamp.l40.placement-1` (0.283, 0.196): the cap of the lamp on the ramp entrance sign, which the lamp lights, 165 units above the board, from 7 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `coil.sol-gi.placement-26` (0.868, 0.192): then the lamp below the orange arrow on the floor of the ramp, where the manual's drawing of the ramp, in full size, has it. The drawing is laid over the board by four screws that the cameras place, and a photograph of the lit lamp looks past that place at a distance of at most 0.012.
- `coil.driver-29.placement-2` (0.258, 0.137): the dome at the left end of the TURTLES sign, 236 units above the board, from 6 photographs through cameras; it moves by at most 0.01 with the lenses and the readers.
- `coil.driver-29.placement-3` (0.707, 0.136): the dome at its right end, 229 units above the board, from 8 photographs through cameras; it moves by at most 0.005 with the lenses and the readers.
- `coil.driver-30.placement-1` (0.131, 0.0): the middle of the window in the painted explosion on the back panel, 150 units above the board; the four flash lamps stand behind it. Photographs of one machine place it through cameras. On two other machines the white ray beside the window ends at most 0.017 farther along the panel. The panel stands on the rear edge of the board, so y is 0.
- `switch.double-target5.placement-1` (0.09, 0.414): the middle of the target's face, 24 units above the board, from 5 photographs through cameras; it moves by at most 0.004 with the lenses and the readers.
- `switch.double-target4.placement-1` (0.086, 0.44): the middle of the target's face, 21 units above the board, from 5 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `switch.double-target3.placement-1` (0.085, 0.468): the middle of the target's face, 20 units above the board, from 5 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `switch.double-target2.placement-1` (0.086, 0.495): the middle of the target's face, 22 units above the board, from 5 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.
- `switch.double-target1.placement-1` (0.084, 0.523): the middle of the target's face, 21 units above the board, from 3 photographs through cameras; it moves by at most 0.006 with the lenses and the readers.
- `switch.double-target1-30.placement-1` (0.079, 0.55): the middle of the target's face, 18 units above the board, from 3 photographs through cameras; it moves by at most 0.006 with the lenses and the readers.
- `switch.sw32.placement-1` (0.772, 0.123): the blade of the switch at the exit of the ramp, 92 units above the board, from 6 photographs through cameras; it moves by at most 0.006 with the lenses and the readers.
- `switch.double-target6.placement-1` (0.481, 0.34): the middle of the target's face, 23 units above the board, from 8 photographs through cameras; it moves by at most 0.001 with the lenses and the readers.
- `switch.double-target6-34.placement-1` (0.539, 0.329): the middle of the target's face, 24 units above the board, from 8 photographs through cameras; it moves by at most 0.001 with the lenses and the readers.
- `switch.double-target7.placement-1` (0.595, 0.316): the middle of the target's face, 22 units above the board, from 9 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `switch.double-target8.placement-1` (0.818, 0.468): the middle of the target's face, 22 units above the board, from 5 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `switch.double-target8-37.placement-1` (0.825, 0.495): the middle of the target's face, 21 units above the board, from 4 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `switch.double-target9.placement-1` (0.832, 0.52): the middle of the target's face, 20 units above the board, from 3 photographs through cameras; it moves by at most 0.002 with the lenses and the readers.
- `switch.sw40.placement-1` (0.689, 0.143): the blade of the switch at the exit of the ramp, 146 units above the board, from 2 photographs through cameras; it moves by at most 0.011 with the lenses and the readers.
- `switch.sw56.placement-1` (0.812, 0.373): the middle of the spinner's wire, 100 units above the board, from 5 photographs through cameras; it moves by at most 0.003 with the lenses and the readers.

Not used:

- The photograph 154900-7: its controls lie only on the front part of the board.
- The photographs 45831, 149766-7, 149766-9 and 173169-34: no camera explains enough of their matches to the playfield picture.
