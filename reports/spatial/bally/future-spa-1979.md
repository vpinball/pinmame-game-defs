# Future Spa (Bally 1979) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement inside its controls, except 6 that photographs of two boards extrapolate, and no used playfield device is unplaced.

The definition holds 132 validated placements and 143 controlled not-applicable records.

## Frame and method

The frame is the retained table: 1257 × 1974 units, SHA-256 `50d6296c8d4b581e42bcdda6ecdb8999b2bd8497837c44a66a009d13aa3468fd`, extraction manifest `b39fba21d58212c3c085ce329df21a462f1e21236a62ad3722c02d7b55e91640` over 1112 files. Table objects: x=raw_x/1257, y=raw_y/1974, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron.
[Pictures, reads and fits](../../../evidence/excerpts/bally.future-spa.1979/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| new-board-top | `photo.future-spa.new-board-top` | 97 | 0.005 | 0.0054 |
| new-board-underside | `photo.future-spa.new-board-underside` | 93 | 0.0033 | 0.0036 |
| original-board-top | `photo.future-spa.original-board-top` | 77 | 0.004 | 0.0042 |
| original-board-underside | `photo.future-spa.original-board-underside` | 76 | 0.0035 | 0.0039 |
| stripped-top | `photo.future-spa.stripped-top` | 9 | 0.0016 | 0.0043 |
| wired-underside-a | `photo.future-spa.wired-underside-a` | 16 | 0.0027 | 0.0049 |
| wired-underside-b | `photo.future-spa.wired-underside-b` | 20 | 0.0048 | 0.0058 |

The table objects used lie at most 0.0046 from the measured parts. Every check stays within 0.0125.

These placements lie outside the controls of their photographs. The photographs of two boards agree on each:

- `switch.tilt.panel`: 0.0012 apart; new-board-underside: 0.07 beyond its controls, 8 controls held out over 0.1667, worst error 0.0021; wired-underside-a: 0.0843 beyond its controls, 2 controls held out over 0.2036, worst error 0.005.
- `switch.outhole.sensor-1`: 0.0028 apart; new-board-top: 0.0222 beyond its controls, 2 controls held out over 0.0771, worst error 0.0036; original-board-top: 0.0251 beyond its controls, 2 controls held out over 0.0771, worst error 0.0041.
- `lamp.credit-indicator.emitter-1`: 0.0038 apart; new-board-top: 0.0194 beyond its controls, 2 controls held out over 0.1095, worst error 0.0036; original-board-top: 0.0671 beyond its controls, 11 controls held out over 0.1472, worst error 0.0047.
- `device.outhole-kicker.effect-1`: 0.0028 apart; new-board-top: 0.0222 beyond its controls, 2 controls held out over 0.0771, worst error 0.0036; original-board-top: 0.0251 beyond its controls, 2 controls held out over 0.0771, worst error 0.0041.
- `gi.general-illumination.emitter-4`: 0.0004 apart; new-board-underside: 0.0284 beyond its controls, 3 controls held out over 0.0655, worst error 0.0035; original-board-underside: 0.0318 beyond its controls, 3 controls held out over 0.0684, worst error 0.0025.
- `gi.general-illumination.emitter-30`: 0.005 apart; wired-underside-a: 0.0443 beyond its controls, 2 controls held out over 0.315, worst error 0.0096; wired-underside-b: 0.0443 beyond its controls, 2 controls held out over 0.315, worst error 0.0124.

## General illumination

34 bulbs: 30 sockets at holes of the panel and one in each thumper bumper except the bottom left one, whose bulb is the matrix lamp 56. [Count and wiring](../../../evidence/excerpts/bally.future-spa.1979/general-illumination.md)

## Projection disclosures

- Coil 2 hangs hidden under the four drop targets. It is placed on the middle of the bank's slots, the part it lifts.
- Coil 7 is placed on the outhole opening it empties, not on its body, which lies under the apron.
- Coil 8 is placed on the saucer, which is also the place of switch 24. Coil 9 is placed on the opening its plunger works in, coil 15 on the opening of its kicking arm.
- Coil 17 is placed on the gate's pivot. The gate reaches from there to the post at the right of the lane.
- The thumper-bumper switches, coils and bulbs stand on their bumper's centre. The flipper coils are placed on the flipper pivots.
- A feature lamp is placed on the centre of its insert, and lamp 59 on its hole under the apron.
- The spinner switches are placed on the holes their wires go through, beside the lanes.
- The panel tilt is placed between the screw holes of its bracket under the wood. The table does not model it.
- Table objects kept their own coordinates where the photographs confirm them. The two standup targets, the spinner holes, the rebound and slingshot contacts, the outhole, the kickback, lamp 59 and the bulb in the large hole are placed where they were measured.
