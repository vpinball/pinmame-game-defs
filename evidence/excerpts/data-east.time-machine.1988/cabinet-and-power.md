# Time Machine cabinet wiring, service buttons, jumpers and general illumination

Source: the English manual of 64 pages from IPDB (SHA-256 `93b6594b…`, recorded with the manual's source). Read from renders of the pages. A PDF page is the printed page plus 6.

## Cabinet wiring (PDF page 35, printed page 29)

| CPU connector | Printed there | Plug 1M/F pin | Wire | Goes to |
| --- | --- | --- | --- | --- |
| CN8-1 | SW DRIVE 1 | 11 | GRN-BRN | all switches of column 1 |
| CN10-1 | SW RETURN 1 | 12 | WHT-BRN | SW1 plumb tilt |
| CN10-3 | SW RETURN 3 | 13 | WHT-ORN | SW3 start |
| CN10-4 | SW RETURN 4 | 14 | WHT-YEL | SW4 right coin |
| CN10-5 | SW RETURN 5 | 15 | WHT-GRN | SW5 center coin |
| CN10-6 | SW RETURN 6 | 16 | WHT-BLU | SW6 left coin |
| CN10-7 | SW RETURN 7 | 17 | WHT-VIO | SW7 slam tilt |
| CN10-9 | SW RETURN 8 | 18 | | not connected |
| CN14-1 | DIAGNOSTIC SWITCHES | 4 | BLK-RED | memory lock switch |
| CN14-2 | DIAGNOSTIC SWITCHES | 3 | WHT | the common of STEP and FOR./REV. |
| CN14-3 | DIAGNOSTIC SWITCHES | 1 | GRN | STEP |
| CN14-4 | DIAGNOSTIC SWITCHES | 2 | BLU | FOR./REV. |
| CN19-1 | FLIPPER GROUND | 20 | ORN-VIO | the right flipper button, and from there BLU-VIO, pin 21 |
| CN19-2 | FLIPPER GROUND | 23 | ORN-GRY | the left flipper button, and from there BLU-GRY, pin 24 |

The back box wiring (PDF page 37) exchanges two names at CN14: it has STEP at pin 4, BLU, and FORWARD/REVERSE at pin 3, GRN. Only the wires differ; the buttons and their inputs are not in doubt.

Pin 19 is not connected. Return 2 has no wire here: nothing is fitted at switch 2. All contacts are drawn open. Below FOR./REV. the page prints `(CLOSED)` under FOR and `(OPENED)` under REV.

The coin door carries lamps on YEL and WHT-YEL, 6.3 V AC from the G.I. lamp fuses.

## The manual's words on the service buttons (PDF pages 11 and 25)

- Audits: `make sure that the FORWARD/REVERSE switch is in the FORWARD (up) position. Depress the STEP switch`
- Diagnostics: `make sure that the FORWARD/REVERSE pushbutton switch is set to REVERSE (down) and depress the STEP push-button switch.`

In the retained runs public -6 stands at 0 after start-up, one press sets it to 1, and the next STEP enters the diagnostics: 1 is Reverse, the button down.

## CPU jumpers (PDF page 3)

`Time Machine`: CPU Ver 2, ROM location 5B, 5C. Installed: J1b, J3, J4, J5b, J6b, J7b and **J8**. Removed: J1a, J2, J5, J5a, J6a and J7a.

## Fuses (PDF pages 3 and 8)

| PPB board | | Power supply board | |
| --- | --- | --- | --- |
| F1-F4 | 5 A slow-blow, G.I. 6.3 V AC | F1, F2 | 7 A slow-blow, +5 V regulator |
| F5 | 5 A slow-blow, flippers 48 V AC | F3 | 0.25 A slow-blow, displays |
| F6 | 3 A slow-blow, PPB solenoids and flash lamps 34 V DC | F4 | 8 A slow-blow, switched illumination 18 V DC |
| | | F5 | 3 A slow-blow, solenoids 34 V DC |
| | | F6 | 5 A slow-blow, flash lamps 34 V DC |

Page 8 names the circuits of the G.I. fuses: F1 and F2 the cabinet and the playfield, F3 and F4 the speaker panel and the back box door.

## General illumination (PDF page 47, printed page 41)

On the power supply schematic the relay RY1, 24 V DC with 10 A contacts, has its coil between CN7 pins 1 and 3, which are the G.I. relay of circuit 11. One leg of the lamps, CN9 1 and 3 to CN8 1 to 4, runs through its contacts. They are drawn closed with the coil at rest. **Output 11 on turns all general illumination off.**
