# Star Gazer playfield positions from photographs

The retained table's playfield picture is a scan of a bare board, 3584 × 7433 pixels, drawn edge to edge. Its inserts, slots and holes are cut out, so their centres can be computed. A pixel divided by the image size is a table coordinate. Five photographs of three boards are fitted to the scan. Separate reading passes that had only the pictures, and no table or drawing data, read all points on them. The reads, controls and checks are in `tools/seeds/stern/star-gazer-1980-photo-register.json`, and `tools/playfield_register.py` evaluates them. No check may miss by more than 0.0125 normalized.

| Page | Picture | What it shows |
| --- | --- | --- |
| `board-scan` | `Playfield.webp` in the table | Every insert, slot, cut-out and drilled hole |
| `harness-front-underside` | `4372112_9cf4342f3770`, Mk1Mod0 | Front of a bare playfield from below, all sockets fitted, no wires |
| `harness-rear-underside` | `4372112_c17c496200f5`, Mk1Mod0 | Rear of the same underside |
| `original-rear-top` | `336931_92a7ca5aa4e6`, mnpinball | Rear of an original playfield from above, stripped, old bulbs still in the holes |
| `original-front-top` | `336931_c7620b9d1525`, mnpinball | Front of the same playfield |
| `sockets-underside` | `2350257_56bb2306b79f`, Redketchup | Whole underside of a rebuild with sockets, switches and wires |

## What the holes hold

The scan has 29 round holes of lamp-socket size that are not inserts. Twenty take illumination sockets, four the slingshot contacts, three the leaf switches of the spinners and two the flipper shafts.

- Each slingshot has two leaf contacts, one behind each end of its rubber, and a slot for the kicker arm between them. The rebuild shows both contacts of each side joined by orange wires. The table has one wall per slingshot.
- The scan draws the front socket hole of the right slingshot at (0.745, 0.788). The original playfield, the harness maker's board and the rebuild all have it further left. The position is therefore measured on the original playfield, at (0.734, 0.795). Its fit includes eight points of the printed artwork around the hole, which the scan has in the right place.
- Five stand-up targets have triangular openings with a socket on a bracket behind them. See [general illumination](general-illumination.md).
