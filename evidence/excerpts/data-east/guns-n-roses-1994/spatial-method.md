# Guns N' Roses: spatial method and retained table

## Frame

The frame is the Team PP table (SHA-256 `4e54ffbde40cc949256252244745c92e75ef00c6a498150b3d4eecb4fb52d71b`; vpxtool git:v0.33.3 extraction, 1204 files, 117209740 bytes, manifest `3de342d5609b109f1762002e83819540a88e3e9c71c80298e4f766e5ad1e8d66`). Its bounds are 0, 0 to 1000, 1902, and its picture `images/playfield guns Neo.png` (2000x3804) covers them edge to edge. The picture is a photograph of a bare board. Its wear and marks differ from those of the retained scan, so the two show two boards.

## Method

`tools/seeds/data-east/guns-n-roses-1994-photo-register.json` holds every read, control and check of the flat parts, `-photo-cameras.json` those of the raised ones, `-callouts.json` the callouts of the manual's drawings, and `-geometry.json` the table objects used, with their file hashes. Flat parts are measured on the playfield picture or another bare board and checked on the scan, on two boards from a forum post, on three wired undersides and on the manual's coil drawing. Raised parts are located by fitted cameras. `reports/spatial/data-east/guns-n-roses-1994.md` gives the results.

## What marks each device

| Public address | Part measured |
| --- | --- |
| lamps in the board, flash banks 26-32 | the window or hole; the bulb stands in a socket below it, or under a dome above it |
| lamps 9, 36, 62 and the first bulb of 55; switch 40; solenoid 2 | the table's object, confirmed by the callout check of the manual's drawings |
| lamps 35, 40 and the second bulb of 55; switches 49-51 | raised, by cameras |
| lamp 54 | the table's light, confirmed by cameras on two machines |
| rollover switches 16, 21-24, 48, 53-56, 58, 60 | the slot of the switch's wire |
| switches 17-20 | the slot of the standup target |
| switches 33-36, 57, 59; solenoids 9, 12 | the drop target in the bank's opening; the middle of the opening |
| switches 28-30; solenoids 20-22 | the two openings behind the slingshot's rubber; the slot of the kicker arm |
| switches 25-27; solenoids 17-19 | the jet bumper's centre |
| switches 37-39; solenoids 4-6 | the ball's hole |
| solenoid 7 | the hole below the G ramp's trap door |
| solenoid 14 | the coil's body, on a photograph of a stripped board that still carries it and on the coil drawing |
| solenoids 51-53 | the window above the magnet's core |
| solenoid 11 | the illumination bulbs on the playfield |
| switch 52, solenoid 1, back-panel domes of 25, second hole of 27, spotlights of 11 | observed only |
| switches 9-15 | no place |
