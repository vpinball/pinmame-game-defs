# Seawitch playfield positions from photographs

The retained table's playfield picture (`Playfield.png`, 1904 x 3948 pixels) is a flat, rectangular picture of the whole board. A pixel divided by the image size is a table coordinate. It shows the inserts, the two star-button openings, the slots of the targets and slingshots and the drilled holes under the plastics, so their centres were computed from the closed shapes.

Three photographs of two boards are fitted to it. Separate reading passes that each had only one photograph, and no table or drawing data, listed every hole, insert, slot and socket on them without naming any. The lists were matched to the picture by position. One more pass read the small screw holes along the board's rear and right edges, which serve as controls. The reads, controls and checks are in `tools/seeds/stern/seawitch-1980-photo-register.json`, and `tools/playfield_register.py` evaluates them. No check may miss by more than 0.0125 normalized. A read that its pass marked doubtful is never a control.

| Page | Picture | What it shows |
| --- | --- | --- |
| `board-picture` | `Playfield.png`, from the retained table | Inserts, openings, slots and holes |
| `original-top` | `2861663_803b7860e206`, seshpilot | An original playfield from above, bare |
| `stripped-underside` | `2859090_f061e4498ace`, seshpilot | The same playfield from below, bare |
| `wired-underside` | IPDB image 52422, Mike Halse | A second original playfield from below, complete with wires and mechanisms |

## What the board shows

- The board has 50 inserts, two triangular windows for DOUBLE LOOP VALUE and two star-button openings. The playfield sheet prints 52 lamp rows. They light the 50 inserts, both triangles (one row) and the top star button. No insert is left over.
- Each slingshot has two leaf contacts, one behind each end of its rubber, and a slot for the kicker arm between them. The table has one wall per slingshot.
- The contact of the spinning target is a long leaf switch below the board. Its blade ends at a hole left of the target.
- The opening for the out-hole kicker lies under the apron. `11387_84ecaf0901fd`, `11387_9b9627884759` and `11388_3ea9eb19a072` (SealClubber, super8man) show the kicker arm and the wire of the out-hole switch in it.
- The three slots of the drop-target banks hold the targets the table models. The mean of each bank's targets lies on the slot.
- Five positions lie outside the controls of the photographs. For each, the two photographs of different boards agree.
- One hole near the front right edge carries the yellow and black wires of the apron lights, and one slot there shows only a screw plate. Neither is a playfield slam switch.
