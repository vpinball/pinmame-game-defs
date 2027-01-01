# Vector (Bally 1982) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement inside its controls, except 21 that photographs of two boards extrapolate, and no used playfield device is unplaced.

The definition holds 143 validated placements and 125 controlled not-applicable records.

## Frame and method

The frame is the retained table: 952 × 1974 units, SHA-256 `d6b5ceb4c7224acbb13dd5439166506180ca78a94c239a064f7c71cd6f261418`, extraction manifest `9d31cbdb9c0376223d41ead9b2d72c06e55383639da129cd15c720b85689ab02` over 1264 files. Table objects: x=raw_x/952, y=raw_y/1974, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron.
[Pictures, reads and fits](../../../evidence/excerpts/bally.vector.1981/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| apron-off-b | `photo.vector.apron-off-b` | 28 | 0.0027 | 0.0046 |
| assembled-new-board-top | `photo.vector.assembled-new-board-top` | 35 | 0.0026 | 0.0035 |
| lit-display | `photo.vector.lit-display` | 25 | 0.0042 | 0.006 |
| new-board-hype-top | `photo.vector.new-board-hype-top` | 10 | 0.0032 | 0.0065 |
| new-board-top-front | `photo.vector.new-board-top-front` | 39 | 0.0072 | 0.0089 |
| new-board-top-rear | `photo.vector.new-board-top-rear` | 51 | 0.0077 | 0.0093 |
| new-board-underside-front | `photo.vector.new-board-underside` | 62 | 0.0054 | 0.0071 |
| new-board-underside-rear | `photo.vector.new-board-underside` | 37 | 0.0069 | 0.0077 |
| new-board-whole-top | `photo.vector.new-board-whole-top` | 29 | 0.0041 | 0.0044 |
| new-board-wired-underside | `photo.vector.new-board-wired-underside` | 29 | 0.0045 | 0.0052 |
| original-underside-lower | `photo.vector.original-underside-lower` | 26 | 0.0077 | 0.0086 |
| original-underside-rear | `photo.vector.original-underside-rear` | 15 | 0.0034 | 0.0042 |
| original-underside-upper | `photo.vector.original-underside-upper` | 13 | 0.0082 | 0.0106 |
| rear-e | `photo.vector.rear-e` | 9 | 0.0024 | 0.0053 |
| rear-f | `photo.vector.rear-f` | 21 | 0.0037 | 0.0056 |
| right-side-h | `photo.vector.right-side-h` | 22 | 0.0044 | 0.0049 |
| trough-c | `photo.vector.trough-c` | 31 | 0.0019 | 0.0025 |
| trough-d | `photo.vector.trough-d` | 22 | 0.0013 | 0.002 |

The table objects used lie at most 0.0091 from the measured parts. Every check stays within 0.0125.

These placements lie outside the controls of their photographs. The photographs of two boards agree on each:

- `switch.trough-end.sensor-1`: 0.009 apart; apron-off-b: 0.035 beyond its controls, 11 controls held out over 0.0774, worst error 0.0027; assembled-new-board-top: 0.035 beyond its controls, 17 controls held out over 0.0715, worst error 0.0032.
- `switch.trough-end.sensor-2`: 0.0055 apart; new-board-top-front: 0.0547 beyond its controls, 7 controls held out over 0.1405, worst error 0.0087; apron-off-b: 0.0683 beyond its controls, 20 controls held out over 0.1372, worst error 0.0102.
- `switch.trough-left-of-outhole.sensor-1`: 0.0093 apart; apron-off-b: 0.0532 beyond its controls, 18 controls held out over 0.1134, worst error 0.0034; assembled-new-board-top: 0.0531 beyond its controls, 18 controls held out over 0.1749, worst error 0.0045.
- `switch.outhole.sensor-1`: 0.0017 apart; assembled-new-board-top: 0.0723 beyond its controls, 16 controls held out over 0.1834, worst error 0.0062; apron-off-b: 0.0727 beyond its controls, 21 controls held out over 0.1507, worst error 0.0062.
- `switch.shooter-lane.sensor-1`: 0.0038 apart; new-board-underside-front: 0.1259 beyond its controls, 16 controls held out over 0.2922, worst error 0.0069; right-side-h: 0.1138 beyond its controls, 12 controls held out over 0.2663, worst error 0.0086.
- `switch.tilt.sensor-1`: 0.012 apart; new-board-underside-front: 0.0724 beyond its controls, 10 controls held out over 0.1704, worst error 0.0034; original-underside-lower: 0.1279 beyond its controls, 9 controls held out over 0.4721, worst error 0.0104.
- `switch.target-e.sensor-1`: 0.0044 apart; new-board-hype-top: 0.0185 beyond its controls, 2 controls held out over 0.0551, worst error 0.0028; original-underside-upper: 0 beyond its controls, largest leave-one-out error 0.0106.
- `switch.target-p.sensor-1`: 0.0016 apart; new-board-hype-top: 0.0199 beyond its controls, 2 controls held out over 0.0551, worst error 0.0028; original-underside-upper: 0 beyond its controls, largest leave-one-out error 0.0106.
- `switch.target-y.sensor-1`: 0.0025 apart; new-board-hype-top: 0.0205 beyond its controls, 2 controls held out over 0.0551, worst error 0.0028; original-underside-upper: 0 beyond its controls, largest leave-one-out error 0.0106.
- `switch.target-h.sensor-1`: 0.0075 apart; new-board-hype-top: 0.0221 beyond its controls, 2 controls held out over 0.0551, worst error 0.0028; original-underside-upper: 0.02 beyond its controls, 2 controls held out over 0.0502, worst error 0.0097.
- `gi.top-panel.emitter-1`: 0.0031 apart; new-board-underside-rear: 0.075 beyond its controls, 3 controls held out over 0.1749, worst error 0.0081; original-underside-rear: 0.075 beyond its controls, 4 controls held out over 0.2258, worst error 0.009.
- `gi.top-panel.emitter-2`: 0.0108 apart; new-board-underside-rear: 0.0565 beyond its controls, 9 controls held out over 0.1153, worst error 0.0113; original-underside-rear: 0.0944 beyond its controls, 2 controls held out over 0.2608, worst error 0.0121.
- `lamp.credit-indicator.emitter-1`: 0.0018 apart; assembled-new-board-top: 0.0399 beyond its controls, 2 controls held out over 0.1749, worst error 0.0036; apron-off-b: 0.0693 beyond its controls, 6 controls held out over 0.146, worst error 0.0029.
- `lamp.arrow-1.emitter-2`: 0.0014 apart; new-board-underside-rear: 0.0055 beyond its controls, 2 controls held out over 0.1174, worst error 0.0067; original-underside-rear: 0.0177 beyond its controls, 2 controls held out over 0.0806, worst error 0.0042.
- `lamp.vectorscan-qualified.emitter-2`: 0.0016 apart; new-board-underside-rear: 0.0777 beyond its controls, 4 controls held out over 0.2032, worst error 0.0079; original-underside-rear: 0.0768 beyond its controls, 4 controls held out over 0.1735, worst error 0.0092.
- `lamp.arrow-2.emitter-2`: 0.0011 apart; new-board-underside-rear: 0.0047 beyond its controls, 2 controls held out over 0.0116, worst error 0.003; rear-f: 0.0049 beyond its controls, 2 controls held out over 0.1909, worst error 0.0105.
- `lamp.shooter-plunger.emitter-1`: 0.0068 apart; assembled-new-board-top: 0.1306 beyond its controls, 21 controls held out over 0.2642, worst error 0.0063; apron-off-b: 0.1557 beyond its controls, 15 controls held out over 0.361, worst error 0.0068.
- `lamp.shooter-plunger.emitter-2`: 0.0077 apart; new-board-top-front: 0.115 beyond its controls, 16 controls held out over 0.2343, worst error 0.0107; apron-off-b: 0.1721 beyond its controls, 15 controls held out over 0.361, worst error 0.0068.
- `lamp.arrow-3.emitter-2`: 0.0019 apart; new-board-underside-rear: 0.0049 beyond its controls, 2 controls held out over 0.0233, worst error 0.0047; rear-f: 0.003 beyond its controls, 2 controls held out over 0.0239, worst error 0.0066.
- `lamp.arrow-4.emitter-2`: 0.0031 apart; new-board-underside-rear: 0.0122 beyond its controls, 7 controls held out over 0.0275, worst error 0.0044; rear-f: 0.0113 beyond its controls, 2 controls held out over 0.0572, worst error 0.0047.
- `device.outhole-kicker-upper-left-target.effect-1`: 0.0017 apart; assembled-new-board-top: 0.0723 beyond its controls, 16 controls held out over 0.1834, worst error 0.0062; apron-off-b: 0.0727 beyond its controls, 21 controls held out over 0.1507, worst error 0.0062.

## General illumination

14 bulbs: Seven sockets on each of the two switched strings, one for the lower and one for the top panel. [Count and wiring](../../../evidence/excerpts/bally.vector.1981/general-illumination.md)

## Projection disclosures

- Coils 1, 2 and 4 are placed on the middle slot of the bank they raise, not on their bodies. Coils 7 to 12 are placed on the target or saucer they work on, and coil 7 also on the outhole opening it empties.
- Coils 14 and 15 are placed on the openings of their kicking arms. The switch, the coil and the bulb of the thumper bumper stand on its centre. The flipper coils are placed on the flipper pivots.
- The gate 14 is placed on the hole of the panel under its wire, the tilt 15 on a screw of its bracket.
- The two halves of the playfield display are placed on the middles of their windows.
