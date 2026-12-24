# Flash Gordon (Bally 1981) spatial audit

Coverage: **author_ready**. Author ready: every playfield device has a validated placement, from a table point that the bare playfield scan confirms or from the photo register, and no authoring question is open.

The coordinate frame is the retained table 2.0 by rothbauerw and bord at SHA-256 `b2c5ea9eac7e4b7b6cf8f81809482b3d31ee9f1cb23a8242df0e7c2bf2790b0e` (extraction of 1447 files, 168,438,120 bytes, canonical manifest `50810dd697738d98061624512a948cec08ca6eaad037d5dd61d3a7d9935fc775`). Its bounds are 952.941 x 1976.47. Table coordinates are x/952.941 and y/1976.47 rounded to six places; measured coordinates carry three.

There are 159 placements, all validated. Every other device carries a `not_applicable` record (28 cabinet_or_service, 32 dip_switch, 61 unused, 2 virtual).

## Table points checked against the playfield

An older table of the same author carries a flat scan of a bare playfield (`FGPlayfield.png`, SHA-256 `479762fb4549e6a7d0a22549bf4d081858dc9bb78b2c73b955baab52173b085a`) with its printed inserts, slots and holes. A reader who had not seen any table data measured them. 83 table objects were then compared with the part they stand for: the largest offset is 0.0149, against a limit of 0.015. 11 more objects stand in larger openings (the two banks, the top target, the side targets and the outhole), and each lies inside its opening.

In the front half of the playfield the scan lies about 0.008 of the length off the table 2.0, always to the same side. Table points and measured points therefore differ by that much there. It is well inside both limits, and nothing was shifted to hide it.

The comparison also shows which insert each light of the table stands at: L10 and L58 at each other's inserts beside the right side targets, and L15 and L31 at each other's outlane inserts. The definition uses the position of the insert that carries the lamp's wire and colour.

## Parts measured on the scan and on photographs

The table does not show the general illumination sockets, the four sockets behind Ming's face, the slingshot, rebound and panel tilt contacts or the credit lamp reliably. They were measured on the scan and compared with photographs of three machines.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `playfield-scan` | FGPlayfield.png from rothbauerw's older table 1.0: a flat scan of a real bare playfield (drilled holes, dimples, routed slots), which that table draws edge to edge | the frame itself | - | - |
| `topside` | Pinside post 4529901: a third playfield from above with its plastics off, player's end at the left, right side at the bottom | 57 | 0.0158 | 0.0164 |
| `underside-a-front` | Pinside post 8455388: the underside with the lamp sockets in and the harness out, player's end at the left, right side at the top; front part | 67 | 0.0096 | 0.0111 |
| `underside-a-rear` | Pinside post 8455388: the underside with the lamp sockets in and the harness out, player's end at the left, right side at the top; rear part | 22 | 0.0122 | 0.0181 |
| `underside-a-wired` | Pinside post 8440889: the wired underside, player's end at the left, right side at the top | 25 | 0.0064 | 0.0087 |
| `underside-b-front` | Pinside post 6060267: another machine's underside with its lamp sockets in, rear edge at the top, left side at the right; front part | 67 | 0.0113 | 0.0124 |
| `underside-b-rear` | Pinside post 6060267: another machine's underside with its lamp sockets in, rear edge at the top, left side at the right; rear part | 26 | 0.0125 | 0.0138 |
| `underside-b-wired` | Pinside post 6037272: the other machine's wired underside, player's end at the top, left side at the left | 6 | 0.0043 | 0.013 |
| `underside-bare` | Pinside post 8475719: the stripped underside of a playfield, player's end at the left, right side at the top | 100 | 0.0121 | 0.0125 |

Each position is confirmed on another page or by a table object; the largest offset is 0.0181 against a limit of 0.02. For `gi.left-edge-1`, `gi.left-edge-3`, `gi.top-left`, `gi.top-mid`, `gi.top-right-1`, `gi.top-right-2`, `gi.top-target-slot`, `lamp.59` the controls do not surround the point on the pages that check it. Each of these points is itself read on the scan, which generation enforces, so only the check is an extrapolation.

| Position | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `flipper.left` | 0.279 | 0.843 | 0.0042, 0.0099 |
| `flipper.right` | 0.625 | 0.843 | 0.0008, 0.0099 |
| `flipper.upper-right` | 0.827 | 0.238 | 0.0052, 0.0026 |
| `lamp.59` | 0.166 | 0.892 | 0.0038 (extrapolated), 0.0116 |
| `lamp.68.1` | 0.263 | 0.301 | 0.0045, 0.002, 0.0181 (extrapolated), 0.0026, 0.0015, 0.0051 |
| `lamp.68.2` | 0.35 | 0.31 | 0.0018, 0.0019, 0.0035, 0.0046, 0.0044 |
| `lamp.84.1` | 0.203 | 0.237 | 0.0089, 0.0111, 0.0048 |
| `lamp.84.2` | 0.366 | 0.256 | 0.0066, 0.002 (extrapolated), 0.004 (extrapolated), 0.0095, 0.0059 |
| `solenoid.14` | 0.205 | 0.714 | 0.0017, 0.0035 (extrapolated) |
| `solenoid.15` | 0.703 | 0.714 | 0.0013, 0.0018 |
| `switch.29.left` | 0.118 | 0.399 | 0.0009, 0.003 (extrapolated) |
| `switch.29.upper` | 0.348 | 0.199 | 0.0031, 0.008 |
| `switch.35.front` | 0.687 | 0.741 | 0.002, 0.0031 |
| `switch.35.rear` | 0.724 | 0.688 | 0.0014, 0.0017 |
| `switch.36.front` | 0.22 | 0.741 | 0.0026, 0.0047 (extrapolated) |
| `switch.36.rear` | 0.183 | 0.688 | 0.0024, 0.0037 |
| `switch.5.left-bank` | 0.073 | 0.499 | 0.0026, 0.0033 (extrapolated) |
| `switch.5.top-bank` | 0.23 | 0.12 | 0.0033, 0.0057 (extrapolated) |
| `switch.7` | 0.859 | 0.849 | 0.0105 |

## General illumination

The playfield string has 34 sockets: 32 measured ones and the caps of the left and right thumper bumpers. The playfield sheet prints no count. A reader listed every open hole and slot of the bare playfield, 48 in all; each has a known use. On the undersides of two machines with their sockets in place every socket belongs to a switched lamp or to this list.

The four slingshot sockets are not in holes of their own: they stand in the outer ends of the slots that hold the leaf contacts. The sockets on the right are checked on one photograph only. On the other one their raised barrels appear about 0.027 away from the slot, which is more than the limit, so that photograph is not used for them.

| Socket | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `gi.diagonal-1` | 0.281 | 0.199 | 0.0046, 0.0092 |
| `gi.left-arc-inner` | 0.188 | 0.106 | 0.0012, 0.0063, 0.0064 |
| `gi.left-edge-1` | 0.058 | 0.282 | 0.0063 (extrapolated), 0.0054 (extrapolated), 0.0046 (extrapolated), 0.0079 (extrapolated), 0.0101 (extrapolated) |
| `gi.left-edge-2` | 0.062 | 0.384 | 0.0019, 0.0019, 0.0025 |
| `gi.left-edge-3` | 0.048 | 0.477 | 0.0021 (extrapolated), 0.0043 (extrapolated), 0.0019 (extrapolated) |
| `gi.left-edge-4` | 0.06 | 0.589 | 0.0045, 0.0074, 0.0061 |
| `gi.left-rail-top` | 0.16 | 0.155 | 0.0024, 0.0077, 0.0117 |
| `gi.lower-left-inner` | 0.21 | 0.815 | 0.0027, 0.003 (extrapolated), 0.0022 (extrapolated) |
| `gi.lower-left-wing` | 0.151 | 0.793 | 0.0023, 0.0026 (extrapolated), 0.0009 (extrapolated) |
| `gi.lower-right-inner` | 0.699 | 0.814 | 0.002, 0.0026 (extrapolated), 0.0042 (extrapolated) |
| `gi.lower-right-wing` | 0.759 | 0.792 | 0.0019, 0.0034 (extrapolated), 0.0049 (extrapolated) |
| `gi.mid-white-2` | 0.594 | 0.291 | 0.0087, 0.0087 (extrapolated), 0.0045 (extrapolated), 0.0111 |
| `gi.mid-white-3` | 0.709 | 0.317 | 0.011, 0.0072 (extrapolated), 0.0124 (extrapolated), 0.0098 |
| `gi.mid-white-4` | 0.57 | 0.346 | 0.0033, 0.0047, 0.0024, 0.006 (extrapolated) |
| `gi.mid-white-5` | 0.775 | 0.347 | 0.0125, 0.0111 (extrapolated), 0.0019 (extrapolated), 0.0107 (extrapolated) |
| `gi.right-green` | 0.868 | 0.453 | 0.0059, 0.0039 (extrapolated), 0.001 (extrapolated) |
| `gi.right-lower-1` | 0.855 | 0.508 | 0.0021, 0.0037, 0.0023 |
| `gi.right-lower-2` | 0.86 | 0.56 | 0.0032, 0.0031 (extrapolated), 0.002 |
| `gi.right-mid-1` | 0.854 | 0.181 | 0.0024, 0.0058, 0.0127 |
| `gi.right-mid-2` | 0.86 | 0.283 | 0.0065, 0.0073 (extrapolated) |
| `gi.sling-left-front` | 0.205 | 0.744 | 0.0129, 0.007 |
| `gi.sling-left-rear` | 0.169 | 0.691 | 0.0114, 0.0086 |
| `gi.sling-right-front` | 0.703 | 0.743 | 0.0118 |
| `gi.sling-right-rear` | 0.739 | 0.691 | 0.0104 |
| `gi.star-top-left-front` | 0.082 | 0.065 | 0.0065, 0.0024, 0.0076 |
| `gi.star-top-left-rear` | 0.253 | 0.028 | 0.0057, 0.0073 (extrapolated), 0.004 |
| `gi.top-left` | 0.068 | 0.025 | 0.0062 (extrapolated), 0.0096 (extrapolated), 0.0064 (extrapolated) |
| `gi.top-mid` | 0.623 | 0.021 | 0.0027 (extrapolated), 0.0068 (extrapolated), 0.0102 (extrapolated) |
| `gi.top-pill` | 0.725 | 0.077 | 0.0018, 0.0016, 0.0011 |
| `gi.top-right-1` | 0.881 | 0.03 | 0.0032 (extrapolated), 0.0028 (extrapolated), 0.0128 (extrapolated) |
| `gi.top-right-2` | 0.905 | 0.066 | 0.0084 (extrapolated), 0.0106 (extrapolated), 0.0043 (extrapolated) |
| `gi.top-target-slot` | 0.368 | 0.013 | 0.0038 (extrapolated), 0.0074 (extrapolated) |

## Projections

- `device.four-drop-target-reset`, `device.three-drop-target-reset`, `device.in-line-drop-target-reset`: the reset coil of a target bank at the mean position of the targets it raises; the coil itself hangs below the wood and is not measured.
- `device.single-drop-target-reset`, `device.single-drop-target-pull-down`: both coils of the single drop target at the target they move.
- `device.saucer-kick-down`, `device.saucer-kick-up`, `switch.saucer`, `device.outhole-kicker`, `switch.outhole`: saucer and outhole: the kickers and the switch share the hole.
- `device.left-thumper-bumper`, `device.right-thumper-bumper`, `device.top-thumper-bumper`, `switch.top-thumper-bumper`, `switch.right-thumper-bumper`, `switch.left-thumper-bumper`, `lamp.top-thumper-bumper`, `gi.general-illumination`: coil, skirt switch and lamp of a thumper bumper at the bumper's centre; the last device only for its placements `.left-thumper-bumper` and `.right-thumper-bumper`.
- `switch.four-drop-target-a-bottom`, `switch.four-drop-target-b`, `switch.four-drop-target-c`, `switch.four-drop-target-d-top`, `switch.three-drop-target-top`, `switch.three-drop-target-middle`, `switch.three-drop-target-bottom`, `switch.top-target`, `switch.right-side-lower-target`, `switch.right-side-upper-target`: a target that stands in a larger opening is checked against the opening and not against a mark of its own.
- `every playfield lamp except 14, 59, 68 and 84`: a lamp below an insert or a star button at the centre of the insert or button.
- `gi.general-illumination`: `.sling-*` are the centres of the rounded outer ends of the slingshot slots, where the sockets stand beside the leaf contacts.

## Excluded objects

- L100a and L100b, the lights of the two rollover buttons at the top left, are not lamp 100. The two buttons are general illumination positions here.
- MING_001 to MING_004, creditlight and the table's flippers are used only as checks of measured positions.
- The table's GI lights are not used as positions: the sockets are measured on the scan and on photographs.
- The table's walls and primitives for the slingshots, rebounds and switch 5 are not used: the slots and holes of those contacts are measured.
- The lights with a letter suffix, the bumper light overlays and the flasher objects are render helpers.
