# Space Invaders playfield positions from photographs

The retained table's playfield picture shows the whole playfield, stretched over the table (1257 × 1904 units). A pixel of its 2048 × 3102 divided by that size is a table coordinate. Three photographs of two boards are fitted to it, each by one homography. The reads, controls and checks are in `tools/seeds/bally/space-invaders-1980-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `extracted/images/_SIplayfield.png` | Artwork, inserts, lane slots, target slots and holes | frame |  |  |
| first-board-top | `photos/ipdb-2252-image-8.jpg` | An unused bare board from above | 102 | 0.0033 | 0.0037 |
| second-board-underside | `photos/pinside-1033331-25.jpg` | The bare underside of a used board | 91 | 0.0064 | 0.0077 |
| second-board-top | `photos/pinside-1033331-21.jpg` | The same used board from above, with a new overlay | 66 | 0.0091 | 0.0102 |

The controls are inserts, slots, holes and the nail holes of the apron. The register holds 129 positions. Each is read on the table's picture and confirmed on the second board, and nearly all on the first board too, within 0.0125 normalized. The largest difference between two pictures is 0.0081, at `switch.8`. The fit that measures or checks a position leaves out the controls within 0.02 of it.

## Outside the controls

Ten positions lie outside the controls of every photograph that could enclose them. For each, photographs of two boards were fitted without the controls nearest to it, to a distance larger than its own, and the worst error of the left-out controls is given:

- `lamp.59`, (0.26, 0.93): The credit indicator's hole, in the bare wood under the apron at the left. The two boards differ by 0.0044 (first-board-top: 0.0156 beyond its controls, 2 controls held out over 0.0468, worst error 0.0014; second-board-underside: 0.0971 beyond its controls, 19 controls held out over 0.2701, worst error 0.0096).
- `switch.30`, (0.046, 0.62): The slot of the left outlane. The two boards differ by 0.0022 (first-board-top: 0.0468 beyond its controls, 14 controls held out over 0.1027, worst error 0.0034; second-board-underside: 0.0468 beyond its controls, 7 controls held out over 0.1014, worst error 0.0052).
- `switch.31`, (0.968, 0.497): The slot of the collect bonus lane at the right edge. The two boards differ by 0.0014 (first-board-top: 0.0157 beyond its controls, 4 controls held out over 0.047, worst error 0.0031; second-board-underside: 0.0508 beyond its controls, 6 controls held out over 0.1363, worst error 0.0087).
- `switch.8`, (0.474, 0.998): The outhole opening's rear edge. The two boards differ by 0.0103 (first-board-top: 0.0124 beyond its controls, 2 controls held out over 0.0323, worst error 0.0012; second-board-top: 0.0215 beyond its controls, 2 controls held out over 0.1882, worst error 0.0068).
- `gi.rear-left`, (0.225, 0.029): The bulb in the left rear corner. The two boards differ by 0.0032 (first-board-top: 0.0447 beyond its controls, 5 controls held out over 0.1059, worst error 0.0042; second-board-underside: 0.0447 beyond its controls, 5 controls held out over 0.1059, worst error 0.0093).
- `gi.rear-right`, (0.788, 0.028): The bulb in the right rear corner. The two boards differ by 0.0024 (first-board-top: 0.033 beyond its controls, 2 controls held out over 0.0781, worst error 0.0041; second-board-underside: 0.033 beyond its controls, 2 controls held out over 0.0781, worst error 0.0089).
- `gi.left-edge-1`, (0.044, 0.089): The rear bulb of the left edge. The two boards differ by 0.0047 (first-board-top: 0.0785 beyond its controls, 10 controls held out over 0.1597, worst error 0.0042; second-board-underside: 0.0785 beyond its controls, 11 controls held out over 0.1597, worst error 0.0075).
- `gi.right-edge`, (0.961, 0.153): The bulb at the right edge. The two boards differ by 0.0032 (first-board-top: 0.0244 beyond its controls, 2 controls held out over 0.1098, worst error 0.004; second-board-underside: 0.024 beyond its controls, 2 controls held out over 0.1098, worst error 0.0088).
- `gi.drop-target-plastic`, (0.04, 0.459): The bulb under the drop targets' plastic. The two boards differ by 0.0014 (first-board-top: 0.0052 beyond its controls, 2 controls held out over 0.0785, worst error 0.0029; second-board-underside: 0.0052 beyond its controls, 2 controls held out over 0.0785, worst error 0.0066).
- `gi.large-hole`, (0.93, 0.069): The bulb in the large hole at the right rear. The two boards differ by 0.0053 (first-board-top: 0.0496 beyond its controls, 2 controls held out over 0.1528, worst error 0.0038; second-board-underside: 0.0496 beyond its controls, 2 controls held out over 0.1454, worst error 0.0073).

## Lamps

The 55 insert places and the hole of the credit indicator (59) make 56 lamp places for 53 outputs: 20, 36 and 52 each light two inserts, one in the hoop's row and one in the multiplier column. A lamp is placed on the centre of its insert as measured on the picture. The table's light objects stand 0.005 to 0.009 beside the inserts, and are used only as a check of which insert is meant.

Two pairs of the table's lights are exchanged against the printed names:

- Lamps 24 and 26 are the two arrows at the single drop target. The manual's lamp lists call 24 the bonus increase and 26 the target increase, and the ROM's runs agree: with 24 lit the rollover 31 scored 50,000 more, with 26 lit the drop target 34 did. The front arrow (0.8, 0.475) points at the collect bonus lane, the rear one (0.757, 0.443) at the target's face. The retained script lights the rear one with 24.
- Lamps 28 and 44 are the special lamps at the two ends of the hoop. The manual calls 28 the right one and 44 the left one. On the wired undersides the socket of the right insert (0.544, 0.44) carries wire 61 (brown with a red trace), which is 28's, and that of the left insert (0.411, 0.441) wire 72 (orange with a blue trace), which is 44's. The retained script has them the other way round.

## Contacts

- Address 5 has nine places: the centres of the four passive bumpers at the rear, and the holes or slots of five leaf contacts: left wall (0.169, 0.288), right wall (0.776, 0.289), left (0.373, 0.358) and right of the hoop (0.577, 0.356), and the rebound behind the drop targets (0.083, 0.453).
- The hoop's two rollover buttons (32) are the star inserts (0.413, 0.384) and (0.54, 0.383).
- Each slingshot has a leaf contact toward either end of its rubber: left (0.207, 0.641) and (0.25, 0.682), right (0.738, 0.635) and (0.715, 0.682). The kicking arms work in the openings between them, (0.229, 0.666) and (0.729, 0.657).
- The targets 15 and 17 to 21 are placed on their slots, the drop targets on theirs. The three targets of the bank share one long slot; each stands in the middle of its third.
- The spinner's contact is worked by a wire through the hole (0.807, 0.319) beside the lane.
- The outhole opening reaches beyond the table's front edge. It is placed at the middle of its rear edge, (0.474, 0.998); its own centre would lie about 0.01 farther to the front.
- The panel tilt is not placed. Figure V prints 07 at the right front of the playfield. On the bare underside there are screw holes near there, but none could be tied to the tilt's bracket, and no fitted picture encloses them.

## Lighting sockets

The bare boards show where a socket can stand, and five pictures of two wired playfields show that one does. They were compared place by place, by the holes, contacts and lamps around each socket; they are not fitted, because their wiring hides most controls.

- 21 round holes belong to no lamp output and no contact, and have a socket of the lighting string below them.
- The bulb at the right wall stands in the slot of the 50-point contact, (0.782, 0.281). The bulbs of the slingshots stand in the outer ends of contact slots, (0.198, 0.646) and (0.725, 0.682).
- The large hole (0.93, 0.069) at the right rear has a socket on a bracket.
- A socket stands beside each of the hoop's star buttons and lights it. The bulbs are placed on the buttons.
- The seven bumper bulbs stand on the bumpers' centres.

The table has lights at 12 of the 21 holes, within the limit. Two more of its lights stand on the slingshots' contact holes, where no socket is, and one stands 0.014 beside its hole.

## Open holes

The openings of the second board's underside that are not inserts were listed one by one: 77. 62 are places of this register. The other 15 are named with their part in the register. So no lamp hole is left over.
