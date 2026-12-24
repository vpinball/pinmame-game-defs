# Alien Poker (Williams, 1980) - Spatial Method and Retained Table Geometry

Sources:

- Retained table `Alien Poker (Williams 1980).vpx` 1.0.1 by JPSalas, SHA-256 `0d3d61ba86415cd68b97e03bc6f52038a96906fae106bb3315f43f19577361e2`, 16093184 bytes.
- Its `vpxtool git:v0.33.3` extraction: 748 files, 21693281 bytes, manifest SHA-256 `c35dcc798caf34769c3f525d4a0a10bc2c554f7cfb1eb410e7b19703706b3c16`. `gamedata.json` gives table bounds left 0, top 0, right 952, bottom 1974.
- The table's playfield picture `images/pf.png`, 1975 x 4096 pixels, drawn edge to edge. It shows the inserts, the slots, the printed marks and most holes of the board. Two photographed bare boards fit it within 0.012. The bare wood under the apron has none of its holes in the picture.
- The photographs described in `owner-photographs.md`. The seed names each file with its digest.

Figure 4 of the booklet draws the switches. Its dashed 9, 31 and 43 are remote labels and give no position.

## Method

`tools/seeds/williams/alien-poker-1980-photo-register.json` holds every read, control and check. Eleven photographs are fitted to the playfield picture through parts visible in both. Controls on the bare boards are inserts, slots, printed marks and small holes in the wood. On the wired undersides only parts in the plane of the board are controls: slots, saucers, the round openings behind the lamp sockets and the holes of the two wire ball guides around the Shoot Again insert. Sockets, leaf switches and coils hang below the board and shift with the camera. On the assembled views the controls are inserts, slots and printed marks. Raised plastics and caps are never controls.

A small hole counts as a control when it and one drawn hole are each other's nearest within 0.008 and no second drawn hole lies within 0.015. `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking. A view that does not surround a part with controls is not listed as a check of it.

`tools/seeds/williams/alien-poker-1980-spatial.json` holds the table objects, their file hashes and their points. Coordinates are x = raw_x / 952 and y = raw_y / 1974, rounded to six decimals. A position that bears an object's name takes that object's coordinate, because the register confirms it. Every other position is the register's own measurement, to three decimals.

## What marks each device

| Public address | Part measured | Table object |
|---|---|---|
| switches 11, 12, 23, 24, 25, 27, 32 | the rollover's slot | `sw11` ... `sw32` |
| switches 15, 22, 29; solenoids 2, 15, 3 | the saucer | `sw15`, `sw22`, `sw29` |
| switches 36, 35, 37, 38; solenoids 19, 17, 18, 20; lamps 29, 30, 32, 31 | the jet bumper | `Bumper1`, `Bumper2`, `Bumper3`, `Bumper4` |
| switches 14, 16, 20, 30 | the standup target's slot | `sw14`, `sw16`, `sw20`, `sw30` |
| switches 10, 18, 26, 34, 42; solenoids 8, 7, 6, 5, 4 | the drop target in the bank's slot, on three machines | `sw10` ... `sw42` |
| solenoid 21 | the middle of the bank's slot | none; the target Q stands 0.003 away |
| switches 19, 21, 28, 33, 39, 40 | the round hole behind the rubber where the leaf switch stands; `underside-1` shows the switch of 33, 39 and 40 within 0.01 of it | the walls `sw19` ... `sw40` check them, up to 0.019 away |
| switch 41 | the notch behind the middle of the bank's slot, with the leaf switch on `underside-1` | `sw41` checks it |
| switch 13, solenoid 22 | the slot of the kicker arm | `LeftSlingshot` checks it, 0.015 away |
| switch 17 | the hole that the blade of the spinner's switch reaches | none; the table's spinner stands 0.035 to its left |
| switch 9, solenoid 1 | the middle of the slanted outhole opening on both bare boards | none |
| lamp 56 | the round hole near the left end of the apron on both bare boards | none; the table's `l56` stands elsewhere |
| switch 31 | the middle between the two screws of the foot of the weighted leaf switch, on two undersides | none |
| lamps 1-26, 28, 33-48 | the insert's opening in the board | `l1` ... `l48`, with `l18a` and `l37a` for the second lamps of 18 and 37 |
| lamp 27 | the round hole inside the outlined octagon | `l27` |

## Extrapolated positions

No control of the playfield picture lies in front of the outhole, the credits hole or the tilt switch, because the picture has no features in the wood under the apron. Each is measured on photographs of two different boards. The two agree within 0.003 for the outhole, 0.002 for the credits hole and 0.005 for the tilt switch, and with controls held out over more than twice the distance each fit still predicts them within 0.012. The third underside puts the foot of the tilt switch at (0.503, 0.903), but only one of its two screws is in view there, so it is not listed as a check.

## Not used

- The read of the centre bumper on `bare-board-a-middle` lies at the bottom bumper; the read of the Club Ace lamp's socket on `underside-2` lies at another socket. Both were dropped, not moved.
- The reads of insert openings that are half hidden by a socket on the undersides are not controls.
- `underside-4` does not measure the tilt switch, which looks loose there.

## Not applicable

Lamps 50-55 and 57-64 are backbox lamps; 49 is unused. Switches 1-8 and the service inputs are cabinet or service devices; 44-64 are unused; 43 is PinMAME's copy of the right flipper button. Solenoids 9-13 are sound lines, 14 (knocker) and 16 (coin lockout) are in the cabinet, 23 is the game-on relay on the driver board and 45-48 are PinMAME's fabricated flipper states.
