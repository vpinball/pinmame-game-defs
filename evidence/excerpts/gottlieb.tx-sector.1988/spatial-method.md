# Placement method

Frame: the playfield picture `images/TXplayfieldNEW.png` (4230 x 8709 pixels) of the retained SG1bsoN table, which draws it edge to edge on its bounds of 952 x 1974. A pixel divided by the picture's size is a coordinate.

Register: `tools/seeds/gottlieb/tx-sector-1988-photo-register.json`. Six photographs of different boards and the playboard drawing of manual PDF page 54 (folio 48) are fitted to the frame by a homography each, through 35 to 65 parts that both show. A position is measured on one of them, or taken from the table object that the fits confirm, and has to agree with the others within 0.0125. The front half of the board from below has a second fit of its own.

| Page | Picture |
| --- | --- |
| `bare-top-a` | Pinside image 2540964: a stripped board from above |
| `bare-top-b` | Pinside image 1398190: another stripped board from above |
| `bare-top-c` | Pinside image 2376349: the rear of an unused board from above |
| `bare-underside-d` | Pinside image 535417: a stripped board from below |
| `drawing` | manual PDF page 54, folio 48: playboard drawing with lamps, switches and solenoids |
| `playfield-picture` | the retained table's playfield picture TXplayfieldNEW.png |
| `targets-down-f` | Pinside image 970351: the rear of a machine from above, ramps off, drop targets down |
| `underside-e` | Pinside image 981794: a board from below with its sockets and ground braid and without its wiring |
| `underside-e-front` | the front half of the same picture, with its own fit |

Cameras: `tools/seeds/gottlieb/tx-sector-1988-photo-cameras.json`. The fifteen lamps of the plastic ramp and the dome at its corner stand above the board. Their places are those of the playboard drawing, which draws each lamp as a star and the dome as a circle. Ten photographs of four machines check them. The controls of a camera are points of the printed artwork, matched between the photograph and the frame.

Not from the retained tables: both draw one light for the two LOCK bulbs and mark neither the general illumination nor the flash bulbs, and the SG1bsoN table puts the ramp's lamps up to 0.038 from the drawn places. Table objects serve as checks, and as coordinates only where the board confirms them.

## What each kind of placement marks

| Device | Mark | Seen on |
| --- | --- | --- |
| Inserts (lamps 3, 8, 9, 20-28, 30-47, 50, 51) | the insert's centre | bare boards, drawing, table light |
| Lamp 29 | the two sockets at the rear edge of the LOCK insert | underside with sockets, bare underside |
| Lamp 10 | the round hole of the warning lamp | bare boards |
| Lamps 5, 6, 7 and switches 52, 62, 72 | the bumper's centre | bare boards, drawing, table object |
| Drop targets 40, 50, 60, 70, 41, 51, 61, 71 | the target in its slot | machine with the targets down, drawing |
| Holes 45, 55, 65, 75 | the hole | bare boards, drawing |
| Switches 43, 44, 63, 73, 74 | the hole of the switch's wire | bare boards |
| Switch 56 | the inner fixing screw | two undersides |
| Switch 57 | the fixing screw of the playboard contact | two undersides |
| Switch 76 | seven slots, cut-outs, bays and one hole | bare boards |
| Solenoids 1, 2 | the hole, and the screw holes of the two bulb brackets | bare boards |
| Solenoids 5, 6 | the hole, and the two holes of the bulbs | bare boards |
| Solenoids 3, 4 | the middle of the bank's slot | bare boards |
| Lamp 2 | the cut-out of the ball release | three boards; it lies in front of every control, so the extrapolation rule applies |
| General illumination | nine holes | bare boards |
