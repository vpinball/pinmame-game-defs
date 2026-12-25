# Jurassic Park: spatial method and retained table

## Frame

The frame is the Dark & Friends 1.03 table (SHA-256 `dcd0e2e88abe9bf9956e2dba57bd8abd7891a668d49666c22ea0fd2b6e740ba9`; vpxtool git:v0.33.3 extraction, 1045 files, 151666688 bytes, manifest `7f2797c57ef9f92be9a7b6cb8affa1f189b52460ae1158c6dd10b26f8442af78`). Its bounds are 0, 0 to 952, 2162, and its picture `images/playfield.png` (2048x4652) covers them edge to edge. The author drew the picture over a real playfield, perhaps over the retained scan, so the two count as one source. The picture was also read to settle the legends of lamps 20 and 30.

## Method

`tools/seeds/data-east/jurassic-park-1993-photo-register.json` holds every read, control and check of the flat parts, `-photo-cameras.json` those of the raised ones, and `-geometry.json` the table objects used, with their file hashes. Flat parts are measured on the playfield picture and checked on the scan, on photographs of bare and assembled boards and wired undersides, and on the manual's lamp drawing. Raised parts are located by fitted cameras. `reports/spatial/data-east/jurassic-park-1993.md` gives the results.

## What marks each device

| Public address | Part measured |
| --- | --- |
| lamps in the board | the window; the bulb stands in a socket below it |
| lamps 2, 47, 48, 60; switches 25-27, 38-40, 49, 50, 52, 53 | the table's object, confirmed by photographs |
| lamps 17, 18, 33, 34, 46, 57, 58, the second bulb of 37, two illumination spotlights | raised, by cameras |
| switches 9-14 | the switch's body on the trough plate, from undersides of two machines |
| switches 33, 34 | the pivot of the swinging wire loop; the strap that carries the switch |
| switches 59, 60 | the switch's body on the subway; observed only |
| switch 15, solenoid 2 | the rear right end of the trough, where the staged ball rests |
| switches 31, 32, 36, 57, 58; solenoids 12-15 | the opening in which the T-Rex stands |
| solenoid 16 | the lock ball coil, on two photographs of one machine and the manual's coil drawing |
| solenoid 11 | the 33 illumination bulbs on the playfield |
