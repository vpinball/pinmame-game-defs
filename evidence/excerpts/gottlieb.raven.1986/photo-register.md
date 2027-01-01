# Raven playfield positions from photographs

The retained table's playfield picture shows a bare board, stretched over the table (952 x 1974 units). A pixel of its 1519 x 3150 divided by that size is a table coordinate. Four photographs, of another board and two complete machines, are fitted to it, each by one homography. The reads, controls and checks are in `tools/seeds/gottlieb/raven-1986-photo-register.json`; `tools/playfield_register.py` evaluates them.

| page | file | what it shows | controls | largest residual | largest leave-one-out miss |
| --- | --- | --- | --- | --- | --- |
| table-picture | `extracted/images/Raven Playfield.png` | Picture of a bare board from above: artwork, inserts, slots and holes | frame |  |  |
| rear-underside | `pinside/pinside_market_155919_1_5ad692643336.jpg` | Rear half of the wired underside of a complete machine | 16 | 0.0024 | 0.0035 |
| front-underside | `pinside/pinside_market_155919_2_b3289212d9c9.jpg` | Front half of the same underside | 22 | 0.0043 | 0.0075 |
| stripped-top | `pinside/pinside_archive_374_5436b9c95e1a.jpg` | A second board from above, without its parts | 120 | 0.0129 | 0.0154 |
| second-underside | `pinside/pinside_market_167637_11_c03ac0f0d72e.jpg` | The wired underside of a third machine | 12 | 0.0028 | 0.0074 |

The controls are inserts, slots, holes and edges. The register holds 115 positions, all inside the controls of their pages. All but one are read on the table's picture and checked on at least one photograph; the tilt is read on the front underside and checked on the third machine. The largest difference between two pictures is 0.011, at `outhole`, within the limit of 0.0125. The fit that measures or checks a position leaves out the controls closest to it.

The camera of `stripped-top` stood close, and its lens bends the front of the board. The two front slot ends of the flippers' rails and the outer corner of the outhole's cut-out are therefore no controls there, and its largest difference is at the front.

98 positions are also compared with the table's own object; the largest difference is 0.008, at `right-side-rollover`. For the others the table has no object at the place, or none within 0.0095: `flash-left`, `flash-right`, `helicopter-shaft`, `illumination-4`, `illumination-5`, `illumination-6`, `lamp-17`, `left-deflector-contact`, `left-kicker`, `left-side-rollover`, `outhole`, `ramp`, `right-deflector-contact`, `right-kicker`, `spinner-wire`, `tilt`, `top-rollunder-wire`. The table's light L17 stands 0.012 from the insert.

## Lamps

A lamp is placed on the centre of its insert. Lamps 17 to 20 have two places each: the long insert SNIPER that points at a target, and the slot of that target, where the location drawing prints the same number again.

The chaser outputs AL1 to AL9 have a place in the dial in front of the flippers and one in the lane at the left; AL10 has one in the dial only. The numbers are those of the location drawing. The lamp RAMP has no number there. On the underside the bare wire that joins the sockets of the lane, which the sheet calls 355, goes on to one further socket, the one of the star rollover (0.094, 0.273). The sheet draws ten lamps on that wire, nine of the lane and RAMP, so RAMP is the bulb below the star rollover.

The two #67 lamps stand in the round holes (0.053, 0.473) and (0.855, 0.474).

## Contacts and coils

- The contact 45 has four places: the openings of the two kicking arms, (0.222, 0.67) and (0.686, 0.671), and the holes of the contacts at the two deflectors, (0.122, 0.489) and (0.789, 0.484).
- The top, left and right spot targets share one slot each. Each target stands in the middle of its part. The table's objects, one for each target, agree.
- The top rollunder (0.238, 0.178) and the spinner (0.833, 0.409) are placed on the holes that their wires go through.
- The ramp (0.113, 0.174) is the middle between the two slots through which the coil's levers reach it.
- The helicopter (0.828, 0.182) is the hole of the motor's shaft.
- The tilt (0.878, 0.746) is the middle of its bracket's two screws.

## Open holes

The openings of the bare board were listed one by one by a reader who did not know the register: 130. 102 of them are places of this register. The other 28 are named with their part in the register; two small ones, beside the star rollover and beside the left flipper, are not identified. No lamp hole is left over.
