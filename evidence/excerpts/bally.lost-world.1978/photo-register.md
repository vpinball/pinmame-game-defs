# Lost World playfield positions from photographs

The retained table's playfield picture shows the whole playfield, stretched over the table (952 × 1974 units). A pixel of its 1975 × 4096 divided by that size is a table coordinate. Six photographs of four boards are fitted to it, each by one homography. The reads, controls and checks are in `tools/seeds/bally/lost-world-1978-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `extracted/images/pf4.png` | Artwork, inserts, lane slots, target slots and holes | frame |  |  |
| first-board-top | `photos/ipdb-1476-image-14.jpg` | An unused bare board from above | 62 | 0.0065 | 0.0069 |
| first-board-underside | `photos/ipdb-1476-image-19.jpg` | The underside of the same board | 62 | 0.0073 | 0.0081 |
| third-board-underside | `photos/pinside-market-87451-57.jpg` | The bare underside of a used board | 61 | 0.0086 | 0.0105 |
| fourth-board-underside | `photos/pinside-market-88324-66.jpg` | The bare underside of another used board | 46 | 0.0096 | 0.0143 |
| fourth-board-top | `photos/pinside-market-88324-65.jpg` | The same used board from above; its controls lie in front of y 0.35 | 25 | 0.0052 | 0.0092 |
| wired-underside | `photos/pinside-1807172-52.jpg` | The wired underside of an original machine | 21 | 0.0058 | 0.0086 |

One control of the fourth board's underside is missed by more than the limit when it is left out. Every position confirmed on that picture is also confirmed on another board. Two pictures of a further board, `photos/pinside-market-65091-35.jpg` and `-43.jpg`, are retained and not used: their fits missed several left-out controls by more than the limit.

The register holds 97 positions. Each is read on one picture and confirmed on at least one of another board within 0.0125 normalized. The largest check offset is 0.0117. The fit that measures or checks a position leaves out the controls within 0.02 of it.

## Outside the controls

Nine positions lie outside the controls of every photograph that could enclose them. For each, photographs of two boards were fitted without the controls nearest to it, to a distance larger than its own, and the worst error of the left-out controls is given:

- `lamp.60`, (0.057, 0.64): The insert of the left outlane special. The two boards differ by 0.0012 (first-board-underside: 0.0066 beyond its controls, 2 controls held out over 0.098, worst error 0.0069; third-board-underside: 0.0056 beyond its controls, 2 controls held out over 0.098, worst error 0.0052).
- `gi.rear-left`, (0.1, 0.072): The bulb in the left rear corner. The two boards differ by 0.0024 (first-board-underside: 0.0665 beyond its controls, 4 controls held out over 0.1459, worst error 0.0044; third-board-underside: 0.0679 beyond its controls, 4 controls held out over 0.1616, worst error 0.0068).
- `gi.rear-arch-left`, (0.183, 0.035): The bulb at the left end of the rear arch. The two boards differ by 0.0024 (first-board-underside: 0.0351 beyond its controls, 2 controls held out over 0.1233, worst error 0.0058; third-board-underside: 0.0368 beyond its controls, 2 controls held out over 0.1233, worst error 0.0062).
- `gi.rear-arch-right`, (0.803, 0.035): The bulb at the right end of the rear arch. The two boards differ by 0.0032 (first-board-underside: 0.0345 beyond its controls, 2 controls held out over 0.1202, worst error 0.0095; third-board-underside: 0.0367 beyond its controls, 2 controls held out over 0.1202, worst error 0.0124).
- `gi.left-side`, (0.066, 0.366): The bulb behind the long rubber of the left side. The two boards differ by 0.0009 (first-board-underside: 0.0113 beyond its controls, 2 controls held out over 0.0686, worst error 0.0051; third-board-underside: 0.011 beyond its controls, 2 controls held out over 0.0686, worst error 0.0036).
- `gi.large-hole`, (0.884, 0.067): The bulb in the large hole at the right rear. The two boards differ by 0.0044 (first-board-top: 0.0739 beyond its controls, 11 controls held out over 0.1754, worst error 0.0029; third-board-underside: 0.0783 beyond its controls, 13 controls held out over 0.1837, worst error 0.008).
- `lamp.59`, (0.173, 0.884): The credit indicator's hole, in the bare wood under the apron at the left. The two boards differ by 0.0019 (first-board-top: 0.0332 beyond its controls, 2 controls held out over 0.0971, worst error 0.0031; fourth-board-top: 0.0351 beyond its controls, 2 controls held out over 0.1406, worst error 0.003).
- `switch.8`, (0.465, 0.96): The outhole opening under the apron. The two boards differ by 0.0022 (first-board-top: 0.0357 beyond its controls, 3 controls held out over 0.0944, worst error 0.0033; fourth-board-top: 0.0378 beyond its controls, 2 controls held out over 0.14, worst error 0.0021).
- `switch.7`, (0.826, 0.79): The panel tilt's bracket, on the underside at the right front. The two boards differ by 0.0013 (first-board-underside: 0.0597 beyond its controls, 7 controls held out over 0.1326, worst error 0.0085; third-board-underside: 0.0606 beyond its controls, 9 controls held out over 0.1326, worst error 0.0093).

## Lamps

The 39 inserts and the hole of the credit indicator (59) make 40 lamp places. A lamp is placed on the centre of its insert. The table's `l59` stands off the hole.

## Contacts

- The ten-point rebounds have two leaf contacts behind each of the two long rubbers, placed on the slots their leaves come up through: right (0.695, 0.265) and (0.646, 0.338), left (0.092, 0.324) and (0.132, 0.377).
- Each slingshot has a leaf contact toward either end of its rubber: left (0.215, 0.695) and (0.257, 0.737), right (0.692, 0.695) and (0.648, 0.741). The kicking arms work in the openings between them, (0.227, 0.717) and (0.681, 0.716).
- Address 5 has two places: the rollover button (0.325, 0.123) and the slot of the red target (0.712, 0.194).
- The targets C (0.087, 0.518), E (0.087, 0.569), D (0.814, 0.518) and F (0.814, 0.569) are placed on their slots. The table has walls there.
- The spinner's contact is worked by a wire through the hole (0.168, 0.248) beside the lane. The table's spinner object hangs over the lane.
- The outhole opening is at (0.465, 0.96). On the wired underside the kicker's contact stack sits beside it at about (0.324, 0.963).
- The panel tilt is placed between the two screw holes of its bracket on the underside, (0.826, 0.79). The table does not model it.

## Lighting sockets

Twenty round holes belong to no lamp output and no contact, and the slots of the C, D, E and F targets reach outward behind the target far enough for a bulb. The wired underside shows a socket at each of these 24 places. At 19 of them its middle could be read and was used as a check. At the other five, `gi.left-rear-1`, `gi.left-rear-2`, `gi.den-lane-left`, `gi.left-side`, `gi.left-slingshot-front`, a bracket or the wiring hides the middle, so they are confirmed on the bare boards.

The table has a bulb near each of the 24. Its `gi18` stands 0.006 beside the large hole (0.884, 0.067) and its `gi1` 0.013 beside the front bulb under the right slingshot (0.693, 0.747); these two are placed where they were measured.

## Open holes

The openings of the first board that are neither inserts nor the drawing's other parts were listed one by one: 64. 52 are places of this register. The other 12 are named with their part in the register: the six lead holes of the bumper bulbs, three blind plugs, and three openings under the apron that are empty or behind the outhole's contacts on the wired machine. So no lamp hole is left over.
