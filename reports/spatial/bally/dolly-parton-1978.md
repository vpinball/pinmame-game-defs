# Dolly Parton (Bally 1979) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement inside its controls, except 6 that photographs of two boards extrapolate, and no used playfield device is unplaced.

The definition holds 108 validated placements and 101 controlled not-applicable records.

## Frame and method

The frame is the retained table: 952 × 1974 units, SHA-256 `a2434a5807c808959f52ef75b5dcafad026b5b9a744a536fb371cb337725fea6`, extraction manifest `165f0642625c5f38e678661f8a5058c2329249c762c8c0eb92d7a0839a68a6bd` over 545 files. Table objects: x=raw_x/952, y=raw_y/1974, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron.
[Pictures, reads and fits](../../../evidence/excerpts/bally.dolly-parton.1978/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| new-board-top | `photo.dolly-parton.new-board-top` | 62 | 0.0076 | 0.0085 |
| new-board-underside | `photo.dolly-parton.new-board-underside` | 57 | 0.0071 | 0.0079 |
| second-board-top | `photo.dolly-parton.second-board-top` | 37 | 0.004 | 0.0045 |
| third-board-top | `photo.dolly-parton.third-board-top` | 41 | 0.0044 | 0.0046 |
| wired-underside-a | `photo.dolly-parton.wired-underside-a` | 25 | 0.0044 | 0.0107 |
| wired-underside-b | `photo.dolly-parton.wired-underside-b` | 24 | 0.0057 | 0.0068 |

The table objects used lie at most 0.0046 from the measured parts. Every check stays within 0.0125.

These placements lie outside the controls of their photographs. The photographs of two boards agree on each:

- `switch.tilt.panel`: 0.0102 apart; new-board-underside: 0 beyond its controls, largest leave-one-out error 0.0079; wired-underside-a: 0.0197 beyond its controls, 2 controls held out over 0.3184, worst error 0.0116.
- `switch.outhole.sensor-1`: 0.0015 apart; new-board-top: 0.0302 beyond its controls, 5 controls held out over 0.0623, worst error 0.0027; third-board-top: 0.042 beyond its controls, 3 controls held out over 0.1181, worst error 0.004.
- `lamp.credit-indicator.emitter-1`: 0.0007 apart; new-board-top: 0.0179 beyond its controls, 6 controls held out over 0.2011, worst error 0.0029; second-board-top: 0.0179 beyond its controls, 6 controls held out over 0.1945, worst error 0.003.
- `device.outhole-kicker.effect-1`: 0.0015 apart; new-board-top: 0.0302 beyond its controls, 5 controls held out over 0.0623, worst error 0.0027; third-board-top: 0.042 beyond its controls, 3 controls held out over 0.1181, worst error 0.004.
- `gi.general-illumination.emitter-1`: 0.0036 apart; new-board-top: 0.0235 beyond its controls, 2 controls held out over 0.0624, worst error 0.0034; third-board-top: 0.0743 beyond its controls, 3 controls held out over 0.3035, worst error 0.0025.
- `gi.general-illumination.emitter-2`: 0.0028 apart; new-board-top: 0.0074 beyond its controls, 2 controls held out over 0.0562, worst error 0.0047; third-board-top: 0.0516 beyond its controls, 3 controls held out over 0.2073, worst error 0.0041.

## General illumination

26 bulbs: 23 sockets at holes of the panel and one in each of the three thumper bumpers. [Count and wiring](../../../evidence/excerpts/bally.dolly-parton.1978/general-illumination.md)

## Projection disclosures

- Coil 7 is placed on the outhole opening it empties, not on its body.
- Coil 13 is placed on the saucer, which is also the place of switch 24. Coils 11 and 12 are placed on the openings of their kicking arms.
- The thumper-bumper switches, coils and bulbs stand on their bumper's centre. The flipper coils are placed on the flipper pivots.
- A feature lamp is placed on the centre of its insert, and lamp 59 on its hole under the apron.
- The spinner switch is placed on the hole its wire goes through, beside the lane.
- The panel tilt is placed between the screw holes of its bracket under the wood. The table does not model it.
- Table objects kept their own coordinates where the photographs confirm them. The seven standup targets, the spinner hole, the rebound and slingshot contacts, the slingshot and reset coils, the outhole, lamp 59, the bulb in the large hole and the five bulbs the table lacks are placed where they were measured.
