# Spy Hunter (Bally 1984) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement inside its controls, except 28 that photographs of two boards extrapolate, and no used playfield device is unplaced but the panel tilt contact of switch 15, which the ball never touches and which is described in words.

The definition holds 135 validated placements and 128 controlled not-applicable records.

## Frame and method

The frame is the retained table: 952 × 1974 units, SHA-256 `c2857f5f7e97c37befbcb1babe6eb12803b92043c72bc95f94465291979c6df0`, extraction manifest `171e3848b083c41c1a535db4f2bada0195b633d5773c0508e360210bf443687c` over 836 files. Table objects: x=raw_x/952, y=raw_y/1974, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron.
[Pictures, reads and fits](../../../evidence/excerpts/bally.spy-hunter.1984/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| bare-top | `photo.spy-hunter.bare-top` | 75 | 0.0083 | 0.0091 |
| top-b-front | `photo.spy-hunter.top-b-front` | 70 | 0.0079 | 0.0099 |
| top-b-rear | `photo.spy-hunter.top-b-rear` | 57 | 0.0081 | 0.0084 |
| top-c | `photo.spy-hunter.top-c` | 49 | 0.0074 | 0.0123 |
| top-d | `photo.spy-hunter.top-d` | 65 | 0.0083 | 0.0085 |
| top-e | `photo.spy-hunter.top-e` | 71 | 0.0074 | 0.0092 |
| underside-b | `photo.spy-hunter.underside-b` | 56 | 0.0099 | 0.013 |
| underside-b-wood | `photo.spy-hunter.underside-b` | 17 | 0.0072 | 0.0115 |
| underside-c | `photo.spy-hunter.underside-c` | 43 | 0.007 | 0.0088 |
| underside-d | `photo.spy-hunter.underside-d` | 47 | 0.0105 | 0.017 |

The table objects used lie at most 0.0158 from the measured parts. Every check stays within 0.02.

These placements lie outside the controls of their photographs. The photographs of two boards agree on each:

- `switch.rebound.sensor-1`: 0.0044 apart; bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.085 beyond its controls, 6 controls held out over 0.1969, worst error 0.0152.
- `switch.outhole.sensor-1`: 0.0056 apart; bare-top: 0.0213 beyond its controls, 2 controls held out over 0.1031, worst error 0.0057; underside-b: 0.1446 beyond its controls, 28 controls held out over 0.3579, worst error 0.0172.
- `switch.shot-target-o.sensor-1`: 0.0031 apart; bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.021 beyond its controls, 4 controls held out over 0.0507, worst error 0.0059.
- `switch.shot-target-t.sensor-1`: 0.0028 apart; bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.0466 beyond its controls, 6 controls held out over 0.1969, worst error 0.0152.
- `switch.left-lanes.sensor-1`: 0.0066 apart; bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-b: 0.0882 beyond its controls, 2 controls held out over 0.1816, worst error 0.0128.
- `switch.agent-target-e.sensor-1`: 0.006 apart; top-b-rear: 0.0422 beyond its controls, 8 controls held out over 0.0864, worst error 0.0058; top-e: 0.038 beyond its controls, 8 controls held out over 0.0805, worst error 0.0074.
- `switch.agent-target-n.sensor-1`: 0.0024 apart; top-b-rear: 0.0433 beyond its controls, 9 controls held out over 0.0938, worst error 0.0071; top-e: 0.0375 beyond its controls, 8 controls held out over 0.0805, worst error 0.0074.
- `switch.agent-target-t.sensor-1`: 0.0056 apart; top-b-rear: 0.0474 beyond its controls, 8 controls held out over 0.1049, worst error 0.0053; top-e: 0.0371 beyond its controls, 8 controls held out over 0.0805, worst error 0.0074.
- `switch.agent-target-g-2.sensor-1`: 0.003 apart; top-b-rear: 0.0586 beyond its controls, 6 controls held out over 0.1969, worst error 0.0103; top-e: 0.0511 beyond its controls, 6 controls held out over 0.1969, worst error 0.008.
- `switch.agent-target-k.sensor-1`: 0.0015 apart; top-b-rear: 0.0494 beyond its controls, 6 controls held out over 0.1969, worst error 0.0103; top-d: 0.0494 beyond its controls, 6 controls held out over 0.1969, worst error 0.0097.
- `switch.shooter-lane.sensor-1`: 0.0029 apart; bare-top: 0.0165 beyond its controls, 2 controls held out over 0.0803, worst error 0.0089; underside-c: 0.0437 beyond its controls, 6 controls held out over 0.1969, worst error 0.0152.
- `switch.boop-ball-target.sensor-1`: 0.0074 apart; bare-top: 0.0903 beyond its controls, 13 controls held out over 0.1872, worst error 0.0061; top-e: 0.1838 beyond its controls, 37 controls held out over 0.368, worst error 0.0078.
- `lamp.weapons-90000.emitter-1`: 0.0028 apart; bare-top: 0.0261 beyond its controls, 6 controls held out over 0.1388, worst error 0.0048; top-e: 0.0287 beyond its controls, 7 controls held out over 0.0576, worst error 0.0081.
- `lamp.skill-shot-10000.emitter-1`: 0.0034 apart; bare-top: 0.0079 beyond its controls, 2 controls held out over 0.1554, worst error 0.0055; underside-c: 0.0409 beyond its controls, 2 controls held out over 0.1866, worst error 0.01.
- `lamp.skill-shot-50000.emitter-1`: 0.0055 apart; bare-top: 0.0075 beyond its controls, 2 controls held out over 0.0825, worst error 0.0059; underside-c: 0.0318 beyond its controls, 2 controls held out over 0.1969, worst error 0.013.
- `lamp.boop-ball-arrow.emitter-1`: 0.0034 apart; bare-top: 0.0053 beyond its controls, 2 controls held out over 0.1388, worst error 0.0044; underside-c: 0.0363 beyond its controls, 6 controls held out over 0.1049, worst error 0.0043.
- `gi.playfield.emitter-1`: 0.0104 apart; bare-top: 0.06 beyond its controls, 2 controls held out over 0.1388, worst error 0.0046; underside-c: 0.06 beyond its controls, 5 controls held out over 0.1244, worst error 0.0047.
- `gi.playfield.emitter-2`: 0.0095 apart; bare-top: 0.1169 beyond its controls, 8 controls held out over 0.2693, worst error 0.011; underside-c: 0.245 beyond its controls, 33 controls held out over 0.4951, worst error 0.0115.
- `gi.playfield.emitter-4`: 0.0083 apart; bare-top: 0.0338 beyond its controls, 2 controls held out over 0.1388, worst error 0.0046; underside-c: 0.1032 beyond its controls, 11 controls held out over 0.24, worst error 0.0188.
- `gi.playfield.emitter-5`: 0.0055 apart; bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.0409 beyond its controls, 4 controls held out over 0.0831, worst error 0.0102.
- `gi.playfield.emitter-10`: 0.0048 apart; bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-b: 0.0739 beyond its controls, 2 controls held out over 0.1816, worst error 0.0128.
- `gi.playfield.emitter-12`: 0.0081 apart; bare-top: 0.0077 beyond its controls, 2 controls held out over 0.0586, worst error 0.0046; underside-b-wood: 0.1597 beyond its controls, 8 controls held out over 0.5073, worst error 0.0143.
- `gi.playfield.emitter-14`: 0.0037 apart; bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.0981 beyond its controls, 6 controls held out over 0.1969, worst error 0.0152.
- `gi.playfield.emitter-15`: 0.0074 apart; bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.1037 beyond its controls, 18 controls held out over 0.2818, worst error 0.0128.
- `gi.playfield.emitter-16`: 0.0114 apart; bare-top: 0.0323 beyond its controls, 2 controls held out over 0.0892, worst error 0.0061; underside-b-wood: 0.2033 beyond its controls, 8 controls held out over 0.5073, worst error 0.0143.
- `lamp.credit-indicator.emitter-1`: 0.0098 apart; bare-top: 0.0702 beyond its controls, 3 controls held out over 0.1726, worst error 0.0061; underside-b-wood: 0.1772 beyond its controls, 8 controls held out over 0.5073, worst error 0.0143.
- `device.outhole-kicker.effect-1`: 0.0021 apart; bare-top: 0.105 beyond its controls, 4 controls held out over 0.2436, worst error 0.0067; underside-d: 0.1527 beyond its controls, 10 controls held out over 0.3148, worst error 0.012.
- `device.right-flippers.effect-1`: 0.0158 apart; bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.1115 beyond its controls, 20 controls held out over 0.2818, worst error 0.0089.

## General illumination

17 bulbs: One switched string: 16 sockets in holes of the panel and one in the thumper bumper. [Count and wiring](../../../evidence/excerpts/bally.spy-hunter.1984/general-illumination.md)

## Projection disclosures

- Every place is the measurement on the photographs. The table objects named in this seed only check it.
- The lamps 2 and 3 are two sockets side by side under one insert and are both placed on its centre.
- The reset coil 11 is placed on the four drop targets it raises; the coil hangs under the bank.
- The saucer coil is placed on its saucer, the slingshot coil on the slot of its kicking arm. The switch, the coil and the bulb of the thumper bumper stand on its centre. The flipper coils are placed on the flipper pivots.
- The gate 17 is placed on its axle, the outhole kicker 14 on its plate.
- The panel tilt, one of the three contacts of switch 15, hangs under the right front of the playfield. Three photographs of undersides did not give a place for it that held the test for positions outside the controls, so it is described in words only.
