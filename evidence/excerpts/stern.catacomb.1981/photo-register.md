# Catacomb playfield positions from photographs

The retained table's playfield picture (`Playfield.webp`, 2967 x 6144 pixels) is a flat, rectangular picture of the whole board. A pixel divided by the image size is a table coordinate. It shows the inserts, the star-button opening, the slots of the targets and slingshots and the drilled holes under the plastics, so their centres were computed from the closed shapes.

Five photographs of four boards are fitted to it. The openings of the two bare boards were traced from the pictures without naming any; separate reading passes that each had only one photograph, and no table or drawing data, listed the lamp sockets of the wired undersides. The lists were then matched to the picture by position. The reads, controls and checks are in `tools/seeds/stern/catacomb-1981-photo-register.json`, and `tools/playfield_register.py` evaluates them. No check may miss by more than 0.0125 normalized. A read that its pass marked doubtful is never a control.

| Page | Picture | What it shows |
| --- | --- | --- |
| `board-picture` | `Playfield.webp`, from the retained table | Inserts, openings, slots and holes |
| `bare-underside` | Pinside picture 4410473, market ad 197669 | A new reproduction playfield from below, bare |
| `bare-top` | Pinside picture 5053891, robm | An original playfield from above, stripped and sanded |
| `wired-underside` | Pinside picture ad168655-1, Chicanelane | An original playfield from below, complete with wires and mechanisms |
| `second-wired-underside-front`, `-rear` | Pinside pictures 5090068 and 5090067, market ad 225563 | The underside of a second complete machine, in two parts |

## What the board shows

- The board has 54 inserts and one star-button opening. The lamp-driver table names 58 circuits: 54 playfield lamps, one of which (SHOOT AGAIN) has a continuation line for the back box, and four back-box legends. No insert is left over and no playfield row lacks one.
- Three socket reads of the wired undersides land more than the limit from their insert or hole and are left out of the register: the bases of two insert lamps and one illumination lamp stand off the board or lie far outside the controls. The seed names them.
- Each of the three slingshots has two leaf contacts, one behind each end of its rubber, and a slot for the kicker arm between them. The table has one wall per slingshot.
- The spinner's contact and the contact of the spinner-lane gate are leaf switches below the board. The blade of each ends at a hole beside its wire, on both wired undersides.
- The outhole reflex coil sits on the board under the apron. Its arm strikes through the out-hole opening, where the drained ball rests.
- The three runway contacts reach the balls through one long opening. The turnstyle wheel is at its right end, with the coil below the board.
- The slots of the four drop-target banks hold the targets the table models. The mean of each bank's targets lies on the slot.
- Two positions, the left outlane slot and the illumination hole at the far right rear, lie just outside the controls of the photographs. The two bare boards, one a reproduction and one an original, agree on both.
