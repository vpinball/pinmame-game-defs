# Lethal Weapon 3: spatial method and retained table geometry

## Frame

The frame is the VPW 2.0 table (SHA-256 `915b733234b95497e2b47d4cfaa47e6c9fdea535d768ad61b54242419b734a52`, extraction manifest `cfe65ea4f5f784cb582cd29445bc662bbca4e4312c046ed748d98a6a6607a421`). Its bounds are 0, 0 to 952, 2162. Its playfield picture `images/skitsoinserts.jpg` is drawn edge to edge. It is a scan of a real bare board and shows the drilled holes, slots and windows, without lamps or parts.

## Method

`tools/seeds/data-east/lethal-weapon-3-1992-photo-register.json` holds every read, control and check. Independent readers measured the pictures without seeing table or definition data. Photographs of bare boards, assembled playfields and wired undersides are fitted to the playfield picture through parts visible in both. `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking. A position is measured on one page and checked on every other page that shows the part.

`tools/seeds/data-east/lethal-weapon-3-1992-geometry.json` holds the table objects used as checks, with their file hashes.

Only switches 47 to 50 take their coordinate from table objects. The faces of the raised targets are measured on photographs taken close to them and checked against the table's targets `sw17` to `sw20`, `sw25` to `sw27` and `sw33` to `sw35`.

## What marks each device

| Public address | Part measured |
|---|---|
| lamps 1-6, 8, 10-17, 19-26, 28-32, 35-40, 45-59, 62-64 | the window in the board; the bulb stands in a socket below it |
| lamps 9, 18 | two windows each, with one bulb below each |
| lamp 7 | the FIRE UZI window, and the front end of the shooter lane's slot, over which the launcher's gun holds the second bulb |
| lamps 27, 41-44 | raised lamps, by cameras |
| lamps 60, 34, 61; switches 44, 45, 46; solenoids 17, 18, 19 | the left, center and right jet bumper |
| switches 14, 21, 22, 28, 29, 36, 37, 41-43, 54, 55 | the slot in which the rollover's wire stands |
| switches 17-20, 25-27, 33-35 | the target's face where it stands in the board |
| solenoids 6, 7 | the middle target of the center and the right bank |
| switches 31, 32, 40; solenoids 15, 5, 4 | the ball's hole |
| switches 30, 38; solenoids 20, 21 | the slot of the kicker arm |
| switches 10-13; solenoids 1, 2 | the ball trough: its front end, two switch wires and its rear end |
| switch 39 | the slot of the stand-up target |
| switch 52 | the leaf switch behind the rubber |
| switches 47-50 | the table's spinners `Sw47`, `Sw48` and gates `Sw49`, `Sw50`; the manual's switch drawing confirms the first three |
| solenoid 12 | the front end of the shooter lane's slot |
| solenoid 22 | the end of the left outlane |
| solenoids 9, 16, 25-32 | the window over two sockets, or the hole or bracket of the dome |
| solenoid 11 | the 33 illumination sockets on the playfield |

## Raised parts

`tools/seeds/data-east/lethal-weapon-3-1992-photo-cameras.json` holds seven photographs of three machines. Each photograph's camera is fitted to flat parts of the playfield at their register positions. A raised part is located where the lines of sight of two or more photographs of one machine meet. A second machine or a table object has to agree within 0.025, and along the back panel within 0.02.

A place also has to survive a stability test. All photographs of a machine get one common lens, with and without distortion, at five focal lengths. A second reader measured every part on new enlarged tiles without the first result. The largest distance between two readers of the part is its read error, at least one pixel. Every read is moved by that much at once, each in the direction that hurts most, and the two sources still have to agree. A dome on the back panel also has to stay within 0.03 of the rear edge under these moves.

| Part | Device | Confirmed by | Result |
|---|---|---|---|
| three round lights in the building's sign | lamps 41-43 | a second machine | settled |
| red dome in the building's tower | lamp 44 and two sockets of solenoid 9 | a second machine | settled |
| round lamp in the left SUPER SPIN sign | lamp 27, first bulb | table light `L27` | settled |
| round lamp in the right SUPER SPIN sign | lamp 27, second bulb | table light `L27b` | settled |
| three domes on the back panel | solenoid 26, effects 2 to 4 | a second machine | open |

A third, stripped machine agrees on lamps 41 to 44 and the left SUPER SPIN lamp, the only ones that two of its photographs show. It agrees as read and under every lens. Its two photographs look at the sign from directions only 17 degrees apart, against 34 to 54 degrees on the other machines, so moved reads shift most of its places by more than the limit. The report shows this comparison, and it decides nothing.

The back-panel domes are bolted to the panel at the rear edge, so their y is 0. The two machines put them at most 0.005 apart along the panel as read, and at most 0.012 under every lens. With every read moved by the read error, five pixels, that grows to 0.024, 0.017 and 0.020. The middle dome keeps the limit along the panel, but under the same moves the lines of sight to all three meet up to 0.041 to 0.048 in front of the rear edge, off the panel. One reader could not see the left dome clearly on one photograph. The manual's drawings do not draw the domes, and the table's lights there are effects.

The lamps of the SUPER SPIN signs stand above the spinners' axles, about 20 to 65 table units higher. The two parts share a place in the plane, so each lamp is checked against the table's light.

## Spinners and gates

The manual's switch location drawing, printed page 25, draws the spinners, the switch over the ramp's entrance and the open end of the ramp's exit. The drawing is fitted to the board through 48 windows, slots and bumpers. The drawn parts lie 0.0099, 0.0112, 0.0223 and 0.0225 from the table's objects `Sw47`, `Sw48`, `Sw49` and `Sw50`. For switch 50 the drawing shows the ramp's end, not the switch, so its place stays open. One photograph each of two machines shows its wire coming through a slot in the ramp's rear wall at that end. On the second photograph of the first machine a reader called the wire unsure, and the lines of sight met there at (0.403, 0.043).

## Offsets

- The coil 12 itself lies in the cut-out in front of the lane's slot, read at (0.972, 0.944) and (0.946, 0.920).
- The coil 22 itself lies at (0.066, 0.840), 0.015 nearer the player than the lane end where its plunger strikes the ball.
- The launcher's gun holds the lamp 7 bulb at about (0.944, 0.892) and the flash lamp of solenoid 16 at about (0.955, 0.943).

## Extrapolated positions

These positions lie outside the controls of the pages that show them: the holes `hole-1`, `hole-2`, `hole-3`, `hole-7`, `hole-8`, `hole-48`, `hole-54`, `hole-60`, `hole-63`, `hole-65` and `hole-left`, the ends of the shooter lane's slot, the end of the left outlane, and targets 17, 25 and 35. Each is accepted because two pages agree on it within 0.02 and each page predicts controls held out over at least twice the distance.

## Not used

- The table's flash lights for these drives are effects, not sockets. It has one light more than the sockets of drives 5R and 6R, both on the back panel, where all three domes belong to drive 2R.
- The table's wide lights `GI17` and `GI19` and its light `GI_BG` stand for no bulb.
- The table draws its lamp 7 light at the gun at (0.9415, 0.888).
- Two photographs of a further machine (post 3748201) look in nearly one direction and do not show the left rear dome clearly. One photograph on IPDB (image 49266) shows all three domes, but no second one of that machine does.
- The table's kickers `sw11` to `sw13` stand farther apart than the balls of a real trough.

## Not applicable

Switches 1-9, 15 and 16, the flipper buttons and the service inputs are cabinet or service devices. Lamp 33 is on the cabinet. Solenoid 8 is the knocker and 14 the Mars light, both off the playfield; 10 is the relay on the PPB Board; 3 and 13 are unfitted; 45-48 are PinMAME's fabricated flipper outputs.
