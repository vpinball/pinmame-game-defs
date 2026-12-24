# Flight 2000 playfield positions from photographs

The retained table's playfield picture is a scan of a bare board, 2048 × 4096 pixels, drawn edge to edge. A pixel divided by the image size is therefore a table coordinate. Six photographs of four boards are fitted to that scan. All points were read by a reader who had the pictures but not the table's object data. The pixel reads, controls and checks are in `tools/seeds/stern/flight-2000-1980-photo-register.json`; `tools/playfield_register.py` evaluates them. No check may miss by more than 0.0125 normalized.

| Picture | What it shows |
| --- | --- |
| Bare-board scan in the table | Every insert, lane slot and drilled hole, the drop-target slots, the trough slot and its kicker opening |
| `IMG_0099.jpg`, Mathazar | Underside of the factory board with all harnesses off and all lamp sockets in place |
| `underside-8003309_a.jpg`, AustinPinballCollective | Complete wired underside of a second machine |
| `ipdb-15827.jpg`, Kevin Wayte | Rear two thirds of a third board, stripped, with its drop targets, inserts and illumination holes |
| `IMG_0278.jpg`, Mathazar | Front of the rebuilt underside, with the trough switches and kicker |
| `IMG_0453.jpg`, Mathazar | Rebuilt playfield from the side, illumination lit |
| `IMG_0452.jpg`, Mathazar | The same playfield from the front |

## Lamp sockets

The stripped underside shows 87 sockets. Each lies on one of the 55 inserts of the factory lamp list or in one of 32 further holes, and none is left over. The 32 holes are the uncontrolled string; see [general illumination](general-illumination.md). The second machine's underside confirms the sockets that its harness and brackets leave visible.

## Contacts and kickers

- Each slingshot has two leaf contacts, one behind each end of its rubber, and an arm slot between them. The table has only one wall per slingshot. `underside-8003309_a.jpg` and `underside-8003309_b.jpg` show the two switch stacks on either side of the slingshot solenoid.
- Each spinner's actuating wire passes through a hole beside the lane. `underside-8003309_a.jpg` shows the leaf switch over the hole.
- The two Apollo lanes have long slots. The kicker arm works at the wide front end and the rollover wire in the slot.
- The covered lane at the left has four slots in line. `IMG_0382a.jpg` shows the entry contact's wire in the first and the walker's first finger in the second.
- The trough slot runs from (0.533, 0.936) to the round kicker opening at (0.663, 0.954). On two machines, a bracket below the slot carries two microswitches end to end; their wires cross the slot. A leaf blade crosses the kicker opening. The microswitch wires are read on `IMG_0278.jpg`. The bodies of the pair on the second machine confirm their spacing: both bodies appear 0.021 to 0.022 from their place on the first photograph, because they stand off the board and the camera angle differs.
- The scan has four dark holes that are not devices: two screw holes and the two leveller openings.

Serial 598, `ipdb-49153.jpg`, has the serve solenoid above the wood. Its trough slot ends further left than the scanned board's, and a separate opening takes the kicker arm. The positions above describe the board with the kicker below the wood.
