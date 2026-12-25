# Firepower II (Williams, 1983) - Spatial Method and Retained Table Geometry

Sources:

- Retained table `FirePower II (Williams 1983) 1.1.vpx` by Goldchicco and Apophis, SHA-256 `225acbf289239139e069886ebc1c7ba9754905a348ca2aba9f1a3822b1564eeb`, 77561856 bytes.
- Its `vpxtool git:v0.33.3` extraction: 1209 files, 82666546 bytes, manifest SHA-256 `3331a0e3d69886c1c37f68ee5895469f7352e033611fa0164206e827a9337bc9`. `gamedata.json` gives table bounds left 0, top 0, right 1000, bottom 2000.
- The table's playfield picture `images/FP2PFVPX.png`, 3000 x 6000 pixels, drawn edge to edge. It shows the inserts, the printed art and most slots and holes of the board. Two photographed bare boards fit it within 0.02. The wood under the apron shows only the ball ramp's opening and one round hole.
- The photographs described in `owner-photographs.md`. The seed names each file with its digest.

Figures 2, 4 and 5 of the manual draw the lamps, switches and coils. Their numbers name the parts; no position is taken from them.

## Method

`tools/seeds/williams/firepower-ii-1983-photo-register.json` holds every read, control and check. Twelve photographs are fitted to the playfield picture through parts visible in both. Controls on the bare boards are inserts, slots, holes and printed marks. On the assembled views they are inserts, slots and printed marks. On the wired undersides only openings in the wood are controls. Sockets, leaf switches and coils hang below the board and shift with the camera. Raised plastics and caps are never controls.

`tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking. A view that does not surround a part with controls is not listed as a check of it, except where the extrapolation rule is used, as described below.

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
| switch 49 | the weight at the end of the tilt switch's long blade | none |
| solenoid 4 | the opening of the orbit's arrow insert | `Light62` checks it, 0.013 away |
| solenoid 11 | the 22 holes that hold a socket without a diode | none |

## Sockets of the general illumination

The playfield without plastics, `from-above-1`, shows a socket or a bulb in 20 of the 22 holes. The other two, in the rear corners, show theirs on `underside-1a`. The remaining round holes hold leaf switches, a gate's hub or a post, or are empty from above and lie over a switch blade. For fourteen holes a socket read is a check in the register; the pictures do not surround the other eight sockets with controls, so their checks are the open holes of the bare boards.

## Extrapolated positions

- Switch 12: the shooter lane's slot lies to the right of the controls. Seen from above it is 0.10 outside them and from below 0.07. The two agree within 0.013, and with controls held out over more than twice those distances the fits still predict them within 0.011. A third machine's underside puts it within 0.003 of the table's slot.
- Switch 31: `from-above-1` surrounds the target with controls; on `from-above-2` it lies 0.04 outside them. The two agree within 0.005.
- Switch 49: see the next section.

## Switch 49

The tilt is a leaf switch below the board at the front left. Its contact stack stands at the front; a long blade reaches from there to the rear and to the left and ends in a round weight. The placement marks the weight, the part that moves when the board is struck.

| picture | machine | weight, px | in the frame | beyond the controls | hold-out |
| --- | --- | --- | --- | --- | --- |
| `underside-3` | advertisement 192980 | (156, 218) | (0.117, 0.862) | 0.109 | 10 held out over 0.256, worst 0.012 |
| `underside-2` | advertisement 217128 | (227, 985) | (0.118, 0.848) | 0.086 | 6 held out over 0.181, worst 0.012 |

The two machines agree within 0.0141, so the extrapolation rule of `docs/SPATIAL.md` holds. A second reader found the weight within one pixel of the first on both pictures. Leaving out any one control moves the weight by 0.005 at most on either picture; without any one of four controls on `underside-2`, or without one on `underside-3`, the hold-out no longer passes.

The two screws through the contact stack do not pass the rule. They lie farther outside the controls, at (0.200, 0.914) on `underside-3` and (0.178, 0.898) on `underside-2`, 0.027 apart. The stack therefore has only a rough place, about 0.07 of the board's width to the right of the weight and 0.05 of its length nearer the player.

The first machine, of post 8369111, shows the same switch on two pictures. It is no check: with 8 and 7 controls neither picture can hold any out over the distance, and the two put the same weight 0.03 apart, at (0.078, 0.886) and (0.112, 0.879).

The weight hangs below the board, so its place depends a little on the camera's angle. The table draws nothing for this switch, and its playfield picture shows no hole or slot in the wood there.

## Not used

- `Left edge hole 2` and `left edge hole 4` on `underside-1b` are no controls: the first read lies on the switch, the second at the picture's corner. The ramp corner and the bonus-holdover insert on `underside-3` lie on a metal edge and are no controls either.
- The large wire hole near the front of the board is not on the playfield picture.

## Not applicable

Lamps 1-5 and 40 are backbox lamps; 61-64 are unused. Switches 1-8 and the service inputs are cabinet or service devices; 21 and 50-64 are unused; 13 is PinMAME's copy of the right flipper button.
