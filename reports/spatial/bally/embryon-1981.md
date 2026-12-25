# Embryon spatial audit

Every device of the playfield has a validated position. The definition is `author_ready`.

## Frame

`x` runs from the left edge (0) to the right (1), `y` from the back box end (0) to the apron end (1). The frame is
the playfield of both retained tables, 1257 by 1974 VPX units. Their playfield picture is a flat scan of an original,
bare board, so a point on the picture is a point of the table. A second copy of the same scan
(`by-machine/bally.embryon.1981/library-scan`, manifest SHA-256 `24b507a320ab7ef530a584836719be5625ddf2aa2a1cd315b7f9d38ad5edd0f2`)
still has the inserts that the tables cut out; 23 matched features of the two coincide.

## Method

`tools/seeds/bally/embryon-1981-photo-register.json` holds every pixel read. `tools/playfield_register.py` fits each
photograph to the scan with crisp parts (inserts, drilled holes, lane slots) as controls and carries every read into
the frame. A position on the scan is accepted when at least one photograph of a real machine puts the same opening
within 0.020 of it, and a part that stands in no opening of its own is measured on one photograph and confirmed on
another. The fits' own errors, with each control left out in turn, are in this table:

| Page | Machine | Picture | Controls | Largest residual | Largest error of a left-out control |
|---|---|---|---:|---:|---:|
| library-scan | scanned board | Embryon075DPIScanEdit11.tif | 23 | 0.0000 | 0.0000 |
| lit | first machine | a-lit-2054438-8.jpg | 40 | 0.0033 | 0.0041 |
| second-underside | second machine | b-underside-lit-1547979-35.jpg | 23 | 0.0120 | 0.0132 |
| third-underside | third machine | image-13.jpg | 28 | 0.0113 | 0.0124 |
| top | first machine | a-top-2013201-2.jpg | 113 | 0.0108 | 0.0111 |
| top-left | first machine | a-top-left-2013201-4.jpg | 113 | 0.0117 | 0.0120 |
| underside | first machine | a-underside-2013201-3.jpg | 32 | 0.0065 | 0.0078 |
| underside-front | first machine | a-underside-front-2022927-94.jpg | 50 | 0.0059 | 0.0074 |
| underside-middle | first machine | a-underside-middle-2022927-95.jpg | 41 | 0.0059 | 0.0063 |
| underside-rear | first machine | a-underside-rear-2022927-96.jpg | 36 | 0.0088 | 0.0103 |

The first machine's four underside pictures and three pictures from above are of one board. The second and third machine
are different boards, so where they appear a position rests on more than one machine. The photographs from Pinside are in
`by-machine/bally.embryon.1981/pinside` (manifest SHA-256 `30709d1b951270bc2b1c3486d4e6fee7461cd3f0aa0ac17fbe63283e595c7eec`);
the third machine's picture is IPDB's.

The eight `screw-` controls of the two pictures from above are drilled holes that a program measured as the middle of a
dark spot, so that the controls reach the edges of the board.

## What the photographs do not surround

A fit is safest inside its controls. For these openings no photograph has controls all around the point:
gi-1, gi-8, lamp-119-flipsave, release-front, release-rear, saucer-arrow. They are clear openings on the scan itself, which is what gives their position; the photographs confirm
only that the part is there, at the distances in the last table.

`gi-22` is a clear round opening on the scan as well and needs no fit. The controls do not surround it either, but its photographs
pass the test below too. `outhole-switch` hangs under the wood and shows in no opening of its own, so its position does rest on fits outside
their controls. The register accepts such a point only when photographs of two machines put it at the same place, and when each fit, made again
without its outermost controls on that side, predicts them within 0.020 over at least twice the point's distance beyond the controls:

| Position | Photograph | Beyond its controls | Controls left out | Distance they prove | Their largest error | The two photographs apart |
|---|---|---:|---:|---:|---:|---:|
| gi-22 | underside-front | 0.0437 | 2 | 0.2186 | 0.0024 | 0.0029 |
| gi-22 | third-underside | 0.0514 | 2 | 0.1321 | 0.0098 | 0.0029 |
| outhole-switch | underside-front | 0.0018 | 2 | 0.2183 | 0.0050 | 0.0097 |
| outhole-switch | third-underside | 0.1085 | 4 | 0.2350 | 0.0172 | 0.0097 |

## Which point stands for which device

- Lamps and general illumination: the opening of the insert or socket. Six bulbs without an opening of their own are
  measured at the socket: the three of the center captive balls (70, 86), the #44 in the flasher circuit (56), and the
  two star-button and bumper kinds at the middle of the button or bumper.
- Lane switches and the spinner: the slot or opening through which the wire works the switch. The spinner's switch stands to
  the right of the spinner itself.
- Drop targets: the slot, for a bank its third of the slot. Fixed targets: the slot of the target.
- Slingshots: two leaf contacts each, one in the slot on either side of the kicker. Rebounds: the opening of the contact.
- Bumpers, for switch, coil and lamp: the middle of the bumper's opening.
- Flippers: the opening of the shaft.
- The contacts beside the outhole (5), the outhole switch (8), the two inside targets (33, 34) and the panel tilt (7):
  the contact itself, on the undersides. The left contact of 5 stands on top of the wood; its point is where its wire leaves it.

Projections: the reset coils 1, 2 and 3 are placed at the targets they raise and the outhole, saucer and slingshot coils at the
opening they work through, not at the coil under the wood.

Cabinet, coin door and back box devices, the option switches and the displays have no playfield position.

## The tables' own objects

The older table gives its devices as objects and the newer one models 65 bulbs. 96 of 102 points lie within 0.0089 of
the measured opening. The others:

| Table object | Position | Distance | Reason |
|---|---|---:|---|
| Spinner.sw18 | spinner-hole | 0.0360 | the table's point is the middle of the spinner, the measured one the opening of its switch |
| Wall.LeftSlingshot | sling-left-kicker | 0.0184 | the table's point is the middle of the rubber |
| Wall.RightSlingshot | sling-right-kicker | 0.0174 | the table's point is the middle of the rubber |
| Wall.t17x | back-target-slot | 0.0174 | the table's point is on the face of the target |
| Wall.t29 | upper-target-right | 0.0169 | the table's point is on the face of the target |
| Wall.t32 | upper-target-left | 0.0169 | the table's point is on the face of the target |

The older table is version 1.4 (`vpx-sources/bally/embryon-1981/local-v1.4`, extraction manifest SHA-256
`77e7c44ae196fed770dc82cbf2adedd0f725a409ee5230e10818b02d5b9ccae9`), its points are in `tools/seeds/bally/embryon-1981-spatial.json`.
The newer one is UnclePaulie's 2.0.2 (extraction manifest SHA-256 `b54f92817455a7da1716c7929adafab4bf96acfe3a30093d87fa2649eede89d8`), and
`tools/seeds/bally/embryon-1981-bulbs.json` keeps the bounds of its bulbs; a bulb's point is the middle of its mesh.
The tables took no part in the measurement except through the shared playfield picture, so this is a check on both.

## Reads that were not used

Every read was made on the picture alone and then compared. These missed their opening by more than 0.020 or were
found to name another part, and are left out:

- `top` and `top-left`: general illumination opening 11 on `top` (another hole), the center captive opening and the two inside
  target faces (taken for one another), and the face of the rear right outside target (0.0201 and 0.0206), which stands above the board.
- The undersides of the first machine: the ends of the lane switches' wires, which stand 0.026 to 0.041 beside their slots; the
  clamps of the flippers and of the Flipsave flipper, which hang below the board; and four contact stacks that also stand off
  it (left captive target 0.0226, right front rebound 0.0217, right slingshot 0.0214, rear right outside target 0.0234).
- `second-underside`: the opening `gi-1` (0.037), the inserts 66, 82, 98, 115 and 118 (0.021 to 0.030) on a dark, slanted picture, and
  the panel tilt, for which the round opening at the front left corner was read, through which two clamped wires pass.
- `third-underside`: the inserts 10, 26, 42 and 71 (0.023 to 0.024) at the far end of a small picture and insert 99 (another part). Three
  of its controls, the right notch, `gi-25` and `lamp-119`, did not fit the others and were dropped.

The panel tilt (7) is placed at the weight of its blade, on two photographs of the first machine. On the other two machines the switch hangs at the
same place: its bracket and its three blades are visible on both pictures. The weight itself shows on the third machine, about 0.03 to the left,
where the blade is bent further out, and cannot be made out on the dark picture of the second. Neither was used as a measurement.

## Every position

| Position | x | y | Read on | Confirmed on (distance) | Placements |
|---|---:|---:|---|---|---|
| back-target-slot | 0.881 | 0.355 | playfield-scan | top 0.0167, top-left 0.0148, underside-middle 0.0047, underside-rear 0.0106 | placement.switch.17-2 |
| bumper-left-bottom | 0.358 | 0.353 | playfield-scan | top 0.0041, top-left 0.0032, underside-middle 0.0102, underside-rear 0.0025 | placement.switch.39-1, placement.solenoid.11-1, placement.lamp-44-bumperbulb3 |
| bumper-left-top | 0.223 | 0.300 | playfield-scan | top 0.0037, top-left 0.0041, underside-rear 0.0082 | placement.switch.40-1, placement.solenoid.10-1, placement.lamp-60-bumperbulb4 |
| bumper-right-bottom | 0.607 | 0.353 | playfield-scan | top 0.0020, top-left 0.0016, underside-middle 0.0094, underside-rear 0.0040 | placement.switch.37-1, placement.solenoid.13-1, placement.lamp-12-bumperbulb1 |
| bumper-right-top | 0.482 | 0.286 | playfield-scan | top 0.0023, top-left 0.0017, underside-middle 0.0011, underside-rear 0.0006 | placement.switch.38-1, placement.solenoid.12-1, placement.lamp-28-bumperbulb2 |
| button-bottom | 0.834 | 0.218 | playfield-scan | top 0.0016, top-left 0.0013, underside-rear 0.0025 | placement.switch.2-3, placement.lamp.6-1 |
| button-middle | 0.828 | 0.155 | playfield-scan | top 0.0020, top-left 0.0013, underside-rear 0.0022 | placement.switch.2-2, placement.lamp.22-1 |
| button-top | 0.779 | 0.105 | playfield-scan | top 0.0010, top-left 0.0017, underside-rear 0.0024 | placement.switch.2-1, placement.lamp.38-1 |
| captive-centre | 0.482 | 0.338 | playfield-scan | underside-middle 0.0013, underside-rear 0.0013 | - |
| captive-lamp-centre | 0.495 | 0.328 | underside-middle | underside-rear 0.0016 | placement.lamp.86-2 |
| captive-lamp-left | 0.393 | 0.419 | underside-rear | top 0.0026, top-left 0.0026, underside-middle 0.0066 | placement.lamp.86-1 |
| captive-lamp-right | 0.571 | 0.418 | underside-rear | top 0.0019, top-left 0.0023, underside-middle 0.0033 | placement.lamp.70-1 |
| credit-hole | 0.247 | 0.883 | playfield-scan | top 0.0086, top-left 0.0082, lit 0.0067 | placement.lamp.59-1 |
| flash-front | 0.482 | 0.413 | playfield-scan | top 0.0034, top-left 0.0021, underside-middle 0.0009, underside-rear 0.0033 | placement.lamp.56-4 |
| flash-left | 0.422 | 0.335 | playfield-scan | top 0.0026, top-left 0.0032, underside-middle 0.0023, underside-rear 0.0016 | placement.lamp.56-1 |
| flash-rear | 0.482 | 0.380 | playfield-scan | top 0.0019, top-left 0.0032, underside-middle 0.0016, underside-rear 0.0045 | placement.lamp.56-3 |
| flash-right | 0.545 | 0.335 | playfield-scan | top 0.0030, top-left 0.0036, underside-middle 0.0019, underside-rear 0.0018 | placement.lamp.56-2 |
| flasher-control | 0.327 | 0.422 | underside-middle | underside-rear 0.0088 | placement.lamp.56-5 |
| flipper-left | 0.332 | 0.833 | playfield-scan | underside 0.0044, underside-front 0.0079, second-underside 0.0095, third-underside 0.0128 | placement.solenoid.48-1 |
| flipper-right | 0.594 | 0.834 | playfield-scan | underside 0.0084, underside-front 0.0129, second-underside 0.0034, third-underside 0.0158 | placement.solenoid.46-1 |
| flipper-upper | 0.855 | 0.261 | playfield-scan | underside 0.0098 | placement.solenoid.46-2 |
| flipsave-shaft | 0.912 | 0.693 | playfield-scan | top 0.0063, top-left 0.0081, underside 0.0021, second-underside 0.0115, third-underside 0.0010 | placement.solenoid.20-1 |
| gi-1 | 0.079 | 0.047 | playfield-scan | top 0.0026, top-left 0.0013, underside 0.0047, underside-rear 0.0015 | placement.gi.general-illumination-1 |
| gi-10 | 0.890 | 0.211 | playfield-scan | top 0.0012, top-left 0.0011, underside 0.0078, underside-rear 0.0019 | placement.gi.general-illumination-10 |
| gi-11 | 0.890 | 0.304 | playfield-scan | top-left 0.0016, underside-middle 0.0031, underside-rear 0.0103 | placement.gi.general-illumination-11 |
| gi-12 | 0.894 | 0.424 | playfield-scan | top 0.0017, top-left 0.0015, underside-rear 0.0018 | placement.gi.general-illumination-12 |
| gi-13 | 0.856 | 0.456 | playfield-scan | top 0.0019, top-left 0.0022, underside-rear 0.0053 | placement.gi.general-illumination-13 |
| gi-14 | 0.136 | 0.158 | playfield-scan | top 0.0029, top-left 0.0031, underside-rear 0.0015 | placement.gi.general-illumination-14 |
| gi-15 | 0.160 | 0.200 | playfield-scan | top 0.0011, top-left 0.0017, underside-rear 0.0018 | placement.gi.general-illumination-15 |
| gi-16 | 0.400 | 0.200 | playfield-scan | top 0.0014, top-left 0.0019, underside-rear 0.0020 | placement.gi.general-illumination-16 |
| gi-17 | 0.047 | 0.327 | playfield-scan | top 0.0029, top-left 0.0010, underside-middle 0.0038, underside-rear 0.0016 | placement.gi.general-illumination-17 |
| gi-18 | 0.041 | 0.406 | playfield-scan | top 0.0002, top-left 0.0007, underside-rear 0.0033 | placement.gi.general-illumination-18 |
| gi-19 | 0.057 | 0.430 | playfield-scan | top 0.0015, top-left 0.0003, underside-rear 0.0052 | placement.gi.general-illumination-19 |
| gi-2 | 0.215 | 0.031 | playfield-scan | top 0.0023, top-left 0.0013, underside 0.0039, underside-rear 0.0021 | placement.gi.general-illumination-2 |
| gi-20 | 0.080 | 0.599 | playfield-scan | top 0.0010, top-left 0.0019, underside 0.0037, underside-front 0.0019, underside-middle 0.0029, second-underside 0.0025 | placement.gi.general-illumination-20 |
| gi-21 | 0.139 | 0.661 | playfield-scan | top 0.0004, top-left 0.0017, underside 0.0004, underside-front 0.0012, underside-middle 0.0010, second-underside 0.0023, third-underside 0.0080 | placement.gi.general-illumination-21 |
| gi-22 | 0.042 | 0.702 | playfield-scan | top 0.0042, top-left 0.0052, underside-front 0.0008, second-underside 0.0072, third-underside 0.0035 | placement.gi.general-illumination-22 |
| gi-23 | 0.089 | 0.723 | playfield-scan | top 0.0027, top-left 0.0040, underside 0.0018, underside-front 0.0008, third-underside 0.0030 | placement.gi.general-illumination-23 |
| gi-24 | 0.842 | 0.605 | playfield-scan | top 0.0011, top-left 0.0007, underside 0.0033, underside-front 0.0011, underside-middle 0.0001 | placement.gi.general-illumination-24 |
| gi-25 | 0.799 | 0.659 | playfield-scan | top 0.0013, top-left 0.0001, underside 0.0051, underside-front 0.0005, underside-middle 0.0009, third-underside 0.0089 | placement.gi.general-illumination-25 |
| gi-26 | 0.720 | 0.777 | playfield-scan | top 0.0016, top-left 0.0020, lit 0.0009, underside-front 0.0014, third-underside 0.0081 | placement.gi.general-illumination-26 |
| gi-27 | 0.278 | 0.810 | playfield-scan | top 0.0020, top-left 0.0015, lit 0.0007, underside 0.0022, underside-front 0.0015, third-underside 0.0047 | placement.gi.general-illumination-27 |
| gi-28 | 0.658 | 0.805 | playfield-scan | top 0.0021, top-left 0.0030, lit 0.0003, underside 0.0052, underside-front 0.0022, third-underside 0.0070 | placement.gi.general-illumination-28 |
| gi-3 | 0.371 | 0.031 | playfield-scan | top 0.0021, top-left 0.0022, underside 0.0039, underside-rear 0.0008 | placement.gi.general-illumination-3 |
| gi-4 | 0.469 | 0.083 | playfield-scan | top 0.0010, top-left 0.0030 | placement.gi.general-illumination-4 |
| gi-5 | 0.502 | 0.063 | playfield-scan | top 0.0015, top-left 0.0019 | placement.gi.general-illumination-5 |
| gi-6 | 0.565 | 0.035 | playfield-scan | top 0.0016, top-left 0.0021 | placement.gi.general-illumination-6 |
| gi-7 | 0.666 | 0.050 | playfield-scan | top 0.0013, top-left 0.0011 | placement.gi.general-illumination-7 |
| gi-8 | 0.959 | 0.036 | playfield-scan | top 0.0058, top-left 0.0063, underside-rear 0.0030 | placement.gi.general-illumination-8 |
| gi-9 | 0.855 | 0.127 | playfield-scan | top 0.0007, top-left 0.0006, underside-rear 0.0029 | placement.gi.general-illumination-9 |
| inside-left | 0.469 | 0.339 | underside-middle | underside-rear 0.0099 | placement.switch.34-1 |
| inside-right | 0.500 | 0.339 | underside-middle | underside-rear 0.0116 | placement.switch.33-1 |
| lamp-1 | 0.414 | 0.706 | playfield-scan | top 0.0021, top-left 0.0022, lit 0.0005, underside-front 0.0026, underside-middle 0.0015, second-underside 0.0046, third-underside 0.0025 | placement.lamp-1-bulb1 |
| lamp-10 | 0.221 | 0.104 | library-scan | top 0.0069, top-left 0.0078, underside 0.0121, underside-rear 0.0097 | placement.lamp-10-bulb10 |
| lamp-100 | 0.573 | 0.141 | playfield-scan | top 0.0005, top-left 0.0003, underside-rear 0.0017 | placement.lamp-100-bulb100 |
| lamp-101 | 0.555 | 0.179 | playfield-scan | top 0.0007, top-left 0.0005, underside-rear 0.0009 | placement.lamp-101-bulb101 |
| lamp-102 | 0.474 | 0.522 | playfield-scan | top 0.0004, top-left 0.0005, lit 0.0005, underside 0.0060, underside-front 0.0013, underside-middle 0.0017, third-underside 0.0099 | placement.lamp-102-bulb102 |
| lamp-114 | 0.148 | 0.504 | playfield-scan | top 0.0015, top-left 0.0016, underside 0.0037, underside-front 0.0023, underside-middle 0.0050, third-underside 0.0098 | placement.lamp-114-bulb114 |
| lamp-115 | 0.333 | 0.460 | playfield-scan | top 0.0016, top-left 0.0009, underside-middle 0.0018 | placement.lamp-115-bulb115 |
| lamp-116 | 0.614 | 0.167 | playfield-scan | top 0.0013, top-left 0.0012, underside-rear 0.0026 | placement.lamp-116-bulb116 |
| lamp-118 | 0.727 | 0.519 | playfield-scan | top 0.0020, top-left 0.0018, lit 0.0042, underside 0.0123, underside-front 0.0034, underside-middle 0.0059 | placement.lamp-118-bulb118 |
| lamp-119 | 0.839 | 0.683 | playfield-scan | top 0.0023, top-left 0.0031, lit 0.0006, underside 0.0042, underside-front 0.0028, underside-middle 0.0011, second-underside 0.0184, third-underside 0.0050 | placement.lamp-119-bulb119 |
| lamp-119-flipsave | 0.913 | 0.719 | playfield-scan | lit 0.0066, underside 0.0107, underside-front 0.0140, second-underside 0.0158, third-underside 0.0093 | placement.lamp.119-2 |
| lamp-17 | 0.385 | 0.680 | playfield-scan | top 0.0017, top-left 0.0013, lit 0.0002, underside-front 0.0015, underside-middle 0.0012, second-underside 0.0158, third-underside 0.0028 | placement.lamp-17-bulb17 |
| lamp-18 | 0.514 | 0.619 | playfield-scan | top 0.0012, top-left 0.0015, lit 0.0016, underside 0.0040, underside-front 0.0036, underside-middle 0.0014, second-underside 0.0102, third-underside 0.0073 | placement.lamp-18-bulb18 |
| lamp-19 | 0.463 | 0.717 | playfield-scan | top 0.0019, top-left 0.0023, lit 0.0013, underside-front 0.0018, underside-middle 0.0004, second-underside 0.0055, third-underside 0.0020 | placement.lamp-19-bulb19 |
| lamp-2 | 0.464 | 0.609 | playfield-scan | top 0.0013, top-left 0.0010, lit 0.0009, underside 0.0038, underside-front 0.0027, underside-middle 0.0026, second-underside 0.0048, third-underside 0.0045 | placement.lamp-2-bulb2 |
| lamp-20 | 0.506 | 0.743 | playfield-scan | top 0.0008, top-left 0.0007, lit 0.0014, underside 0.0013, underside-front 0.0021, second-underside 0.0033, third-underside 0.0037 | placement.lamp-20-bulb20 |
| lamp-21 | 0.433 | 0.810 | playfield-scan | top 0.0008, top-left 0.0018, lit 0.0004, underside 0.0022, underside-front 0.0003, second-underside 0.0028, third-underside 0.0085 | placement.lamp-21-bulb21 |
| lamp-23 | 0.362 | 0.581 | playfield-scan | top 0.0023, top-left 0.0022, lit 0.0014, underside 0.0023, underside-front 0.0027, underside-middle 0.0011, second-underside 0.0038, third-underside 0.0029 | placement.lamp-23-bulb23 |
| lamp-24 | 0.565 | 0.583 | playfield-scan | top 0.0026, top-left 0.0017, lit 0.0023, underside 0.0025, underside-front 0.0015, underside-middle 0.0020, second-underside 0.0051, third-underside 0.0023 | placement.lamp-24-bulb24 |
| lamp-25 | 0.741 | 0.633 | library-scan | top 0.0023, top-left 0.0007, lit 0.0018, third-underside 0.0050 | placement.lamp-25-bulb25 |
| lamp-26 | 0.258 | 0.094 | library-scan | top 0.0072, top-left 0.0074, underside 0.0038, underside-rear 0.0056 | placement.lamp-26-bulb26 |
| lamp-3 | 0.516 | 0.706 | playfield-scan | top 0.0026, top-left 0.0022, lit 0.0008, underside-front 0.0029, underside-middle 0.0012, second-underside 0.0072 | placement.lamp-3-bulb3 |
| lamp-33 | 0.385 | 0.645 | playfield-scan | top 0.0016, top-left 0.0011, lit 0.0007, underside 0.0019, underside-front 0.0013, underside-middle 0.0011, second-underside 0.0047, third-underside 0.0079 | placement.lamp-33-bulb33 |
| lamp-34 | 0.545 | 0.646 | playfield-scan | top 0.0002, top-left 0.0005, lit 0.0006, underside 0.0028, underside-front 0.0021, underside-middle 0.0008, second-underside 0.0088, third-underside 0.0024 | placement.lamp-34-bulb34 |
| lamp-35 | 0.871 | 0.543 | library-scan | top 0.0030, top-left 0.0017, lit 0.0018, underside 0.0046, underside-front 0.0025, underside-middle 0.0054 | placement.lamp-35-bulb35 |
| lamp-36 | 0.463 | 0.766 | playfield-scan | top 0.0015, top-left 0.0009, lit 0.0004, underside 0.0009, underside-front 0.0010, second-underside 0.0021, third-underside 0.0065 | placement.lamp-36-bulb36 |
| lamp-37 | 0.493 | 0.811 | playfield-scan | top 0.0013, top-left 0.0008, lit 0.0005, underside 0.0027, underside-front 0.0012, second-underside 0.0041, third-underside 0.0124 | placement.lamp-37-bulb37 |
| lamp-39 | 0.411 | 0.572 | playfield-scan | top 0.0025, top-left 0.0023, lit 0.0008, underside 0.0025, underside-front 0.0027, underside-middle 0.0013, second-underside 0.0039, third-underside 0.0015 | placement.lamp-39-bulb39 |
| lamp-4 | 0.420 | 0.743 | playfield-scan | top 0.0010, top-left 0.0002, lit 0.0004, underside 0.0014, underside-front 0.0010, second-underside 0.0044, third-underside 0.0053 | placement.lamp-4-bulb4 |
| lamp-40 | 0.611 | 0.596 | playfield-scan | top 0.0011, top-left 0.0001, lit 0.0013, underside 0.0065, underside-front 0.0022, underside-middle 0.0006, second-underside 0.0049, third-underside 0.0016 | placement.lamp-40-bulb40 |
| lamp-41 | 0.198 | 0.147 | library-scan | top 0.0040, top-left 0.0031, underside 0.0060, underside-rear 0.0019, third-underside 0.0165 | placement.lamp-41-bulb41 |
| lamp-42 | 0.295 | 0.094 | library-scan | top 0.0058, top-left 0.0057, underside 0.0034, underside-rear 0.0091 | placement.lamp-42-bulb42 |
| lamp-43 | 0.464 | 0.867 | playfield-scan | top 0.0021, top-left 0.0028, lit 0.0009, underside 0.0016, underside-front 0.0028, second-underside 0.0023, third-underside 0.0012 | placement.lamp-43-bulb43 |
| lamp-49 | 0.415 | 0.620 | playfield-scan | top 0.0009, top-left 0.0019, lit 0.0009, underside 0.0023, underside-front 0.0014, underside-middle 0.0033, second-underside 0.0132, third-underside 0.0034 | placement.lamp-49-bulb49 |
| lamp-5 | 0.379 | 0.798 | playfield-scan | top 0.0025, top-left 0.0027, lit 0.0035, underside 0.0036, underside-front 0.0027, second-underside 0.0016, third-underside 0.0052 | placement.lamp-5-bulb5 |
| lamp-50 | 0.544 | 0.681 | playfield-scan | top 0.0011, top-left 0.0009, lit 0.0001, underside-front 0.0031, underside-middle 0.0014, second-underside 0.0078, third-underside 0.0038 | placement.lamp-50-bulb50 |
| lamp-51 | 0.187 | 0.631 | library-scan | top 0.0021, top-left 0.0018, lit 0.0010, underside 0.0020, underside-front 0.0038, underside-middle 0.0057, third-underside 0.0104 | placement.lamp-51-bulb51 |
| lamp-53 | 0.547 | 0.798 | playfield-scan | top 0.0007, top-left 0.0014, lit 0.0006, underside 0.0035, underside-front 0.0026, second-underside 0.0025, third-underside 0.0015 | placement.lamp-53-bulb53 |
| lamp-55 | 0.463 | 0.570 | playfield-scan | top 0.0010, top-left 0.0007, lit 0.0012, underside 0.0017, underside-front 0.0019, underside-middle 0.0010, second-underside 0.0047, third-underside 0.0041 | placement.lamp-55-bulb55 |
| lamp-57 | 0.360 | 0.146 | library-scan | top 0.0036, top-left 0.0052, underside 0.0083, underside-rear 0.0028, third-underside 0.0102 | placement.lamp-57-bulb57 |
| lamp-58 | 0.335 | 0.102 | library-scan | top 0.0077, top-left 0.0068, underside 0.0116, underside-rear 0.0049, third-underside 0.0200 | placement.lamp-58-bulb58 |
| lamp-65 | 0.672 | 0.592 | playfield-scan | top 0.0014, top-left 0.0008, lit 0.0023, underside 0.0101, underside-front 0.0043, underside-middle 0.0017, second-underside 0.0120, third-underside 0.0031 | placement.lamp-65-bulb65 |
| lamp-66 | 0.228 | 0.568 | playfield-scan | top 0.0007, top-left 0.0020, lit 0.0009, underside 0.0026, underside-front 0.0042, underside-middle 0.0018, third-underside 0.0093 | placement.lamp-66-bulb66 |
| lamp-67 | 0.636 | 0.458 | playfield-scan | top 0.0015, top-left 0.0014, underside-middle 0.0022 | placement.lamp-67-bulb67 |
| lamp-68 | 0.667 | 0.156 | playfield-scan | top 0.0008, top-left 0.0008, underside-rear 0.0007 | placement.lamp-68-bulb68 |
| lamp-69 | 0.630 | 0.130 | playfield-scan | top 0.0014, top-left 0.0012, underside-rear 0.0014 | placement.lamp-69-bulb69 |
| lamp-7 | 0.314 | 0.595 | playfield-scan | top 0.0027, top-left 0.0020, lit 0.0010, underside 0.0023, underside-front 0.0012, underside-middle 0.0030, second-underside 0.0039, third-underside 0.0015 | placement.lamp-7-bulb7 |
| lamp-71 | 0.280 | 0.142 | library-scan | top 0.0025, top-left 0.0017, underside 0.0004, underside-rear 0.0014 | placement.lamp-71-bulb71 |
| lamp-8 | 0.515 | 0.573 | playfield-scan | top 0.0013, top-left 0.0004, lit 0.0022, underside 0.0026, underside-front 0.0013, underside-middle 0.0008, second-underside 0.0033, third-underside 0.0010 | placement.lamp-8-bulb8 |
| lamp-81 | 0.686 | 0.568 | playfield-scan | top 0.0012, top-left 0.0005, lit 0.0012, underside 0.0038, underside-front 0.0065, underside-middle 0.0063, second-underside 0.0148, third-underside 0.0019 | placement.lamp-81-bulb81 |
| lamp-82 | 0.202 | 0.547 | playfield-scan | top 0.0030, top-left 0.0025, lit 0.0020, underside 0.0026, underside-front 0.0065, underside-middle 0.0032, third-underside 0.0091 | placement.lamp-82-bulb82 |
| lamp-83 | 0.582 | 0.493 | playfield-scan | top 0.0017, top-left 0.0015, underside-front 0.0010, underside-middle 0.0041 | placement.lamp-83-bulb83 |
| lamp-84 | 0.603 | 0.202 | playfield-scan | top 0.0005, top-left 0.0006, underside-rear 0.0027 | placement.lamp-84-bulb84 |
| lamp-85 | 0.659 | 0.193 | playfield-scan | top 0.0017, top-left 0.0014, underside-rear 0.0035 | placement.lamp-85-bulb85 |
| lamp-9 | 0.045 | 0.551 | library-scan | top 0.0038, top-left 0.0038, lit 0.0035, underside 0.0021, underside-front 0.0015, underside-middle 0.0048 | placement.lamp-9-bulb9 |
| lamp-97 | 0.704 | 0.544 | playfield-scan | top 0.0023, top-left 0.0012, lit 0.0014, underside 0.0029, underside-front 0.0030, underside-middle 0.0012, second-underside 0.0165, third-underside 0.0101 | placement.lamp-97-bulb97 |
| lamp-98 | 0.176 | 0.527 | playfield-scan | top 0.0022, top-left 0.0015, lit 0.0016, underside 0.0017, underside-front 0.0014, underside-middle 0.0011, third-underside 0.0016 | placement.lamp-98-bulb98 |
| lamp-99 | 0.386 | 0.493 | playfield-scan | top 0.0014, top-left 0.0007, underside-front 0.0030, underside-middle 0.0009 | placement.lamp-99-bulb99 |
| left-target-slot | 0.044 | 0.351 | playfield-scan | top 0.0071, top-left 0.0072, underside-rear 0.0062 | placement.switch.28-1 |
| lower-target-left | 0.431 | 0.462 | playfield-scan | underside-middle 0.0012 | placement.switch.31-1 |
| lower-target-right | 0.534 | 0.462 | playfield-scan | top 0.0116, top-left 0.0111, underside-middle 0.0018 | placement.switch.30-1 |
| outhole | 0.560 | 0.954 | playfield-scan | underside 0.0134, underside-front 0.0159 | placement.solenoid.5-1 |
| outhole-left | 0.507 | 0.940 | lit | top 0.0100 | placement.switch.5-1 |
| outhole-right | 0.575 | 0.958 | underside-front | underside 0.0029 | placement.switch.5-2 |
| outhole-switch | 0.515 | 0.964 | underside-front | underside 0.0033, third-underside 0.0097 | placement.switch.8-1 |
| rebound-rear | 0.674 | 0.111 | playfield-scan | underside-rear 0.0079 | placement.switch.1-1 |
| rebound-right-front | 0.808 | 0.607 | playfield-scan | top 0.0014, top-left 0.0013, underside-front 0.0113 | placement.switch.1-4 |
| rebound-right-middle | 0.851 | 0.489 | playfield-scan | top 0.0018, top-left 0.0028 | placement.switch.1-3 |
| rebound-right-rear | 0.782 | 0.392 | playfield-scan | top 0.0025, top-left 0.0018, underside-middle 0.0170, underside-rear 0.0189 | placement.switch.1-2 |
| release-front | 0.846 | 0.944 | playfield-scan | top 0.0094, lit 0.0093 | placement.lamp.103-2 |
| release-rear | 0.846 | 0.931 | playfield-scan | top 0.0078, lit 0.0149 | placement.lamp.103-1 |
| saucer | 0.868 | 0.034 | playfield-scan | top 0.0027, top-left 0.0023, underside-rear 0.0106 | placement.switch.4-1, placement.solenoid.4-1 |
| saucer-arrow | 0.775 | 0.033 | library-scan | top 0.0051, top-left 0.0048, underside-rear 0.0116 | placement.lamp-54-bulb54 |
| shield-left | 0.239 | 0.201 | playfield-scan | top 0.0010, top-left 0.0024, underside-rear 0.0009 | placement.lamp-87-bulb-prim-016 |
| shield-right | 0.319 | 0.200 | playfield-scan | top 0.0024, top-left 0.0032, underside-rear 0.0002 | placement.lamp-87-bulb-prim-017 |
| single-drop-slot | 0.770 | 0.471 | playfield-scan | top 0.0006, top-left 0.0013 | placement.switch.17-1, placement.solenoid.1-1 |
| sling-left-front | 0.274 | 0.727 | playfield-scan | top 0.0058, top-left 0.0077, underside-front 0.0159 | placement.switch.36-2, placement.gi.general-illumination-30 |
| sling-left-kicker | 0.256 | 0.700 | playfield-scan | top 0.0111, top-left 0.0120, lit 0.0117 | placement.solenoid.14-1 |
| sling-left-rear | 0.235 | 0.677 | playfield-scan | top 0.0037, top-left 0.0074, underside-front 0.0113, underside-middle 0.0164 | placement.switch.36-1, placement.gi.general-illumination-29 |
| sling-right-front | 0.652 | 0.730 | playfield-scan | top 0.0083, top-left 0.0072, underside-front 0.0103, second-underside 0.0012 | placement.switch.35-2, placement.gi.general-illumination-32 |
| sling-right-kicker | 0.668 | 0.705 | playfield-scan | top 0.0107, top-left 0.0113, lit 0.0172 | placement.solenoid.15-1 |
| sling-right-rear | 0.691 | 0.681 | playfield-scan | top 0.0074, top-left 0.0040, underside-front 0.0129, second-underside 0.0103 | placement.switch.35-1, placement.gi.general-illumination-31 |
| slot-1 | 0.201 | 0.200 | playfield-scan | underside 0.0081, underside-rear 0.0017 | placement.switch.23-1 |
| slot-2 | 0.361 | 0.201 | playfield-scan | underside 0.0064, underside-rear 0.0013 | placement.switch.24-1 |
| slot-a | 0.045 | 0.602 | playfield-scan | top 0.0031, top-left 0.0026, lit 0.0034, underside 0.0012, underside-front 0.0019 | placement.switch.12-1 |
| slot-b | 0.740 | 0.683 | playfield-scan | top 0.0043, top-left 0.0047, lit 0.0014, underside 0.0069, underside-front 0.0039, underside-middle 0.0020 | placement.switch.13-1 |
| slot-centre | 0.281 | 0.201 | playfield-scan | underside 0.0068, underside-rear 0.0022 | placement.switch.19-1 |
| slot-left-outlane | 0.187 | 0.686 | playfield-scan | top 0.0063, top-left 0.0063, lit 0.0004, underside 0.0071, underside-front 0.0004, underside-middle 0.0013 | placement.switch.15-1 |
| slot-right-outlane | 0.885 | 0.615 | playfield-scan | top 0.0011, top-left 0.0007, lit 0.0041, underside 0.0086 | placement.switch.14-1 |
| spinner-arrow | 0.096 | 0.247 | library-scan | top 0.0047, top-left 0.0068, underside-middle 0.0136, underside-rear 0.0102 | placement.lamp-113-bulb113 |
| spinner-hole | 0.134 | 0.224 | playfield-scan | top 0.0012, top-left 0.0010, underside 0.0068, underside-middle 0.0007, underside-rear 0.0019 | placement.switch.18-1 |
| target-left-front | 0.060 | 0.478 | playfield-scan | top 0.0035, top-left 0.0026 | placement.switch.27-1 |
| target-left-middle | 0.095 | 0.459 | playfield-scan | top 0.0056, top-left 0.0042 | placement.switch.26-1, placement.solenoid.2-1 |
| target-left-rear | 0.130 | 0.441 | playfield-scan | top 0.0044, top-left 0.0056 | placement.switch.25-1 |
| target-top-front | 0.478 | 0.123 | playfield-scan | top 0.0006, top-left 0.0008 | placement.switch.22-1 |
| target-top-middle | 0.507 | 0.103 | playfield-scan | top 0.0013, top-left 0.0012 | placement.switch.21-1, placement.solenoid.3-1 |
| target-top-rear | 0.536 | 0.082 | playfield-scan | top 0.0057, top-left 0.0043 | placement.switch.20-1 |
| tilt-blade | 0.808 | 0.792 | underside-front | underside 0.0074 | placement.switch.7-1 |
| upper-target-left | 0.386 | 0.424 | playfield-scan | underside-middle 0.0136, underside-rear 0.0169 | placement.switch.32-1 |
| upper-target-right | 0.580 | 0.422 | playfield-scan | underside-middle 0.0104 | placement.switch.29-1 |
