# Gorgar (Williams 1979) spatial audit

36 switches, 47 lamps and 11 coils have one placement each, except `flasher.snake-pit-flash-lamps` with 2, 95 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a scan of a real board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured each picture on enlarged tiles with a pixel grid. They were given descriptions of the parts, no coordinates, no definition and no other reader's result.

The curator compared every hole of the bare boards with the hole of the playfield picture that the fit puts there, and corrected two exchanged names: one reader numbered the suns and arrows on the right from the front.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `assembled-top-1` | Assembled playfield without its plastics and apron, post 6706293 | 53 | 0.0042 | 0.0046 |
| `assembled-top-2` | Assembled playfield with its plastics, machine gallery | 46 | 0.0054 | 0.0061 |
| `bare-top-1` | Artwork side of a whole bare board, machine gallery | 124 | 0.0042 | 0.0043 |
| `bare-top-2` | Artwork side of a whole bare board, IPDB 1062 picture 45065 | 116 | 0.0078 | 0.0079 |
| `bare-top-3` | Artwork side of a worn bare board, post 5730567 | 97 | 0.0072 | 0.0073 |
| `bare-underside-1` | Rear of the underside of a bare reproduction board, post 5809068 | 37 | 0.0044 | 0.0073 |
| `bare-underside-2` | Whole underside of the same board, left half of the picture in post 5790595 | 80 | 0.0075 | 0.008 |
| `figure-4` | Booklet Figure 4, switch locations, a drawing that is not to scale everywhere; rear edge at the right | 23 | 0.0395 | 0.0511 |
| `lit-front` | Front part of the same lit playfield, machine gallery | 36 | 0.0109 | 0.0189 |
| `lit-rear` | Rear part of a lit playfield, machine gallery | 31 | 0.0038 | 0.0045 |
| `table-playfield` | The table's own playfield picture, a scan of a bare board drawn edge to edge | frame | - | - |
| `wired-underside-1` | Wired underside of the machine of assembled-top-1, post 6706293 | 11 | 0.0047 | 0.0066 |
| `wired-underside-2` | Wired underside of another machine, IPDB 1062 picture 43263, front edge at the top | 11 | 0.0058 | 0.0199 |

## Projections

- `placement.lamp-1`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-2`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-3`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-4`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-5`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-6`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-7`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-8`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-9`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-10`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-11`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-12`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-13`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-14`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-15`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-16`: the opening in the board under the window; the bulb stands in a socket below it.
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
- `placement.lamp-38`: the jet bumper's centre.
- `placement.lamp-39`: the jet bumper's centre.
- `placement.lamp-40`: the jet bumper's centre.
- `placement.lamp-41`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-42`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-43`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-44`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-45`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-46`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-48`: the opening in the board under the window; the bulb stands in a socket below it.
- `placement.lamp-56`: the bulb hole in the board; the bulb shines through the round window of the apron.
- `placement.solenoid-1`: the outhole opening in the board, through which the coil below it kicks the ball.
- `placement.solenoid-2`: the eject hole that the coil below it empties.
- `placement.solenoid-3`: the middle target of the bank that it raises.
- `placement.solenoid-4`: the middle target of the bank that it raises.
- `placement.solenoid-5`: the pocket below the snake pit that holds the magnet which this relay grounds; the relay itself, 8L5, sits below the rear left guide at about (0.34, 0.16).
- `placement.solenoid-6-1`: the two bulb holes on either side of the magnet switch hole.
- `placement.solenoid-6-2`: the two bulb holes on either side of the magnet switch hole.
- `placement.solenoid-17`: the jet bumper's centre.
- `placement.solenoid-18`: the jet bumper's centre.
- `placement.solenoid-19`: the jet bumper's centre.
- `placement.solenoid-20`: the slot of the kicker arm in the board.
- `placement.solenoid-21`: the slot of the kicker arm in the board.
- `placement.switch-9`: the outhole opening in the board, in which the drained ball rests.
- `placement.switch-10`: the slot in the board through which the rollover wire stands.
- `placement.switch-11`: the slot in the board through which the rollover wire stands.
- `placement.switch-12`: the slot of the kicker arm in the board; its two leaf contacts stand on either side of the slot.
- `placement.switch-13`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-14`: the opening in the board in which the target stands.
- `placement.switch-15`: the eject hole; the contact that senses the ball is on the kicker assembly below it.
- `placement.switch-16`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-17`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-18`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-19`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-20`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-21`: the middle target of the bank whose series contact it is.
- `placement.switch-22`: the notch in the board behind the bank's slot, where the leaf switch stands.
- `placement.switch-23`: the hole in the board in which the magnet switch stands.
- `placement.switch-24`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-25`: the hole in the board behind the rubber, where the leaf switch stands.
- `placement.switch-26`: the slot in the board through which the rollover wire stands.
- `placement.switch-27`: the slot in the board through which the rollover wire stands.
- `placement.switch-28`: the slot in the board through which the rollover wire stands.
- `placement.switch-29`: the weighted leaf switch below the board.
- `placement.switch-31`: the opening in the board in which the target stands.
- `placement.switch-32`: the opening in the board in which the target stands.
- `placement.switch-33`: the opening in the board in which the target stands.
- `placement.switch-34`: the slot in the board through which the rollover wire stands.
- `placement.switch-35`: the slot in the board through which the rollover wire stands.
- `placement.switch-36`: the slot of the kicker arm in the board; its two leaf contacts stand on either side of the slot.
- `placement.switch-37`: the jet bumper's centre.
- `placement.switch-38`: the jet bumper's centre.
- `placement.switch-39`: the jet bumper's centre.
- `placement.switch-40`: the notch in the board behind the bank's slot, where the leaf switch stands.
- `placement.switch-41`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-42`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-43`: the raised drop target; the contact that reads it is on the target bank below the board.
- `placement.switch-44`: the middle target of the bank whose series contact it is.

## Extrapolated placements

- `placement.solenoid-4`: extrapolated from photographs of two boards that agree within 0.004 (assembled-top-1: 0.0956 beyond its controls, 14 controls held out over 0.1988, worst error 0.0041; lit-rear: 0.0956 beyond its controls, 10 controls held out over 0.2264, worst error 0.0049).
- `placement.switch-18`: extrapolated from photographs of two boards that agree within 0.003 (assembled-top-1: 0.0869 beyond its controls, 12 controls held out over 0.1878, worst error 0.0041; lit-rear: 0.0869 beyond its controls, 10 controls held out over 0.2264, worst error 0.0049).
- `placement.switch-19`: extrapolated from photographs of two boards that agree within 0.004 (assembled-top-1: 0.0956 beyond its controls, 14 controls held out over 0.1988, worst error 0.0041; lit-rear: 0.0956 beyond its controls, 10 controls held out over 0.2264, worst error 0.0049).
- `placement.switch-20`: extrapolated from photographs of two boards that agree within 0.0036 (assembled-top-1: 0.1058 beyond its controls, 16 controls held out over 0.2252, worst error 0.0043; lit-rear: 0.1058 beyond its controls, 10 controls held out over 0.2264, worst error 0.0049).
- `placement.switch-21`: extrapolated from photographs of two boards that agree within 0.004 (assembled-top-1: 0.0956 beyond its controls, 14 controls held out over 0.1988, worst error 0.0041; lit-rear: 0.0956 beyond its controls, 10 controls held out over 0.2264, worst error 0.0049).
- `placement.switch-29`: extrapolated from photographs of two boards that agree within 0.0181 (wired-underside-1: 0.072 beyond its controls, 2 controls held out over 0.2371, worst error 0.0068; wired-underside-2: 0.072 beyond its controls, 2 controls held out over 0.1946, worst error 0.0272).
- `placement.switch-30`: extrapolated from photographs of two boards that agree within 0.0141 (assembled-top-2: 0.0077 beyond its controls, 2 controls held out over 0.0457, worst error 0.0047; lit-rear: 0.0381 beyond its controls, 5 controls held out over 0.0996, worst error 0.004).
