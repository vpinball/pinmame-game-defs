# Viking playfield positions from photographs

The retained table draws its playfield picture on a model of the panel, `Primitive.playfield_mesh`. The 67 vertices of the panel's top face give the picture's place in the table: one homography maps all of them with a largest miss of 0.0004. The picture was resampled with it to 1428 × 2961 pixels, edge to edge, and brightened. A pixel divided by that size is a table coordinate. Three photographs of three boards are fitted to it. All points were read by a reader who had the pictures but not the table's object data. The pixel reads, controls and checks are in `tools/seeds/bally/viking-1979-photo-register.json`; `tools/playfield_register.py` evaluates them. No check may miss by more than 0.0125 normalized, and a photograph whose controls enclose the part confirms every position.

| Picture | What it shows | Controls |
| --- | --- | ---: |
| Table picture | Artwork, inserts, lane slots, cut-outs and most drilled holes; the table author's bulbs and posts cover some | frame |
| `image-3.jpg`, IPDB 14415, Philippe Thibault | A bare board from above, inserts in, with every hole and cut-out except the last strip at the front | 137 |
| `underside-9431903.jpg`, Pinside user Dakine747 | A complete wired underside, all but the last few millimetres at the rear | 65 |
| `assembled-5589734.jpg`, Viking club topic | A playfield from above without plastics and rubbers, with bumpers, targets and slingshot contacts | 74 |

The controls are inserts, lane slots, slot ends, cut-out corners, post holes and the screws of the right rail. Matched parts that missed by more than 0.0075 in a first fit were left out. The bare board's two rear corners are the exception: they are set on the table's rear corners, because the table has the size of the board, and miss by up to 0.0105. The left one is chamfered and is read where the extended edges cross. They enclose the four rear bulbs, which the table picture shows independently within 0.006.

## Lamps

The 55 inserts and the apron hole of public 59 make 56 lamp places. Each lamp is placed on the centre of its insert. The underside confirms 45 of the places; harness, brackets or the banks hide nine others. The lamps of public 10 and 58 are visible but stand 0.013 from the centre of their arrows, so they are not counted as checks. Public 26 has two lamps, one under the saucer's 3,000 insert and one under the center arrow. Public 59 stands in a hole in the bare wood under the apron, with a red-yellow wire (13).

## Contacts and kickers

- The outhole opening is a slanted cut-out around (0.465, 0.952), under the apron.
- The spinner's actuating wire passes through a hole at (0.508, 0.352), to the right of the lane.
- The three right targets stand in one slanted slot, in its rear, middle and front third. The slot's ends are read, and the middles of its thirds are derived from them; the assembled playfield shows the targets there.
- The right bank's cut-out has a side opening at (0.768, 0.365). The assembled playfield shows the rebound leaf in it. On the underside its two wires are white-green and yellow-red, 54 and 31: the pair the switch matrix prints for switch 33 alone.
- Each slingshot has a leaf contact behind each end of its rubber. The rear one stands in a round hole, the front one in the end of the lower cut-out. The kicking arm works in the upper cut-out between them.

## Holes that are not devices

The bare board has 38 large round holes. Twenty-two are general-illumination bulbs, one is lamp 59, one is the spinner wire, two are the rear slingshot contacts and two are the flipper pivots. Of the other ten, eight are the side holes of the four bumpers and two are openings under the apron.
