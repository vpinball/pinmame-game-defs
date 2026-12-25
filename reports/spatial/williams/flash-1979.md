# Flash (Williams 1979) spatial audit

40 switches, 44 lamps and 11 coils have one placement each, except `flasher.flash-lights` with 2 and `lamp.center-right-and-lower-right-star-rollovers` with 2 and `lamp.spinner-and-upper-right-star-rollover` with 2 and `lamp.upper-left-arrows-2` with 2 and `switch.5-bank-standup` with 2 and `switch.left-kicker` with 2 and `switch.right-kicker` with 2, 102 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a redrawn image of a bare board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured each picture on enlarged tiles with a pixel grid. They were given descriptions of the parts, no coordinates, no definition and no other reader's result.

The curator matched each unnamed hole, slot and socket to the hole of the playfield picture at that place, and rejected the matches farther off than .013. The two contacts behind the 5-bank and the spinner's axle are the midpoints of two screw holes read on each board, and the point between the two front targets of the 5-bank is the midpoint of their reads.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `assembled-top-1` | Assembled playfield of the same machine before its restoration, post 7766740 | 38 | 0.0083 | 0.0097 |
| `assembled-top-2` | Assembled playfield of the second machine, market advertisement 164036 | 43 | 0.0079 | 0.0092 |
| `bare-top` | Artwork side of the stripped original board, restoration topic, post 7795628 | 131 | 0.0087 | 0.0096 |
| `bare-underside` | Underside of the same stripped board with its last sockets, post 7795628 | 32 | 0.0108 | 0.0116 |
| `reproduction-top` | Reproduction board with its illumination sockets fitted and lit, post 7809250 | 121 | 0.0141 | 0.0146 |
| `reproduction-underside` | Underside of the same reproduction board with its illumination sockets, post 7808978 | 67 | 0.0132 | 0.0142 |
| `table-playfield` | The table's own playfield picture, a redrawn image of a bare board drawn edge to edge | frame | - | - |
| `wired-underside-1` | Wired underside of the same machine, post 7766740 | 17 | 0.0106 | 0.0135 |
| `wired-underside-2` | Wired underside of a second machine, market advertisement 164036 | 23 | 0.0061 | 0.0077 |

## Projections

- `placement.lamp-2`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-3`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-4`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-5`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-6`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-7`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-8`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-9`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-10`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-12`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-13`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-14`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-15`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-16`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-17`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-18`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-19`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-20`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-21`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-22`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-23`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-24`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-25`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-26`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-27`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-28`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-29`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-30`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-31`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-32`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-33`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-34`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-35`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-36`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-37`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-38`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-39`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-40`: the jet bumper's centre.
- `placement.lamp-41`: the jet bumper's centre.
- `placement.lamp-42`: the jet bumper's centre.
- `placement.lamp-43-1`: the openings in the board under the two arrows; a bulb stands in a socket below each.
- `placement.lamp-43-2`: the openings in the board under the two arrows; a bulb stands in a socket below each.
- `placement.lamp-44-1`: the openings in the board under the spinner's arrow and the upper right star; a bulb stands in a socket below each.
- `placement.lamp-44-2`: the openings in the board under the spinner's arrow and the upper right star; a bulb stands in a socket below each.
- `placement.lamp-45-1`: the openings in the board under the center right and the lower right star; a bulb stands in a socket below each.
- `placement.lamp-45-2`: the openings in the board under the center right and the lower right star; a bulb stands in a socket below each.
- `placement.lamp-56`: the bulb hole in the board; the bulb shines through a window of the apron.
- `placement.solenoid-1`: the outhole opening in the board, through which the coil below it kicks the ball.
- `placement.solenoid-2`: the middle one of the three rear targets that it raises.
- `placement.solenoid-3`: the point between the two front targets that it raises.
- `placement.solenoid-4`: the middle target of the bank that it raises.
- `placement.solenoid-5`: the eject hole that the coil below it empties.
- `placement.solenoid-6-1`: the two sockets below the curved window.
- `placement.solenoid-6-2`: the two sockets below the curved window.
- `placement.solenoid-17`: the jet bumper's centre.
- `placement.solenoid-18`: the jet bumper's centre.
- `placement.solenoid-19`: the jet bumper's centre.
- `placement.solenoid-20`: the slot of the kicker arm in the board.
- `placement.solenoid-21`: the slot of the kicker arm in the board.
- `placement.switch-9`: the round hole of the star button, which presses a leaf switch below the board.
- `placement.switch-10`: the round hole of the star button, which presses a leaf switch below the board.
- `placement.switch-11`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-12`: the slot in the board through which the rollover wire stands.
- `placement.switch-13`: the slot in the board through which the rollover wire stands.
- `placement.switch-14`: the slot in the board through which the rollover wire stands.
- `placement.switch-15`: the slot in the board through which the rollover wire stands.
- `placement.switch-16`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-17`: the middle of the bar that carries the spinning target; the contact stands below the board.
- `placement.switch-18`: the jet bumper's centre.
- `placement.switch-19`: the jet bumper's centre.
- `placement.switch-20`: the jet bumper's centre.
- `placement.switch-21`: the round hole of the star button, which presses a leaf switch below the board.
- `placement.switch-22`: the round hole of the star button, which presses a leaf switch below the board.
- `placement.switch-23`: the round hole of the star button, which presses a leaf switch below the board.
- `placement.switch-24`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-25`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-26`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-27`: the eject hole; the contact that senses the ball is on the kicker assembly below it.
- `placement.switch-28`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-29`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-30`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-31`: the middle target of the bank whose series contact it is.
- `placement.switch-32`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-33`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-34`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-35`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-36`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-37`: the middle target of the bank whose series contact it is.
- `placement.switch-38-1`: the middle of each of the two pairs of screw holes behind the bank, where its two contacts stand.
- `placement.switch-38-2`: the middle of each of the two pairs of screw holes behind the bank, where its two contacts stand.
- `placement.switch-39`: the opening in the board in which the target stands.
- `placement.switch-40`: the opening in the board in which the target stands.
- `placement.switch-41-1`: the holes in the board behind and in front of the kicker arm, in which its two leaf contacts stand.
- `placement.switch-41-2`: the holes in the board behind and in front of the kicker arm, in which its two leaf contacts stand.
- `placement.switch-42-1`: the holes in the board behind and in front of the kicker arm, in which its two leaf contacts stand.
- `placement.switch-42-2`: the holes in the board behind and in front of the kicker arm, in which its two leaf contacts stand.
- `placement.switch-43`: the slot in the board through which the rollover wire stands.
- `placement.switch-44`: the slot in the board through which the rollover wire stands.
- `placement.switch-45`: the slot in the board through which the rollover wire stands.
- `placement.switch-46`: the slot in the board through which the rollover wire stands.
- `placement.switch-47`: the weighted leaf switch below the board.
- `placement.switch-48`: the outhole opening in the board, in which the drained ball rests.

## Extrapolated placements

- `placement.lamp-16`: extrapolated from photographs of two boards that agree within 0.0041 (bare-top: 0.0363 beyond its controls, 5 controls held out over 0.0779, worst error 0.0046; reproduction-top: 0.0401 beyond its controls, 9 controls held out over 0.0804, worst error 0.0103).
- `placement.lamp-56`: extrapolated from photographs of two boards that agree within 0.0052 (bare-top: 0.0631 beyond its controls, 19 controls held out over 0.1788, worst error 0.0074; reproduction-top: 0.068 beyond its controls, 18 controls held out over 0.1788, worst error 0.0098).
- `placement.solenoid-1`: extrapolated from photographs of two boards that agree within 0.007 (bare-top: 0.0988 beyond its controls, 29 controls held out over 0.2063, worst error 0.0069; reproduction-top: 0.1049 beyond its controls, 32 controls held out over 0.2142, worst error 0.0135).
- `placement.switch-47`: extrapolated from photographs of two boards that agree within 0.0102 (wired-underside-2: 0.0839 beyond its controls, 3 controls held out over 0.1684, worst error 0.0101; wired-underside-1: 0.0839 beyond its controls, 4 controls held out over 0.2969, worst error 0.0061).
- `placement.switch-48`: extrapolated from photographs of two boards that agree within 0.007 (bare-top: 0.0988 beyond its controls, 29 controls held out over 0.2063, worst error 0.0069; reproduction-top: 0.1049 beyond its controls, 32 controls held out over 0.2142, worst error 0.0135).

## General illumination

31 bulbs of the playfield's string, every one `validated`. A socket's place is its bulb hole in the board; the two stars are the round holes of the buttons that a bulb lights from below.

| Placement | x | y |
| --- | ---: | ---: |
| `gi.general-illumination.socket-1` | 0.183 | 0.023 |
| `gi.general-illumination.socket-2` | 0.219 | 0.087 |
| `gi.general-illumination.socket-3` | 0.952 | 0.057 |
| `gi.general-illumination.socket-4` | 0.751 | 0.096 |
| `gi.general-illumination.socket-5` | 0.054 | 0.112 |
| `gi.general-illumination.socket-6` | 0.647 | 0.109 |
| `gi.general-illumination.socket-7` | 0.542 | 0.12 |
| `gi.general-illumination.socket-8` | 0.439 | 0.131 |
| `gi.general-illumination.socket-9` | 0.818 | 0.127 |
| `gi.general-illumination.socket-10` | 0.952 | 0.193 |
| `gi.general-illumination.socket-11` | 0.261 | 0.202 |
| `gi.general-illumination.socket-12` | 0.952 | 0.239 |
| `gi.general-illumination.socket-13` | 0.054 | 0.306 |
| `gi.general-illumination.socket-14` | 0.511 | 0.343 |
| `gi.general-illumination.socket-15` | 0.594 | 0.36 |
| `gi.general-illumination.socket-16` | 0.107 | 0.362 |
| `gi.general-illumination.socket-17` | 0.043 | 0.473 |
| `gi.general-illumination.socket-18` | 0.929 | 0.441 |
| `gi.general-illumination.socket-19` | 0.882 | 0.498 |
| `gi.general-illumination.socket-20` | 0.909 | 0.557 |
| `gi.general-illumination.socket-21` | 0.046 | 0.61 |
| `gi.general-illumination.socket-22` | 0.166 | 0.702 |
| `gi.general-illumination.socket-23` | 0.744 | 0.7 |
| `gi.general-illumination.socket-24` | 0.704 | 0.774 |
| `gi.general-illumination.socket-25` | 0.212 | 0.776 |
| `gi.general-illumination.socket-26` | 0.762 | 0.815 |
| `gi.general-illumination.socket-27` | 0.144 | 0.815 |
| `gi.general-illumination.socket-28` | 0.694 | 0.838 |
| `gi.general-illumination.socket-29` | 0.21 | 0.837 |
| `gi.general-illumination.outside-star` | 0.076 | 0.152 |
| `gi.general-illumination.inside-star` | 0.291 | 0.094 |

- `gi.general-illumination.socket-1`: extrapolated from photographs of two boards that agree within 0.0044 (bare-underside: 0.0825 beyond its controls, 3 controls held out over 0.1732, worst error 0.0074; reproduction-top: 0.0795 beyond its controls, 23 controls held out over 0.1651, worst error 0.0149).
- `gi.general-illumination.socket-3`: extrapolated from photographs of two boards that agree within 0.0068 (bare-top: 0.1014 beyond its controls, 33 controls held out over 0.2035, worst error 0.0141; reproduction-top: 0.0418 beyond its controls, 2 controls held out over 0.117, worst error 0.0075).
- `gi.general-illumination.socket-5`: extrapolated from photographs of two boards that agree within 0.0067 (bare-top: 0.0402 beyond its controls, 2 controls held out over 0.1169, worst error 0.0012; reproduction-top: 0.0459 beyond its controls, 2 controls held out over 0.1209, worst error 0.0068).
