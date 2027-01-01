# Space Invaders (Bally 1980) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement inside its controls, except 11 that photographs of two boards extrapolate, and no used playfield device is unplaced.

The definition holds 144 validated placements and 143 controlled not-applicable records.

## Frame and method

The frame is the retained table: 1257 × 1904 units, SHA-256 `534ca4ae105acd1fa76ee7efbfc3d4bd5737733396af207b951ba4100a09e06d`, extraction manifest `86120a0658b7449f1f0fb06678ccfb75d913ab77b779fb08ebafc37bc52d6697` over 988 files. Table objects: x=raw_x/1257, y=raw_y/1904, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron.
[Pictures, reads and fits](../../../evidence/excerpts/bally.space-invaders.1980/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| first-board-top | `photo.space-invaders.first-board-top` | 102 | 0.0033 | 0.0037 |
| second-board-top | `photo.space-invaders.second-board-top` | 66 | 0.0091 | 0.0102 |
| second-board-underside | `photo.space-invaders.second-board-underside` | 91 | 0.0064 | 0.0077 |

The table objects used lie at most 0.0102 from the measured parts. Every check stays within 0.0125.

These placements lie outside the controls of their photographs. The photographs of two boards agree on each:

- `switch.outhole.sensor-1`: 0.0103 apart; first-board-top: 0.0124 beyond its controls, 2 controls held out over 0.0323, worst error 0.0012; second-board-top: 0.0215 beyond its controls, 2 controls held out over 0.1882, worst error 0.0068.
- `switch.left-outlane.sensor-1`: 0.0022 apart; first-board-top: 0.0468 beyond its controls, 14 controls held out over 0.1027, worst error 0.0034; second-board-underside: 0.0468 beyond its controls, 7 controls held out over 0.1014, worst error 0.0052.
- `switch.collect-bonus-rollover.sensor-1`: 0.0014 apart; first-board-top: 0.0157 beyond its controls, 4 controls held out over 0.047, worst error 0.0031; second-board-underside: 0.0508 beyond its controls, 6 controls held out over 0.1363, worst error 0.0087.
- `lamp.credit-indicator.emitter-1`: 0.0044 apart; first-board-top: 0.0156 beyond its controls, 2 controls held out over 0.0468, worst error 0.0014; second-board-underside: 0.0971 beyond its controls, 19 controls held out over 0.2701, worst error 0.0096.
- `device.outhole-kicker.effect-1`: 0.0103 apart; first-board-top: 0.0124 beyond its controls, 2 controls held out over 0.0323, worst error 0.0012; second-board-top: 0.0215 beyond its controls, 2 controls held out over 0.1882, worst error 0.0068.
- `gi.general-illumination.emitter-1`: 0.0032 apart; first-board-top: 0.0447 beyond its controls, 5 controls held out over 0.1059, worst error 0.0042; second-board-underside: 0.0447 beyond its controls, 5 controls held out over 0.1059, worst error 0.0093.
- `gi.general-illumination.emitter-2`: 0.0024 apart; first-board-top: 0.033 beyond its controls, 2 controls held out over 0.0781, worst error 0.0041; second-board-underside: 0.033 beyond its controls, 2 controls held out over 0.0781, worst error 0.0089.
- `gi.general-illumination.emitter-3`: 0.0047 apart; first-board-top: 0.0785 beyond its controls, 10 controls held out over 0.1597, worst error 0.0042; second-board-underside: 0.0785 beyond its controls, 11 controls held out over 0.1597, worst error 0.0075.
- `gi.general-illumination.emitter-6`: 0.0032 apart; first-board-top: 0.0244 beyond its controls, 2 controls held out over 0.1098, worst error 0.004; second-board-underside: 0.024 beyond its controls, 2 controls held out over 0.1098, worst error 0.0088.
- `gi.general-illumination.emitter-15`: 0.0014 apart; first-board-top: 0.0052 beyond its controls, 2 controls held out over 0.0785, worst error 0.0029; second-board-underside: 0.0052 beyond its controls, 2 controls held out over 0.0785, worst error 0.0066.
- `gi.general-illumination.emitter-27`: 0.0053 apart; first-board-top: 0.0496 beyond its controls, 2 controls held out over 0.1528, worst error 0.0038; second-board-underside: 0.0496 beyond its controls, 2 controls held out over 0.1454, worst error 0.0073.

## General illumination

34 bulbs: 27 sockets at openings of the panel and one in each of the seven bumpers. [Count and wiring](../../../evidence/excerpts/bally.space-invaders.1980/general-illumination.md)

## Projection disclosures

- Coil 7 and switch 8 are placed on the middle of the outhole opening's rear edge, because the opening reaches beyond the table's front edge.
- Coil 8 is placed on the middle target of its bank, coil 9 on its target. Coils 14 and 15 are placed on the openings of their kicking arms.
- The switches, coils and bulbs of the bumpers stand on their bumper's centre. The flipper coils and the contacts 33 and 35 are placed on the flipper pivots.
- A feature lamp is placed on the centre of its insert, and lamp 59 on its hole under the apron. Lamps 20, 36 and 52 have two inserts each.
- The bulbs of the hoop's star buttons are placed on the buttons they light.
- The spinner switch is placed on the hole its wire goes through, beside the lane.
- Address 7, the tilt circuit, counts as cabinet equipment and has no placement. Two of its three contacts are in the cabinet; the third, the panel tilt under the wood at the right front, is never touched by a ball, and its place is given in words.
- Table objects kept their own coordinates for the rollovers, targets, bumpers and flippers, where the photographs confirm them. The lamps, the spinner hole, the 50-point and slingshot contacts, the slingshot coils, the outhole and the lighting sockets are placed where they were measured.
