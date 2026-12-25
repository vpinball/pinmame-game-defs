# Lethal Weapon 3: CPU jumper J8

`Lethal_Weapon_3_OPS.pdf`, read from rendered pages; the document has no text layer.

## CPU Jumper Table (PDF 2)

The last row of the table. Its columns are Game, CPU* Version, ROM Location, Jumpers Installed and Jumpers Removed.

| Game | CPU* Version | ROM Location | Installed | Removed |
| --- | --- | --- | --- | --- |
| Lethal Weapon 3 | Ver 3 | 5C | J1b,J3,J5,J5b,J6b,J7b,&J8 | J1a,J2,J4,J5a,J6a,&J7a |

Every row of the table, from Laser Wars to Lethal Weapon 3, lists J8 as installed.

## CPU Board Logic Diagram, sheet 2 of 4 (PDF 63, printed page 52)

PIA `11B`, a 6821, has pin 9, `PA7`, on a line that a 4.7K resistor (`RA19-9`) pulls to +5. The same line runs up through a link drawn as two terminals with a dashed line between them and labelled `J8`. The Star Trek (Data East 1991) manual prints the same sheet with that link going to ground.

## Reading

An installed J8 grounds PA7, so the machine reads 0 there. PinMAME's `pia2a_r` returns `core_getDip(0) << 7` for this bit under the shared Williams comment "Jumper W7", and its default is 0. No source says what the firmware does with the bit.
