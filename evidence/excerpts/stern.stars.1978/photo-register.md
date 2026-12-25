# Stars playfield positions from photographs

The picture on the playfield of the retained bord 1.0.2 table shows the surface of a bare board. It was laid flat through the texture coordinates of the table's playfield mesh, at 2858 x 5929 pixels for the table's 952.941 x 1976.471 units. A pixel divided by the image size is then a table coordinate. The drilled holes, slots and openings are read on it. The inserts are read on the photographs only and are checked against the table's light objects.

Five photographs of at least three boards are fitted to it: two show one unused playfield, and the stripped playfield and the second wired one come from the same restoration. The openings of the bare boards were traced from the pictures without naming any, and those the tracing merged or missed were read on enlarged crops. Separate reading passes that each had only one photograph, and no table or drawing data, listed the sockets of the two wired undersides. The lists were then matched by position. The reads, controls and checks are in `tools/seeds/stern/stars-1978-photo-register.json`, and `tools/playfield_register.py` evaluates them. No check may miss by more than 0.0125 normalized. A read that its pass marked doubtful is not used.

| Page | Picture | What it shows |
| --- | --- | --- |
| `board-picture` | `board.png`, from the retained bord 1.0.2 table | Holes, slots and openings |
| `nos-top` | Pinside picture 2669953, chooch | An unused factory playfield from above |
| `nos-underside` | Pinside picture 2669957, chooch | The same playfield from below |
| `grey-underside` | Pinside picture 2168015, WeatherbyMAG | A stripped original playfield, painted grey, from below |
| `wired-underside` | Pinside picture 2657751, PSUTownie | An original playfield from below, complete with wires and mechanisms |
| `second-wired-underside` | Pinside picture 2208493, WeatherbyMAG | A restored playfield from below, complete |

## What the board shows

- It has 40 inserts and two star rollover buttons. The 34 playfield circuits of the lamp driver account for all of them ([lamp harness](lamp-harness.md)).
- Eighteen drilled holes take bulbs of the general illumination. The older of the retained tables has bulbs at two more places, GI_33 and GI_35, where no board has a hole.
- Seven holes under the rubbers take the leaves of the 10-point switches, and each slingshot has two such holes, one behind each end of its rubber, with the slot of the kicker arm between them. The tables have one wall per slingshot.
- The contact of each spinner is a long leaf switch below the board. It ends at a hole beside the spinner.
- The playfield's slam switch hangs from a bracket near the left flipper. The position is that of the bracket; the weighted leaves differ from machine to machine by up to 0.022.
- The slots of the two drop-target banks hold the targets of the table. The mean of each bank's targets lies on the slot.
- Three socket reads of the first wired underside land more than the limit from their hole and are left out: the bases stand off the board. The seed names them.
- Four illumination holes lie outside the controls of the photographs, at the left and right edges. The unused playfield and the stripped one agree on each.
