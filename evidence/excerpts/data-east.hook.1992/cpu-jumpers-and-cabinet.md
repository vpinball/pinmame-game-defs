# Hook (Data East 1992): CPU jumpers and cabinet wiring

Source: `Data_East_1992_Hook_English_Manual_1992_OCR_searchable_schematic_pages_45_to_67_are_cut_in_half.pdf`, PDF pages 2, 34 (printed 30), 46 (printed 42), 61 and 63 (CPU sheets 1 and 2). Read from renders at 200 dpi.

## CPU Jumper Table

| Game | CPU* Version | ROM Location | Installed | Removed |
| --- | --- | --- | --- | --- |
| Laser Wars | Ver 1 | 5C | J1b,J3,J4,J6a,J7a,&J8 | J1a,J2,J5,J6,&J7b |
|  | Ver 2 | 5C | J1b,J3,J4,J5a,J6a,J7b,&J8 | J1a,J2,J5,J5b,J6b,&J7a |
| Secret Service | Ver 2 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| Torpedo Alley | Ver 2 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| Time Machine | Ver 2 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| Playboy | Ver 2 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| ABC M.N. Football | Ver 2 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| Robocop | Ver 2 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| Phantom of the Opera | Ver 2 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| Back to the Future | Ver 3 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| The Simpsons | Ver 3 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| Checkpoint | Ver 3 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| Teen. Mut. Ninja Turtles | Ver 3 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| Batman | Ver 3 | 5B,5C | J1b,J3,J4,J5b,J6b,J7b,&J8 | J1a,J2,J5,J5a,J6a,&J7a |
| Star Trek | Ver 3 | 5C | J1b,J3,J5,J5b,J6b,J7b,&J8 | J1a,J2,J4,J5a,J6a,&J7a |
| Hook | Ver 3 | 5C | J1b,J3,J5,J5b,J6b,J7b,&J8 | J1a,J2,J4,J5a,J6a,&J7a |

`*Version 1 has a 2K RAM which is a 24-pin IC at location 5D.` `*Version 2 has an 8K RAM which is a 28-pin IC at location 5D.`

## Cabinet wiring

The diagram draws every contact open.

| Contact | Address | Wire | Cabinet connector pin | CPU connector |
| --- | --- | --- | --- | --- |
| Plumb Tilt | SW1 | WHT-BRN | 12 | CN10-1, return 1 |
| 4th Coin | SW2 | WHT-RED |  | CN10-2, return 2 |
| Start | SW3 | WHT-ORN | 13 | CN10-3, return 3 |
| Right Coin | SW4 | WHT-YEL | 14 | CN10-4, return 4 |
| Center Coin | SW5 | WHT-GRN | 15 | CN10-5, return 5 |
| Left Coin | SW6 | WHT-BLU | 16 | CN10-6, return 6 |
| Slam Tilt | SW7 | WHT-VIO | 17 | CN10-7, return 7 |
| NC |  |  | 18 | CN10-8, return 8 |
| common |  | GRN-BRN | 11 | CN8-1, drive 1 |
| Memory Lock Switch |  | BLK-RED | 4 | CN14-1 |
| ground of the diagnostic switches |  | WHT | 3 | CN14-2 |
| Step |  | GRN | 1 | CN14-3 |
| For/Rev |  | BLU | 2 | CN14-4 |
| Right Flipper Switch |  | ORG-VIO to BLU-VIO | 20 to 21 | CN19-1 |
| Left Flipper Switch |  | ORG-GRY to BLU-GRY | 23 to 24 | CN19-2 |

The CN10 pins of this page count the returns upwards; the matrix on PDF page 28 and CPU sheet 2 count them downwards, with return 1 on pin 9.

The coin door has two bulbs of the general illumination, one of them drawn dashed, on YEL and WHT-YEL, 6.3 VAC.

## Jumper J8

CPU sheet 2, PDF page 63: PA7, pin 9 of the 6821 at 11B, is pulled up to +5 V by 4.7K and goes to ground through the jumper J8.

## FOR/REV at the PIA

CPU sheet 1, PDF page 61: the lines of both diagnostic switches, CN14-3 and CN14-4, are pulled up by 4.7K and go through one LS02 gate each to the PIA at 11B. Both gates have the interrupt line at their other input, so that a PIA input changes at every interrupt only while its contact is closed. The sheet names CN14-3 `ADVANCE` and CN14-4 `UP/DOWN`, as the cabinet diagram does. At the gates' outputs the line `ADV.` comes from CN14-4 and `UP/D` from CN14-3; on sheet 2 `UP/D` goes to CA1 and `ADV.` to CB1.

## Cabinet parts

PDF page 34: ball shooter 500-5409-02-05, flipper button 500-5026-18, flipper leaf switch 180-5048-01, start switch 500-5407-06, plumb bob tilt 500-5023-00, memory protect switch 180-5000-00, speaker 031-5000-00, solid state flipper board 520-5033-02, service switch 180-5012-00 (not shown).
