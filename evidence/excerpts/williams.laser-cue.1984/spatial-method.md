# Laser Cue (Williams, 1984) - Spatial Method and Retained Table Geometry

Sources:

- Retained table `Laser Cue (Williams 1984) 3.0.2.vpx` by UnclePaulie, SHA-256 `8f8ed8818b1a6bcb7f730cfab61223e0e4a6eff56653701515fdce3dac8339f2`, 259293184 bytes, downloaded from https://vpuniverse.com/files/file/12912-laser-cue-williams-1984/.
- Its `vpxtool git:v0.33.3` extraction `extracted-vpxtool`: 3292 files, 318899548 bytes, manifest SHA-256 `71677d425b03a92fa512c125dee9129a03359a95bdf60bf58dbbe6700804e5ce`. Embedded `script.vbs` SHA-256 `b6d50648b4599317e67a88e83c5e1f941dd44e781bc1d350dcdcc5bc9d719fdb`. `gamedata.json` gives table bounds left 0, top 0, right 952.941, bottom 1976.471.
- The table's playfield picture `images/Playfield.webp`, 3584 x 7433 pixels, drawn edge to edge. Its script says "Redbone created the playfield graphics (from a relatively weak image off of web)". It is a drawing. It shows the inserts, the lane slots, the printed rings, the outhole opening and most screw holes; slots under plastics and lamp holes are painted over with wood.
- The photographs described in `owner-photographs.md` and `photographs.md`. The seed names each file with its digest.

The manual has no location drawing.

## Method

`tools/seeds/williams/laser-cue-1984-photo-register.json` holds every read, control and check. Independent readers measured the pictures without seeing table or definition data. Thirteen views are fitted to the playfield picture through parts visible in both. Controls are inserts, lane slots, printed marks, the corners of the outhole opening, corners and notches of the board, and small holes in the bare wood. On the three wired undersides only parts in the plane of the board are controls: corners, notches, slots, holes and openings without a socket. Sockets, leaf switches and coils hang below it and shift with the camera. Raised plastics and caps are never controls.

A small hole counts as a control when it and one drawn hole are each other's nearest within 0.008 and no second drawn hole lies within 0.015. `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking.

A part that is itself the outermost control of a view cannot be checked on that view: without it, the fit has to extrapolate to it. Such views are not listed as checks of the part.

`tools/seeds/williams/laser-cue-1984-spatial.json` holds the table objects, their file hashes and their points. Coordinates are x = raw_x / 952.941 and y = raw_y / 1976.471, rounded to six decimals. A position that bears an object's name takes that object's coordinate, because the register confirms it. Every other position is the register's own measurement, to three decimals.

## What marks each device

| Public address | Part measured | Table object |
|---|---|---|
| switches 10, 11, 12, 28-31 | the rollover's slot | `sw10` ... `sw31` |
| switch 9, solenoid 1 | the middle of the slanted outhole opening, on the playfield picture and both bare boards | `Drain` checks it, 0.027 away |
| switches 17, 18, 19; solenoids 20, 19, 18 | the jet bumper | `Bumper1`, `Bumper2`, `Bumper3` |
| switches 20-23, 38, 39, 40 | the target's short slot, on both bare boards | `sw20` ... `sw40` |
| switches 25, 26, 27 | the target where it meets the edge of the long slot, or the lower rim of its face: E on three machines, C and U on two of them | `sw25`, `sw26`, `sw27` |
| switches 33-37, solenoids 2-6 | the drop target in the bank's slot, up on one machine and down on another | `sw33p` ... `sw37p` |
| solenoid 7 | the middle of the bank's slot | none |
| switches 15, 16, 42 | the round hole behind the rubber, on both bare boards; an underside shows the leaf switch at each | `LeafSensor_15`, `_16`, `_42` check them |
| switch 41, solenoid 17 | the slot of the kicker arm, on both bare boards | `Sling2` checks it |
| switch 24 | the hole behind the left wedge insert, on both bare boards; the blade of the long leaf switch ends at it on an underside | none; the table's spinner `sw24` stands 0.04 to its left |
| switch 32 | the foot of the weighted leaf switch, between its two screws, on two undersides; on the first underside its rear screw is read | none |
| lamps 7-64 | the insert's opening in the board; the bulb stands in a socket below it | `bulb7` ... `bulb64` check them |
| solenoid 11 | 28 lamp holes on the bare boards, 21 of them also as sockets on the undersides, and the three jet bumpers with a lamp in the cap | `Bulb_Prim_001` ... `Bulb_Prim_028` check the holes |

The leaf switches of 25-27 hang behind their targets. Two of the three stacks are visible on the undersides, up to 0.02 from the faces, and are not listed as checks.

## Not used

- Reads that turned out to belong to another part were dropped, not moved. The one named `target slot 8` on `bare-board-b` lies at the slot beside the insert L on the left and is used under that name.
- Two reads of leaf switches lie nearer to a neighbouring lamp hole than to their own and are not listed as checks: the left kicker's front leaf on `underside-1` and the leaf switch of 16 on `underside-3`.
- Corners that the readers marked as unclear are not controls, except the rear corners and the front left corner of the undersides, which fit within 0.01.

## Not applicable

Lamps 1-6 are backbox lamps; 65-96 are unused. Switches 1-8, the cabinet flipper buttons and the service inputs are cabinet or service devices; 13, 14 and 44-64 are unused; 43 is PinMAME's copy of the right flipper button. Solenoids 14 (bell), 15 (knocker) and 16 (coin lockout) are in the cabinet; 8-10, 12, 13, 21-24 and 51-60 are unused; 25 is the game-on relay on the driver board; 45-48 are PinMAME's fabricated flipper outputs.
