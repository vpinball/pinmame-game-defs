# Riverboat Gambler general illumination

Williams operations manual for Riverboat Gambler, August 1990: the power wiring on PDF 124 and 125 (printed 98), of which `general-illumination.webp` is the region of the Backbox Interconnect Board D-12313-50007. Read from the drawing and visually checked.

| Connector | Wires | Goes to |
| --- | --- | --- |
| 2P7-10, -9, -8, -7 | BRN, GRN, WHT-BRN, WHT-GRN | insert board (backbox) |
| 2P10-10, -9 | YEL, WHT-YEL | coin door |
| 2P9-7, -6 | WHT-YEL, YEL | playfield |
| 2P9-5, -1 | VIO, WHT-VIO | playfield |

The source is the 5.9 Vac winding of the transformer. Four 5 A fuses, F1-F4, stand in the return wires.

No relay is drawn on the board. The solenoid table gives solenoid 10 as "Playfield/Insert GI Relay", a DPDT relay on a board of its own, and the Locations Diagram has two such boards, one under the rear end of the playfield and one on the insert board.
PinMAME treats 10 as reversed: the bulbs are dark while it is energized. In the run the ROM energizes it while the wheel spins. The coin door's circuit passes neither relay board.

## Flipper circuits, same pages

Left: 50 V GRY-YEL 5P12-2, coil with end-of-stroke switch, BLU-GRY, the cabinet button with a capacitor across it, ORN-GRY 1P19-2. Right: BLU-YEL 5P12-4, coil with end-of-stroke switch, BLU-VIO, the button, ORN-VIO 1P19-1.
Each button works a second contact, drawn as "Lane Change Switch": left GRN-GRY / WHT-RED (58), right GRN-GRY / WHT-BRN (57).
