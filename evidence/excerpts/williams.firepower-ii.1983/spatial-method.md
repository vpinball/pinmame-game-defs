# Firepower II (Williams, 1983) - Spatial Method and Retained Table Geometry

Sources:

- Retained table `FirePower II (Williams 1983) 1.1.vpx` by Goldchicco and Apophis, SHA-256 `225acbf289239139e069886ebc1c7ba9754905a348ca2aba9f1a3822b1564eeb`, 77561856 bytes.
- Its `vpxtool git:v0.33.3` extraction: 1209 files, 82666546 bytes, manifest SHA-256 `3331a0e3d69886c1c37f68ee5895469f7352e033611fa0164206e827a9337bc9`. `gamedata.json` gives table bounds left 0, top 0, right 1000, bottom 2000.
- The table's playfield picture `images/FP2PFVPX.png`, 3000 x 6000 pixels, drawn edge to edge. It shows the inserts, the printed art and most slots and holes of the board. Two photographed bare boards fit it within 0.02. The wood under the apron shows only the ball ramp's opening and one round hole.
- The photographs described in `owner-photographs.md`. The seed names each file with its digest.

Figures 2, 4 and 5 of the manual draw the lamps, switches and coils. Their numbers name the parts; no position is taken from them.

## Method

`tools/seeds/williams/firepower-ii-1983-photo-register.json` holds every read, control and check. Twelve photographs are fitted to the playfield picture through parts visible in both. Controls on the bare boards are inserts, slots, holes and printed marks. On the assembled views they are inserts, slots and printed marks. On the wired undersides only openings in the wood are controls. Sockets, leaf switches and coils hang below the board and shift with the camera. Raised plastics and caps are never controls.

`tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking. A view that does not surround a part with controls is not listed as a check of it, except for the open position named below.

`tools/seeds/williams/firepower-ii-1983-spatial.json` holds the table objects, their file hashes and their points. Coordinates are x = raw_x / 1000 and y = raw_y / 2000, rounded to six decimals. A position that bears an object's name takes that object's coordinate, because the register confirms it. Every other position is the register's own measurement, to three decimals.

## What marks each device

| Public address | Part measured | Table object |
|---|---|---|
| switches 34-39, 45, 46 | the rollover's slot | `sw34` ... `sw46` |
| switch 12 | the slot in the shooter lane | `sw12` |
| switch 23, solenoid 3 | the saucer | `sw23` |
| switch 24 | the slot of the release target | `sw24` |
| switches 25-33 | the standup target from above; the contact stacks of 25-28, 32 and 33 on an underside lie within 0.03 of it | `sw25` ... `sw33` |
| switches 43, 42, 44, 41; solenoids 21, 20, 22, 19; lamps 43, 42, 44, 41 | the jet bumper | `Bumper1`, `Bumper2`, `Bumper3`, `Bumper4` |
| switches 16, 17, 20, 22 | the hole behind the rubber where the leaf switch stands | the walls `sw16` ... `sw22` check them, up to 0.021 away |
| switches 14, 15 | the round hole at the left edge and the one at the right side where the long blade of the ramp gate's switch ends | none |
| switch 18 | the round hole at the tip of the rear left island where the blade of the spinner's switch ends | none; the table's spinner hangs across the lane, 0.039 away |
| switch 19 | the hole of the rear left island where the blade of the entry gate's switch ends | none |
| switch 40 | the hole of the exit gate's hub | none |
| switch 9, solenoid 1 | the left end of the ball ramp's opening | `Drain` checks it, 0.012 away |
| switch 10, solenoid 2 | the right end of the ball ramp's opening | `BallRelease` checks it |
| switch 11 | the second ball in the ramp on one underside, the middle wire on another | none |
| switches 47, 48; solenoids 17, 18 | the slot of the kicker arm | `LeftSlingShot` and `RightSlingShot` check them, up to 0.026 away |
| lamps 6-39, 45-60 | the insert's opening in the board | `L6` ... `L60` |
| solenoid 4 | the opening of the orbit's arrow insert | `Light62` checks it, 0.013 away |
| solenoid 11 | the 22 holes that hold a socket without a diode | none |

## Sockets of the general illumination

The playfield without plastics, `from-above-1`, shows a socket or a bulb in 20 of the 22 holes. The other two, in the rear corners, show theirs on `underside-1a`. The remaining round holes hold leaf switches, a gate's hub or a post, or are empty from above and lie over a switch blade. For fourteen holes a socket read is a check in the register; the pictures do not surround the other eight sockets with controls, so their checks are the open holes of the bare boards.

## Extrapolated positions

- Switch 12: the shooter lane's slot lies to the right of the controls. Seen from above it is 0.10 outside them and from below 0.07. The two agree within 0.013, and with controls held out over more than twice those distances the fits still predict them within 0.011. A third machine's underside puts it within 0.003 of the table's slot.
- Switch 31: `from-above-1` surrounds the target with controls; on `from-above-2` it lies 0.04 outside them. The two agree within 0.005.

## Open position

Switch 49, the tilt switch, stands below the board at the front left, where the playfield picture shows nothing in the wood. All four pictures of it on three machines read the two screws of its contact stack outside their controls: (0.188, 0.921), (0.229, 0.916), (0.178, 0.898) and (0.200, 0.914). The screws stand off the board, so they shift with the camera; the foot itself is hidden or cut off on three of the four. The extrapolation rule of `docs/SPATIAL.md` fails. The two pictures of the first machine have no controls to hold out over twice the distance, the second machine's fit misses its held-out controls by up to 0.10, and the second and third machines disagree by 0.027. The placement stays `observed`.

## Not used

- `Left edge hole 2` and `left edge hole 4` on `underside-1b` are no controls: the first read lies on the switch, the second at the picture's corner. The ramp corner and the bonus-holdover insert on `underside-3` lie on a metal edge and are no controls either.
- The large wire hole near the front of the board is not on the playfield picture.

## Not applicable

Lamps 1-5 and 40 are backbox lamps; 61-64 are unused. Switches 1-8 and the service inputs are cabinet or service devices; 21 and 50-64 are unused; 13 is PinMAME's copy of the right flipper button.
