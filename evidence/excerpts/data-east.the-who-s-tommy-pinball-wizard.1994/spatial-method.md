# The Who's Tommy Pinball Wizard (Data East 1994) - Spatial method and table geometry

## Frame

The frame is the table `The Who's Tommy Pinball Wizard (Data East 1994) VPWMod 1.2.1.vpx` (SHA-256 `65b781c4ce13f253dace8003b4c06fe55d447255d51eb9821732c64bad4c7d0b`). Its bounds are 0, 0 to 952, 2162. The table lays its picture `Tommy_pf`, made from a real board, over the playfield edge to edge. The picture's windows are transparent.

## Method

`tools/seeds/data-east/the-who-s-tommy-pinball-wizard-1994-photo-register.json` holds every read, control and check. Independent readers measured the pictures without seeing table or definition data. One machine's old board and its bare replacement from above, the underside of the same replacement, two pictures of another machine's wired underside and the manual's three location drawings are fitted to the table's picture through parts visible in both. `tools/playfield_register.py` leaves out every control near the part it is checking. A position is measured on one page and checked on every other page that shows the part. Lamp 44's read on the bare board misses the fit of all others by 0.028 and is left out.

`tools/seeds/data-east/the-who-s-tommy-pinball-wizard-1994-geometry.json` holds the table objects used as checks, with their file hashes.

## What marks each device

| Public address | Part measured |
| --- | --- |
| lamps 2-9, 11-18, 20-22, 24-27, 29-36, 38, 41-45, 47, 48, 52-54, 57-59, 62, 63 | the window in the board; the bulb stands in a socket below it |
| lamps 46, 55 | the two windows that the address lights, with one bulb below each |
| lamps 49-51, switches 49-51, solenoids 17-19 | the bumper's opening in the board |
| switches 29, 36, 37, 48, 55, 56 | the slot in which the rollover's wire stands |
| switches 17, 18; solenoids 20, 21 | the slot of the kicker arm |
| switches 19, 23, 47; solenoids 4, 5, 6 | the opening through which the ball drops in |
| switches 41, 42 | the opening through which the ball enters the trough |
| switches 20-22, 24, 38, 43 | the opening in which the target stands |
| switches 26, 34 | the middle of the three targets' slot |
| switch 32, solenoid 14 | the mirror's slot |
| solenoid 12 | the diverter's hole at the rear edge |
| solenoid 11 | the socket holes of the general illumination |
| solenoids 15, 31 | the windows over the flash lamps |
| solenoid 28 | the two holes at which the manual's two pointers 4R end |

## Extrapolated positions

Lamp 9's window and the slot of switch 55 lie outside the controls of the pages that show them. Each is accepted because two boards agree on it and each page predicts controls held out over at least twice the distance. The report prints the figures.

## Open positions

The report gives the reason for each open position and what would settle it. They are the trough, the shooter lane, the rollover 48, the outer targets of the two banks, the switches on the ramps, the two spinners, the mirror's two limits, the raised lamps, the diverter, the airplane's motors, the blinder, and the flash lamps on brackets, in the bottom arch and on the back panel. Of the illumination, 21 sockets in the board have a place. Three of them, in the rear corners, lie outside the controls. The bulbs on plastics and brackets have none.

## Not applicable

The cabinet switches, the flipper buttons and the service inputs are cabinet or service devices. The TOMMY letters 1, 10, 19, 28 and 37 are in the backbox, lamps 23 and 64 in cabinet buttons, the knocker on the cabinet's floor and the relay 10 on a board.
