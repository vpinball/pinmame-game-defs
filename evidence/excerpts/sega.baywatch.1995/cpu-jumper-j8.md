# Baywatch: CPU jumper J8

Curator; read from renders of `Baywatch_Manual.pdf` (SHA-256 `9545ae03f7ef1bcc41f3e5e08b6be996d581f9141b1f70228fe9969ba9ace400`).

## CPU Jumper Table (PDF 115 / printed 111)

The table lists 27 games. The columns are Game Name, Game Mfg. Date and Manual PN, CPU Ver., EPROM Position, Jumpers Installed and Jumpers Removed. The row of this game is the last one:

| Game Name | Game Mfg. Date and Manual PN | CPU Ver. | EPROM Position | Jumpers Installed | Jumpers Removed |
| --- | --- | --- | --- | --- | --- |
| 27. Baywatch | MAR 95 780-5033-00 | 3 | 5C | J5 | J4 |

Below the table, under "Additional Information for Installed / Removed Jumpers":

| Board | Installed | Removed |
| --- | --- | --- |
| Board Combinations with ROM at Location 5C (Game 1, Ver1) | J1b, J3, J4, J6a, J7a & J8 | J1a, J2, J5, J6 & J7b |
| Board Combinations w/ ROM at Locations 5B, 5C (Game 1, Ver2) | J1b, J3, J4, J5a, J6a, J7b & J8 | J1a, J2, J5, J5b, J6b, & J7a |
| Board Combinations w/ ROM at Locations 5B, 5C (Games 2-12, Ver2/3) | J1b, J3, J4, J5b, J6b, J7b & J8 | J1a, J2, J5, J5a, J6a & J7a |
| Board Combinations with ROM at Locations 5C (Games 14+, Ver3) | J1b, J3, J5, J5b, J6b, J7b & J8 | J1a, J2, J4, J5a, J6a & J7a |

Baywatch is game 27 with a Version 3 board and the ROM at 5C, so the last line applies: J8 is installed.

## CPU Board Logic Diagram, sheet 2 of 4 (PDF 94 / printed 90)

PIA `11B`, a 6821, has pin 9, `PA7`, on a line that a 4.7K resistor (`RA19-9`) pulls to +5. A link drawn as two terminals with a dashed line between them, labelled `J8`, takes the same line to ground.

## Reading

An installed J8 grounds PA7, so the machine reads 0 there. PinMAME's `pia2a_r` (`s11.c` line 372 at revision 46e1a01a) returns `core_getDip(0) << 7` for this bit under the comment "Jumper W7", and its default is 0. The CPU ROM of `baywatch` reads port A of this PIA only to clear its interrupt flags and to toggle the board's LED on bit 4; no read is followed by a test of bit 7.
