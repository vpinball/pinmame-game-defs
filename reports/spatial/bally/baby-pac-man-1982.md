# Baby Pac-Man (Bally 1982) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement inside its controls, and no used playfield device is unplaced.

The definition holds 101 validated placements and 82 controlled not-applicable records.

## Frame and method

The frame is the retained table: 1100 × 1600 units, SHA-256 `74a6378a99feb4c2733a355d76fcd4f4dee451ff9bc972b0490ba9219237ae7b`, extraction manifest `6c170279b1879a652016ecd13b43047a62d6668c362279ecbf827c4a063ee274` over 309 files. Table objects: x=raw_x/1100, y=raw_y/1600, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron.
[Pictures, reads and fits](../../../evidence/excerpts/bally.baby-pac-man.1982/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| panel-drawing | `manual.bally.baby-pac-man.1982` | 30 | 0.0035 | 0.0042 |
| rear-left | `photo.baby-pac-man.rear-left` | 22 | 0.005 | 0.0058 |
| rear-right | `photo.baby-pac-man.rear-right` | 18 | 0.0022 | 0.0032 |
| top | `photo.baby-pac-man.stripped-top` | 44 | 0.0043 | 0.0072 |
| underside | `photo.baby-pac-man.underside` | 40 | 0.0058 | 0.0072 |
| underside-2 | `photo.baby-pac-man.underside-stripped` | 38 | 0.008 | 0.0085 |
| underside-b | `photo.baby-pac-man.underside-machine-b` | 33 | 0.0127 | 0.0192 |
| underside-c | `photo.baby-pac-man.underside-machine-c` | 13 | 0.0028 | 0.0058 |

The table objects used lie at most 0.0187 from the measured parts. Every check stays within 0.02.

## General illumination

17 bulbs: One uncontrolled string of 17 sockets in holes of the panel. [Count and wiring](../../../evidence/excerpts/bally.baby-pac-man.1982/general-illumination.md)

## Projection disclosures

- Every place is the measurement on the photographs. The table objects named in this seed only check it.
- The left, right and rear edges of the frame are the edges of the real panel. Its front edge is at y = 0.808; the table's picture goes on below it.
- The reset coil 2 is placed on the middle target, the coils 3, 5 and 7 on the target they pull down.
- The saucer coils and the outhole kicker are placed on their hole. The flipper coils and the end-of-stroke contact 1 are placed on the flipper pivots.
- The spinners are placed on the middle between the two screw holes of their brackets, in the panel; the axle stands above it.
- The drop targets are placed in the middle of their openings.
