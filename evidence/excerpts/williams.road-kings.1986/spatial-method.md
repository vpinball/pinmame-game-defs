# Road Kings (Williams, 1986) - spatial method

Sources:

- Retained table `Road Kings (Williams 1986).vpx` by Sliderpoint, SHA-256 `aac1fc2f0e5c52eaea58fc5b928d54243caffe77e93db998066dff3dcbc3ba44`, 44417024 bytes.
- Its `vpxtool git:v0.33.3` extraction `extracted-vpxtool`: 1298 files, 52812933 bytes, manifest SHA-256 `f5973a50138d81c83542859e754b74565c00c6474bde4de7ccc28a3e7cc1ff18`. `gamedata.json` gives table bounds left 0, top 0, right 1024, bottom 2150.
- The table's image `images/RK_PF_Shadowed.png`, 2899 x 6000 pixels: a scan of a bare playfield with redrawn art, drawn edge to edge.
- The photographs of `owner-photographs.md` and the switch and solenoid drawings of `location-lists.md`.

`tools/seeds/williams/road-kings-1986-photo-register.json` holds every read, control and check. Each part is measured on one page and checked on others; `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking. `tools/seeds/williams/road-kings-1986-geometry.json` holds the table objects used as further checks. No coordinate is taken from the table.

| Public address | Part measured |
|---|---|
| switches 9-17 | the face of the standup target |
| switches 18-21, 28, 29 | the rollover's slot |
| switches 24-27, solenoids 19-22 | the middle of the jet bumper's hole |
| switch 30, solenoid 28 | the slot of the drop target |
| switch 31 | the slot for the rod of the loop shot's wireform |
| switch 32 | the gate at the right end of the Y ramp |
| switches 33, 45 | the hole for the leaf switch's actuator behind the rubber |
| switch 34, solenoid 25 | the slot of the upper left kicker's arm |
| switches 35, 36 | the slot of the rollunder |
| switches 37, 38, solenoids 3, 4 | the eject hole |
| switch 39 | the slot in the shooter lane |
| switch 40 | the lever over the left end of the ball trough |
| switches 41, 42 | the actuators at the trough's right end |
| switches 43, 44, solenoids 17, 18 | the slot of the kicker arm |
| switch 46 | the weight of the playfield tilt switch |
| switches 47, 48 | the blades on the flipper brackets |
| solenoids 1, 2 | the two ends of the ball trough's slot |
| solenoid 6 | the kickback in the left outlane |
| solenoids 7, 8 | the sockets below the two lightning bolts |
| solenoids 9, 10 | the rod of the ball gate |
| solenoid 11 | 19 lamp holes and the four jet bumpers |
| solenoids 26, 27 | the slot of the ramp's lifting arm |
| lamps 5-55 | the insert |
