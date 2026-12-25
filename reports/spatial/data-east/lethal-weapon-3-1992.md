# Lethal Weapon 3 (Data East 1992) spatial audit

36 switches, 58 lamps and 25 coils have one placement each, except `coil.driver-11` with 33 and `coil.driver-16` with 2 and `coil.driver-9` with 2 and `flasher.driver-3-right` with 2 and `flasher.driver-4-right` with 3 and `flasher.driver-6-right` with 3 and `flasher.driver-8-right` with 2 and `lamp.matrix-18` with 2 and `lamp.matrix-7` with 2 and `lamp.matrix-9` with 2, 176 in all, and every one is `validated` except `switch.matrix-50.sensor`, `flasher.driver-2-right.effect.2`, `flasher.driver-2-right.effect.3`, `flasher.driver-2-right.effect.4`, which are `observed`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a scan of a real board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured each picture on enlarged tiles with a pixel grid, in 33 rounds. They were given descriptions of the parts, no coordinates, no definition and no other reader's result.

The curator compared the pages through their fits. Left out are the reads that a fit puts on another part than the name says: mostly wires-centre-left, freeway and slot-arch, and the rows of the printed art that both photographs of the left targets put elsewhere. On rear-left the first of the red ovals is hidden behind the ramp, so its names there are moved by one. The reader of round 21 compared the three pictures of one region with each other through a fit of the same reads; every other round was read by eye alone.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bank-a` | Assembled playfield, middle and rear, post 3748201 | 45 | 0.0125 | 0.0133 |
| `bank-b` | Assembled playfield, whole, post 3748201 | 62 | 0.0232 | 0.0255 |
| `bank-left` | Raised left target bank of the same machine, post 3649935 | 28 | 0.0136 | 0.015 |
| `bank-left-2` | Raised left target bank of another machine, post 4768912 | 30 | 0.0121 | 0.0129 |
| `banks` | Raised target banks, post 3649935 | 21 | 0.0131 | 0.0197 |
| `board-front` | Front half of the same bare board, post 2395386 | 31 | 0.0068 | 0.0081 |
| `board-rear` | Rear half of the same bare board, post 2395386 | 64 | 0.0221 | 0.0239 |
| `board-whole` | Whole bare board, post 2395386 | 99 | 0.0221 | 0.0227 |
| `front` | Front half of the same playfield, machine gallery | 59 | 0.0236 | 0.026 |
| `front-2` | Front half of a playfield without its apron, post 2392878 | 37 | 0.0129 | 0.0152 |
| `rear` | Rear half of a playfield being stripped, machine gallery | 34 | 0.0202 | 0.0231 |
| `rear-left` | Rear left of a playfield without its building, seen from the left, post 5701217 | 17 | 0.0127 | 0.0173 |
| `repro` | Bare reproduction board, seen from its front edge, post 3597115 | 64 | 0.0244 | 0.0251 |
| `switch-drawing` | Switch location drawing, printed page 25, PDF page 29 | 48 | 0.0202 | 0.0219 |
| `table-playfield` | The table's own playfield picture, a scan of a bare board drawn edge to edge | frame | - | - |
| `top` | Lit playfield without its plastics, post 1284723 | 83 | 0.0144 | 0.0149 |
| `trough` | Ball trough with three balls, large picture of a collage, post 3835251 | 9 | 0.0019 | 0.0054 |
| `under-front` | Wired underside, front, post 6632715 | 14 | 0.0091 | 0.0107 |
| `under-front-whole` | Whole wired underside of the same machine, post 5418116 | 7 | 0.0022 | 0.0072 |
| `under-left-middle` | Wired underside, left middle, machine gallery | 11 | 0.0134 | 0.0205 |
| `under-left-rear` | Wired underside, left rear, machine gallery | 9 | 0.006 | 0.0099 |
| `under-middle` | Wired underside, middle, with a measuring tape, post 5418116 | 13 | 0.0086 | 0.0139 |
| `under-rear` | Wired underside, rear, machine gallery | 8 | 0.0026 | 0.0138 |
| `under-right` | Wired underside, right middle, post 6214454 | 14 | 0.0184 | 0.0358 |
| `under-right-rear` | Wired underside, right rear, machine gallery | 19 | 0.0097 | 0.023 |
| `under-whole` | Whole wired underside, post 8003047 | 32 | 0.0299 | 0.0354 |
| `whole` | Playfield without its plastics, ramps and building, post 5445559 | 112 | 0.0187 | 0.0191 |

## Projections

- `lamp.matrix-1.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-2.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-3.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-4.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-5.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-6.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-7.emitter.1`: the first placement is the front end of the shooter lane's slot, over which the plastic gun of the ball launcher holds one bulb about 0.01 to the right; the second is the FIRE UZI window, with the other bulb below it.
- `lamp.matrix-7.emitter.2`: the first placement is the front end of the shooter lane's slot, over which the plastic gun of the ball launcher holds one bulb about 0.01 to the right; the second is the FIRE UZI window, with the other bulb below it.
- `lamp.matrix-8.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-9.emitter.1`: the two windows in the board; one bulb stands below each.
- `lamp.matrix-9.emitter.2`: the two windows in the board; one bulb stands below each.
- `lamp.matrix-10.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-11.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-12.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-13.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-14.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-15.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-16.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-17.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-18.emitter.1`: the two windows in the board; one bulb stands below each.
- `lamp.matrix-18.emitter.2`: the two windows in the board; one bulb stands below each.
- `lamp.matrix-19.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-20.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-21.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-22.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-23.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-24.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-25.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-26.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-28.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-29.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-30.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-31.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-32.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-34.emitter`: the jet bumper's centre; the bulb is in the bumper's body.
- `lamp.matrix-35.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-36.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-37.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-38.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-39.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-40.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-45.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-46.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-47.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-48.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-49.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-50.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-51.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-52.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-53.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-54.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-55.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-56.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-57.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-58.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-59.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-60.emitter`: the jet bumper's centre; the bulb is in the bumper's body.
- `lamp.matrix-61.emitter`: the jet bumper's centre; the bulb is in the bumper's body.
- `lamp.matrix-62.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-63.emitter`: the window in the board; the bulb stands in a socket below it.
- `lamp.matrix-64.emitter`: the window in the board; the bulb stands in a socket below it.
- `coil.driver-1.effect`: the front end of the ball trough, where the outhole kicker strikes the drained ball.
- `coil.driver-2.effect`: the rear end of the ball trough's slot, from which the coil lifts the ball into the shooter lane.
- `coil.driver-4.effect`: the ball's hole in the board; the coil and the switch hang below it.
- `coil.driver-5.effect`: the ball's hole in the board; the coil and the switch hang below it.
- `coil.driver-6.effect`: the middle one of the three drop targets that it raises.
- `coil.driver-7.effect`: the middle one of the three drop targets that it raises.
- `coil.driver-9.effect.1`: two clip sockets on brackets under the building, the rear one first, and the building's front, behind which two more sockets stand beside lamp 44.
- `coil.driver-9.effect.2`: two clip sockets on brackets under the building, the rear one first, and the building's front, behind which two more sockets stand beside lamp 44.
- `coil.driver-11.emitter.1`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.2`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.3`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.4`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.5`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.6`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.7`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.8`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.9`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.10`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.11`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.12`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.13`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.14`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.15`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.16`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.17`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.18`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.19`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.20`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.21`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.22`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.23`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.24`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.25`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.26`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.27`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.28`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.29`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.30`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.31`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.32`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-11.emitter.33`: the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board.
- `coil.driver-12.effect`: the front end of the shooter lane's slot, where the launcher's plunger strikes the ball; the coil lies in the cut-out in front of it.
- `coil.driver-15.effect`: the ball's hole in the board; the coil and the switch hang below it.
- `coil.driver-16.effect`: the FIRE UZI window, with two sockets below it, and the front end of the shooter lane's slot: the third socket is in the gun over the lane, about 0.045 nearer the player.
- `coil.driver-16.effect.2`: the FIRE UZI window, with two sockets below it, and the front end of the shooter lane's slot: the third socket is in the gun over the lane, about 0.045 nearer the player.
- `coil.driver-17.effect`: the jet bumper's centre.
- `coil.driver-18.effect`: the jet bumper's centre.
- `coil.driver-19.effect`: the jet bumper's centre.
- `coil.driver-20.effect`: the slot of the kicker arm in the board.
- `coil.driver-21.effect`: the slot of the kicker arm in the board.
- `coil.driver-22.effect`: the end of the left outlane in front of the kicker, where the plunger strikes the ball; the coil lies about 0.015 nearer the player.
- `flasher.driver-1-right.effect`: the window in the board, with two sockets below it.
- `flasher.driver-2-right.effect.1`: the hole of the dome on the left side, and the three domes on the back panel from right to left.
- `flasher.driver-3-right.effect.1`: the window in the board, with two sockets below it, and the hole of the blue dome.
- `flasher.driver-3-right.effect.2`: the window in the board, with two sockets below it, and the hole of the blue dome.
- `flasher.driver-4-right.effect.1`: the window in the board, the hole of the red dome and the socket of the blue dome on its bracket.
- `flasher.driver-4-right.effect.2`: the window in the board, the hole of the red dome and the socket of the blue dome on its bracket.
- `flasher.driver-4-right.effect.3`: the window in the board, the hole of the red dome and the socket of the blue dome on its bracket.
- `flasher.driver-5-right.effect.1`: the window in the board, with two sockets below it.
- `flasher.driver-6-right.effect.1`: the window in the board, the hole of the blue dome and the hole of the red dome.
- `flasher.driver-6-right.effect.2`: the window in the board, the hole of the blue dome and the hole of the red dome.
- `flasher.driver-6-right.effect.4`: the window in the board, the hole of the blue dome and the hole of the red dome.
- `flasher.driver-7-right.effect`: the window in the board, with two sockets below it.
- `flasher.driver-8-right.effect.1`: the window in the board, with two sockets below it, and the hole of the blue dome.
- `flasher.driver-8-right.effect.2`: the window in the board, with two sockets below it, and the hole of the blue dome.
- `switch.matrix-10.sensor`: the front end of the ball trough, where a drained ball rests on the outhole switch.
- `switch.matrix-11.sensor`: the switch's wire in the slot of the ball trough.
- `switch.matrix-12.sensor`: the switch's wire in the slot of the ball trough.
- `switch.matrix-13.sensor`: the rear end of the ball trough's slot, where the ball next to be served rests.
- `switch.matrix-14.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-17.sensor`: the stand-up target's face where it stands in the board.
- `switch.matrix-18.sensor`: the stand-up target's face where it stands in the board.
- `switch.matrix-19.sensor`: the stand-up target's face where it stands in the board.
- `switch.matrix-20.sensor`: the stand-up target's face where it stands in the board.
- `switch.matrix-21.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-22.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-25.sensor`: the drop target's face where it stands in the board.
- `switch.matrix-26.sensor`: the drop target's face where it stands in the board.
- `switch.matrix-27.sensor`: the drop target's face where it stands in the board.
- `switch.matrix-28.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-29.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-30.sensor`: the slot of the kicker arm in the board.
- `switch.matrix-31.sensor`: the ball's hole in the board; the coil and the switch hang below it.
- `switch.matrix-32.sensor`: the ball's hole in the board; the coil and the switch hang below it.
- `switch.matrix-33.sensor`: the drop target's face where it stands in the board.
- `switch.matrix-34.sensor`: the drop target's face where it stands in the board.
- `switch.matrix-35.sensor`: the drop target's face where it stands in the board.
- `switch.matrix-36.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-37.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-38.sensor`: the slot of the kicker arm in the board.
- `switch.matrix-39.sensor`: the slot in the board in which the stand-up target stands.
- `switch.matrix-40.sensor`: the ball's hole in the board; the coil and the switch hang below it.
- `switch.matrix-41.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-42.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-43.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-44.sensor`: the jet bumper's centre.
- `switch.matrix-45.sensor`: the jet bumper's centre.
- `switch.matrix-46.sensor`: the jet bumper's centre.
- `switch.matrix-52.sensor`: the leaf switch behind the rubber.
- `switch.matrix-54.sensor`: the slot in the board in which the rollover's wire stands.
- `switch.matrix-55.sensor`: the slot in the board in which the rollover's wire stands.

## Extrapolated placements

- `lamp.matrix-7.emitter.1`: extrapolated from photographs of two boards that agree within 0.0087 (board-whole: 0.0229 beyond its controls, 2 controls held out over 0.1026, worst error 0.0044; top: 0.1675 beyond its controls, 33 controls held out over 0.3559, worst error 0.0135).
- `coil.driver-4.effect`: extrapolated from photographs of two boards that agree within 0.0004 (top: 0.032 beyond its controls, 5 controls held out over 0.0986, worst error 0.0124; under-whole: 0.0089 beyond its controls, 2 controls held out over 0.2373, worst error 0.0233).
- `coil.driver-11.emitter.11`: extrapolated from photographs of two boards that agree within 0.0052 (under-right-rear: 0.0359 beyond its controls, 7 controls held out over 0.0734, worst error 0.0217; under-whole: 0.0367 beyond its controls, 6 controls held out over 0.0734, worst error 0.0089).
- `coil.driver-11.emitter.12`: extrapolated from photographs of two boards that agree within 0.0034 (board-rear: 0.0042 beyond its controls, 2 controls held out over 0.0603, worst error 0.0074; under-right-rear: 0.0022 beyond its controls, 2 controls held out over 0.1024, worst error 0.0166).
- `coil.driver-11.emitter.13`: extrapolated from photographs of two boards that agree within 0.0003 (under-left-rear: 0.006 beyond its controls, 2 controls held out over 0.0373, worst error 0.0069; under-whole: 0.0238 beyond its controls, 3 controls held out over 0.2535, worst error 0.0095).
- `coil.driver-11.emitter.14`: extrapolated from photographs of two boards that agree within 0.0025 (under-left-rear: 0.0321 beyond its controls, 2 controls held out over 0.0869, worst error 0.0061; under-whole: 0.037 beyond its controls, 2 controls held out over 0.1307, worst error 0.0061).
- `coil.driver-11.emitter.20`: extrapolated from photographs of two boards that agree within 0.0041 (board-whole: 0.0088 beyond its controls, 2 controls held out over 0.1083, worst error 0.0071; repro: 0.0179 beyond its controls, 3 controls held out over 0.0365, worst error 0.0186).
- `coil.driver-11.emitter.21`: extrapolated from photographs of two boards that agree within 0.0028 (board-whole: 0.0007 beyond its controls, 2 controls held out over 0.0316, worst error 0.0072; front: 0.0011 beyond its controls, 2 controls held out over 0.069, worst error 0.0125).
- `coil.driver-11.emitter.23`: extrapolated from photographs of two boards that agree within 0.0087 (whole: 0.0076 beyond its controls, 2 controls held out over 0.0427, worst error 0.0049; banks: 0.0152 beyond its controls, 2 controls held out over 0.0576, worst error 0.0039).
- `coil.driver-11.emitter.27`: extrapolated from photographs of two boards that agree within 0.0035 (repro: 0.0073 beyond its controls, 2 controls held out over 0.1476, worst error 0.0124; front: 0.0739 beyond its controls, 10 controls held out over 0.199, worst error 0.0224).
- `coil.driver-12.effect`: extrapolated from photographs of two boards that agree within 0.0087 (board-whole: 0.0229 beyond its controls, 2 controls held out over 0.1026, worst error 0.0044; top: 0.1675 beyond its controls, 33 controls held out over 0.3559, worst error 0.0135).
- `coil.driver-16.effect.2`: extrapolated from photographs of two boards that agree within 0.0087 (board-whole: 0.0229 beyond its controls, 2 controls held out over 0.1026, worst error 0.0044; top: 0.1675 beyond its controls, 33 controls held out over 0.3559, worst error 0.0135).
- `coil.driver-22.effect`: extrapolated from photographs of two boards that agree within 0.0018 (board-whole: 0.0355 beyond its controls, 2 controls held out over 0.1016, worst error 0.0064; repro: 0.0367 beyond its controls, 3 controls held out over 0.0924, worst error 0.0063).
- `flasher.driver-3-right.effect.2`: extrapolated from photographs of two boards that agree within 0.0067 (whole: 0.0048 beyond its controls, 2 controls held out over 0.024, worst error 0.0047; rear: 0.0835 beyond its controls, 9 controls held out over 0.2132, worst error 0.0173).
- `flasher.driver-4-right.effect.2`: extrapolated from photographs of two boards that agree within 0.0139 (board-rear: 0.0113 beyond its controls, 2 controls held out over 0.0592, worst error 0.0194; under-left-rear: 0.0133 beyond its controls, 2 controls held out over 0.0416, worst error 0.0017).
- `switch.matrix-14.sensor`: extrapolated from photographs of two boards that agree within 0.014 (board-whole: 0.0781 beyond its controls, 11 controls held out over 0.2146, worst error 0.0106; repro: 0.1476 beyond its controls, 29 controls held out over 0.3252, worst error 0.0149).
- `switch.matrix-17.sensor`: extrapolated from photographs of two boards that agree within 0.0105 (bank-left-2: 0 beyond its controls, largest leave-one-out error 0.0129; bank-left: 0.0002 beyond its controls, 2 controls held out over 0.0264, worst error 0.0083).
- `switch.matrix-25.sensor`: extrapolated from photographs of two boards that agree within 0.0027 (banks: 0.008 beyond its controls, 2 controls held out over 0.0575, worst error 0.0056; bank-a: 0 beyond its controls, largest leave-one-out error 0.0133).
- `switch.matrix-35.sensor`: extrapolated from photographs of two boards that agree within 0.0067 (front: 0 beyond its controls, largest leave-one-out error 0.0261; banks: 0.0489 beyond its controls, 9 controls held out over 0.1545, worst error 0.0211).
- `switch.matrix-40.sensor`: extrapolated from photographs of two boards that agree within 0.0004 (top: 0.032 beyond its controls, 5 controls held out over 0.0986, worst error 0.0124; under-whole: 0.0089 beyond its controls, 2 controls held out over 0.2373, worst error 0.0233).

## Unresolved

- `switch.matrix-50.sensor`: the manual's switch drawing draws the open end of the ramp 0.0225 from the table's gate, but not the switch itself. One photograph each of two machines (`m1a`, `m2a`) shows its wire in a slot of the ramp's rear wall at that end, and no second photograph of either machine shows it clearly. Resolution path: a second sharp photograph of the ramp's exit on either machine, from another side.
- `flasher.driver-2-right.effect.2`: the two machines' photographs put it within 0.0113 of each other along the panel under every lens tried, but the readers differ by up to 5.1 pixels, and with every read moved by that much the places can lie 0.0201 apart, more than the 0.02 allowed and the lines of sight meet up to 0.048 in front of the rear edge, more than the 0.03 within which the panel's parts stand. Resolution path: a sharp photograph, or two from different sides, of the mirrored back panel of a further machine, on which the domes and a dozen parts of the board show.
- `flasher.driver-2-right.effect.3`: the two machines' photographs put it within 0.0066 of each other along the panel under every lens tried, but the readers differ by up to 5.1 pixels, and with every read moved by that much the lines of sight meet up to 0.0414 in front of the rear edge, more than the 0.03 within which the panel's parts stand. Resolution path: a sharp photograph, or two from different sides, of the mirrored back panel of a further machine, on which the domes and a dozen parts of the board show.
- `flasher.driver-2-right.effect.4`: the two machines' photographs put it within 0.0122 of each other along the panel under every lens tried, but the readers differ by up to 5.0 pixels, and with every read moved by that much the places can lie 0.0241 apart, more than the 0.02 allowed and the lines of sight meet up to 0.0419 in front of the rear edge, more than the 0.03 within which the panel's parts stand. Resolution path: a sharp photograph, or two from different sides, of the mirrored back panel of a further machine, on which the domes and a dozen parts of the board show.

## Raised parts

7 photographs of assembled machines locate what stands above the board. The camera of each is fitted to flat parts at their register positions, and a part stands where the lines of sight of two or more photographs of one machine meet. Another machine or the table's object has to agree within 0.025, on the upright back panel within 0.02 along the panel.

| Photograph | Machine | Controls | Largest offset, pixels |
| --- | --- | ---: | ---: |
| `m1a` pinside_forum_6639629_2_9f8a71a79e16.jpg | machine of post 6639629 | 12 | 27.1 |
| `m1b` pinside_forum_6639629_4_8c663ea25743.jpg | machine of post 6639629 | 58 | 14.8 |
| `m2a` pinside_forum_4768912_2_b74c83ebd57b.jpg | machine of post 4768912 | 19 | 8.3 |
| `m2b` pinside_forum_4768912_4_7dfd321433d1.jpg | machine of post 4768912 | 52 | 14.9 |
| `m2c` pinside_forum_4768912_3_47c29fde92ac.jpg | machine of post 4768912 | 65 | 14.3 |
| `m5a` pinside_archive_283_87d13e732d11.jpg | stripped machine of the gallery | 12 | 15.1 |
| `m5b` pinside_archive_283_99a7af1c5231.jpg | stripped machine of the gallery | 15 | 13.6 |

Every settled place also has to survive a stability test. All photographs of a machine get one common lens, with and without distortion, and its focal length is moved to 0.95, 0.97, 1.03, 1.05 of its value. A second reader measured the parts on new tiles without the first result. Every read of a part is then moved by the largest distance between two readers, at least one pixel, all at once and each in the direction that hurts most. A dome on the back panel is compared along the panel, and its lines of sight also have to meet within 0.03 of the rear edge under the same moves. The last column takes any reader's own read on each photograph; it decides nothing.

| Part | Sources | Compared | Read error, pixels | Apart, lenses only | Apart, 1 px | Apart, read error | Limit | Readers mixed | Result |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `sign-1` | `sign-1` and `sign-1-m2` | in the plane of the board | 4.1 | 0.0062 | 0.0088 | 0.0177 | 0.025 | 0.0083 | settled |
| `sign-2` | `sign-2` and `sign-2-m2` | in the plane of the board | 3.2 | 0.0079 | 0.01 | 0.0153 | 0.025 | 0.0089 | settled |
| `sign-3` | `sign-3` and `sign-3-m2` | in the plane of the board | 3.6 | 0.0049 | 0.0068 | 0.013 | 0.025 | 0.0056 | settled |
| `dome-front` | `dome-front` and `dome-front-m2` | in the plane of the board | 3.2 | 0.0049 | 0.007 | 0.0132 | 0.025 | 0.0077 | settled |
| `dome-back-1` | `dome-back-1` and `dome-back-1-m2` | along the panel | 5.0 | 0.0122 | 0.0145 | 0.0241 | 0.02 | 0.0124 | open |
| `dome-back-2` | `dome-back-2` and `dome-back-2-m2` | along the panel | 5.1 | 0.0066 | 0.0087 | 0.017 | 0.02 | 0.0082 | open |
| `dome-back-3` | `dome-back-3` and `dome-back-3-m2` | along the panel | 5.1 | 0.0113 | 0.013 | 0.0201 | 0.02 | 0.014 | open |
| `eye-left` | `eye-left` and `L27` | in the plane of the board | 1.4 | 0.017 | 0.0183 | 0.0189 | 0.025 | 0.0182 | settled |
| `eye-right-m2` | `eye-right-m2` and `L27b` | in the plane of the board | 1.0 | 0.0196 | 0.021 | 0.021 | 0.025 | 0.0202 | settled |
| `sign-1, third machine` | `sign-1` and `sign-1-m5` | in the plane of the board | 4.1 | 0.0161 | 0.0212 | 0.0373 | 0.025 | 0.0221 | reported only |
| `sign-2, third machine` | `sign-2` and `sign-2-m5` | in the plane of the board | 3.2 | 0.0155 | 0.0199 | 0.0299 | 0.025 | 0.0169 | reported only |
| `sign-3, third machine` | `sign-3` and `sign-3-m5` | in the plane of the board | 4.1 | 0.0144 | 0.0184 | 0.0315 | 0.025 | 0.0189 | reported only |
| `dome-front, third machine` | `dome-front` and `dome-front-m5` | in the plane of the board | 5.8 | 0.0217 | 0.0255 | 0.0441 | 0.025 | 0.0277 | reported only |
| `eye-left, third machine` | `eye-left` and `eye-left-m5` | in the plane of the board | 1.4 | 0.0134 | 0.0187 | 0.0209 | 0.025 | 0.0142 | reported only |
| `eye-right, two machines` | `eye-right` and `eye-right-m2` | in the plane of the board | 4.1 | 0.0088 | 0.0106 | 0.0159 | 0.025 | 0.0089 | reported only |
| `eye-right, first machine` | `eye-right` and `L27b` | in the plane of the board | 4.1 | 0.0247 | 0.025 | 0.026 | 0.025 | 0.0249 | reported only |

The depths in front of the rear edge at which the lines of sight to the domes meet, over every lens with every read moved by the read error:

- `dome-back-1`: -0.0025 to 0.0419
- `dome-back-2`: 0.0002 to 0.0414
- `dome-back-3`: -0.0022 to 0.048

Two sources settle a part. The rows marked as reported only compare it with a further machine, the stripped one of the gallery (`-m5`), or with the other machine that shows it. The stripped machine agrees as read and under every lens. Its two photographs look at the sign from directions only 17 degrees apart, against 34 to 54 degrees on the other machines, so a moved read shifts its places farther.

The places of every part, by machine:

| Part | x | y | Height | Photographs | Check |
| --- | ---: | ---: | ---: | ---: | --- |
| `dome-back-1` | 0.585 | 0.0 | 173 | 2 | - |
| `dome-back-1-m2` | 0.581 | 0.017 | 167 | 2 | 0.008 from `dome-back-1` |
| `dome-back-2` | 0.676 | 0.0 | 169 | 2 | - |
| `dome-back-2-m2` | 0.679 | 0.023 | 174 | 2 | 0.005 from `dome-back-2` |
| `dome-back-3` | 0.773 | 0.0 | 170 | 2 | - |
| `dome-back-3-m2` | 0.778 | 0.025 | 178 | 2 | 0.008 from `dome-back-3` |
| `dome-front` | 0.373 | 0.171 | 218 | 2 | - |
| `dome-front-m2` | 0.375 | 0.168 | 214 | 3 | 0.003 from `dome-front` |
| `dome-front-m5` | 0.358 | 0.164 | 216 | 2 | 0.017 from `dome-front` |
| `eye-left` | 0.116 | 0.297 | 141 | 2 | 0.014 from `L27` |
| `eye-left-m5` | 0.129 | 0.297 | 146 | 2 | 0.013 from `eye-left` |
| `eye-right` | 0.9 | 0.334 | 134 | 2 | 0.023 from `L27b` |
| `eye-right-m2` | 0.899 | 0.339 | 141 | 2 | 0.005 from `eye-right` |
| `sign-1` | 0.165 | 0.212 | 242 | 2 | - |
| `sign-1-m2` | 0.166 | 0.214 | 236 | 3 | 0.002 from `sign-1` |
| `sign-1-m5` | 0.156 | 0.206 | 237 | 2 | 0.011 from `sign-1` |
| `sign-2` | 0.228 | 0.206 | 242 | 2 | - |
| `sign-2-m2` | 0.224 | 0.206 | 234 | 3 | 0.004 from `sign-2` |
| `sign-2-m5` | 0.218 | 0.201 | 239 | 2 | 0.011 from `sign-2` |
| `sign-3` | 0.283 | 0.198 | 238 | 2 | - |
| `sign-3-m2` | 0.283 | 0.197 | 232 | 3 | 0.0 from `sign-3` |
| `sign-3-m5` | 0.274 | 0.192 | 237 | 2 | 0.011 from `sign-3` |

The spinners and the ramp's gates are the table's objects. The manual's switch location drawing, printed page 25, draws the spinners and the switch over the ramp's entrance. Of the ramp's exit it draws the open end, not the switch, so switch 50 stays open. The drawing's fit to the board leaves out the controls near the part, and the rest enclose it:

| Switch | Table object | Place | On the drawing | Apart |
| ---: | --- | --- | --- | ---: |
| 47 | `Sw47` | 0.118168, 0.296574 | 0.109, 0.293 | 0.0099 |
| 48 | `Sw48` | 0.89723, 0.335877 | 0.908, 0.334 | 0.0112 |
| 49 | `Sw49` | 0.246193, 0.279804 | 0.258, 0.298 | 0.0223 |
| 50 | `Sw50` | 0.412941, 0.04353 | 0.39, 0.045 | 0.0225 |

Pictures that were read and not used:

- `283_4bb4909cad57`: a third view of the stripped machine shows four flat parts only.
- `3748201`: two photographs of a red machine, read in rounds 29 and 30: they look in nearly the same direction, wire rails cross the left rear dome on both, and both readers called it unsure.
- `ipdb_1433_image-16`: one clear photograph of another machine, read in rounds 32 and 33: no second photograph of that machine shows the rear domes, so its cameras cannot place them.
