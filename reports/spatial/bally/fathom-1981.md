# Fathom (Bally 1981) spatial audit

Coverage: **author_ready**. Author ready: every playfield device has a validated placement, from a table point that the bare playfield scan confirms, from the photo register or from the two cameras, and no authoring question is open.

The coordinate frame is the retained table "Fathom vintage" 1.0 by vogliadicane at SHA-256 `131f29d16bb2d311450c5409981ad0ee7c4664a065f40fd1a4617fd1a09b01a7` (extraction of 1259 files, 87,975,187 bytes, canonical manifest `c6aceb38d454b8236155caa431268ba32ef59212eb3193de983577f307baaac4`). Its bounds are 952 x 1974. Table coordinates are x/952 and y/1974 rounded to six places; measured coordinates carry three.

There are 156 placements, all validated. Every other device carries a `not_applicable` record (21 cabinet_or_service, 32 dip_switch, 3 internal_nonvisual, 64 unused, 2 virtual).

## Table points checked against the playfield

A modified version 1.2 of the same table carries a flat scan of a real bare playfield (`Playfield_clean.png`, SHA-256 `37c02edc8f0f17c0f8ffb928c55bd1a123b8926df635e4612444f59255fc114c`) with its printed inserts, slots and holes. A reader who had not seen any table data measured them. 77 table objects were then compared with the part they stand for: the largest offset is 0.0058, against a limit of 0.015. 10 more objects stand in larger openings (the six-target bank, the middle bank and the right center target), and each lies inside its opening.

The comparison also shows which insert each light of the table stands at: L40 and L56 stand at each other's inserts, and L11 at the shoot again insert that lamp 43 lights. The definition uses the insert that carries the lamp's wire and text.

## Parts measured on the scan and on photographs

The table does not show the general illumination sockets, the sockets at the rear edge and in the left lane, the ball trough contacts, the slingshot and rebound contacts, the spinner contact or the credit lamp reliably. They were measured on the scan and compared with photographs of other boards.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `playfield-scan` | Playfield_clean.png from the 1.2 table: a flat scan of a real bare playfield, which that table draws edge to edge | the frame itself | - | - |
| `topside-bare` | Pinside post 4363218: another original playfield, completely stripped, from above | 117 | 0.0056 | 0.0057 |
| `topside-front` | Pinside post 6239774: the front of the machine's new playfield from above, trough and lane guides fitted, the apron off | 60 | 0.0061 | 0.0088 |
| `trough-labelled` | Pinside post 3506110: the ball trough of a third machine from above, its owner's labels on the four contacts | 26 | 0.0071 | 0.0123 |
| `underside-stripped` | Pinside post 6219395: the underside of the machine's old playfield, stripped of its harness and mechanisms, most lamp sockets still in, rear edge at the top, left side at the right | 117 | 0.0093 | 0.0096 |
| `underside-wired` | Pinside post 6219395: the same playfield before it was stripped, complete with harness and mechanisms, the owner's labels on the wires; rear edge at the top, left side at the right | 11 | 0.0033 | 0.0204 |

Each position is confirmed on another page or by a table object; the largest offset is 0.0127 against a limit of 0.02. For `flipper.left`, `flipper.right`, `gi.disc-top-left-corner`, `gi.lower-left`, `gi.lower-right`, `gi.top-left`, `gi.top-right`, `lamp.59`, `lamp.82.1`, `lamp.98.1`, `switch.1`, `switch.2`, `switch.3.left`, `switch.3.right` the controls do not surround the point on a page that checks it.

For the following positions no photograph has controls on all sides. They count only because two photographs of different boards, or the scan and two photographs, give the same place:

- `flipper.left`: underside-stripped: 0.0094 beyond its controls, 2 controls held out over 0.0383, worst error 0.0067; topside-bare: 0.008 beyond its controls, 2 controls held out over 0.0383, worst error 0.0047; disagreement 0.0025.
- `flipper.right`: underside-stripped: 0.0075 beyond its controls, 2 controls held out over 0.0377, worst error 0.0037; topside-bare: 0.0075 beyond its controls, 2 controls held out over 0.0377, worst error 0.0048; disagreement 0.0003.
- `gi.disc-top-left-corner`: underside-stripped: 0.0343 beyond its controls, 5 controls held out over 0.0964, worst error 0.0073; topside-bare: 0.0341 beyond its controls, 5 controls held out over 0.0964, worst error 0.0045; disagreement 0.0027.
- `gi.lower-left`: underside-stripped: 0.0655 beyond its controls, 14 controls held out over 0.1635, worst error 0.0076; topside-bare: 0.0673 beyond its controls, 14 controls held out over 0.1635, worst error 0.0057; disagreement 0.0021.
- `gi.lower-right`: underside-stripped: 0.0721 beyond its controls, 12 controls held out over 0.146, worst error 0.0097; topside-bare: 0.0633 beyond its controls, 12 controls held out over 0.146, worst error 0.0051; disagreement 0.0106.
- `gi.top-left`: underside-stripped: 0.0044 beyond its controls, 2 controls held out over 0.0863, worst error 0.0034; topside-bare: 0.0031 beyond its controls, 2 controls held out over 0.0863, worst error 0.0015; disagreement 0.0026.
- `gi.top-right`: underside-stripped: 0.0982 beyond its controls, 27 controls held out over 0.2212, worst error 0.0098; topside-bare: 0.097 beyond its controls, 27 controls held out over 0.2212, worst error 0.0033; disagreement 0.0015.
- `lamp.59`: underside-stripped: 0.0762 beyond its controls, 24 controls held out over 0.1985, worst error 0.0092; topside-bare: 0.0762 beyond its controls, 24 controls held out over 0.1985, worst error 0.0066; disagreement 0.002.
- `lamp.82.1`: underside-stripped: 0.0003 beyond its controls, 2 controls held out over 0.0194, worst error 0.0054; topside-bare: 0.0003 beyond its controls, 2 controls held out over 0.0194, worst error 0.0044; disagreement 0.0026.
- `lamp.98.1`: underside-stripped: 0.0104 beyond its controls, 4 controls held out over 0.0233, worst error 0.0059; topside-bare: 0.0106 beyond its controls, 4 controls held out over 0.0233, worst error 0.0044; disagreement 0.0031.
- `switch.1`: topside-front: 0.041 beyond its controls, 6 controls held out over 0.091, worst error 0.0059; trough-labelled: 0.0427 beyond its controls, 8 controls held out over 0.1338, worst error 0.0167; disagreement 0.0085.
- `switch.2`: topside-front: 0.0377 beyond its controls, 6 controls held out over 0.091, worst error 0.0059; trough-labelled: 0.0404 beyond its controls, 8 controls held out over 0.1338, worst error 0.0167; disagreement 0.0082.
- `switch.3.left`: topside-front: 0.0217 beyond its controls, 16 controls held out over 0.0508, worst error 0.0015; trough-labelled: 0.0202 beyond its controls, 2 controls held out over 0.0551, worst error 0.012; disagreement 0.004.
- `switch.3.right`: topside-front: 0.0323 beyond its controls, 6 controls held out over 0.091, worst error 0.0059; trough-labelled: 0.0335 beyond its controls, 8 controls held out over 0.1338, worst error 0.0167; disagreement 0.0118.

| Position | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `flipper.left` | 0.283 | 0.841 | 0.0046 (extrapolated), 0.0021 (extrapolated), 0.0033 |
| `flipper.right` | 0.631 | 0.841 | 0.0006 (extrapolated), 0.0003 (extrapolated), 0.007 |
| `flipper.upper-right` | 0.861 | 0.524 | 0.0027, 0.0025, 0.0032 |
| `lamp.113` | 0.262 | 0.027 | 0.0066, 0.0039 |
| `lamp.59` | 0.164 | 0.893 | 0.002 (extrapolated) |
| `lamp.66.1` | 0.422 | 0.016 | 0.0056 (extrapolated), 0.0043, 0.0049 |
| `lamp.66.2` | 0.127 | 0.22 | 0.0009, 0.0014, 0.0028 |
| `lamp.82.1` | 0.541 | 0.016 | 0.0021 (extrapolated), 0.0014 (extrapolated), 0.0035 |
| `lamp.82.2` | 0.131 | 0.168 | 0.001, 0.0019, 0.0008 |
| `lamp.98.1` | 0.664 | 0.016 | 0.0034 (extrapolated), 0.0015 (extrapolated), 0.0006 |
| `lamp.98.2` | 0.192 | 0.116 | 0.003, 0.0004, 0.001 |
| `solenoid.11` | 0.213 | 0.723 | 0.0027, 0.0015 |
| `solenoid.12` | 0.698 | 0.724 | 0.0022, 0.0021 |
| `switch.1` | 0.573 | 0.964 | 0.0085 (extrapolated) |
| `switch.17` | 0.757 | 0.419 | 0.0015, 0.0018, 0.0127 |
| `switch.18` | 0.265 | 0.226 | 0.0005, 0.0005 |
| `switch.19.left` | 0.058 | 0.458 | 0.0068, 0.0017 |
| `switch.19.right` | 0.753 | 0.317 | 0.003, 0.0025 |
| `switch.2` | 0.495 | 0.963 | 0.0082 (extrapolated) |
| `switch.3.left` | 0.43 | 0.941 | 0.004 (extrapolated) |
| `switch.3.right` | 0.612 | 0.954 | 0.0118 (extrapolated) |
| `switch.36.front` | 0.684 | 0.753 | 0.0045, 0.0014 |
| `switch.36.rear` | 0.704 | 0.695 | 0.0017, 0.0012 |
| `switch.37.front` | 0.226 | 0.753 | 0.0019, 0.0005 |
| `switch.37.rear` | 0.206 | 0.695 | 0.0012, 0.002 |

## General illumination

The playfield string has 25 sockets. The playfield sheet prints no count. A reader listed every open hole and slot of the bare playfield; the 45 that are neither a placement nor a control have a known other use. On the underside of a machine with its sockets in place every socket belongs to a switched lamp or to this list.

| Socket | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `gi.disc-copper-50000-side` | 0.841 | 0.292 | 0.0031, 0.0023 |
| `gi.disc-top-left-corner` | 0.059 | 0.029 | 0.0029 (extrapolated), 0.0003 (extrapolated) |
| `gi.disc-top-right-50000` | 0.699 | 0.039 | 0.0056, 0.003 |
| `gi.guide-1` | 0.455 | 0.158 | 0.0022, 0.0005, 0.0032 |
| `gi.guide-2` | 0.561 | 0.169 | 0.0012, 0.0004, 0.0045 |
| `gi.left-1` | 0.05 | 0.346 | 0.0023, 0.0043, 0.0018 (extrapolated) |
| `gi.left-2` | 0.053 | 0.418 | 0.0018, 0.0015, 0.0064 (extrapolated) |
| `gi.left-3` | 0.046 | 0.483 | 0.0033, 0.0015 |
| `gi.left-4` | 0.078 | 0.589 | 0.0012, 0.003 |
| `gi.lower-left` | 0.05 | 0.791 | 0.0037 (extrapolated), 0.0056 (extrapolated) |
| `gi.lower-right` | 0.862 | 0.793 | 0.0089 (extrapolated), 0.0017 (extrapolated) |
| `gi.plate-l-1` | 0.348 | 0.149 | 0.0009, 0.0007, 0.0083 |
| `gi.plate-l-2` | 0.303 | 0.18 | 0.0034, 0.0018, 0.0022 |
| `gi.plate-r-1` | 0.668 | 0.178 | 0.0026, 0.0006, 0.0022 |
| `gi.plate-r-2` | 0.734 | 0.187 | 0.0017, 0.001, 0.0034 |
| `gi.plate-r-3` | 0.835 | 0.157 | 0.003, 0.0003 |
| `gi.plate-r-4` | 0.776 | 0.234 | 0.002, 0.0016 |
| `gi.right-4` | 0.865 | 0.591 | 0.0027, 0.0023 |
| `gi.right-strip` | 0.761 | 0.386 | 0.0045, 0.0019 |
| `gi.slot-sling-left-lower` | 0.226 | 0.753 | 0.0019, 0.0005 |
| `gi.slot-sling-right-lower` | 0.684 | 0.753 | 0.0045, 0.0014 |
| `gi.top-left` | 0.05 | 0.065 | 0.0021 (extrapolated), 0.0017 (extrapolated) |
| `gi.top-right` | 0.948 | 0.061 | 0.0035 (extrapolated), 0.002 (extrapolated) |
| `gi.wood-bottom-left-upper` | 0.209 | 0.82 | 0.0065, 0.0025 |
| `gi.wood-bottom-right-upper` | 0.699 | 0.823 | 0.0018, 0.0006 |

## The panel tilt

The weight of the panel tilt hangs about 54 units below the surface of the playfield. Two photographs of the underside with fitted cameras (24 and 16 controls) place it at 0.808, 0.798. Four inserts that no camera was fitted to were located the same way; the largest offset is 0.012.

## Projections

- `device.3-top-drop-target-reset-1st-green-inline-drop-target`, `device.6-drop-target-reset-2nd-green-inline-drop-target`, `device.3-middle-drop-target-reset-3rd-green-inline-drop-target`, `device.right-inline-drop-target-reset`: the reset coil of a target bank at the mean position of the targets it raises; the coil itself hangs below the wood and is not measured.
- `device.3-top-drop-target-reset-1st-green-inline-drop-target.effect.2`, `device.6-drop-target-reset-2nd-green-inline-drop-target.effect.2`, `device.3-middle-drop-target-reset-3rd-green-inline-drop-target.effect.2`, `device.top-saucer-kicker-1st-blue-inline-drop-target.effect.2`, `device.right-saucer-kicker-2nd-blue-inline-drop-target.effect.2`, `device.3rd-blue-inline-drop-target`: the coil that knocks down one in-line target at that target.
- `device.top-saucer-kicker-1st-blue-inline-drop-target`, `device.right-saucer-kicker-2nd-blue-inline-drop-target`, `switch.matrix-4`, `switch.matrix-5`: saucer: the kicker and the switch share the hole.
- `device.outhole-kicker`, `switch.matrix-1`: outhole: the kicker at the contact of the ball it serves; the coil sits further right on top of the board.
- `device.left-thumper-bumper`, `device.bottom-thumper-bumper`, `device.right-thumper-bumper`, `switch.matrix-38`, `switch.matrix-39`, `switch.matrix-40`, `lamp.right-thumper-bumper-12`, `lamp.bottom-thumper-bumper-28`, `lamp.left-thumper-bumper-44`: coil, skirt switch and lamp of a thumper bumper at the bumper's centre.
- `switch.matrix-27`, `switch.matrix-28`, `switch.matrix-29`, `switch.matrix-30`, `switch.matrix-31`, `switch.matrix-32`, `switch.matrix-33`, `switch.matrix-34`, `switch.matrix-35`, `switch.matrix-17`: a target that stands in a larger opening is checked against the opening and not against a mark of its own.
- `every playfield lamp except 12, 28, 44, 59, 66, 82, 98 and 113`: a lamp below an insert or a star button at the centre of the insert or button.
- `switch.matrix-15`: the panel tilt hangs below the wood; two photographs of the underside give its place, and the placement is the point of the playfield above its weight.
- `switch.matrix-36.sensor.2`, `switch.matrix-37.sensor.2`: the front leaf contact of a slingshot shares its slot with a general illumination socket; both have the centre of the slot.

## Excluded objects

- The table's switch 18 and switch 19 objects, its slingshot walls and its ball drain and release objects are not used: those contacts are measured.
- The table's lights at the rear edge and in the left lane are used only as checks of measured sockets. One of them, Light66e, is lit with lamp 66 but stands at the socket of lamp 113.
- L59 is not used: it stands 0.031 away from the socket hole of the credit lamp.
- The table's GI lights are not used as positions: the sockets are measured on the scan and on photographs.
- The lights with a letter suffix that are not named in a device, the bumper light overlays and the flasher objects are render helpers.
