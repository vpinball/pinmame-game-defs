# WWF Royal Rumble: CPU jumper J8

`WWF_Royal_Rumble.pdf`, read from rendered pages; the document has no text layer.

## CPU Jumper Table (PDF 2)

| Game | CPU Version | ROM Location | Jumpers Installed | Jumpers Removed |
| --- | --- | --- | --- | --- |
| 23. WWF Royal Rumble | 3 | 5C | J5 | J4 |

The page's table of board combinations has this row for the version 3 board:

| Bd. Combinations with ROM at | Installed | Removed |
| --- | --- | --- |
| Loc. 5C (Games 14-23, ver3) | J1b, J3, J5, J5b, J6b, J7b & J8 | J1a, J2, J4, J5a, J6a & J7a |

## CPU Board Logic Diagram, sheet 2 (PDF 74, printed page 70)

PIA `11B`, a 6821, has pin 9, `PA7`, on a line that a 4.7K resistor pulls to +5. The link `J8` joins that line to ground.

## Reading

An installed J8 grounds PA7, so the machine reads 0 there. PinMAME's `pia2a_r` returns `core_getDip(0) << 7` for this bit under the shared Williams comment "Jumper W7", and its default is 0.
