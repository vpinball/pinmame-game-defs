# Laser Cue — ROM Summary, Circuit Boards and Control Locations

Instruction manual `16-520-103` (March 16, 1984), PDF page 2 / printed `-2-`.

## ROM Summary

| IC | DESCRIPTION | TYPE | NUMBER | BOARD | PART NO. |
| --- | --- | --- | --- | --- | --- |
| Game ROM 0 | ROM 2Kx8 | 2716 | IC26 | CPU | A-5343-10667 |
| Game ROM 1 | ROM 2Kx8 | 2716 | IC14 | CPU | A-5343-10666 |
| Flipper ROM 1 | ROM 2Kx8 | 2716 | IC20 | CPU | A-5343-09553 |
| Flipper ROM 2 | ROM 4Kx8 | 8332 | IC17 | CPU | A-5341-09554 |
| Sound ROM | ROM 2Kx8 | 2716 | IC12 | Sound | A-5343-10665 |

## Special Considerations When Replacing Circuit Boards

CPU BOARD

1. A revision-level 7, D-8342 CPU Board (batteries at lower left) must be used.
2. The CPU Board must be equipped with blue-labeled flipper ROMs and game ROMs.
3. Only jumpers W3, W6, W8, W10, W11, W14, W17, W19, W20, W22, W25, W26 and W29 should be connected.

DRIVER BOARD: The D-7997 Driver Board must be equipped with zero-ohm resistors or wire jumpers (W9 through W16) in place of switch-matrix drive series-resistors R204 through R211.

SOUND BOARD: The D-8223 Sound Board must be jumpered for ROM operation. The LASER CUE sound-ROM must be used. Jumpers W1, W2, W5, W7, W9, W10 and W15 must be connected (all other jumpers removed).

POWER-SUPPLY BOARD: The D-8345 Power-Supply Board (equipped with relay) is required.

DISPLAY BOARDS: The C-8363 Master-Display Board and 7-digit slave displays are required.

## Control Locations

- THE ON-OFF SWITCH is on the bottom of the cabinet near the right-front leg as you face the game.
- THE VOLUME CONTROL is accessible through the coin door on the left cabinet-wall.
- DIAGNOSTIC SWITCHES. ADVANCE, AUTO-UP/MANUAL-DOWN, and HIGH-SCORE RESET switches are located on the back of the coin door. Refer to ADJUSTMENT PROCEDURES and DIAGNOSTIC PROCEDURES for operation.
- THE MEMORY-PROTECT SWITCH must be open to clear bookkeeping totals and to make game adjustments. This switch is on the inside of the coin-door frame. It automatically opens when the coin door opens.
- THE CPU DIAGNOSTIC-SWITCH operates the self-test explained in DIAGNOSTIC PROCEDURES. This switch is on the left edge of the CPU Board.
- THE SOUND-BOARD DIAGNOSTIC-SWITCH is on the top edge of the Sound Board. This switch is used to initiate the Sound-Board self-test. Refer to DIAGNOSTIC PROCEDURES.

The page names no DIP switch on either board.
