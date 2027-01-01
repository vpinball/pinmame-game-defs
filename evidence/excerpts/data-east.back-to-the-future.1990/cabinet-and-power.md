# Back to the Future (Data East 1990): cabinet wiring, service buttons, jumpers and general illumination

Source: the manual of 60 pages from IPDB (SHA-256 `fe34e05b…`, recorded with the manual's source). Read from renders of the pages. A PDF page is the printed page plus 4.

## Cabinet wiring (PDF page 40, printed page 36)

| CPU connector | Plug 1M/F pin | Wire | Goes to |
| --- | --- | --- | --- |
| CN8-1 | 11 | GRN-BRN | all switches of column 1 |
| CN10-1 | 12 | WHT-BRN | SW1 plumb tilt |
| CN10-3 | 13 | WHT-ORN | SW3 start |
| CN10-4 | 14 | WHT-YEL | SW4 right coin |
| CN10-5 | 15 | WHT-GRN | SW5 center coin |
| CN10-6 | 16 | WHT-BLU | SW6 left coin |
| CN10-7 | 17 | WHT-VIO | SW7 slam tilt |
| CN10-9 | 18 | | not connected, return 8 |
| CN14-1 | 4 | BLK-RED | memory lock switch |
| CN14-2 | 3 | WHT | the common of STEP and FOR/REV |
| CN14-3 | 1 | GRN | STEP |
| CN14-4 | 2 | BLU | FOR/REV |
| CN19-1 | 20 | ORN-VIO | the right flipper button, and from there BLU-VIO, pin 21 |
| CN19-2 | 23 | ORN-GRY | the left flipper button, and from there BLU-GRY, pin 24 |

This page counts the pins of CN10 upwards with the returns. The switch chart, the playfield switch wiring and CPU sheet 2 count them the other way: return 1 at pin 9, return 8 at pin 1. The wires are the same on all of them.

Return 2 has no wire here: nothing is fitted at switch 2. All contacts are drawn open. Below FOR/REV the page prints `(CLOSED)` under FOR and `(OPENED)` under REV.

The back box wiring (PDF page 43) and CPU sheet 1 (PDF page 49) exchange two names at CN14: pin 4, BLU, is STEP or ADVANCE, and pin 3, GRN, is FORWARD/REVERSE or UP/DOWN. Only the wires differ; the buttons and their inputs are not in doubt. On CPU sheet 1 each of the two lines has a pull-up of 4.7K and goes to one input of an LS02 gate, whose other input is the interrupt line. Sheet 2 leads UP/D to CA1 and ADV to CB1 of the PIA 11B.

The coin door carries two bulbs on YEL and WHT-YEL, 6.3 V AC.

## The manual's words on the service buttons

- PDF page 9: `To access audit functions,open the coin door and make sure that the FORWARD/REVERSE switch is in the FORWARD (up) position. Depress the STEP switch`
- PDF page 23: `make sure that the FORWARD/REVERSE push-button switch is set to REVERSE (down) and depress the STEP push-button switch.`

PDF page 23 also describes two lights under the start button, `RED "Tech Check"` and `GREEN "Clean me Lights"`. The red one reports switches that are stuck or were not made for 50 games, the green one that the playfield needs cleaning. Neither the lamp list nor the wiring pages give them an address.

## Cabinet parts (PDF page 32, printed page 28)

Ball-shooter assembly 500-5019-14, flipper button 500-5026-18, start switch 500-5097-00, flipper micro switch assembly 500-5251-00-09, plumb bob tilt 535-5029-00, memory protect switch 180-5000-00, service switch 180-5012-00, on/off switch 180-5001-00, solid state flipper board 520-5033-00, transformer 010-5002-00, speaker 6" 031-5000-00, volume control 123-5000-00. The machine has a hand plunger.

## CPU jumpers

The jumper table on PDF page 2 lists the games from Laser War to Phantom of the Opera and leaves this one out. Every row has J8 installed. The same table in the manual of The Simpsons has a row `Back to the Future`: CPU Ver 3, ROM location 5B, 5C; installed J1b, J3, J4, J5b, J6b, J7b and **J8**; removed J1a, J2, J5, J5a, J6a and J7a. CPU sheet 2 of this manual draws J8 from PA7 of the PIA 11B to ground, with a pull-up of 4.7K.

## Fuses (PDF page 2)

| PPB board | | Power supply board | |
| --- | --- | --- | --- |
| F1-F4 | 5 A, G.I. 6.3 V AC | F1, F2 | 7 A, +5 V DC regulator |
| F5 | 5 A, flipper power 48 V AC | F3 | 0.25 A, display 90 V AC |
| F6 | 3 A, PPB solenoids and flash lamps 34 V DC | F4 | 8 A, switched illumination 18 V DC |
| | | F5 | 4 A, solenoid buss 34 V DC |
| | | F6 | 5 A, solenoid buss 34 V DC |

All are slow-blow. `Five individual fuses for the Turbo Bumpers and Slingshots -2.5A Slo-Blo`.

## General illumination

On the power supply schematic (PDF page 53) the relay RY1, 24 V DC with 10 A contacts, has its coil between CN7 pins 1 and 3, output 11. One leg of the G.I. lamps, from CN9 pins 1 and 3 to CN8, runs through its contacts. In the retained table's script `SolGi` switches the lights off while output 11 is on. In the retained game the output is off while the ball rolls, and the program turns it on for moments when a feature is made.

## Displays (PDF page 41)

One combined display board with two rows of 16 alphanumeric characters, `Player 1,2` above and `Player 3,4` below.
