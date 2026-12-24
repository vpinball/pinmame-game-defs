# Quicksilver playfield positions from photographs

The retained table's playfield picture shows the surface of a bare board. It is baked onto the playfield mesh in two shapes, so it was first laid flat through the mesh's texture coordinates, at 2858 x 5929 pixels for the table's 952.941 x 1976.471 units. A pixel divided by the image size is then a table coordinate. The holes on it were computed. Most are cut-outs of the mesh. The kick-out hole is the centre of a dark opening. The five blind rear-corner holes, the flipper shaft holes and the front holes were fitted as circles to the brightness step at the rim.

Three photographs of three boards are fitted to it. Separate reading passes that each had only one picture, and no table or drawing data, read the points on them. The reads, controls and checks are in `tools/seeds/stern/quicksilver-1980-photo-register.json`, and `tools/playfield_register.py` evaluates them. No check may miss by more than 0.0125 normalized.

| Page | Picture | What it shows |
| --- | --- | --- |
| `board-render` | `board.png`, from the retained table | Every slot, cut-out and drilled hole |
| `original-top` | `4002454_0f18e887de86`, Skypilot | An original playfield from above, stripped |
| `kit-underside` | `6216209_6059c6819c94`, HoakyPoaky | A reproduction playfield from below, sockets fitted |
| `kruzman-underside` | `9427281_1a19e8932db5`, dmacy | Another reproduction playfield from below, sockets fitted |

The picture of the table and the original playfield agree within 0.005 at all 62 openings that both show. The table's artist drew from a real board.

## What the holes hold

The board has 37 round holes of lamp-socket or switch size that are not inserts. Twenty-one take general-illumination sockets, five the switched divider lamps, four the slingshot contacts, five the 10-point switches and two the leaf switches of the spinners.

- Each slingshot has two leaf contacts, one behind each end of its rubber, and a slot for the kicker arm between them. The table has one wall per slingshot.
- The inserts of the two spinner lamps are wedges. The table's light objects sit up to 0.011 from their centres.
- Four positions lie outside the controls of the photographs. For each, two photographs of different boards agree.
