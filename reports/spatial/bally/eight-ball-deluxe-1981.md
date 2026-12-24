# Eight Ball Deluxe (Bally 1981) spatial audit

Coverage: **author_ready**. Author ready: every playfield device has a validated placement, from a table point that the bare playfield picture confirms or from the photo register, and no authoring question is open.

The coordinate frame is bord's retained table at SHA-256 `47b2a634d1b034608458a8f3bed67fbff0b1e42757e1f8a57935f6fb7a3a310d` (extraction of 977 files, 74,250,817 bytes, canonical manifest `4eec25c01638580a9c190d9443f79f58298f1efbc87672c4046e1167b99b6879`). Its bounds are 952 x 1974. Table coordinates are x/952 and y/1974 rounded to six places; measured coordinates carry three.

There are 161 placements, all validated. Every other device carries a `not_applicable` record (27 cabinet_or_service, 32 dip_switch, 1 internal_nonvisual, 49 unused, 2 virtual).

## Table points checked against the playfield

The table's playfield picture shows the bare playfield with its printed inserts, slots and holes. A reader who had not seen any table data measured them. 89 table objects were then compared with the part they stand for: the largest offset is 0.0111, against a limit of 0.015. The 13 targets of the two rows on the right stand in one long opening, and each table object lies inside it. The lamp sockets sit below the insert centres: the first underside photograph, fitted through those sockets, puts each of them within 0.0085 of its insert when that socket is left out of the fit.

## Parts measured on photographs

The table does not show the general illumination sockets, the lane strobe sockets, the slingshot, rebound and panel tilt contacts or the credit lamp reliably. They were measured on photographs of three machines and compared with the drilled holes.

| Page | Photograph | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `table-playfield` | Playfield.png of the retained table: a flat scan of a real bare playfield (drilled holes, dimples and routed slots visible), which the table draws edge to edge | the frame itself | - | - |
| `underside-a` | Pinside post 7992839: a machine's wired underside, player's end at the top, left side at the left | 67 | 0.0083 | 0.0085 |
| `underside-b` | Pinside gallery photo 5: another machine's wired underside on light wood, player's end at the right, right side at the bottom | 21 | 0.0018 | 0.0031 |
| `underside-c-front` | Pinside gallery photo 9: a third machine's grey-painted underside, front end, player's end at the top | 11 | 0.0031 | 0.0482 |
| `underside-c-rear` | Pinside gallery photo 7: the third machine's underside, rear end, rear edge at the bottom | 8 | 0.0046 | 0.0397 |
| `topside-c` | Pinside gallery photo 15: the third machine's playfield from above with lamps burning, player's end at the bottom | 27 | 0.0068 | 0.0078 |

Each position is confirmed on another page; the largest offset is 0.0234 against a limit of 0.025. For `gi.rear-right-large`, `gi.rear-right-mid`, `gi.right-cream-3`, `switch.7` the controls do not surround the point on the page that checks it. Each of these points is itself read on the bare playfield picture or inside the controls of its photograph, which generation enforces, so only the check is an extrapolation.

| Position | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `flipper.left` | 0.28 | 0.831 | 0.0234, 0.0002 |
| `flipper.right` | 0.624 | 0.832 | 0.0163, 0.0057 (extrapolated), 0.0003 |
| `flipper.upper-left` | 0.097 | 0.539 | 0.0224, 0.0011 |
| `lamp.101.left` | 0.123 | 0.323 | 0.0032, 0.0005 |
| `lamp.101.right` | 0.868 | 0.3 | 0.0043, 0.0004 |
| `lamp.117.left` | 0.105 | 0.262 | 0.0131, 0.0006 |
| `lamp.117.right` | 0.876 | 0.219 | 0.0025, 0.0029 (extrapolated), 0.0007 |
| `lamp.118.left` | 0.112 | 0.183 | 0.0043, 0.0005 |
| `lamp.118.right` | 0.795 | 0.135 | 0.0012, 0.0001 |
| `lamp.119.left` | 0.159 | 0.124 | 0.0078, 0.0078 (extrapolated), 0.0008 |
| `lamp.119.right` | 0.672 | 0.085 | 0.0017, 0.0011, 0.0009 |
| `lamp.59` | 0.167 | 0.882 | 0.0027, 0.0046 (extrapolated), 0.0052 (extrapolated), 0.0088 |
| `switch.24.1` | 0.588 | 0.171 | 0.0076, 0.0182, 0.0014 |
| `switch.24.2` | 0.683 | 0.222 | 0.0024, 0.0033 |
| `switch.36.front` | 0.649 | 0.744 | 0.0086 |
| `switch.36.rear` | 0.696 | 0.692 | 0.0095 |
| `switch.37.front` | 0.254 | 0.743 | 0.0044 |
| `switch.37.rear` | 0.207 | 0.691 | 0.007 |
| `switch.7` | 0.864 | 0.845 | 0.0104 (extrapolated) |

## General illumination

The playfield string has 24 sockets. The playfield sheet prints "(23)". A reader listed every open hole of lamp size in the bare playfield, 44 in all; every hole that is not a socket has another known use.

| Socket | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `gi.bank-shot-top` | 0.218 | 0.196 | 0.0014, 0.0035, 0.0004 |
| `gi.between-lanes-ab` | 0.366 | 0.152 | 0.0037, 0.0026, 0.0007 |
| `gi.flipper-left` | 0.185 | 0.799 | 0.0032, 0.0065 (extrapolated), 0.0011 |
| `gi.flipper-right` | 0.722 | 0.8 | 0.0034, 0.0047 (extrapolated), 0.001 (extrapolated), 0.0013 |
| `gi.left-cream-strip-low` | 0.27 | 0.313 | 0.0002, 0.001 |
| `gi.left-edge-low` | 0.061 | 0.587 | 0.0051, 0.0021 (extrapolated), 0.0007 |
| `gi.left-edge-mid` | 0.048 | 0.486 | 0.0011, 0.0002 |
| `gi.left-of-lane-a` | 0.262 | 0.152 | 0.0009, 0.0073, 0.0005 |
| `gi.rear-left-lower` | 0.045 | 0.09 | 0.0024, 0.0051 |
| `gi.rear-left-upper` | 0.064 | 0.046 | 0.0013, 0.0039 |
| `gi.rear-right-large` | 0.896 | 0.072 | 0.0057 (extrapolated), 0.0075 (extrapolated), 0.0016 |
| `gi.rear-right-mid` | 0.819 | 0.036 | 0.0021 (extrapolated), 0.0016 (extrapolated), 0.0022 |
| `gi.right-cream-2` | 0.74 | 0.23 | 0.0011, 0.0014 |
| `gi.right-cream-3` | 0.707 | 0.29 | 0.0057 (extrapolated), 0.0008 |
| `gi.right-cream-rail` | 0.865 | 0.393 | 0.0099, 0.0018 |
| `gi.right-edge-low` | 0.856 | 0.582 | 0.0133, 0.0013 |
| `gi.right-green-upper` | 0.864 | 0.353 | 0.0047, 0.0008 |
| `gi.right-of-lane-b` | 0.472 | 0.152 | 0.0125, 0.0015, 0.0008 |
| `gi.sling-left-bottom` | 0.217 | 0.755 | 0.0029, 0.0046 (extrapolated), 0.0079 (extrapolated), 0.0007 |
| `gi.sling-left-top` | 0.173 | 0.684 | 0.0068, 0.0027 |
| `gi.sling-right-bottom` | 0.685 | 0.756 | 0.0041, 0.0009 |
| `gi.sling-right-top` | 0.731 | 0.685 | 0.0054, 0.0015, 0.0014 |
| `gi.upper-cream-1` | 0.588 | 0.147 | 0.0029, 0.0011, 0.0004 |
| `gi.upper-cream-3` | 0.665 | 0.152 | 0.0055, 0.0056, 0.0057 |

## Projections

- `solenoid.8`: `solenoid.8.effect.2` and `.effect.3` are the reset coils under the rear and front end of the seven-target bank, read on the first underside photograph inside its controls. The coils hang below the wood, so the positions are good to about 0.04. Both stand just beyond the end targets, as Figure V marks them, they are centred on the middle target along the bank, and a second photograph shows the front one within that distance. That second read lies outside the second photograph's controls, so it is only a coarse check.
- `solenoid.10`: `solenoid.10.effect.1` is the front target of the in-line bank, where Figure V marks the reset; the coil itself is not placed.
- `solenoid.7`, `solenoid.9`, `solenoid.10`, `solenoid.11`, `solenoid.12`, `solenoid.13`, `solenoid.14`, `solenoid.15`: a drop target coil at the target it moves.
- `solenoid.4`, `solenoid.5`: a slingshot coil at the centre of the table's slingshot wall.
- `solenoid.1`, `solenoid.2`, `solenoid.3`, `switch.matrix-38`, `switch.matrix-39`, `switch.matrix-40`, `lamp.70`, `lamp.86`, `lamp.102`: coil, skirt switch and lamp of a thumper bumper at the bumper's centre.
- `solenoid.8`, `solenoid.9`, `switch.matrix-34`, `switch.matrix-8`: saucer and outhole: the kicker and the switch share the hole.
- `lamp.1-116`: a lamp below an insert at the centre of its insert; every playfield lamp except the bumper, lane strobe and credit lamps.

## Excluded objects

- GI_1-GI_25 are not used as positions: the sockets are measured on photographs. GI_12, at the star rollover, stands where no photograph shows a socket.
- l59 is not used: the hole for the credit indicator is measured instead.
- L101, L117, L118, L119 and their second lights are used only as checks of the measured lane sockets.
- l11 is the light of the playfield shoot-again insert, which the driver sheet gives to public 43; the table lights it from 11.
- The lights with the suffix b, the G.I. overlay lights and the flasher objects are render helpers.
