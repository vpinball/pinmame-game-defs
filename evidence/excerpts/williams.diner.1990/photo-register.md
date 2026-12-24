# Diner playfield positions from pictures

The retained table's playfield picture, `DinerPF.png` (2048 × 4117 pixels), is a flat scan of the bare playfield with its drilled holes cut out. It fills the table from edge to edge, so a pixel divided by the picture's size is a table coordinate. Six photographs of three playfields are fitted to it with homographies. A reader who had the pictures but not the table data read every point. The reads, controls and checks are in `tools/seeds/williams/diner-1990-photo-register.json`; `tools/playfield_register.py` evaluates them. No check may miss by more than 0.0125 normalized, and every position lies inside the controls of at least one photograph that confirms it.

| Picture | What it shows | Controls | Largest leave-one-out error |
| --- | --- | ---: | ---: |
| `DinerPF.png` | The scan: artwork, inserts, slots and drilled holes | frame | |
| `bare-7513351.jpg`, Pinside post 7513351 | A bare board, all of it | 47 | 0.0096 |
| `bare-5712174.jpg`, Pinside post 5712174 | Another bare board | 21, rear half only | 0.0116 |
| `stripped-7513398-upper.jpg`, `-middle`, `-lower`, `-front`, Pinside post 7513398 | One playfield without ramps, plastics and rubbers, with its posts, bumpers and bulbs | 16, 29, 30, 25 | 0.0103, 0.0145, 0.0071, 0.0093 |
| `underside-8353870.jpg`, Pinside post 8353870 | A wired underside from the front edge, used only to identify sockets | 25 | 0.016 |

The controls are inserts and lane slots, each at the coordinate of its table object, and on the first bare board also corners of the printed area and drilled holes in the rear corners, each at its place on the scan. Left out as controls: the round jet bumpers, which stand above the board; the customers' plates, because the table's light is in the cutout behind the plate; the second bare board's front half, which its lens bends by up to 0.04; and inserts whose window the reader and the table centre differently by about 0.01.

## General illumination

The four stripped photographs show white frosted bulbs in open sockets. None of them is a matrix lamp: the Lamp-Matrix Table's 64 lamps are all accounted for by inserts, the jukebox, the cash register, the E-A-T sign and the clock. None is a flashlamp: those are clear #89 or #906 bulbs. Each stands in a hole that the scan or a bare board shows.

| Place | Sockets | x, y |
| --- | ---: | --- |
| Lane guides beside the slots E, A, T | 3 | (0.313, 0.142), (0.417, 0.136), (0.518, 0.130) |
| Jet bumpers | 3 | (0.402, 0.243), (0.618, 0.231), (0.526, 0.327) |
| Strip along the left side | 4 | (0.063, 0.334), (0.107, 0.373), (0.070, 0.445), (0.071, 0.508) |
| Right lane, behind TOP 5 | 1 | (0.869, 0.159) |
| Pocket beside the right ramp | 2 | (0.869, 0.248), (0.823, 0.286) |
| Plate in front of the lower bumper | 2 | (0.469, 0.364), (0.521, 0.378) |
| Right side, behind and in front of the Today's Special hole | 2 | (0.850, 0.424), (0.864, 0.575) |
| Slingshots | 4 | (0.204, 0.711), (0.237, 0.757), (0.727, 0.711), (0.695, 0.757) |
| Return-lane guides | 2 | (0.176, 0.799), (0.751, 0.799) |

On the underside, open sockets with yellow or white-yellow wires hang under seven of these places: both right-side holes, the four slingshot bulbs and the right return-lane guide. They lie within 0.03 of the measured places. That photograph is taken at a slant and the sockets hang below the board, so it identifies the sockets and does not measure them. The harness hides the rest.

Nine of the table's 28 lights have no socket near them: GI7 and GI8 beside the plate, GI9, GI13, GI17 and GI20 along the left side, GI21 on the right side, and GI24 and GI25 behind the flippers. The four left-side sockets were matched to the nearest numbers.

Still open: the stripped photograph shows one bulb in a bracket beside the upper left eject and one in the rear right corner. Their feet are hidden, and a raised bulb shifts by up to 0.03 in that view. The lit photograph `assembled-lit-5712174.jpg` shows two more bulbs burning beside the cup, near the back panel. No picture shows where these are mounted.

## DINE-TIME flashlamp

The solenoid drawing prints `8C` on the Collect Dine-Time arrow. On the underside a long clear bulb with orange-red and black wires lies at (0.623, 0.434), under that arrow, whose window is centred at (0.619, 0.436). In this part of the underside the fit misses the neighbouring lamp sockets by up to 0.026, so the placement is the insert's measured centre, not the bulb's.

## Raised parts

A trial fitted six photographs of assembled machines with free cameras and free heights. It put the cash-register windows, the four flasher domes and the covers of switches 27 and 28 within 0.03 of their table objects, and the cover of switch 36 0.07 from its trigger. The parts at the rear moved by up to 0.09 when the prototype photograph was left out, so the trial validates nothing.
