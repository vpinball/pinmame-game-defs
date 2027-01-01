# Six Million Dollar Man playfield positions from photographs

The retained table's playfield picture covers the whole table (952 × 1974 units). A pixel of it divided by its size is a table coordinate. Nine photographs are fitted to it, each by one homography: an unused board, a stripped one, a half stripped one, two pictures of one assembled playfield, and the undersides of four boards. The reads, controls and checks are in `tools/seeds/bally/six-million-dollar-man-1977-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `extracted/images/playfield.png` | Artwork, inserts, lane slots, target slots and cut-outs | frame |  |  |
| bare-board | `photos/2165-image-3.jpg` | An unused bare board from above | 142 | 0.0067 | 0.0072 |
| stripped-board | `photos/2165-image-28.jpg` | An original board from above without its parts | 146 | 0.0064 | 0.0068 |
| half-stripped-top | `photos/market_49202_396078fc3424.jpg` | The board of machine D from above, without its plastics | 126 | 0.0104 | 0.0112 |
| assembled-top | `photos/2165-image-A30.jpg` | The assembled playfield of machine E | 95 | 0.0054 | 0.0058 |
| assembled-rear | `photos/2165-image-A32.jpg` | The upper half of the playfield of machine E | 48 | 0.0026 | 0.0027 |
| wired-underside-a | `photos/forum_7313269_1_095241804055.jpg` | The wired underside of machine A | 48 | 0.0057 | 0.0065 |
| wired-underside-b | `photos/market_225128_ca9e340978f7.jpg` | The wired underside of machine B | 43 | 0.0079 | 0.0091 |
| wired-underside-c | `photos/forum_8339364_3b7542bf32cd.jpg` | The underside of a new board with the parts of machine C | 35 | 0.0067 | 0.0082 |
| wired-underside-d | `photos/market_49202_500eb7b990d1.jpg` | The wired underside of machine D, the board of the half stripped picture | 39 | 0.0083 | 0.0099 |

The register holds 122 positions. Each is read on one picture and confirmed on at least one of another board within 0.0125 normalized. The largest check offset is 0.0124, for the hole of lamp 59 on the wired underside B. The fit that measures or checks a position leaves out the controls within 0.02 of it. Many controls are printed details of the artwork that a program matched between the table's picture and the photographs; the others are inserts, lane slots and star buttons.

## Outside the controls

20 positions lie outside the controls of every photograph that shows them, most of them at the rear edge and at the drop targets. For each, photographs of two boards were fitted without the controls nearest to it, to a distance larger than its own, and the worst error of the left-out controls is given:

- `lamp.51`, (0.355, 0.068): The insert 3,000 of the saucer, at the left. The two boards differ by 0.0003 (half-stripped-top: 0.0054 beyond its controls, 2 controls held out over 0.0307, worst error 0.0022; assembled-rear: 0.0054 beyond its controls, 2 controls held out over 0.0274, worst error 0.0018).
- `gi.right-arch-plastic-upper`, (0.812, 0.152): The rear bulb under the plastic along the right arch. The two boards differ by 0.0018 (wired-underside-b: 0.006 beyond its controls, 2 controls held out over 0.133, worst error 0.0088; wired-underside-c: 0.0052 beyond its controls, 2 controls held out over 0.133, worst error 0.0082).
- `gi.right-arch-plastic-lower`, (0.883, 0.258): The front bulb under the same plastic. The two boards differ by 0.0034 (bare-board: 0.0314 beyond its controls, 4 controls held out over 0.1117, worst error 0.0061; half-stripped-top: 0.0323 beyond its controls, 2 controls held out over 0.1006, worst error 0.0032).
- `gi.rear-left-corner`, (0.193, 0.037): The bulb in the left rear corner. The two boards differ by 0.0059 (bare-board: 0.0916 beyond its controls, 26 controls held out over 0.1851, worst error 0.0094; stripped-board: 0.0942 beyond its controls, 29 controls held out over 0.1906, worst error 0.0062).
- `gi.left-arch`, (0.115, 0.073): The bulb at the left end of the rear arch. The two boards differ by 0.0053 (bare-board: 0.0922 beyond its controls, 26 controls held out over 0.1851, worst error 0.0094; stripped-board: 0.0955 beyond its controls, 30 controls held out over 0.1993, worst error 0.0063).
- `gi.rear-right-corner`, (0.818, 0.036): The bulb in the right rear corner. The two boards differ by 0.0031 (wired-underside-b: 0.0731 beyond its controls, 5 controls held out over 0.1736, worst error 0.0114; wired-underside-c: 0.0731 beyond its controls, 5 controls held out over 0.1721, worst error 0.0106).
- `gi.right-arch`, (0.898, 0.072): The large hole at the right end of the rear arch. The two boards differ by 0.0011 (bare-board: 0.1163 beyond its controls, 19 controls held out over 0.2336, worst error 0.0112; stripped-board: 0.117 beyond its controls, 20 controls held out over 0.2375, worst error 0.0102).
- `gi.top-button`, (0.75, 0.084): The bulb beside the top rollover button. The two boards differ by 0.0046 (wired-underside-b: 0.0464 beyond its controls, 7 controls held out over 0.133, worst error 0.0117; wired-underside-c: 0.0462 beyond its controls, 7 controls held out over 0.133, worst error 0.0083).
- `lamp.53-left`, (0.38, 0.879): The left socket beside the post. The two boards differ by 0.0019 (wired-underside-a: 0.0244 beyond its controls, 2 controls held out over 0.0728, worst error 0.0049; wired-underside-d: 0.0317 beyond its controls, 2 controls held out over 0.0965, worst error 0.0059).
- `lamp.53-right`, (0.53, 0.88): The right socket beside the post. The two boards differ by 0.0062 (wired-underside-a: 0.0244 beyond its controls, 2 controls held out over 0.0728, worst error 0.0026; wired-underside-d: 0.0326 beyond its controls, 2 controls held out over 0.0965, worst error 0.0059).
- `lamp.59`, (0.178, 0.897): The credit indicator's hole. The two boards differ by 0.0033 (bare-board: 0.0511 beyond its controls, 16 controls held out over 0.115, worst error 0.0048; stripped-board: 0.0511 beyond its controls, 18 controls held out over 0.1088, worst error 0.0039).
- `button.top`, (0.757, 0.077): The top rollover button. The two boards differ by 0.0019 (bare-board: 0.0553 beyond its controls, 21 controls held out over 0.1111, worst error 0.009; wired-underside-c: 0.0535 beyond its controls, 7 controls held out over 0.133, worst error 0.0083).
- `switch.5`, (0.8, 0.422): Drop target A. The two boards differ by 0.007 (half-stripped-top: 0 beyond its controls, largest leave-one-out error 0.0112; assembled-rear: 0.0064 beyond its controls, 2 controls held out over 0.0486, worst error 0.0017).
- `switch.4`, (0.804, 0.45): Drop target B. The two boards differ by 0.0077 (half-stripped-top: 0 beyond its controls, largest leave-one-out error 0.0112; assembled-rear: 0.0191 beyond its controls, 2 controls held out over 0.0486, worst error 0.0017).
- `switch.3`, (0.808, 0.477): Drop target C. The two boards differ by 0.0103 (half-stripped-top: 0 beyond its controls, largest leave-one-out error 0.0112; assembled-rear: 0.0329 beyond its controls, 6 controls held out over 0.0778, worst error 0.0021).
- `switch.2`, (0.812, 0.505): Drop target D. The two boards differ by 0.0089 (half-stripped-top: 0 beyond its controls, largest leave-one-out error 0.0112; assembled-rear: 0.0451 beyond its controls, 8 controls held out over 0.117, worst error 0.0027).
- `switch.1`, (0.816, 0.533): Drop target E. The two boards differ by 0.0118 (half-stripped-top: 0 beyond its controls, largest leave-one-out error 0.0112; assembled-rear: 0.0585 beyond its controls, 8 controls held out over 0.117, worst error 0.0027).
- `gate`, (0.892, 0.812): The free-ball gate's pivot. The two boards differ by 0.0025 (bare-board: 0 beyond its controls, largest leave-one-out error 0.0072; half-stripped-top: 0.0058 beyond its controls, 2 controls held out over 0.1006, worst error 0.0033).
- `outhole`, (0.467, 0.973): The outhole opening under the apron. The two boards differ by 0.0029 (bare-board: 0.0354 beyond its controls, 9 controls held out over 0.0712, worst error 0.0043; half-stripped-top: 0.0366 beyond its controls, 8 controls held out over 0.0734, worst error 0.0055).
- `switch.7`, (0.746, 0.844): The panel tilt's contacts on the underside. The two boards differ by 0.007 (wired-underside-b: 0.091 beyond its controls, 6 controls held out over 0.2365, worst error 0.0068; wired-underside-a: 0.0684 beyond its controls, 5 controls held out over 0.1586, worst error 0.0047).

## Lamps

- 49 inserts belong to 41 lamp outputs. The outputs 4, 20, 36, 52 and 5 each feed two: one at the left spinner's lane and one at the right one's. 10, 26 and 42 feed one insert above the saucer and one at the bonus lamps. A lamp is placed on the centre of its insert.
- Lamp 53, POST UP (2), has no insert of its own. Its two sockets stand on the underside left and right of the post's plate, (0.38, 0.879) and (0.53, 0.88), and shine through the red disc around the post, (0.458, 0.882).
- The credit indicator (59) stands in a hole of the bare wood under the apron and shines through a round lens in it, at (0.178, 0.897). The table's `Light59` lies 0.03 beside it.

## Contacts and coils

- Each slingshot has a leaf contact toward each end of its rubber: (0.212, 0.69) and (0.256, 0.737) at the left, (0.692, 0.695) and (0.648, 0.741) at the right. The kicking arm works in the opening between them, (0.232, 0.72) and (0.682, 0.72).
- The rebound contact of switch 26 stands behind the drop targets, in the notch of the bank's opening, (0.847, 0.498).
- The spinners' contacts sit at holes beside their lanes, (0.185, 0.326) and (0.735, 0.325).
- The drop targets were read at their feet in the opening of their bank. The reset coil is hidden under the bank; it is placed on the middle of the opening, (0.808, 0.485).
- The free-ball gate's pivot is at (0.892, 0.812), in its hole beside the shooter lane. Its coil and plate are on the underside there. The assembled picture shows the wire upright, without power.
- The outhole opening is at (0.467, 0.973). The panel tilt's contacts are on the underside at (0.746, 0.844); the table does not model them.

## Lighting sockets

- 27 holes of the panel carry a socket of the general illumination. They belong to no lamp output, and the wired undersides show a socket or its wires at the places that their harness leaves open. Eight of them have no light in the table: four along the rear arch, the right one of the left rear plastic, the rear one of the right rear plastic, and the rear ones of the left targets' and the drop targets' plastics.
- The socket at the right end of the rear arch stands in a large hole, (0.898, 0.072). Only machine D shows the bulb, about 0.016 right of the hole's centre, so the centre is used.
- Three bulbs lie under the wood beside the three star buttons: (0.383, 0.604), (0.551, 0.6) and (0.75, 0.084). The table sets its lights at the buttons instead.
- No bumper has a lamp output. Their bulbs are on the same string.

## Open holes

The openings of the unused board were listed one by one, without the screw holes and the small holes around each bumper: 62. 59 are places of this register. The others lie under the apron:

- (0.148, 0.981): The large round opening at the left front, under the apron; the undersides show no part in it.
- (0.247, 0.966): The slot beside the outhole kicker's coil, which lies on top of the board under the apron; the undersides show no part of the playfield in it but wires.
- (0.331, 0.972): The round hole left of the outhole; on the undersides the wires of the outhole contact lead to it.

So no lamp hole is left over.
