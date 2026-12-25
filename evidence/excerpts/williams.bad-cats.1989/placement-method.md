# Bad Cats: how the positions were measured

The retained table lays one flat picture of the bare playfield over its whole playfield, so a pixel divided by the picture's size, 1974 by 4223, is a table coordinate. `tools/seeds/williams/bad-cats-1989-photo-register.json` holds the controls and readings, and `tools/bad_cats_spatial.py` evaluates them.

| Page | Picture | Used for |
| --- | --- | --- |
| `scan` | the table's playfield picture | holes, slots, windows and inserts |
| `bare3`, `bare2` | the bare original boards of machines III and II from below | the same holes on real boards |
| `under3a`, `under3` | machine III's wired underside, a replacement playfield with the factory's harness, sockets and switches | sockets, switches and boards |
| `under4b`, `under4` | machine IV's wired underside, the original playfield | the same on a second machine |

A position is measured on one page. Every other page that shows the part has to put it within 0.02 of the playfield's width and length, with the controls nearer than 0.02 left out of the fit. The two factory location drawings were read as well. Fitted to the playfield picture they put the wheel's inserts up to 0.04 from their places, so no position rests on them.

The rear panel stands upright at the playfield's rear edge. Its four corners fit one photograph of machine III from behind and one of machine IV from the front. The eight lamps come out at the same places along the panel within 0.01. Both fits rest on the corners alone, and some corners are partly hidden, so these positions stay observed.

The target banks stand on a raised frame below their slots. The undersides therefore show their opto boards up to 0.05 from the targets, and the eight target positions stay the table's.
