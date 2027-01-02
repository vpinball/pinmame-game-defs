# What pictures of real Freddy machines show

Source: a playfield scan, pictures from Pinside and stills of a video, acquired on 2027-01-01 and retained under
`review-artifacts/gottlieb.freddy-a-nightmare-on-elm-street.1994/machine-photographs-2027-01-01/` with their sources in `README.md`, the readers'
pixel reads in `reads.json`, and a manifest (SHA-256 `90a7a8a1479c4c2c578c1778231276f9f3ae4d76b26f886f87019d73dda1699e`).

**Bare playfield, scanned** (`playfield-scan.tif`): a flat scan of a real board without parts, 6123 x 12386 pixels. It ends short of the apron, so the
outhole and the trough are not on it. Two readers marked its inserts, holes and slots, and the table's own playfield picture
(`playfield-picture.png`), without table data; `tools/freddy_register.py` measures them. Printed on it, among others: FREDDY'S CLAW over the four
letters' place between the front flippers, SHOOT THE BOILER ROOM on a brick wall at the right edge with two eyes above it, NIGHTMARE inserts in a column, KICK SAVE at the left
outlane. Four parallel slots between the front flippers let the claws through.

**Four playfields from above**: `board-1.jpg` (machine A, whole), `board-2.jpg` and `board-2-front.jpg` (machine B), `board-3.png` (machine C, the front left),
`machine-1.jpg` (machine D, complete). The C, L, A and W inserts are lettered in red on the board and read on A, B and C.

**The rear** (`machine-1-rear.jpg`, machine D; `machine-2.jpg`, machine E; `board-2-rear.jpg` and `board-2-head.jpg`, machine B; `head-removed.jpg`, machine G): a moulded head of Freddy left of
the middle, an amber dome on the left wall and a red one at the rear left, the boiler at the rear right, and the meter with ten lights before the rear wall. The head's
bracket carries two bayonet lamp sockets at its top rear edge. `boiler-lit.jpg` shows the boiler lit from inside, amber at its left and red at its right.

**Under the boiler** (`boiler-motor-1.jpg`, `boiler-motor-2.jpg`): a gear motor with a crank whose arm runs between two micro switches. The wood beside it
reads SW 95, SW 15, SW B0 and SW A5. `opto-board.jpg`: the board MA-1925 for the boiler's subway, with four optos.

**Undersides** (`underside-1.jpg`, machine E; `underside-2.jpg`, machine F): SW 23 at the outhole and SW 22 at the trough, SW 12 and SW 13 at the kicking
rubbers, and the claw: one coil (A-19300) whose plunger turns one shaft with four blades. The fuse list on machine F, torn at its top and partly hidden by the
harness; [...] marks what cannot be read:

| Fuse | Text |
| --- | --- |
| [...] | [...] AMP SLO-BLO [...] |
| [...] | [...] AMP SLO-BLO BOTTOM POP BUMPER |
| [...] | [...] AMP SLO-BLO LEFT KICKING RUBBER |
| [...] | [...] AMP SLO-BLO RIGHT KICKING RUBBER |
| [...] | [...]1/2 AMP SLO-BLO LEFT KICKING TARGET |
| [...] | [...]1/2 AMP SLO-BLO RIGHT KICKING TARGET |
| [...] | [...]1/2 AMP SLO-BLO BOTTOM LEFT FLIPPER |
| [...] | [...]1/2 AMP SLO-BLO GLOVE FLIPPER |
| [...] | 2-1/2 AMP SLO-BLO BOTTOM RIGHT FLIPPER |
| [...] | 2 AMP SLO-BLO TOP RIGHT FLIPPER |
| [...] | 1/2 AMP SLO-BLO BALL RELEASE, OUTHOLE |
| [...]6 | 1 AMP SLO-BLO 3 POSITION TARGET BANK RESET |
| [...]27 | 1/2 AMP SLO-BLO FREDDY'S JAW |
| F28 | 1/2 AMP SLO-BLO BOTTOM RIGHT BALL GATE |
| F29 | 1-1/2 AMP SLO-BLO TOP LEFT BALL GATE |
| F30 | 2 AMP SLO-BLO KICK SAVE |
| F31 | 2 AMP SLO-BLO CENTER CLAW KICKER |
| F32 | 2 AMP SLO-BLO SHOOTER LANE KICKER |
| F33 | 2 AMP SLO-BLO TOP LEFT UPK[...] / FREDDY[...] |
| F34 | 1 AMP SLO-BLO BOTT[...] |

**The manual's playfield parts page** (`drawing-page-67.jpg`, page 67; `drawing-rear.png`, a sharper copy of its rear half). Items whose place a recreation needs:

| Item | Part |
| --- | --- |
| 1, 2 | LED board assembly, two plastic shields |
| 3 | wireform ramp |
| 4, 47 | ball gate assembly at the rear, ball gate |
| 5, 6 | plastic domes, 1-1/4": 5 on the left wall, 6 at the rear left; both again on the boiler, 5 at its left and 6 at its right |
| 7, 8, 30 | upkickers |
| 9, 9A, 10 | moulded head, red lens (2), neck cover plate |
| 11 | moulded target shroud |
| 12, 13, 13A, 14 | vacuum-formed boiler, motor and micro switch, motor 24 RPM 20 V DC, sliding door |
| 15, 16 | kicking target with decal (2) |
| 18 | captive ball shield, with three balls drawn behind it |
| 19-23 | pop bumper |
| 24 | jaw mover plunger |
| 25-27 | target bank, drop targets |
| 29 | vacuum-formed house |
| 31, 32, 33, 34 | glove unit, top right flipper, bottom flippers |
| 35, 51 | ball gate at the lower right |
| 38, 39, 40 | kick save, ball stop (claw), ball shooter |
| 41, 42 | target and switch assembly, decal |
| 49, 50, 52 | ball scoop shroud, metal runway, ramp and bracket |

**Multiball on video** (`multiball-still.png`, `multiball-flasher-cycle.png`): in the two-ball multiball the flashers light one after the other, over and over.
The frames of nine turns, averaged by their time after the boiler's flash, show this order: boiler, red dome at the rear left, Freddy's head, silver insert left of the lower
bumper, amber dome on the left wall, both lower lanes, house. The ROM drives 22, 20, 21, 19, 18, 17 and 23 in this order (run multiball), which names each
flasher. The still shows the insert under the eyes at the right edge lit in red.
