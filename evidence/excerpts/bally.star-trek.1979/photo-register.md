# Star Trek playfield positions from photographs

The retained table's playfield picture covers the whole table (952 × 1977 units). A pixel of its 2048 × 4247 divided by that size is a table coordinate. Nine photographs are fitted to it, each by one homography: an unused board from both sides, a reproduction board, a bare board of a restorer, and boards of five original machines. The reads, controls and checks are in `tools/seeds/bally/star-trek-1979-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `extracted/images/playfield.png` | Artwork, inserts, lane slots, target slots, cut-outs and drilled holes | frame |  |  |
| bare-board-face | `photos/2355-image-33.jpg` | An unused bare board from above | 91 | 0.0052 | 0.0055 |
| bare-board-reverse | `photos/2355-image-34.jpg` | The underside of the same board, with every hole and slot | 95 | 0.0051 | 0.0053 |
| stripped-board | `photos/2355-image-30.jpg` | An original board from above without its parts | 96 | 0.0046 | 0.0048 |
| two-bare-boards | `photos/forum_8884332_b6dc737afb4d.jpg` | The left one of two bare boards from above | 59 | 0.005 | 0.0053 |
| bare-reproduction-board | `photos/market_187494_d8220ed9635c.jpg` | An unused reproduction board from above | 65 | 0.0036 | 0.004 |
| stripped-machine | `photos/forum_8741323_a3c425aff9e2.jpg` | The partly stripped top of machine C | 35 | 0.0045 | 0.0053 |
| assembled-top | `photos/stg-13.jpg` | The assembled playfield of machine D | 41 | 0.0042 | 0.0043 |
| wired-underside-a | `photos/forum_7654302_957bc07808a0.jpg` | The wired underside of machine A | 34 | 0.0042 | 0.0056 |
| wired-underside-b | `photos/forum_8568399_5.jpg` | The wired underside of machine B | 37 | 0.005 | 0.0056 |

The register holds 112 positions. Each is read on one picture and confirmed on at least one of another board within 0.0125 normalized. The largest check offset is 0.0121, between the right bulb at the rear rail and the table's light for it. The fit that measures or checks a position leaves out the controls within 0.02 of it.

## Outside the controls

11 positions lie outside the controls of every photograph that shows them. For each, photographs of two boards were fitted without the controls nearest to it, to a distance larger than its own, and the worst error of the left-out controls is given:

- `lamp.54`, (0.054, 0.323): The insert LANE 5,000 of the left middle outside lane. The two boards differ by 0.0046 (bare-board-reverse: 0.0112 beyond its controls, 4 controls held out over 0.0741, worst error 0.004; stripped-board: 0.0074 beyond its controls, 4 controls held out over 0.1303, worst error 0.0033).
- `lamp.59`, (0.168, 0.892): The credit indicator's hole, in the bare wood under the apron at the left. The two boards differ by 0.0022 (bare-board-face: 0.0447 beyond its controls, 2 controls held out over 0.0939, worst error 0.0053; stripped-board: 0.0447 beyond its controls, 8 controls held out over 0.1097, worst error 0.0039).
- `outhole`, (0.461, 0.967): The outhole opening under the apron. The two boards differ by 0.0039 (stripped-board: 0.0405 beyond its controls, 7 controls held out over 0.0823, worst error 0.0036; bare-board-face: 0.0441 beyond its controls, 6 controls held out over 0.1312, worst error 0.0054).
- `switch.5`, (0.94, 0.328): The slot of the collect lane in the shooter lane. The two boards differ by 0.0037 (bare-board-reverse: 0.0136 beyond its controls, 2 controls held out over 0.0803, worst error 0.0027; bare-reproduction-board: 0.0426 beyond its controls, 2 controls held out over 0.1533, worst error 0.0028).
- `switch.7`, (0.849, 0.818): The panel tilt's bracket, on the underside at the right front. The two boards differ by 0.0057 (wired-underside-a: 0.0774 beyond its controls, 8 controls held out over 0.2279, worst error 0.0081; wired-underside-b: 0.0747 beyond its controls, 6 controls held out over 0.188, worst error 0.0055).
- `gi.rear-left-corner`, (0.103, 0.069): The bulb in the left rear corner. The two boards differ by 0.0023 (bare-board-face: 0.0766 beyond its controls, 14 controls held out over 0.1628, worst error 0.0028; wired-underside-b: 0.0787 beyond its controls, 5 controls held out over 0.1936, worst error 0.0055).
- `gi.rear-left`, (0.185, 0.032): The left bulb at the rear rail. The two boards differ by 0.0026 (stripped-board: 0.0295 beyond its controls, 2 controls held out over 0.106, worst error 0.0035; bare-board-face: 0.0309 beyond its controls, 2 controls held out over 0.0741, worst error 0.0038).
- `gi.rear-right`, (0.818, 0.033): The right bulb at the rear rail. The two boards differ by 0.0018 (stripped-board: 0.0506 beyond its controls, 7 controls held out over 0.1066, worst error 0.0051; bare-board-face: 0.0523 beyond its controls, 9 controls held out over 0.1303, worst error 0.0055).
- `gi.right-arch`, (0.914, 0.07): The bulb in the large hole at the right end of the rear arch. The two boards differ by 0.0013 (stripped-board: 0.0754 beyond its controls, 11 controls held out over 0.1634, worst error 0.0053; wired-underside-a: 0.1568 beyond its controls, 11 controls held out over 0.3375, worst error 0.007).
- `gi.left-lower-plastic`, (0.052, 0.55): The bulb under the left lower plastic. The two boards differ by 0.0006 (bare-board-face: 0.0014 beyond its controls, 2 controls held out over 0.013, worst error 0.0017; bare-reproduction-board: 0.0016 beyond its controls, 2 controls held out over 0.0114, worst error 0.0035).
- `gi.lower-button`, (0.09, 0.162): The bulb beside the lower star button. The two boards differ by 0.0058 (wired-underside-a: 0 beyond its controls, largest leave-one-out error 0.0056; wired-underside-b: 0.001 beyond its controls, 2 controls held out over 0.0744, worst error 0.005).

## Lamps

- 49 inserts belong to 47 lamp outputs. Outputs 20 and 36 each feed two: 20 the insert SPECIAL beside the drop targets, (0.381, 0.475), and the insert 3X above the bonus lamps, (0.551, 0.634); 36 the insert 3X beside the targets, (0.317, 0.425), and the insert 2X above the bonus lamps, (0.35, 0.634). A lamp is placed on the centre of its insert. The table calls the insert SAME PLAYER SHOOTS AGAIN `l11`; it is lamp 43.
- The credit indicator (59) shines through a hole in the bare wood under the apron, at (0.168, 0.892). The table's `l59` stands beside it.

## Contacts

- Four 10-point contacts stand behind rubbers: behind the drop targets, (0.168, 0.455), at the rear and front end of the plastic right of the saucer, (0.756, 0.147) and (0.673, 0.199), and at the right side, (0.828, 0.573).
- Each slingshot has a leaf contact toward each end of its rubber: (0.207, 0.703) and (0.249, 0.748) at the left, (0.692, 0.705) and (0.65, 0.75) at the right. The kicking arm works in the opening between them, (0.221, 0.732) and (0.683, 0.73).
- The standup targets are placed on their slots. The table's wall `sw21` stands 0.016 from the slot of the top left target, (0.234, 0.178).
- The drop targets are placed where they stand in the opening of their bank on the stripped board. The reset coil is hidden under the bank; it is placed on the middle of the opening, (0.194, 0.458).
- The outhole opening is at (0.461, 0.967). The table's `Drain` stands at (0.5047, 0.9616), beside it.
- The panel tilt is placed on its bracket on the underside, (0.849, 0.818). The table does not model it.

## Lighting sockets

- Twenty round holes belong to no lamp output. Each has its bulb in the table, and the wired undersides show a socket at the places that their harness leaves open.
- One socket stands in the rear end of the top left target's slot, (0.228, 0.171), behind the target. The stripped board shows it empty from above; on both undersides the red and the cream wire of the general illumination run to it, and machine A shows its base. The table has its light `Light44` there.
- Two bulbs lie flat under the wood beside the two star buttons of the Hyper Space lane, (0.18, 0.097) and (0.09, 0.162), on the same red wire. The table's `Light1` and `Light2` stand in front of the buttons instead.
- The table's `Light22` in front of the center target and `Light9` at the lower right have no socket on either underside.

## Open holes

The openings of the unused board seen from below were listed one by one: 104. 102 are places of this register. The other two:

- The large round hole at the right end of the rear arch; the bulb of gi.right-arch hangs beside its centre.
- A round hole under the instruction card of the apron at the left; wired underside A shows no part in it.

So no lamp hole is left over.
