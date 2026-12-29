# Batman Forever: CPU jumper J8

Curator; read from renders of `Sega_1995_Batman_Forever_Manual_with_schematics_duplicate_pages_33_34_missing_pages_143_144.pdf` (SHA-256 `e4ffe85699953dcaa7f1882eae8d0e3b4d01926d60039800965d62616d34d3d4`).

## CPU Jumper Table (PDF 143 / printed 135)

The table lists 28 games. The columns are Game Name, Game Mfg. Date and Manual PN, CPU Ver., EPROM Position, Jumpers Installed and Jumpers Removed. The row of this game is the last one:

| Game Name | Game Mfg. Date and Manual PN | CPU Ver. | EPROM Position | Jumpers Installed | Jumpers Removed |
| --- | --- | --- | --- | --- | --- |
| 28. Batman Forever | JUL 95 780-5038-00 | 3 | 5C | J5 | J4 |

Below the table, under "Additional Information for Installed / Removed Jumpers":

| Board | Installed | Removed |
| --- | --- | --- |
| Board Combinations with ROM at Location 5C (Game 1, Ver1) | J1b, J3, J4, J6a, J7a & J8 | J1a, J2, J5, J6 & J7b |
| Board Combinations w/ ROM at Locations 5B, 5C (Game 1, Ver2) | J1b, J3, J4, J5a, J6a, J7b & J8 | J1a, J2, J5, J5b, J6b, & J7a |
| Board Combinations w/ ROM at Locations 5B, 5C (Games 2-12, Ver2/3) | J1b, J3, J4, J5b, J6b, J7b & J8 | J1a, J2, J5, J5a, J6a & J7a |
| Board Combinations with ROM at Locations 5C (Games 14+, Ver3) | J1b, J3, J5, J5b, J6b, J7b & J8 | J1a, J2, J4, J5a, J6a & J7a |

Batman Forever is game 28 with a Version 3 board and the ROM at 5C, so the last line applies: J8 is installed.

## CPU Board Logic Diagram, sheet 2 of 4 (PDF 132 / printed 124)

PIA `11B`, a 6821, has pin 9, `PA7`, on a line that a 4.7K resistor (`RA19-9`) pulls to +5. A link drawn as two terminals with a dashed line between them, labelled `J8`, takes the same line to ground.

## Reading

An installed J8 grounds PA7, so the machine reads 0 there. PinMAME's `pia2a_r` (`s11.c` lines 371-372 at revision 46e1a01a) returns `core_getDip(0) << 7` for this bit under the comment "Jumper W7", and its default is 0. The CPU ROM of each of the 18 sets that were at hand reads port A of this PIA at four places: once to toggle the board's LED on bit 4, and three times only to clear its interrupt flags. No read is followed by a test of bit 7.

| Drivers | Reads of `$2800` |
| --- | --- |
| batmanf and the `bmf_` sets of version 4.01 | 5F2F (LED), 6153, DE27, DE48 |
| batmanf1 | 5F07 (LED), 6121, DBE9, DC0A |
| batmanf2 | 5F07 (LED), 6121, DC70, DC91 |
| batmanf3 | 5F0C (LED), 6126, DCED, DD0E |
