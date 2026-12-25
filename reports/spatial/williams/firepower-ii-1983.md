# Firepower II (Williams 1983) spatial audit

39 switches, 54 lamps and 11 coils have one placement each, except `relay.general-illumination-relay` with 22, 125 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, which the table draws edge to edge; photographs of two bare boards confirm it, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Pixel reads by two independent readers who were given the pictures and a list of parts to look for, and saw no table or definition data. One read the playfield picture, the two bare boards and the three playfields from above in three rounds; the other read the seven pictures of three wired undersides, turned over so that left and right match the top view, in four rounds. After the first round the second reader was asked for named openings in the wood, so the names of those reads follow the list and only the pixels are independent. For the tilt switch two more readers worked apart on enlarged crops of the undersides; their reads are in photo-reads-tilt beside the retained reads.

The curator fitted every page, projected each read onto the table's playfield picture and looked at the pictures wherever two reads disagreed, and at every read of the ball ramp, the shooter lane, the gates and the tilt switch. A read that was taken for the wrong part was dropped, not moved.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-board-a` | Pinside topic wanted-firepower-2-playfield-image: bare board, whole | 129 | 0.0192 | 0.021 |
| `bare-board-b` | Pinside topic firepower-ii-playfield-2: sanded bare board with its inserts | 112 | 0.0128 | 0.013 |
| `from-above-1` | Pinside topic the-firepower-ii-loungemembers-and-fans-: whole playfield, most plastics off | 65 | 0.0077 | 0.0098 |
| `from-above-2` | Pinside topic for-sale-firepower-ii-45: playfield, assembled | 40 | 0.0071 | 0.0081 |
| `from-above-3` | Pinside topic the-firepower-ii-loungemembers-and-fans-: playfield, assembled, rear at the left | 52 | 0.0077 | 0.0107 |
| `table-playfield` | Playfield picture of the retained 1.1 table, drawn edge to edge | frame | - | - |
| `underside-1a` | Pinside topic playfield-undersides-pics-pics-pics, page 2: wired underside, picture 1 of five from the rear to the player, turned a quarter and mirrored | 10 | 0.0169 | 0.0638 |
| `underside-1b` | Pinside topic playfield-undersides-pics-pics-pics, page 2: wired underside, picture 2 of five from the rear to the player, turned a quarter and mirrored | 15 | 0.0094 | 0.0266 |
| `underside-1c` | Pinside topic playfield-undersides-pics-pics-pics, page 2: wired underside, picture 3 of five from the rear to the player, turned a quarter and mirrored | 14 | 0.0083 | 0.0117 |
| `underside-1d` | Pinside topic playfield-undersides-pics-pics-pics, page 2: wired underside, picture 4 of five from the rear to the player, turned a quarter and mirrored | 8 | 0.0081 | 0.0281 |
| `underside-1e` | Pinside topic playfield-undersides-pics-pics-pics, page 2: wired underside, picture 5 of five from the rear to the player, turned a quarter and mirrored | 7 | 0.005 | 0.0169 |
| `underside-2` | Pinside topic for-sale-firepower-ii-47: wired underside, a mirror view | 16 | 0.0085 | 0.014 |
| `underside-3` | Pinside topic for-sale-firepower-ii-44: wired underside, a mirror view | 26 | 0.0111 | 0.0308 |

## Projections

- `placement.lamp-6`: the opening in the board under the insert; the bulb stands in a socket below it.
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
- `placement.lamp-41`: the jet bumper's centre.
- `placement.lamp-42`: the jet bumper's centre.
- `placement.lamp-43`: the jet bumper's centre.
- `placement.lamp-44`: the jet bumper's centre.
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
- `placement.solenoid-1`: the left end of the ball ramp's opening, where the kicker strikes the drained ball; the coil stands beside it.
- `placement.solenoid-2`: the right end of the ball ramp's opening, where the thrower strikes the first waiting ball; the coil stands beside it.
- `placement.solenoid-3`: the saucer that it empties; the coil hangs below the board.
- `placement.solenoid-4`: the opening in the board under the orbit's arrow insert; the bulb stands in a socket below it.
- `placement.solenoid-11-1`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-2`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-3`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-4`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-5`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-6`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-7`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-8`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-9`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-10`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-11`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-12`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-13`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-14`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-15`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-16`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-17`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-18`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-19`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-20`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-21`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-11-22`: the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox.
- `placement.solenoid-17`: the slot of the kicker arm in the board.
- `placement.solenoid-18`: the slot of the kicker arm in the board.
- `placement.solenoid-19`: the jet bumper's centre.
- `placement.solenoid-20`: the jet bumper's centre.
- `placement.solenoid-21`: the jet bumper's centre.
- `placement.solenoid-22`: the jet bumper's centre.
- `placement.switch-9`: the left end of the ball ramp's opening, where a drained ball lies on the blade of the leaf switch.
- `placement.switch-10`: the right end of the ball ramp's opening, where the first of the two waiting balls lies on the wire of its switch.
- `placement.switch-11`: the second ball's place in the ball ramp, on the wire of the middle switch.
- `placement.switch-12`: the slot in the shooter lane through which the wire of the switch reaches the ball.
- `placement.switch-14`: the hole above the switch at the left end of the cross ramp, under the wire that the ball pushes; the gate itself reaches from there across the ramp.
- `placement.switch-15`: the hole above the switch at the right end of the cross ramp, under the wire that the ball pushes; the gate itself reaches from there across the ramp.
- `placement.switch-16`: the hole in the board where the leaf switch stands.
- `placement.switch-17`: the hole in the board where the leaf switch stands.
- `placement.switch-18`: the hole through which the spinner's crank works its switch below the board; the spinner's blade hangs across the lane beside it.
- `placement.switch-19`: the hole above the switch of the orbit's entry gate; the gate itself hangs across the lane beside it.
- `placement.switch-20`: the hole in the board where the leaf switch stands.
- `placement.switch-22`: the hole in the board where the leaf switch stands.
- `placement.switch-24`: the slot of the release target in the board.
- `placement.switch-25`: the standup target in its slot; its contacts stand below the board.
- `placement.switch-26`: the standup target in its slot; its contacts stand below the board.
- `placement.switch-27`: the standup target in its slot; its contacts stand below the board.
- `placement.switch-28`: the standup target in its slot; its contacts stand below the board.
- `placement.switch-29`: the standup target in its slot; its contacts stand below the board.
- `placement.switch-30`: the standup target in its slot; its contacts stand below the board.
- `placement.switch-31`: the standup target in its slot; its contacts stand below the board.
- `placement.switch-32`: the standup target in its slot; its contacts stand below the board.
- `placement.switch-33`: the standup target in its slot; its contacts stand below the board.
- `placement.switch-40`: the pivot of the orbit's exit gate, whose hub works the switch below the board; the wire arm that the ball pushes reaches from there across the lane.
- `placement.switch-41`: the jet bumper's centre.
- `placement.switch-42`: the jet bumper's centre.
- `placement.switch-43`: the jet bumper's centre.
- `placement.switch-44`: the jet bumper's centre.
- `placement.switch-47`: the slot of the kicker arm in the board; its two leaf switches stand in the round holes at the ends of the slot.
- `placement.switch-48`: the slot of the kicker arm in the board; its two leaf switches stand in the round holes at the ends of the slot.
- `placement.switch-49`: the weight at the end of the leaf switch's long blade, below the board; its contact stack stands about 0.07 of the width to the right and 0.05 of the length nearer the player.

## Extrapolated placements

- `placement.switch-12`: extrapolated from photographs of two boards that agree within 0.0129 (from-above-1: 0.0996 beyond its controls, 6 controls held out over 0.2911, worst error 0.0103; underside-2: 0.0698 beyond its controls, 2 controls held out over 0.1422, worst error 0.0072).
- `placement.switch-31`: extrapolated from photographs of two boards that agree within 0.0047 (from-above-1: 0 beyond its controls, largest leave-one-out error 0.0098; from-above-2: 0.0413 beyond its controls, 8 controls held out over 0.2388, worst error 0.0072).
- `placement.switch-49`: extrapolated from photographs of two boards that agree within 0.0141 (underside-2: 0.0858 beyond its controls, 6 controls held out over 0.181, worst error 0.0121; underside-3: 0.1087 beyond its controls, 10 controls held out over 0.2563, worst error 0.012).
