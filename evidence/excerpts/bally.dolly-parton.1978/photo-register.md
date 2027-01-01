# Dolly Parton playfield positions from photographs

The retained table's playfield picture is a scan of a real playfield, stretched over the whole table (952 × 1974 units). A pixel of its 1589 × 3295 divided by that size is a table coordinate. Six photographs of five boards are fitted to it, each by one homography. The reads, controls and checks are in `tools/seeds/bally/dolly-parton-1978-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `extracted/images/PF.jpg` | Artwork, inserts, lane slots, target slots and holes. The wood at the front is painted over | frame |  |  |
| new-board-underside | `photos/pinside-market-44107-68.jpg` | The underside of an unused bare board, with all inserts, holes and slots | 57 | 0.0071 | 0.0079 |
| new-board-top | `photos/pinside-market-44107-81.jpg` | The same board from above | 62 | 0.0076 | 0.0085 |
| second-board-top | `photos/pinside-market-55768-62.jpg` | A second unused board from above | 37 | 0.004 | 0.0045 |
| third-board-top | `photos/pinside-1626118-97.jpg` | A third unused board from above | 41 | 0.0044 | 0.0046 |
| wired-underside-a | `photos/pinside-market-175221-39.jpg` | The wired underside of machine A | 25 | 0.0044 | 0.0107 |
| wired-underside-b | `photos/pinside-market-148595-2.jpg` | The wired underside of machine B | 24 | 0.0057 | 0.0068 |

The register holds 100 positions. Each is read on one picture and confirmed on at least one of another board within 0.0125 normalized. The largest check offset is 0.0103. The fit that measures or checks a position leaves out the controls within 0.02 of it.

## Outside the controls

Five positions lie outside the controls of every photograph that could enclose them. For each, photographs of two boards were fitted without the controls nearest to it, to a distance larger than its own, and the worst error of the left-out controls is given:

- `gi.rear-left`, (0.071, 0.069): The bulb in the left rear corner. The two boards differ by 0.0036 (new-board-top: 0.0235 beyond its controls, 2 controls held out over 0.0624, worst error 0.0034; third-board-top: 0.0743 beyond its controls, 3 controls held out over 0.3035, worst error 0.0025).
- `gi.rear-arch-left`, (0.181, 0.032): The bulb at the left end of the rear arch. The two boards differ by 0.0028 (new-board-top: 0.0074 beyond its controls, 2 controls held out over 0.0562, worst error 0.0047; third-board-top: 0.0516 beyond its controls, 3 controls held out over 0.2073, worst error 0.0041).
- `switch.7`, (0.149, 0.818): The panel tilt's bracket, on the underside at the left front. The two boards differ by 0.0102 (new-board-underside: 0 beyond its controls, largest leave-one-out error 0.0079; wired-underside-a: 0.0197 beyond its controls, 2 controls held out over 0.3184, worst error 0.0116).
- `lamp.59`, (0.168, 0.887): The credit indicator's hole, in the bare wood under the apron at the left. The two boards differ by 0.0007 (new-board-top: 0.0179 beyond its controls, 6 controls held out over 0.2011, worst error 0.0029; second-board-top: 0.0179 beyond its controls, 6 controls held out over 0.1945, worst error 0.003).
- `switch.8`, (0.463, 0.965): The outhole opening under the apron. The two boards differ by 0.0015 (new-board-top: 0.0302 beyond its controls, 5 controls held out over 0.0623, worst error 0.0027; third-board-top: 0.042 beyond its controls, 3 controls held out over 0.1181, worst error 0.004).

## Lamps

The 39 inserts and the hole of the credit indicator (59) make 40 lamp places. A lamp is placed on the centre of its insert. The table's `l59` stands at (0.1541, 0.8882), off the hole. Its `l11` stands on the insert between the flippers, which is lamp 43.

## Contacts

- The five 30-point rebound contacts are placed on the slots their leaves come up through: at the rear, right of the saucer, (0.638, 0.104); at the left rubber of the drop target lane, (0.582, 0.32); behind the long rubber of the left side, (0.064, 0.33) and (0.101, 0.442); below the white target, (0.085, 0.566). The wired undersides show a leaf switch at four of them. At the drop target lane the bank's bracket hides it from below; the picture `photos/pinside-5679004-22.jpg` shows its leaf from above.
- Each slingshot has a leaf contact toward either end of its rubber: left (0.214, 0.7) and (0.253, 0.746), right (0.689, 0.698) and (0.648, 0.744). The kicking arms work in the openings between them, (0.22, 0.733) and (0.698, 0.72).
- The five DOLLY targets, the target behind the drop targets (0.725, 0.211) and the white target (0.075, 0.495) are placed on their slots. The table has walls there and no object at the slot.
- The spinner's contact is worked by a wire through the hole (0.753, 0.377) beside the lane. The table's spinner object hangs over the lane.
- The outhole opening is at (0.463, 0.965).
- The panel tilt is placed between the two screw holes of its bracket on the underside, (0.149, 0.818). The table does not model it.

## Coils

The reset coil of the drop targets stands under the bank. Both wired undersides show its plunger end, (0.586, 0.397).

## Lighting sockets

Twenty-three round holes belong to no lamp output and no contact. Both wired undersides show a socket at each of them. The table has a bulb at seventeen of them, each within 0.003 of the measured place. Its `gi16` stands 0.018 beside the large hole (0.878, 0.073), and it has none at the other five: three behind the long rubber of the left side, one at its front end, and the left one under the plastic at the rear of the drop target lane.

## Open holes

The openings of the unused board that are neither inserts, lane slots nor target slots were listed one by one: 62. 58 are places of this register. The other 4 are named with their part in the register. So no lamp hole is left over.

Two sockets that sit off the centre of their insert, those of lamp 38 on machine A and of lamp 18 on machine B, are not used as controls.
