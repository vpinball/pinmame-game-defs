# Blackout (Williams 1980) spatial audit

34 switches, 49 lamps and 9 coils have one placement each, 92 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a scan of a real board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Pixel reads by independent readers who were given the images and a list of parts to look for, and saw no table or definition data. Handbook Figure 4 was read on crops that start 300 pixels below the top of the page; its reads carry that offset here. The small screw holes along the edges of the two boards were read in a separate pass, and so were the printed marks around the top 3-bank, which were placed by eye from their neighbours.

The curator fitted every page, projected each read onto the table's playfield picture and looked at the images wherever two reads disagreed. A read that was taken for the wrong part was dropped, not moved.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `assembled` | Pinside gallery: an assembled playfield from above the player's end | 43 | 0.0056 | 0.0064 |
| `assembled-rear` | Pinside gallery: the rear two thirds of an assembled playfield | 18 | 0.0024 | 0.0036 |
| `assembled-rear-right` | Pinside gallery: the rear of an assembled playfield from the front left, the top 3-bank up | 32 | 0.0036 | 0.0038 |
| `bare-board` | Pinside forum post 5716398: a stripped board, inserts out, seen from the player's side | 99 | 0.0059 | 0.0061 |
| `figure-4` | instruction booklet PDF page 10, Figure 4 (switch locations): the native page scan | 19 | 0.0106 | 0.0131 |
| `front-without-apron` | Pinside forum post 9266933: the front of an assembled playfield with the apron off, seen from the rear | 20 | 0.0116 | 0.013 |
| `rear-targets-down` | IPDB 317 image 4: the rear of an assembled playfield, the top 3-bank down | 25 | 0.0033 | 0.0037 |
| `sanded-board` | Pinside forum post 9267614: another stripped board, sanded, inserts in | 111 | 0.0039 | 0.0041 |
| `table-playfield` | BO-Playfield_GI-ON.png of the retained table: the scan of a real playfield on which its authors placed every post, drawn edge to edge, with the drilled holes, the outhole opening and the screw holes under the apron | frame | - | - |
| `underside` | IPDB 317 image 9: a wired underside, player's end at the top | 14 | 0.0062 | 0.0135 |
| `underside-front` | Pinside forum post 6838974: the front of another machine's wired underside, player's end at the left | 11 | 0.0051 | 0.0196 |

## Projections

- `placement.lamp-1`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-2`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-3`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-4`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-5`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-6`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-7`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-8`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-9`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-10`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-12`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-13`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-14`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-15`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-16`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-17`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-18`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-19`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-20`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-21`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-22`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-23`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-24`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-25`: the jet bumper's centre.
- `placement.lamp-26`: the jet bumper's centre.
- `placement.lamp-27`: the jet bumper's centre.
- `placement.lamp-28`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-29`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-30`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-31`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-32`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-33`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-34`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-35`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-36`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-37`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-38`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-39`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-40`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-41`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-42`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-43`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-44`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-45`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-46`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-47`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-48`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-49`: the opening in the board under the insert; the bulb stands in a socket below it, which the wired underside shows within 0.015 of the opening.
- `placement.lamp-56`: the round hole in the board through which the bulb shines.
- `placement.solenoid-1`: the outhole opening in the board, through which the coil below it kicks the ball.
- `placement.solenoid-4`: the middle of the slot of the bank that it raises.
- `placement.solenoid-5`: the middle of the slot of the bank that it raises.
- `placement.solenoid-6`: the eject hole that the coil below it empties.
- `placement.solenoid-17`: the jet bumper's centre.
- `placement.solenoid-18`: the jet bumper's centre.
- `placement.solenoid-19`: the jet bumper's centre.
- `placement.solenoid-20`: the slot of the kicker arm in the board.
- `placement.solenoid-21`: the slot of the kicker arm in the board.
- `placement.switch-9`: the outhole opening in the board, which the drained ball rests in.
- `placement.switch-18`: the hole through which the spinner's crank reaches the leaf switch below the board, not the blade above it.
- `placement.switch-19`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-21`: the jet bumper's centre.
- `placement.switch-22`: the jet bumper's centre.
- `placement.switch-23`: the jet bumper's centre.
- `placement.switch-25`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-26`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-27`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-28`: the middle of the slot of the bank whose series contact it is.
- `placement.switch-33`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-34`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-35`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-36`: the middle of the slot of the bank whose series contact it is.
- `placement.switch-37`: the hole through which the spinner's crank reaches the leaf switch below the board, not the blade above it.
- `placement.switch-38`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-39`: the hole through which the spinner's crank reaches the leaf switch below the board, not the blade above it.
- `placement.switch-40`: the eject hole; the contact that senses the ball is on the kicker assembly below it.
- `placement.switch-43`: the slot of the kicker arm in the board; its two leaf contacts stand on either side of the slot.
- `placement.switch-44`: the slot of the kicker arm in the board; its two leaf contacts stand on either side of the slot.
