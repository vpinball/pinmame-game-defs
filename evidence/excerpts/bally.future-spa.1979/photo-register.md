# Future Spa playfield positions from photographs

The retained table's playfield picture is a scan of a real playfield, stretched over the whole table (1257 × 1974 units). A pixel of its 2048 × 3210 divided by that size is a table coordinate. Seven photographs of five other boards are fitted to it, each by one homography. The reads, controls and checks are in `tools/seeds/bally/future-spa-1979-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `extracted/images/pf.png` | Artwork, inserts, lane slots, target slots, cut-outs and drilled holes | frame |  |  |
| new-board-underside | `photos/ipdb-974-image-21.jpg` | The underside of an unused bare board, with all inserts, holes and slots | 93 | 0.0033 | 0.0036 |
| new-board-top | `photos/ipdb-974-image-20.jpg` | The same board from above | 97 | 0.005 | 0.0054 |
| original-board-underside | `photos/post-8507588-pinside_forum_8507588_e44c865e91c6.jpg` | The underside of an original board stripped for restoration | 76 | 0.0035 | 0.0039 |
| original-board-top | `photos/post-8507588-pinside_forum_8507588_14cb24464dfb.jpg` | The same board from above | 77 | 0.004 | 0.0042 |
| wired-underside-a | `photos/post-7233967-pinside_forum_7233967_7724f622884c.jpg` | The wired underside of machine A | 16 | 0.0027 | 0.0049 |
| wired-underside-b | `photos/post-4368054-pinside_forum_4368054_de0babc535c5.jpg` | The wired underside of machine B | 20 | 0.0048 | 0.0058 |
| stripped-top | `photos/post-5288834-pinside_forum_5288834_67887c44fd51.jpg` | The stripped top of machine C | 9 | 0.0016 | 0.0043 |

The register holds 120 positions. Each is read on one picture and confirmed on at least one of another board within 0.0125 normalized. The largest check offset is 0.0056. The fit that measures or checks a position leaves out the controls within 0.02 of it.

## Outside the controls

Five positions lie outside the controls of every photograph that shows them. For each, photographs of two boards were fitted without the controls nearest to it, to a distance larger than its own, and the worst error of the left-out controls is given:

- `lamp.59`, (0.251, 0.875): The credit indicator's hole, in the bare wood under the apron at the left. The two boards differ by 0.0038 (new-board-top: 0.0194 beyond its controls, 2 controls held out over 0.1095, worst error 0.0036; original-board-top: 0.0671 beyond its controls, 11 controls held out over 0.1472, worst error 0.0047).
- `switch.8`, (0.47, 0.953): The outhole opening under the apron. The two boards differ by 0.0028 (new-board-top: 0.0222 beyond its controls, 2 controls held out over 0.0771, worst error 0.0036; original-board-top: 0.0251 beyond its controls, 2 controls held out over 0.0771, worst error 0.0041).
- `switch.7`, (0.781, 0.839): The panel tilt's bracket, on the underside at the right front. The two boards differ by 0.0012 (new-board-underside: 0.07 beyond its controls, 8 controls held out over 0.1667, worst error 0.0021; wired-underside-a: 0.0843 beyond its controls, 2 controls held out over 0.2036, worst error 0.005).
- `gi.large-hole`, (0.915, 0.078): The bulb in the large hole beside the right end of the rear arch. The two boards differ by 0.005 (wired-underside-a: 0.0443 beyond its controls, 2 controls held out over 0.315, worst error 0.0096; wired-underside-b: 0.0443 beyond its controls, 2 controls held out over 0.315, worst error 0.0124).
- `gi.rear-arch-3`, (0.723, 0.024): The third bulb of the rear arch. The two boards differ by 0.0004 (new-board-underside: 0.0284 beyond its controls, 3 controls held out over 0.0655, worst error 0.0035; original-board-underside: 0.0318 beyond its controls, 3 controls held out over 0.0684, worst error 0.0025).

## Lamps

The 50 inserts and the hole of the credit indicator (59) make 51 lamp places. A lamp is placed on the centre of its insert. The table's `l59` stands at (0.2233, 0.884), off the hole. Lamp 56 is the bulb in the bottom left thumper bumper.

## Contacts

- The spinner contacts are worked by a wire through a hole beside each lane, at (0.185, 0.432) and (0.82, 0.435). The table's spinner objects hang over the lanes.
- The four 30-point rebound contacts stand behind the rubbers right of the top center bumper, (0.68, 0.379), at the right side, (0.889, 0.513) and (0.903, 0.671), and opposite the slingshot, (0.628, 0.736). The wired undersides show a leaf switch at each. The matrix sheet prints a count of three, the identification table four.
- The slingshot has a leaf contact toward each end of its rubber, (0.267, 0.687) and (0.3, 0.732). The kicking arm works in the opening between them, (0.281, 0.718).
- The two standup targets are placed on their slots, (0.184, 0.268) behind the drop targets and (0.51, 0.453) in the center.
- The outhole opening is at (0.47, 0.953). The outhole coil lies on top of the board under the apron, to the left of it, with its leads through a slot. The table's `Drain` stands at (0.4668, 0.9815), in front of the opening.
- The panel tilt is placed between the two screw holes of its bracket on the underside, (0.781, 0.839). The table does not model it.

## Coils

- The gate's pivot stands in the hole (0.117, 0.733), at the lower end of the divider between the left outlane and the gate lane.
- The kickback's plunger works in the slot (0.04, 0.714) below the rollover of its lane.
- The reset coil of the drop targets is hidden below the bank. It is placed on the middle of the bank's four slots, the red panel between the second and the third target, (0.233, 0.358).

## Lighting sockets

Thirty round holes belong to no lamp output. The wired underside of machine B shows a socket at each of them; on that of machine A the harness hides the two at the drop target lane and the two under the slingshot. Twenty-nine have their bulb in the table; the thirtieth, in the large hole (0.915, 0.078), has none.

## Open holes

The openings of the unused board that are neither inserts, lane slots nor target slots were listed one by one: 57. 53 are places of this register. The other 4 are named with their part in the register. So no lamp hole is left over.

The screw holes of the rear rail differ by up to 0.013 between the boards; only the four that agree within the limit serve as controls.
