# Star Trek: spatial method and retained table

## Frame

The frame is the 32assassin table (SHA-256 `77d1617960b6e64b70aa857ddbecf2accd90dfff2b2b5201f92b784d29e9a9e2`; vpxtool git:v0.33.3 extraction, 813 files, 68562091 bytes, manifest `a9386211097848f6209459ace82afd4a4a9a4434f6a296f24f4860ce7d5f8785`). Its bounds are 0, 0 to 952, 2162, and its picture `images/Playfield.png` (1992x4295) covers them edge to edge. The picture is cleaned up, but its holes, slots and windows lie where two bare boards have them.

## Method

`tools/seeds/data-east/star-trek-1991-photo-register.json` holds every read, control and check, and `-geometry.json` the table objects used, with their file hashes. Parts are measured on the playfield picture or a bare board and checked on two bare boards from above and below, on four wired undersides of three machines and on the manual's switch, lamp and coil drawings. `reports/spatial/data-east/star-trek-1991.md` gives the results.

## What marks each device

| Public address | Part measured |
| --- | --- |
| lamps in the board, flash circuits 27, 28, 31, 32 and parts of 9, 12, 25 | the window or hole; the bulb stands in a socket below it, or under the right ramp above it |
| lamps 53-61 | the diamond of each lamp on the manual's lamp drawing, the only source; the bank is raised and sloped |
| rollover switches 17, 18, 41-43, 48-50 | the slot of the switch's wire |
| switches 20-23, 44-47; solenoids 4, 7 | the table's drop target, over its quarter of the bank's opening; the middle of the opening |
| switches 24, 26; 25 and solenoid 16 | the feet of the centre opening; the front edge of that opening |
| switches 19, 51; solenoids 20, 21 | the two openings behind the slingshot's rubber; the opening of the kicker arm |
| switches 33-35; solenoids 17-19 | the jet bumper's centre |
| switches 27-29, 40; solenoid 14 | the ball's hole |
| switch 39; solenoids 5, 6 | the square opening at the left edge |
| solenoids 46, 48 | the hole of the flipper's shaft |
| switches 11-14; solenoids 2, 3 | outside the controls: the bodies of the trough switches, the lane's slot, the trough opening's upper end |
| solenoid 11 | the 27 illumination sockets on the playfield |
| switches 10, 36-38, 52; solenoids 1, 15, 22, 26, 29, 30; lamps 27, 36, 44, 45, 63, 64; the other bulbs of 9 and 12 | observed only |
| solenoids 51-53 | no place |

The first readings of this record put the lamps and flash bulbs on the drawings with small affine fits. The register replaces them.
