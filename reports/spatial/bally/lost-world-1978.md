# Lost World (Bally 1978) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement inside its controls, except 10 that photographs of two boards extrapolate, and no used playfield device is unplaced.

The definition holds 106 validated placements and 103 controlled not-applicable records.

## Frame and method

The frame is the retained table: 952 × 1974 units, SHA-256 `25e9cc53709801410e298ec7ebb024f3adf769275eaebf31313d7669ccef1554`, extraction manifest `832909f3ef9a07a3cd7f2e81dc5b4c3aa87195ba597c896d1949f5ef3271d972` over 578 files. Table objects: x=raw_x/952, y=raw_y/1974, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron.
[Pictures, reads and fits](../../../evidence/excerpts/bally.lost-world.1978/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| first-board-top | `photo.lost-world.first-board-top` | 62 | 0.0065 | 0.0069 |
| first-board-underside | `photo.lost-world.first-board-underside` | 62 | 0.0073 | 0.0081 |
| fourth-board-top | `photo.lost-world.fourth-board-top` | 25 | 0.0052 | 0.0092 |
| fourth-board-underside | `photo.lost-world.fourth-board-underside` | 46 | 0.0096 | 0.0143 |
| third-board-underside | `photo.lost-world.third-board-underside` | 61 | 0.0086 | 0.0105 |
| wired-underside | `photo.lost-world.wired-underside` | 21 | 0.0058 | 0.0086 |

The table objects used lie at most 0.0073 from the measured parts. Every check stays within 0.0125.

These placements lie outside the controls of their photographs. The photographs of two boards agree on each:

- `switch.tilt.panel`: 0.0013 apart; first-board-underside: 0.0597 beyond its controls, 7 controls held out over 0.1326, worst error 0.0085; third-board-underside: 0.0606 beyond its controls, 9 controls held out over 0.1326, worst error 0.0093.
- `switch.outhole.sensor-1`: 0.0022 apart; first-board-top: 0.0357 beyond its controls, 3 controls held out over 0.0944, worst error 0.0033; fourth-board-top: 0.0378 beyond its controls, 2 controls held out over 0.14, worst error 0.0021.
- `lamp.credit-indicator.emitter-1`: 0.0019 apart; first-board-top: 0.0332 beyond its controls, 2 controls held out over 0.0971, worst error 0.0031; fourth-board-top: 0.0351 beyond its controls, 2 controls held out over 0.1406, worst error 0.003.
- `lamp.special-left-outlane.emitter-1`: 0.0012 apart; first-board-underside: 0.0066 beyond its controls, 2 controls held out over 0.098, worst error 0.0069; third-board-underside: 0.0056 beyond its controls, 2 controls held out over 0.098, worst error 0.0052.
- `device.outhole-kicker.effect-1`: 0.0022 apart; first-board-top: 0.0357 beyond its controls, 3 controls held out over 0.0944, worst error 0.0033; fourth-board-top: 0.0378 beyond its controls, 2 controls held out over 0.14, worst error 0.0021.
- `gi.general-illumination.emitter-1`: 0.0024 apart; first-board-underside: 0.0665 beyond its controls, 4 controls held out over 0.1459, worst error 0.0044; third-board-underside: 0.0679 beyond its controls, 4 controls held out over 0.1616, worst error 0.0068.
- `gi.general-illumination.emitter-2`: 0.0024 apart; first-board-underside: 0.0351 beyond its controls, 2 controls held out over 0.1233, worst error 0.0058; third-board-underside: 0.0368 beyond its controls, 2 controls held out over 0.1233, worst error 0.0062.
- `gi.general-illumination.emitter-3`: 0.0032 apart; first-board-underside: 0.0345 beyond its controls, 2 controls held out over 0.1202, worst error 0.0095; third-board-underside: 0.0367 beyond its controls, 2 controls held out over 0.1202, worst error 0.0124.
- `gi.general-illumination.emitter-15`: 0.0009 apart; first-board-underside: 0.0113 beyond its controls, 2 controls held out over 0.0686, worst error 0.0051; third-board-underside: 0.011 beyond its controls, 2 controls held out over 0.0686, worst error 0.0036.
- `gi.general-illumination.emitter-24`: 0.0044 apart; first-board-top: 0.0739 beyond its controls, 11 controls held out over 0.1754, worst error 0.0029; third-board-underside: 0.0783 beyond its controls, 13 controls held out over 0.1837, worst error 0.008.

## General illumination

27 bulbs: 24 sockets at openings of the panel and one in each of the three thumper bumpers. [Count and wiring](../../../evidence/excerpts/bally.lost-world.1978/general-illumination.md)

## Projection disclosures

- Coil 7 is placed on the outhole opening it empties, not on its body.
- Coils 8 and 13 are placed on the saucers, which are also the places of switches 23 and 24. Coils 12 and 14 are placed on the openings of their kicking arms.
- The thumper-bumper switches, coils and bulbs stand on their bumper's centre. The flipper coils are placed on the flipper pivots.
- A feature lamp is placed on the centre of its insert, and lamp 59 on its hole under the apron.
- The spinner switch is placed on the hole its wire goes through, beside the lane.
- The panel tilt is placed between the screw holes of its bracket under the wood. The table does not model it.
- Table objects kept their own coordinates where the photographs confirm them. The C, D, E and F targets, the right top target, the spinner hole, the rebound and slingshot contacts, the slingshot coils, the outhole, lamp 59, the bulb in the large hole and the front bulb under the right slingshot are placed where they were measured.
