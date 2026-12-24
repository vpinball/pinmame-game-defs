# Barracora (Williams 1981) spatial audit

38 switches, 58 lamps and 20 coils have one placement each, 116 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a drawing that its script says was made from a scan of a reproduction board; the table draws it edge to edge, and three photographed boards confirm it, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Pixel reads by three independent readers who were given the pictures and a list of parts to look for, and saw no table or definition data: one read the playfield picture and the three bare boards, one the wired undersides, one the assembled playfields, the two handbook figures, the undersides a second time, and the printed marks and the front edge of the boards. The third reader rates the reads of the drop targets at five to eight pixels, the tilt contact and the ends of the broken leader lines as less certain. The wood ring of the upper eject hole and the flap beside it were read afterwards on the same terms; the flap is dark or blurred on two of its three pictures.

The curator fitted every page, projected each read onto the table's playfield picture and looked at the pictures wherever two reads disagreed. A read that was taken for the wrong part was dropped, not moved.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `assembled` | IPDB 177 image 29: an assembled playfield seen straight from above | 97 | 0.0074 | 0.0078 |
| `assembled-gate` | IPDB 177 image 28: the rear half of an assembled playfield | 34 | 0.007 | 0.0077 |
| `assembled-left` | Pinside gallery: the left side of an assembled playfield | 19 | 0.0044 | 0.0053 |
| `assembled-rear` | IPDB 177 image 33: the rear half of an assembled playfield | 44 | 0.007 | 0.0078 |
| `assembled-second` | IPDB 177 image 32: another assembled playfield | 88 | 0.0055 | 0.006 |
| `bare-board-left` | Pinside post 5582040: the left one of two bare boards, a reproduction with a Mirco Playfields mark | 184 | 0.009 | 0.0093 |
| `bare-board-right` | Pinside post 5582040: the right one of two bare boards | 177 | 0.007 | 0.0073 |
| `figure-2` | instruction booklet PDF page 10, Figure 2 (solenoid locations): the native page scan | 24 | 0.007 | 0.0081 |
| `figure-3` | instruction booklet PDF page 12, Figure 3 (switch locations): the native page scan | 25 | 0.0047 | 0.0053 |
| `left-targets-down` | Pinside gallery: the left drop targets down, level with the board | 21 | 0.0024 | 0.003 |
| `second-underside` | Pinside post 8250703: the wired underside of another machine, player's end at the top | 7 | 0.0042 | 0.0112 |
| `second-underside-front` | Pinside post 8250703: the front of that underside | 20 | 0.0155 | 0.0623 |
| `second-underside-rear` | Pinside post 8250703: the rear of that underside | 15 | 0.005 | 0.0074 |
| `stripped-board` | Pinside post 9168840: the bare board on the left of the picture, seen from below | 157 | 0.0049 | 0.0051 |
| `table-playfield` | Playfield.webp of the retained table: the whole playfield, drawn edge to edge, with every insert, drilled hole, slot and screw hole. The table's script says it was made from a scan of a Classic Playfields board | frame | - | - |
| `underside` | Pinside post 9168840: the whole wired underside, player's end at the bottom | 30 | 0.0132 | 0.0331 |
| `underside-from-front` | Pinside post 9168840: the same underside, player's end at the top | 28 | 0.0167 | 0.0406 |

## Projections

- `placement.lamp-7`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-8`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-9`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-10`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-11`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-12`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-13`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-14`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-15`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-16`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-17`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-18`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-19`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-20`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-21`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-22`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-23`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-24`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-25`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-26`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-27`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-28`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-29`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-30`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-31`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-32`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-33`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-34`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-35`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-36`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-37`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-38`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-39`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-40`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-41`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-42`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-43`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-44`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-45`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-46`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-47`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-48`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-49`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-50`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-51`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-52`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-53`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-54`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-55`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-56`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-57`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-58`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-59`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-60`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-61`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-62`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-63`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-64`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.solenoid-1`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-2`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-3`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-4`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-5`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-6`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-7`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-8`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-9`: the middle of the slot of the bank that it drops; the coil itself hangs below the board near the player's end of the bank.
- `placement.solenoid-10`: the middle of the slot of the bank that it drops; the coil itself hangs below the board near the player's end of the bank.
- `placement.solenoid-11`: the outhole, where the coil's arm strikes the ball; Figure 2 shows the coil itself above the board under the apron, to the right of the outhole.
- `placement.solenoid-12`: the thrower's arm where it enters the shooter end of the long opening; the coil hangs below the board beside it.
- `placement.solenoid-13`: the eject hole that the coil below it empties.
- `placement.solenoid-14`: the eject hole that the coil below it empties.
- `placement.solenoid-17`: the middle of the bare wood on the lane side of the upper eject hole, where the gate that the coil works hangs; the table's gate is 0.01 away. Photographs of two assembled machines show a flap ending above that wood; they lie outside their own controls there and do not show which of the two covered assemblies beside the hole holds the coil.
- `placement.solenoid-18`: the jet bumper's centre.
- `placement.solenoid-19`: the jet bumper's centre.
- `placement.solenoid-20`: the jet bumper's centre.
- `placement.solenoid-21`: the slot of the kicker arm in the board.
- `placement.solenoid-22`: the slot of the kicker arm in the board.
- `placement.switch-9`: the slanted slot of the lane rollover.
- `placement.switch-10`: the eject hole; the contact that senses the ball is on the kicker assembly below it.
- `placement.switch-11`: the eject hole; the contact that senses the ball is on the kicker assembly below it.
- `placement.switch-12`: the drain end of the long opening below the apron, where a drained ball rests; the blade of the outhole switch ends 0.03 to 0.04 to its right on two views of one underside and at it on another.
- `placement.switch-13`: the wire of the ramp switch where a resting ball presses it, in the long opening below the apron.
- `placement.switch-14`: the wire of the ramp switch where a resting ball presses it, in the long opening below the apron.
- `placement.switch-15`: the wire of the ramp switch where a resting ball presses it, in the long opening below the apron.
- `placement.switch-20`: the jet bumper's centre.
- `placement.switch-21`: the jet bumper's centre.
- `placement.switch-22`: the jet bumper's centre.
- `placement.switch-25`: the hole through which the spinner's crank reaches the leaf switch below the board, not the blade above it.
- `placement.switch-26`: the hole through which the turnaround's wire gate reaches the long leaf switch below the board.
- `placement.switch-27`: the slot of the bull's-eye target.
- `placement.switch-28`: the slot of the bull's-eye target.
- `placement.switch-29`: the slot of the kicker arm in the board; its leaf contacts stand in the two holes beside the slot.
- `placement.switch-30`: the slot of the kicker arm in the board; its leaf contacts stand in the two holes beside the slot.
- `placement.switch-33`: the slot of the bull's-eye target.
- `placement.switch-37`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-38`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-39`: the end of the side arm of the five-target slot, where the standup behind the bank stands.
- `placement.switch-40`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-41`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-42`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-43`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-44`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-45`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-46`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-47`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-48`: the drop target in its slot; the contact that reads it is on the target bank below the board.
