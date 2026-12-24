# Medusa (Bally 1981) spatial audit

Coverage: **author_ready**. Author ready: every playfield device has a validated placement, from a table point that the playfield confirms or from photographs of the machine, and no authoring question is open.

The coordinate frame is the retained table by JPSalas at SHA-256 `35598302510b003baf68b5f9a274010b7325e639206c33203ff802f758eb7c3f` (extraction of 836 files, 10,173,989 bytes, canonical manifest `9754b28148f1c2661fbcd795e97b5e45bb514eadfd6715febd0ecc7c8c26021c`), 952 x 1974. Table coordinates carry six places, measured ones three.

There are 197 placements, all validated. Every other device carries a `not_applicable` record (27 cabinet_or_service, 32 dip_switch, 3 internal_nonvisual, 41 unused, 2 virtual).

## Table points checked against the playfield

The table draws a cleaned scan of the bare board edge to edge. Readers who had not seen any table data measured its inserts, slots and holes. 85 table objects were compared with the part they stand for: the largest offset is 0.0116, the limit 0.015. 14 more stand in larger openings, and each lies inside its opening.

The comparison also shows which insert each light of the table stands at. Lamps 14 and 46 stand at each other's inserts: the table lights the insert marked 90 for lamp 14, which the wiring sheets name 30K. The ROM decides it. In two runs it pays 30,000 while lamp 14 is lit and 90,000 while lamp 46 is lit (`evidence/runtime/by35/medusa-1981-colossus-bonus.json`).

## Parts measured on photographs

One owner moved a Medusa from its original board to a reproduction board and photographed both from above and below. The two boards are independent pieces of wood, so a hole that agrees on both is not a slip of one of them.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `playfield-picture` | pf_.jpg from the retained table: its playfield picture, a cleaned scan of the bare board that the table draws edge to edge | the frame itself | - | - |
| `cpr-assembled` | Pinside post 6303977: the new board from above, finished, plastics on | 64 | 0.0108 | 0.0118 |
| `cpr-lit` | Pinside post 6286441: the new board from above with its inserts, G.I. and most parts fitted and the lamps lit | 75 | 0.0082 | 0.0086 |
| `cpr-top` | Pinside post 6257921: the new reproduction board from above, bare | 86 | 0.0063 | 0.0074 |
| `cpr-underside-bare` | Pinside post 6260896: the new board's underside with only the inserts fitted | 72 | 0.006 | 0.0067 |
| `cpr-underside-front` | Pinside post 6270072: the front half of the new board's underside | 34 | 0.0075 | 0.0092 |
| `cpr-underside-rear` | Pinside post 6270072: the rear half of the new board's underside | 29 | 0.0057 | 0.0068 |
| `cpr-underside-sockets` | Pinside post 6262104: the new board's underside with the lamp sockets being fitted | 74 | 0.0074 | 0.0081 |
| `cpr-underside-wired` | Pinside post 6286441: the new board's underside, wired and with its mechanisms | 24 | 0.006 | 0.0108 |
| `old-front-top` | Pinside post 6297383: the front half of the machine's stripped original board | 33 | 0.0057 | 0.0081 |
| `old-top` | Pinside post 6257921: the machine's original board from above before the swap, fully fitted | 70 | 0.0111 | 0.0116 |
| `old-underside-sockets` | Pinside post 6258716: the original board's underside, stripped to its lamp sockets | 42 | 0.0106 | 0.0133 |
| `old-underside-wired` | Pinside post 6257921: the original board's underside, wired and with its mechanisms | 21 | 0.0087 | 0.0097 |

Every check of a position lies within 0.02. A position that the controls do not surround passes the extrapolation test of `docs/SPATIAL.md` on one page of each board.

| Position | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `flipper.left-shaft` | 0.279 | 0.828 | 0.003, 0.0031, 0.0029, 0.0071 |
| `flipper.right-shaft` | 0.63 | 0.826 | 0.0023, 0.0023, 0.0018, 0.0068 |
| `front.big-hole` | 0.107 | 0.925 | 0.0024 (extrapolated), 0.0015 (extrapolated) |
| `front.rail-screw-front` | 0.974 | 0.859 | 0.0031 (extrapolated) |
| `front.rail-screw-rear` | 0.975 | 0.789 | 0.0006 (extrapolated), 0.0017 (extrapolated), 0.0014 (extrapolated) |
| `gi.bank-front` | 0.843 | 0.494 | 0.0072, 0.0057 |
| `gi.bank-rear` | 0.86 | 0.449 | 0.002, 0.0027, 0.008 (extrapolated), 0.0145 |
| `gi.lane-guide-left` | 0.165 | 0.795 | 0.0058, 0.0041, 0.0048, 0.0065 (extrapolated), 0.0081, 0.0083 (extrapolated), 0.0007 |
| `gi.lane-guide-right` | 0.746 | 0.795 | 0.0037, 0.0021, 0.0026, 0.0031 (extrapolated), 0.0032, 0.0013 (extrapolated), 0.0033 (extrapolated), 0.0009 |
| `gi.left-flipper-inner` | 0.356 | 0.845 | 0.0154 |
| `gi.left-flipper-outer` | 0.315 | 0.837 | 0.0084 |
| `gi.left-lane` | 0.068 | 0.145 | 0.0013 (extrapolated), 0.003 (extrapolated), 0.0047 (extrapolated), 0.0165 |
| `gi.left-slingshot-front` | 0.225 | 0.747 | 0.0046, 0.0117 |
| `gi.left-slingshot-rear` | 0.178 | 0.699 | 0.0028 |
| `gi.post` | 0.41 | 0.897 | 0.0127, 0.0109 (extrapolated) |
| `gi.rear-left-inner` | 0.164 | 0.019 | 0.003 (extrapolated), 0.0068 (extrapolated), 0.0027 (extrapolated), 0.0162 |
| `gi.rear-left-outer` | 0.07 | 0.026 | 0.0011 (extrapolated), 0.007 (extrapolated), 0.0125 (extrapolated), 0.0087 |
| `gi.rear-right-inner` | 0.749 | 0.015 | 0.006 (extrapolated), 0.0089 (extrapolated), 0.0012 (extrapolated) |
| `gi.rear-right-middle` | 0.84 | 0.043 | 0.0058 (extrapolated), 0.0099 (extrapolated), 0.0004 (extrapolated) |
| `gi.rear-right-outer` | 0.929 | 0.052 | 0.0078 (extrapolated), 0.0122 (extrapolated), 0.0007 (extrapolated), 0.0144 |
| `gi.right-flipper-inner` | 0.539 | 0.848 | 0.0025 |
| `gi.right-flipper-outer` | 0.581 | 0.837 | 0.0019 |
| `gi.right-slingshot-front` | 0.682 | 0.749 | 0.0013, 0.0056 |
| `gi.right-slingshot-rear` | 0.732 | 0.695 | 0.0045 |
| `gi.target-1` | 0.058 | 0.456 | 0.0108 (extrapolated), 0.0089 (extrapolated), 0.0037 |
| `gi.target-2` | 0.053 | 0.495 | 0.0161 (extrapolated), 0.0056 (extrapolated), 0.0035 |
| `gi.target-3` | 0.047 | 0.537 | 0.0106 (extrapolated), 0.0032 (extrapolated), 0.0019 |
| `gi.upper-left` | 0.181 | 0.287 | 0.0064, 0.0044, 0.0045, 0.0077 (extrapolated), 0.0079 |
| `gi.upper-right` | 0.85 | 0.132 | 0.0029, 0.0021, 0.0008, 0.004, 0.0002, 0.018 |
| `gi.upper-right-slingshot` | 0.756 | 0.244 | 0.0018, 0.0019, 0.0016 |
| `lamp.credit` | 0.169 | 0.878 | 0.0032 (extrapolated), 0.0033 (extrapolated), 0.0058 (extrapolated), 0.0069 (extrapolated), 0.0004 (extrapolated), 0.0032 (extrapolated) |
| `outhole` | 0.466 | 0.953 | 0.0021 (extrapolated), 0.0013 (extrapolated), 0.0052 (extrapolated), 0.0013 (extrapolated) |
| `rebound.right-lane` | 0.8 | 0.139 | 0.0027, 0.0045, 0.002, 0.0028, 0.0023, 0.003, 0.0036 |
| `rebound.right-side` | 0.807 | 0.425 | 0.004, 0.0014, 0.005 (extrapolated), 0.0041 |
| `slingshot.left-front` | 0.245 | 0.748 | 0.002, 0.0019, 0.0043, 0.0027, 0.0035 |
| `slingshot.left-middle` | 0.227 | 0.722 | 0.0025, 0.0028, 0.0036, 0.0022 |
| `slingshot.left-rear` | 0.2 | 0.698 | 0.0009, 0.0119, 0.0013, 0.0011 |
| `slingshot.right-front` | 0.665 | 0.747 | 0.0013, 0.0014, 0.0049, 0.0002, 0.0024 |
| `slingshot.right-middle` | 0.684 | 0.724 | 0.0043, 0.0049, 0.0028, 0.0032 |
| `slingshot.right-rear` | 0.712 | 0.697 | 0.0014, 0.0026, 0.0017, 0.0021 |
| `slingshot.upper-right-inner` | 0.715 | 0.263 | 0.004, 0.0019 |
| `slingshot.upper-right-outer` | 0.756 | 0.244 | 0.0018, 0.0019 |
| `spinner` | 0.513 | 0.36 | 0.0008, 0.0014, 0.0012, 0.0014, 0.0025 |

### Extrapolated positions

Beyond the hull: how far the controls leave the part outside. Hold-out: how far outside the remaining controls the held-out ones lay, and the worst error of their prediction.

| Position | Pages apart | Page | Beyond the hull | Hold-out | Controls held out | Worst error |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| `front.big-hole` | 0.0024 | `cpr-underside-bare` | 0.1391 | 0.2823 | 29 | 0.0097 |
| `front.big-hole` | 0.0024 | `old-front-top` | 0.1391 | 0.3589 | 25 | 0.0077 |
| `front.rail-screw-front` | 0.0031 | `cpr-underside-sockets` | 0.0665 | 0.1867 | 3 | 0.0025 |
| `front.rail-screw-front` | 0.0031 | `old-underside-sockets` | 0.0692 | 0.225 | 2 | 0.0012 |
| `front.rail-screw-rear` | 0.0014 | `cpr-top` | 0.1326 | 0.2771 | 22 | 0.011 |
| `front.rail-screw-rear` | 0.0014 | `old-underside-sockets` | 0.1872 | 0.3756 | 17 | 0.0192 |
| `gi.left-lane` | 0.0047 | `cpr-top` | 0.0415 | 0.1562 | 10 | 0.0066 |
| `gi.left-lane` | 0.0047 | `old-underside-sockets` | 0.0461 | 0.1562 | 7 | 0.01 |
| `gi.post` | 0.0127 | `old-underside-sockets` | 0.0196 | 0.225 | 2 | 0.0012 |
| `gi.post` | 0.0127 | `cpr-underside-front` | 0.0 | - | - | 0.0087 |
| `gi.rear-left-inner` | 0.0027 | `cpr-top` | 0.0681 | 0.1452 | 8 | 0.0079 |
| `gi.rear-left-inner` | 0.0027 | `old-underside-sockets` | 0.0694 | 0.1452 | 8 | 0.0083 |
| `gi.rear-left-outer` | 0.0125 | `cpr-top` | 0.0799 | 0.1679 | 5 | 0.0022 |
| `gi.rear-left-outer` | 0.0125 | `old-underside-sockets` | 0.0919 | 0.189 | 7 | 0.0073 |
| `gi.rear-right-inner` | 0.0012 | `cpr-top` | 0.0892 | 0.1836 | 14 | 0.01 |
| `gi.rear-right-inner` | 0.0012 | `old-underside-sockets` | 0.0901 | 0.1836 | 14 | 0.0123 |
| `gi.rear-right-middle` | 0.0004 | `cpr-top` | 0.0664 | 0.1452 | 9 | 0.0088 |
| `gi.rear-right-middle` | 0.0004 | `old-underside-sockets` | 0.0664 | 0.1452 | 9 | 0.0083 |
| `gi.rear-right-outer` | 0.0007 | `cpr-top` | 0.0618 | 0.1452 | 9 | 0.0088 |
| `gi.rear-right-outer` | 0.0007 | `old-underside-sockets` | 0.0618 | 0.1452 | 9 | 0.0083 |
| `gi.target-1` | 0.0108 | `cpr-underside-sockets` | 0.0115 | 0.026 | 4 | 0.0096 |
| `gi.target-1` | 0.0108 | `old-underside-sockets` | 0.0278 | 0.2119 | 2 | 0.006 |
| `gi.target-2` | 0.0161 | `cpr-underside-sockets` | 0.0149 | 0.0671 | 5 | 0.01 |
| `gi.target-2` | 0.0161 | `old-underside-sockets` | 0.0359 | 0.2119 | 2 | 0.006 |
| `gi.target-3` | 0.0106 | `cpr-underside-sockets` | 0.0213 | 0.0671 | 2 | 0.0038 |
| `gi.target-3` | 0.0106 | `old-underside-sockets` | 0.0439 | 0.2119 | 2 | 0.006 |
| `lamp.credit` | 0.0004 | `cpr-top` | 0.077 | 0.1775 | 4 | 0.0058 |
| `lamp.credit` | 0.0004 | `old-front-top` | 0.077 | 0.2108 | 4 | 0.0052 |
| `outhole` | 0.0013 | `cpr-underside-bare` | 0.0703 | 0.1766 | 10 | 0.0041 |
| `outhole` | 0.0013 | `old-front-top` | 0.0716 | 0.2065 | 10 | 0.009 |

## Raised and hanging parts

The gates, the spinner and the upper flippers stand above the board, the zipper's leaf switch and the panel tilt hang below it. Each was located from two photographs, one of each board.

| Part | x | y | Height | Largest pixel distance | Table object |
| --- | ---: | ---: | ---: | ---: | --- |
| `gate-A` | 0.098 | 0.255 | 62 | 2.1 | - |
| `gate-B` | 0.097 | 0.312 | 64 | 1.6 | - |
| `gate-C` | 0.839 | 0.195 | 65 | 2.9 | - |
| `gate-D` | 0.818 | 0.312 | 66 | 2.9 | - |
| `spinner` | 0.458 | 0.357 | 93 | 0.6 | sw33, 0.005 |
| `upper-flipper-left` | 0.31 | 0.308 | 41 | 0.9 | LeftFlipper2, 0.005 |
| `upper-flipper-right` | 0.604 | 0.307 | 56 | 7.4 | RightFlipper2, 0.005 |
| `display-1` | 0.371 | 0.54 | -8 | 1.4 | display.6, 0.005 |
| `display-2` | 0.454 | 0.54 | -8 | 1.0 | display.7, 0.002 |
| `display-3` | 0.536 | 0.54 | -7 | 1.1 | display.8, 0.003 |
| `movable-flipper-contact` | 0.367 | 0.383 | -54 | 8.8 | - |
| `panel-tilt` | 0.802 | 0.852 | -64 | 1.7 | - |

The stack of the panel tilt is graded high on the reproduction board and low on the original one, where loose wiring covers its blade; the two lines of sight still meet within 1.7 pixels.

## Rear light bar

The 21 bulbs of the bar and the three of its bracket stand on the back panel, behind the board. The table models the 21 bodies. Nine of them are lit on the photograph of the finished board and lie at most 0.0067 beside the table's bulbs; the row of sockets photographed from behind has the table's spacing within 0.0023; the bracket's three sockets lie at most 0.011 from the table's lights behind the back targets. Their y is given as the rear edge, 0.

## Rejected

- `switch.matrix-8`: Fit of the manual's location drawing, Figure V. It puts the outhole behind the Shield post; the photographs of both boards measure it at the front edge.

## Projections

- `switch.matrix-37`, `switch.matrix-38`, `switch.matrix-39`, `switch.matrix-40`, `coil.bottom-left-thumper-bumper`, `coil.bottom-right-thumper-bumper`, `coil.top-left-thumper-bumper`, `coil.top-right-thumper-bumper`: skirt switch and coil of a thumper bumper, both at the bumper's centre.
- `coil.4-drop-target-reset-close-movable-flipper`, `coil.7-drop-target-reset-1-top-drop-target`: the reset coil of a target bank at one of its middle targets (target C of the right bank, target 4 of the seven); the coil hangs below the wood and is not measured.
- `coil.7-drop-target-reset-1-top-drop-target`, `coil.2-3-top-drop-target-knockdown`, `coil.4-5-top-drop-target-knockdown`, `coil.6-7-top-drop-target-knockdown`: a knockdown coil at the drop target it releases.
- `coil.knocker-open-movable-flipper`, `coil.4-drop-target-reset-close-movable-flipper`: the zipper's latch and reset coils at the mechanism's leaf switch below the board.
- `coil.outhole-saucer-kicker`, `switch.matrix-8`, `switch.matrix-19`: the kicker and the switch of the outhole and of the saucer share the hole.
- `switch.matrix-1`, `switch.matrix-2`, `switch.matrix-3`, `switch.matrix-4`, `switch.matrix-12`, `switch.matrix-13`, `switch.matrix-14`, `switch.matrix-42`, `switch.matrix-43`, `switch.matrix-44`, `switch.matrix-45`, `switch.matrix-46`, `switch.matrix-47`, `switch.matrix-48`: a target that stands in a larger opening is compared with the opening and not with a mark of its own.
- `switch.matrix-25`, `switch.matrix-26`, `switch.matrix-28`: a wire gate halfway between the two bearings of its wire; the leaf switch sits beside it.
- every playfield lamp below an insert: the lamp at the centre of its insert.
- `lamp.aux-65`, `lamp.aux-81`, `lamp.aux-97`, `lamp.aux-113`, `lamp.aux-66`, `lamp.aux-82`, `lamp.aux-98`, `lamp.aux-114`, `lamp.aux-67`, `lamp.aux-83`, `lamp.aux-99`, `lamp.aux-115`, `lamp.aux-68`, `lamp.aux-84`, `lamp.aux-100`, `lamp.aux-116`, `lamp.aux-69`, `lamp.aux-85`, `lamp.aux-101`, `lamp.aux-117`, `lamp.main-60`, `lamp.main-47`, `gi.general-illumination`: bulbs of the rear light bar and its bracket: the table's x and the rear edge, y 0. The bar stands on the back panel; the photographs put its bulbs up to 0.03 behind the edge of the board. The last device only for `.back-target-left` and `.back-target-right`.

## Excluded objects

- BallRelease and Drain are the table's serve anchor and ball catcher, not the outhole.
- l14 and l46 stand at each other's inserts: the position of each is used for the other lamp.
- l59 lies on the table's apron, 0.022 from the measured credit indicator socket.
- l47b and l47d are drawn as lamp 47 by the table; they are the two general illumination sockets of the bracket.
- The table's gi and flipperlight lights are helpers. Those that stand near a measured socket serve as checks. gi22 and gi29 lie 0.021 from the rear slingshot sockets, more than the limit, and are not used.
- The gate triggers sw25, sw25a, sw26 and sw28 lie up to 0.04 beside the measured gates and are not used.
