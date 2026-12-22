# Pharaoh — Board Requirements, Game Operation and Power Turn-On

## Instruction Booklet (`16P-504-103`, PDF pages 1-3)

### Special Considerations When Replacing Circuit Boards
- **CPU Board**: Revision level 7 CPU Boards (batteries located on lower left corner at board) or later boards must be used; blue-labeled Flipper ROMs and blue-labeled Game ROMs; jumpers W3, W10, W11, W14, W17, W19, W20, and W22 connected; W4, W9, W12, W15, W16, W18, W21, and W23 removed; W25 is Factory Setting Jumper.
- **Driver Board**: Zero-ohm resistors or wire jumpers (W9-W16) in place of switch matrix drive series resistors R204-R211.
- **Sound Board**: Model D 8224 required for speech; jumpered for ROM operation and equipped with Sound ROM 6 (W3, W5, W7, W9, W10, W12, W15 connected; W2, W4, W6, W8, W11, W13 removed).
- **Power Supply Board**: Model D 8345 board required (equipped with relay); Fuse F4 (20A SB) for flipper solenoids and magnets must be installed.
- **Display Boards**: Model C 8363 Master Display and 7-digit Slave Displays required.
- **Optional Speech Module**: Requires 5T5041 (IC7), 5T5042 (IC5), 5T5043 (IC6), and 5T5044 (IC4) Speech ROMs.

### Game Operation (summary of printed rules)
- **Game Over Mode**: Player 1 score shows 00; all player scores alternate High Score to Date; Game Over lamps light; all playfield lamps cycle in attract mode.
- **Credit Posting**: Coin lockout de-energizes when maximum credits are reached/exceeded, rejecting coins until credits fall below maximum.
- **Game Start**: Two balls must be resting on ball ramp or ball shooter switches (maximum of one ball in ball shooter trough) before game will start.
- **Bonus Advance**: 1 advance per drop target and bottom inside rollovers; 3 advances for completing a lower 3-bank, matching targets on upper 3-banks, or unlit `?` lanes. Max bonus 49,000 (10,000 per further advance). Completing both lower 3-banks lights Hidden Tomb arrow to collect 1X bonus. Bottom inside rollovers and Hidden Tomb flash Bull's-Eye Targets; hitting while flashing advances bonus multiplier (2X, 3X, 5X).
- **P-H-A-R-A-O-H**: Upper drop target 3-bank target lights its arrow and flashes matching arrow on the other upper 3-bank; completing flashing arrow(s) advances P-H-A-R-A-O-H. Spotting R* lights eject hole lock lamp for Multi-Ball. Completing PHARAOH lights Slaves Tomb and Hidden Tomb alternately for Extra Ball. Captive ball collects 5,000 per lit letter (3X or 5X while flashing).
- **Stop & Score**: Hidden Tomb (3X) or Slaves Tomb (5X) starts countdown in another player display and flashes lit PHARAOH letters and eject hole lamps; making an eject hole stops countdown and collects remaining score.
- **Magna-Save Feature**: Lower 3-bank drop targets advance associated (left or right) magna-units lamps (up to 7 timing units). Holding the cabinet Magna-Save button energizes the corresponding magnet.
- **Multi-Ball Play**: With eject hole lock lamp lit (at R*), making an eject hole locks the ball and starts 2-ball Multi-Ball; locked ball releases after time interval or certain scoring feature.
- **Bonus Ball**: With 2+ players, highest-scoring player gets a 25*-second 2-ball Bonus Ball with 2X scoring.
- **Tilt**: First closure of ball roll tilt and third* closure of plumb bob and playfield tilts tilt the ball in play. Slam tilt returns game to Game Over. Table 2 (PDF p. 5) Function `29`: `Maximum Plumb Bob Tilts`, factory setting `03`.
- **End of Game**: Match digits appear in ball in play display. A new game cannot start with both balls resting in the ball shooter trough.

## Instruction and Drawing Set (`16P-504-101`, PDF page 4 / printed 5/6)

- **Power Turn-On and Game Setup**:
  1. With coin door closed, plug in and turn ON -> Game Over mode.
  2. If the game comes on in the diagnostic mode (number of credits display showing `04`, ball in play display showing `00`, and player 1 display showing game identification), turn the game OFF and ON again.
  4. "Lift plastic at upper right of playfield to insert captive ball, and place two balls on playfield next to outhole." (Total 3 physical balls: 1 captive ball + 2 play balls.)
