# Alien Poker (Williams 1980) spatial audit

34 switches, 49 lamps and 15 coils have one placement each, except `lamp.18` with 2 and `lamp.37` with 2, 100 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, which the table draws edge to edge; photographs of two bare boards confirm it, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Pixel reads by two independent readers who were given the pictures and a list of parts to look for, and saw no table or definition data. One read the playfield picture and the two bare boards; the other read the four wired undersides, turned over so that left and right match the top view, and four assembled views, of which three are used here. In a second short round the first reader added corners of the printed border and small holes, and the second re-read the round openings behind the lamp sockets, the guide-wire holes and the feet of the tilt switches. For that round the second reader had three pictures of a bare board as a guide and used its layout to number the guide-wire holes and the holes of the rear left island, so those numbers are not independent of the bare board; the pixels are read from the undersides.

The curator fitted every page, projected each read onto the table's playfield picture and looked at the pictures wherever two reads disagreed, and at every read of the outhole, the credits hole, the tilt switch and the leaf-switch holes. A read that was taken for the wrong part was dropped, not moved.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-board-a-front` | Pinside topic alien-poker-playfield-with-pf-protector: bare board, player's end | 52 | 0.0053 | 0.0059 |
| `bare-board-a-middle` | Pinside topic alien-poker-playfield-with-pf-protector: bare board, middle | 59 | 0.0085 | 0.0091 |
| `bare-board-a-rear` | Pinside topic alien-poker-playfield-with-pf-protector: bare board, rear part | 44 | 0.0038 | 0.005 |
| `bare-board-b` | Pinside topic for-sale-alien-poker-project-expo: another bare board, whole | 120 | 0.0114 | 0.0115 |
| `table-playfield` | Playfield picture of the retained 1.0.1 table, drawn edge to edge | frame | - | - |
| `targets-down` | Pinside topic for-sale-alien-poker-project-williams-1980: middle of the playfield, four drop targets down | 24 | 0.0069 | 0.0082 |
| `targets-mixed` | Pinside topic for-sale-alien-poker-fully-working-in-nice-condition: middle of the playfield, two drop targets up | 27 | 0.006 | 0.0105 |
| `targets-up` | Pinside topic for-sale-alien-poker-williams-1980-1981: middle of the playfield, all five drop targets up | 27 | 0.0071 | 0.0116 |
| `underside-1` | Pinside topic for-sale-alien-poker-fully-working-in-nice-condition: wired underside, a mirror view | 18 | 0.0055 | 0.0066 |
| `underside-2` | Pinside topic for-sale-restored-alien-poker: wired underside, a mirror view | 16 | 0.0071 | 0.011 |
| `underside-3` | Pinside topic for-sale-alien-poker-p-roc-project: wired underside, a mirror view | 16 | 0.0025 | 0.0039 |
| `underside-4` | Pinside topic alien-poker-because-i-have-aproblem-with-projects: wired underside, a mirror view | 15 | 0.01 | 0.0139 |

## Projections

- `lamp.1.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.2.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.3.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.4.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.5.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.6.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.7.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.8.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.9.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.10.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.11.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.12.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.13.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.14.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.15.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.16.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.17.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.18.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.18.emitter-2`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.19.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.20.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.21.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.22.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.23.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.24.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.25.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.26.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.27.emitter-1`: the round hole inside the outlined octagon beside the Club Ace saucer; the bulb stands in a socket below it.
- `lamp.28.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.29.emitter-1`: the jet bumper's centre.
- `lamp.30.emitter-1`: the jet bumper's centre.
- `lamp.31.emitter-1`: the jet bumper's centre.
- `lamp.32.emitter-1`: the jet bumper's centre.
- `lamp.33.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.34.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.35.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.36.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.37.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.37.emitter-2`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.38.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.39.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.40.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.41.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.42.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.43.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.44.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.45.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.46.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.47.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.48.emitter-1`: the opening in the board under the insert; the bulb stands in a socket below it.
- `lamp.56.emitter-1`: the round hole in the bare wood under the apron, left of the ball path; the apron has a window above it and the lamp's socket hangs below it.
- `solenoid.1.effect-1`: the outhole, where the kicker strikes the ball; the coil stands beside it.
- `solenoid.2.effect-1`: the saucer that it empties; the coil hangs below the board.
- `solenoid.3.effect-1`: the saucer that it empties; the coil hangs below the board.
- `solenoid.4.effect-1`: the target that it raises; the coil hangs below the board.
- `solenoid.5.effect-1`: the target that it raises; the coil hangs below the board.
- `solenoid.6.effect-1`: the target that it raises; the coil hangs below the board.
- `solenoid.7.effect-1`: the target that it raises; the coil hangs below the board.
- `solenoid.8.effect-1`: the target that it raises; the coil hangs below the board.
- `solenoid.15.effect-1`: the saucer that it empties; the coil hangs below the board.
- `solenoid.17.effect-1`: the jet bumper's centre.
- `solenoid.18.effect-1`: the jet bumper's centre.
- `solenoid.19.effect-1`: the jet bumper's centre.
- `solenoid.20.effect-1`: the jet bumper's centre.
- `solenoid.21.effect-1`: the middle of the slot of the bank that it drops; the coil hangs below the board.
- `solenoid.22.effect-1`: the slot of the kicker arm in the board.
- `switch.9.sensor-1`: the outhole, the opening below the apron where the drained ball rests; the blade of the leaf switch reaches into it.
- `switch.10.sensor-1`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `switch.13.sensor-1`: the slot of the kicker arm in the board; its leaf contacts stand in the round holes beside the slot.
- `switch.14.sensor-1`: the slot of the standup target in the board.
- `switch.16.sensor-1`: the slot of the standup target in the board.
- `switch.17.sensor-1`: the hole through which the spinner's crank works its switch below the board, not the blade above it, which the table draws 0.035 to its left.
- `switch.18.sensor-1`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `switch.19.sensor-1`: the hole in the board behind the rubber, where the leaf switch stands.
- `switch.20.sensor-1`: the slot of the standup target in the board.
- `switch.21.sensor-1`: the hole in the board behind the rubber, where the leaf switch stands.
- `switch.26.sensor-1`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `switch.28.sensor-1`: the hole in the board behind the rubber, where the leaf switch stands.
- `switch.30.sensor-1`: the slot of the standup target in the board.
- `switch.31.sensor-1`: the foot of the weighted leaf switch below the board, between its two screws; the blade points to the rear.
- `switch.33.sensor-1`: the hole in the board behind the rubber, where the leaf switch stands.
- `switch.34.sensor-1`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `switch.35.sensor-1`: the jet bumper's centre.
- `switch.36.sensor-1`: the jet bumper's centre.
- `switch.37.sensor-1`: the jet bumper's centre.
- `switch.38.sensor-1`: the jet bumper's centre.
- `switch.39.sensor-1`: the hole in the board behind the rubber, where the leaf switch stands.
- `switch.40.sensor-1`: the hole in the board behind the rubber, where the leaf switch stands.
- `switch.41.sensor-1`: the notch behind the middle of the drop targets' slot, where the bank's standup contact stands.
- `switch.42.sensor-1`: the drop target in its slot; the contact that reads it is on the target bank below the board.

## Extrapolated placements

- `lamp.56.emitter-1`: extrapolated from photographs of two boards that agree within 0.002 (bare-board-a-front: 0.0481 beyond its controls, 12 controls held out over 0.1014, worst error 0.0051; bare-board-b: 0.0507 beyond its controls, 12 controls held out over 0.1029, worst error 0.0037).
- `solenoid.1.effect-1`: extrapolated from photographs of two boards that agree within 0.0029 (bare-board-a-front: 0.0463 beyond its controls, 15 controls held out over 0.1038, worst error 0.0055; bare-board-b: 0.0599 beyond its controls, 19 controls held out over 0.1199, worst error 0.0046).
- `switch.9.sensor-1`: extrapolated from photographs of two boards that agree within 0.0029 (bare-board-a-front: 0.0463 beyond its controls, 15 controls held out over 0.1038, worst error 0.0055; bare-board-b: 0.0599 beyond its controls, 19 controls held out over 0.1199, worst error 0.0046).
- `switch.31.sensor-1`: extrapolated from photographs of two boards that agree within 0.0047 (underside-1: 0.0431 beyond its controls, 7 controls held out over 0.1154, worst error 0.0114; underside-2: 0.0178 beyond its controls, 2 controls held out over 0.2912, worst error 0.0037).
