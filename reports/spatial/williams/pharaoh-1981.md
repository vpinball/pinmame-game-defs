# Pharaoh (Williams 1981) spatial audit

31 switches, 50 lamps and 17 coils have one placement each, except `lamp.captive-ball-general-illumination` with 2 and `relay.lower-playfield-gen-illum-relay` with 10 and `relay.upper-playfield-gen-illum-relay` with 7, 114 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a pair of pictures, one for each board, that the table draws on its own bounds and that photographed bare boards confirm, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured every picture on enlarged, gridded tiles without seeing table or definition data; later passes added parts to pictures already read. The two pages of the boards are the table's own playfield pictures.

Every read was fitted to the table's pictures. A control that its page's fit misses by more than four times the page's median error, and at least 0.008, was taken as a misread and left out, as was a check more than the limit away; the retained reads keep them all.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `assembled-a-lower` | Pinside advertisement 200804: a machine seen from above | 42 | 0.0081 | 0.0087 |
| `assembled-a-upper` | Pinside advertisement 200804: a machine seen from above | 21 | 0.0135 | 0.0173 |
| `assembled-b-lower` | Pinside post 8317953: a machine seen from above | 26 | 0.0066 | 0.0075 |
| `assembled-c-lower` | Pinside advertisement 199456: the lower board of a machine | 35 | 0.0075 | 0.0081 |
| `assembled-front-lower` | Pinside post 6325354: the front of that machine | 34 | 0.0071 | 0.0079 |
| `assembled-upper-upper` | Pinside post 4595049: an assembled upper board from the front | 35 | 0.0081 | 0.0128 |
| `blanks-lower` | Pinside post 9256745: the cut and drilled blanks of both boards, without paint | 118 | 0.0082 | 0.0084 |
| `blanks-upper` | Pinside post 9256745: the cut and drilled blanks of both boards, without paint | 116 | 0.0069 | 0.0078 |
| `both-under-front-upper` | Pinside advertisement 200804: the upper board from below, seen through the opening of the lower one | 12 | 0.0054 | 0.0105 |
| `both-under-lower` | Pinside post 9011238: the whole wired underside, player's end at the top | 27 | 0.0177 | 0.0198 |
| `both-under-upper` | Pinside post 9011238: the whole wired underside, player's end at the top | 17 | 0.0124 | 0.0228 |
| `figure-2-lower` | instruction booklet PDF page 8, Figure 2 (solenoid locations): the native page scan | 13 | 0.0056 | 0.0071 |
| `figure-2-upper` | instruction booklet PDF page 8, Figure 2 (solenoid locations): the native page scan | 14 | 0.0072 | 0.0114 |
| `figure-3-lower` | instruction booklet PDF page 10, Figure 3 (switch locations): the native page scan | 13 | 0.0052 | 0.0062 |
| `figure-3-upper` | instruction booklet PDF page 10, Figure 3 (switch locations): the native page scan | 12 | 0.0047 | 0.0083 |
| `figure-photo-lower` | Pinside post 8317953: a playfield with the numbers of the coils drawn on it | 13 | 0.0017 | 0.0047 |
| `figure-photo-upper` | Pinside post 8317953: a playfield with the numbers of the coils drawn on it | 14 | 0.0105 | 0.0151 |
| `lower-bare-lower` | Pinside post 8563264: a printed bare lower board | 128 | 0.0085 | 0.0089 |
| `lower-board` | Playfield.png of the retained table: the lower playfield, drawn on the table's own bounds | frame | - | - |
| `lower-parts-off-lower` | Pinside post 6793159: a lower board with its parts off and the bulbs in place | 74 | 0.0057 | 0.0061 |
| `lower-under-front-lower` | Pinside post 9013549: the lower board from below | 32 | 0.0162 | 0.0266 |
| `lower-under-swap-lower` | Pinside post 9359876: a new lower board from below while its parts are moved over | 24 | 0.0086 | 0.0118 |
| `plastics-off-front-lower` | Pinside post 6325354: the front of the lower board of that machine with its plastics off | 63 | 0.0067 | 0.0073 |
| `plastics-off-kicker-lower` | Pinside post 6325354: the right side of a machine with its plastics off | 13 | 0.0031 | 0.0041 |
| `plastics-off-kicker-upper` | Pinside post 6325354: the right side of a machine with its plastics off | 14 | 0.0054 | 0.0083 |
| `plastics-off-lower-lower` | Pinside post 6325354: the lower board of that machine with its plastics off | 80 | 0.0092 | 0.0094 |
| `plastics-off-upper-upper` | Pinside post 6325354: the upper board of that machine with its plastics off | 72 | 0.0068 | 0.0081 |
| `ramp-under-a-lower` | Pinside post 6651051: a wired underside | 21 | 0.0124 | 0.0154 |
| `ramp-under-b-lower` | Pinside post 6835059: the same underside as upper-under-old, read again with more controls | 17 | 0.0117 | 0.0137 |
| `stripped-pair-lower` | Pinside post 3620801: both boards of a machine without their parts | 87 | 0.0079 | 0.0084 |
| `stripped-pair-upper` | Pinside post 3620801: both boards of a machine without their parts | 101 | 0.0083 | 0.0084 |
| `upper-bare-upper` | Pinside post 8528919: a printed bare upper board | 145 | 0.009 | 0.01 |
| `upper-board` | Playfield 2nd.png of the retained table: the upper playfield, drawn on the table's own bounds | frame | - | - |
| `upper-under-corner-upper` | Pinside post 6220695: one rear corner of the upper board from below | 12 | 0.0079 | 0.0102 |
| `upper-under-old-lower` | Pinside post 6835059: a wired underside | 18 | 0.0153 | 0.0263 |
| `upper-under-tilt-upper` | Pinside post 6656679: the upper board from below, seen through the opening of the lower one | 15 | 0.0216 | 0.0538 |

## Projections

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
- `placement.lamp-43`: the opening in the board under the insert; the bulb stands in a socket below it.
- `placement.lamp-44`: the single hole in the board inside the tomb's loop, where its socket stands.
- `placement.lamp-45-1`: the two holes in the oval that the captive ball's lane surrounds; each holds one of the two sockets.
- `placement.lamp-45-2`: the two holes in the oval that the captive ball's lane surrounds; each holds one of the two sockets.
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
- `placement.solenoid-1`: the outhole, where the coil's arm strikes the ball.
- `placement.solenoid-2`: the shooter end of the ball ramp, where the thrower's arm strikes the ball.
- `placement.solenoid-4-1`: the places of the upper board's general illumination that the relay switches, as far as photographs of its underside and of the board without its plastics show them: four sockets in holes and three brackets above the board, each marked by its fixing screw; the front and the rear left bracket carry two bulbs each, and the bulbs stand a little way from the screw. No source prints a count.
- `placement.solenoid-4-2`: the places of the upper board's general illumination that the relay switches, as far as photographs of its underside and of the board without its plastics show them: four sockets in holes and three brackets above the board, each marked by its fixing screw; the front and the rear left bracket carry two bulbs each, and the bulbs stand a little way from the screw. No source prints a count.
- `placement.solenoid-4-3`: the places of the upper board's general illumination that the relay switches, as far as photographs of its underside and of the board without its plastics show them: four sockets in holes and three brackets above the board, each marked by its fixing screw; the front and the rear left bracket carry two bulbs each, and the bulbs stand a little way from the screw. No source prints a count.
- `placement.solenoid-4-4`: the places of the upper board's general illumination that the relay switches, as far as photographs of its underside and of the board without its plastics show them: four sockets in holes and three brackets above the board, each marked by its fixing screw; the front and the rear left bracket carry two bulbs each, and the bulbs stand a little way from the screw. No source prints a count.
- `placement.solenoid-4-5`: the places of the upper board's general illumination that the relay switches, as far as photographs of its underside and of the board without its plastics show them: four sockets in holes and three brackets above the board, each marked by its fixing screw; the front and the rear left bracket carry two bulbs each, and the bulbs stand a little way from the screw. No source prints a count.
- `placement.solenoid-4-6`: the places of the upper board's general illumination that the relay switches, as far as photographs of its underside and of the board without its plastics show them: four sockets in holes and three brackets above the board, each marked by its fixing screw; the front and the rear left bracket carry two bulbs each, and the bulbs stand a little way from the screw. No source prints a count.
- `placement.solenoid-4-7`: the places of the upper board's general illumination that the relay switches, as far as photographs of its underside and of the board without its plastics show them: four sockets in holes and three brackets above the board, each marked by its fixing screw; the front and the rear left bracket carry two bulbs each, and the bulbs stand a little way from the screw. No source prints a count.
- `placement.solenoid-5-1`: the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count.
- `placement.solenoid-5-2`: the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count.
- `placement.solenoid-5-3`: the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count.
- `placement.solenoid-5-4`: the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count.
- `placement.solenoid-5-5`: the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count.
- `placement.solenoid-5-6`: the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count.
- `placement.solenoid-5-7`: the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count.
- `placement.solenoid-5-8`: the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count.
- `placement.solenoid-5-9`: the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count.
- `placement.solenoid-5-10`: the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count.
- `placement.solenoid-6`: the shooter's slot, through which the coil's arm strikes the ball.
- `placement.solenoid-7`: the Hidden Tomb Shooter's slot, where the arm of coil 8L30 that this relay switches strikes the ball; Figure 2's leader ends elsewhere, perhaps at the relay itself.
- `placement.solenoid-9`: the middle of the slot of the bank that it resets; the coil hangs below the board.
- `placement.solenoid-10`: the middle of the slot of the bank that it resets; the coil hangs below the board.
- `placement.solenoid-11`: the middle of the slot of the bank that it resets; the coil hangs below the board.
- `placement.solenoid-12`: the middle of the slot of the bank that it resets; the coil hangs below the board.
- `placement.solenoid-13`: the eject hole that the coil below it empties.
- `placement.solenoid-14`: the eject hole that the coil below it empties.
- `placement.solenoid-17`: the slot of the kicker arm in the board.
- `placement.solenoid-18`: the slot of the kicker arm in the board.
- `placement.solenoid-19`: the slot of the kicker arm in the board.
- `placement.solenoid-21`: the core of the magnet that this relay switches, under its printed emblem; Figure 2's leader ends elsewhere, perhaps at the relay itself.
- `placement.solenoid-22`: the core of the magnet that this relay switches, under its printed emblem; Figure 2's leader ends elsewhere, perhaps at the relay itself.
- `placement.switch-17`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-18`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-19`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-20`: the slot of the kicker arm in the board; its leaf contacts stand in the holes beside the slot.
- `placement.switch-21`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-22`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-23`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-24`: the slot of the kicker arm in the board; its leaf contacts stand in the holes beside the slot.
- `placement.switch-25`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-26`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-27`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-28`: the slot of the bull's-eye target.
- `placement.switch-29`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-30`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-31`: the drop target in its slot; the contact that reads it is on the target bank below the board.
- `placement.switch-32`: the slot of the bull's-eye target.
- `placement.switch-33`: the shooter's slot, over which the ball rests; its contact is below the board.
- `placement.switch-34`: the eject hole; the contact that senses the ball is on the kicker assembly below it.
- `placement.switch-35`: the eject hole; the contact that senses the ball is on the kicker assembly below it.
- `placement.switch-36`: the drain end of the long opening below the apron, where a drained ball rests.
- `placement.switch-38`: the body of the switch on the plate below the ramp; its wire lever reaches the ball at the open end of the plate's slot, about 0.03 of the width farther toward the shooter lane.
- `placement.switch-39`: the shooter end of the ball ramp, where the first ball rests; the switch below the board reaches it with a bent wire.
- `placement.switch-42`: the hole in the front of the board under the apron, at the left, where the tilt hangs.
- `placement.switch-43`: the shooter's slot, over which the ball rests; its contact is below the board.
- `placement.switch-44`: the slot of the kicker arm in the board; its leaf contacts stand in the holes beside the slot.

## Extrapolated placements

- `placement.solenoid-1`: extrapolated from photographs of two boards that agree within 0.0029 (blanks-lower: 0.1088 beyond its controls, 37 controls held out over 0.22, worst error 0.0099; lower-bare-lower: 0.0521 beyond its controls, 13 controls held out over 0.1147, worst error 0.0118).
- `placement.solenoid-2`: extrapolated from photographs of two boards that agree within 0.0129 (blanks-lower: 0.1196 beyond its controls, 37 controls held out over 0.2448, worst error 0.01; stripped-pair-lower: 0.1196 beyond its controls, 33 controls held out over 0.2448, worst error 0.0091).
- `placement.solenoid-7`: extrapolated from photographs of two boards that agree within 0.0022 (blanks-lower: 0.0313 beyond its controls, 8 controls held out over 0.0785, worst error 0.0067; lower-bare-lower: 0.0026 beyond its controls, 2 controls held out over 0.0357, worst error 0.0061).
- `placement.switch-15`: extrapolated from photographs of two boards that agree within 0.0022 (blanks-lower: 0.0304 beyond its controls, 4 controls held out over 0.0661, worst error 0.0053; lower-bare-lower: 0.0304 beyond its controls, 5 controls held out over 0.0661, worst error 0.0064).
- `placement.switch-16`: extrapolated from photographs of two boards that agree within 0.0034 (blanks-lower: 0.028 beyond its controls, 3 controls held out over 0.0594, worst error 0.0037; lower-bare-lower: 0.0294 beyond its controls, 3 controls held out over 0.0594, worst error 0.0091).
- `placement.switch-17`: extrapolated from photographs of two boards that agree within 0.0062 (plastics-off-upper-upper: 0 beyond its controls, largest leave-one-out error 0.0094; assembled-upper-upper: 0.0496 beyond its controls, 7 controls held out over 0.1146, worst error 0.0189).
- `placement.switch-36`: extrapolated from photographs of two boards that agree within 0.0029 (blanks-lower: 0.1088 beyond its controls, 37 controls held out over 0.22, worst error 0.0099; lower-bare-lower: 0.0521 beyond its controls, 13 controls held out over 0.1147, worst error 0.0118).
- `placement.switch-38`: extrapolated from photographs of two boards that agree within 0.0013 (ramp-under-a-lower: 0.1369 beyond its controls, 11 controls held out over 0.3324, worst error 0.0248; ramp-under-b-lower: 0.1369 beyond its controls, 10 controls held out over 0.3324, worst error 0.0169).
- `placement.switch-39`: extrapolated from photographs of two boards that agree within 0.0129 (blanks-lower: 0.1196 beyond its controls, 37 controls held out over 0.2448, worst error 0.01; stripped-pair-lower: 0.1196 beyond its controls, 33 controls held out over 0.2448, worst error 0.0091).
- `placement.switch-40`: extrapolated from photographs of two boards that agree within 0.0132 (blanks-lower: 0.1767 beyond its controls, 56 controls held out over 0.3552, worst error 0.0215; stripped-pair-lower: 0.1767 beyond its controls, 45 controls held out over 0.3552, worst error 0.019).
- `placement.switch-42`: extrapolated from photographs of two boards that agree within 0.0003 (blanks-lower: 0.0991 beyond its controls, 31 controls held out over 0.2037, worst error 0.012; lower-bare-lower: 0.0973 beyond its controls, 32 controls held out over 0.2037, worst error 0.0115).
- `placement.switch-43`: extrapolated from photographs of two boards that agree within 0.0022 (blanks-lower: 0.0313 beyond its controls, 8 controls held out over 0.0785, worst error 0.0067; lower-bare-lower: 0.0026 beyond its controls, 2 controls held out over 0.0357, worst error 0.0061).
