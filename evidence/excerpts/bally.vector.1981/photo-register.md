# Vector playfield positions from photographs

The retained table's playfield picture covers the whole table (952 × 1974 units). A pixel of its 1904 × 3948 divided by that size is a table coordinate. Seventeen photographs are fitted to it, each by one homography; the one of the whole bare underside is fitted twice, for its rear and for its front part. The reads, controls and checks are in `tools/seeds/bally/vector-1981-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `extracted/images/Playfield.png` | Artwork, inserts, slots and holes of the playfield | frame |  |  |
| new-board-underside-rear | `photographs/pinside-2849848-9eecfa75a4a8.jpg` | The underside of an unused board, fitted for its rear part | 37 | 0.0069 | 0.0077 |
| new-board-underside-front | `photographs/pinside-2849848-9eecfa75a4a8.jpg` | The same picture, fitted for its front part | 62 | 0.0054 | 0.0071 |
| new-board-top-rear | `photographs/pinside-2846455-c06dd326f32e.jpg` | The same board from above, rear half | 51 | 0.0077 | 0.0093 |
| new-board-top-front | `photographs/pinside-2846487-70bf6c3c8dba.jpg` | The same board from above, front half | 39 | 0.0072 | 0.0089 |
| new-board-whole-top | `photographs/pinside-2850099-e09cd3f5462d.jpg` | The same board from above, whole | 29 | 0.0041 | 0.0044 |
| new-board-hype-top | `photographs/pinside-2860887-6682ef4a252a.jpg` | The same board from above at the H-Y-P-E targets, partly assembled | 10 | 0.0032 | 0.0065 |
| new-board-wired-underside | `photographs/pinside-2860899-549234d8a308.jpg` | The underside of the same board with its harness and parts | 29 | 0.0045 | 0.0052 |
| assembled-new-board-top | `photographs/pinside-2854234-08bf2112f702.jpg` | The same board assembled, without its apron, from above | 35 | 0.0026 | 0.0035 |
| apron-off-b | `photographs/pinside-1603256-c249c8cecde5.jpg` | The front of machine B without its apron | 28 | 0.0027 | 0.0046 |
| trough-c | `photographs/pinside-3663766-f28472fb415f.jpg` | The ball trough of machine C | 31 | 0.0019 | 0.0025 |
| trough-d | `photographs/pinside-gallery-902cac3ec283.jpg` | The front of machine D without its apron | 22 | 0.0013 | 0.002 |
| rear-e | `photographs/pinside-gallery-db1c9281e8dc.jpg` | The rear of machine E without its plastics | 9 | 0.0024 | 0.0053 |
| rear-f | `photographs/pinside-8742938-9e133c0229d0.jpg` | The rear of machine F | 21 | 0.0037 | 0.0056 |
| right-side-h | `photographs/pinside-4334732-7e07b21531da.jpg` | The right side of machine H | 22 | 0.0044 | 0.0049 |
| original-underside-rear | `ipdb/image-13.jpg` | The wired underside of an original machine, G, rear | 15 | 0.0034 | 0.0042 |
| original-underside-upper | `ipdb/image-14.jpg` | The same underside, middle | 13 | 0.0082 | 0.0106 |
| original-underside-lower | `ipdb/image-30.jpg` | The same underside, front | 26 | 0.0077 | 0.0086 |
| lit-display | `photographs/pinside-6276339-8347a0677815.jpg` | The lit playfield display of machine I | 25 | 0.0042 | 0.006 |

"The same board" is one unused reproduction board, photographed bare and while it was assembled. Its holes and slots agree with those of the original machines: every check on one of them is within the limit.

The register holds 125 positions. Each is read on one picture and confirmed on at least one other picture or table object within 0.0125 normalized. The largest check offset is 0.0123. The fit that measures or checks a position leaves out the controls within 0.02 of it.

## Outside the controls

20 positions lie outside the controls of every photograph that could enclose them. For each, photographs of two boards were fitted without the controls nearest to it, to a distance larger than its own, and the worst error of the left-out controls is given:

- `gi.upper-left-corner`, (0.055, 0.029): The bulb in the left rear corner. The two boards differ by 0.0031 (new-board-underside-rear: 0.075 beyond its controls, 3 controls held out over 0.1749, worst error 0.0081; original-underside-rear: 0.075 beyond its controls, 4 controls held out over 0.2258, worst error 0.009).
- `gi.upper-right-corner`, (0.943, 0.038): The bulb in the right rear corner. The two boards differ by 0.0108 (new-board-underside-rear: 0.0565 beyond its controls, 9 controls held out over 0.1153, worst error 0.0113; original-underside-rear: 0.0944 beyond its controls, 2 controls held out over 0.2608, worst error 0.0121).
- `lamp.113-rear`, (0.471, 0.025): The rear sign number 5. The two boards differ by 0.0031 (new-board-underside-rear: 0.0122 beyond its controls, 7 controls held out over 0.0275, worst error 0.0044; rear-f: 0.0113 beyond its controls, 2 controls held out over 0.0572, worst error 0.0047).
- `lamp.59`, (0.158, 0.898): The credit indicator's hole, under the apron. The two boards differ by 0.0018 (assembled-new-board-top: 0.0399 beyond its controls, 2 controls held out over 0.1749, worst error 0.0036; apron-off-b: 0.0693 beyond its controls, 6 controls held out over 0.146, worst error 0.0029).
- `lamp.65-rear`, (0.182, 0.059): The rear sign number 2. The two boards differ by 0.0014 (new-board-underside-rear: 0.0055 beyond its controls, 2 controls held out over 0.1174, worst error 0.0067; original-underside-rear: 0.0177 beyond its controls, 2 controls held out over 0.0806, worst error 0.0042).
- `lamp.67-rear`, (0.108, 0.082): The rear sign number 1. The two boards differ by 0.0016 (new-board-underside-rear: 0.0777 beyond its controls, 4 controls held out over 0.2032, worst error 0.0079; original-underside-rear: 0.0768 beyond its controls, 4 controls held out over 0.1735, worst error 0.0092).
- `lamp.81-rear`, (0.278, 0.042): The rear sign number 3. The two boards differ by 0.0011 (new-board-underside-rear: 0.0047 beyond its controls, 2 controls held out over 0.0116, worst error 0.003; rear-f: 0.0049 beyond its controls, 2 controls held out over 0.1909, worst error 0.0105).
- `lamp.83-front`, (0.867, 0.952): The front hole of the two plunger bulbs. The two boards differ by 0.0077 (new-board-top-front: 0.115 beyond its controls, 16 controls held out over 0.2343, worst error 0.0107; apron-off-b: 0.1721 beyond its controls, 15 controls held out over 0.361, worst error 0.0068).
- `lamp.83-rear`, (0.867, 0.931): The rear hole of the two plunger bulbs. The two boards differ by 0.0068 (assembled-new-board-top: 0.1306 beyond its controls, 21 controls held out over 0.2642, worst error 0.0063; apron-off-b: 0.1557 beyond its controls, 15 controls held out over 0.361, worst error 0.0068).
- `lamp.97-rear`, (0.383, 0.03): The rear sign number 4. The two boards differ by 0.0019 (new-board-underside-rear: 0.0049 beyond its controls, 2 controls held out over 0.0233, worst error 0.0047; rear-f: 0.003 beyond its controls, 2 controls held out over 0.0239, worst error 0.0066).
- `switch.1-left`, (0.439, 0.94): The outer trough contact left of the outhole. The two boards differ by 0.009 (apron-off-b: 0.035 beyond its controls, 11 controls held out over 0.0774, worst error 0.0027; assembled-new-board-top: 0.035 beyond its controls, 17 controls held out over 0.0715, worst error 0.0032).
- `switch.1-right`, (0.615, 0.954): The trough contact right of the outhole. The two boards differ by 0.0055 (new-board-top-front: 0.0547 beyond its controls, 7 controls held out over 0.1405, worst error 0.0087; apron-off-b: 0.0683 beyond its controls, 20 controls held out over 0.1372, worst error 0.0102).
- `switch.12`, (0.95, 0.771): The shooter lane slot. The two boards differ by 0.0038 (new-board-underside-front: 0.1259 beyond its controls, 16 controls held out over 0.2922, worst error 0.0069; right-side-h: 0.1138 beyond its controls, 12 controls held out over 0.2663, worst error 0.0086).
- `switch.15`, (0.886, 0.861): The front screw of the panel tilt's bracket, on the underside at the right front. The two boards differ by 0.012 (new-board-underside-front: 0.0724 beyond its controls, 10 controls held out over 0.1704, worst error 0.0034; original-underside-lower: 0.1279 beyond its controls, 9 controls held out over 0.4721, worst error 0.0104).
- `switch.2`, (0.503, 0.96): The first trough contact left of the outhole. The two boards differ by 0.0093 (apron-off-b: 0.0532 beyond its controls, 18 controls held out over 0.1134, worst error 0.0034; assembled-new-board-top: 0.0531 beyond its controls, 18 controls held out over 0.1749, worst error 0.0045).
- `switch.21`, (0.64, 0.408): The E target. The two boards differ by 0.0044 (new-board-hype-top: 0.0185 beyond its controls, 2 controls held out over 0.0551, worst error 0.0028; original-underside-upper: 0 beyond its controls, largest leave-one-out error 0.0106).
- `switch.22`, (0.592, 0.392): The P target. The two boards differ by 0.0016 (new-board-hype-top: 0.0199 beyond its controls, 2 controls held out over 0.0551, worst error 0.0028; original-underside-upper: 0 beyond its controls, largest leave-one-out error 0.0106).
- `switch.23`, (0.542, 0.377): The Y target. The two boards differ by 0.0025 (new-board-hype-top: 0.0205 beyond its controls, 2 controls held out over 0.0551, worst error 0.0028; original-underside-upper: 0 beyond its controls, largest leave-one-out error 0.0106).
- `switch.24`, (0.488, 0.36): The H target. The two boards differ by 0.0075 (new-board-hype-top: 0.0221 beyond its controls, 2 controls held out over 0.0551, worst error 0.0028; original-underside-upper: 0.02 beyond its controls, 2 controls held out over 0.0502, worst error 0.0097).
- `switch.3`, (0.55, 0.975): The outhole. The two boards differ by 0.0017 (assembled-new-board-top: 0.0723 beyond its controls, 16 controls held out over 0.1834, worst error 0.0062; apron-off-b: 0.0727 beyond its controls, 21 controls held out over 0.1507, worst error 0.0062).

## Lamps

A lamp is placed on the centre of its insert. Lamp outputs with two bulbs have two places: 65, 81, 97 and 113 light an arrow and the numbered sign at the rear wall behind it, whose bulbs stand in holes along the rear edge; 67 lights the insert at the gate of the left ramp and the first of these signs; 98 and 114 light an arrow and the insert in the lane behind it; 83 has two bulbs beside the plunger. The table's `l59` stands 0.0128 and its `l83` 0.041 beside the holes.

## Contacts

- The trough contacts 1 and 2 are leaf switches whose blades stand in the path under the apron. The apron-less pictures of three machines and of the board show them. Contact 1 has a second leaf right of the outhole.
- Each slingshot has a leaf contact toward either end of its rubber; the kicking arm works in the opening between them.
- The gate 14 works a contact through a hole in the panel at the entry of the left ramp. The table's gate object is 0.094 away, along the ramp.
- The H-Y-P-E targets stand on the raised middle of the panel; they are read on the board and on machine G's underside.
- The X-Y-Z targets are read on two machines from above, since the bank hides its slot.
- The panel tilt hangs on two screws on the underside at the right front; the front one is the placement. Its long weighted blade reaches toward the rear. The table does not model it.

## Coils

The reset coils are placed on the middle slot of their bank, the saucer coils on their saucer, the slingshot coils on the openings of their kicking arms.

## Lighting sockets

Fourteen sockets of the wired undersides hang on the two lighting strings: the lower panel's seven on red and white wires, the top panel's seven on orange and black-yellow ones. They are the register's `gi` positions.

## Open holes

The openings of the unused board that are neither inserts nor lane slots were listed one by one: 126. 105 are places of this register. The other 21 are named with their part: slot of the X-Y-Z drop targets; screw holes behind the H-Y-P-E targets; slot of the H-Y-P-E targets; blind bore that does not reach the top of the board; opening of the playfield display; screw hole; screw hole; slot of the rear contact of the left slingshot; screw hole; screw hole; screw hole; screw hole; screw hole; screw hole; screw hole; screw hole; screw hole; round hole at the front left that passes wires; screw hole; opening of the outhole kicker; round hole at the front right that passes the wires of the two bulbs beside the plunger. So no lamp hole is left over.
