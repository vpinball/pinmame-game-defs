# Williams Barracora (game 510) - Spatial method and retained table geometry

Sources:

- Retained community table `Barracora (Williams 1981) v3.0.5.vpx`, SHA-256 `b7f6151adf43fdc7d4bc131cee32a13795f826c4a624ffdb32e2d4306ba18059`, 247255040 bytes, at `external:pinmame-vpx-sources/williams/barracora-1981/uncle-paulie-3.0.5/`. Downloaded from `https://vpuniverse.com/files/file/12694-barracora-williams-1981/`; `retention.json` beside it records the download.
- Its vpxtool (git:v0.33.3) extraction `extracted-vpxtool`: 3124 files, 323991790 bytes, manifest SHA-256 `5a7b57cf2443740f94ae2508c9742dfcdc2b1962f5e4da2e7fccfc18c527af04`. `gamedata.json` gives table bounds left 0, top 0, right 952, bottom 1974.
- The table's playfield picture `images/Playfield.webp`, 3584 x 7433 pixels, drawn edge to edge. It shows the inserts, drilled holes, slots and screw holes, and the wood that the apron covers.
- The table's script says of the picture: "Redbone created the playfield graphics (from a poor scan off of classic playfields)" and "Thanks to Redbone for creating the playfield from online images". It is a drawing, not a scan. Three photographed bare boards fit it with median differences of 0.0017 to 0.0023, over 157 to 183 controls each.
- The photographs under `external:pinmame-manuals/by-machine/williams.barracora.1981/photos/` and the native scans of the booklet's Figures 2 and 3 (PDF pages 10 and 12) under `register-pages/`. The seed names each file with its digest.

## Method

`tools/seeds/williams/barracora-1981-photo-register.json` holds every read, control and check. Independent readers measured the pictures without seeing table or definition data. Sixteen views are fitted to the playfield picture through parts visible in both: three bare boards (two of them side by side in one photograph, the left one a reproduction with a Mirco Playfields mark), two views of one wired underside and three of another, assembled playfields, and the booklet's figures. `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking.

A part that is itself the outermost control of a view cannot be checked on that view: without it, the fit has to extrapolate to it. Such views are not listed as checks of the part. This leaves out 75 checks. Two of them would lie beyond the limit: switch 23 on `underside-from-front` (0.0354) and switch 24 on `second-underside-front` (0.0623). Both parts are confirmed on views that enclose them.

`tools/seeds/williams/barracora-1981-spatial.json` holds the table objects, their file hashes and their points. Coordinates are x = raw_x / 952 and y = raw_y / 1974, rounded to six decimals. A position that bears an object's name takes that object's coordinate, because the register confirms it. Every other position is the register's own measurement, to three decimals.

## What marks each device

| Public address | Part measured | Table object |
|---|---|---|
| switches 9, 16-19, 23, 24, 31, 32 | the rollover's slot | `sw9`, `sw16` ... `sw32` |
| switches 10, 11; solenoids 13, 14 | the eject hole | `sw10`, `sw11` |
| solenoid 17 | the middle of the bare wood ring on the lane side of the upper eject hole, on the playfield picture and two bare boards; the gate's flap ends above it on three photographs of two assembled machines, outside their controls | `Gate1` |
| switch 12, solenoid 11 | the drain end of the long opening below the apron, on the playfield picture and two bare boards | `Drain` checks it |
| switches 13, 14 | the end of the ramp switch's wire that dips into the long opening below the apron, seen on both views of an underside and at the leaders of Figure 3 | `SlotLeft`, `SlotCenter` check them |
| switch 15 | the tip of the long thin wire at the opening's shooter end, on two undersides and at Figure 3's leader | `BallRelease` checks it |
| solenoid 12 | the thrower's arm where it enters the opening, on two undersides | `BallRelease` checks it |
| switches 20, 21, 22; solenoids 18, 19, 20 | the left, right and bottom jet bumper | `Bumper1`, `Bumper2`, `Bumper3` |
| switch 25 | the hole through which the spinner's crank reaches its leaf switch | `SpinnerRod` checks it |
| switch 26 | the hole of the right turnaround's gate rod | `Gate4Rod` checks it |
| switches 27, 28, 33 | the slot of the bull's-eye target | `sw27`, `sw28`, `sw33` |
| switches 29, 30; solenoids 21, 22 | the slot of the left and right kicker arm | none |
| switch 36 | the contact of the tilt below the board, on both undersides and at Figure 3's leader | none |
| switches 37-40 | the hole behind the rubber, where the leaf switch stands; Figure 3's leaders end there | `LeafSwitch_37` ... `LeafSwitch_40` check them |
| switches 41-48, solenoids 1-8 | the target in its slot on two assembled playfields; the contacts and coils are on the banks below the board | `sw41p` ... `sw48p` |
| solenoids 9, 10 | the bank's long slot in the board | none |
| lamps 7-64 | the insert's opening in the board; the bulb stands in a socket below it | `l7` ... `l64` check it; they show no bulb and place nothing |

The outhole is placed where a drained ball rests. The blade of its switch hangs below the board; on both views of one underside its tip lies 0.03 to 0.04 to the right of that point, and on another underside at it. The blade is not listed as a check.

The coil of 11 stands above the board. Figure 2's leader ends on a coil seen through the window right of the outhole in the apron, and neither underside shows one there; its two red wires pass through the big round hole. The record places 11 on the outhole, where its arm strikes the ball.

Figure 3 numbers the top lanes 17, 18 and 19 from left to right.

## Not used

- The older Dids666 table supplies its embedded script only. No coordinate comes from it.
- Figure 2's leaders 13 and 17 are too faint at their ends to measure.

## General illumination

The strings have no controller address of their own, no source prints a socket count, and their bulbs are not placed.

## Not applicable

Lamps 1-6 are backbox insert-board lamps (`insert-board.md`, `lamp-wiring.md`); 65-96 are unused. Switches 1-8, the cabinet flipper buttons and the service inputs are cabinet or service devices; 49-64 are unused; 34 and 35 are PinMAME's copies of the flipper buttons. Solenoids 15 (bell) and 16 (coin lockout) are in the cabinet, 23, 24 and 51-60 are unused, 25 is the game-on relay on the driver board, and 45-48 are PinMAME's fabricated flipper outputs.
