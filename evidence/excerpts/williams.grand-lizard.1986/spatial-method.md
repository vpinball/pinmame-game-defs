# Grand Lizard (Williams, 1986) - Spatial Method and Retained Table Geometry

Sources:

- Retained table `Grand Lizard (Williams 1986).vpx` by 3rdaxis and Slydog43, SHA-256 `eba3f271bd338801d9307841618ca2d9a03da230b2bc8a914eb7e528efd87f4e`, 257671168 bytes.
- Its `vpxtool git:v0.33.3` extraction `extraction`: 940 files, 296811871 bytes, manifest SHA-256 `cd6f24f1124565013850ddeb209edbbf8c8af7aa34c9b5280b01e00e3b48708a`. `gamedata.json` gives table bounds left 0, top 0, right 952, bottom 1974.
- The table's image `images/pf-AXS.png`, 1024 x 2048 pixels: a flat picture of a bare playfield, drawn edge to edge. Its slots are cut out and the two flash-lamp holes beside the return lanes are painted over. The reader had a brightened copy of the same size.
- The photographs described in `owner-photographs.md`. The seeds name each file with its digest.
- The manual's location diagrams and head assembly (`location-diagrams.md`) and wire colours say which device a part is.

## Flat parts

`tools/seeds/williams/grand-lizard-1986-photo-register.json` holds every read, control and check. Thirteen pages are fitted to the playfield picture through parts visible in both: three bare boards from above (one of them twice), a sanded board, a playfield without plastics, the rear of another, and the wired undersides of three machines, two of them in parts. Each part is measured on one page and checked on every other page that shows it. `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking.

`tools/seeds/williams/grand-lizard-1986-geometry.json` holds the table objects used as further checks. No coordinate is taken from the table.

| Public address | Part measured |
|---|---|
| switches 11, 15-19 | the rollover's slot |
| switches 28-31 | the slot of the leaf switch at the spinner (28), at the gates of the two ramps (29, 31) and in the right chute (30) |
| switches 24, 35-41 | the standup target's slot, or its leaf switch in the slot |
| switch 9 | the weight at the end of the tilt switch's leaf |
| switch 10 | the tip of the flat lever over the lower left end of the ball trough's slot |
| switches 12, 13, 14 | the actuator wire of each trough microswitch in the slot |
| switches 20-23, 25-27 | the top edge of the lowered drop target; the raised target on another machine checks it |
| switches 32, 33 | the point where the microswitch's wire reaches the slot of the lock lane |
| switch 34 | the tip of its lever over the eject hole |
| switches 43, 44; solenoids 17, 18 | the slot of the kicker arm |
| switch 48 | the blades of the leaf switch on the lower right flipper's bracket |
| solenoids 1, 8 | the lower left and the upper right end of the trough's slot |
| solenoid 2 | the middle one of the three drop targets |
| solenoids 3, 4 | the seam between the two drop targets that the coil raises |
| solenoid 5 | the eject hole of the lock lane |
| solenoids 6, 7, 12, 19 | the holes of the two flash lamps, or the socket |
| solenoids 9, 10 | the ring printed over the middle of each magnet |
| lamps 7-50, 52-64 | the insert |

Seven placements lie outside the controls of the pages that show them and were extrapolated from the photographs of two different boards: switches 11, 18, 32, 33 and 34, and one socket each of flashers 12 and 19. Two general-illumination holes at the right rear were found the same way.

## Lizard head

`tools/seeds/williams/grand-lizard-1986-photo-cameras.json` holds the reads on four photographs of two assembled machines, two each. Every camera is fitted to 12 to 56 flat parts of the playfield picture (`tools/photo_cameras.py`). The bolt of the right ramp has to come out above the hole of its post, which three bare boards show.

| Public address | Part located |
|---|---|
| solenoid 13 | the pupil of each eye; the bulbs stand behind the eyes on the bracket's sides |
| switch 42 | the actuator wire of its microswitch |

No photograph shows the wire of switch 42, because the head covers it. The cameras locate three parts of the same ramp piece around it: the lugs inside the two ramps and the inner end of the tongue's slit. The manual's drawing gives the wire's place between them, 0.403 of the way from the lugs to the slit. Both machines have to give the same point, and the table's own trigger for the switch has to lie within the limit.

## Not used

- Reads that turned out to belong to a neighbouring part, or that are hidden on their page, were dropped, not moved.
- The table's triggers for the spinner and both ramps lie 0.055 to 0.064 from the real slots and are not checks.
- The table's kicker of the outhole and its lights: none of them marks a part.
- The head's mouth, the fangs and the prongs of the tongue. The mouth lies about 0.04 in front of the switch's wire.

## Not applicable

Lamps 1-6 and the insert-board half of solenoid 13 are in the backbox. Switches 1-8, 45, 46, the flipper buttons and the service inputs are cabinet or service devices; 47 and 49-64 are unused. Solenoids 14, 15 and 16 and the lamps of 11 are in the cabinet and backbox. The rest are unused or PinMAME's fabricated states.
