# Last Action Hero (Data East 1993) - Spatial method and table geometry

## Frame

The frame is the table `Last Action Hero (Data East 1993) VPW v1.1.vpx` (SHA-256 `0a1e3fcfc652086003106fb22290ec54166dd5121f8d405f4a3cd2389d59b173`). Its bounds are 0, 0 to 952, 2162. Its playfield is a mesh with the picture of a real board on it. `render_playfield.py`, kept with the pictures, draws that mesh from straight above.

## Method

`tools/seeds/data-east/last-action-hero-1993-photo-register.json` holds every read, control and check. Independent readers measured the pictures without seeing table or definition data. One machine's board stripped bare, the same board before the work from above, two machines' wired undersides and the manual's three location drawings are fitted to the table's picture through parts visible in both. `tools/playfield_register.py` leaves out every control near the part it is checking. A position is measured on one page and checked on every other page that shows the part. Lamp 46's read on the manual's lamp drawing misses the fit of all others by 0.020 and is left out.

`tools/seeds/data-east/last-action-hero-1993-geometry.json` holds the table objects used as checks, with their file hashes.

## What marks each device

| Public address | Part measured |
| --- | --- |
| lamps 1-5, 9-22, 24-30, 32-39, 41, 42, 44-47, 49, 55 | the window in the board; the bulb stands in a socket below it |
| lamps 31, 40, 43 | the two windows that the address lights, with one bulb below each |
| lamps 6-8, switches 33-35, solenoids 17-19 | the bumper's opening in the board |
| switches 16, 24, 28-30, 38, 39, 41-44, 48, 55; solenoids 3, 22 | the slot in which the rollover's wire stands |
| switches 36, 37; solenoids 20, 21 | the slot of the kicker arm |
| switches 31, 47, 57, 58; solenoids 5, 6, 15 | the opening through which the ball drops in |
| switches 25-27, 40, 56 | the target's face where it stands in the board |
| switches 19, 54; solenoid 13 | the middle of the drop targets' slot |
| solenoid 12 | the hole of the diverter's shaft |
| solenoid 14 | the opening for the crane's shaft |
| solenoid 11 | the socket holes of the general illumination |
| solenoids 26, 29, 30 | the windows over the flash lamps |
| solenoid 32 | the hole with the flash lamp's socket beside the printed 8R |

## Extrapolated positions

The slots of switches 43 and 44, the outlanes' rollovers, lie outside the controls of the pages that show them. Each is accepted because the undersides agree on it and each page predicts controls held out over at least twice the distance. The report prints the figures.

## Open positions

The report gives the reason for each open position and what would settle it. They are the trough, four of the five drop targets, the switches on the ramps and in the left lock, the cat's target, the spinner, the crane's two limits, the raised lamps and the seven on the card holder, the left lock's coil, the magnets' numbering, and the two raised flash lamps. The crane lock's coil and the two flash lamps in the crane's cab move with the boom and have no place.

## Not used

The table's lamps and flash lights are light-map effects, not sockets.

## Not applicable

The cabinet switches, the flipper buttons and the service inputs are cabinet or service devices. Flash drives 1R and 7R are in the backbox and its topper, the knocker on the cabinet's floor and the relay 10 on a board.
