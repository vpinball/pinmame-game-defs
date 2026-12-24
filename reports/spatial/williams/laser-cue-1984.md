# Laser Cue (Williams 1984) spatial audit

32 switches, 58 lamps and 12 coils have one placement each, except `relay.general-illumination-relay` with 31, 132 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, which its script says was redrawn from a weak image found online; the table draws it edge to edge, and two photographed bare boards confirm it, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Pixel reads by two independent readers who were given the pictures and a list of parts to look for, and saw no table or definition data. One read the playfield picture, the three pictures of the first bare board, the second bare board from above and the target pictures; the other read the second bare board from below, the three wired undersides and two assembled views, which are kept in the reads but not used here. The second reader compared an overlay of the reads of the bare underside with the first and third wired undersides to name their sockets; those sockets serve only as checks of lamp holes. The readers rate the targets' feet and the small holes of the second bare board as less certain.

The curator fitted every page, projected each read onto the table's playfield picture and looked at the pictures wherever two reads disagreed. A read that was taken for the wrong part was dropped, not moved.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-board-a-front` | Pinside topic for-sale-laser-cue-8: bare board, player's end, photographed upside down | 64 | 0.0062 | 0.0064 |
| `bare-board-a-middle` | Pinside topic for-sale-laser-cue-8: bare board, middle, photographed upside down | 50 | 0.0046 | 0.005 |
| `bare-board-a-rear` | Pinside topic for-sale-laser-cue-8: bare board, rear part, photographed upside down | 55 | 0.0054 | 0.0069 |
| `bare-board-b` | IPDB 1414 image 15: another bare board from above | 121 | 0.0096 | 0.0098 |
| `bare-board-b-underside` | IPDB 1414 image 16: the underside of that board, a mirror view | 88 | 0.0099 | 0.0118 |
| `cue-targets` | Pinside topic for-trade-laser-cue-williams-1984: top lanes and the C-U-E targets | 12 | 0.004 | 0.008 |
| `cue-targets-second` | Pinside gallery: top lanes and the C-U-E targets from the left | 11 | 0.0031 | 0.0042 |
| `cue-targets-third` | Pinside topic for-sale-williams-laser-cue-1: the C-U-E targets from the front | 6 | 0.0011 | 0.0041 |
| `drop-targets-down` | Pinside gallery: the bank with all targets down | 10 | 0.0042 | 0.0062 |
| `drop-targets-up` | Pinside topic laser-cue-has-developed-issue-with-drop-targets: the bank with all targets up | 23 | 0.004 | 0.0053 |
| `table-playfield` | Playfield picture of the retained 3.0.2 table, drawn edge to edge | frame | - | - |
| `underside-1` | Pinside topic for-sale-laser-cue-19: wired underside, a mirror view | 28 | 0.0048 | 0.0052 |
| `underside-2` | Pinside topic for-sale-laser-cue-30: wired underside, a mirror view | 28 | 0.0051 | 0.0056 |
| `underside-3` | Pinside topic laser-cue-playfield: wired underside of a removed playfield, a mirror view | 28 | 0.0056 | 0.0067 |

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
- `placement.solenoid-1`: the outhole, where the kicker's arm strikes the ball; the coil hangs below the board.
- `placement.solenoid-2`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-3`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-4`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-5`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-6`: the target that it raises; the coil hangs below the board.
- `placement.solenoid-7`: the middle of the slot of the bank that it drops; the coil hangs below the board.
- `placement.solenoid-11-1`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-2`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-3`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-4`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-5`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-6`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-7`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-8`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-9`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-10`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-11`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-12`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-13`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-14`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-15`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-16`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-17`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-18`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-19`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-20`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-21`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-22`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-23`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-24`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-25`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-26`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-27`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-28`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-29`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-30`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-11-31`: the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox.
- `placement.solenoid-17`: the slot of the kicker arm in the board.
- `placement.solenoid-18`: the jet bumper's centre.
- `placement.solenoid-19`: the jet bumper's centre.
- `placement.solenoid-20`: the jet bumper's centre.
- `placement.switch-9`: the outhole, the slanted opening below the apron where a drained ball rests.
- `placement.switch-15`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-16`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-17`: the jet bumper's centre.
- `placement.switch-18`: the jet bumper's centre.
- `placement.switch-19`: the jet bumper's centre.
- `placement.switch-20`: the slot of the standup target in the board.
- `placement.switch-21`: the slot of the standup target in the board.
- `placement.switch-22`: the slot of the standup target in the board.
- `placement.switch-23`: the slot of the standup target in the board.
- `placement.switch-24`: the hole through which the spinner's crank reaches the long leaf switch below the board, not the blade above it, which the table draws 0.04 to its left.
- `placement.switch-25`: the face of the standup target, which stands with its two neighbours in one long slot.
- `placement.switch-26`: the face of the standup target, which stands with its two neighbours in one long slot.
- `placement.switch-27`: the face of the standup target, which stands with its two neighbours in one long slot.
- `placement.switch-32`: the foot of the weighted leaf switch below the board; its long blade points to the rear and carries the weight about 0.05 further back.
- `placement.switch-33`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-34`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-35`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-36`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-37`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-38`: the slot of the standup target in the board.
- `placement.switch-39`: the slot of the standup target in the board.
- `placement.switch-40`: the slot of the standup target in the board.
- `placement.switch-41`: the slot of the kicker arm in the board; its leaf contacts stand in the round holes beside the slot.
- `placement.switch-42`: the hole in the board behind the rubber, where the leaf switch stands.
