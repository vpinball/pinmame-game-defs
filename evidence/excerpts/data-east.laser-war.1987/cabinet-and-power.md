# Laser War cabinet wiring, service buttons and general illumination

Sources: `A` is the English instruction manual (42 pages), `B` the second scan with complete wiring pages (51 pages). Read from renders of `B`, and the wording from `A`.

## Cabinet wiring (B, PDF page 24, printed page 23)

| CPU connector | Printed there | Plug 1M/F5 pin | Wire | Goes to |
| --- | --- | --- | --- | --- |
| CN8-1 | SW DRIVE 1 | 8 | GRN-BRN | all switches of column 1 |
| CN10-1 | SW RETURN 1 | 11 | WHT-BRN | SW1 PLUMB TILT |
| CN10-2 | SW RETURN 2 | 12 | WHT-RED | SW2 BALL TILT |
| CN10-3 | SW RETURN 3 | 13 | WHT-ORN | SW3 START |
| CN10-4 | SW RETURN 4 | 14 | WHT-YEL | SW4 RIGHT COIN |
| CN10-5 | SW RETURN 5 | 15 | WHT-GRN | SW5 CENTER COIN |
| CN10-6 | SW RETURN 6 | 16 | WHT-BLU | SW6 LEFT COIN |
| CN10-7 | SW RETURN 7 | 17 | WHT-VIO | SW7 SLAM TILT |
| CN10-9 | SW RETURN 8 | 18 | WHT-GRY | SW8 HIGH SCORE RESET |
| CN14-1 | DIAGNOSTIC SWITCHES | 4 | BLK-RED | MEMORY LOCK SWITCH, whose other side joins WHT |
| CN14-2 | DIAGNOSTIC SWITCHES | 3 | WHT | the common of STEP and FOR./REV. |
| CN14-3 | DIAGNOSTIC SWITCHES | 1 | GRN | STEP |
| CN14-4 | DIAGNOSTIC SWITCHES | 2 | BLU | FOR./REV. |
| CN19-1 | FLIPPER GROUND FROM CPU RELAY | 20 | ORN-VIO | the right flipper button, and from there BLU-VIO to 4F/M1 pin 21 |
| CN19-2 | FLIPPER GROUND FROM CPU RELAY | 23 | ORN-GRY | the left flipper button, and from there BLU-GRY (pin 24) to 4F/M1 pin 23 |

Switches 1-8 are drawn as open contacts, each with a diode. SW4-SW8 and the two diagnostic buttons are on the coin door. The two flipper buttons are drawn as open contacts. STEP is drawn open. Below FOR./REV. the page prints `(CLOSED)` under FOR and `(OPENED)` under REV.

The chart calls switch 8 `Not Used`.

The coin door carries two lamps on YEL and WHT-YEL, `6 VAC FROM G.I. LAMPFUSES`.

The back box page (B, PDF pages 26-27, printed page 25) prints other functions at the same four pins of CN14: 1 `STEP`, 2 `FOWARD/REVERSE`, 3 `GROUND`, 4 `MEMORY LOCK`. It does not draw the contacts. The CPU sheet below agrees with the cabinet page on pins 1 and 2 and has the two buttons the other way round. Which wire leads to which pin changes nothing for either button.

## CPU board sheet 1 of 4 (B, PDF pages 37-38, printed page 29)

| Connector | Printed | Path |
| --- | --- | --- |
| CN14-4 | ADVANCE | pull-up R8 4.7K to +5; R7 470 and C83 .01 to pin 8 of NOR gate 1F (LS02), output pin 10 to `ADV. (2-1C)` |
| CN14-3 | UP/DOWN | pull-up R5 4.7K to +5; R6 470 and C82 .01 to pin 5 of NOR gate 1F (LS02), output pin 4 to `UP/D (2-1C)` |
| CN14-1 | MEM PROT (with a bar) | pull-up RA5-9 4.7K to +5; C158 .1 to MEM-PROTECT |
| CN14-2 | GND | ground |

The other input of both gates is the interrupt line, inverted by 6F (7404). A closed contact pulls its input low, so its gate falls with every interrupt. An open contact holds the gate low.

The interrupt routine reads the falling-edge flags of the two lines (excerpt rom-pia-control-registers), so a closed contact sets the flag. PinMAME gives CA1 the inverse of public -7 and CB1 public -6 during an interrupt and holds both high at all other times: public -7 at 1 is a closed STEP contact, and public -6 at 0 is a closed FOR./REV. contact.

## The manual's words on the service buttons

- A, PDF page 6: `With the game in the game over mode, and the FORWARD/REVERSE button in the Forward (up) position, press the STEP button.` This opens the audits.
- A, PDF page 16, `TO ENTER GAME DIAGNOSTICS`: `With the game in the game over mode, position the FORWARD/REVERSE button in the REVERSE (down) position and press the STEP button.`

In the retained runs public -6 stands at 0 after start-up. One press sets it to 1, and the next STEP enters the diagnostics: 1 is Reverse, the button down.

## CPU jumpers

The manual has no jumper table. The one in the RoboCop manual (excerpt `evidence/excerpts/data-east.robocop.1989/cpu-jumper-table.md`) starts with this game, `Laser Wars`: CPU Ver 1, ROM location 5C, jumpers installed J1b, J3, J4, J6a, J7a and J8.

## General illumination

| Supply connector | Wires | Feeds (B, PDF pages 25-27 and 35-36) |
| --- | --- | --- |
| CN8 7 and 2 | WHT-YEL, YEL | the first string of the playfield, and the coin door |
| CN8 9 and 4 | WHT-VIO, VIO | the second string of the playfield |
| CN8 8 and 3 | WHT-GRN, GRN | the back box door and the speaker panel |
| CN8 6 and 1 | WHT-BRN, BRN | the back box door |

Each string has a 5 A slow-blow fuse. On the power supply schematic (B, PDF page 46) relay RY1, 24 VDC with 10 A contacts, interrupts one leg of all four strings. Its coil is the G.I. relay of circuit 11, and the strings run through its normally closed contacts: **output 11 on turns all general illumination off.**
