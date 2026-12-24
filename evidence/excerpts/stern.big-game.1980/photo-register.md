# Big Game playfield positions from photographs

The retained table's playfield picture (`pf.png`, 2176 x 4210 pixels) is a redrawn picture of the whole board, flat and rectangular. A pixel divided by the image size is a table coordinate. It shows the inserts, the star roll-over buttons and the drilled holes under the plastics with a clean rim, so their centres were computed from the closed shapes. Corners of the artwork are crossings of two fitted edges.

Four photographs of three boards are fitted to it. Separate reading passes that each had only one photograph, and no table or drawing data, read the points on them. The reads, controls and checks are in `tools/seeds/stern/big-game-1980-photo-register.json`, and `tools/playfield_register.py` evaluates them. No check may miss by more than 0.0125 normalized. A read that its pass marked doubtful is never a control.

| Page | Picture | What it shows |
| --- | --- | --- |
| `board-picture` | `pf.png`, from the retained table | Inserts, buttons and holes under the plastics |
| `original-top` | `9061224_0ce6836d0256`, MJG | A clean original playfield from above, bare |
| `worn-top` | `9056728_2_e76b4acbb069`, cottonm4 | A second, worn original playfield from above, bare |
| `first-underside` | `4363315_9093a3d8cdda`, cottonm4 | A third original playfield from below, wires and mechanisms off, lamp sockets on |
| `second-underside` | `4363315_898638c9dac4`, cottonm4 | The same third playfield from below, some leftover sockets removed |

## What the board shows

- The board has 62 inserts. The two lamp lists print 52 playfield rows. The seven letters, the X and Z circles and the 5,000 stand-up lamp light two inserts each, so the rows account for all 62.
- Between the undersides and the top photographs, 37 drilled holes of lamp-socket or switch size are not inserts. Twenty-four take general-illumination sockets, four the slingshot contacts, two the spinner contacts and four the flipper shafts. Two lie under the apron. One in the rear left corner is empty on the wired board (`4363580_5d8fa9324840`).
- Each slingshot has two leaf contacts, one behind each end of its rubber, wired in parallel (`4363523_0bb267b9fc52`), and a slot for the kicker arm between them. The table has one wall per slingshot.
- The contacts of the two spinning targets are long leaf switches below the board (`4363580_5d8fa9324840`). Their blades end at two holes in the left loop. The targets turn on a wire above the board, up to 0.05 to the left of those holes.
- Two socket barrels lie flat beside each star roll-over button. Each socket is placed at the middle of its barrel.
- The insert beside the eject pocket prints `35,000 WHEN LIT` (`9061224_0ce6836d0256`, `438763_5fd9e23a2068`). The table's picture prints `15.000`.
- Five positions lie outside the controls of the photographs. For each, two photographs of different boards agree.
