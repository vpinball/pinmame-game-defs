# Mary Shelley's Frankenstein: CPU jumper J8

Curator; read from renders of the manual `Sega_1995_Mary_Shelley_s_Frankenstein_English_Manual_pages_1_66_which_excludes_schematics_OCR_searchable.pdf` (SHA-256 `2f752c431e3b2a4718180e52340c5394f36b41833a150464f04d52d442be8764`) and of the schematics `Sega_1995_Mary_Shelley_s_Frankenstein_English_Manual_pages_67_93_which_are_the_schematics_OCR_searchable.pdf` (SHA-256 `e4eeb409e321ea1eb3f9d30120e488db8b638a6d3d69f3c66c2c9ca7919bf883`).

## CPU Jumper Table (manual PDF 2)

The table lists 26 games. The columns are Game, CPU Ver., ROM Position, and Jumpers Installed and Removed. The row of this game is the last one:

| Game | CPU Ver. | ROM Position | Jumpers Installed | Jumpers Removed |
| --- | --- | --- | --- | --- |
| 26. Mary Shelley's Frankenstein | 3 | 5C | J5 | J4 |

Below the table:

| Board | Installed | Removed |
| --- | --- | --- |
| Board Combinations with ROM at Location 5C (Game 1, Ver1) | J1b, J3, J4, J6a, J7a & J8 | J1a, J2, J5, J6 & J7b |
| Bd. Combinations w/ ROM at Locations 5B, 5C (Game 1, Ver2) | J1b, J3, J4, J5a, J6a, J7b & J8 | J1a, J2, J5, J5b, J6b, & J7a |
| Bd. Combinations w/ ROM at Loc. 5B, 5C (Games 2-13, Ver2/3) | J1b, J3, J4, J5b, J6b, J7b & J8 | J1a, J2, J5, J5a, J6a & J7a |
| Bd. Combinations with ROM at Loc. 5C (Games 14-25, Ver3) | J1b, J3, J5, J5b, J6b, J7b & J8 | J1a, J2, J4, J5a, J6a & J7a |

The last line stops at game 25, one short of this game, whose own row agrees with it: a Version 3 board, the ROM at 5C, J5 fitted and J4 removed. Every line lists J8 as installed.

## CPU Board Logic Diagram, sheet 2 of 4 (schematics PDF 12 / printed 78)

PIA `11B`, a 6821, has pin 9, `PA7`, on a line that a 4.7K resistor (`RA19-9`) pulls to +5. A link labelled `J8` takes the same line to ground.

## Reading

An installed J8 grounds PA7, so the machine reads 0 there. PinMAME's `pia2a_r` (`s11.c` line 372 at revision 46e1a01a) returns `core_getDip(0) << 7` for this bit under the comment "Jumper W7", and its default is 0. The CPU ROM `franka.103` (CRC32 a9aba9be), which all three drivers share, reads port A of this PIA, `$2800`, at 60EE, 635B, D3CD and D3EE only. No read is followed by a test of bit 7.
