# The Simpsons (Data East 1990): CPU jumpers, cabinet wiring, general illumination

Source: `Data_East_1990_The_Simpsons_English_Manual_with_schematics_very_high_resolution.pdf`, PDF pages 2 (printed i), 42 (printed 38), 49 (printed 45), 51 and 52 (printed 47 and 48). Read from renders at native resolution.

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

`*Version 1 has a 2K RAM which is a 24-pin IC at location 5D.` `*Version 2 has an 8K RAM which is a 28-pin IC at location 5D.`

## Cabinet wiring

The diagram draws every contact open, each matrix contact with a diode. 1M/F is the cabinet connector, 1F/M4 the coin door connector.

| Contact | Address | Wire | 1M/F pin | CPU connector |
| --- | --- | --- | --- | --- |
| Plumb Tilt | SW1 | WHT-BRN | 12 | CN10-1, return 1 |
| Start | SW3 | WHT-ORN | 13 | CN10-3, return 3 |
| Right Coin | SW4 | WHT-YEL | 14 | CN10-4, return 4 |
| Center Coin | SW5 | WHT-GRN | 15 | CN10-5, return 5 |
| Left Coin | SW6 | WHT-BLU | 16 | CN10-6, return 6 |
| Slam Tilt | SW7 | WHT-VIO | 17 | CN10-7, return 7 |
| NC |  |  | 18 | CN10-9, return 8 |
| common |  | GRN-BRN | 11 | CN8-1, drive 1 |
| Memory Lock Switch |  | BLK-RED | 4 | CN14-1 |
| ground of the diagnostic switches |  | WHT | 3 | CN14-2 |
| Step |  | GRN | 1 | CN14-3 |
| For/Rev |  | BLU | 2 | CN14-4 |
| Right Flipper Switch |  | ORN-VIO to BLU-VIO | 20 to 21 | CN19-1 |
| Left Flipper Switch |  | ORN-GRY to BLU-GRY | 23 to 24 | CN19-2 |

Under `FOR/REV` the diagram prints `(CLOSED) (OPENED)`. The CN10 pins of this page count the returns upwards; the matrix on PDF page 26 and the playfield wiring on PDF page 48 count them downwards, with return 1 on pin 9.

The coin door has two bulbs of the general illumination, on YEL and WHT-YEL, 6.3 VAC.

## Jumper J8

CPU sheet 2, PDF page 52: PA7, pin 9 of the 6821 at 11B, is pulled up to +5 V by 4.7K and goes to ground through the jumper J8.

## FOR/REV at the PIA

CPU sheet 1, PDF page 51: the lines of both diagnostic switches, CN14-3 and CN14-4, are pulled up by 4.7K and go through one LS02 gate each to the PIA at 11B. Both gates have the interrupt line at their other input, so that a PIA input changes at every interrupt only while its contact is closed. The sheet names CN14-4 `ADVANCE` and CN14-3 `UP/DOWN`, the other way round than the cabinet diagram. Sheet 2 takes the line `UP/D`, from CN14-3, to CA1 and the line `ADV.`, from CN14-4, to CB1.

## General illumination

Lamp wiring, PDF page 49: bulb symbols between two pairs of wires on connector 4M/F6, pins 1 YEL and 2 WHT-YEL, 3 VIO and 4 WHT-VIO. The symbols are no count of the sockets.
