# WWF Royal Rumble: spatial method and retained table geometry

## Frame

The frame is the table VPU 7733, version 2.0.3 (SHA-256 `11766cd5ed1577a21d55e656b95f1a7d856be5f8da2c5ae739c06e50a8c7e438`, extraction manifest `a840532009b5c518e4ef5fe9780875297b37ecf70baee5a34ac187a4c387e1c2`). Its bounds are 0, 0 to 1093, 2162. Its picture `Playfield.png` is drawn edge to edge and is a photograph of a real bare board. The raised ring has a picture of its own, `wwfup.png`, which the table lays over the whole playfield.

## Method

`tools/seeds/data-east/wwf-royal-rumble-1994-photo-register.json` holds every read, control and check. Independent readers measured the pictures without seeing table or definition data. Photographs of bare boards, assembled playfields and wired undersides are fitted to the playfield picture through parts visible in both. `tools/playfield_register.py` leaves out every control near the part it is checking. A position is measured on one page and checked on every other page that shows the part.

`tools/seeds/data-east/wwf-royal-rumble-1994-geometry.json` holds the table objects used as checks, with their file hashes.

## What marks each device

| Public address | Part measured |
| --- | --- |
| lamps 1-12, 14, 17-26, 29-44, 46, 59, 60, 64 | the window in the board; the bulb stands in a socket below it |
| lamp 28 | two outlane windows, with one bulb below each |
| lamps 49-51, 55, 56 | the window in the ring's board |
| lamps 47, 57, 58 | raised lamps, by cameras |
| switches 49, 50, 51; solenoids 17, 18, 19; lamps 61, 62, 63 | the left, front and rear right bumper |
| switches 16-18, 25, 26, 29, 45, 46, 52-56 | the slot in which the rollover's wire stands |
| switches 21-24, 30-38 | the target's face, or the drop target's place in its slot |
| switches 19, 27; solenoids 20, 21 | the slot of the kicker arm |
| switches 20, 40; solenoids 5, 6 | the opening over the ball's seat |
| switch 39 | the scoop's opening, from which the ball runs over the switch in the trough below |
| switch 28; solenoid 4 | the ejector's opening in the ring's board |
| solenoids 7, 9 | a target in the middle of the bank that the coil lifts |
| solenoid 3 | the shooter lane's slot, where the ball rests |
| solenoid 22 | the hole of the diverter's shaft in the ring's board |
| solenoids 25-32 | the window over the socket, or the socket's hole |
| solenoid 11 | the holes of the illumination sockets in the board |

## The raised ring

The ring's board is measured on its own photographs. Where it stands over the playfield is the table's: the picture `wwfup.png`. The cameras of one assembled machine and the manual's parts drawing confirm it: the middle belt, the logo, the triangle and the tip of the EXIT arrow agree within 0.025 for every lens and read that the photographs allow.

## Raised lamps

`tools/seeds/data-east/wwf-royal-rumble-1994-photo-cameras.json` holds the photographs of one assembled machine. Each camera is fitted to flat parts of the playfield, and a raised part is located where the lines of sight meet. The table's cap has to agree within 0.025. That has to hold for every lens that the controls allow, and with every read moved by the largest distance between two independent readers, each in the direction that hurts most. Lamps 47, 57 and 58 pass. Lamp 52 agrees as read but fails when its reads are moved. The table has 53 and 54 at other places, and 45 lies outside the cameras' controls.

## Extrapolated positions

These positions lie outside the controls of the pages that show them: the illumination holes `hole-3`, `hole-16`, `hole-32` and `hole-34`, the flash lamp's `hole-15`, the slots of switches 16 and 46, and targets 36, 37 and 38. Each is accepted because two pages agree on it, by at most 0.012, and each page predicts controls held out over at least twice the distance. The report prints the figures.

## Open positions

Switches 9-15, 41-44, 47 and 58, solenoids 1, 2, 12 and 13, and lamps 13, 45, 48, 52, 53 and 54 keep an observed place; the report gives the reason and what would settle each.

## Not used

- The tables' flash lights and illumination lights are effects, not sockets.
- Both tables exchange the front and the rear right bumper's addresses, and lamp 17 and drive 2R.

## Not applicable

Switches 1-8 and 62-64, the flipper buttons and the service inputs are cabinet or service devices. Lamps 15, 16 and 27 are on the cabinet. Solenoid 8 is the knocker and 16 the shaker motor, both in the cabinet; 10 is the relay on the PPB Board; 14, 15, 24, 33-36, 49 and 50 are unfitted; 37-44 are the printer's data lines; 45-48 are PinMAME's fabricated flipper outputs.
