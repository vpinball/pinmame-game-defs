# Space Shuttle (Williams, 1984) - Spatial Method and Retained Table Geometry

Sources:

- Retained table `Space Shuttle (Williams 1984).vpx` by bord, SHA-256 `e32d28e331c44aff2ad829d5395d35051d25d72e9dbc6fbfc735c64dc2ff4bcd`, 211595264 bytes.
- Its `vpxtool git:v0.33.3` extraction `extracted-vpxtool`: 1487 files, 293591375 bytes, manifest SHA-256 `6c6d5a62e75f9258c7285cf4cf44e06134b28a334e70853d48e502c45e0e1c56`. `gamedata.json` gives table bounds left 0, top 0, right 952.9412, bottom 1976.471.
- The table's image `images/space shuttle nos pf 150dpi.png`, 2160 x 4096 pixels: a scan of an unused playfield with the table's lighting baked in, drawn edge to edge. The reader had a brightened copy of the same size.
- The photographs described in `owner-photographs.md`. The seeds name each file with its digest.
- The manual's Switch, Solenoid and Lamp Location Diagrams (`location-parts-lists.md`) and wire colours say which device a part is. They are not measured.

## Flat parts

`tools/seeds/williams/space-shuttle-1984-photo-register.json` holds every read, control and check. Eight photographs are fitted to the playfield picture through parts visible in both: a bare board from above and from below, a second, sanded board from above, and the wired undersides of four machines, one of them in two halves. Each part is measured on one page and checked on every other page that shows it. `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking.

`tools/seeds/williams/space-shuttle-1984-geometry.json` holds the table objects used as further checks. No coordinate is taken from the table.

| Public address | Part measured |
|---|---|
| switches 13, 14, 15, 28-31, 36 | the rollover's slot |
| switch 9 | the tip of the flat lever over the lower left end of the ball trough's slot, on two undersides |
| switches 10, 11, 12 | the actuator wire of each trough microswitch in the slot |
| switches 16, 24; solenoids 3, 4 | the eject hole |
| switches 17-19, 21-23 | the standup target at the board, on the sanded board; its leaf switch on the undersides checks it |
| switch 20, solenoid 5 | the slot of the single drop target |
| switches 25-27, solenoids 19-21, lamps 25-27 | the printed ring of the jet bumper |
| switch 37 | the round hole in which the spinner's long leaf ends |
| switches 39, 40; solenoids 17, 18 | the slot of the kicker arm |
| switch 41 | the clamped block of the leaf switch beside the right flipper's coil, on four undersides |
| switches 42-44, 46-48 | the hole in which the leaf switch's blade stands |
| switch 49 | the middle between the two screws of its bracket: the holes on the bare underside, the screws on three wired ones |
| solenoids 1, 2 | the lower left and the upper right end of the trough's slot |
| solenoids 7, 8 | the hole of the post between the flippers |
| solenoid 13 | the hole of the gate's shaft |
| lamps 8-24, 28-37, 41-48, 50-64 | the insert |
| lamps 7, 49; solenoids 9, 10 | each lamp socket on the undersides |
| solenoid 11 | 25 round lamp holes and the two outer holes at each slingshot |

Four parts lie outside every page's controls and were extrapolated from the photographs of two different boards: the shooter lane's slot, two general-illumination holes at the right rear and the post hole in the rear right corner, which only serves the raised parts below.

## Raised parts

`tools/seeds/williams/space-shuttle-1984-photo-cameras.json` holds the reads on six photographs of three assembled machines, two each. Every camera is fitted to 12 to 54 flat parts of the playfield picture (`tools/photo_cameras.py`). The tops of three posts, the three jet-bumper caps, the "T" drop target and the screw in the rear right corner check the cameras: each has to come out above its own hole.

| Public address | Part located |
|---|---|
| switch 45 | the middle between the two ends of the wire gate's axle in the toy shuttle's nose |
| switch 32 | the middle between the two screws of the bracket across the ramp |
| switch 38 | the centre of the bull's-eye target |
| switches 33, 34, 35 | the top edge of each drop target |
| solenoid 6 | the middle one of the three drop targets |

Each was located on one machine and again on a second one, four of the six also on a third.

## Not used

- Reads that turned out to belong to a neighbouring part were dropped, not moved.
- A seventh view, of machine 204982, shows only 11 flat parts, too few for a camera.
- On machine 190647 the screw in the rear right corner comes out 0.034 from its hole. The machine measures nothing in that corner; its reads would put the bracket of switch 32 at 0.930, 0.112.
- Underside 4 was photographed from the front, and the flash sockets hang below the board. Its reads of the right pair lie up to 0.04 off and are not checks.
- The third trough wire that shows on one underside only.

## Not applicable

Lamps 1-6 and 38-40 are backbox lamps. The insert flash lamps (solenoid 14) are on the backbox insert board. Switches 1-8, the cabinet flipper buttons and the service inputs are cabinet or service devices; 50-64 are unused. Solenoids 15 (bell) and 16 (coin lockout) are in the cabinet; 12, 22, 24-44 and 49-64 are unused; 23 is the game-on relay on the CPU board; 45-48 are PinMAME's fabricated flipper outputs.
