# The Adventures of Rocky and Bullwinkle and Friends (Data East 1993) - Spatial method and table geometry

## Frame

The frame is the table `The Adventures of Rocky and Bullwinkle and Fiends (Data East 1993) 1.0.vpx` (SHA-256 `eb8806c40a3b1102ef7ee4d706dfb322dcc39b5909ae23b0132a7888f7971fa2`). Its bounds are 0, 0 to 952, 2162. Its playfield picture is drawn edge to edge and is a photograph of a real bare board.

## Method

`tools/seeds/data-east/adventures-of-rocky-and-bullwinkle-and-friends-1993-photo-register.json` holds every read, control and check. Independent readers measured the pictures without seeing table or definition data. A second bare board, two wired undersides of two machines and the manual's drawing of the bulbs are fitted to the playfield picture through parts visible in both. `tools/playfield_register.py` leaves out every control near the part it is checking. A position is measured on one page and checked on every other page that shows the part. Six reads on the manual's drawing that miss the fit of all others by more than 0.009 are left out.

`tools/seeds/data-east/adventures-of-rocky-and-bullwinkle-and-friends-1993-geometry.json` holds the table objects used as checks, with their file hashes.

## What marks each device

| Public address | Part measured |
| --- | --- |
| lamps 17-47, 49-51, 54-64 | the window in the board; the bulb stands in a socket below it |
| lamp 52 | the two windows TRI and BALL, with one bulb below each |
| lamps 16, 53 | the raised bulbs at the ramp entrances, by cameras |
| switches 14, 31, 32, 34-36, 39-43 | the slot in which the rollover's wire stands |
| switches 17-21, 22-24 | the target's part of its bank's long slot |
| switches 25-28 | the opening in which the stand-up target stands |
| switches 44-46; solenoids 17-19 | the bumper's opening in the board |
| switches 30, 38; solenoids 20, 21 | the slot of the kicker arm |
| switches 29, 52; solenoids 5, 4 | the opening over the ball's seat |
| switch 37 | the end of the lever in the trough below the board |
| switches 33, 47, 49 | the wire gate, by cameras |
| solenoid 9 | the long slot of the log and the saw |
| solenoids 12, 13 | the hole of the diverter's shaft |
| solenoid 15 | the middle of the drop targets' slot |
| solenoids 16, 22 | the slot where the ball rests when it is struck |
| solenoid 11 | the socket holes that the manual marks with a #44 bulb |
| solenoids 25-32 | the window over the socket, or the socket's hole |

## Raised parts

`tools/seeds/data-east/adventures-of-rocky-and-bullwinkle-and-friends-1993-photo-cameras.json` holds photographs of three assembled machines. Each camera is fitted to flat parts and printed points of the playfield, and a raised part is located where the lines of sight meet. The table's object has to agree within 0.025, for every lens that the controls allow and with every read moved by the largest distance between two independent readers.

## Extrapolated positions

The left outlane's slot (switch 32, solenoid 22) and the lever of switch 37 lie outside the controls of the undersides that show them. Each is accepted because two undersides agree on it, by 0.0026 and 0.0069, and each page predicts controls held out over at least twice the distance. The report prints the figures.

## Open positions

Lamps 1-14, switches 10-13, 48 and 50, and solenoids 1, 2 and 14 keep an observed place; the report gives the reason and what would settle each. It also lists the fitted bulbs that have no place of their own.

## Not used

The table's flash lights and illumination lights are effects, not sockets. The table exchanges bumper switches 45 and 46 and lamps 16 and 53; the manual and the ROM decide.

## Not applicable

Switches 1-7, 9, 15 and 16, the flipper buttons and the service inputs are cabinet or service devices, and so are lamps 15 and 48. Solenoids 3, 6 and 7 are in the backbox, 8 is the knocker on the cabinet's floor and 10 the relay on a board. Switches 8, 51 and 53-64 and outputs 24, 33-44, 49 and 50 are unused; 23 and 45-48 are PinMAME's own.
